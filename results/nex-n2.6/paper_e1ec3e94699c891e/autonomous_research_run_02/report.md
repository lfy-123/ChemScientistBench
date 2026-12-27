# Comparative electronic-structure study of YBL-OH, YBL and YOL

**Task category:** Molecular photochemistry and electronic structure · **Mode:** autonomous_research · **Date:** 2026-12-11

All calculations treat the **dication-free monomeric cations** (molecular charge **+1**, Br⁻ counterion not included) in a **CPCM water continuum**, with **PBE0/def2-SVP** in **ORCA 6.1.1**. Geometries: **R0** = S0-optimized (singlet, multiplicity 1); **R_T** = triplet-optimized (multiplicity 3); **R_S1** = S1-optimized (TD-DFT, iroot 1). Machine-readable version: `report/results.json`.

---

## 1. Direct answer

All three dyes share the **same excited-state mechanism**: the lowest singlet state **S1 is a strongly allowed intramolecular charge-transfer (ICT) excitation from the triphenylamine–thiophene–vinylene donor block to the N-heteroaromatic acceptor ring** (quinolinium for YBL/YBL-OH, pyridinium for YOL). Evidence: S1 is >98% single-configuration **HOMO→LUMO** in all three dyes; the HOMO sits ~95% on the donor block and the LUMO 52–63% on the acceptor ring (Mulliken fragment populations); f = 1.10–1.24.

| Quantity (eV unless noted) | YBL-OH | YBL | YOL |
|---|---|---|---|
| S1 vertical excitation at R0 (TD-DFT) | **2.010** (616.8 nm, f=1.128) | **2.002** (619.2 nm, f=1.099) | **2.184** (567.7 nm, f=1.240) |
| S1 adiabatic (relaxed R_S1) | 1.774 | 1.756 | 1.938 |
| HOMO–LUMO **orbital** gap at R0 | 2.395 | 2.383 | 2.584 |
| Emission (S1→S0 at R_S1) | **1.688** (734.5 nm) | **1.658** (747.8 nm) | **1.835** (675.7 nm) |
| Stokes shift | 0.322 | 0.344 | 0.349 |
| T1 vertical at R0 (TD-DFT / ΔSCF) | 1.397 / 1.492 | 1.409 / 1.493 | 1.467 / 1.619 |
| T1 adiabatic (relaxed R_T, ΔSCF) | 1.322 | 1.298 | 1.434 |
| ΔE_ST vertical (TD-DFT S1−T1) | 0.613 | 0.593 | 0.717 |
| ΔE_ST adiabatic (mixed definition) | 0.452 | 0.458 | 0.504 |

**Three distinct questions, three distinct numbers.** The HOMO–LUMO orbital gap (2.38–2.58 eV) is a ground-state orbital-energy difference, **not** an excitation energy; the vertical S1 energy (2.00–2.18 eV) is the optical absorption; the emission energy (1.66–1.84 eV) is the relaxed de-excitation. They differ by up to ~0.4 eV and must not be interchanged.

**Key comparative findings:**

1. **YBL vs YBL-OH are electronically equivalent.** S1 differs by 0.008 eV (2.002 vs 2.010 eV), T1 by ≤0.012 eV, orbital gaps by 0.012 eV, emission by 0.030 eV. The terminal OH/CH₃ group sits at the end of the saturated N-alkyl chain, is not conjugated to the chromophore, and carries <1.5% of the frontier-orbital population. Any measured difference between these two dyes **cannot be assigned to intrinsic excitation-energy differences**; it must come from aggregation/solvation environment or experiment.
2. **Quinolinium (YBL, YBL-OH) vs pyridinium (YOL):** extending the acceptor with the fused benzene ring stabilizes the LUMO (−3.10 vs −2.90 eV) while the HOMO is unchanged (−5.48 eV), narrowing the gap by 0.19–0.20 eV and red-shifting S1 by 0.17–0.18 eV (617–619 vs 568 nm) and emission by ~0.15–0.18 eV (735–748 vs 676 nm). The red shift is an **acceptor-side (LUMO) effect**.
3. **ROS indicator response (energetic propensity only):** 470 nm photons (2.638 eV) exceed the S1 energies (2.00–2.18 eV), so illumination populates the CT singlet manifold; the adiabatic T1 energies (1.30–1.43 eV) lie **above singlet oxygen (0.98 eV)**, so T1→³O₂ energy transfer is energetically allowed (type-II propensity); ΔE_ST ≈ 0.45–0.72 eV means ISC is energetically plausible but not barrier-free. **Rates, yields, SOC and pathways were out of scope and were not calculated** — the computations establish accessibility, not efficiency, and cannot rank the dyes' ROS performance.
4. **Aggregation-sensitive emission:** the CREST landscapes are extremely flat (4706/7632 conformers within 0.32/0.37 kcal/mol for YOL/YBL-OH), the Stokes shifts are large (0.32–0.35 eV), and the CT state sits on a molecule with rotating TPA phenyls, a thiophene–vinylene bridge and a long N-alkyl chain — the standard single-molecule basis for restriction-of-intramolecular-motion (RIM) accounts of the DMSO/ethanol-ratio-dependent emission. Computed emission (676–748 nm) matches the long-wavelength fluorescence character.

