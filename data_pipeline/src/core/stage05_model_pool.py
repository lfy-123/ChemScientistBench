"""Stage05 model-pool compatibility API and scientific checkpoint identity."""
from src.core.paper_model_pool import PaperModelPool, validate_model_pool as validate_model_pool
from src.contracts import canonical_hash
from src.core.toolbox_scope import research_inventory

ROLES = ("stage05_boundary_reviewer", "stage05_feasibility_judge")


class Stage05ModelPool(PaperModelPool):
    pass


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

