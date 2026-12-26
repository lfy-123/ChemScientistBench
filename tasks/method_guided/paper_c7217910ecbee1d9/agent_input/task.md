## Scientific question
How does attaching one or two B(C6F5)3 ligands change electron acceptance by isolated gas-phase PAl12, and what electronic effects account for the changes across n = 0, 1 and 2?

## Input files
- `data/system_specification.json` supplies the full PAl12 core, BC18F15 ligand graphs, atom maps, compositions and electron-count/spin-parity constraints. The n = 0, 1 and 2 species contain 13, 47 and 81 atoms. Charges 0 and −1 define electron attachment; equilibrium structures and spin states remain to be determined.
- `data/electron_acceptance_conventions.json` defines energy/state bookkeeping and the validity of the chosen comparisons.

- `data/bare_core_initial.xyz` and `data/bare_core_initial_metadata.json`: an idealized, unoptimized bare-core construction template with its atom mapping and stated scale.

## Scope
Keep the full ligand and metal-core composition. Investigate the neutral and anionic states needed for an affinity comparison across all three n values and report the state/structure domain actually covered. Do not extrapolate one composition to the entire family. Choose the relevant structural and electronic comparisons; no particular binding site, spin list, method or search order is prescribed. Graphene, other cores/ligands, synthesis and device behavior are outside scope.

Use zero-point-corrected adiabatic electron affinity in eV for the family comparison: AEA = (E + ZPE)neutral − (E + ZPE)anion, with each species evaluated at its own relaxed state and with a free electron as common zero. State selection must follow the calculated evidence. Distinguish additional vertical, electronic-only or constrained quantities from this comparison.

The bare-core template is not a validated ground-state structure and does not specify ligand-binding arrangements or spin states. You may modify or replace it; determine the relevant relaxed neutral/anion structures and states for n=0,1,2 from actual evidence.

## Required results
- Report the AEA and electron-binding conclusion for each n, with the neutral/anion states, energies and individual ZPE terms supporting that value.
- Quantify and interpret separately the first-ligand change AEA(1) − AEA(0) and second-ligand change AEA(2) − AEA(1), including the resolution of each comparison.
- Determine the nature and ligand-count dependence of electronic redistribution when neutral fragments bind. Distinguish it from the response to adding an electron to a ligated cluster.
- Explain the electron-acceptance changes using computed electronic-level and bonding evidence with explicit state/spin correspondence. Treat orbital eigenvalues and total-energy affinities as different quantities.
- State what the actual evidence establishes about retention or change of superatomic electronic character, and what would be needed to infer a complete shell configuration. Bound this inference to the studied PAl12 family.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` using `submission_schema.json` and `submission_guide.md`. Link actual inputs, native outputs, structures, atom maps and analysis artifacts with SHA256. Evidence of structural/state validity must be appropriate to each conclusion; structures or normal termination alone are not final scientific results. Report supported partial findings and remaining uncertainty honestly without replacing missing family members by extrapolation.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
