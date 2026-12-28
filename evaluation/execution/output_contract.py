"""Freeze the public output contract and use it consistently at finalization."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from chemistry_toolbox.src.output_contract import public_path, validate_output_contract
from .recovery import runner_store


def prepare_public_output_contract(workspace):
    """Expose this runner protocol's report requirement before freezing inputs."""
    path = public_path(workspace, "submission_schema.json")
    contract = json.loads(path.read_bytes())
    if contract.get("report_file", "report/report.md") != "report/report.md":
        raise ValueError("Task report_file conflicts with the public benchmark report protocol")
    contract["report_file"] = "report/report.md"
    contract["framework_requirements_source"] = "benchmark-report-protocol-v1"
    path.write_text(json.dumps(contract, ensure_ascii=False, indent=2) + "\n")


def freeze_public_output_contract(runner):
    path = public_path(runner.workspace, "submission_schema.json")
    payload = path.read_bytes()
    runner_store(runner).put_record("frozen", "output_contract", {
        "text": payload.decode("utf-8"),
        "sha256": hashlib.sha256(payload).hexdigest(),
    }, immutable=True)


def validate_submission(runner):
    return validate_saved_submission(runner.workspace)


def validate_saved_submission(workspace):
    workspace = Path(workspace)
    from chemistry_toolbox.mcp.execution_store import ExecutionStore
    store = ExecutionStore.open_existing(workspace)
    frozen = store.get_record("frozen", "output_contract") if store else None
    if not frozen:
        raise ValueError("Missing frozen submission contract")
    payload = frozen["text"].encode("utf-8")
    result = validate_output_contract(workspace, payload)
    try:
        path = public_path(workspace, "submission_schema.json")
        current = path.read_bytes() if path.is_file() else None
        matches = current == payload
    except (OSError, ValueError):
        matches = False
    if not matches:
        result["errors"].append({"code": "public_contract_modified", "file": "submission_schema.json",
                                 "message": "Workspace contract differs from the frozen public contract"})
        result.update(valid=False, status="invalid_request", error_count=result["error_count"] + 1)
    return {**result, "contract_source": "frozen_public_contract", "workspace_contract_matches": matches}
