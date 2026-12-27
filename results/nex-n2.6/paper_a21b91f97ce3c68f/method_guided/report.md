# Conformational dependence of 1J(119Sn–13C) across the three SnBu3 heterocycles

**Paper:** `paper_a21b91f97ce3c68f` · **Mode:** method-guided reproduction (plan: `computational_route.md`) · **Date:** 2026-12-08

## Direct answer

The conformational (axial vs equatorial) change of the ring coupling constant 1J(119Sn–13C) in all three supplied heterocycles is **a Fermi-contact effect centred on the ring Sn–C bond**, but the **electronic factor behind it is not common to all three scaffolds**:

| molecule | scaffold | 1J(Sn–C_ring) axial / Hz | 1J(Sn–C_ring) equatorial / Hz | axial − equatorial / Hz | FC part of the contrast / Hz | J_Bu mean axial / Hz | J_Bu mean equatorial / Hz | J_Bu contrast / Hz | ΔE(ax−eq) / kcal mol⁻¹ |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 2-SnBu₃-tetrahydropyran (O) | −331.65 | −405.23 | **+73.59** | +72.81 | −238.98 | −271.18 | +32.20 | +1.37 |
| 7 | 2-SnBu₃-1,3-dioxane (O,O) | −433.45 | −511.98 | **+78.54** | +75.47 | −233.69 | −283.81 | +50.13 | +0.91 |
| 13 | 5-SnBu₃-1,3-dithiane (S,S) | −297.47 | −213.15 | **−84.31** | −80.90 | −282.99 | −269.38 | −13.61 | **−3.39** |

* J values: ¹¹⁹Sn (I = ½) × ¹³C (I = ½), ORCA sign convention (validated against experiment, see below). Reduced couplings K are tabulated in `outputs/analysis/coupling_table.csv` (e.g. ring K = 292.8 / 357.7 ×10¹⁹ T J⁻² for mol6 axial/equatorial).
* In the **oxygen scaffolds (6, 7)** the axial conformer has the *smaller* |J| by 74–79 Hz. The axial arrangement places a ring-O lone pair antiperiplanar to the C14–Sn bond: the lone-pair/σ*(C14–Sn) alignment metric is **+0.42…+0.45 axially vs −0.64…−0.67 equatorially**, the ring Sn–C bond is **0.039–0.064 Å longer** axially, and the Fermi-contact term — which carries essentially the whole contrast — shrinks accordingly. This is the classic **anomeric n(O) → σ*(C14–Sn) donation**, strongest in the dioxane 7 (two oxygens flank C14).
* In the **sulfur scaffold (13)** the explanation **does not transfer**: C14 carries no heteroatom (it is flanked by two CH₂ groups), the axial form is the **thermodynamic minimum (3.4 kcal mol⁻¹ below equatorial)**, and |J| is *larger* axially (opposite signed contrast, −84.3 Hz). The dithiane response must come from a different interaction (through-bond/gauche-type coupling of the C14–Sn bond with the two ring C–S bonds); identifying it quantitatively would need an orbital-decomposition tool (NBO), which is not available in this toolset.
* **What is common across oxygen and sulfur scaffolds** is therefore only: (i) the response is ≥93 % Fermi-contact in every scaffold (|PSO|+|SD|+|DSO| < 4.5 Hz of every 73–84 Hz contrast), and (ii) it is centred on the ring Sn–C bond but propagates to the three butyl Sn–C bonds with the same sign at roughly half the magnitude (+32.2, +50.1, −13.6 Hz butyl-mean contrasts vs +73.6, +78.5, −84.3 Hz ring contrasts).

## How the numbers were obtained (action sequence, software, parameters)

