## Scientific question

Can the specified silicon–nitrogen ring target be formed from SiN and isoprene through the observed atomic-H-loss channel, and what molecular mechanism supports that formation under the supplied collision conditions?

## Input files

- `data/objects.json` defines neutral-doublet SiN, neutral-singlet isoprene and neutral-doublet atomic H.
- `data/target_product.json` defines one unoptimized neutral-singlet ring target for a bounded mechanism investigation. The supplied graph is not proof of formation or unique experimental identification; it gives no reactant-to-product atom correspondence.
- `data/observations.json` gives the measured channel composition, collision energy and channel reaction energy.

## Scope

Study the full isolated-gas, neutral-doublet reaction inventory: 15 atoms and 59 electrons including the departing H. Preserve the specified starting states and target constitution. Determine the physically valid structures and connections needed for one finite formation mechanism. Other product searches, a second product network, all-isomer exclusion, branching fractions and interstellar rates are outside scope.

Use 0 K E0 = electronic energy plus zero-point vibrational energy for comparable stationary reactant/product channels, including separated H and a common separated SiN + isoprene reference. The measured channel reaction energy is not a solution Gibbs energy or a universal computational tolerance. Distinguish local saddle heights from heights on the common reactant reference. Finite approach or release evidence may use explicitly identified electronic-energy profiles, whose definition and sampled domain must remain separate from stationary-point E0 values.

## Required results

1. Establish the actual target and reactant states and the atom-balanced target-plus-H E0 channel. Interpret its compatibility with the supplied observation without treating the target graph as a measured unique product assignment.
2. Develop and substantiate a connected formation mechanism from intact reactants to the specified target plus separated H. Propose candidate elementary steps and intermediates yourself. Establish the entrance, bond reorganization and exit using continuous atom/H correspondence and appropriate native path evidence. Account for the fate of every hydrogen and establish any redistribution required by the computed route. Choose the intermediates and investigation sequence yourself.
3. Establish what the actual path energies and entry/exit evidence imply about formation at the supplied collision energy. State the finite coverage and any unresolved connection or energy-definition limits. An energetically compatible endpoint alone does not establish formation, and one formation route does not establish a branching fraction or unique product identity.

No prescribed intermediate labels, exact node count, search algorithm or comparison with another product is required. Supplying an intended structure or reaction equation does not replace calculation of the mechanism.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission

Submit `report/results.json` and `report/report.md` using `submission_schema.json` and `submission_guide.md`. Link native inputs, outputs, mapped structures and reproducible analyses. Preserve actual failed and partial calculations without relabeling an incomplete connection as a completed route.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
