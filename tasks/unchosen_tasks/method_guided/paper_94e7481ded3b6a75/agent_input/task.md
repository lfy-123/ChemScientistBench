## Scientific question
What molecular electronic behavior accounts for the supplied solution absorption and blue fluorescence of PBNA? Establish the relevant absorption and relaxed-emission evidence and relate the calculated state character to the observations, with consistent physical definitions and explicit model limitations.

## Input files
- `data/objects.json`: experimental N-hexyl PBNA, C34H42B2N2, neutral singlet, 80 atoms.
- `data/truncated_model.json`, `data/model_mapping.json` and `data/identity_provenance.json`: an optional N-methyl approximation and its identity mapping. These are unoptimized graphs, not validated conformers or electronic states.
- `data/observations.json`: absorption bands/onset, fluorescence bands and excitation wavelength in 10^-5 M dichloromethane at room temperature. These are observations to explain.

## Scope
The target is the molecular solution optical response of experimental N-hexyl PBNA. Choose and justify conformations, electronic states, methods and solvent treatment. A disclosed approximation is allowed if its evidence supports the claimed interpretation of the experimental molecule. Preserve the identity mapping and explain the limits of any approximation; a mandatory full/truncated two-model matrix or a conclusion about property-dependent truncation sensitivity is not required.

Distinguish orbital eigenvalues, vertical absorption, relaxed vertical emission, equilibrium endpoint E00 and measured fine-structured bands. A complete vibronic spectrum, other substituted BN-anthracenes, aggregates, AIE, crystal models, absolute rates and fluorescence quantum-yield prediction are outside scope. No author method, exact electronic root or exact wavelength match is prescribed.

## Required results
1. Calculate relevant solution absorption transitions and strengths. Determine their spatial electronic character and explain how the molecular electronic structure accounts for the supplied absorption observations; an orbital-energy gap or a copied experimental peak is insufficient.
2. Establish a relevant relaxed emitting state and its emission energy under explicit, consistent geometry, state and solvent definitions. Determine the emitting-state character from actual electronic evidence and use it to explain the supplied blue fluorescence. Distinguish a transition's spatial character from its energy or NTO occupation alone.
3. Relate the calculated optical quantities to the supplied bands and onset, identifying which observations the molecular account explains and which fine-structure or quantitative assignments remain unresolved. State the specific model and observable limitations supported by the calculations; numerical proximity alone does not identify the same observable.

Formulate the research approach yourself. Support the final conclusions with actual computational evidence and identify unresolved questions honestly. Continue the research until the required conclusions are supported or the specific remaining limitations have been established; do not submit planned calculations as completed research.

## Submission
Submit `report/results.json` and `report/report.md` following `submission_schema.json` and `submission_guide.md`, linked to actual native calculations, molecular identities and reproducible analyses. Use public inputs, available tools and general documentation. Private evaluator files and verification archives are not public resources.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
