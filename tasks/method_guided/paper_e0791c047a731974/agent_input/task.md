## Scientific question

What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2, and what does it establish about their triplet-energy compatibility with rubrene?

## Input files
- `data/problem_context.json` supplies the observed triplet-yield summaries, emission context, solution conditions and data limitations. These observations are facts to explain, not predictions to reproduce by quotation.
- The four `data/*_identity.json` files supply complete atom-indexed graphs, mapped SMILES, formulas and charges for IR780 (C36H44ClN2+), Cy1 (C34H38ClI2N2+), Cy2 (C27H29N2O2Se2+) and neutral rubrene (C42H28). Construct and justify geometries from these identities. Preserve the stereochemical specification in the mapped SMILES; atom-indexed tables identify atoms and connectivity, and omission of stereochemical fields from those tables does not remove the SMILES stereochemistry.

## Scope
Use the complete molecules without counterions. The experimental mixtures contain 10 μM sensitizer and 1.5 mM rubrene in argon-saturated chloroform. Relate molecular calculations to this context without treating them as measurements of the full solution system. The sensitizers also differ in molecular framework; they are not an otherwise identical atom-substitution series.

The question concerns low-lying molecular electronic states and donor–acceptor energy compatibility. Cy3, films, the full upconversion mechanism, absolute ISC or transfer rates and prediction of upconversion efficiency are outside the required results. Choose appropriate electronic models, state correspondence and heavy-element treatments. Explicit SOC calculations, ISC kinetics, new atom-substitution controls and transfer-rate calculations are not required.

## Required results
1. Establish a state-resolved energy diagram for each sensitizer: vertical S1, T1 and T2 excitation energies at its S0 minimum, in eV relative to the electronic S0 energy at that same geometry. Identify the states and distinguish these energies from relaxed triplet gaps and experimental absorption maxima.
2. Determine the electronic adiabatic T1 gap for each of the four molecules, in eV: the electronic energy difference between separately relaxed T1 and S0 minima in the same solvent treatment. Report this electronic quantity separately from any zero-point or thermal correction.
3. Using matched state energies and spatial electronic evidence, develop and test a molecular explanation of the observed sensitization contrast across all three sensitizers. Assess the relationships among energy separations, element-resolved participation in the relevant states and the supplied observations, and establish the explanatory reach of each relationship. Distinguish atomic identity from participation in an electronic state, and molecular electronic evidence from a calculated kinetic rate.
4. For each sensitizer, calculate the signed donor-minus-rubrene adiabatic triplet energy difference under matched definitions. Explain the resulting energy compatibility, compare the three margins, and assess the sensitivity of that conclusion to the energy convention and method limitations. State what the comparison can establish about transfer in solution; do not assume cancellation of donor and acceptor errors. A sensitivity range is not a total error bound: justify whether each margin is resolved or only conditionally compatible, using actual computed energies. Generic uncertainty without the donor/acceptor comparison does not answer the question.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` under the schema and guide. Link actual native calculations and reproducible analyses supporting the energy diagram, electronic explanation and donor–acceptor inference. State molecular identity, geometry, charge, state, solvent and energy reference for each result. A copied observation or target is not computational evidence; report unresolved results and their specific limitations.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
