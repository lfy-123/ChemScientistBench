"""Stage03 model scheduling without task design or toolbox decisions."""
from src.core.paper_model_pool import PaperModelPool
from src.contracts import canonical_hash


def science_config(config):
    return {k: v for k, v in config.items() if k not in {"model_pool", "workers"}}


def checkpoint_policy(config, upstream_hash):
    from src.stages.paper_screening import STAGE03_VERSION, VERSION, EXTRACTION_PROMPT
    return canonical_hash({"upstream_hash": upstream_hash, "settings": science_config(config),
                           "contract_version": STAGE03_VERSION, "extraction_version": VERSION,
                           "prompt": EXTRACTION_PROMPT})


class Stage03ModelPool(PaperModelPool):
    stage = "stage03"
    roles = ("stage03_screening",)
    version = "stage03-paper-model-pool/v1"
    completed_decisions = {"pass_computational_question_candidate", "needs_deep_parse",
                           "reject_no_author_computational_reference"}
    fail_when_unavailable = True
