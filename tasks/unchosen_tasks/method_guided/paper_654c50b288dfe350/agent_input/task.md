## Scientific question

Which carbonyl placement and absolute stereochemical assignment are supported for diapoterpene A, and what absolute stereochemical relationship between diapoterpenes A and B is supported by their solution spectra, within the molecular frameworks and relative configurations specified here?

## Input files

- `data/system.json`: complete chemical identities, supplied observations, conditions and the scientific question.

## Scope

Resolve the carbonyl placement and absolute stereochemical assignment of diapoterpene A and the absolute stereochemical relationship of diapoterpenes A and B within the atom-numbered neutral molecular frameworks and relative configurations in data/system.json. A has the two specified carbonyl-placement alternatives; the relative configuration of each sample is fixed only up to its own global inversion, and B's hand is not stipulated by A's. Use the supplied methanol-d4 NMR observations and methanol ECD observations at their stated level of information. The NMR peak lists do not supply a unique peak-to-atom assignment, and full digitized experimental spectra are unavailable. Choose and justify the physical models and computational comparisons; no particular spectral algorithm, conformer-search procedure or number of conformers is prescribed. Biosynthesis, bioactivity, reaction kinetics and new wet-laboratory measurements are outside scope.

## Required results

1. Determine A's carbonyl placement by comparing the admissible alternatives with the supplied solution NMR observations and actual calculated evidence. Establish how unresolved peak assignments and the adopted model treatment affect the discrimination and its strength; do not assume a unique supplied peak-to-atom assignment.
2. Determine A's absolute hand with an unambiguous atom-mapped spatial assignment supported against its inverse. Relate the calculated ECD features to both supplied spectral regions, and explain material agreement, discrepancies and the strength of the assignment within the available spectral information.
3. Establish B's absolute hand with evidence appropriate to its own framework, then determine its spatial relationship to A at corresponding centers. Distinguish spatial configuration from representation-dependent labels, and distinguish a supported relative relationship from full absolute anchoring.

Formulate the research approach yourself and select the hypotheses, models, calculations and analyses needed to answer the question within this scope. Support the final scientific account with actual computational evidence, consistent physical definitions and comparison conditions, and explicit assumptions and limitations.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission

Submit `report/results.json` and `report/report.md` following `submission_schema.json` and `submission_guide.md`. Retain native computational evidence at its original workspace paths, including `outputs/execution_jobs/` where produced, and link it directly. Additional analysis may be stored under `code/`, `research/` or `outputs/`.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
