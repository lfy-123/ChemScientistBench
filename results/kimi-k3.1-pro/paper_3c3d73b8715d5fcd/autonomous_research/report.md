# Rh-mediated rearrangement of an O-linked allene: connected local pathways, energy references, and unresolved global kinetics

## Executive summary

This study used ORCA 6.1.1 PBE0/def2-SVP/D3BJ with SMD(1,4-dioxane), followed by GoodVibes 4.3.0 quasi-harmonic free energies at 298.15 K and a 1 mol L⁻¹ solute standard state. Every molecular quantum calculation used charge 0 and multiplicity 1.

A **connected local P2 sequence** was established:

1. open-chain Rh complex;
2. S1–S7 oxidative-cyclization TS;
3. S1–S7 cyclized Rh precursor;
4. C2–C6 reductive-elimination TS;
5. mapped P2 product complex.

The corresponding local forward activation free energies are **20.7523** and **49.0955 kcal mol⁻¹**. The C2–C6 reductive-elimination step is therefore more demanding within this two-step local sequence. The highest TS lies **35.0752 kcal mol⁻¹** above the open-chain complex. This is a two-TS span, **not** a proven global catalytic-cycle barrier.

The P2 product complex retains the required relative configuration. Product atom IDs 6 and 10 are R,R in the audited enantiomer; same-side junction-hydrogen diagnostics hold for precursor, TS, and product. The mirror image is equally acceptable.

For P1, the direct-H13-transfer TS was characterized, but Rh remains remote from H13. It is **not** β-hydride elimination followed by Rh–H delivery. Its reverse local barrier from the P1 product complex is **61.3630 kcal mol⁻¹**; the forward endpoint is not a validated minimum. A complete P1 pathway therefore remains unresolved. Overall P1/P2 branch barriers, their difference, and kinetic product preference cannot be assigned reliably.

## Computational protocol and definitions

- Electronic structure: PBE0/def2-SVP, D3BJ, SMD(1,4-dioxane).
- Optimization: TightSCF/SlowConv; TS searches used calculated/recalculated Hessians.
- Temperature: 298.15 K.
- Standard state: 1 mol L⁻¹ for solutes; free CO reference concentration 0.0085 M.
- GoodVibes: Grimme quasi-harmonic entropy, 100 cm⁻¹ cutoff, global free-rotor inertia; Head–Gordon enthalpy, 100 cm⁻¹ cutoff.
- Frequency and ZPE scale factors: 1.0; no symmetry correction; imaginary frequencies retained.
- Energies below are quasi-harmonic solution free energies unless explicitly called electronic scan energies.
- Hartree-to-kcal mol⁻¹ conversion: 627.5094740631.

The common dicarbonyl reference convention is

\[
\Delta G_R=G(\text{monocarbonyl complex})+G(\mathrm{CO},0.0085\,M)-G(R_{\rm reopt}).
\]

The ideal-solution CO correction from 1 M to 0.0085 M is **−2.824784 kcal mol⁻¹**. A value of ΔG_R is a compositionally balanced reference conversion, not automatically an activation barrier. R_reopt is a local reference minimum with one normal and one weak Rh–CO interaction; it is not established as the global or catalytically dominant resting state.

## Atom mapping and connectivity

| Substrate | P1 ID | P2 ID |
|---|---:|---:|
| S1 | 5 | 5 |
| S2 | 6 | 6 |
| S3 | 7 | 7 |
| O4 | 8 | 8 |
| S5 | 9 | 9 |
| S6 | 10 | 10 |
| S7 | 4 | 4 |
| S8 | 2 | 2 |
| S9 | 1 | 1 |
| S10 | 3 | 3 |

P1 requires S1=S2 → single, S2–S3 → double, S6=C7 → single, and H13 transfer from S3 to S6. P2 requires S1=S2 and S6=C7 → single, S1–S7 and S2–S6 formation, and no hydrogen transfer.

## P2 pathway validation

### Oxidative cyclization

The TS converged with one imaginary frequency at **−361.28 cm⁻¹**, S1–S7 = **1.98144 Å**. Its mode shortens S1–S7 by 0.2065 Å on one displacement and lengthens it by 0.2066 Å on the other. Both IRC directions reached MaxIter = 55 rather than minimum-gradient convergence, so their endpoints were independently relaxed and frequencies calculated.

