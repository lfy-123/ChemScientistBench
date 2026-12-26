"""A loopback Responses API relay for Responses and compatible chat endpoints.

Codex CLI speaks the Responses wire protocol. Several configured scientific
models expose only ``/chat/completions``. This module translates the small,
tool-capable subset used by the Stage06/07 construction Agents. The upstream
credential remains in this process and is never passed to the Agent child.
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import threading
import time
import uuid
from contextlib import AbstractContextManager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Iterable

import httpx
from json_repair import repair_json

_TEXTUAL_TOOL_PROTOCOL_RE = re.compile(
    r"(?:<[^>]*(?:DSML|tool[_ -]?call|invoke)[^>]*>|"
    r"(?:recipient|to)\s*=\s*(?:functions\.|tools\.)|"
    r"<\|(?:assistant to=)?(?:functions\.|tools\.))",
    flags=re.IGNORECASE,
)
_TERMINAL_SCHEMA_PROMPT_PREFIX = "After completing all required workspace tool work"
_DSML_INVOKE_RE = re.compile(
    r"<(?!/)[^<>]*DSML[^<>]*invoke\b(?P<attributes>[^>]*)>"
    r"(?P<body>.*?)</[^<>]*DSML[^<>]*invoke\s*>",
    flags=re.IGNORECASE | re.DOTALL,
)
_DSML_PARAMETER_RE = re.compile(
    r"<(?!/)[^<>]*DSML[^<>]*parameter\b(?P<attributes>[^>]*)>"
    r"(?P<value>.*?)</[^<>]*DSML[^<>]*parameter\s*>",
    flags=re.IGNORECASE | re.DOTALL,
)
_TAG_ATTRIBUTE_RE = re.compile(
    r"(?P<name>[A-Za-z_][\w:.-]*)\s*=\s*(?P<quote>['\"])(?P<value>.*?)"
    r"(?P=quote)",
    flags=re.DOTALL,
)
_SHELL_TOOL_NAME_ALIASES = {"bash", "shell"}


def _text_content(value: Any) -> str:
    if isinstance(value, str):
        return value
    if not isinstance(value, list):
        return str(value or "")
    output: list[str] = []
    for item in value:
        if isinstance(item, str):
            output.append(item)
        elif isinstance(item, dict):
            if item.get("type") in {"input_text", "output_text", "text"}:
                output.append(str(item.get("text") or ""))
            elif item.get("type") in {"input_image", "image", "image_url"}:
                output.append("[Image content was not transmitted by the text-only bridge. Do not claim visual inspection.]")
    return "\n".join(part for part in output if part)


def _chat_content(value: Any) -> str | list[dict[str, Any]]:
    """Preserve visual evidence when converting Responses content to Chat.

    Image bytes must reach the upstream model. A rendered file or an image
    placeholder is not visual evidence. Unsupported references fail explicitly.
    Text-only messages retain the historical string representation.
    """
    if not isinstance(value, list):
        value = [value] if isinstance(value, dict) else value
    if not isinstance(value, list):
        return _text_content(value)
    parts: list[dict[str, Any]] = []
    has_image = False
    for item in value:
        if isinstance(item, str):
            parts.append({"type": "text", "text": item})
        elif isinstance(item, dict):
            kind = item.get("type")
            if kind in {"input_text", "output_text", "text"}:
                parts.append({"type": "text", "text": str(item.get("text") or "")})
            elif kind in {"input_image", "image", "image_url"}:
                reference = item.get("image_url")
                image = dict(reference) if isinstance(reference, dict) else {"url": reference}
                if not image.get("url") and item.get("data") and item.get("mimeType"):
                    image["url"] = f"data:{item['mimeType']};base64,{item['data']}"
                if not isinstance(image.get("url"), str) or not image["url"]:
                    raise ValueError("Image input requires image_url or inline image data; file_id-only images cannot be translated to Chat")
                if item.get("detail"):
                    image["detail"] = item["detail"]
                parts.append({"type": "image_url", "image_url": image})
                has_image = True
    return parts if has_image else "\n".join(p["text"] for p in parts if p.get("text"))


def _image_input_summary(messages: list[dict[str, Any]]) -> dict[str, Any]:
    """Record delivery evidence without logging image data or signed URLs."""
    references = []
    for message in messages:
        if not isinstance(message, dict):
            continue
        content = message.get("content", message.get("output"))
        if not isinstance(content, list):
            continue
        for part in content:
            if not isinstance(part, dict) or part.get("type") not in {"image_url", "input_image", "image"}:
                continue
            reference = part.get("image_url") or part.get("file_id") or part.get("data") or ""
            references.append(reference.get("url", "") if isinstance(reference, dict) else reference)
    return {"image_count": len(references), "image_reference_sha256": [
        hashlib.sha256(str(reference).encode()).hexdigest() for reference in references]}


def _truncate_tool_output(value: str, maximum: int | None) -> str:
    """Bound tool transcript size while preserving an explicit truncation marker."""

    limit = int(maximum or 0)
    if limit <= 0 or len(value) <= limit:
        return value
    marker = f"\n...[tool output truncated to {limit} characters]..."
    return value[: max(0, limit - len(marker))] + marker


def _normalized_tool_arguments(value: Any) -> str:
    """Return valid JSON arguments even when an upstream model truncates them."""

    if not isinstance(value, str):
        return json.dumps(value if value is not None else {}, ensure_ascii=False)
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError:
        parsed = repair_json(value, return_objects=True)
    if not isinstance(parsed, dict):
        parsed = {"input": str(parsed or value)}
    return json.dumps(parsed, ensure_ascii=False)


def _contains_textual_tool_protocol(value: Any) -> bool:
    """Identify tool syntax emitted as prose instead of a native tool call."""

    return bool(_TEXTUAL_TOOL_PROTOCOL_RE.search(str(value or "")))


def _tag_attributes(value: str) -> dict[str, str]:
    return {
        match.group("name"): html.unescape(match.group("value"))
        for match in _TAG_ATTRIBUTE_RE.finditer(value)
    }


def _promote_dsml_tool_calls(
    result: dict[str, Any],
    *,
    allowed_names: set[str],
    custom_names: set[str],
) -> dict[str, Any]:
    """Promote complete DeepSeek DSML markup into native chat tool calls.

    Some DeepSeek deployments occasionally switch from the requested OpenAI
    tool-call envelope to their textual DSML envelope late in a long turn. Only
    complete invocations of tools advertised in the current request are
    promoted; malformed markup remains prose and is handled by protocol
    recovery without executing anything.
    """

    message = (result.get("choices") or [{}])[0].get("message") or {}
    if message.get("tool_calls"):
        return result
    content = str(message.get("content") or "")
    if not content or not allowed_names:
        return result

    calls: list[dict[str, Any]] = []
    for invoke in _DSML_INVOKE_RE.finditer(content):
        invoke_attributes = _tag_attributes(invoke.group("attributes"))
        name = _canonical_returned_tool_name(
            str(invoke_attributes.get("name") or ""), allowed_names=allowed_names
        )
        if name not in allowed_names:
            continue
        arguments: dict[str, str] = {}
        for parameter in _DSML_PARAMETER_RE.finditer(invoke.group("body")):
            attributes = _tag_attributes(parameter.group("attributes"))
            parameter_name = str(attributes.get("name") or "")
            if parameter_name:
                arguments[parameter_name] = html.unescape(parameter.group("value")).strip()
        if not arguments:
            continue
        if name in custom_names and "input" not in arguments:
            if len(arguments) != 1:
                continue
            arguments = {"input": next(iter(arguments.values()))}
        calls.append(
            {
                "id": f"call_dsml_{uuid.uuid4().hex}",
                "type": "function",
                "function": {
                    "name": name,
                    "arguments": json.dumps(arguments, ensure_ascii=False),
                },
            }
        )

    if calls:
        message["content"] = ""
        message["tool_calls"] = calls
    return result


def _canonical_returned_tool_name(name: str, *, allowed_names: set[str]) -> str:
    """Map a narrow set of shell aliases to Codex's advertised terminal tool.

    Some OpenAI-compatible relays intermittently return ``Bash``/``shell`` even
    though the request advertised ``exec_command``.  The mapping is deliberately
    conditional on ``exec_command`` being present so it cannot affect harnesses
    or models that expose a real tool under one of those names.
    """

    if name in allowed_names:
        return name
    if "exec_command" in allowed_names and name.strip().casefold() in _SHELL_TOOL_NAME_ALIASES:
        return "exec_command"
    return name


def _normalize_returned_tool_aliases(
    result: dict[str, Any], *, allowed_names: set[str]
) -> dict[str, Any]:
    """Normalize relay-specific shell calls into the advertised Codex contract."""

    if "exec_command" not in allowed_names:
        return result
    message = (result.get("choices") or [{}])[0].get("message") or {}
    for call in message.get("tool_calls") or []:
        function = call.get("function") or {}
        raw_name = str(function.get("name") or "")
        canonical_name = _canonical_returned_tool_name(raw_name, allowed_names=allowed_names)
        if canonical_name == raw_name or canonical_name != "exec_command":
            continue
        try:
            arguments = json.loads(_normalized_tool_arguments(function.get("arguments") or "{}"))
        except json.JSONDecodeError:
            continue
        command = arguments.get("cmd")
        if not isinstance(command, str) or not command.strip():
            for alias in ("command", "script", "input"):
                candidate = arguments.get(alias)
                if isinstance(candidate, str) and candidate.strip():
                    command = candidate
                    break
        if not isinstance(command, str) or not command.strip():
            continue
        normalized_arguments: dict[str, Any] = {"cmd": command}
        for key in ("workdir", "yield_time_ms", "max_output_tokens", "tty"):
            if key in arguments:
                normalized_arguments[key] = arguments[key]
        function["name"] = "exec_command"
        function["arguments"] = json.dumps(normalized_arguments, ensure_ascii=False)
    return result


def _output_schema(payload: dict[str, Any]) -> dict[str, Any]:
    output_format = (payload.get("text") or {}).get("format") or {}
    schema = output_format.get("schema")
    if not isinstance(schema, dict):
        nested = output_format.get("json_schema") or {}
        schema = nested.get("schema") if isinstance(nested, dict) else None
    if not isinstance(schema, dict):
        return {"type": "object", "additionalProperties": True}
    output = json.loads(json.dumps(schema))
    output.pop("$schema", None)
    return output


def _artifact_fingerprint(source: Path | None) -> str | None:
    """Fingerprint an artifact so copied recovery inputs are not mistaken for new work."""

    if source is None:
        return None
    try:
        return hashlib.sha256(source.read_bytes()).hexdigest()
    except (FileNotFoundError, OSError):
        return None


def _file_first_artifact_complete(
    artifact_root: Path | None,
    required_files: Iterable[str],
    required_modified_files: Iterable[str],
    modified_baselines: dict[str, str | None],
    completion_variants: Iterable[dict[str, Any]] = (),
) -> bool:
    """Return true only for a complete, non-empty file-first artifact tree.

    ``is_file()`` alone is too weak for a terminal barrier: a model can create
    zero-byte placeholders (or symlinks) before writing their contents. JSON
    contract files are parsed here as an additional cheap integrity check; the
    phase Gate remains authoritative for their schema and scientific meaning.
    """

    if artifact_root is None:
        return False
    try:
        root = artifact_root.resolve()
    except OSError:
        return False
    if not root.is_dir() or root.is_symlink():
        return False

    def safe_path(value: Any) -> Path | None:
        relative = Path(str(value))
        if relative.is_absolute() or not relative.parts or ".." in relative.parts:
            return None
        path = (root / relative).resolve()
        try:
            path.relative_to(root)
        except ValueError:
            return None
        return path

    def json_value(file_value: Any, field_value: Any) -> tuple[bool, Any]:
        path = safe_path(file_value)
        if path is None or not path.is_file() or path.is_symlink():
            return False, None
        try:
            value: Any = json.loads(path.read_text(encoding="utf-8", errors="strict"))
        except (OSError, UnicodeError, ValueError, json.JSONDecodeError):
            return False, None
        field = str(field_value or "")
        if not field:
            return True, value
        for part in field.split("."):
            if not isinstance(value, dict) or part not in value:
                return False, None
            value = value[part]
        return True, value

    def files_complete(values: Iterable[str]) -> bool:
        for value in values:
            path = safe_path(value)
            if path is None:
                return False
            if not path.is_file() or path.is_symlink():
                return False
            try:
                if path.stat().st_size <= 0:
                    return False
                if path.suffix.casefold() == ".json":
                    json.loads(path.read_text(encoding="utf-8", errors="strict"))
            except (OSError, UnicodeError, ValueError, json.JSONDecodeError):
                return False
        return True

    required_values = tuple(required_files)
    primary_complete = bool(required_values) and files_complete(required_values)
    variant_complete = False
    for raw_variant in completion_variants:
        if not isinstance(raw_variant, dict):
            continue
        values = raw_variant.get("required_files") or []
        if not isinstance(values, list) or not values or not files_complete(values):
            continue
        selectors = raw_variant.get("selectors")
        if selectors is None and raw_variant.get("selector_file"):
            selectors = [
                {
                    "file": raw_variant.get("selector_file"),
                    "field": raw_variant.get("selector_field"),
                    "equals": raw_variant.get("selector_equals"),
                }
            ]
        if not isinstance(selectors, list) or not selectors:
            continue
        selectors_passed = True
        for selector in selectors:
            if not isinstance(selector, dict):
                selectors_passed = False
                break
            found, actual = json_value(selector.get("file"), selector.get("field"))
            if not found:
                selectors_passed = False
                break
            if "in" in selector:
                allowed = selector.get("in")
                if not isinstance(allowed, list) or actual not in allowed:
                    selectors_passed = False
                    break
            elif actual != selector.get("equals"):
                selectors_passed = False
                break
        if not selectors_passed:
            continue
        matches = raw_variant.get("matches") or []
        if not isinstance(matches, list):
            continue
        matches_passed = True
        for binding in matches:
            if not isinstance(binding, dict):
                matches_passed = False
                break
            left_found, left = json_value(binding.get("left_file"), binding.get("left_field"))
            right_found, right = json_value(binding.get("right_file"), binding.get("right_field"))
            if not left_found or not right_found or left != right:
                matches_passed = False
                break
        if matches_passed:
            variant_complete = True
            break
    if not primary_complete and not variant_complete:
        return False
    for value in required_modified_files:
        relative = Path(str(value))
        if relative.is_absolute() or not relative.parts or ".." in relative.parts:
            return False
        path = (root / relative).resolve()
        try:
            path.relative_to(root)
        except ValueError:
            return False
        current = _artifact_fingerprint(path)
        if current is None or current == modified_baselines.get(relative.as_posix()):
            return False
    return True


def _limit_returned_tool_calls(result: dict[str, Any], *, maximum: int | None) -> dict[str, Any]:
    """Prevent one parallel model turn from overshooting the remaining tool budget."""

    if maximum is None:
        return result
    message = (result.get("choices") or [{}])[0].get("message") or {}
    calls = message.get("tool_calls") or []
    if len(calls) > max(0, maximum):
        message["tool_calls"] = calls[: max(0, maximum)]
    return result


def _retain_returned_tool_names(
    result: dict[str, Any], *, allowed_names: set[str] | None
) -> dict[str, Any]:
    if allowed_names is None:
        return result
    message = (result.get("choices") or [{}])[0].get("message") or {}
    message["tool_calls"] = [
        call
        for call in message.get("tool_calls") or []
        if str((call.get("function") or {}).get("name") or "") in allowed_names
    ]
    return result


def _retain_file_first_artifact_write_calls(
    result: dict[str, Any], *, destination: Path
) -> dict[str, Any]:
    """Keep only calls that can write the configured file-first artifact tree."""

    message = (result.get("choices") or [{}])[0].get("message") or {}
    directory_name = destination.name.lower()
    write_markers = (
        ">",
        "write_text",
        ".write(",
        "json.dump",
        "os.replace",
        "replace(",
        "rename(",
        "mv ",
        "tee ",
    )
    retained = []
    for call in message.get("tool_calls") or []:
        arguments = str((call.get("function") or {}).get("arguments") or "")
        lowered = arguments.lower()
        if directory_name in lowered and (
            any(marker in lowered for marker in write_markers)
            or _native_write_call_targets(call, destination, exact_file=False)
        ):
            retained.append(call)
    message["tool_calls"] = retained
    return result


_NATIVE_WRITE_TOOL_NAMES = frozenset(
    {"write", "write_file", "create_file", "write_text_file", "apply_patch"}
)
_NATIVE_WRITE_PATH_KEYS = frozenset(
    {"path", "file_path", "filepath", "filename", "target", "destination", "file"}
)
_NATIVE_WRITE_CONTENT_KEYS = frozenset({"content", "text", "data", "body", "patch"})


def _native_write_call_targets(
    call: dict[str, Any], destination: Path, *, exact_file: bool
) -> bool:
    """Recognize Codex/DeepSeek native file writes without allowing reads through.

    DeepSeek-compatible gateways may emit Codex's native ``write`` tool instead of an
    ``exec_command`` containing ``write_text`` or ``json.dump``.  During finalization
    the bridge deliberately filters all other tools, so this narrow structural check
    keeps legitimate writes while still requiring a target path and content payload.
    """

    function = call.get("function") or {}
    name = str(function.get("name") or "").casefold()
    if name not in _NATIVE_WRITE_TOOL_NAMES:
        return False
    raw_arguments = function.get("arguments")
    try:
        arguments = json.loads(raw_arguments) if isinstance(raw_arguments, str) else raw_arguments
    except (TypeError, json.JSONDecodeError):
        return False
    if not isinstance(arguments, dict):
        return False
    path_values = [
        str(value)
        for key, value in arguments.items()
        if str(key).casefold() in _NATIVE_WRITE_PATH_KEYS and isinstance(value, (str, Path))
    ]
    if not path_values or not any(
        str(key).casefold() in _NATIVE_WRITE_CONTENT_KEYS for key in arguments
    ):
        return False
    destination_resolved = destination.resolve()
    destination_name = destination_resolved.name.casefold()
    parent_name = destination_resolved.name.casefold()
    for value in path_values:
        normalized = value.replace("\\", "/").casefold().rstrip("/")
        if exact_file:
            if normalized == destination_name or normalized.endswith(f"/{destination_name}"):
                return True
            continue
        if normalized == parent_name or f"/{parent_name}/" in f"/{normalized}/":
            return True
    return False


def _close_tool_protocol(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Make every assistant tool call followed by exactly one tool result.

    Codex records a function call even when its local argument parser rejects the
    call. OpenAI-compatible chat endpoints reject that history unless a matching
    tool result is present. A synthetic failure result preserves the real failure
    while allowing the Agent to recover on its next model turn.
    """

    output: list[dict[str, Any]] = []
    pending: list[str] = []
    deferred_images: list[dict[str, Any]] = []

    def flush_images() -> None:
        output.extend(deferred_images)
        deferred_images.clear()

    def close_pending() -> None:
        for call_id in pending:
            output.append(
                {
                    "role": "tool",
                    "tool_call_id": call_id,
                    "content": (
                        "Tool call failed before execution because its arguments were "
                        "invalid, incomplete, or interrupted. Retry with a shorter call."
                    ),
                }
            )
        pending.clear()
        flush_images()

    for message in messages:
        role = str(message.get("role") or "")
        if role == "assistant" and message.get("tool_calls"):
            if pending:
                close_pending()
            output.append(message)
            pending.extend(
                str(call.get("id") or "")
                for call in message.get("tool_calls") or []
                if call.get("id")
            )
            continue
        if role == "tool":
            call_id = str(message.get("tool_call_id") or "")
            if call_id in pending:
                output.append(message)
                pending.remove(call_id)
                if not pending:
                    flush_images()
            # Orphaned tool outputs are invalid chat history and carry no usable
            # state once their assistant call has been closed.
            continue
        if role == "user" and pending and _image_input_summary([message])["image_count"]:
            # Codex can attach a viewer image between parallel tool results.
            # Chat requires all results first; moving the attachment avoids
            # inventing a failure and dropping the still-running tool's output.
            deferred_images.append(message)
            continue
        if pending:
            close_pending()
        output.append(message)
    if pending:
        close_pending()
    return output


