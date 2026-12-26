## Scientific question
What electronic explanation accounts for the solution absorption of the two supplied organoboron dyes and its response to changing chloroform to methanol? Determine which effects of methoxy substitution and solvent the molecular calculations support, and how accurately the model describes the observed bands.

## Input files
- `data/objects.json` gives complete atom-indexed graphs of neutral singlet dye1 (C23H20BNO3) and dye2 (C24H22BNO4). Both retain the 3,5-dimethylphenyl group bonded to boron; dye2 has the additional mapped methoxy substituent.
- `data/observations.json` gives measured absorption bands in CHCl3 and MeOH, with measurement limitations. These are known observations to explain.

## Scope
Study the intact dyes and their molecular solution absorption. Declare the geometry, solvent representation and excited-state/band correspondence used. Distinguish vertical transition energies from measured absorption maxima. Choose the calculation and analysis methods independently. The two solvents differ in polarity, specific solvation and viscosity; their comparison alone cannot identify viscosity as the cause. Photobleaching, hydrolytic lifetime, cell staining and biological efficacy are outside scope.

## Required results
1. Assign the electronic character and participating molecular regions of each dye's low-energy absorption from actual excitation evidence.
2. Explain the substitution-dependent difference between corresponding low-energy absorptions using calculated energies and electronic distributions.
3. For each dye, calculate its absorption response to changing solvent and explain what differential electronic/solvation effects account for the supplied observations.
4. Quantitatively compare predicted transitions with the supplied bands and determine separately which relative changes and absolute band positions the model explains. Report residuals and justified assignment limitations.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` using `submission_schema.json` and `submission_guide.md`. Link the native inputs, outputs and analysis that support each final result. State identities, physical definitions, units, uncertainty and the limits of the modeled system. Use only the supplied public inputs and available tools; general scientific/software documentation is allowed. Private evaluation files and prior verification archives are not public resources.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
