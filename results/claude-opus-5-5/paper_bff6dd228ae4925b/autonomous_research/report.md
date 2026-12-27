# Charge-separation destinations in heteroleptic Pd2 cages C_P and C_T

C_P = cis-[Pd2(P)2(F)2]4+ (P = 10-methylphenothiazine bis(3-pyridylethynyl) donor), C_T = cis-[Pd2(T)2(F)2]4+ (T = methoxyphenyl-bis(dimethylfluorenyl)amine donor), F = 2,7-bis(3-pyridyl)fluorenone acceptor. Intact +4 cations in acetonitrile, no counterions.

## 1. Direct answer

**Structural accommodation (reported separately from thermodynamics).** Both cages hold the cis-[Pd2L2F2]4+ lantern topology without strain at the metal. PdN4 nodes are square planar (Pd–N 1.985–2.007 Å, τ4 ≤ 0.042), and no bonds broke or formed on optimization. The short F ligands (N···N 13.4–13.7 Å) set Pd···Pd = 14.61 Å (C_P) and 15.09 Å (C_T). The longer donors (P N···N 15.4–15.7 Å, T 16.3 Å) take up the length mismatch by bowing outward: their centroids sit 5.4 Å (P) and 7.3 Å (T) off the Pd···Pd axis, against 3.3–3.5 Å for F. Closest interligand contacts are H···H 2.40 Å (C_P) and 2.53 Å (C_T).

**Ground-state donation and acceptance.** In both cages the HOMO and the hole are on the donor ligand and the LUMO and an added electron are on F. Pd contributes 0% to HOMO and LUMO.
- Replacing P by T raises the donor HOMO by 0.42 eV (−5.35 → −4.93 eV) and lowers the xTB vertical IP by 0.36 eV.
- The F acceptor stays essentially unchanged: ΔEA ≈ 0.00 eV (xTB) and −0.10 eV (DFT).
- Chemical origin: T is a more electron-rich triarylamine with a p-methoxyphenyl donor arm and no ethynyl conjugation into the pyridyls.
- This matches the experimental ordering E_ox(C_T) = +0.34 V < E_ox(C_P) = +0.47 V vs Fc/Fc+. Those values were measured in different solvents.

**Thermodynamic feasibility.** Shared model: ΔG = E_ox(D) − E_red(A) − E_00(D) − E_C, in eV per electron transfer, with E_C = 0.04 eV.

| Channel | ΔG nominal (eV) | Analyzed span (eV) | Verdict within model |
|---|---|---|---|
| P*→F (C_P) | **−0.71** | −0.83 to −0.65 | Plausible (sign holds) |
| P*→Pd (C_P) | **+0.21** | +0.10 to +0.66 | Not plausible (endergonic throughout) |
| T*→F (C_T) | **−1.09** | −1.10 to −1.08 | Plausible (sign holds) |
| T*→Pd (C_T) | **−0.22** | −0.23 to +0.27 | Unresolved sign; at most marginal |

**Comparative tendencies.**
- **F is favored over Pd in both cages by 0.87–1.35 eV.** This gap comes only from computed orbital offsets, so it does not depend on the experimental inputs.
- **T*→F is more exergonic than P*→F by 0.38 eV nominal.** The difference is 0.25–0.45 eV across the E_00 envelopes and 0.27 eV with a harmonized reduction reference.
- **Explicit open-shell DFT of the one-electron-reduced cages puts the added electron entirely on F.** Spin on F is 1.00 (C_P) and 0.997 (C_T); spin on Pd is 0.000 in both. This independently rules out a Pd-centred reduced state at the 4+ geometry.
- The robust result is that F is the charge-separation destination in both cages, with the larger driving force in C_T. The absolute sign of T*→Pd is not robust.

**What this does and does not establish.** These results establish thermodynamic plausibility within a declared mixed-data model. They do not give transfer rates, branching fractions, recombination lifetimes or assembly kinetics. A larger driving force does not imply faster transfer: no couplings or reorganization energies were computed, and inverted-region behavior is possible.

## 2. Methods, software and parameters

