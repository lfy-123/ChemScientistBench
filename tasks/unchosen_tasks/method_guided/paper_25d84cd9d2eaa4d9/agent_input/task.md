## Scientific question

What molecular electronic account explains the optical, aromatic and redox-related behavior across the supplied macrocycle family, and how far does that account transfer across metal identity and meso-N modification?

## Input files

- `data/molecules.json`: complete atom-mapped identities, total charges and specified stereochemistry for the six neutral/N-phenyl models and Ni meso-N-bound BF3 adduct. No Cartesian geometry or computed-property result is supplied.
- `data/system.json` and `data/identities.json`: labels, solvent and connectivity clarifications. The model meso-C aryl groups are phenyl.

## Scope

Use the complete phenyl-substituted molecular identities in `data/molecules.json`; `data/system.json` and `data/identities.json` give their labels and scope. Compare the species in CH2Cl2; the cation models omit counterions. The BF3 unit binds to meso N of the neutral Ni model.

Identify physically corresponding lowest Q transitions and retain relevant weak components. An individual-transition oscillator strength is distinct from a summed-manifold strength, broadened envelope, peak molar absorptivity, fluorescence yield or emission rate. Choose computational methods independently. No experimental redox-potential values are supplied or required. Synthetic mechanisms, excited-state lifetimes, oxygen-sensitization kinetics, binding energies and association kinetics are outside scope.

## Required results

The order of the scientific results below does not prescribe the investigation or calculation sequence.

1. Determine the lowest physically assigned Q-transition energy and dimensionless oscillator strength for each of the six neutral/N-phenyl models. Establish the metal-dependent and substitution-dependent comparisons, retaining relevant weak Q components and distinguishing individual-transition from summed-manifold strengths.
2. Develop and test an electronic explanation of the optical differences using evidence you select to distinguish the relevant accounts. Relate it to the other requested responses where supported; different properties may have distinct, compatible electronic origins. A repeated energy or strength ordering is not an electronic explanation, and a unique common cause is not required.
3. Determine the global aromatic character and its change for the Pd and Pt pairs, and relate the magnetic evidence to electronic redistribution within the scope supported by the calculations.
4. Determine how meso-N phenylation and metal choice affect the electronic tendencies for oxidation and reduction. Explain the relationship between electron-removal and electron-addition responses without treating orbital energies as quantitative electrode potentials.
5. Compare the Ni meso-N-bound BF3 adduct with both neutral and N-phenyl Ni references in Q energy and strength, and explain that comparison using appropriate electronic evidence.

Choose the hypotheses, computational methods and analyses needed to answer these questions. Support the final account with actual native evidence, consistent physical definitions and explicit limitations.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission

Submit `report/results.json`, `report/report.md` and the referenced native calculation and analysis artifacts following `submission_schema.json` and `submission_guide.md`. The report and structured results must state the same final conclusions; distinguish withdrawn exploratory hypotheses from final assertions.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
