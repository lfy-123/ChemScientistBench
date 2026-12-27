# WG-1: structural and electronic account of separated absorption and emission

## Direct answer

WG-1's long-wavelength absorption and its fluorescence are produced by the **same physical state pair**: a bright intramolecular charge-transfer (ICT) singlet, S1, and the ground state. In the **1,2-ethanediol solution model** the vertical absorption is **S0 → S1 = 2.733 eV (453.7 nm), f = 2.35**, with natural-transition-orbital (NTO) character **HOMO → LUMO (weight 0.94)**; the hole is created mainly on the *styryl-bis(4-methylphenyl)amino* arm (+0.26 e) and the electron appears on the *benzoindolium* core (−0.15 e) and the vinyl bridge (−0.13 e). **Fluorescence is emitted from the geometrically relaxed S1 minimum**: the vertical S1→S0 energy there is **2.322 eV (534.0 nm), f = 2.36**, giving a **Stokes shift of 0.411 eV**, in close agreement with the experimental glycerol value **0.385 eV** (582 nm → 710 nm). The separation of the bands is therefore caused by **excited-state structural relaxation** — an essentially planar, cyanine-like equalization of the conjugated-chain bond lengths (N⁺=C 1.326→1.376 Å; C–C vinyl 1.419→1.387 Å; C=C vinyl 1.365→1.403 Å; C–C phenyl 1.437→1.416 Å) plus only modest (10–15°) donor-aryl rotation — and **not** by a twisted (TICT) state: the backbone dihedral stays within 2° of trans-planar in both minima.

In the **isolated-molecule model** the absorption intensity is split over **two near-degenerate bright states** (S1 499.7 nm, f = 1.51; S2 430.3 nm, f = 1.01, both HOMO→LUMO-type NTOs), and the excitation hole sits mainly on the *fused-ring diphenylamino* arm (+0.50 e). The polar solution model concentrates the intensity in one bright S1 and switches the dominant donor arm. The environment therefore changes *which physical excitation carries the absorption* — the state correspondence is not preserved between the models.

All computed values above are CAM-B3LYP/def2-TZVP vertical energies (CPCM ε = 37.7 for the solution model). CAM-B3LYP blue-shifts the absolute bands by ≈0.6 eV relative to the glycerol experiment (a B3LYP check gives 601 nm, bracketing the 582 nm experiment from the other side); the state assignment, the relaxation mechanism and the Stokes-shift magnitude are the robust results.

## Models, software and calculation sequence

| # | Step | Software / backend | Method and key settings |
|---|------|--------------------|--------------------------|
| 1 | Structure build | RDKit 2025.09.5 (managed analysis program, `core` runtime) | isomeric SMILES → ETKDGv3 (24 conformers) → UFF relax; E-styryl verified (STEREOE; dihedral −179.0°) |
| 2 | Pre-optimization | xTB 6.7.1 | GFN2-xTB, gas phase, charge +1, closed shell |
| 3 | S0(EG) optimization | ORCA 6.1.1, 24 cores | CAM-B3LYP-D3(BJ)/def2-SVP, RIJCOSX/def2/J, TightSCF, Opt, CPCM ε = 37.7 (1,2-ethanediol) |
| 4 | S0(vac) optimization | ORCA 6.1.1, 24 cores | same, gas phase |
| 5 | Absorption (solution) | ORCA 6.1.1, 16 cores | TD-DFT (full RPA) CAM-B3LYP/def2-TZVP, 12 singlet roots, CPCM ε = 37.7, at S0(EG); DoNTO, UPOP |
| 6 | Absorption (vacuum) | ORCA 6.1.1, 16 cores | same without CPCM, at S0(vac) |
| 7 | S1(EG) optimization | ORCA 6.1.1, 32 cores | TDA-CAM-B3LYP-D3(BJ)/def2-SVP, Opt on IRoot 1 (NRoots 5), CPCM ε = 37.7 |
| 8 | Emission (solution) | ORCA 6.1.1, 24 cores | TD-DFT CAM-B3LYP/def2-TZVP, 6 roots, CPCM ε = 37.7, at S1(EG); DoNTO, UPOP |
| 9 | Functional check | ORCA 6.1.1, 16 cores | TD-DFT B3LYP-D3(BJ)/def2-TZVP, 6 roots, CPCM ε = 37.7, at S0(EG) |
| 10 | Analysis | managed analysis program (`core` runtime, numpy + RDKit) | parsing of states/spectra/NTO/charges; fragment charge sums; bond/dihedral/RMSD analysis |

All electronic-structure calculations are athermal (0 K vertical energies); no temperature-dependent model was used. The molecular graph, +1 charge and E configuration of the supplied WG-1 were preserved throughout. Every calculation ran as a managed native or analysis job; complete inputs, outputs and logs are retained under `outputs/execution_jobs/<job_id>/`.

## What the calculations establish

**1. The absorption band is a bright ICT S1 state, not a dark state or an orbital gap.** In the solution model S1 lies at 2.733 eV (453.7 nm) with f = 2.35 — by far the strongest low-energy transition (S2 is at 3.531 eV with f = 0.13). Its NTO is a single hole→particle pair, HOMO(202a) → LUMO(203a), weight 0.937, and the leading configurations are 201a→203a (45%) and 202a→203a (42%). In the isolated molecule S1 is at 2.481 eV (499.7 nm, f = 1.51) with S2 close by at 2.881 eV (430.3 nm, f = 1.01) — the two states are near-orthogonal mixtures of the same donor-orbital → LUMO excitations, which is why both carry HOMO→LUMO-like NTOs (0.969, 0.959). The lowest dark state in vacuum (S3, 3.60 eV, f = 0.03) lies well above S1 in solution.

