# Submission guide

Submit `report/results.json` and `report/report.md` following `submission_schema.json`. Use stable IDs to link hypotheses, investigations, evidence and conclusions. Every investigation/evidence/conclusion link must resolve to the corresponding submitted record. In the readable report present the final scientific account, supporting calculations, model assumptions, uncertainties and actual resource use.

Keep native inputs, outputs and logs at their original workspace paths, including `outputs/execution_jobs/<job_id>/` where produced. Reference these paths directly; no duplicate copy into `research/` is required. Additional analysis may be stored in `code/`, `research/` or `outputs/`. Use safe workspace-relative artifact paths and list referenced artifacts in `reproducibility.artifact_index`; preserve molecule, state and atom mappings. Do not use absolute or parent-traversing paths or links escaping the workspace.

For each investigation record its purpose, chosen method, actual outcome, execution status and resulting scientific decision. Record physical definitions, units and conditions for numerical evidence. State unavailable results and their reasons honestly; preserve failed attempts and error logs. Do not fabricate results or supply private chain of thought. There is no fixed number of hypotheses or investigations; use the available tools and resources to answer the defined question.

The framework records whole-run completion. Do not put `status`, `completion_status`, `research_status` or `question_status` at the result root. Individual computational records retain their own execution status and scientific uncertainties.

Record the relevant emission estimate in `evidence[].quantities`, with eV and nm entries, emitting species/state, excited-state geometry and solvent/energy-reference definitions. Link the native excited-state evidence and any conversion analysis through the existing investigation/evidence fields; compare with the MeCN fluorescence observation in the conclusion and report. Retain gas-phase/solution and endpoint-certification limitations. No new top-level JSON fields are required.
