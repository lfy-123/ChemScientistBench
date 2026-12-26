"""GPAW adapter for molecular actions."""

from __future__ import annotations

from typing import Any

from .common import (
    ase_atoms,
    command_artifacts,
    output_directory,
    partial_success,
    request_parts,
    structure_from_atoms,
    success,
)


MOLECULAR_ACTIONS = {"calculate_energy", "calculate_forces", "optimize_geometry"}


def _calculator(request: dict[str, Any], directory, atoms):
    from gpaw import FermiDirac, GPAW

    _inputs, method, settings = request_parts(request)
    mode_name = str(method["mode"]).strip().lower()
    if mode_name == "pw":
        raise ValueError("GPAW molecular actions support explicit fd or lcao mode, not pw mode")
    keyword: dict[str, Any] = {
        "xc": str(method["xc"]),
        "txt": str(directory / "gpaw.txt"),
        "convergence": {"energy": float(settings.get("scf_energy_convergence_ev", 1e-5))},
        "maxiter": int(settings.get("max_scf_cycles", 200)),
        "charge": float(method.get("charge", atoms.info.get("charge", 0))),
        "spinpol": bool(method["spin_polarized"]),
    }
    if mode_name == "fd":
        if "grid_spacing_angstrom" not in method:
            raise ValueError("GPAW fd mode requires method_spec.grid_spacing_angstrom")
        keyword.update(mode="fd", h=float(method["grid_spacing_angstrom"]))
    elif mode_name == "lcao":
        if "basis" not in method:
            raise ValueError("GPAW lcao mode requires method_spec.basis")
        keyword.update(mode="lcao", basis=str(method["basis"]))
    else:
        raise ValueError("GPAW mode must be fd or lcao")
    if method.get("occupations_width_ev") is not None:
        keyword["occupations"] = FermiDirac(float(method["occupations_width_ev"]))
    if method.get("setups") is not None:
        keyword["setups"] = method["setups"]
    if bool(method["spin_polarized"]):
        moments = method.get("initial_magnetic_moments")
        if not isinstance(moments, list) or len(moments) != len(atoms):
            raise ValueError("spin-polarized GPAW requires one initial_magnetic_moments value per atom")
        atoms.set_initial_magnetic_moments([float(value) for value in moments])
    return GPAW(**keyword), mode_name


def execute(action_id: str, request: dict[str, Any]) -> dict[str, Any]:
    import gpaw
    import numpy as np

    if action_id not in MOLECULAR_ACTIONS:
        raise ValueError(f"GPAW does not implement {action_id}")
    inputs, _method, settings = request_parts(request)
    atoms = ase_atoms(inputs["structure"])
    if any(bool(value) for value in atoms.pbc):
        raise ValueError("GPAW molecular actions require non-periodic input")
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
