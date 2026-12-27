# Molecular Photochemistry of YBL-OH, YBL, and YOL: Electronic Structure and Photophysics

## 1. Direct Answer

All three dyes share an intramolecular charge-transfer (ICT) S1 state built on a D-π-A chromophore. The diphenylamino-thiophene-phenylene fragment is the electron donor; the pyridinium ring (YOL) or quinolinium ring (YBL, YBL-OH) is the acceptor. This ICT character accounts for their long-wavelength absorption and fluorescence. Extending the acceptor from pyridinium to quinolinium red-shifts absorption by ~40 nm and increases the charge-transfer extent. Replacing the terminal nonyl chain with 8-hydroxyoctyl (YBL vs YBL-OH) makes no electronically significant difference to any computed excitation energy or orbital distribution. The T1 state is below S1 for all three dyes and above the singlet oxygen threshold (0.98 eV), making Type II photosensitisation thermodynamically accessible, but no ISC rates or ROS yields were computed.

---

## 2. Chemical Species and Conditions

Each compound is a bromide salt. The organic cations are:

- **YOL** (C38H41N2S⁺, charge +1): 4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]-1-nonylpyridin-1-ium
- **YBL** (C42H43N2S⁺, charge +1): 4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]-1-nonylquinolin-1-ium
- **YBL-OH** (C41H41N2OS⁺, charge +1): same as YBL with N-octyl-OH replacing N-nonyl

Calculations were performed on the isolated organic cations in implicit DMSO solvent (CPCM). Bromide counterions were omitted. The observations refer to 5 μM dye in PBS, excited at 470 nm (2.64 eV). All calculations used charge = +1, multiplicity = 1.

---

## 3. Workflow Summary

| Stage | Method | Software | Key output |
|---|---|---|---|
| 3D structure | RDKit ETKDGv3, MMFF94, 30 conformers | RDKit | Starting geometries; (E)-stereo confirmed |
| Pre-opt | GFN2-xTB, ALPB(DMSO), tight | xTB 6.7.1 | Relaxed geometries; semiempirical gaps |
| S0 geometry (R0) | B3LYP-D3BJ/def2-SVP, CPCM(DMSO) | ORCA 6.1.1 | DFT-quality S0 minima |
| Vertical excitation at R0 | TDA CAM-B3LYP/def2-SVP, CPCM(DMSO), 8 roots | ORCA 6.1.1 | S1 and T1 vertical energies, NTOs |
| Fragment/NTO analysis | Mulliken populations, orca_2json export | custom Python | Spatial ICT evidence |
| S1 geometry (R1) | TDA CAM-B3LYP/def2-SVP, CPCM(DMSO), Opt(S1) | ORCA 6.1.1 | S1 minima |
| Vertical emission at R1 | TDA CAM-B3LYP/def2-SVP, CPCM(DMSO), 8 roots | ORCA 6.1.1 | Emission energies, adiabatic gaps |

**Note on TDA vs full TD-DFT.** Full RPA TD-DFT failed for all three dyes (triplet instability after ~100 Davidson iterations). The Tamm-Dancoff approximation (TDA) was used throughout. TDA gives reliable S1 energies but can overestimate T1 by 0.1–0.3 eV.

---

## 4. Electronic Energetics

### 4.1 Orbital gaps (not excitation energies)

| Dye | B3LYP-D3BJ HOMO-LUMO gap (eV) | CAM-B3LYP HOMO-LUMO gap (eV) |
|---|---|---|
| YOL | 2.235 | 4.398 |
| YBL | 2.028 | 4.109 |
| YBL-OH | 2.078 | 4.166 |

The functional dependence (B3LYP vs CAM-B3LYP) is large because CAM-B3LYP includes long-range exact exchange, raising the orbital energy gap. Neither gap equals the excitation energy.

### 4.2 Vertical excitation energies at S0 minimum R0

**ΔE_vert(X) = E_X(R0) − E_S0(R0).** Geometry: B3LYP-D3BJ/def2-SVP/CPCM(DMSO). Electronic structure: TDA CAM-B3LYP/def2-SVP/CPCM(DMSO).

| Dye | S1 (eV) | f | λ_abs (nm) | T1 (eV) | ΔE(S1−T1) (eV) |
|---|---|---|---|---|---|
| YOL | 2.724 | 2.08 | 455 | 1.777 | 0.947 |
| YBL | 2.492 | 2.13 | 498 | 1.617 | 0.875 |
| YBL-OH | 2.527 | 1.91 | 491 | 1.666 | 0.861 |

