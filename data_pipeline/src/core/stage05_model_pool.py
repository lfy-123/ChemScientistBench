"""Scientific checkpoint identity for Stage05 screening."""
from src.contracts import canonical_hash
from src.core.toolbox_scope import research_inventory


def checkpoint_policy(config, upstream_hash):
    """Model-independent science identity for explicitly heterogeneous screening.

    Different models are intentionally accepted reviewers within this pool.
    Their provenance stays on each result. Changes to evidence, prompts,
    screening policy or catalogs still invalidate per-paper checkpoints.
    """
    from src.stages.paper_screening import VERSION, EXTRACTION_PROMPT, REVIEW_PROMPT
    settings = {k: v for k, v in config.items() if k not in {"model_pool", "workers"}}
    return canonical_hash({
        "upstream_hash": upstream_hash, "contract_version": VERSION, "settings": settings,
        "prompts": [EXTRACTION_PROMPT, REVIEW_PROMPT],
        "toolbox": research_inventory()["inventory_hash"],
    })

