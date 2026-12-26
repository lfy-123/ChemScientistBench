"""Typed atomic adapter for the operator-provided Gaussian runtime."""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any

from .source_geometry import structure_snapshot

from .common import (
    atoms_and_coordinates,
    command_artifacts,
    failed,
    output_directory,
    partial_success,
    relative_workspace_path,
    request_parts,
    run_external,
    structure_dict,
    success,
    unavailable,
    unsupported,
)


_FLOAT = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[DdEe][-+]?\d+)?"
_PERIODIC_SYMBOLS = (
    "",
    "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca",
    "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn",
    "Ga", "Ge", "As", "Se", "Br", "Kr", "Rb", "Sr", "Y", "Zr",
    "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd", "In", "Sn",
    "Sb", "Te", "I", "Xe", "Cs", "Ba", "La", "Ce", "Pr", "Nd",
    "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb",
    "Lu", "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au", "Hg",
    "Tl", "Pb", "Bi", "Po", "At", "Rn", "Fr", "Ra", "Ac", "Th",
    "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm",
    "Md", "No", "Lr", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds",
    "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og",
)


def _safe_keyword(value: Any, name: str, pattern: str = r"[A-Za-z0-9+*(),./_=-]+") -> str:
    text = str(value).strip()
    if not text or not re.fullmatch(pattern, text):
        raise ValueError(f"{name} contains unsupported characters")
    return text


def _gaussian_scf_or_dft_method(value: Any) -> str:
    method = _safe_keyword(value, "Gaussian method")
    unsupported_fragments = (
        "MP2", "MP3", "MP4", "CCSD", "QCISD", "CASSCF", "CASPT",
        "CISD", "EOM", "B2PLYP", "DSD", "CBS-", "G4", "W1",
    )
    if any(fragment in method.upper() for fragment in unsupported_fragments):
        raise ValueError(
            "The Gaussian adapter currently reports SCF/DFT total energies only; "
            "correlated/composite methods are not accepted until their energies have a typed parser"
        )
    return method


def _gaussian_optimization_convergence(value: Any) -> str:
    """Return a canonical Gaussian Opt convergence keyword.

    pysisyphus uses labels such as ``gau`` and ``gau_loose``. Passing those
    labels through to Gaussian produces an invalid route and can make the
    licensed executable abort with a core dump instead of a useful input
    error, so keep this backend boundary deliberately strict.
    """

    text = _safe_keyword(
        value,
        "Gaussian optimization convergence",
        r"[A-Za-z0-9_-]+",
    )
    canonical = {
        "loose": "Loose",
        "tight": "Tight",
        "verytight": "VeryTight",
    }
    try:
        return canonical[text.casefold()]
    except KeyError as exc:
        raise ValueError(
            "Gaussian optimization_convergence must be Loose, Tight, or VeryTight"
        ) from exc


def _molecular_structure(value: Any) -> tuple[dict[str, Any], list[str], list[list[float]]]:
    structure = structure_dict(value)
    if any(bool(flag) for flag in structure.get("pbc", [])):
        raise ValueError("The Gaussian adapter requires a non-periodic structure")
    symbols, coordinates = atoms_and_coordinates(structure)
    return structure, symbols, coordinates