---

## 2. Action sequence (what was computed, with what, and how)

| # | Step | Software / Action | Key parameters |
|---|---|---|---|
| 1 | 3D structure generation | RDKit ETKDG (managed program `code/generate` stage) | SMILES from `data/inputs/molecular_identities.json`, charge +1, seed 20261210 |
| 2 | Conformer screening | CREST, GFN2-xTB | charge +1, singlet, 10 kcal/mol window (YOL, YBL-OH); YBL: GFN2-xTB tight optimization fallback (see §6) |
| 3 | S0 geometry optimization (R0) | ORCA 6.1.1 `optimize_geometry` | `! PBE0 def2-SVP Opt CPCM(water)`; charge +1, mult 1; NormalOpt, MaxIter 200; 16 MPI ranks |
| 4 | Frontier orbitals at R0 | ORCA `calculate_orbitals` | `! PBE0 def2-SVP SP CPCM(water)`; orbital energies from ORBITAL ENERGIES |
| 5 | Vertical singlets at R0 | ORCA `calculate_excited_states` | TD-DFT (TDA **off**), 6 singlet roots, etol=rtol=1e-6 |
| 6 | Vertical T1 at R0 | ORCA TD-DFT triplets **and** unrestricted ΔSCF | 3 triplet roots; `! PBE0 def2-SVP SP CPCM(water)` with mult 3 |
| 7 | T1 optimization (R_T) | ORCA `optimize_geometry` | unrestricted PBE0/def2-SVP, CPCM(water), mult 3 |
| 8 | S1 optimization (R_S1) + emission | ORCA native decks (`code/s1_opt.inp`) | `! PBE0 def2-SVP Opt CPCM(water)` + `%tddft nroots 3 iroot 1 tda false triplets false etol 1e-06 rtol 1e-06`; MaxIter 150; %maxcore 1900; 16 ranks |
| 9 | Fragment mapping | managed rdkit program (`code/fragment_map.py`) | donor_pi = TPA-N + 3 phenyls + thiophene + vinylene; acceptor_system = fused N-heteroaromatic ring; alkyl_chain |
| 10 | Frontier-orbital populations | managed pyscf 2.13.1 program (`code/fragment_population.py`) | RKS PBE0/def2-SVP at R0 geometries; Mulliken per-atom populations aggregated per fragment |
| 11 | Collection & cross-check | managed stdlib program (`code/collect_results.py`) | parses all 21 ORCA outputs; derives adiabatic gaps and Stokes shifts |

Ground-state total energies (S0 optimization, Ha): YBL-OH −2166.268917, YBL −2130.415292, YOL −1977.065145. Independent orbital single points reproduce these to <0.3 mHa.

---

## 3. Intermediate results and spatial evidence

**Frontier orbitals and localization (at R0):**

| Dye | HOMO (eV) | LUMO (eV) | HOMO on donor | LUMO on acceptor | LUMO on donor | Chain |
|---|---|---|---|---|---|---|
| YBL-OH | −5.4886 | −3.0937 | 95.4% | 61.5% | 37.0% | 1.5% |
| YBL | −5.4883 | −3.1051 | 95.5% | 63.1% | 35.6% | 1.3% |
| YOL | −5.4818 | −2.8979 | 95.8% | 51.5% | 46.8% | 1.7% |

This is the spatial evidence behind the CT assignment: the hole (HOMO) is created on the donor block and the electron (LUMO) lands mainly on the quinolinium/pyridinium acceptor.

**State character (from the corrected TD-DFT CI vectors):** S1 absorption is 98.5–98.6% HOMO→LUMO; T1 is 66–67% HOMO→LUMO; the relaxed emitting state is 97–98% HOMO→LUMO. S1, T1 and the emitting state are therefore the **same CT configuration**, which is why absorption, emission and triplet energetics all track the LUMO stabilization across the series.