| State | S1–S7 / Å | S1–S2 / Å | S2–S6 / Å | Frequency evidence |
|---|---:|---:|---:|---|
| Open-chain complex | 2.90587 | 1.39841 | 3.19324 | all real; first 31.43 cm⁻¹ |
| Cyclization TS | 1.98144 | 1.44352 | 2.92694 | one at −361.28 cm⁻¹ |
| Cyclized precursor | 1.52114 | 1.51981 | 2.68874 | all real; first 62.70 cm⁻¹ |

Local barriers are **20.7523 kcal mol⁻¹ forward** and **34.6863 kcal mol⁻¹ reverse**; the cyclization reaction free energy is **−13.9340 kcal mol⁻¹**.

### C2–C6 reductive elimination and stereochemistry

The P2 TS has one imaginary mode near −69.6 cm⁻¹ and S2–S6 = **2.20430 Å**. IRC endpoints were relaxed because the IRC directions hit their iteration limits. S2–S6 changes from **2.68966 Å** in the precursor to **1.56867 Å** in the product complex. Local forward and reverse barriers are **49.0955** and **25.9378 kcal mol⁻¹**.

The product complex gives R,R at mapped P2 IDs 6 and 10, with same-side hydrogen diagnostics in precursor, TS, and product. This validates relative-configuration retention along the local path, not enantioselectivity.

## P1 pathway and alternative searches

The direct-H TS has an imaginary frequency near −1044 cm⁻¹. In the P1 product complex, S3–H13 = **3.41571 Å**, S6–H13 = **1.10067 Å**, and Rh–H13 = **5.32132 Å**. This supports direct ligand-to-ligand H transfer, not Rh–H formation. The reverse local barrier is 61.3630 kcal mol⁻¹, but the forward relaxed structure has two imaginary modes.

Three Rh–H candidate minima and forward delivery constructions were examined. Reverse Rh–H scans descended toward P1-like minima without a usable delivery maximum. A forward S6–H13 relaxed scan showed a roughly 27.87 kcal mol⁻¹ electronic-energy rise to a plateau, not a free-energy barrier or validated TS. An S2–S3 scan intended to test β-hydride elimination rose by about 57.77 kcal mol⁻¹ electronic energy while S3–H13 stayed at about 1.099 Å and Rh–H13 remained long. None of these scans is treated as pathway validation.

A constrained allylic C3–H oxidative-addition alternative was also prepared. On releasing the Rh–S3 constraint, S3–H13 returned to **1.11633 Å**, while Rh–S3 and Rh–H13 became **2.75981** and **2.62324 Å**. The all-real minimum is cyclized-precursor-like. No oxidative-addition stationary point or TS was validated.

## Reaction thermodynamics and CO inventory

| Quantity | ΔG / kcal mol⁻¹ |
|---|---:|
| P1 − S | −35.2194 |
| P2 − S | −36.5642 |
| P2 − P1 | −1.3448 |
| A + CO(0.0085 M) − R_reopt | −2.8095 |
| P2 reductive-elimination TS + CO − R_reopt | +27.5598 |
| P1 direct-H TS + CO − R_reopt | +40.3518 |
| Open-chain complex + CO − R_reopt | −7.5154 |

The P2/P1 difference is small and thermodynamic. It does not justify a kinetic selectivity or product-ratio prediction.

## Rejected assignments, failures, and limitations

Earlier cyclization candidates were rejected: one retained S1–S7 near 4.5 Å along its IRC, and another returned to cyclized-precursor-like structures in both directions. Earlier R/I/J/H assignments were also qualified or rejected after structural audits; their energies are not silently reassigned to intended catalytic intermediates.

Two later targeted OptTS attempts exited with code 126 and supplied no scientific result. Earlier host interruptions and malformed submissions remain in the execution history and were not treated as chemical failures or convergence evidence.

This is a single-method/local-minimum study. No exhaustive conformer search, higher-level energy or basis-set sensitivity study, explicit-solvent calculation, or dynamics was performed. GFN2-xTB screening did not use unsupported 1,4-dioxane GBSA. GoodVibes warns that SMD enthalpic and entropic contributions cannot be safely separated. Full dimer cleavage/speciation, substrate coordination, ligand-exchange TSs, product release, and catalyst regeneration remain incomplete.

## What remains unresolved

1. A fully connected P1 β-hydride/Rh–H-delivery pathway.
2. Overall P1/P2 branch barriers referenced to a common catalytic resting state and their difference.
3. Kinetic product preference or product distribution.
4. Complete precursor/speciation, ligand-exchange, product-release, and regeneration steps.
5. Method and conformer sensitivity beyond the reported protocol.

All numerical metrics, state geometries, native inputs/outputs, calculation settings, validation notes, rejected attempts, and cross-references are provided in `report/results.json`.