def _render_gaussian(
    action_id: str,
    structure_value: Any,
    method: dict[str, Any],
    settings: dict[str, Any],
    resource_limits: dict[str, Any] | None = None,
) -> str:
    """Render one bounded Gaussian job without accepting an arbitrary route deck."""

    structure, symbols, coordinates = _molecular_structure(structure_value)
    method_name = _gaussian_scf_or_dft_method(method["method"])
    basis = _safe_keyword(method["basis"], "Gaussian basis")
    if action_id == "optimize_geometry":
        max_steps = int(settings["max_steps"])
        if max_steps < 1:
            raise ValueError("Gaussian max_steps must be positive")
        task_keyword = (
            "Opt=("
            + _gaussian_optimization_convergence(
                settings["optimization_convergence"]
            )
            + f",MaxCycles={max_steps})"
        )
    elif action_id == "calculate_excited_states":
        from ..gaussian_contract import gaussian_excited_keyword, validate_gaussian_excited_request
        validate_gaussian_excited_request(structure, method, settings)
        task_keyword = gaussian_excited_keyword(method, settings)
    else:
        task_keyword = {
            "calculate_energy": "SP",
            "calculate_hessian": "Freq",
            "calculate_dipole_moment": "SP",
        }[action_id]
    scf_keyword = _safe_keyword(
        settings["scf_convergence"],
        "Gaussian SCF convergence",
        r"[A-Za-z0-9_-]+",
    )
    route = [f"{method_name}/{basis}", task_keyword, f"SCF={scf_keyword}"]
    if method.get("dispersion") is not None:
        from ..gaussian_contract import validate_gaussian_dispersion
        route.append(validate_gaussian_dispersion(method["dispersion"]))
    if method.get("solvation_model") is not None:
        model = str(method["solvation_model"]).strip().casefold()
        model_keyword = {"pcm": "PCM", "cpcm": "CPCM", "smd": "SMD"}.get(model)
        if model_keyword is None:
            raise ValueError("Gaussian solvation_model must be pcm, cpcm, or smd")
        if not method.get("solvent"):
            raise ValueError("Gaussian solvation_model requires method_spec.solvent")
        solvent = _safe_keyword(
            method["solvent"],
            "Gaussian solvent",
            r"[A-Za-z0-9_.+-]+",
        )
        route.append(f"SCRF=({model_keyword},Solvent={solvent})")
    limits = resource_limits or {}
    cores = max(1, int(limits.get("cpu_cores") or 1))
    memory_mb = max(128, int(limits.get("memory_mb") or 1000))
    charge = int(method.get("charge", structure.get("charge", 0)))
    multiplicity = int(method.get("multiplicity", structure.get("multiplicity", 1)))
    if multiplicity < 1:
        raise ValueError("Gaussian multiplicity must be at least one")
    lines = [
        "%Chk=job.chk",
        f"%NProcShared={cores}",
        f"%Mem={memory_mb}MB",
        "#P " + " ".join(route),
        "",
        "ChemScientistBench typed atomic action",
        "",
        f"{charge} {multiplicity}",
    ]
    lines.extend(
        f"{symbol} {row[0]:.12f} {row[1]:.12f} {row[2]:.12f}"
        for symbol, row in zip(symbols, coordinates)
    )
    lines.extend(["", ""])
    return "\n".join(lines)


def _parse_gaussian_energy(text: str) -> float | None:
    matches = re.findall(rf"SCF Done:\s+E\([^\n=]+\)\s*=\s*({_FLOAT})", text)
    return float(matches[-1].replace("D", "E")) if matches else None


def _parse_gaussian_dipole(text: str) -> list[float] | None:
    matches = re.findall(
        rf"Dipole moment \(field-independent basis, Debye\):\s*\n\s*"
        rf"X=\s*({_FLOAT})\s+Y=\s*({_FLOAT})\s+Z=\s*({_FLOAT})",
        text,
    )
    if not matches:
        return None
    return [float(value.replace("D", "E")) for value in matches[-1]]


def _parse_gaussian_geometry(text: str, symbols: list[str]) -> dict[str, Any] | None:
    lines = text.splitlines()
    blocks: list[list[list[float]]] = []
    for index, line in enumerate(lines):
        if "Standard orientation:" not in line and "Input orientation:" not in line:
            continue
        cursor = index + 1
        separators = 0
        while cursor < len(lines):
            if set(lines[cursor].strip()) == {"-"}:
                separators += 1
                cursor += 1
                if separators == 2:
                    break
            else:
                cursor += 1
        coordinates: list[list[float]] = []
        while cursor < len(lines):
            stripped = lines[cursor].strip()
            if set(stripped) == {"-"}:
                break
            parts = stripped.split()
            if len(parts) >= 6 and parts[0].isdigit():
                try:
                    coordinates.append([float(parts[3]), float(parts[4]), float(parts[5])])
                except ValueError:
                    coordinates = []
                    break
            cursor += 1
        if len(coordinates) == len(symbols):
            blocks.append(coordinates)
    if not blocks:
        return None
    return {
        "atoms": [
            {"element": symbol, "position_angstrom": row}
            for symbol, row in zip(symbols, blocks[-1])
        ],
        "pbc": [False, False, False],
    }


