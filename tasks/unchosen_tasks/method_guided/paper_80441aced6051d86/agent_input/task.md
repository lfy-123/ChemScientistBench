## Scientific question
How do CB[7] and CB[8] change G1 organization relative to free association, and which simple explanations of their optical contrast can the calculated geometries and supplied observations exclude?

## Input files
- `data/g1_monomer_identity.json`, `CB7_identity.json` and `CB8_identity.json` provide complete atom-mapped molecular graphs.
- `data/observations.json` provides emission maxima, known host:guest compositions and conflicting concentration annotations.
- `data/problem_context.json` summarizes the environment and input limitations.

## Scope
Keep complete G1 (C34H28N2, +2), neutral CB[7]/CB[8] and the observed 1:1 CB7:G1 and 1:2 CB8:G1 compositions. Compare free monomer, free pair and both full host complexes in water; declare counterion and electronic-state treatment. NMR stoichiometry refers to D2O at 298 K and does not determine geometry. Candidate local geometries do not establish unique or dominant solution occupancy. Host emission annotations conflict: branch A labels G1 0.02 mM, branch B 0.50 mM for the same peaks. Preserve both, compare within a stated branch and do not treat them as independent series. Raw spectra and errors are unavailable. Competitive-topology free energies, full emissive-state/coupling calculations, CB[10] and new concentration measurements are not required.

## Required results
1. Determine the conformational/packing change between free monomer and free pair using mapped atom-defined descriptors.
2. Establish which guest regions occupy the cavity, portals or exterior in CB7:G1 and in CB8:G1(2), and the relative arrangement of the two CB8 guests.
3. Compare compactness and lateral displacement of the free and CB8-contained pairs with the same atom sets and definitions.
4. Use those structural findings and the within-branch optical contrast to assess a concentration-only explanation. State the supported molecular interpretation and its limits concerning solution occupancy, H/J coupling, charge-transfer dominance and emission kinetics.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` using `submission_schema.json` and `submission_guide.md`. Link numerical findings to actual native inputs/outputs and reproducible analysis, with identities, states, environments, physical definitions, units and relevant uncertainty. Evidence must establish the stated conclusions; missing work or failed convergence is not evidence of non-identifiability. Choose methods and evidence appropriate to your claims.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