1. **Structure building** — `code/build_structures.py` (RDKit 2025.09.5, ETKDG + UFF, explicit mapped H atoms) built the three complete neutral molecules from the identity-file SMILES with the identity atom ordering (Sn = 5, ring C = 14, butyl C = 4/6/10). Formulae verified: C17H36OSn, C16H34O2Sn, C16H34S2Sn (`outputs/conformers/build_summary.json`).
2. **Conformer sampling** — CREST (GFN2-xTB, `--gfn2 --chrg 0 --uhf 0`, 12 threads): 6730 conformers for 6 (1611 axial / 5119 equatorial), 3345 for 7 (856 / 2489), 1100 for 13 — **all axial** (no equatorial conformer within the 6 kcal mol⁻¹ window; GFN2 puts the equatorial minimum ≈ 7.2 kcal mol⁻¹ up).
3. **Classification & representative selection** — `code/classify_conformers.py`: axial/equatorial from the angle between the Sn–C14 bond and the ring mean-plane normal (SVD; axial < 45°). Clean bimodal separation for 6/7. Representatives = lowest-energy family member, with the equatorial partner chosen to **match the axial butyl torsions** (controls the rotamer confound; matched within ≈ 5°).
4. **Missing-family repair for 13** — `code/construct_mol13_equatorial.py`: rigid 108.5° rotation of the SnBu₃ fragment about C14 (Sn takes the former C14–H position), GFN2 relaxation (stays equatorial, 81.7°, shortest H···H 1.755 Å, `outputs/conformers/mol13_eq_verify.json`), then DFT optimization + frequency verification (true minimum, 0 imaginary frequencies, 78.0°).
5. **Geometry optimization + frequency verification** — ORCA 6.1.1: `! PBE0 D4 def2-SVP TightSCF RIJCOSX def2/J TightOpt Freq`, charge 0 / multiplicity 1, def2-ECP(28e) on Sn (geometry level only), 8 MPI ranks × 3000 MB. **All six structures converged to true minima (0 imaginary frequencies) and retained their families** (angles: 13.8°/68.9° for 6, 14.5°/64.6° for 7, 4.1°/78.0° for 13).
6. **Coupling-method validation (SnMe4 controls)** — the first production-style pilot with def2-ECP on Sn gave **Fermi-contact terms ≈ 0.02 Hz per Sn–C pair** (total J ≈ −0.26 Hz instead of hundreds of Hz). Controlled SnMe4 tests isolated the cause: with def2-ECP, J(Sn–C) = −0.207 Hz with *or without* COSX; with **all-electron** Sn: −479.5 Hz (nonrelativistic), **−281.7 Hz (X2C)**, and **1J(13C–1H) = +124.5 Hz vs experiment ≈ +125 Hz**. Conclusion: the ECP breaks the FC response in this toolset; everything below uses all-electron Sn.
7. **Production couplings** — ORCA 6.1.1: `! PBE0 X2C x2c-TZVPall TightSCF RIJCOSX AutoAux` with `%eprnmr`: `Nuclei = all Sn { ssall, ist = 119 }`, `Nuclei = all C { ssall, ist = 13 }`, `PrintReducedCoupling true`, `SpinSpinElemPairs {Sn C}`, `SpinSpinRThresh 3.0`; coordinates section precedes the `%eprnmr` block; 8 MPI ranks × 3000 MB. All six runs converged; 4 Sn–C pairs each (ring + 3 α-butyl carbons) with full DSO/PSO/FC/SD/SD-FC decomposition and reduced K.
8. **Analysis** — `code/final_analysis.py`: maps ORCA 0-based pair indices back to identity atom ids, verifies the SSCC pair distances against the optimized geometries (agreement < 0.0001 Å), extracts Mayer bond orders and Löwdin charges, computes butyl means and signed contrasts. Outputs: `outputs/analysis/results.json`, `outputs/analysis/coupling_table.csv`.

## Relativistic treatment (as identified from the program output)

