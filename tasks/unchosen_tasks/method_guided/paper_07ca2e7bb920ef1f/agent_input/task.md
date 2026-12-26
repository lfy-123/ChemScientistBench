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

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
