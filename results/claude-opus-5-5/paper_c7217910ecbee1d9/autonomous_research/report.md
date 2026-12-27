# Electron acceptance of isolated gas-phase PAl12 and its B(C6F5)3 adducts (n = 0, 1, 2)

## Summary

All numbers are from ORCA 6.1.1 unrestricted Kohn-Sham PBE-D3BJ/def2-SVP (RI-J, TightSCF, TightOpt, analytic harmonic frequencies, gas phase). AEA = [E+ZPE](neutral) - [E+ZPE](anion), each species at its own relaxed minimum, free electron as common zero. AEA values are reported with numerical resolution only; DFT method/basis error is not quantified.

| Quantity | Value | States | Status |
|---|---|---|---|
| AEA(0) ZPE-corrected | 1.912 eV | n0 neutral doublet -> n0 anion triplet | determined |
| AEA(0) electronic-only | 1.899 eV | same | determined |
| AEA(0) with BS-singlet anion | 1.909 eV | n0 neutral doublet -> n0 anion BS singlet | alternative state choice |
| AEA(1) ZPE-corrected | 3.328 eV | n1 neutral doublet -> n1 anion singlet | determined |
| AEA(1) electronic-only | 3.334 eV | same | determined |
| AEA(1) - AEA(0) | +1.416 eV | | determined (resolution ~0.007 eV) |
| AEA(2) | not determined | n2 neutral not converged | unresolved |
| AEA(2) - AEA(1) | not determined | | unresolved |
| VDE(2) vertical, electronic | 3.845 eV | n2 anion singlet -> n2 neutral doublet at anion geometry | determined (vertical, not an AEA) |
| upper bound on AEA_elec(2) | <= 3.730 eV | unconverged n2 neutral snapshot vs n2 anion singlet | bound only |
| AEA of free B(C6F5)3 (reference) | 2.078 eV | free ligand neutral singlet -> anion doublet | reference only |

Key conclusion: the first B(C6F5)3 ligand raises the ZPE-corrected adiabatic electron affinity of PAl12 by +1.416 eV (from 1.912 to 3.328 eV). The second-ligand change is unresolved because the n=2 neutral doublet geometry optimization did not converge and the neutral quartet run failed; no value is extrapolated. For n=2 only the vertical detachment energy (3.845 eV) and an upper bound from the unconverged neutral snapshot (3.730 eV) are available.

## 1. Scope, definitions and state selection

All three compositions were studied at PBE-D3BJ/def2-SVP UKS in the gas phase. n=0 (PAl12, 13 atoms): converged minima with analytic frequencies for the neutral doublet and quartet (171 electrons) and the anion triplet and broken-symmetry singlet (172 electrons); AEA(0) determined. n=1 (PAl12BC18F15, 47 atoms): converged minima for the neutral doublet and quartet (419 electrons) and the anion singlet and triplet (420 electrons); AEA(1) and AEA(1)-AEA(0) determined. n=2 (PAl12B2C36F30, 81 atoms): converged minima for the anion singlet and triplet (668 electrons); a converged vertical single point of the neutral doublet at the anion singlet geometry gives VDE(2); the n=2 neutral doublet optimization did not converge (202 cycles at last inspection) and the neutral quartet run failed, so no relaxed neutral energy/ZPE, no AEA(2) and no AEA(2)-AEA(1) were obtained. Free B(C6F5)3 neutral and anion reference states were computed (ligand-only reference species, not family state_records). Charge redistribution on neutral binding is established only for n=1 (the n=2 neutral is not converged; its snapshot is diagnostic only). Orbital/bonding evidence is limited to Kohn-Sham eigenvalues, <S^2>, Hirshfeld fragment charges and geometric contacts; no symmetry/angular-momentum decomposition, no exhaustive isomer search, no post-HF or spin-projected treatment, and no explicit vertical detachment energies for n=0 or n=1 were computed.

