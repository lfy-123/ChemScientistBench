from __future__ import annotations

import http.client
import json
import time
import urllib.error
import urllib.request
from typing import Any

from json_repair import repair_json


def call_json_chat(
    *,
    model: str,
    base_url: str,
    api_key: str,
    system_prompt: str,
    user_content: str,
    timeout_seconds: float = 600,
    max_tokens: int | None = None,
    retries: int = 2,
    thinking: str | None = None,
    chat_template_kwargs: dict[str, Any] | None = None,
    proxy_url: str | None = None,
    stream: bool = False,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Call an OpenAI-compatible chat endpoint and return parsed JSON plus audit metadata."""

    payload: dict[str, Any] = {
        "model": model,
        "temperature": 0,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": "Return a single JSON object.\n\n" + user_content},
        ],
    }
    if max_tokens:
        payload["max_tokens"] = int(max_tokens)
    if thinking:
        payload["thinking"] = {"type": thinking}
    if chat_template_kwargs:
        payload["chat_template_kwargs"] = dict(chat_template_kwargs)
    if stream:
        payload["stream"] = True
        payload["stream_options"] = {"include_usage": True}

    last_error: Exception | None = None
    opener = None
    if proxy_url is not None:
        proxies = {"http": proxy_url, "https": proxy_url} if proxy_url else {}
        opener = urllib.request.build_opener(urllib.request.ProxyHandler(proxies))
    for attempt in range(retries + 1):
        request = urllib.request.Request(
            f"{base_url.rstrip('/')}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            method="POST",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
        )
        started = time.monotonic()
        try:
            open_request = opener.open if opener is not None else urllib.request.urlopen
            with open_request(request, timeout=timeout_seconds) as response:
                result = (_read_streamed_completion(response, started=started,
                          timeout_seconds=timeout_seconds) if stream else json.load(response))
                request_id = response.headers.get("x-request-id")
            choice = result["choices"][0]
            content = (choice.get("message") or {}).get("content") or ""
            if not content.strip() and choice.get("finish_reason") == "length":
                raise ValueError(
                    "LLM exhausted max_tokens during reasoning before returning JSON content"
                )
            value = _parse_json_object(content)
            return value, {
                "provider": "openai_compatible",
                "model_requested": model,
                "model_returned": result.get("model"),
                "request_id": request_id,
                "finish_reason": choice.get("finish_reason"),
                "usage": result.get("usage", {}),
                "duration_seconds": round(time.monotonic() - started, 3),
                "attempts": attempt + 1,
                "thinking": thinking or "provider_default",
                "chat_template_kwargs": dict(chat_template_kwargs or {}),
                "proxy_enabled": bool(proxy_url),
                "stream": stream,
                "raw_content": content,
            }
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")[:2000]
            last_error = RuntimeError(f"LLM HTTP {exc.code}: {body}")
            # Keep only machine-readable classification for the role wrapper.
            try:
                provider_error = json.loads(body).get("error") or {}
                last_error.provider_error_code = provider_error.get("code")
            except (ValueError, AttributeError, TypeError):
                pass
            if exc.code not in {408, 409, 429, 500, 502, 503, 504} or attempt >= retries:
                raise last_error from exc
        except (
            json.JSONDecodeError,
            KeyError,
            TypeError,
            ValueError,
            urllib.error.URLError,
            ConnectionError,
            TimeoutError,
            http.client.IncompleteRead,
        ) as exc:
            last_error = exc
            if attempt >= retries:
                raise
        time.sleep(min(2**attempt, 8))
    raise RuntimeError(f"LLM call failed: {last_error}")


def _read_streamed_completion(response, *, started, timeout_seconds):
    """Collect content deltas only, rejecting interrupted or failed streams.

    Gateway heartbeats and reasoning deltas keep the connection active without
    becoming scientific JSON. A terminal marker and finish reason are both
    required, so a disconnected response cannot be repaired into a success.
    """
    chunks, usage, model, finish_reason = [], {}, None, None
    event_lines, done = [], False

    def consume(lines):
        nonlocal usage, model, finish_reason, done
        data = "\n".join(line[5:].lstrip(" ") for line in lines if line.startswith("data:"))
        if not data:
            return
        if data.strip() == "[DONE]":
            done = True
            return
        event = json.loads(data)
        if event.get("error"):
            raise ConnectionError("LLM streaming endpoint returned an error")
        model = event.get("model") or model
        usage = event.get("usage") or usage
        for choice in event.get("choices") or []:
            if choice.get("index", 0) != 0:
                continue
            delta = choice.get("delta") or {}
            content = delta.get("content")
            if content:
                if not isinstance(content, str):
                    raise ValueError("LLM streaming content must be text")
                chunks.append(content)
            if choice.get("finish_reason") is not None:
                finish_reason = choice["finish_reason"]

    for raw_line in response:
        if time.monotonic() - started > timeout_seconds:
            raise TimeoutError("LLM streaming request exceeded its time limit")
        line = raw_line.decode("utf-8").rstrip("\r\n")
        if line:
            event_lines.append(line)
        else:
            consume(event_lines)
            event_lines = []
            if done:
                break
    if event_lines and not done:
        consume(event_lines)
    if not done or finish_reason is None:
        raise ConnectionError("LLM stream ended before completion")
    return {"model": model, "usage": usage, "choices": [
        {"message": {"content": "".join(chunks)}, "finish_reason": finish_reason}
    ]}


def _parse_json_object(content: str) -> dict[str, Any]:
    cleaned = content.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    try:
        value = json.loads(cleaned)
    except json.JSONDecodeError:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start < 0:
            raise
        candidate = cleaned[start : end + 1] if end > start else cleaned[start:]
        try:
            value = json.loads(candidate)
        except json.JSONDecodeError:
            value = repair_json(candidate, return_objects=True)
    if not isinstance(value, dict):
        raise ValueError("LLM response must be one JSON object")
    return value