def _content_filter_recovery_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """Build a compact continuation payload after a relay content-filter error.

    A few OpenAI-compatible relays inspect the entire accumulated chat history,
    including raw output from shell/file tools.  Scientific source text can then
    be rejected even though the current turn is harmless.  The workspace is the
    source of truth for Codex, so it is safe to discard stale tool transcripts and
    ask the Agent to continue from the files it already inspected.  Keep the phase
    instructions and terminal/schema guidance, but remove assistant/tool protocol
    history that would otherwise make the relay reject the retry again.
    """

    recovered = json.loads(json.dumps(payload, ensure_ascii=False))
    messages = recovered.get("messages") or []
    kept: list[dict[str, Any]] = []
    for message in messages:
        if not isinstance(message, dict):
            continue
        role = str(message.get("role") or "")
        if role != "system":
            continue
        content = _text_content(message.get("content"))
        if not content:
            continue
        # Keep the phase contract and terminal schema. Drop transient
        # Codex/tool-selection system prose, which is both redundant and the most
        # likely place for a relay to retain a flagged tool transcript.
        if not kept or "finalization" in content.casefold() or "fixed path" in content.casefold():
            kept.append({"role": "system", "content": content[:24000]})

    kept.append(
        {
            "role": "user",
            "content": (
                "The upstream relay rejected the accumulated tool transcript during "
                "content inspection. Continue from the current isolated workspace; "
                "the files already written are authoritative. Do not ask to repeat "
                "old observations. Inspect only the minimum needed, perform the next "
                "required edit or finalization, and return the requested structured "
                "receipt."
            ),
        }
    )
    recovered["messages"] = kept
    return recovered


