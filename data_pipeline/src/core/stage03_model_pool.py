"""Stage03 model scheduling without task design or toolbox decisions."""
from src.core.paper_model_pool import PaperModelPool
from src.contracts import canonical_hash


def science_config(config):
    return {k: v for k, v in config.items() if k not in {"model_pool", "workers"}}


def checkpoint_policy(config, upstream_hash):
    from src.core.resume import stage_cache_inputs
    return canonical_hash({"upstream_hash": upstream_hash, "settings": science_config(config),
                           "implementation": stage_cache_inputs()["stage03"]})


class Stage03ModelPool(PaperModelPool):
    stage = "stage03"
    roles = ("stage03_screening",)
    version = "stage03-paper-model-pool/v1"
    completed_decisions = {"pass_author_computation_screening", "needs_deep_parse",
                           "reject_no_author_computational_reference"}
    fail_when_unavailable = True
