"""Prompt/version registry for the single proposed-mechanism pipeline.

Stage03 and Stage05 own their prompts in their mechanism modules.  This module
contains only the Stage02 screening version used in scientific fingerprints.
"""

STAGE02_EXPERIMENT_CLASSIFY_VERSION = "author-computation-stage02/classify/v2-general-chemistry-20261023"
STAGE02_EXPERIMENT_VERIFY_VERSION = "author-computation-stage02/verify/v2-general-chemistry-20261023"

__all__ = [
    "STAGE02_EXPERIMENT_CLASSIFY_VERSION",
    "STAGE02_EXPERIMENT_VERIFY_VERSION",
]
