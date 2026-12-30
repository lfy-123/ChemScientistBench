"""Scientific checkpoint identity for Stage05 screening."""
from src.contracts import canonical_hash
from src.core.toolbox_scope import research_inventory


def checkpoint_policy(config, upstream_hash):
    """Model-independent science identity for explicitly heterogeneous screening.

    Different models are intentionally accepted reviewers within this pool.
    Their provenance stays on each result. Changes to evidence, prompts,
    screening policy or catalogs still invalidate per-paper checkpoints.
    """
    from src.core.resume import stage_cache_inputs
    settings = {k: v for k, v in config.items() if k not in {"model_pool", "workers"}}
    return canonical_hash({
        "upstream_hash": upstream_hash, "settings": settings,
        "implementation": stage_cache_inputs()["stage05"],
        "toolbox": research_inventory()["inventory_hash"],
    })

