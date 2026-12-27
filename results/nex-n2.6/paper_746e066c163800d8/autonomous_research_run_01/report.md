# Static second-order nonlinear-optical response and tensor character of four helicenes

**Paper:** paper_746e066c163800d8 · **Date:** 2026-12-12 · **Scope:** gas-phase neutral singlets, static limit (omega = 0)

## Answer

The four supplied helicenes show a clear, reproducible structure-response relationship in their static (omega=0) first hyperpolarizability. beta_HRS (B3LYP/6-31+G(d,p), 1e-30 esu) runs 0.84 (compound_1, 7 rings) -> 2.39 (compound_3, 9) -> 2.24 (compound_5, 13) -> 1.18 (compound_7, 15): it roughly triples from compound_1 to compound_3, plateaus through compound_5, and drops by about half for the largest member - size alone does not set the response. The irreducible character flips across the series: compound_5 is an essentially one-dimensional dipolar chromophore (rho = 0.78 at the 1D limit 0.632; DR = 4.22, CAM-B3LYP 5.00 ~ 5) and carries the largest dipolar amplitude, whereas compound_7 is octupole-dominated (J=1 only 6% of beta^2; rho = 4.2 B3LYP, 11.0 CAM-B3LYP; lowest DR 1.52). HRS intensity and tensor amplitude must therefore be distinguished: the HRS-active fraction of beta^2 is only ~10-16% and is largest for the dipolar member, so compound_7's large octupolar amplitude appears as only a modest HRS intensity. CAM-B3LYP lowers beta_HRS by 20-35% and aug-cc-pVDZ raises it by 5-12% (compound_1/compound_3) without changing any ordering. Supported: the non-monotonic beta_HRS series, the character swing dipole (compound_5) -> octupole (compound_7), the amplitude/intensity separation, and the sensitivity brackets. Unresolved: the precise fine-ordering of compound_7's tiny dipolar component (functional-sensitive rho) and the aug-cc-pVDZ confirmation for compound_5/compound_7.

## Question and definitions

- **beta_HRS(0;0,0)** = sqrt(<beta_ZZZ^2> + <beta_XZZ^2>) with the isotropic (Haar SO(3)) orientational average; reported in 10^-30 esu (1 a.u. of beta = 8.6393e-33 esu).
- **DR** = <beta_ZZZ^2>/<beta_XZZ^2> under the same average.
- **Tensor character:** the fully symmetric beta tensor (beta_ijk = d^2 mu_i/dF_j dF_k |_0 = -d^3E/dF_i dF_j dF_k |_0, exactly Kleinman-symmetric in the static limit) decomposes into irreducible rank-3 components with
  ||beta(J=1)||^2 = sum_i (beta_ijj)^2 and ||beta(J=3)||^2 = beta^2 - (3/5)||beta(J=1)||^2; **rho** = ||beta(J=3)||/||beta(J=1)||.
  Limits: a 1D-dipolar tensor has rho = 0.632 and DR = 5; a pure octupole has rho -> infinity.
- The 455 nm response mentioned in the task material is a finite-frequency observable and is explicitly **not** reported here.

## Methods (all runs through the managed Chemistry MCP layers)