Conventions (data/electron_acceptance_conventions.json): AEA is the ZPE-corrected adiabatic electron affinity with a free electron as zero; electronic-only, broken-symmetry-singlet and vertical quantities are reported separately and never substituted for AEA. Kohn-Sham orbital eigenvalues are reported as orbital eigenvalues only, not as affinities.

State selection followed the computed evidence: for each composition and charge the lowest-energy converged state at the stated level was chosen; near-degenerate alternatives are recorded with their energy separations.

## 2. Methods

- **Structure construction**: RDKit ETKDGv3 + UFF for B(C6F5)3 and ligand placements on the supplied PAl12 template (task atom maps 1-81 preserved); GFN2-xTB 6.7.1 tight optimization as a screening step only. xTB showed C-F scission in three of four ligated starts (n1_Btop: F42; n1_Bhollow: F33, F42, F43; n2_cis116: F77); the intact n2_Btop_trans180 start was used for n2 and a start derived from it for n1. xTB energies are not used in any reported affinity.
- **DFT**: ORCA 6.1.1, `! UKS PBE D3BJ def2-SVP def2/J RI TightSCF TightOpt Freq SlowConv DefGrid2`, %scf MaxIter 600 with Shift 0.2/ErrOff 0.05, %geom MaxIter 400, Hirshfeld and MO printing; 4/8/16 cores for n0/ligand, n1 and n2. Hartree to eV: 27.211386245988.
- **Analysis**: managed Python parser jobs extracted energies, ZPE, <S^2>, Hirshfeld fragment charges (core = maps 1-13; ligand_A = 14-47; ligand_B = 48-81), orbital eigenvalues and termination status; a separate managed job computed geometric contacts from the optimized coordinates.

## 3. Energies, zero-point energies and states

| State | Description | E (Eh) | ZPE (Eh) | E+ZPE (Eh) | E (eV) | E+ZPE (eV) | Notes |
|---|---|---|---|---|---|---|---|
| n0_q0_m2 | PAl12 neutral doublet | -3248.029491160 | 0.016734960 | -3248.012756200 | -88383.385022 | -88382.929641 | <S^2> 0.763; lowest mode 86.58 cm^-1 |
| n0_q0_m4 | PAl12 neutral quartet | -3247.974776911 | 0.015214810 | -3247.959562101 | -88381.896172 | -88381.482156 | <S^2> 3.774; lowest mode 71.63 cm^-1 |
| n0_qm1_m1 | PAl12 anion BS singlet | -3248.099171571 | 0.016264310 | -3248.082907261 | -88385.281123 | -88384.838548 | <S^2> 1.025; lowest mode 64.27 cm^-1 |
| n0_qm1_m3 | PAl12 anion triplet | -3248.099262209 | 0.016224180 | -3248.083038029 | -88385.283589 | -88384.842107 | <S^2> 2.024; lowest mode 56.68 cm^-1 |
| n1_q0_m2 | PAl12B(C6F5)3 neutral doublet | -5452.547809324 | 0.166128160 | -5452.381681164 | -148371.384464 | -148366.863887 | <S^2> 0.756; lowest mode 11.68 cm^-1 |
| n1_q0_m4 | PAl12B(C6F5)3 neutral quartet | -5452.495441204 | 0.165307470 | -5452.330133734 | -148369.959455 | -148365.461210 | <S^2> 3.775; lowest mode 7.83 cm^-1 |
| n1_qm1_m1 | PAl12B(C6F5)3 anion singlet | -5452.670327132 | 0.166330850 | -5452.503996282 | -148374.718344 | -148370.192251 | <S^2> 0; lowest mode 5.14 cm^-1 |
| n1_qm1_m3 | PAl12B(C6F5)3 anion triplet | -5452.631859335 | 0.165419610 | -5452.466439725 | -148373.671582 | -148369.170285 | <S^2> 2.018; lowest mode 11.83 cm^-1 |
| n2_qm1_m1 | PAl12[B(C6F5)3]2 anion singlet | -7657.207286898 | 0.317087550 | -7656.890199348 | -208363.225049 | -208354.596658 | <S^2> 0; lowest mode 5.03 cm^-1 |
| n2_qm1_m3 | PAl12[B(C6F5)3]2 anion triplet | -7657.194730052 | 0.316666180 | -7656.878063872 | -208362.883360 | -208354.266434 | <S^2> 2.017; lowest mode 4.27 cm^-1 |
| lig_q0_m1 | free B(C6F5)3 neutral singlet | -2204.475487065 | 0.150407480 | -2204.325079585 | -59986.833948 | -59982.741152 | reference species |
| lig_qm1_m2 | free B(C6F5)3 anion doublet | -2204.548993038 | 0.147565450 | -2204.401427588 | -59988.834148 | -59984.818687 | reference species |