def _parse_gaussian_fchk_hessian(path: Path, expected_dimension: int) -> list[list[float]] | None:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    values: list[float] = []
    count = None
    for index, line in enumerate(lines):
        if not line.startswith("Cartesian Force Constants"):
            continue
        match = re.search(r"N=\s*(\d+)", line)
        if not match:
            return None
        count = int(match.group(1))
        for following in lines[index + 1 :]:
            for token in following.split():
                try:
                    values.append(float(token.replace("D", "E")))
                except ValueError:
                    break
                if len(values) == count:
                    break
            if len(values) == count:
                break
        break
    expected_count = expected_dimension * (expected_dimension + 1) // 2
    if count != expected_count or len(values) != expected_count:
        return None
    matrix = [[0.0 for _ in range(expected_dimension)] for _ in range(expected_dimension)]
    cursor = 0
    for row in range(expected_dimension):
        for column in range(row + 1):
            matrix[row][column] = values[cursor]
            matrix[column][row] = values[cursor]
            cursor += 1
    return matrix


def _gaussian_hessian_structure(path: Path, structure: Any) -> dict[str, Any]:
    text = path.read_text()
    arrays = {}
    for field in ("Atomic numbers", "Current cartesian coordinates"):
        match = re.search(r"^" + field + r"\s+[IR]\s+N=\s*(\d+)\s*\n", text, re.M)
        if match is None:
            raise ValueError(f"Gaussian Hessian checkpoint lacks {field}")
        count = int(match.group(1))
        try:
            arrays[field] = [float(x.replace("D", "E")) for x in text[match.end():].split()[:count]]
        except ValueError as exc:
            raise ValueError(f"Incomplete Gaussian checkpoint {field}") from exc
    numbers = arrays["Atomic numbers"]
    coordinates = arrays["Current cartesian coordinates"]
    if len(coordinates) != 3 * len(numbers):
        raise ValueError("Gaussian Hessian checkpoint geometry has the wrong dimension")
    state = dict(structure_dict(structure))
    for name in ("Charge", "Multiplicity"):
        match = re.search(r"^" + name + r"\s+I\s+(-?\d+)\s*$", text, re.M)
        if match is None:
            raise ValueError(f"Gaussian Hessian checkpoint lacks {name}")
        state[name.lower()] = int(match.group(1))
    return structure_snapshot(state, symbols=[_PERIODIC_SYMBOLS[int(z)] for z in numbers],
                              positions=[[x * 0.529177210903 for x in coordinates[i:i + 3]]
                                         for i in range(0, len(coordinates), 3)])