Workflow (actual sequence):
1. **Cage construction** (RDKit ETKDG/MMFF ligand conformers, Kabsch/lone-pair fitting onto square-planar Pd sites). Builders v1, v2 and v3; v3 is a clash-aware sequential rigid lantern build with atom-fragment labels.
2. **GFN-FF/ALPB pre-optimization** (xtb). This **failed** for both cages: LAPACK sytrf factorization failure for C_P, and |grad| > 500 for C_T. The logs are preserved, and the stage was skipped.
3. **GFN2-xTB/ALPB(acetonitrile) full optimization** of both 4+ cages, singlet. Converged after 176 cycles (C_P, 178 atoms) and 88 cycles (C_T, 262 atoms).
4. **Geometry analysis**: connectivity, Pd–N, N–Pd–N, τ4, Pd···Pd, ligand span and bowing.
5. **GFN2-xTB/ALPB vertical 5+ and 3+ doublets** at the 4+ geometry, giving fragment hole/electron fractions and vertical IP/EA.
6. **ORCA B3LYP-D3BJ/def2-SVP, def2/J RIJCOSX, CPCM(acetonitrile), TightSCF** single points of the 4+ cages (RKS, 24 cores). SCF converged in 15 cycles for each. E(C_P) = −5591.670647 Eh, E(C_T) = −6495.049857 Eh.
7. **Fragment MO decomposition** (Pd, Pd d, donor, F) and a ranked search of virtuals by Pd 4d character, used to build the Pd acceptor reference.
8. **PET energy balance** for four channels, with input-sensitivity spans and alternative conventions.
9. **UKS B3LYP-D3BJ/def2-SVP CPCM(MeCN)** vertical 3+ doublets of both cages, giving spin-density localization. Both converged in 21 cycles. E(C_P 3+) = −5591.787327 Eh, E(C_T 3+) = −6495.163022 Eh.

Temperature: electronic-structure calculations are 0 K electronic energies. The experimental inputs are room-temperature solution data. No thermal corrections were applied, and none are needed for the reference model.

**Physical inputs supplied independently (from `data/system.json`, not computed):**
- E_ox / E_red (vs Fc/Fc+): C_P +0.47 / −1.60 V (acetonitrile; N-hexyl P analogue); C_T +0.34 / −1.49 V (DMSO).
- E_00 (free donor absorption/emission crossing): P 2.737 eV (acetonitrile, N-hexyl analogue), envelope 2.681–2.855 eV; T 2.880 eV (DMSO), envelope 2.869–2.890 eV. These envelopes are digitization sensitivities, not confidence intervals.
- E_C = 0.04 eV (supplied estimate for a 10 Å separation in acetonitrile).

**Pd effective reduction reference (computed, distinct from the experimental F reduction).** The cages have no clean Pd σ* (dx²−y²) LUMO. Pd 4d character is spread over mixed virtuals carrying at most 15.5% (C_P) or 15.3% (C_T) Pd d. The higher virtuals with 41–57% Pd are Pd s/p type (Pd d < 1.2%) and lie about 3.2–3.3 eV above the LUMO.

I defined E_red(Pd) = E_red(F, exp) − ΔE, where ΔE = ε(Pd-d-bearing virtual) − ε(LUMO, F) in the same cage and model. Nominal ΔE is the lowest Pd-d-bearing virtual: 0.921 eV (C_P, MO 413) and 0.870 eV (C_T, MO 545). The sensitivity span is the low-lying Pd-d band, up to 1.312 eV (C_P) and 1.347 eV (C_T). This gives E_red(Pd) = −2.521 V (C_P) and −2.360 V (C_T) vs Fc/Fc+.

Justification: the Pd and F acceptor states sit in the same cage, solvent model and charge state, so their difference cancels most systematic error. The experimental F reduction anchors the absolute scale.

## 3. Key intermediate results

**GFN2-xTB fragment localization (vertical, at the 4+ geometry):**

| | Hole on donor | Hole on Pd | Electron on F | Electron on donor | Electron on Pd | Vertical IP (eV) |
|---|---|---|---|---|---|---|
| C_P | 0.973 | 0.021 | 0.797 | 0.164 | 0.039 | 10.113 |
| C_T | 0.984 | 0.013 | 0.915 | 0.047 | 0.038 | 9.750 |