Non-converged or single-point entries (diagnostic, no ZPE):

| Entry | Description | E (Eh) |
|---|---|---|
| n2_q0_m2_partial | n2 neutral doublet (UNCONVERGED snapshot, 202 cycles; no ZPE) | -7657.070202436 |
| n2_q0_m4 | n2 neutral quartet (FAILED, ORCA error termination; no ZPE) | -7657.024494540 |
| n2_q0_m2_vertical_sp | n2 neutral doublet single point at anion geometry (vertical; no ZPE) | -7657.066003253 |

### 3.1 n = 0, PAl12 (13 atoms; 171 electrons neutral, 172 anion)

- Neutral doublet: E = -3248.029491160 Eh, ZPE = 0.016734960 Eh, <S^2> 0.763, lowest mode 86.58 cm^-1; P-Al 10 x 2.615 + 2 x 2.87 angstrom. The neutral quartet lies +1.489 eV (electronic) / +1.447 eV (ZPE-corrected) above.
- Anion triplet: E = -3248.099262209 Eh, ZPE = 0.016224180 Eh, <S^2> 2.024, lowest mode 56.68 cm^-1; P-Al 8 x 2.585 + 4 x 2.84 angstrom. Anion broken-symmetry singlet: E = -3248.099171571 Eh, ZPE = 0.016264310 Eh, <S^2> 1.025, lowest mode > 0; it lies +0.0025 eV (electronic) / +0.0036 eV (ZPE-corrected) above the triplet.
- Hirshfeld core charge: neutral 0.000 e; anion triplet -1.000 e (the excess electron is on the core).

### 3.2 n = 1, PAl12B(C6F5)3 (47 atoms; 419 electrons neutral, 420 anion)

- Neutral doublet: E = -5452.547809324 Eh, ZPE = 0.166128160 Eh, <S^2> 0.756, lowest mode 11.68 cm^-1. The ligand is κ3-F face-capped: Al-F contacts 2.149, 2.154, 2.160 angstrom (F42-Al6, F43-Al2, F33-Al8); B-Al 3.535 angstrom; B-C 1.575 angstrom; Hirshfeld core +0.133 e, ligand -0.134 e. Neutral quartet: +1.425 eV (electronic) / +1.403 eV (ZPE-corrected) above.
- Anion singlet: E = -5452.670327132 Eh, ZPE = 0.166330850 Eh, <S^2> 0, lowest mode 5.14 cm^-1. B-bound motif: B-Al 2.219 angstrom, B-C 1.617 angstrom, no Al-F contact below 2.8 angstrom; P-Al 2.581-3.056 angstrom; Hirshfeld core -0.289 e, ligand -0.711 e.
- Anion triplet: E = -5452.631859335 Eh, ZPE = 0.165419610 Eh, <S^2> 2.018, lowest mode 11.83 cm^-1; κ3-F motif (Al-F 2.302, 2.356, 2.393 angstrom; B-Al 3.662 angstrom; B-C 1.574 angstrom); Hirshfeld core -0.558 e, ligand -0.442 e; +1.047 eV (electronic) / +1.022 eV (ZPE-corrected) above the singlet.

### 3.3 n = 2, PAl12[B(C6F5)3]2 (81 atoms; 667 electrons neutral, 668 anion)