**2. Emission comes from the relaxed S1 minimum.** The TDA optimization on root 1 relaxed smoothly (root-1 energy 2.581 → 2.150 eV over 16 steps, no root flipping; S2 stays 0.93 eV above). At that geometry the full TD-DFT S1 energy is 2.322 eV (534.0 nm, f = 2.36) — this is the fluorescence energy, and its NTO (202a→203a, 0.941) is the same ICT character as the absorbing state. The vertical absorption and emission energies use the same Hamiltonian and differ only by the geometry, so their difference isolates the relaxation effect.

**3. The Stokes shift is structural.** Relaxation equalizes the conjugated-chain bonds (single bonds shorten by 0.02–0.03 Å, double bonds lengthen by 0.04–0.05 Å), the chain stays planar (dihedral 3-4-5-6: −179.8° → −177.9°), the heavy-atom RMSD between the minima is 0.420 Å (max atom 1.046 Å), and donor-aryl torsions change by 10–15°. Computed Stokes shift 0.411 eV vs experimental 0.385 eV. No twisted (≈90°) state appears; the route's caution against inferring a TICT pathway from a single geometry is borne out — planar bond relaxation suffices.

**4. The environment switches the absorption-state character.** Vacuum: two bright states, hole on the fused-ring diphenylamino arm (+0.50 e), larger total charge transfer into the core+bridge (−0.41 e). Ethylene-glycol model: one bright state, hole on the styryl-bis(tolyl)amino arm (+0.26 e), core + vinyl accept electron density (−0.15/−0.13 e). The relaxed emitting state in solution is less charge-transfer-like than the vertical state (core Δq −0.059 e at the S1 geometry).

**5. Relation to the supplied experimental observations (context, not computed predictions).** The stronger fluorescence in viscous glycerol and in ethanol/petroleum-ether mixtures, and its increase with glycerol fraction, are consistent with viscous/poor solvents restricting the ~10–15° aryl rotations and bond relaxation that accompany S1 relaxation — i.e., suppression of a non-radiative channel. This is a hypothesis: no rates, viscosities or aggregates were computed, and the experimental solvents themselves were not modeled.

## Execution notes, failed attempts and unresolved questions

- Two structure-build submissions failed for non-scientific reasons (gVisor sandbox startup; a missing `JobContext` import) and were re-run; the RDKit vinyl-detection logic was corrected once (H-count convention).
- The first S1-optimization submission failed immediately on an ORCA 6 input error (`TDA` is not a simple-input keyword); TDA was moved into the `%tddft` block and the run repeated successfully.
- Three analysis submissions failed on fragment-assignment logic (ambiguous SMARTS matching; a neighbor list that could return H atoms) before the final graph-traversal implementation succeeded.
- Unresolved: absolute (not just relative) band positions remain functional-dependent — a range-separated-hybrid tuned to this chromophore, or higher-level EOM-CCSD on a smaller analogue, would be needed for quantitative wavelengths; excited-state Hessian confirmation of the S1 minimum and 0–0 (ZPE-corrected) energies were not computed; state-specific solvation, explicit solvent, aggregates and non-radiative rate theory were out of scope.

## Artifacts

- Inputs and builders: `data/inputs/system.json`, `code/build_wg1.py`, `code/analyze_wg1.py`, `code/orca/s0_eg.inp`, `code/orca/s0_vac.inp`, `code/orca/abs_eg.inp`, `code/orca/abs_vac.inp`, `code/orca/s1_eg.inp`, `code/orca/emi_eg.inp`, `code/orca/abs_eg_b3lyp.inp`
- Structures: `outputs/wg1/wg1_initial.xyz`, `outputs/wg1/wg1_xtb.xyz`, `outputs/wg1/wg1_s0_eg.xyz`, `outputs/wg1/wg1_s0_vac.xyz`, `outputs/wg1/wg1_s1_eg.xyz`
- Analysis results: `outputs/wg1/analysis_results.json`, `outputs/wg1/excited_states.csv`, `outputs/wg1/fragment_charges.csv`, `outputs/wg1/build_summary.json`
- Raw job evidence (stdout logs, geometries, GBW/property files): `outputs/execution_jobs/job_f500c334fe6a40d8ab05db9310fe5f25/` (build), `job_d7ec6633f2d840aea0d7cc28cfea5cab/` (xTB), `job_8249b9dd72f04eceb63f9c3e921c25c2/` (S0-EG), `job_a22266b737d146f1af3295d3bda9e4a8/` (S0-vac), `job_f191607d68664548acf133c9849e7424/` (absorption EG), `job_d242d7f7054b419bb3da91108c18c447/` (absorption vac), `job_e3e1909a325340988cffe631ada0e2e3/` (failed S1 attempt), `job_b8588f5e4b154b8d826875cd941a8a97/` (S1-EG), `job_8dc3ffb34be14ababecbc8c5009ab813/` (B3LYP check), `job_b00d038804034befb8351821ad0851c5/` (emission), `job_5d2a443a7b7548fd8a6686a0a9a47a51/` (final analysis)

Machine-readable conclusions with per-quantity definitions, conditions and uncertainty statements are in `report/results.json`.