**DFT frontier orbitals (4+):**
- C_P: HOMO −5.352 eV (93.9% P), LUMO −3.018 eV (96.0% F), gap 2.334 eV.
- C_T: HOMO −4.932 eV (93.8% T), LUMO −2.922 eV (94.7% F), gap 2.010 eV.

**UKS one-electron-reduced cages (3+, doublet, vertical):**

| | ⟨S²⟩ | F1 | F2 | Donor | Pd1+Pd2 | DFT vertical EA (eV) |
|---|---|---|---|---|---|---|
| C_P | 0.7547 | 0.655 | 0.345 | 0.000 | 0.000 | 3.175 |
| C_T | 0.7550 | 0.496 | 0.502 | 0.002 | 0.000 | 3.079 |

- Spin populations are Mulliken; Löwdin agrees to ±0.001. Spin is centred on the fluorenone carbonyl O/C atoms.
- The 65:35 F1/F2 split in C_P is probably due to slight geometric inequivalence of the two F ligands in that vertical structure. It does not indicate Pd mediation.

## 4. Energy-balance arithmetic

ΔG = E_ox − E_red − E_00 − E_C (V and eV entered numerically):
- P*→F (C_P): 0.47 − (−1.60) − 2.737 − 0.04 = **−0.707 eV**
- P*→Pd (C_P): 0.47 − (−2.521) − 2.737 − 0.04 = **+0.214 eV**
- T*→F (C_T): 0.34 − (−1.49) − 2.880 − 0.04 = **−1.090 eV**
- T*→Pd (C_T): 0.34 − (−2.360) − 2.880 − 0.04 = **−0.220 eV**

**Sensitivity and alternative conventions** (evaluated input by input; no total error bar is implied):
- **E_00 envelopes**: P*→F −0.825 to −0.651; P*→Pd +0.096 to +0.270; T*→F −1.100 to −1.079; T*→Pd −0.230 to −0.209 eV.
- **Pd-d offset band combined with E_00 envelopes**: P*→Pd up to +0.661 eV; T*→Pd up to +0.268 eV. T*→Pd is the only channel whose sign changes.
- **E_C = 0**: P*→F −0.667, T*→F −1.050, P*→Pd +0.254, T*→Pd −0.180 eV. P*→Pd would need E_C ≈ 0.25 eV to become thermoneutral, about six times the supplied value.
- **Harmonized reduction reference**: putting C_T's F reduction on the C_P acetonitrile reference using the computed ΔEA gives E_red(F) = −1.601 V. Then T*→F = −0.979 eV and T*→Pd = −0.109 eV, and ΔΔG(T*→F − P*→F) = −0.272 eV.
- **Computed donor shift**: setting C_T's oxidation from C_P plus the computed ΔIP (−0.362 eV) gives E_ox = 0.108 V and T*→F = −1.32 eV (−1.21 eV with both references harmonized). The cross-cage ordering is unchanged.

**Nominal conclusions versus robustness.** Within the chosen mixed-data model, P*→F and T*→F are exergonic, P*→Pd is endergonic, and T*→Pd is weakly exergonic.

These conclusions hold up against the unresolved approximations listed below:
- the two solvents (acetonitrile/DMSO);
- free ligand versus cage;
- N-hexyl versus N-methyl P;
- the redox-state and orbital-offset approximations.

What holds: the F destination in both cages, endergonic P*→Pd, F preferred over Pd by more than 0.8 eV, and T*→F more favorable than P*→F (by 0.25–0.45 eV under every variation tested).

What does not hold: the sign of T*→Pd. It depends on which Pd-d-bearing virtual is taken as the acceptor (about 0.48 eV ambiguity) and on the solvent reference (−0.22 vs −0.11 eV). The explicit reduced-state calculation finds no Pd-centred electron. So I treat T*→Pd as at most a marginal, non-preferred channel.

## 5. Limitations