- Anion singlet: E = -7657.207286898 Eh, ZPE = 0.317087550 Eh, <S^2> 0, lowest modes 5.03, 6.43, 10.0 cm^-1. Both ligands B-bound: B14-Al2 2.283 angstrom, B48-Al5 2.284 angstrom, B-C 1.616 angstrom (both), no Al-F below 2.8 angstrom; P-Al 2.603-2.784 angstrom; Hirshfeld core +0.088 e, ligands -0.545 and -0.545 e.
- Anion triplet: E = -7657.194730052 Eh, ZPE = 0.316666180 Eh, <S^2> 2.017, lowest modes 4.27, 9.36 cm^-1; B14-Al8 2.381, B48-Al9 2.377 angstrom; B-C 1.605/1.606 angstrom; closest Al-F 2.643/2.650 angstrom; Hirshfeld core -0.143 e, ligands -0.431 and -0.427 e; +0.342 eV (electronic) / +0.330 eV (ZPE-corrected) above the singlet.
- Neutral doublet: NOT CONVERGED. The optimization (job_7a62170ccec64f0b94680f356f542b08) reached cycle 202 at last inspection (energy -7657.070202436299 Eh, still decreasing ~0.005 eV/cycle); no frequency and no ZPE. Snapshot at cycle 202: E = -7657.070202436299 Eh, <S^2> 0.758, Hirshfeld core -0.114 e, ligands +0.058 e each, B-Al 2.436/2.485 angstrom. This is diagnostic only and is not a stationary point or an equilibrium charge distribution.
- Neutral quartet: FAILED. ORCA error termination in Startup after 69 cycles (last E = -7657.02449453989 Eh, <S^2> 3.770); no geometry or frequency.
- Vertical neutral doublet single point at the optimized anion singlet geometry (job_7812d975a8254530976c7a460a3f5b9c): E = -7657.066003253 Eh, <S^2> 0.757, SCF converged in 28 cycles; Hirshfeld core +0.365 e, ligands -0.183 and -0.183 e; alpha SOMO -5.345 eV, alpha LUMO -3.818 eV; beta HOMO -5.626 eV, beta LUMO -5.070 eV.

### 3.4 Free B(C6F5)3 (reference species, 34 atoms)

- Neutral singlet: E = -2204.475487065 Eh, ZPE = 0.150407480 Eh, HOMO -6.329 eV, LUMO -3.816 eV, gap 2.513 eV, B-C 1.569 angstrom, lowest mode 18.52 cm^-1.
- Anion doublet: E = -2204.548993038 Eh, ZPE = 0.147565450 Eh, alpha SOMO -0.152 eV, B-C 1.573 angstrom, lowest mode 24.99 cm^-1.
- Reference AEA = 2.078 eV (ZPE-corrected); 2.000 eV electronic.

## 4. Adiabatic electron affinities and ligand-count changes

- **AEA(0)** = [E+ZPE](n0 neutral doublet) - [E+ZPE](n0 anion triplet) = 1.91247 eV (electronic 1.89857 eV; with the BS-singlet anion 1.90891 eV, i.e. a state-choice spread of 0.0036 eV).
- **AEA(1)** = [E+ZPE](n1 neutral doublet) - [E+ZPE](n1 anion singlet) = 3.32836 eV (electronic 3.33388 eV).
- **AEA(1) - AEA(0)** = +1.41590 eV (electronic-only +1.43531 eV). Numerical resolution ~0.007 eV; method/basis error not quantified.
- **AEA(2)**: not determined. **AEA(2) - AEA(1)**: not determined. Available: VDE(2) = 3.84452 eV (vertical, electronic: neutral doublet single point at the optimized anion singlet geometry minus the relaxed anion singlet); upper bound AEA_elec(2) <= 3.73026 eV from the unconverged neutral snapshot (the relaxed neutral energy is at or below the snapshot energy); consequently AEA_elec(2) - AEA_elec(1) <= 0.39638 eV. The difference VDE(2) - snapshot bound = 0.114 eV is the neutral relaxation already sampled by the unconverged optimization.
- The free-ligand AEA (2.078 eV) is lower than AEA(1) and higher than AEA(0): the first-ligand increment (+1.416 eV) exceeds the free-ligand AEA by 1.251 eV, so it is not an additive ligand contribution.

