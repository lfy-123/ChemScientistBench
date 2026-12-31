"""Check, complete and export ChemScientistBench evaluations."""

import os
import re

SCHEMA = "chemscientistbench.submission.v1"
OFFICIAL_JUDGES = ("gpt-6.1-sol", "deepseek-v4.1-flash", "qwen4-max")
PROVIDERS = ("GPT", "DEEPSEEK", "QWEN")
JUDGES = tuple(os.environ.get(f"CSB_JUDGE_{p}_MODEL_NAME") or default
               for p, default in zip(PROVIDERS, OFFICIAL_JUDGES))
if len(set(JUDGES)) != 3 or any(not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", m) for m in JUDGES):
    raise ValueError("Set three different, valid judge model names")
ROUNDS = 3
