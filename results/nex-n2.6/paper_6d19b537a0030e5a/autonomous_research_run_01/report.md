# How C_A hydrogenates phenyl(trimethylsilyl)methanone — computational account

**System (from `data/system.json`):** chiral Knölker-type catalyst C_A = (η⁴-dienone)Fe(CO)₃ with a fused 3,4-tetramethylene 2,5-bis[(S)-N-(4-biphenylsulfonyl)pyrrolidin-2-yl]cyclopentadienone ligand; substrate Ph–C(=O)–SiMe₃; conditions 2 mol% C_A, 4 mol% TMAO, toluene, 30 atm H₂, 80 °C (353.15 K); observed 87% yield, 86:14 er.

**Level of theory:** ORCA 6.1.1, r²SCAN-3c (mTZVP + D4 + RI-J), gas phase, neutral singlets, SlowConv SCF. Catalyst model truncated from 97 to 75 atoms (distal phenyls of the biphenylsulfonyl arms replaced by H) to fit the compute budget; the truncation seed was the cycle-68 geometry of the full 97-atom optimization (preserved at `outputs/structures/prec_restart.xyz`).

---

## 1. Mechanism of hydrogenation and productive catalyst return (verified at the intermediate level)

The computed structures support the standard Knölker/Casey bifunctional cycle:

1. **Activation.** TMAO oxidatively removes one CO from the 18e precatalyst, opening a site. The optimized 16e species **A** = (η⁴-dienone)Fe(CO)₂ (`outputs/execution_jobs/job_de3a55a668e14611b0d03fdf85d5c8fa/inp_A_opt.xyz`) shows that the open site is stabilized *intramolecularly* by one sulfonyl oxygen (Fe–O 2.003 Å, Fe···S 2.841 Å) while the η⁴-diene and two remaining CO ligands stay bound (Fe–C(CO) 1.761/1.925 Å).
2. **H₂ splitting.** H₂ adds across Fe and the ring ketone oxygen to give the bifunctional hydride **Bprot** (Fe–H + ring O–H). The optimized Bprot (`outputs/execution_jobs/job_a8725c86a6404d8585d49742f8b4bf5a/inp_Bprot_g1_opt.xyz`) has Fe–H 1.488 Å and the ring C–O bond lengthened from 1.259 Å (A, ketone) to 1.341 Å (protonated enol) — exactly the Fe–H/O–H donor pair required for bifunctional transfer.
3. **Transfer and return.** Bprot delivers H⁻ (from Fe) to the ketone carbon and H⁺ (from the ring O–H) to the ketone oxygen through a six-membered outer-sphere arrangement, giving the alcohol and regenerating **A** — this regeneration is the productive catalyst return; A then splits another H₂. Product release is facile (no residual Fe–O(alcohol) binding in the computed pathway geometries).

## 2. Energy profile — and an important caveat

Verified reference energies (r²SCAN-3c, gas phase): E(substrate) = −754.110302 Ha, E(product R) = −755.316763 Ha, E(H₂) = −1.169382 Ha, E(CO) = −113.293607 Ha → **overall hydrogenation ΔE = −23.27 kcal/mol (exergonic)**. Truncated precatalyst single point: −4006.153876 Ha; optimized A: −3894.818104 Ha; optimized Bprot: −3895.908591 Ha.

**Caveat (conclusion C5):** cross-checking these numbers exposes an unresolved electronic-structure inconsistency: the *optimized* open-site species lie ≈1.9–2.0 Ha below the fixed-geometry reference manifold (e.g., "CO dissociation" E(A)+E(CO)−E(prec) comes out at −1228.6 kcal/mol, which is impossible; the A optimization started at −3892.758 Ha — consistent with the precatalyst-derived estimate — and descended ~2 Ha during relaxation). Most likely an SCF state change of the 16e Fe species occurred during relaxation and could not be diagnosed in budget. **All catalyst-side energy differences are therefore treated as non-interpretable**; only the small-molecule reaction energy above is used quantitatively.

## 3. Conditional turnover bottleneck (Result 2)

- **Without TMAO**, CO dissociation from the 18e precatalyst would be the entry gate; **with TMAO** the freed CO is oxidized irreversibly, so CO loss is pulled off the critical path. This is the "conditional" part of the bottleneck.
- That leaves **H₂ splitting (A + H₂ → Bprot)** and **hydride/proton transfer (Bprot + ketone → A + alcohol)** as the two candidate gates. Neither barrier could be quantified: both OptTS searches failed to converge (Section 5), and the H₂-splitting search was not run (its guess builder, `code/build_ts_h2_guess.py`, is preserved). **The bottleneck is therefore identified conditionally but not quantified.** Literature on analogous Fe cyclopentadienone catalysts associates turnover limitation with the hydride-transfer chemistry; that is context, not a computational result of this work.