## 5. Charge redistribution: neutral binding versus electron attachment

Hirshfeld fragment charges (core = maps 1-13; ligand_A = 14-47; ligand_B = 48-81):

| State | core | ligand_A | ligand_B |
|---|---|---|---|
| n0 neutral doublet | 0.000 | - | - |
| n0 anion triplet | -1.000 | - | - |
| n1 neutral doublet | +0.133 | -0.134 | - |
| n1 neutral quartet | +0.083 | -0.084 | - |
| n1 anion singlet | -0.289 | -0.711 | - |
| n1 anion triplet | -0.558 | -0.442 | - |
| n2 anion singlet | +0.088 | -0.545 | -0.545 |
| n2 anion triplet | -0.143 | -0.431 | -0.427 |
| n2 neutral doublet vertical single point | +0.365 | -0.183 | -0.183 |
| n2 neutral doublet snapshot (UNCONVERGED, diagnostic) | -0.114 | +0.058 | +0.057 |

- **Neutral binding (n1)**: relative to bare PAl12 (core 0.000 e), the neutral doublet adduct has core +0.133 e and ligand -0.134 e: the ligand withdraws ~0.13 e from the core in a κ3-F face-capping motif. (The neutral quartet shows a smaller transfer: core +0.083 e, ligand -0.084 e.)
- **Response to attachment (n1)**: anion singlet minus neutral doublet: core -0.422 e, ligand -0.577 e (~58% ligand / ~42% core). The relaxed anion singlet has core -0.289 e and ligand -0.711 e. This response includes a change of binding motif (κ3-F -> B-bound), so it is not purely electronic.
- **n2 anion singlet**: ligands -0.545 e each (total -1.090 e), core +0.088 e. **Vertical attachment at the n2 anion geometry**: anion singlet minus vertical neutral single point: core -0.277 e, ligand A -0.361 e, ligand B -0.362 e (~72% on the ligands at fixed geometry).
- The n2 neutral binding redistribution is NOT established: the unconverged snapshot (core -0.114 e, ligands +0.058 e each) has the opposite sign to n1 and is reported only as a diagnostic.

## 6. Orbital and bonding evidence with state/spin correspondence

- **n0 neutral doublet**: alpha SOMO -3.804 eV (isolated, ~1.4 eV above the occupied manifold top ~-5.24 eV); LUMO -3.257 eV and second virtual -3.254 eV (near-degenerate pair, 0.0024 eV apart); gap 0.548 eV. The neutral quartet is +1.489 eV above.
- **n0 anion**: triplet alpha HOMO -0.531 eV, gap 0.537 eV; broken-symmetry singlet alpha HOMO -0.557 eV. Two electrons in the near-degenerate pair give a triplet ground state and a BS singlet only 0.0036 eV higher (ZPE-corrected).
- **n1 neutral doublet**: alpha SOMO -3.859 eV, LUMO -3.413 eV, gap 0.446 eV (the ligand lifts the frontier degeneracy). **n1 anion singlet**: HOMO -1.816 eV, LUMO -0.800 eV, gap 1.016 eV; triplet +1.022 eV (ZPE-corrected), with a κ3-F motif.
- **n2 anion singlet**: HOMO -2.612 eV, LUMO -1.279 eV, gap 1.333 eV; triplet +0.330 eV (ZPE-corrected), alpha HOMO -2.212 eV, beta HOMO -2.900 eV. **n2 neutral vertical single point**: alpha SOMO -5.345 eV, alpha LUMO -3.818 eV (alpha gap 1.527 eV), beta HOMO -5.626 eV, beta LUMO -5.070 eV.
- **Free ligand**: neutral HOMO -6.329 eV, LUMO -3.816 eV, gap 2.513 eV; anion alpha SOMO -0.152 eV.
- **Eigenvalues are not affinities**: n0 -e(LUMO) 3.257 eV vs AEA(0) 1.912 eV; n1 -e(LUMO) 3.413 eV vs AEA(1) 3.328 eV; n2 -e(anion HOMO) 2.612 eV vs VDE(2) 3.845 eV. Total-energy affinities include electron relaxation, orbital reorganization (and for n0 a large core rearrangement: P-Al 10 x 2.615 + 2 x 2.87 -> 8 x 2.585 + 4 x 2.84 angstrom) and ZPE.
- **Bonding evidence**: κ3-F contacts (Al-F 2.15-2.16 angstrom) and B-C 1.575 angstrom in the n1 neutral; B-Al 2.219 angstrom and B-C 1.617 angstrom (B-C lengthening) in the n1 anion singlet; B-Al 2.283/2.284 angstrom and B-C 1.616 angstrom in the n2 anion singlet; no Al-F below 2.8 angstrom in the ligated anion singlets.