def gaussian(action_id: str, request: dict[str, Any]) -> dict[str, Any]:
    inputs, method, settings = request_parts(request)
    structure, symbols, _coordinates = _molecular_structure(inputs["structure"])
    directory = output_directory(action_id, "gaussian")
    scratch_directory = (Path("/scratch") / directory.name
                         if os.environ.get("GAUSS_SCRDIR") == "/scratch" else directory / "scratch")
    scratch_directory.mkdir()
    input_path = directory / "job.gjf"
    input_path.write_text(
        _render_gaussian(
            action_id,
            structure,
            method,
            settings,
            dict(request.get("resource_limits") or {}),
        ),
        encoding="utf-8",
    )
    completed = run_external(
        executable="g16",
        environment_variable="CHEMGRAPH_GAUSSIAN_COMMAND",
        arguments=[],
        directory=directory,
        stdin_text=input_path.read_text(encoding="utf-8"),
        timeout_seconds=int(request.get("resource_limits", {}).get("walltime_seconds", 86400)),
        environment_overrides={"GAUSS_SCRDIR": str(scratch_directory)},
    )
    output_path = directory / "job.log"
    output_path.write_text(completed["stdout"], encoding="utf-8")
    (directory / "job.err").write_text(completed["stderr"], encoding="utf-8")
    if not completed["available"]:
        return unavailable(
            completed["stderr"],
            install="Place the licensed Gaussian 16 distribution in .cache/software/installations/gaussian/g16.",
        )
    if completed["returncode"] != 0 or "Normal termination of Gaussian 16" not in completed["stdout"]:
        from .common import external_failure
        raise external_failure(completed, directory, "Gaussian", log_names=("job.log", "job.err"),
                               message="Gaussian failed or did not terminate normally")
    version_match = re.search(r"Gaussian 16, Revision\s+([^,\s]+)", completed["stdout"])
    backend_version = f"16 {version_match.group(1)}" if version_match else "16"
    energy = _parse_gaussian_energy(completed["stdout"])
    if energy is None:
        raise RuntimeError("Could not parse Gaussian SCF/DFT energy")
    output_file = relative_workspace_path(output_path)
    if action_id == "calculate_energy":
        result = {"energy": energy, "unit": "hartree", "output_file": output_file}
    elif action_id == "calculate_excited_states":
        from .gaussian_excited import parse_gaussian_excited_states
        try:
            result, issues = parse_gaussian_excited_states(
                completed["stdout"], number_of_states=settings["number_of_states"],
                spin_symmetry=str(settings["spin_symmetry"]).strip().lower(), output_file=output_file,
            )
        except ValueError as exc:
            response = failed(str(exc), code="output_parse_failed")
            response["error"]["evidence"] = [{"path": output_file}]
            response.update(backend_version=backend_version, provenance={"command": completed["command"]})
            return response
        result.update(excited_state_method=str(method["excited_state_method"]).strip().lower(), ground_state_energy_hartree=energy)
        if issues:
            return partial_success(result, artifact_files=command_artifacts(directory), backend_version=backend_version,
                                   warnings=issues, provenance={"command": completed["command"]})
    elif action_id == "calculate_dipole_moment":
        dipole = _parse_gaussian_dipole(completed["stdout"])
        if dipole is None:
            raise RuntimeError("Could not parse Gaussian dipole moment")
        result = {
            "dipole": dipole,
            "unit": "debye",
            "energy_hartree": energy,
            "output_file": output_file,
        }
    elif action_id == "optimize_geometry":
        geometry = _parse_gaussian_geometry(completed["stdout"], symbols)
        if geometry is None:
            raise RuntimeError("Could not parse Gaussian optimized geometry")
        converged = "Optimization completed." in completed["stdout"]
        result = {
            "structure": geometry,
            "converged": converged,
            "energy": energy,
            "energy_unit": "hartree",
            "output_file": output_file,
        }
        if not converged:
            return partial_success(
                result,
                artifact_files=command_artifacts(directory),
                backend_version=backend_version,
                provenance={"command": completed["command"]},
                warnings=["Gaussian ended normally, but the geometry optimization did not converge."],
            )
    elif action_id == "calculate_hessian":
        checkpoint = directory / "job.chk"
        formatted = directory / "job.fchk"
        if not checkpoint.is_file():
            raise RuntimeError("Gaussian frequency calculation produced no checkpoint")
        formchk = run_external(
            executable="formchk",
            environment_variable="CHEMGRAPH_GAUSSIAN_FORMCHK_COMMAND",
            arguments=[str(checkpoint), str(formatted)],
            directory=directory,
            timeout_seconds=int(request.get("resource_limits", {}).get("walltime_seconds", 86400)),
        )
        (directory / "formchk.stdout.log").write_text(formchk["stdout"], encoding="utf-8")
        (directory / "formchk.stderr.log").write_text(formchk["stderr"], encoding="utf-8")
        matrix = (
            _parse_gaussian_fchk_hessian(formatted, 3 * len(symbols))
            if formchk["available"] and formchk["returncode"] == 0 and formatted.is_file()
            else None
        )
        result = {
            "matrix": matrix,
            "unit": "hartree/bohr^2",
            "energy_hartree": energy,
            "raw_hessian_path": relative_workspace_path(formatted) if formatted.is_file() else None,
            "output_file": output_file,
        }
        if matrix is None:
            return partial_success(
                result,
                artifact_files=command_artifacts(directory),
                backend_version=backend_version,
                provenance={"command": completed["command"], "formchk_command": formchk["command"]},
                warnings=["Gaussian completed, but the formatted checkpoint Hessian could not be parsed."],
            )
        result["source_structure"] = _gaussian_hessian_structure(formatted, structure)
    else:
        return unsupported(f"Gaussian does not implement {action_id}")
    return success(
        result,
        artifact_files=command_artifacts(directory),
        backend_version=backend_version,
        provenance={"command": completed["command"]},
    )