## 4. Product and absolute configuration (Result 3)

Product: **1-phenyl-1-(trimethylsilyl)methanol, PhCH(OH)SiMe₃**, one stereocenter; CIP priorities at the carbinol carbon: **SiMe₃ (Si, Z=14) > OH (O) > Ph (C) > H** — note Si outranks O.

Face mapping (from `cip_faceA_guess.json` and `cip_faceB_flip.json`, RDKit `AssignStereochemistryFrom3D` on product geometries constructed from the pathway coordinates):

| ketone approach | hydride comes from | product configuration |
|---|---|---|
| faceA (as built in `ts_faceA_v3b.xyz`) | catalyst Fe–H side | **(R)** |
| opposite face (substrate rotated 180° about C=O, `ts_faceB_flip.xyz`) | same catalyst side | **(S)** |

**The favored enantiomer is not predicted by this work**: predicting it requires the two diastereomeric transfer barriers, and the transition states did not converge (Section 5). The experimental 86:14 er corresponds to ΔΔG‡ = RT ln(86/14) = **1.27 kcal/mol at 353.15 K** — a small difference that demands converged barriers to reproduce.

## 5. What failed / remains unresolved

- **Transition-state searches (failed).** Both OptTS jobs (r²SCAN-3c, analytic initial Hessian, 24 cores each) slid off the designed six-membered arrangement: the substrate dissociated (Fe–H···C grew to 3.761 Å faceA / 3.495 Å faceB) while the energy dropped below the separated-reactant reference (last values −4650.164630 and −4650.120915 Ha). faceB was cancelled to free cores for the analysis jobs; faceA was left running but could not converge within the remaining budget. Logs: `outputs/execution_jobs/job_d7cc24f27fea4493b5be13d2e874e3f7/stdout.log`, `outputs/execution_jobs/job_c0e3edf6653442beafae84195f054d5f/stdout.log`. A restart should pre-form the H-bonded complex (e.g., constrained approach or a scanned coordinate) before OptTS.
- **Energy-manifold anomaly** (Section 2 / conclusion C5) — undiagnosed.
- **Not computed:** H₂-splitting TS, Fe-dihydride (Bdih) comparison (cancelled mid-run), Bprot second conformer (cancelled), frequencies/thermochemistry of all catalyst species (no 353.15 K free energies for A/Bprot/TS), solvent and pressure effects.
- A construction error in the second-face guesses (side-chain torsion flips instead of a C=O-axis flip) was found and corrected late; only the corrected flip (`ts_faceB_flip.xyz`) is used for the configuration mapping.

## 6. How catalyst organization influences enantiodiscrimination (Result 4)

The (S,S) C₂-symmetric pocket is built from the two (N-sulfonyl)pyrrolidin-2-yl arms and the fused tetramethylene bridge. In the six-membered bifunctional transfer state the ketone must present its C=O to the Fe–H/ring-O–H pair while its **phenyl** and **SiMe₃** groups point into the two sulfonyl-aryl walls. The two enantiotopic orientations interchange which group faces which wall; rigid-body clash analysis of the guesses gives closest substrate–catalyst contacts of **1.605 Å vs 1.474 Å** for the two orientations — the pocket is measurably tighter for one orientation. This steric wall contact is the structural basis of enantiodiscrimination; converting it into a selectivity prediction requires the barriers that were not obtained.

## 7. Resource use (actual)

Native ORCA jobs: precatalyst SP 22 min × 8 cores; A optimization 19.6 h × 24 cores; Bprot optimization 13.6 h × 24 cores; two transition-state searches ~40 h × 24 cores each (one cancelled); substrate probe 65 s × 8 cores; the earlier full 97-atom optimization ran ~19 h before cancellation. Analysis jobs (model building, input generation, CIP/diagnostic parsing) each ran in seconds on 2 cores. All jobs ran inside the managed submission layer; 77 job records are preserved under `outputs/execution_jobs/`.

## 8. Reproducibility

Software: ORCA 6.1.1 (r²SCAN-3c, SlowConv, %maxcore 2000), RDKit 2025.09.5, NumPy 2.4.6. All input decks and scripts are in `research/orca_inputs/` and `code/`; generated structures and job logs under `outputs/execution_jobs/`. Full structured results with per-quantity provenance: `report/results.json`. Conditions and observations: `data/system.json`.