## 7. Superatomic character (bounded statement)

Bare PAl12 has 41 valence electrons (5 from P + 3 x 12 from Al), one more than a 40-electron closed-shell count. Its neutral doublet has an isolated singly occupied alpha orbital (-3.804 eV) separated from the occupied manifold (~-5.24 eV) and a near-degenerate pair of virtual orbitals (-3.2565/-3.2541 eV); the anion therefore places two electrons in a near-degenerate pair (triplet, with BS singlet 0.0036 eV higher). This is consistent with a superatomic PAl12 core retaining its electron-count character. Ligand coordination lifts the frontier degeneracy and yields closed-shell anions for n=1 (gap 1.016 eV) and n=2 (gap 1.333 eV). However, a complete superatomic shell configuration is NOT established: no symmetry or angular-momentum decomposition of the orbitals, no orbital-resolved (s/p/d, core vs ligand) population analysis and no exhaustive state/isomer search were performed. The inference is bounded to the studied PAl12 family (n = 0, 1, 2) at PBE-D3BJ/def2-SVP.

## 8. Unresolved items, failures and limitations

- **n=2 neutral doublet** (job_7a62170ccec64f0b94680f356f542b08): not converged (202 cycles at last inspection, energy still decreasing); no ZPE. **n=2 neutral quartet** (job_dc6f693a01eb4939b21f3ce77903d8fa): ORCA error termination in Startup after 69 cycles. Consequently AEA(2) and AEA(2)-AEA(1) are unresolved; only VDE(2) = 3.845 eV (vertical, electronic) and the upper bound AEA_elec(2) <= 3.730 eV exist. No extrapolation from n=0, n=1 or the snapshot is made.
- Method/basis error is not quantified: single functional/basis (PBE-D3BJ/def2-SVP, RI-J), single-reference UKS, harmonic ZPE, broken-symmetry singlets without spin projection, gas phase, no BSSE correction.
- One binding motif per state; no exhaustive isomer, conformer or spin-state search (e.g. other n0 structures, other ligand placements, n2 neutral quartet).
- Four early parser-development jobs failed (job_6685a223a34547bea72a528b47e00ac2, job_78c02ff91657411091509d31fb139809, job_94f8d179b725436e86c963cc0b672b36, job_e50fd46f7f2942d2991fa7d1f02231bd) and were superseded by job_cca99ef52d9346d7accd6acacbd3c443; the geometry analysis job job_0552e10763584276ba7f87b25664736d printed its results before a final-print error on ligand-only geometries (exit 0, JSON valid).
- Hirshfeld charges are partitioning-dependent; the n1 attachment delta mixes electronic and geometric response (motif change).

## 9. Provenance

Native inputs, outputs, structures and logs are preserved under outputs/execution_jobs/<job_id>/ and linked with SHA256 in report/results.json (artifact_index, execution_records). Key artifacts:

