## Scientific question
What conformational organization of the specified tricyclic hydroxy-diketone accounts for its observed through-space proton correlation, and how strongly does that evidence support the proposed stereochemical structure?

## Input files
- `data/system.json`: complete chemical identities, supplied observations, conditions and the scientific question.

## Scope
Assess the specified candidate T with its supplied connectivity and four fixed tetrahedral configurations. These define the candidate, not its conformation or proof of the stereochemical assignment. Study conformational organization and compatibility with the qualitative methyl-to-diketone-ring NOE in CDCl3. Do not expand to identification among every stereoisomer, synthesis, reaction mechanisms or quantitative NOE intensities.

## Required results
Determine the conformational organization of candidate T that is supported by the calculations and explain its compatibility with the observed proton correlation. Establish the relative support for the proposed organization and the extent to which the combined molecular and experimental evidence supports the candidate, without treating compatibility as unique stereochemical proof.

Formulate the research approach yourself and select the hypotheses, models, calculations and analyses needed to answer the question within this scope. Support the final scientific account with actual computational evidence, consistent physical definitions and comparison conditions, and explicit assumptions and limitations.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` following `submission_schema.json` and `submission_guide.md`. Retain native computational evidence at its original workspace paths, including `outputs/execution_jobs/` where produced, and link it directly. Additional analysis may be stored under `code/`, `research/` or `outputs/`.
