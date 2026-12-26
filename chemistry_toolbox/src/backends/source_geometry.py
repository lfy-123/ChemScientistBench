"""Bind derived quantities to their actual, ordered calculation geometry."""
from __future__ import annotations

from typing import Any

from .common import atoms_and_coordinates, structure_dict


def structure_snapshot(value: Any, *, symbols=None, positions=None) -> dict[str, Any]:
    source = structure_dict(value)
    original_symbols, original_positions = atoms_and_coordinates(source)
    symbols = original_symbols if symbols is None else list(symbols)
    positions = original_positions if positions is None else positions
    if len(symbols) != len(positions):
        raise ValueError("Calculation source elements and coordinates must be aligned")
    result = {key: source[key] for key in
              ("charge", "multiplicity", "electronic_state_sources", "cell_angstrom", "pbc")
              if key in source}
    result["electronic_state_sources"] = {key: "calculation" for key in ("charge", "multiplicity") if key in result}
    result["atoms"] = [{"element": symbol, "position_angstrom": [float(x) for x in row]}
                       for symbol, row in zip(symbols, positions)]
    atoms_and_coordinates(result)
    return result


def require_same_structure(source: Any, supplied: Any, *, label: str) -> None:
    """Allow rounding and proper rigid motion, never infer an atom permutation."""
    import numpy as np

    source, supplied = structure_dict(source), structure_dict(supplied)
    source_symbols, source_positions = atoms_and_coordinates(source)
    symbols, positions = atoms_and_coordinates(supplied)
    if source_symbols != symbols:
        raise ValueError(f"{label}: atom counts, elements or atom ordering differ; use matching calculation outputs")
    for field in ("charge", "multiplicity"):
        known = all(field in item and item.get("electronic_state_sources", {}).get(field) != "legacy_default"
                    for item in (source, supplied))
        if known and source[field] != supplied[field]:
            raise ValueError(f"{label}: conflicting {field} ({source[field]} versus {supplied[field]})")
    a, b = np.asarray(source_positions), np.asarray(positions)
    if source.get("pbc", [False] * 3) != supplied.get("pbc", [False] * 3):
        raise ValueError(f"{label}: periodic boundary conditions differ")
    if any(source.get("pbc", [])):
        # A periodic cell fixes the Cartesian frame; do not rotate it implicitly.
        if not np.allclose(source["cell_angstrom"], supplied["cell_angstrom"], rtol=0, atol=1e-4):
            raise ValueError(f"{label}: periodic cells differ")
        difference = b - a
    else:
        a, b = a - a.mean(axis=0), b - b.mean(axis=0)
        u, _, vt = np.linalg.svd(b.T @ a)
        rotation = u @ np.diag([1., 1., np.linalg.det(u @ vt)]) @ vt
        difference = b @ rotation - a
    deviation = float(np.linalg.norm(difference, axis=1).max())
    if deviation > 1e-4:
        raise ValueError(f"{label}: geometry mismatch (maximum aligned displacement {deviation:.6g} angstrom); "
                         "use the source geometry or recompute for the intended structure")