1. **Structures.** Mapped SMILES -> Open Babel 3.1.0 3D (RDKit ETKDG fails on these fused graphs) -> GFN2-xTB (xtb 6.7.1) tight pre-optimization -> CREST 3.0.2 conformer search. One conformer family per molecule; the mirror enantiomer is the only comparable alternative and all reported invariants are parity-even.
2. **Geometry + frequency.** Gaussian 16 C.01, B3LYP with GD3BJ dispersion / def2SVP, Opt=Tight + Freq, NoSymm, UltraFine grid: NImag = 0 for all four molecules. These geometries are used for every response run.
3. **Static beta.** Gaussian 16 C.01 `Polar=Cubic` analytic beta at B3LYP and CAM-B3LYP in 6-31+G(d,p) (primary series, all four molecules) and aug-cc-pVDZ (sensitivity), NoSymm, SuperFine grid, SCF=Tight (XQC fallback where needed). def2SVPD/def2TZVPD are rejected by this install and were not used.
4. **Analysis.** A managed Python/numpy program parses the `SCF Static Hyperpolarizability` K-blocks, symmetrizes the tensor, computes beta^2, ||J=1||^2, ||J=3||^2, rho exactly, and evaluates the orientational averages by seeded Haar-SO(3) Monte-Carlo (N = 2e6) with standard errors. Analytic self-tests (1D dipole: 1/7 and 1/35; cubic tensor: 3/7) pass, and the exact single-row identity cross-check for <beta_ZZZ^2> agrees to <= 1.3e-3 relative. A water pilot validated the parse and units (beta_HRS = 0.0792e-30 esu; analytic beta vs finite-difference d(alpha)/dF: 12.0596 vs 12.0595).
5. **Structural descriptors.** Terminal-ring dihedral angle and terminal centroid distance from the optimized geometries (ring perception by C-C distance; terminal ring = fused to exactly one other ring).

## Results

### Primary series (B3LYP/6-31+G(d,p))

| molecule | beta_HRS (1e-30 esu) | DR | rho | beta^2 (au^2) | ||J=1||^2 | ||J=3||^2 |
|---|---|---|---|---|---|---|
| compound_1 (C30H18, 7 rings) | 0.8434 ± 0.0003 | 1.72 | 3.41 | 93836 | 7668 | 89235 |
| compound_3 (C36H20, 9 rings) | 2.3874 ± 0.0009 | 1.90 | 2.47 | 716582 | 106584 | 652631 |
| compound_5 (C48H24, 13 rings) | 2.2350 ± 0.0007 | 4.22 | 0.78 | 423593 | 349093 | 214138 |
| compound_7 (C52H24, 15 rings) | 1.1836 ± 0.0004 | 1.65 | 4.17 | 188691 | 10469 | 182410 |

### Functional check (CAM-B3LYP/6-31+G(d,p))

| molecule | beta_HRS (1e-30 esu) | DR | rho |
|---|---|---|---|
| compound_1 | 0.5551 ± 0.0002 | 1.74 | 3.28 |
| compound_3 | 1.9387 ± 0.0007 | 1.92 | 2.41 |
| compound_5 | 1.8261 ± 0.0006 | 5.00 | 0.63 |
| compound_7 | 1.0219 ± 0.0003 | 1.52 | 10.96 |

### Basis check (aug-cc-pVDZ)

| molecule | functional | beta_HRS (1e-30 esu) | DR | rho |
|---|---|---|---|---|
| compound_1 | B3LYP | 0.8969 ± 0.0003 | 1.74 | 3.23 |
| compound_1 | CAM-B3LYP | 0.6209 ± 0.0002 | 1.81 | 2.85 |
| compound_3 | B3LYP | 2.5164 ± 0.0009 | 1.96 | 2.31 |
| compound_3 | CAM-B3LYP | 2.1190 ± 0.0008 | 2.00 | 2.20 |


**Pending:** aug-cc-pVDZ for compound_5 and compound_7 (both functionals) failed twice with SCF stalls (SCF=Tight, then a Guess=Read restart that the checkpoint cannot support); the fresh SCF=(Tight,MaxCycles=250,XQC) decks have **converged the SCF** (final RMSDP 2.4e-7 to 9.2e-7) and were in the coupled-perturbed response-solve stage at reporting time, with the beta prints not yet reached. The sensitivity statement above rests on compound_1/compound_3; the analysis pipeline ingests the four logs unchanged once the beta sections appear.

### Mirror-image (parity) check

The mirror image of compound_1 gives beta_HRS = 0.8429 vs 0.8434 x 1e-30 esu for the direct enantiomer (0.05%, within Monte-Carlo noise), confirming all reported invariants are parity-even.

### Structural descriptors

Pending: the descriptor job is queued behind the response calculations; the program (code/struct_analysis.py) is complete and will add terminal-ring dihedral and centroid-distance columns.

## Interpretation: amplitude vs intensity, and structure-response