def _is_content_filter_error(exc: httpx.HTTPStatusError) -> bool:
    """Return whether an upstream 4xx is the relay's conversation filter."""

    try:
        detail = exc.response.text
    except Exception:  # pragma: no cover - defensive for mocked responses
        detail = str(exc)
    lowered = str(detail).casefold()
    return any(
        marker in lowered
        for marker in (
            "data_inspection_failed",
            "inappropriate content",
            "content inspection",
            "content_filter",
        )
    )


def responses_to_chat(
    payload: dict[str, Any],
    *,
    configured_max_tokens: int | None = None,
    prefer_json_schema: bool = False,
    max_tool_output_characters: int | None = None,
) -> tuple[dict[str, Any], set[str]]:
    messages: list[dict[str, Any]] = []
    instructions = _text_content(payload.get("instructions"))
    if instructions:
        messages.append({"role": "system", "content": instructions})

    pending_calls: list[dict[str, Any]] = []
    pending_tool_images: list[dict[str, Any]] = []

    def flush_tool_images() -> None:
        if pending_tool_images:
            messages.append({"role": "user", "content": list(pending_tool_images)})
            pending_tool_images.clear()

    for item in payload.get("input") or []:
        if isinstance(item, str):
            flush_tool_images()
            messages.append({"role": "user", "content": item})
            continue
        if not isinstance(item, dict):
            continue
        item_type = str(item.get("type") or "")
        role = str(item.get("role") or "")
        if role in {"system", "developer", "user", "assistant"}:
            if pending_calls:
                messages.append({"role": "assistant", "content": "", "tool_calls": pending_calls})
                pending_calls = []
            flush_tool_images()
            normalized_role = "system" if role == "developer" else role
            messages.append(
                {"role": normalized_role, "content": _chat_content(item.get("content"))}
            )
            continue
        if item_type in {"function_call", "custom_tool_call", "local_shell_call"}:
            flush_tool_images()
            call_id = str(item.get("call_id") or item.get("id") or f"call_{uuid.uuid4().hex}")
            name = str(item.get("name") or "")
            arguments = item.get("arguments")
            if arguments is None:
                arguments = json.dumps({"input": item.get("input") or ""})
            else:
                arguments = _normalized_tool_arguments(arguments)
            pending_calls.append(
                {
                    "id": call_id,
                    "type": "function",
                    "function": {"name": name, "arguments": arguments},
                }
            )
            continue
        if item_type in {
            "function_call_output",
            "custom_tool_call_output",
            "local_shell_call_output",
        }:
            if pending_calls:
                messages.append({"role": "assistant", "content": "", "tool_calls": pending_calls})
                pending_calls = []
            content = _chat_content(item.get("output"))
            if isinstance(content, list):
                # Chat tool results are text. Attach their images as a user
                # message after all parallel tool results, preserving call IDs.
                pending_tool_images.append({"type": "text", "text":
                    f"Images returned by tool call {item.get('call_id') or ''}:"})
                pending_tool_images.extend(p for p in content if p.get("type") == "image_url")
                content = "\n".join(p["text"] for p in content if p.get("type") == "text") or "Image attached."
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": str(item.get("call_id") or ""),
                    "content": _truncate_tool_output(
                        content, max_tool_output_characters
                    ),
                }
            )
    if pending_calls:
        messages.append({"role": "assistant", "content": "", "tool_calls": pending_calls})
    flush_tool_images()
    messages = _close_tool_protocol(messages)

    output_format = (payload.get("text") or {}).get("format") or {}
    if prefer_json_schema and output_format.get("type") == "json_schema":
        messages.append(
            {
                "role": "system",
                "content": (
                    f"{_TERMINAL_SCHEMA_PROMPT_PREFIX}, return one JSON "
                    "object that validates against this exact terminal response schema. "
                    "The schema does not replace required evidence inspection or file writes.\n"
                    + json.dumps(_output_schema(payload), ensure_ascii=False, separators=(",", ":"))
                ),
            }
        )

    tools: list[dict[str, Any]] = []
    custom_names: set[str] = set()
    for tool in payload.get("tools") or []:
        if not isinstance(tool, dict):
            continue
        tool_type = str(tool.get("type") or "function")
        name = str(tool.get("name") or "")
        if not name:
            continue
        if tool_type == "function":
            parameters = tool.get("parameters") or {
                "type": "object",
                "additionalProperties": True,
            }
        else:
            custom_names.add(name)
            parameters = {
                "type": "object",
                "properties": {"input": {"type": "string"}},
                "required": ["input"],
                "additionalProperties": False,
            }
        tools.append(
            {
                "type": "function",
                "function": {
                    "name": name,
                    "description": str(tool.get("description") or ""),
                    "parameters": parameters,
                },
            }
        )

    output: dict[str, Any] = {
        "model": payload.get("model"),
        "messages": messages,
        "temperature": 0,
    }
    # Preserve the caller's effort across the Responses -> Chat bridge.
    # Recording it in the CLI command alone does not configure the upstream.
    reasoning = payload.get("reasoning")
    effort = reasoning.get("effort") if isinstance(reasoning, dict) else None
    if isinstance(effort, str) and effort.strip():
        output["reasoning_effort"] = effort.strip()
    max_tokens = configured_max_tokens or payload.get("max_output_tokens")
    if max_tokens:
        output["max_tokens"] = int(max_tokens)
    if tools:
        output["tools"] = tools
        output["tool_choice"] = "auto"
    _configure_chat_response_format(
        output,
        responses_payload=payload,
        prefer_json_schema=prefer_json_schema,
    )
    return output, custom_names


