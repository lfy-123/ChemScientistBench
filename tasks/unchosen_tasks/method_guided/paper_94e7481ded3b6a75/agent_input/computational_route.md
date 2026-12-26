# Computational route

## 1. System and scope
Use experimental N-hexyl PBNA and the original dilute-DCM observations. Generate structures from the supplied identities. The supplied N-methyl graph is an optional approximation; if used, keep its mapping and justify which claims it supports. A mandatory 50/80-atom comparison is not part of this task. Do not add aggregates, derivatives or a full vibronic spectrum.

## 2. Computational approach
Construct plausible ground-state conformers, obtain their low-singlet electronic response, and follow a relevant emitting state through relaxation. Use spatial transition analysis to determine the character at both geometries; do not infer that character from orbital indices, energies or NTO weights alone. No state character, correct root or successful structure is supplied.

## 3. Methods and conventions
- Published baseline: Gaussian B3LYP/6-31G(d), with no added dispersion, for ground-state geometry and electronic structure. This is the source method family, not a required numerical answer.
- Benchmark solution implementation: IEFPCM dichloromethane; tight SCF/optimization, UltraFine grid, NoSymm and XQC as needed. Start with ten singlets in linear-response TDDFT, extending coverage if necessary for the relevant bands or state correspondence.
- Benchmark emission implementation: relax a relevant low singlet with equilibrium solvent response (`EqSolv`), tracking character instead of assuming a root index remains valid. Characterize the endpoint as required by the minimum claim.
- At the relaxed emitting geometry, a solution vertical-emission route uses corrected linear response with the excited-state slow polarization saved (`CorrectedLR,NonEquilibrium=Save`), followed by a ground-state calculation reading that same slow polarization (`NonEquilibrium=Read`). Inspect the installed software definitions before subtracting total energies. These are method ingredients, not a completed input deck or an author-reported emission result.

## 4. Stages and dependencies
1. From the public graphs, construct and optimize a molecular reference; verify identity, convergence and the relevant stationary-point evidence.
2. At the S0 geometry, compute absorption energies/strengths and analyze transition densities or NTO spatial distributions. Identify which molecular regions contribute to each relevant transition.
3. Follow a relevant excited state through geometry relaxation; check identity, state continuity and endpoint validity independently of the S0 calculation.
4. Compute a physically defined emission energy at the emitting geometry and analyze that state's electronic character. For the route above, both energy terms must use the same geometry and slow solvent polarization.
5. Relate the computed molecular response to the supplied absorption/emission observations and state its specific limits. If an approximation leaves a necessary interpretation unresolved, perform a targeted control or change the model; no predetermined two-model matrix is imposed.

## 5. Validation and analysis
Diagnose root mixing or swapping with actual transition character, enlarging the state window or restarting when needed. Keep ground-state orbital eigenvalues, vertical absorption, relaxed vertical emission and equilibrium endpoint E00 separate. If reporting E00, use the stated equilibrium endpoint energies and vibrational convention; neither it nor a vertical gap uniquely assigns every experimental fine-structure peak. No rate, quantum yield, full vibronic calculation or complete conformational ensemble is required. Retain native inputs/outputs and analyses under the shared submission contract; do not force calculations toward a supplied observation.
