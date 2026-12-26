## Scientific question
Which nitrate and ligand vibrations can a complete neutral-singlet IrCl2(NO3)(PPh3)2 molecular model explain, and which experimental band assignments remain unsupported? Build a consistent account linking coordination, intranitrate bonding and the supplied KBr observations.

## Input files
- `data/complex_specification.json` defines the full 75-atom composition, charge, spin and intact ligand identities; it leaves metal coordination and ligand placement to be investigated.
- `data/experimental_ir.json` provides unassigned KBr band positions (cm^-1), qualitative strengths and two differing accounts of a high-frequency feature. These are given observations to explain.

## Scope
Use the complete 75-atom composition and intact ligands. Choose the molecular coordination and a justified computational model; determine what its geometry and vibrations support. Keep an isolated molecule distinct from the KBr sample. Exhaustive competing coordination structures, IR-only structural uniqueness, formation mechanisms and a solid-state population calculation are outside scope. No unreported frequency factor may be fitted to force agreement.

## Required results
1. Determine the nitrate coordination and donor arrangement supported by the calculated full-molecule structure, with mapped distances and angles. State the scope of that model assignment.
2. Explain the intranitrate bond–vibration relationship from actual modes, frequencies and intensities. Distinguish raw and any consistently corrected frequencies and their units.
3. Evaluate the correspondence of modes to the 1261, 1223 and 802 cm^-1 observations as one assignment problem, using displacement character and activity as well as residuals. Distinguish ligand and nitrate contributions; frequency proximity alone is insufficient.
4. Assess both 1532 and 1561 cm^-1 high-frequency accounts with actual mode character and activity. State which molecular/experimental inferences survive their discrepancy and what remains unassigned or environment-dependent.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` using `submission_schema.json` and `submission_guide.md`. Link numerical findings to actual native inputs/outputs and reproducible analysis, with identities, states, environments, physical definitions, units and relevant uncertainty. Evidence must establish the stated conclusions; missing work or failed convergence is not evidence of non-identifiability. Choose methods and evidence appropriate to your claims.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