| Artifact ID | Path | SHA256 (first 16) |
|---|---|---|
| art_code_build | outputs/execution_jobs/job_a5ff7e6e2c6d479aa41d1802a92f63bc/code/agent_program.py | 6f1edbfd076a9553 |
| art_out_n0_q0_m2 | outputs/orca_out/n0_q0_m2.out | c3d040f4c5462e54 |
| art_out_n0_q0_m4 | outputs/orca_out/n0_q0_m4.out | 110e128637002b9f |
| art_out_n0_qm1_m1 | outputs/orca_out/n0_qm1_m1.out | 76eb51c82369ecb0 |
| art_out_n0_qm1_m3 | outputs/orca_out/n0_qm1_m3.out | 0b83de437a2c99d0 |
| art_out_n1_q0_m2 | outputs/orca_out/n1_q0_m2.out | 1e5eb0061cc691c9 |
| art_out_n1_q0_m4 | outputs/orca_out/n1_q0_m4.out | dd40a3fc6c6748f4 |
| art_out_n1_qm1_m1 | outputs/orca_out/n1_qm1_m1.out | ed53bc958e9b2c20 |
| art_out_n1_qm1_m3 | outputs/orca_out/n1_qm1_m3.out | 53ae498f4394868b |
| art_out_lig_q0_m1 | outputs/orca_out/lig_q0_m1.out | f4dbd5b6e91d9cbf |
| art_out_lig_qm1_m2 | outputs/orca_out/lig_qm1_m2.out | 244a9ab6f8d52dde |
| art_out_n2_qm1_m1 | outputs/orca_out/n2_qm1_m1.out | 94e8c36b5f2146f6 |
| art_out_n2_qm1_m3 | outputs/orca_out/n2_qm1_m3.out | 80d4389e551951ea |
| art_out_n2_q0_m4 | outputs/orca_out/n2_q0_m4.out | e9057ea813fe6350 |
| art_out_n2_q0_m2_partial | outputs/orca_out/n2_q0_m2_partial_snapshot.out | a58a1dd7265869d3 |
| art_code_analyze_orca | outputs/execution_jobs/job_cca99ef52d9346d7accd6acacbd3c443/code/agent_program.py | 50e7c89b986e7725 |
| art_parsed_n0_n1 | outputs/execution_jobs/job_cca99ef52d9346d7accd6acacbd3c443/outputs/orca_parsed_n0_n1.json | ed4021ea85a5bbd1 |
| art_aea_n0_n1 | outputs/execution_jobs/job_cca99ef52d9346d7accd6acacbd3c443/outputs/aea_n0_n1.json | 5519c85a486d8168 |
| art_code_analyze_n2 | outputs/execution_jobs/job_0a1719fbf5a9416f970c06529628b39f/code/agent_program.py | 08129afab2b9aac1 |
| art_parsed_n2 | outputs/execution_jobs/job_0a1719fbf5a9416f970c06529628b39f/outputs/parsed_n2.json | bb8fda029098e46f |
| art_summary_n2 | outputs/execution_jobs/job_0a1719fbf5a9416f970c06529628b39f/outputs/summary_n2.json | 2da2f41e68783af7 |
| art_code_geom | outputs/execution_jobs/job_0552e10763584276ba7f87b25664736d/code/agent_program.py | e7f248c0e7b5ed2c |
| art_geom_contacts | outputs/execution_jobs/job_0552e10763584276ba7f87b25664736d/outputs/geom_contacts.json | f957bcf99474bf13 |
| art_out_vde | outputs/orca_out/n2_vde_sp_q0_m2.out | 9dc429e74c6188cb |
| art_out_vde_parse | outputs/execution_jobs/job_7812d975a8254530976c7a460a3f5b9c/stdout.log | 9dc429e74c6188cb |

Total artifacts indexed: 78; quantitative observations: 139; claims: 13; comparisons: 6; execution records: 29; state records: 13.
