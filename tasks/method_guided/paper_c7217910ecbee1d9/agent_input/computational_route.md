# Computational route

## 1. System and scope

Use `data/system_specification.json`, `data/electron_acceptance_conventions.json` and the existing idealized bare-core template. Preserve the full PAl12 core and complete B(C6F5)3 ligands for n=0,1,2, giving 13/47/81 atoms. Study isolated neutral and singly negative species; graphene, other cores and dynamics are outside this task.

## 2. Candidate routes and hypotheses

Generate ligand approaches to symmetry-distinct surface Al sites and different relative placements for the two-ligand composition. Relax the core rather than constraining it to the idealized template.

The neutral bare core has 171 electrons and each neutral ligand adds 248; all three neutral compositions are odd-electron and their anions are even-electron. Choose physically admissible competing electronic states and characterize the states actually obtained. Electron parity constrains possible multiplicities but does not assign the ground state.

Test whether neutral ligation changes electronic redistribution, accepting orbital levels and the total-energy electron affinity. Separately examine what the computed orbitals establish about retention or alteration of core-centered superatomic character. Do not infer electron transfer or shell filling from a single orbital eigenvalue.

## 3. Scientific methods

Compare structures and electronic states of the bare and ligated clusters and their electron-added partners. Calculate adiabatic electron affinities from independently relaxed neutral/anion energies with consistent zero-point corrections. Analyze neutral-ligation charge redistribution, orbital contributions and core character separately from electron attachment.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Candidate generation | Original core/ligand identities | Build n=0/1/2 charge-state and site candidates | Balanced molecular/state inventory |
| Relaxed states | Candidate structures and electronic guesses | Optimize and characterize plausible neutral/anion states for each n | State energies, structures and individual ZPE terms |
| Affinity comparison | Selected supported neutral/anion endpoints | Calculate each AEA and first/second ligand differences | Electron-binding and ligand-count comparisons |
| Neutral binding analysis | Computed neutral complexes and matched complete fragments | Evaluate density/population redistribution and orbital mixing | Neutral-ligation electronic evidence |
| Level/core analysis | Spin-resolved orbitals of the computed family | Compare accepting levels and core-centered character, retaining finite projection limits | Original molecular explanation and shell-inference boundary |

## 5. Validation and troubleshooting

Verify electron parity, total charge and multiplicity before comparing the electronic states. Check SCF convergence, spin contamination, electronic stability and frequencies for claimed minima. A spin label on an input does not establish the output state, and a lower result found in one search does not prove a global minimum. Do not force a template or site assignment after relaxation changes it.

Check whether an anionic electronic solution is physically interpretable and sufficiently represented by the basis. If attachment character or near-degenerate states remain uncertain, use a justified, consistently applied sensitivity calculation rather than equating convergence with electron binding. Selected orbital projections cannot certify a complete angular-shell occupancy; retain that limitation without dropping the requested computed comparisons.

Verify the complete ligand connectivity in each optimized neutral and anion, not only retention of the PAl12 core. If ligand fragmentation or atom transfer occurs, identify the resulting species as a distinct chemical branch before using its energy in an intact-ligation comparison.

## 6. Analysis

For each n use `AEA_n=[E_N+ZPE_N]-[E_A+ZPE_A]`, in eV, with independently relaxed neutral/anion states and a free-electron zero. Report both state identities and each energy term. Then calculate `AEA_1-AEA_0` and `AEA_2-AEA_1` separately, with their resolution and model scope.

Relate these total-energy results to computed neutral-binding redistribution, spin-resolved levels and orbital mixing. Do not replace AEA by a LUMO eigenvalue or identify fractional Hirshfeld charges with integer transferred electrons. State what the studied family establishes about core character and what it cannot establish about complete shell filling.