The reported couplings use the **scalar-relativistic X2C (exact-two-component, spin-free) Hamiltonian with the all-electron x2c-TZVPall basis on every atom** (ORCA prints the X2C transformation and the all-electron basis in the production logs). Spin–orbit coupling is **not** included. The SnMe4 validation quantifies why this matters: all-electron nonrelativistic 1J(Sn–C) = −479.5 Hz vs X2C −281.7 Hz — a ≈ 200 Hz relativistic effect on the absolute value — while the conformational differences reported here (74–84 Hz) are internal to one consistent treatment.

## Supporting electronic evidence (per scaffold)

| quantity | mol6 ax / eq | mol7 ax / eq | mol13 ax / eq |
|---|---|---|---|
| Sn–C14 distance / Å | 2.2236 / 2.1846 | 2.2474 / 2.1839 | 2.2038 / 2.1946 |
| FC component of J_ring / Hz | −322.23 / −395.04 | −421.32 / −496.79 | −290.87 / −209.98 |
| lone-pair∥σ*(C14–Sn) alignment | +0.452 / −0.668 (O19) | +0.423, +0.444 / −0.638, −0.636 (O15, O19) | — (no heteroatom on C14) |
| Mayer BO(Sn–C14) | 0.957 / 0.877 | 0.933 / 0.844 | 0.818 / 0.842 |

The bond-length and lone-pair-alignment trends support the n(O) → σ* donation picture for 6 and 7. The Mayer bond orders move *oppositely* (higher in the longer axial bonds) and were therefore **not** used as primary evidence — they are reported as computed.

## Individual butyl couplings (Hz; ax / eq)

* mol6: C4 −256.66 / −274.99 · C6 −219.12 / −255.76 · C10 −241.16 / −282.79
* mol7: C4 −232.11 / −267.82 · C6 −249.80 / −273.55 · C10 −219.16 / −310.08
* mol13: C4 −264.28 / −270.56 · C6 −342.52 / −273.28 · C10 −242.17 / −264.29

(The spread among the three chains within one structure — up to ≈ 85 Hz in mol13 axial — reflects their conformational inequivalence; axial/equatorial pairs are torsion-matched.)

## Limitations

* Scalar-relativistic only (no spin-orbit); absolute values carry a ≈ 100–200 Hz methodological uncertainty (SnMe4 benchmark), while the compared conformational differences are internally consistent.
* One representative conformer per family; no population-averaged couplings (no free-energy population evidence was computed).
* The equatorial conformer of 13 is absent from the CREST ensemble and was constructed explicitly (verified minimum).
* No NBO E(2) energies and no QTAIM analysis: no NBO executable is bundled and `orca_2mkl` is not allowlisted here; electronic evidence is limited to bond lengths, Mayer bond orders, Löwdin charges and the geometric lone-pair/σ* alignment metric.
* Gas phase, 0 K; no solvent or thermal corrections.

## Artifacts

* Inputs (read-only): `data/pair_6_identity.json`, `data/pair_7_identity.json`, `data/pair_13_identity.json`, `data/problem_context.json`
* Optimized geometries: `outputs/opt/mol{6,7,13}_{axial,equatorial}_opt.xyz`
* ORCA outputs: `outputs/orca/optfreq_mol{6,7,13}_{axial,equatorial}.log` (Opt+Freq), `outputs/orca/sscc_mol{6,7,13}_{axial,equatorial}.log` (couplings)
* Analysis: `outputs/analysis/results.json`, `outputs/analysis/coupling_table.csv`, `outputs/analysis/artifact_hashes.json`
* Conformer records: `outputs/conformers/classification.json`, `build_summary.json`, `mol13_surgery.json`, `mol13_eq_verify.json`
* Validation: `outputs/test/snme4.xyz`
* Code: `code/build_structures.py`, `classify_conformers.py`, `construct_mol13_equatorial.py`, `diag_angles.py`, `verify_mol13_eq.py`, `final_analysis.py`, `orca_opt_freq.inp`, `orca_sscc.inp`, `build_report.py`
* SHA-256 for every artifact are embedded in `report/results.json` (artifacts section).
