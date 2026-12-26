## Scientific question

Which electronic-structure properties and molecular structure–property relationships explain the observed local ring selectivity of hydroperoxide (R,E)-4 under the supplied nonenzymatic NBS conditions? Use the observed cyclization of compound 7 under enzyme conditions as comparative context, and assess what this comparison can establish.

## Input files

`data/systems.json` contains the molecular graphs and reagent identities. `data/source_facts.json` and `data/observations.json` contain operations, conditions and experimental outcomes. The selected molecule is (R,E)-4.

## Scope

The NBS experiment used a mixture of hydroperoxides 3 and 4 in DCM; its reported 18% isolated yield belongs to that mixture. No numerical reaction temperature is supplied. Compound 7's product distribution was measured under enzyme conditions. Separate calculations on 7 are optional. The required scope is local molecular selectivity; the enzyme cycle and upstream photochemical preparation are excluded.

## Required results

Provide a quantitative, calculation-supported molecular explanation of the local ring selectivity. Identify the relevant molecular sites and competing ring outcomes, and connect your computed physical properties to the observed preference. Choose your models and computational methods; no fixed reaction sequence is prescribed.

Assess what the supplied structural and experimental comparisons imply about the origin of selectivity. Base this assessment on the actual molecular differences, your calculated evidence and the conditions of each experiment. Distinguish conclusions established by these comparisons from hypotheses they cannot resolve.

Report molecular identities, atom correspondence, charge/spin, quantity definitions, conditions, units, references and recoverable validity evidence. Keep supplied observations and your computed findings distinct, and state unresolved scientific questions.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission

Submit `report/results.json` and `report/report.md` following `submission_schema.json` and `submission_guide.md`. Retain and link the native calculation inputs, outputs, geometries and analyses at the evidence paths specified in the guide.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
