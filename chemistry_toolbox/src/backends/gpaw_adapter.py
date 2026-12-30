"""GPAW adapter for molecular actions."""

from __future__ import annotations

from math import isclose
from typing import Any

from ..electronic_state import inherit_state
from .common import (
    ase_atoms,
    atoms_and_coordinates,
    command_artifacts,
    output_directory,
    partial_success,
    request_parts,
    structure_dict,
    structure_from_atoms,
    success,
)


MOLECULAR_ACTIONS = {"calculate_energy", "calculate_forces", "optimize_geometry"}


def _target_moment(structure: dict[str, Any]) -> int | None:
    if structure["electronic_state_sources"].get("multiplicity") in (None, "unspecified"):
        return None
    return structure["multiplicity"] - 1


def validate_molecular_input(value: Any, method: dict[str, Any]) -> dict[str, Any]:
    mode = str(method["mode"]).strip().lower()
    field = {"fd": "grid_spacing_angstrom", "lcao": "basis"}.get(mode)
    if not field:
        raise ValueError("GPAW mode must be fd or lcao")
    if method.get(field) is None:
        raise ValueError(f"GPAW {mode} mode requires method_spec.{field}")
    if "ecut_ev" in method or "k_points" in method:
        raise ValueError("GPAW molecular actions do not support ecut_ev or k_points")
    structure = structure_dict(value)
    structure = inherit_state(structure, structure, method)
    target = _target_moment(structure)
    if method["spin_polarized"]:
        moments = method.get("initial_magnetic_moments")
        if not isinstance(moments, list) or len(moments) != len(atoms_and_coordinates(structure)[0]):
            raise ValueError("spin-polarized GPAW requires one initial_magnetic_moments value per atom")
        if target is not None and not isclose(abs(sum(map(float, moments))), target, abs_tol=1e-6):
            raise ValueError(f"GPAW requires abs(sum(initial_magnetic_moments)) = multiplicity - 1 = {target}")
    elif target:
        raise ValueError("GPAW requires spin_polarized=true for multiplicity greater than 1")
    pbc = structure.get("pbc", False)
    if any(pbc if isinstance(pbc, (list, tuple)) else [pbc]):
        raise ValueError("GPAW molecular actions require non-periodic input")
    return structure


def _calculator(request: dict[str, Any], directory, atoms):
    from gpaw import FermiDirac, GPAW

    _inputs, method, settings = request_parts(request)
    mode_name = str(method["mode"]).strip().lower()
    keyword: dict[str, Any] = {
        "xc": str(method["xc"]),
        "txt": str(directory / "gpaw.txt"),
        "convergence": {"energy": float(settings.get("scf_energy_convergence_ev", 1e-5))},
        "maxiter": int(settings.get("max_scf_cycles", 200)),
        "charge": atoms.info["charge"],
        "spinpol": method["spin_polarized"],
    }
    if mode_name == "fd":
        keyword.update(mode="fd", h=float(method["grid_spacing_angstrom"]))
    else:
        keyword.update(mode="lcao", basis=str(method["basis"]))
    width = method.get("occupations_width_ev")
    fixed = method["spin_polarized"] and _target_moment(atoms.info) is not None
    if fixed or width is not None:
        keyword["occupations"] = FermiDirac(float(width or 0.0), fixmagmom=fixed)
    if method.get("setups") is not None:
        keyword["setups"] = method["setups"]
    if method["spin_polarized"]:
        atoms.set_initial_magnetic_moments([float(value) for value in method["initial_magnetic_moments"]])
    return GPAW(**keyword), mode_name


def execute(action_id: str, request: dict[str, Any]) -> dict[str, Any]:
    import gpaw
    import numpy as np

    if action_id not in MOLECULAR_ACTIONS:
        raise ValueError(f"GPAW does not implement {action_id}")
    inputs, method, settings = request_parts(request)
    atoms = ase_atoms(validate_molecular_input(inputs["structure"], method))
    vacuum = float(settings["vacuum_angstrom"])
    if vacuum <= 0:
        raise ValueError("vacuum_angstrom must be positive")
    atoms.center(vacuum=vacuum)
    directory = output_directory(action_id, "gpaw")
    calculator, mode_name = _calculator(request, directory, atoms)
    atoms.calc = calculator
    if action_id == "calculate_energy":
        result = {"energy": float(atoms.get_potential_energy()), "unit": "eV", "mode": mode_name, "atom_count": len(atoms)}
    elif action_id == "calculate_forces":
        result = {"forces": np.asarray(atoms.get_forces(), dtype=float).tolist(), "unit": "eV/angstrom", "energy_ev": float(atoms.get_potential_energy()), "atom_count": len(atoms)}
    elif action_id == "optimize_geometry":
        from ase.io import write
        from ase.optimize import BFGS, FIRE, LBFGS
        optimizer_name = str(settings["optimizer"]).strip().lower()
        optimizer_class = {"bfgs": BFGS, "lbfgs": LBFGS, "fire": FIRE}.get(optimizer_name)
        if optimizer_class is None:
            raise ValueError("optimizer must be bfgs, lbfgs, or fire")
        optimizer = optimizer_class(atoms, logfile=str(directory / "optimization.log"), trajectory=str(directory / "optimization.traj"))
        converged = bool(optimizer.run(fmax=float(settings["force_threshold_ev_per_angstrom"]), steps=int(settings["max_steps"])))
        write(str(directory / "optimized.extxyz"), atoms)
        result = {"structure": structure_from_atoms(atoms), "converged": converged, "energy": float(atoms.get_potential_energy()), "energy_unit": "eV", "optimizer": optimizer_name, "relax_cell": False}
        if not converged:
            return partial_success(result, artifact_files=command_artifacts(directory), backend_version=getattr(gpaw, "__version__", None), warnings=["GPAW optimization reached its step limit before convergence."])
    return success(result, artifact_files=command_artifacts(directory), backend_version=getattr(gpaw, "__version__", None))
