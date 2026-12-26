# Submission guide

Submit `report/results.json` and `report/report.md` following `submission_schema.json`.

Retain native calculation evidence at its original workspace paths (including `outputs/execution_jobs/`) and link it directly. Store additional analysis under `code/`, `research/`, or `outputs/`.

No particular analysis directory is required. Retain and cite native evidence at its original workspace paths; code/, research/ and outputs/ remain optional locations for additional analysis, and no duplicate evidence copy is required.

Use stable IDs for hypotheses, investigations, evidence and conclusions. Every evidence/investigation link and conclusion/evidence link must resolve. List each referenced native artifact in `reproducibility.artifact_index` with a safe relative path. Preserve molecular identity, site mapping, state, units, conditions and quantity definitions. Use null with an explanation when a quantity is unavailable.

Record actual methods and outcomes without private chain of thought. No fixed hypothesis, conformer, tool or job count is required. Failed calculations must be identified with their real logs.

Evidence and appropriate validation are prerequisites for each claim. An established physically equivalent explanation may answer the question. Schema validation does not certify scientific correctness.