- **Mixed experimental inputs.** Cage CV is in acetonitrile (C_P) and DMSO (C_T). Optical E_00 values are from free donor ligands, and P data are for the N-hexyl analogue. A common Fc/Fc+ reference does not remove solvent or model differences.
- **Pd reference.** It is a Kohn–Sham orbital-offset estimate: no orbital relaxation, no differential solvation, and acceptors with only 10–16% Pd d character.
- **Vertical calculations only.** All electronic structure uses the single GFN2-xTB/ALPB 4+ minimum. There are no relaxed charge-separated or reduced geometries, no conformer sampling, no counterions, and implicit solvent only.
- **Modest DFT level.** B3LYP/def2-SVP; no range-separated functional or TDDFT for the charge-transfer states.
- **E_C fixed at the supplied 0.04 eV.** It was not recomputed from cage distances.
- **Failed GFN-FF stage.** Those logs are retained.
- **No kinetic quantities computed.**

## 6. Resource use

Per-task budget was 48 cores, 200 GB and no GPU.
- **ORCA UKS 3+:** C_P took 1600 s wall time on 24 cores (≈34,800 CPU-s user; peak process-group RSS ≈ 101 GB). C_T took 2855 s on 24 cores (≈61,000 CPU-s user; peak ≈ 164 GB). Both were reserved at 100 GB.
- **ORCA RKS 4+ single points:** 24 cores each.
- **GFN2-xTB optimizations and single points:** shared budget.
- **Python analysis programs:** 1 core each, about 1 s.

## 7. Output files

- Structured results: `report/results.json` (hypotheses H1–H6, investigations I1–I7, evidence E1–E6, conclusions C1–C6, artifact index).
- Builds: `outputs/execution_jobs/job_45520d3df46b44a99c594070ee86f5bf/outputs/build_v3/` (v3 models, fragment labels, build summary); earlier builds in `job_a4f4b44fdc774f7ebac18a729b3dbeff` and `job_b45f914ac9814230a4dedc551e6bb7b9`.
- Failed GFN-FF: `job_e544ef9c3ec04058b5f8242f1dc2ed9f`, `job_d249829bf9fe41a9a449a813633d7f21` (stdout/stderr).
- GFN2-xTB optimized cages: `job_831fbf5d0f8f47279416d1e35959afff/xtbopt.xyz` (C_P), `job_52a53301261f48f99e99a85d92699a63/xtbopt.xyz` (C_T).
- Geometry analysis: `job_e7c7fa6a67e24b958f857dbbaa2afedf/outputs/geometry/cage_geometry_summary.json`.
- xTB vertical states: `job_7a66cc74ee914c41b1653dbd50963b38`, `job_26404752d81b4d0c8f7e116f72fe4a3b` (5+), `job_3b56cf333ffa4e679c66086ecbe82d5f`, `job_6d44d38bf7114fb98c3fd203a2703668` (3+); fragment summary `job_6347e43a0efe486fab18e0f5c42b664a/outputs/fragments/fragment_charge_summary.json`.
- DFT 4+ single points: `job_fd06bb140d7a47fc871b2733ff643682/stdout.log` (C_P), `job_d0811f33939e429da57170c41b643349/stdout.log` (C_T).
- MO compositions: `job_7a4ce6fc829c473e8551bd4db56c1708/outputs/mo/C_P_fragment_MO_summary.json`, `job_e58ce19c77b6433fa2a574ae5e51d2db/outputs/mo/C_T_fragment_MO_summary.json`.
- Pd acceptor search: `job_57e6cde141c64df4b47b14e2065cbe56/outputs/mo/C_P_Pd_sigma_star.json`, `job_48629dfcad7f4c6097211cf3f2ca1172/outputs/mo/C_T_Pd_sigma_star.json`.
- PET balance: `job_4dbfb22f8d3847358efce0b5d7e16b48/outputs/pet/pet_energy_balance.json`, `pet_channels.csv`.
- UKS reduced cages: `job_76093e37b90f4ba4808cc59e62188621/stdout.log` (C_P), `job_cfb3d2fee11e4eab93e4aadf85afbe56/stdout.log` (C_T).
- Scripts and inputs: `code/` (build_cages*.py, analyze_cage_geometry.py, fragment_charge_analysis.py, parse_orca_fragment_mos.py, locate_pd_sigma_star.py, pet_energy_balance.py, orca_*.inp, write_results.py).

All job directories are under `outputs/execution_jobs/`.