**Why the numbers differ (vertical vs adiabatic, worked example for YBL-OH):**
- T1 vertical (ΔSCF) = E_T(R0) − E_S0(R0) = (−2166.2140960) − (−2166.2689169) Ha = 0.0548209 Ha × 27.2113862 = **1.492 eV**
- T1 adiabatic = E_T(R_T) − E_S0(R0) = (−2166.2203291) − (−2166.2689169) Ha = 0.0485878 Ha = **1.322 eV**
- ΔE_ST (vertical, both TD-DFT) = 2.010 − 1.397 = **0.613 eV**; ΔE_ST (adiabatic mixed) = 1.774 − 1.322 = **0.452 eV**

The three ΔE_ST definitions (TD-DFT-vertical, mixed-vertical, adiabatic-mixed) are reported separately in `report/results.json` (evidence `ev-dest`); they must not be averaged or mixed across definitions when comparing to other work.

---

## 4. Relation to the experiments (what the computations can and cannot say)

- **470 nm excitation:** 2.638 eV > S1 (2.00–2.18 eV) for all three dyes → the CT singlet is populated (excess energy relaxes vibrationally). The S2 band (2.88–3.12 eV, 397–430 nm) is not the 470 nm channel.
- **ROS indicator response:** energetically allowed T1→³O₂ (0.98 eV) energy transfer exists for all three dyes (T1,adia = 1.30–1.43 eV). Because ISC rates, spin-orbit couplings and quantum yields were **out of scope**, this study cannot rank ROS efficiency or attribute the DCFH response to a specific rate constant; it establishes that all three dyes pass the energetic prerequisites. Notably, YOL — with the *largest* gaps — is not energetically disfavored for ROS, so a small gap is **not** the discriminator.
- **Long-wavelength fluorescence:** computed emission 676–748 nm (NIR-red) with large Stokes shifts matches the observed long-wavelength, environment-sensitive emission; the flat conformational landscape supplies the soft modes that aggregation restricts (RIM/AIE account).

---

## 5. Reproducibility

- **Software:** ORCA 6.1.1 (OpenMPI 4.1.8), xtb/CREST (GFN2-xTB), RDKit 2025.9.5, pyscf 2.13.1 + numpy 2.4.6, Python 3 stdlib.
- **Method:** PBE0/def2-SVP, CPCM(water), charge +1; singlets multiplicity 1, triplets multiplicity 3 (unrestricted); TD-DFT full (TDA off), etol=rtol=1e-6; NormalOpt MaxIter 200 (150 for S1); 16 CPU cores per job (48-core budget).
- **Evidence:** every number above traces to preserved ORCA outputs and analysis JSONs listed in `report/results.json` → `reproducibility.artifact_index` (34 paths, all verified present), notably `outputs/execution_jobs/job_170d32711ad345868ba7f40a15c95967/outputs/analysis/collected_results.json` (all derived quantities), `.../job_666e7b791f5e4551bcd74d051e8a9cac/outputs/analysis/fragment_populations.json` (fragment populations), and the per-dye ORCA `job.out` files.

---

## 6. Failures, deviations and scope limits (honest record)

1. **YBL CREST search cancelled** after ~29 h walltime without returning an ensemble (siblings finished in 19.6/22 h). YBL entered DFT from the GFN2-xTB-optimized RDKit structure instead. Impact assessed as negligible: YBL matches YBL-OH to ≤0.03 eV on every reported quantity.
2. **First native S1-optimization input rejected** by ORCA 6.1.1: `UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE: TDDFT` (the `TDDFT` simple keyword does not exist in 6.1; the `%tddft` block alone activates the module). Corrected deck resubmitted; all three S1 optimizations converged.
3. **First pyscf population run crashed** (off-by-one XYZ parse — ORCA writes a text comment line after the atom-count line). Parser fixed; rerun succeeded.
4. **First results-collection run took the first printed CI coefficient instead of the largest** as "dominant configuration"; fixed (max-by-weight) and rerun. The cited `collected_results.json` contains the corrected values (T1 and emission dominants are HOMO→LUMO at 0.66–0.67 and 0.97–0.98, not the small first-printed coefficients).
5. **Out of scope (not computed):** spin-orbit couplings, ISC rates, ROS quantum yields, oxygen reaction pathways, dye aggregates/explicit solvent mixtures, bulk heating, therapeutic performance. Statements about ROS are energetic-accessibility statements only.
6. **Method limits:** PBE0/def2-SVP TD-DFT typically underestimates absolute CT excitation energies by ~0.2–0.4 eV; solvent is a water continuum (experiments: DMSO/ethanol mixtures, PBS). Comparative trends between the three identically treated dyes are the robust output.