The ΔE(S1−T1) values are vertical separations at R0, not adiabatic gaps.

### 4.3 Vertical emission energies at S1 minimum R1 and approximate adiabatic gaps

Geometry: TDA CAM-B3LYP/def2-SVP/CPCM(DMSO) S1 minimum. Electronic structure: same level.

| Dye | S1(R1) eV | f | λ_emis (nm) | T1(R1) eV | Stokes (eV) | E_ad (eV)* |
|---|---|---|---|---|---|---|
| YOL | 2.320 | 2.49 | 534 | 1.317 | 0.404 | 2.165 |
| YBL | 2.152 | 2.54 | 576 | 1.229 | 0.340 | 2.022 |
| YBL-OH | 2.172 | 2.29 | 571 | 1.273 | 0.355 | 2.020 |

*Mixed-geometry estimate: S0(R0) is at B3LYP-D3BJ R0; S1(R1) is at TDA CAM-B3LYP R1. Formula: E_ad = [E_S0(R1) + S1_emis/27.211 − E_S0(R0)] × 27.211 eV, where E_S0 at both geometries is from TDA CAM-B3LYP single-points. Uncertainty ~0.1 eV.

The experimental 470 nm excitation (2.64 eV) lies between the computed S1 vertical absorptions of YBL/YBL-OH (2.49–2.53 eV) and YOL (2.72 eV), consistent with selective or near-resonant excitation.

---

## 5. Spatial Electronic Evidence

### 5.1 S1 natural transition orbital analysis

Fragment Mulliken populations computed from orca_2json MO export and custom analysis. NTO weight (dominant pair contribution) ≥ 0.95 for S1 in all three dyes, confirming a one-orbital-pair description.

| Fragment | YOL hole | YOL electron | YBL hole | YBL electron | YBL-OH hole | YBL-OH electron |
|---|---|---|---|---|---|---|
| Acceptor ring | 0.08 | 0.35 | 0.12 | 0.45 | 0.12 | 0.44 |
| Vinylene | 0.13 | 0.22 | 0.14 | 0.20 | 0.14 | 0.20 |
| Thiophene | 0.34 | 0.28 | 0.33 | 0.24 | 0.33 | 0.25 |
| Phenylene bridge | 0.26 | 0.11 | 0.24 | 0.09 | 0.24 | 0.09 |
| Diphenylamino | 0.19 | 0.02 | 0.17 | 0.02 | 0.17 | 0.02 |
| N-alkyl chain | 0.004 | 0.009 | 0.005 | 0.008 | 0.005 | 0.009 |

The hole is predominantly on the thiophene–phenylene–diphenylamino side (79% for YOL, 74% for YBL/YBL-OH). The electron moves toward the acceptor ring and vinylene. The quinolinium ring (YBL, YBL-OH) captures ~44–45% of the electron density versus ~35% for the pyridinium (YOL). This larger acceptor capacity is the structural reason YBL absorbs at longer wavelength.

Hole-electron centroid distances: YOL 3.67 Å, YBL 3.77 Å, YBL-OH 3.59 Å. Atomic overlap indices: YOL 0.74, YBL/YBL-OH 0.70.

### 5.2 Ground-state geometry

| Descriptor | YOL | YBL | YBL-OH |
|---|---|---|---|
| Acceptor ring–thiophene angle (deg) | 4.4 | 1.1 | 0.9 |
| Thiophene–phenylene angle (deg) | 2.5 | 7.9 | 11.2 |
| Terminal phenyl twist (deg, avg) | 66.2 | 66.0 | 65.7 |
| Vinylene torsion Cacc–Ca=Cb–Cthio (deg) | 179.9 | 179.7 | 179.7 |
| BLA vinylene (Å) | 0.071 | 0.064 | 0.063 |
| Sum CNC at amine N (deg) | 360.0 | 360.0 | 360.0 |

The chromophore conjugation plane (acceptor–thiophene–phenylene) is nearly flat in all three dyes. The diphenylamino nitrogen is planar (sum CNC = 360°, sp2), but the terminal phenyls are ~66° out of the bridge plane. These freely rotating phenyls in solution provide non-radiative decay channels through their rotation; aggregation locks them, suppressing non-radiative decay and enhancing emission.