def _configure_chat_response_format(
    chat_payload: dict[str, Any],
    *,
    responses_payload: dict[str, Any],
    prefer_json_schema: bool = False,
    response_format_policy: str = "auto",
) -> None:
    """Enable JSON-only output only after the Agent has no tools available.

    Some DeepSeek-compatible gateways treat ``response_format=json_object`` as
    dominant over ``tools`` and return a JSON plan instead of a native tool call.
    Codex then mistakes that plan for the terminal response. Keep exploration
    tool-capable and restore JSON-object mode only for tool-free finalization.
    """

    policy = str(response_format_policy or "auto").casefold()
    if policy == "none":
        chat_payload.pop("response_format", None)
        return
    output_format = (responses_payload.get("text") or {}).get("format") or {}
    wants_json = output_format.get("type") in {"json_schema", "json_object"}
    if wants_json and not chat_payload.get("tools"):
        use_json_schema = policy == "json_schema" or (
            policy == "auto" and prefer_json_schema and output_format.get("type") == "json_schema"
        )
        if use_json_schema:
            chat_payload["response_format"] = {
                "type": "json_schema",
                "json_schema": {
                    "name": str(output_format.get("name") or "agent_response"),
                    "strict": bool(output_format.get("strict", True)),
                    "schema": _output_schema(responses_payload),
                },
            }
        else:
            chat_payload["response_format"] = {"type": "json_object"}
    else:
        chat_payload.pop("response_format", None)


def _schema_gateway_rejects_json_schema(response: httpx.Response, payload: dict[str, Any]) -> bool:
    """Return whether a gateway rejected the schema dialect, rather than the request.

    The benchmark keeps conditional JSON-Schema keywords such as ``allOf`` in
    its local terminal contract because the harness validates the receipt with
    ``jsonschema`` after the CLI exits.  Several OpenAI-compatible relays use a
    narrower subset for ``response_format=json_schema`` and reject those
    keywords before the model is called.  In that case JSON-object mode is a
    safe transport fallback: the full contract remains authoritative locally,
    while the model still receives the schema in the system prompt when
    ``prefer_json_schema`` is enabled.
    """

    if getattr(response, "status_code", None) != 400:
        return False
    if (payload.get("response_format") or {}).get("type") != "json_schema":
        return False
    detail = str(getattr(response, "text", "") or "").casefold()
    # Relays quote keyword names (e.g. "'allOf' is not permitted") and
    # sometimes omit the structured invalid_json_schema error code.
    detail = detail.replace("'", "").replace('\\"', "").replace('"', "")
    # Keep this deliberately narrow.  Authentication, content, context and
    # model errors should still surface as real failures instead of silently
    # changing the response protocol.
    markers = (
        "invalid_json_schema",
        "invalid schema for response_format",
        "allof is not permitted",
        "oneof is not permitted",
        "anyof is not permitted",
        "additionalproperties is not permitted",
        "unsupported schema keyword",
        "schema keyword",
    )
    return any(marker in detail for marker in markers)


def _configure_chat_tool_choice(
    chat_payload: dict[str, Any],
    *,
    tool_choice_policy: str,
    require_until_artifact: bool,
    force_required: bool = False,
) -> None:
    """Apply a gateway-specific tool policy without coupling it to model names."""

    if not chat_payload.get("tools"):
        chat_payload.pop("tool_choice", None)
        return
    policy = str(tool_choice_policy or "auto").casefold()
    if (
        force_required
        or policy == "required"
        or (policy == "required_until_artifact" and require_until_artifact)
    ):
        chat_payload["tool_choice"] = "required"
    elif policy == "none":
        chat_payload["tool_choice"] = "none"
    else:
        chat_payload["tool_choice"] = "auto"


def _fallback_workspace_tool() -> dict[str, Any]:
    """Tool declaration used when Codex omits its built-in shell declaration.

    A few custom model IDs cause Codex to send a Responses request with an empty
    ``tools`` list even though the CLI has a workspace shell executor.  The
    historical bridge traces show that executor's stable function name is
    ``exec_command``; declaring the minimal compatible shape lets the upstream
    model select it and lets Codex execute the returned call.
    """

    return {
        "type": "function",
        "function": {
            "name": "exec_command",
            "description": "Execute a shell command in the isolated Agent workspace.",
            "parameters": {
                "type": "object",
                "properties": {
                    "cmd": {"type": "string"},
                    "workdir": {"type": "string"},
                    "yield_time_ms": {"type": "integer"},
                    "max_output_tokens": {"type": "integer"},
                },
                "required": ["cmd"],
                "additionalProperties": False,
            },
        },
    }


def _fallback_image_tool() -> dict[str, Any]:
    """Declare Codex's local viewer when a custom model omits built-in tools."""
    return {"type": "function", "function": {
        "name": "view_image",
        "description": "View a local image in the isolated workspace. The image is attached to your next model input for visual inspection.",
        "parameters": {"type": "object", "properties": {"path": {"type": "string"}},
                       "required": ["path"], "additionalProperties": False},
    }}


