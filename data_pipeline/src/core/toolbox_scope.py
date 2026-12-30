"""Public chemistry capabilities available for Stage05 feasibility checks."""

from functools import cache
from pathlib import Path

from src.contracts import canonical_hash, read_json


@cache
def research_inventory() -> dict:
    inventory = read_json(Path(__file__).with_suffix(".json"))
    return {**inventory, "inventory_hash": canonical_hash(inventory)}
