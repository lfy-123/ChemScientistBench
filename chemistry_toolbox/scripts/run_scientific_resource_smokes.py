#!/usr/bin/env python3
"""Run the retained ORCA molecular smoke cases."""

from __future__ import annotations

import argparse
import os
import sys
import tempfile
import time
from pathlib import Path
from typing import Any


TOOLBOX_ROOT = Path(__file__).resolve().parents[1]
ROOT = TOOLBOX_ROOT.parent
SOURCE_ROOT = TOOLBOX_ROOT / "src"
for path in (SOURCE_ROOT, ROOT):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from chemistry_toolbox.src.service import execute_action
from chemistry_toolbox.scripts.verify_toolbox import write_smoke_report


STATUS_PATH = TOOLBOX_ROOT / "evidence" / "status" / "scientific_resource_smoke_status.json"


WATER_STRUCTURE = {
    "atoms": [
        {"element": "O", "position_angstrom": [0.0, 0.0, 0.0]},
        {"element": "H", "position_angstrom": [0.0, 0.80, 0.62]},
        {"element": "H", "position_angstrom": [0.0, -0.80, 0.62]},
    ],
    "pbc": [False, False, False],
    "charge": 0,
    "multiplicity": 1,
}


def request_cases() -> list[tuple[str, str, dict[str, Any]]]:
    method = {"method": "HF", "basis": "STO-3G"}
    return [
        (
            "orca_6_1_1_openmpi418_water_energy_pal2",
            "calculate_energy",
            {
                "backend_id": "orca",
                "inputs": {"structure": WATER_STRUCTURE},
                "method_spec": method,
                "action_settings": {},
                "resource_limits": {"cpu_cores": 2},
            },
        ),
        (
            "orca_6_1_1_water_hessian",
            "calculate_hessian",
            {
                "backend_id": "orca",
                "inputs": {"structure": WATER_STRUCTURE},
                "method_spec": method,
                "action_settings": {},
                "resource_limits": {"cpu_cores": 1},
            },
        ),
        (
            "orca_6_1_1_water_geometry_optimization",
            "optimize_geometry",
            {
                "backend_id": "orca",
                "inputs": {"structure": WATER_STRUCTURE},
                "method_spec": method,
                "action_settings": {
                    "optimization_convergence": "Tight",
                    "max_steps": 50,
                },
                "resource_limits": {"cpu_cores": 1},
            },
        ),
        (
            "orca_6_1_1_water_dipole",
            "calculate_dipole_moment",
            {
                "backend_id": "orca",
                "inputs": {"structure": WATER_STRUCTURE},
                "method_spec": method,
                "action_settings": {},
                "resource_limits": {"cpu_cores": 1},
            },
        ),
    ]


def compact_result(value: Any) -> Any:
    if not isinstance(value, dict):
        return value
    allowed = {
        "energy",
        "unit",
        "converged",
        "structure",
        "dipole",
        "energy_hartree",
        "energy_unit",
        "optimization_convergence",
        "raw_hessian_path",
    }
    result = {key: item for key, item in value.items() if key in allowed}
    matrix = value.get("matrix")
    if isinstance(matrix, list) and matrix and isinstance(matrix[0], list):
        result["matrix_shape"] = [len(matrix), len(matrix[0])]
        result["matrix_max_abs"] = max(
            abs(float(item)) for row in matrix for item in row
        )
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=STATUS_PATH,
        help="Status JSON destination.",
    )
    args = parser.parse_args(argv)
    with tempfile.TemporaryDirectory(prefix="researchchem-resource-smoke-") as temporary:
        workspace = Path(temporary)
        os.environ["RESEARCHCHEMBENCH_WORKSPACE"] = str(workspace)
        results = []
        for case_id, action_id, request in request_cases():
            started = time.monotonic()
            response = execute_action(action_id, request)
            results.append(
                {
                    "case_id": case_id,
                    "action": action_id,
                    "backend": request["backend_id"],
                    "backend_version": response.get("backend_version"),
                    "status": response["status"],
                    "elapsed_seconds": round(time.monotonic() - started, 6),
                    "result": compact_result(response.get("result")),
                    "error": response.get("error"),
                    "warnings": response.get("warnings", []),
                    "parallel_processes": (response.get("provenance") or {}).get(
                        "parallel_processes"
                    ),
                    "resource_refs": (response.get("provenance") or {}).get(
                        "agent_selected_resource_refs", []
                    ),
                }
            )
    return write_smoke_report(args.output, results)


if __name__ == "__main__":
    raise SystemExit(main())