def chat_to_response_events(
    result: dict[str, Any], *, custom_names: set[str]
) -> list[dict[str, Any]]:
    response_id = f"resp_{uuid.uuid4().hex}"
    created_at = int(time.time())
    choice = (result.get("choices") or [{}])[0]
    message = choice.get("message") or {}
    output_items: list[dict[str, Any]] = []
    events: list[dict[str, Any]] = []

    response_base = {
        "id": response_id,
        "object": "response",
        "created_at": created_at,
        "status": "in_progress",
        "model": result.get("model"),
        "output": [],
    }
    events.append({"type": "response.created", "response": response_base})

    output_index = 0
    for raw_call in message.get("tool_calls") or []:
        function = raw_call.get("function") or {}
        name = str(function.get("name") or "")
        arguments = _normalized_tool_arguments(function.get("arguments") or "{}")
        call_id = str(raw_call.get("id") or f"call_{uuid.uuid4().hex}")
        item_id = f"fc_{uuid.uuid4().hex}"
        if name in custom_names:
            try:
                parsed = json.loads(arguments)
                custom_input = str(parsed.get("input") or "")
            except (json.JSONDecodeError, AttributeError):
                custom_input = arguments
            item = {
                "id": item_id,
                "type": "custom_tool_call",
                "status": "completed",
                "call_id": call_id,
                "name": name,
                "input": custom_input,
            }
            events.append(
                {
                    "type": "response.output_item.added",
                    "output_index": output_index,
                    "item": {**item, "status": "in_progress", "input": ""},
                }
            )
            events.append(
                {
                    "type": "response.custom_tool_call_input.delta",
                    "output_index": output_index,
                    "item_id": item_id,
                    "delta": custom_input,
                }
            )
            events.append(
                {
                    "type": "response.custom_tool_call_input.done",
                    "output_index": output_index,
                    "item_id": item_id,
                    "input": custom_input,
                }
            )
        else:
            item = {
                "id": item_id,
                "type": "function_call",
                "status": "completed",
                "call_id": call_id,
                "name": name,
                "arguments": arguments,
            }
            events.append(
                {
                    "type": "response.output_item.added",
                    "output_index": output_index,
                    "item": {**item, "status": "in_progress", "arguments": ""},
                }
            )
            events.append(
                {
                    "type": "response.function_call_arguments.delta",
                    "output_index": output_index,
                    "item_id": item_id,
                    "delta": arguments,
                }
            )
            events.append(
                {
                    "type": "response.function_call_arguments.done",
                    "output_index": output_index,
                    "item_id": item_id,
                    "arguments": arguments,
                }
            )
        events.append(
            {
                "type": "response.output_item.done",
                "output_index": output_index,
                "item": item,
            }
        )
        output_items.append(item)
        output_index += 1

    content = str(message.get("content") or "")
    if content:
        item_id = f"msg_{uuid.uuid4().hex}"
        item = {
            "id": item_id,
            "type": "message",
            "status": "completed",
            "role": "assistant",
            "content": [{"type": "output_text", "text": content, "annotations": []}],
        }
        events.extend(
            [
                {
                    "type": "response.output_item.added",
                    "output_index": output_index,
                    "item": {
                        "id": item_id,
                        "type": "message",
                        "status": "in_progress",
                        "role": "assistant",
                        "content": [],
                    },
                },
                {
                    "type": "response.content_part.added",
                    "output_index": output_index,
                    "item_id": item_id,
                    "content_index": 0,
                    "part": {"type": "output_text", "text": "", "annotations": []},
                },
                {
                    "type": "response.output_text.delta",
                    "output_index": output_index,
                    "item_id": item_id,
                    "content_index": 0,
                    "delta": content,
                },
                {
                    "type": "response.output_text.done",
                    "output_index": output_index,
                    "item_id": item_id,
                    "content_index": 0,
                    "text": content,
                },
                {
                    "type": "response.content_part.done",
                    "output_index": output_index,
                    "item_id": item_id,
                    "content_index": 0,
                    "part": item["content"][0],
                },
                {
                    "type": "response.output_item.done",
                    "output_index": output_index,
                    "item": item,
                },
            ]
        )
        output_items.append(item)

    upstream_usage = result.get("usage") or {}
    cached_tokens = int(
        upstream_usage.get("prompt_cache_hit_tokens")
        or upstream_usage.get("cached_tokens")
        or (upstream_usage.get("prompt_tokens_details") or {}).get("cached_tokens")
        or 0
    )
    usage = {
        "input_tokens": int(upstream_usage.get("prompt_tokens") or 0),
        "output_tokens": int(upstream_usage.get("completion_tokens") or 0),
        "total_tokens": int(upstream_usage.get("total_tokens") or 0),
        "input_tokens_details": {"cached_tokens": cached_tokens},
        "output_tokens_details": {"reasoning_tokens": 0},
    }
    response = {
        **response_base,
        "status": "completed",
        "output": output_items,
        "usage": usage,
    }
    events.append({"type": "response.completed", "response": response})
    return events