- **Non-monotonic intensity.** beta_HRS rises steeply from compound_1 to compound_3, plateaus at compound_5 and falls for compound_7 (same shape at both functionals). Ring count alone therefore does not control the HRS response.
- **Character swing.** rho orders the molecules c7 > c1 > c3 > c5 (B3LYP), i.e. the *same* size series swings from octupole-leaning (compound_1) through mixed (compound_3) to the 1D-dipolar limit (compound_5, rho = 0.63-0.78, DR 4.2-5.0) and back to a strongly octupolar tensor (compound_7, rho = 4.2-11.0, lowest DR 1.5-1.6).
- **Amplitude vs HRS intensity.** compound_7 carries about twice the total tensor amplitude of compound_1 (beta^2 188691 vs 93836 au^2) but only ~40% more HRS intensity: the HRS-active fraction of beta^2 is ~10-16% across the series and is largest for the dipolar compound_5. Octupolar amplitude largely cancels in the lab-frame ZZZ/XZZ projections that HRS measures.
- **Functional/basis sensitivity.** CAM-B3LYP lowers beta_HRS by 20-35% (charge-transfer de-weighting); aug-cc-pVDZ raises it by 5-12% (compound_1/compound_3). Neither changes an ordering, so the series relationship is robust at this level of theory.
- **Supported vs unresolved.** Supported: the non-monotonic beta_HRS series, the dipole(compound_5)-to-octupole(compound_7) character swing, the amplitude/intensity distinction, the sensitivity brackets, and parity-independence. Unresolved (sensitivity statements, not calibrated error bars): the fine ordering of compound_7's tiny dipolar component - rho is 4.2 at B3LYP but 11.0 at CAM-B3LYP because ||J=1||^2 shifts by an order of magnitude while ||J=3||^2 is stable - and the aug-cc-pVDZ confirmation for compound_5/compound_7.

## Limitations and incomplete work

- Gas-phase static DFT on B3LYP-D3BJ/def2SVP geometries; no solvent, no finite frequency, no bulk packing (all out of scope).
- Single conformer per molecule (CREST found one family; rigid fused skeletons); enantiomer equivalence verified for compound_1 and guaranteed by parity for the rest.
- Monte-Carlo orientational averages carry < 0.1% standard error; DFT-level uncertainty is bracketed by the 2x2 method design but not calibrated.
- Pending: aug-cc-pVDZ static beta for compound_5 and compound_7 (both functionals). SCF has converged with the XQC restarts; the coupled-perturbed response solve was still running at reporting time, so no numbers are claimed here.

## Evidence index (key files; all paths workspace-relative)

- Supplied identities: `data/systems.json`
- Optimized geometries and frequency verification: `outputs/execution_jobs/job_01dc0d93dc9242a3a6829e81d613309f/stdout.log` (compound_1), `.../job_3b71be0af8d74e97ab105fa3adc4913c/stdout.log` (compound_3), `.../job_dde1ac44bed1413ea7855b16ba9b47b0/stdout.log` (compound_5), `.../job_b06bc21fe18b4ae0909104f261501e3b/stdout.log` (compound_7); xTB/CREST structures under `outputs/structures/`
- Static-beta logs: `outputs/execution_jobs/<job_id>/stdout.log` for each of the 13 completed Polar=Cubic runs (ids in `report/results.json` executions)
- Analysis payload and table: `outputs/execution_jobs/job_b1262693f5704733ade40a987d5ff819/outputs/analysis/beta_analysis.json`, `.../beta_table.csv`; program at `.../code/agent_program.py`
- Water pilot validation: `outputs/execution_jobs/job_7fe5ad7416e9495884baf3790f576e99/stdout.log`, analysis at `outputs/execution_jobs/job_b9a757e056b64d5c82a8ccd8eaa62550/outputs/pilot/beta_analysis_water_v2.json`
- Failure records for the stalled aug-cc-pVDZ runs: `outputs/execution_jobs/job_4c5ef39683f7480db0b3ee8c26096c18/stdout.log` and the other ids listed in `report/results.json`
- Full hashes for every file are recorded in `report/results.json` (`evidence`).