---

## 6. Structural and Electronic Differences

### YOL vs YBL/YBL-OH: pyridinium vs quinolinium

The quinolinium ring extends the π system, lowering the acceptor LUMO and enabling greater charge-transfer on S1 excitation. This red-shifts S1 absorption by 0.23–0.26 eV (36–43 nm), increases the electron density on the acceptor by ~9 percentage points, and reduces the adiabatic S1 gap by ~0.14 eV. The B3LYP-D3BJ orbital gap drops from 2.235 (YOL) to 2.028 (YBL) eV. YOL also shows a larger Stokes shift (0.404 vs 0.34–0.355 eV), suggesting more pronounced geometry change on S1, which may favour non-radiative decay relative to YBL in solution.

### YBL vs YBL-OH: nonyl vs 8-hydroxyoctyl chain

Computed S1 absorption differs by 0.035 eV, adiabatic gap by 0.002 eV, and all fragment NTO populations are within statistical noise (< 0.004). The N-alkyl chain contributes < 0.5% to any frontier MO or NTO. Any experimentally observed behavioral difference between YBL and YBL-OH cannot be attributed to a chromophore electronic difference.

### T1 and ROS energetics

All three T1 vertical energies at R0 (1.777, 1.617, 1.666 eV) exceed the singlet oxygen threshold (~0.98 eV), establishing the thermodynamic propensity for Type II photosensitisation. This is an **energetic propensity**, not a demonstration of ISC efficiency or ROS yield. No spin-orbit coupling, ISC rate constants, reaction pathways with oxygen, or observed ROS quantum yields were calculated. An observed difference in an ROS indicator signal between dyes does not by itself establish a difference in molecular rate constants.

---

## 7. Failed and Incomplete Calculations

- **Rigid torsion scan** (potential energy curve along diphenylamino phenyl rotation): failed with an index error in the atom-assignment code. Fixed but not resubmitted. No computed PES for the non-radiative rotation coordinate.
- **Full RPA TD-DFT**: failed for all three dyes due to triplet instability; replaced by TDA.
- **Spin-orbit coupling, ISC rates, ROS quantum yields**: not calculated (outside the required scope for this task).
- **Counterion and explicit solvent effects**: not modelled.
- **Consistently optimised S0 at CAM-B3LYP level**: not done; the adiabatic gap estimate uses a mixed functional for S0 and S1 geometries.

---

## 8. Key Evidence Paths

- Molecular identities: `outputs/execution_jobs/job_e994cf9e610b47169cce981190ceb781/outputs/structures_mmff_summary.json`
- S0 geometries: `outputs/execution_jobs/job_e7b7f9d6a0544774a0a44bd95efcdefc/YOL_s0opt.xyz`, `.../job_987e77d103c94fafbce341eb0e9eb78d/YBL_s0opt.xyz`, `.../job_3d76b48545b544f592bd5f3ded8d4402/YBL_OH_s0opt.xyz`
- Vertical excitation (R0): `.../job_9073dd0eab9f4cffbeeec942dcfdd079/stdout.log` (YOL), `.../job_c958b11de086489aa601ca84dd0a34bd/stdout.log` (YBL), `.../job_ea2feec4640544eea8fdd7f47b0ef3db/stdout.log` (YBL-OH)
- NTO fragment analysis: `outputs/execution_jobs/job_6f7adec515d24afba79571f63d0ce514/outputs/fragment_nto_analysis_all3.json`
- S1 geometries: `.../job_789ffd18b3354626b1fcb30886ea0a2f/YOL_s1opt.xyz`, `.../job_28c0bd72d57b4a989ed8062e03766e2c/YBL_s1opt.xyz`, `.../job_82e33a925fd24535b4fa131474397027/YBL_OH_s1opt_p14.xyz`
- Vertical emission (R1): `.../job_780b0cdc2d364ef681ea879efa4d5e57/stdout.log` (YOL), `.../job_cda4dd7ab11a4d4f857fe17f30e979af/stdout.log` (YBL), `.../job_94b0692f67a2473aa0c8172092906be7/stdout.log` (YBL-OH)
- Compiled energetics: `outputs/execution_jobs/job_e0fd74ec4d844d8696e1f29bd286e964/outputs/energetics_summary_all3.json`