class ResponsesBridge(AbstractContextManager["ResponsesBridge"]):
    def __init__(
        self,
        *,
        upstream_base_url: str,
        api_key: str,
        model: str,
        timeout_seconds: float,
        proxy_url: str | None = None,
        chat_template_kwargs: dict[str, Any] | None = None,
        thinking: str | None = None,
        max_tokens: int | None = None,
        finalization_max_tokens: int | None = None,
        prefer_json_schema: bool = False,
        tool_choice_policy: str = "auto",
        response_format_policy: str = "auto",
        max_tool_calls: int = 24,
        finalization_reserve: int = 4,
        artifact_finalization_required: bool = True,
        file_first_artifact_path: str | Path | None = None,
        file_first_required_files: Iterable[str] | None = None,
        file_first_required_modified_files: Iterable[str] | None = None,
        file_first_completion_variants: Iterable[dict[str, Any]] | None = None,
        max_tool_output_characters: int = 12000,
        retries: int = 2,
        upstream_wire_api: str = "chat_completions",
    ) -> None:
        if upstream_wire_api not in {"chat_completions", "responses"}:
            raise ValueError(f"unsupported upstream wire API: {upstream_wire_api}")
        self.upstream_wire_api = upstream_wire_api
        self.upstream_base_url = upstream_base_url.rstrip("/")
        self.api_key = api_key
        self.model = model
        self.timeout_seconds = timeout_seconds
        self.proxy_url = proxy_url
        self.chat_template_kwargs = dict(chat_template_kwargs or {})
        self.thinking = thinking
        self.max_tokens = max_tokens
        self.finalization_max_tokens = finalization_max_tokens
        self.prefer_json_schema = bool(prefer_json_schema)
        self.tool_choice_policy = str(tool_choice_policy or "auto").casefold()
        self.response_format_policy = str(response_format_policy or "auto").casefold()
        if self.tool_choice_policy not in {
            "auto",
            "required_until_artifact",
            "required",
            "none",
        }:
            raise ValueError(f"unsupported tool choice policy: {self.tool_choice_policy}")
        if self.response_format_policy not in {
            "auto",
            "json_schema",
            "json_object",
            "none",
        }:
            raise ValueError(f"unsupported response format policy: {self.response_format_policy}")
        self.max_tool_calls = max(0, int(max_tool_calls))
        self.finalization_reserve = max(0, int(finalization_reserve))
        self.artifact_finalization_required = bool(artifact_finalization_required)
        self.file_first_artifact_path = (
            Path(file_first_artifact_path).resolve()
            if file_first_artifact_path is not None
            else None
        )
        self.activity_path = (
            self.file_first_artifact_path.parent / "_agent_activity.json"
            if self.file_first_artifact_path is not None
            else None
        )
        self.file_first_required_files = tuple(file_first_required_files or ())
        self.file_first_required_modified_files = tuple(file_first_required_modified_files or ())
        self.file_first_completion_variants = tuple(
            json.loads(json.dumps(value))
            for value in (file_first_completion_variants or ())
            if isinstance(value, dict)
        )
        self.max_tool_output_characters = max(0, int(max_tool_output_characters))
        self.file_first_modified_baseline_fingerprints = {
            Path(str(relative)).as_posix(): _artifact_fingerprint(
                self.file_first_artifact_path / str(relative)
            )
            if self.file_first_artifact_path is not None
            else None
            for relative in self.file_first_required_modified_files
        }
        self.retries = max(0, int(retries))
        self.usage_records: list[dict[str, Any]] = []
        # Provider-returned model IDs are captured for the no-fallback audit.
        # They contain no credentials or endpoint data.
        self.returned_models: list[str] = []
        self.seen_tool_call_ids: set[str] = set()
        self.tool_call_count = 0
        self.reasoning_by_tool_call_id: dict[str, str] = {}
        self.finalization_tool_call_baseline: int | None = None
        self.finalization_attempts = 0
        self.trace_lock = threading.Lock()
        self.server: ThreadingHTTPServer | None = None
        self.thread: threading.Thread | None = None

    @property
    def base_url(self) -> str:
        if self.server is None:
            raise RuntimeError("Responses bridge is not running")
        host, port = self.server.server_address[:2]
        return f"http://{host}:{port}/v1"

    def __enter__(self) -> "ResponsesBridge":
        bridge = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, _format: str, *_args: Any) -> None:
                return

            def do_GET(self) -> None:  # noqa: N802
                if self.path.rstrip("/") not in {"/v1/models", "/models"}:
                    self.send_error(404)
                    return
                body = json.dumps(
                    {
                        "object": "list",
                        "data": [{"id": bridge.model, "object": "model", "owned_by": "rcb"}],
                    }
                ).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def do_POST(self) -> None:  # noqa: N802
                if self.path.rstrip("/") not in {"/v1/responses", "/responses"}:
                    self.send_error(404)
                    return
                try:
                    length = int(self.headers.get("Content-Length") or 0)
                    payload = json.loads(self.rfile.read(length))
                    if bridge.upstream_wire_api == "responses":
                        events = bridge._call_native_responses(payload)
                    else:
                        result, custom_names = bridge._call_upstream(payload)
                        events = chat_to_response_events(result, custom_names=custom_names)
                except Exception as exc:
                    body = json.dumps(
                        {
                            "error": {
                                "type": type(exc).__name__,
                                "message": str(exc)[:2000],
                            }
                        }
                    ).encode("utf-8")
                    self.send_response(502)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return

                stream = bool(payload.get("stream", True))
                if not stream:
                    body = json.dumps(events[-1]["response"]).encode("utf-8")
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return
                chunks = [
                    f"event: {event['type']}\ndata: {json.dumps(event, ensure_ascii=False)}\n\n"
                    for event in events
                ]
                chunks.append("data: [DONE]\n\n")
                body = "".join(chunks).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        return self

    def __exit__(self, exc_type, exc, traceback) -> None:
        if self.server is not None:
            self.server.shutdown()
            self.server.server_close()
        if self.thread is not None:
            self.thread.join(timeout=5)
        self.server = None
        self.thread = None

    def _touch_activity(self) -> None:
        if self.activity_path is None:
            return
        try:
            self.activity_path.write_text(str(time.time()), encoding="utf-8")
        except OSError:
            return

    def _activity_heartbeat(self) -> tuple[threading.Event, threading.Thread]:
        stop = threading.Event()

        def beat() -> None:
            while not stop.wait(5.0):
                self._touch_activity()

        thread = threading.Thread(target=beat, name="rcb-bridge-heartbeat", daemon=True)
        thread.start()
        return stop, thread

    def _call_upstream(self, responses_payload: dict[str, Any]) -> tuple[dict[str, Any], set[str]]:
        """Call the configured endpoint while exposing liveness to the harness."""

        self._touch_activity()
        stop, heartbeat = self._activity_heartbeat()
        try:
            return self._call_upstream_impl(responses_payload)
        finally:
            stop.set()
            heartbeat.join(timeout=1)
            self._touch_activity()

    def _call_native_responses(self, responses_payload: dict[str, Any]) -> list[dict[str, Any]]:
        """Preserve native tools/reasoning while keeping credentials outside the Agent.

        The local receipt schema remains authoritative when a gateway needs
        ordinary JSON transport instead of the restricted structured-output dialect.
        Native SSE events, including reasoning state, are relayed without conversion.
        """
        payload = json.loads(json.dumps(responses_payload))
        payload.update(model=self.model, stream=True)
        if self.max_tokens:
            payload.setdefault("max_output_tokens", self.max_tokens)
        output_format = (payload.get("text") or {}).get("format") or {}
        if self.response_format_policy in {"none", "json_object"}:
            if output_format.get("type") == "json_schema":
                payload["instructions"] = str(payload.get("instructions") or "") + (
                    "\nAfter completing workspace work, return only JSON satisfying this local "
                    "receipt schema:\n" + json.dumps(output_format.get("schema") or {})
                )
            if self.response_format_policy == "none":
                if isinstance(payload.get("text"), dict):
                    payload["text"].pop("format", None)
            else:
                payload.setdefault("text", {})["format"] = {"type": "json_object"}
        complete = self.file_first_artifact_path is not None and _file_first_artifact_complete(
            self.file_first_artifact_path, self.file_first_required_files,
            self.file_first_required_modified_files, self.file_first_modified_baseline_fingerprints,
            self.file_first_completion_variants,
        )
        if complete or (self.max_tool_calls and self.tool_call_count >= self.max_tool_calls):
            payload["tools"] = []
            payload["tool_choice"] = "none"
            payload["instructions"] = str(payload.get("instructions") or "") + (
                "\nNo tool calls remain. Return the finalized receipt JSON; do not claim absent artifacts."
            )
        self._touch_activity()
        stop, heartbeat = self._activity_heartbeat()
        events = []
        client_kwargs = {"timeout": self.timeout_seconds, "trust_env": False}
        if self.proxy_url:
            client_kwargs["proxy"] = self.proxy_url
        try:
            with httpx.Client(**client_kwargs) as client:
                with client.stream("POST", f"{self.upstream_base_url}/responses",
                                   headers={"Authorization": f"Bearer {self.api_key}"}, json=payload) as response:
                    if response.is_error:
                        response.read()
                        raise RuntimeError(f"upstream HTTP {response.status_code}: {response.text[:2000]}")
                    for line in response.iter_lines():
                        if line.startswith("data:") and line[5:].strip() != "[DONE]":
                            event = json.loads(line[5:].strip())
                            events.append(event)
                            self._touch_activity()
            terminal = next((e.get("response") for e in reversed(events)
                             if e.get("type") == "response.completed"), None)
            if not isinstance(terminal, dict):
                raise RuntimeError("Responses stream did not complete: " + json.dumps(events[-1:] or [], ensure_ascii=False)[:1000])
            calls = [item for item in terminal.get("output") or []
                     if item.get("type") in {"function_call", "custom_tool_call", "local_shell_call"}]
            self.tool_call_count += len(calls)
            usage = terminal.get("usage") or {}
            self._trace_upstream_result({
                "model": terminal.get("model"),
                "usage": {"prompt_tokens": usage.get("input_tokens", 0),
                          "completion_tokens": usage.get("output_tokens", 0),
                          "total_tokens": usage.get("total_tokens", 0),
                          "prompt_tokens_details": usage.get("input_tokens_details") or {},
                          "completion_tokens_details": usage.get("output_tokens_details") or {}},
                "choices": [{"finish_reason": terminal.get("status"), "message": {
                    "tool_calls": [{"function": {"name": c.get("name"), "arguments": c.get("arguments", c.get("input", ""))}} for c in calls]}}],
            }, phase="native_responses", request_summary={
                "wire_api": "responses", "reasoning_effort": (payload.get("reasoning") or {}).get("effort"),
                "response_format_policy": self.response_format_policy,
                **_image_input_summary(payload.get("input") or []),
            })
            return events
        finally:
            stop.set()
            heartbeat.join(timeout=1)
            self._touch_activity()

    def _call_upstream_impl(
        self, responses_payload: dict[str, Any]
    ) -> tuple[dict[str, Any], set[str]]:
        incoming_tools = [
            item for item in (responses_payload.get("tools") or []) if isinstance(item, dict)
        ]
        incoming_tool_summary = {
            "count": len(incoming_tools),
            "types": [str(item.get("type") or "") for item in incoming_tools],
            "names": [str(item.get("name") or "") for item in incoming_tools],
        }
        for item in responses_payload.get("input") or []:
            if isinstance(item, dict) and item.get("type") in {
                "function_call",
                "custom_tool_call",
                "local_shell_call",
            }:
                call_id = str(item.get("call_id") or item.get("id") or "")
                if call_id:
                    self.seen_tool_call_ids.add(call_id)
        payload, custom_names = responses_to_chat(
            responses_payload,
            configured_max_tokens=self.max_tokens,
            prefer_json_schema=self.prefer_json_schema,
            max_tool_output_characters=self.max_tool_output_characters,
        )
        self._restore_reasoning_content(payload.get("messages") or [])
        payload["model"] = self.model
        incoming_tools_present = bool(payload.get("tools"))
        if not incoming_tools_present and self.tool_choice_policy in {
            "required",
            "required_until_artifact",
        }:
            # See _fallback_workspace_tool: this is intentionally limited to an
            # explicit required policy and never changes DeepSeek's default auto
            # behavior.
            payload["tools"] = [_fallback_workspace_tool(), _fallback_image_tool()]
        file_first_artifact_complete = _file_first_artifact_complete(
            self.file_first_artifact_path,
            self.file_first_required_files,
            self.file_first_required_modified_files,
            self.file_first_modified_baseline_fingerprints,
            self.file_first_completion_variants,
        )
        seen_calls = self.tool_call_count
        remaining_calls = max(0, self.max_tool_calls - seen_calls)
        effective_finalization_reserve = self.finalization_reserve
        finalization_call_consumed = (
            self.finalization_tool_call_baseline is not None
            and seen_calls > self.finalization_tool_call_baseline
        )
        returned_tool_limit: int | None = None
        file_first_workspace_finalization = False
        if file_first_artifact_complete and self.artifact_finalization_required:
            payload.pop("tools", None)
            payload.pop("tool_choice", None)
            returned_tool_limit = 0
            payload["messages"].append(
                {
                    "role": "system",
                    "content": (
                        "The required file-first artifact is complete. Do not request another "
                        "tool; return only the small final JSON receipt now."
                    ),
                }
            )
        elif (
            self.max_tool_calls and seen_calls >= self.max_tool_calls
        ) or finalization_call_consumed:
            if (
                self.file_first_artifact_path is not None
                and not file_first_artifact_complete
                and self.finalization_attempts < 4
            ):
                self.finalization_attempts += 1
                returned_tool_limit = 1
                file_first_workspace_finalization = True
            elif self.artifact_finalization_required:
                payload.pop("tools", None)
                payload.pop("tool_choice", None)
                returned_tool_limit = 0
            payload["messages"].append(
                {
                    "role": "system",
                    "content": (
                        "The finalization tool call has been consumed or the hard tool-call "
                        f"budget of {self.max_tool_calls} has been reached. "
                        "Use exactly one workspace tool call now to write or repair "
                        f"the required files under `{self.file_first_artifact_path.name}/`. "
                        "Do not read or search; devote this call to the complete write."
                        if file_first_workspace_finalization
                        else "Do not request another tool. Return the final JSON receipt now, "
                        "using the evidence already collected; if the file-first tree is "
                        "incomplete, report a technical failure rather than inventing files."
                    ),
                }
            )
        elif (
            self.max_tool_calls
            and effective_finalization_reserve
            and remaining_calls <= effective_finalization_reserve
        ):
            returned_tool_limit = 1
            if self.artifact_finalization_required:
                if self.file_first_artifact_path is not None and file_first_artifact_complete:
                    payload.pop("tools", None)
                    payload.pop("tool_choice", None)
                    returned_tool_limit = 0
                    content = (
                        "The required file-first artifact is complete. Do not request another "
                        "tool; return only the small final JSON receipt now."
                    )
                else:
                    if self.finalization_tool_call_baseline is None:
                        self.finalization_tool_call_baseline = seen_calls
                    file_first_workspace_finalization = self.file_first_artifact_path is not None
                    content = (
                        f"Only {remaining_calls} tool calls remain before the hard limit. "
                        "The search phase is over. Exactly one finalization tool call remains: "
                        "use it only to write or repair the required workspace artifact. "
                        "Do not reread, search, or inspect anything else; return the small "
                        "final JSON receipt only after the required files exist."
                    )
            payload["messages"].append({"role": "system", "content": content})
        elif self.max_tool_calls:
            returned_tool_limit = max(
                0,
                remaining_calls - min(effective_finalization_reserve, remaining_calls),
            )
        if (file_first_workspace_finalization) and self.finalization_max_tokens:
            payload["max_tokens"] = max(
                int(payload.get("max_tokens") or 0),
                int(self.finalization_max_tokens),
            )
        artifact_contract_configured = self.file_first_artifact_path is not None
        artifact_complete = file_first_artifact_complete
        require_until_artifact = (
            not artifact_complete if artifact_contract_configured else seen_calls == 0
        )
        _configure_chat_tool_choice(
            payload,
            tool_choice_policy=self.tool_choice_policy,
            require_until_artifact=require_until_artifact,
            force_required=file_first_workspace_finalization,
        )
        _configure_chat_response_format(
            payload,
            responses_payload=responses_payload,
            prefer_json_schema=self.prefer_json_schema,
            response_format_policy=self.response_format_policy,
        )
        if self.chat_template_kwargs:
            payload["chat_template_kwargs"] = self.chat_template_kwargs
        elif self.thinking:
            payload["thinking"] = {"type": self.thinking}
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        client_kwargs: dict[str, Any] = {"timeout": self.timeout_seconds}
        if self.proxy_url:
            client_kwargs["proxy"] = self.proxy_url
        last_error: Exception | None = None
        content_filter_recovered = False
        with httpx.Client(**client_kwargs) as client:
            for attempt in range(self.retries + 1):
                try:
                    response = client.post(
                        f"{self.upstream_base_url}/chat/completions",
                        headers=headers,
                        json=payload,
                    )
                    # Some OpenAI-compatible endpoints require strict JSON Schema
                    # objects (`additionalProperties: false`) while the benchmark
                    # contracts intentionally allow extension fields.  Fall back to
                    # JSON-object mode for the terminal response only; tool-capable
                    # exploration is unaffected and stricter gateways still receive
                    # the original schema first.
                    if _schema_gateway_rejects_json_schema(response, payload):
                        payload["response_format"] = {"type": "json_object"}
                        response = client.post(
                            f"{self.upstream_base_url}/chat/completions",
                            headers=headers,
                            json=payload,
                        )
                    if response.is_error:
                        detail = response.text[:4000]
                        raise httpx.HTTPStatusError(
                            f"upstream HTTP {response.status_code}: {detail}",
                            request=response.request,
                            response=response,
                        )
                    allowed_tool_names = {
                        str((tool.get("function") or {}).get("name") or "")
                        for tool in payload.get("tools") or []
                    }
                    raw_result = response.json()
                    self._trace_upstream_result(
                        raw_result,
                        phase="primary",
                        request_summary={
                            "incoming_tools": incoming_tool_summary,
                            "tool_count": len(payload.get("tools") or []),
                            "tool_names": [
                                str((tool.get("function") or {}).get("name") or "")
                                for tool in payload.get("tools") or []
                            ],
                            "tool_choice": payload.get("tool_choice"),
                            "response_format": payload.get("response_format"),
                            "reasoning_effort": payload.get("reasoning_effort"),
                            "thinking": payload.get("thinking"),
                            **_image_input_summary(payload.get("messages") or []),
                        },
                    )
                    result = _promote_dsml_tool_calls(
                        raw_result,
                        allowed_names=allowed_tool_names,
                        custom_names=custom_names,
                    )
                    result = _normalize_returned_tool_aliases(
                        result, allowed_names=allowed_tool_names
                    )
                    if (
                        file_first_workspace_finalization
                        and self.file_first_artifact_path is not None
                    ):
                        result = _retain_file_first_artifact_write_calls(
                            result,
                            destination=self.file_first_artifact_path,
                        )
                    result = _limit_returned_tool_calls(result, maximum=returned_tool_limit)
                    result = _retain_returned_tool_names(
                        result,
                        allowed_names=allowed_tool_names
                        if file_first_workspace_finalization
                        else None,
                    )
                    self._remember_reasoning_content(result)
                    message = (result.get("choices") or [{}])[0].get("message") or {}
                    content = message.get("content") or ""
                    file_first_blank_response = (
                        self.artifact_finalization_required
                        and not file_first_artifact_complete
                        and not str(content).strip()
                    )
                    protocol_recovery_attempt = 0
                    protocol_recovery_limit = 3
                    recovery_payload = payload
                    while (
                        not message.get("tool_calls")
                        and (
                            _contains_textual_tool_protocol(content)
                            or file_first_blank_response
                            or file_first_workspace_finalization
                        )
                        and protocol_recovery_attempt < protocol_recovery_limit
                    ):
                        # Some chat-only models occasionally print their internal
                        # tool markup instead of returning native ``tool_calls``.
                        # Codex treats that prose as a terminal answer. Recover in
                        # this process so one malformed turn does not consume a
                        # full Agent retry or masquerade as an executed command.
                        recovery_payload = json.loads(json.dumps(recovery_payload))
                        if file_first_workspace_finalization:
                            recovery_payload["tools"] = payload.get("tools") or []
                        elif file_first_blank_response:
                            recovery_payload["tools"] = payload.get("tools") or []
                        else:
                            recovery_payload.pop("tools", None)
                        recovery_payload.pop("tool_choice", None)
                        _configure_chat_tool_choice(
                            recovery_payload,
                            tool_choice_policy=self.tool_choice_policy,
                            require_until_artifact=True,
                            force_required=file_first_workspace_finalization
                            or file_first_blank_response,
                        )
                        _configure_chat_response_format(
                            recovery_payload,
                            responses_payload=responses_payload,
                            prefer_json_schema=self.prefer_json_schema,
                            response_format_policy=self.response_format_policy,
                        )
                        recovery_reason = (
                            "Your previous response did not write the required file-first artifact. "
                            if file_first_workspace_finalization
                            else "Your previous response was blank before the file-first phase completed. "
                            if file_first_blank_response
                            else "Your previous message printed tool-call protocol as plain text. "
                        )
                        recovery_payload["messages"].extend(
                            [
                                {
                                    "role": "assistant",
                                    "content": str(content)[:4000],
                                },
                                {
                                    "role": "system",
                                    "content": (
                                        recovery_reason
                                        + "No tool was executed. Do not emit an unavailable tool "
                                        "or claim that its command ran. "
                                        + (
                                            "Use exactly one available workspace tool call to write "
                                            "the required files under the configured artifact directory. "
                                            "Do not search or read. "
                                            if file_first_workspace_finalization
                                            else (
                                                "Continue the file-first phase with an available workspace "
                                                "tool call. Write the required artifact files before returning "
                                                "the small final receipt. Do not restart evidence collection. "
                                            )
                                            if file_first_blank_response
                                            else "Return exactly one valid JSON object and no surrounding "
                                            "prose, conforming to the terminal receipt schema. "
                                        )
                                        + "Use only evidence "
                                        "already collected. If a required artifact was not "
                                        "written or evidence is insufficient, return the "
                                        "explicit terminal negative/failure decision allowed "
                                        "by the output contract. This is protocol-recovery "
                                        f"attempt {protocol_recovery_attempt + 1} of 3."
                                    ),
                                },
                            ]
                        )
                        recovery = client.post(
                            f"{self.upstream_base_url}/chat/completions",
                            headers=headers,
                            json=recovery_payload,
                        )
                        if _schema_gateway_rejects_json_schema(recovery, recovery_payload):
                            recovery_payload["response_format"] = {"type": "json_object"}
                            recovery = client.post(
                                f"{self.upstream_base_url}/chat/completions",
                                headers=headers,
                                json=recovery_payload,
                            )
                        if recovery.is_error:
                            detail = recovery.text[:4000]
                            raise httpx.HTTPStatusError(
                                f"upstream HTTP {recovery.status_code}: {detail}",
                                request=recovery.request,
                                response=recovery,
                            )
                        recovery_allowed_tool_names = {
                            str((tool.get("function") or {}).get("name") or "")
                            for tool in recovery_payload.get("tools") or []
                        }
                        raw_recovery = recovery.json()
                        self._trace_upstream_result(
                            raw_recovery,
                            phase=f"protocol_recovery_{protocol_recovery_attempt + 1}",
                            request_summary={
                                "tool_count": len(recovery_payload.get("tools") or []),
                                "tool_names": [
                                    str((tool.get("function") or {}).get("name") or "")
                                    for tool in recovery_payload.get("tools") or []
                                ],
                                "tool_choice": recovery_payload.get("tool_choice"),
                                "response_format": recovery_payload.get("response_format"),
                                **_image_input_summary(recovery_payload.get("messages") or []),
                            },
                        )
                        result = _promote_dsml_tool_calls(
                            raw_recovery,
                            allowed_names=recovery_allowed_tool_names,
                            custom_names=custom_names,
                        )
                        result = _normalize_returned_tool_aliases(
                            result, allowed_names=recovery_allowed_tool_names
                        )
                        if (
                            file_first_workspace_finalization
                            and self.file_first_artifact_path is not None
                        ):
                            result = _retain_file_first_artifact_write_calls(
                                result,
                                destination=self.file_first_artifact_path,
                            )
                        result = _limit_returned_tool_calls(
                            result,
                            maximum=(
                                1
                                if (file_first_workspace_finalization or file_first_blank_response)
                                else 0
                            ),
                        )
                        result = _retain_returned_tool_names(
                            result,
                            allowed_names=(
                                recovery_allowed_tool_names
                                if file_first_workspace_finalization
                                else None
                            ),
                        )
                        self._remember_reasoning_content(result)
                        message = (result.get("choices") or [{}])[0].get("message") or {}
                        content = message.get("content") or ""
                        file_first_blank_response = (
                            self.artifact_finalization_required
                            and not file_first_artifact_complete
                            and not str(content).strip()
                        )
                        protocol_recovery_attempt += 1
                    for call in message.get("tool_calls") or []:
                        call_id = str(call.get("id") or "")
                        if call_id:
                            self.seen_tool_call_ids.add(call_id)
                    self.tool_call_count += len(message.get("tool_calls") or [])
                    return result, custom_names
                except (httpx.TimeoutException, httpx.TransportError, httpx.HTTPStatusError) as exc:
                    last_error = exc
                    if (
                        isinstance(exc, httpx.HTTPStatusError)
                        and _is_content_filter_error(exc)
                        and not content_filter_recovered
                    ):
                        # Some relays reject a long accumulated tool transcript
                        # with a non-retryable 400.  Compact the conversation once
                        # and retry the same Agent turn from the live workspace.
                        payload = _content_filter_recovery_payload(payload)
                        content_filter_recovered = True
                        continue
                    retryable_status = not isinstance(exc, httpx.HTTPStatusError) or (
                        exc.response.status_code in {408, 409, 429, 500, 502, 503, 504}
                    )
                    if not retryable_status or attempt >= self.retries:
                        raise
                    time.sleep(min(8.0, 0.5 * (2**attempt)))
        assert last_error is not None
        raise last_error

    def _trace_upstream_result(
        self,
        result: dict[str, Any],
        *,
        phase: str,
        request_summary: dict[str, Any] | None = None,
    ) -> None:
        # Stage06/07 use the file-first output directory as the trace anchor.
        # The legacy structured-artifact path is not configured by either
        # phase; retaining it here would make the old inline/compiler protocol
        # appear to be an active completion route.
        trace_anchor = self.file_first_artifact_path
        choice = (result.get("choices") or [{}])[0]
        message = choice.get("message") or {}
        calls = message.get("tool_calls") or []
        record = {
            "timestamp": time.time(),
            "phase": phase,
            "model_returned": str(result.get("model") or "") or None,
            "finish_reason": choice.get("finish_reason"),
            "content_characters": len(str(message.get("content") or "")),
            "reasoning_characters": len(str(message.get("reasoning_content") or "")),
            "tool_names": [str((call.get("function") or {}).get("name") or "") for call in calls],
            "tool_argument_characters": [
                len(str((call.get("function") or {}).get("arguments") or "")) for call in calls
            ],
            "usage": result.get("usage") or {},
        }
        if request_summary:
            record["request"] = request_summary
        self.usage_records.append(dict(record["usage"]))
        if record.get("model_returned"):
            self.returned_models.append(str(record["model_returned"]))
        if trace_anchor is None:
            return
        trace_path = trace_anchor.parent / "_bridge_trace.jsonl"
        try:
            with self.trace_lock:
                with trace_path.open("a", encoding="utf-8") as handle:
                    handle.write(json.dumps(record, ensure_ascii=False) + "\n")
        except OSError:
            return

    def usage_summary(self) -> dict[str, Any]:
        """Return provider usage totals without relying on Codex's lossy aggregation."""

        prompt = sum(int(row.get("prompt_tokens") or 0) for row in self.usage_records)
        output = sum(int(row.get("completion_tokens") or 0) for row in self.usage_records)
        total = sum(int(row.get("total_tokens") or 0) for row in self.usage_records)
        cache_hit = sum(
            int(
                row.get("prompt_cache_hit_tokens")
                or row.get("cached_tokens")
                or (row.get("prompt_tokens_details") or {}).get("cached_tokens")
                or 0
            )
            for row in self.usage_records
        )
        return {
            "request_count": len(self.usage_records),
            "prompt_tokens": prompt,
            "prompt_cache_hit_tokens": cache_hit,
            "prompt_cache_miss_tokens": max(0, prompt - cache_hit),
            "completion_tokens": output,
            "total_tokens": total,
            "model_returned": self.returned_models[-1] if self.returned_models else None,
            "models_returned": list(dict.fromkeys(self.returned_models)),
            "fallback_used": False,
        }

    def _remember_reasoning_content(self, result: dict[str, Any]) -> None:
        message = (result.get("choices") or [{}])[0].get("message") or {}
        reasoning = message.get("reasoning_content")
        if reasoning in (None, ""):
            return
        value = str(reasoning)
        for call in message.get("tool_calls") or []:
            call_id = str(call.get("id") or "")
            if call_id:
                self.reasoning_by_tool_call_id[call_id] = value

    def _restore_reasoning_content(self, messages: list[dict[str, Any]]) -> None:
        for message in messages:
            if message.get("role") != "assistant" or not message.get("tool_calls"):
                continue
            reasoning = next(
                (
                    self.reasoning_by_tool_call_id.get(str(call.get("id") or ""))
                    for call in message.get("tool_calls") or []
                    if self.reasoning_by_tool_call_id.get(str(call.get("id") or ""))
                ),
                None,
            )
            if reasoning:
                message["reasoning_content"] = reasoning
