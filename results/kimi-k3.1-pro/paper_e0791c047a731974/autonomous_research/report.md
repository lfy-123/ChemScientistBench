# Molecular electronic evidence for the IR780 / Cy1 / Cy2 sensitization contrast and triplet-energy compatibility with rubrene

**Research question.** What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2, and what does it establish about their triplet-energy compatibility with rubrene?

**Experimental context (given, not recomputed).** Model-derived experimental triplet yields: IR780 7 %, Cy1 9 %, Cy2 23 %. Rubrene mixtures (10 µM sensitizer + 1.5 mM rubrene, argon-saturated chloroform) emit around 557 nm under 830 nm excitation. Raw transient spectra and fit covariance were not supplied, so no kinetic refit was attempted. Cy1 and Cy2 are **not** an isostructural I/Se substitution pair.

---

## 1. Methods and definitions

All calculations used ORCA 6.1.1 on the complete cationic sensitizers and neutral rubrene (no counterions), preserving the supplied mapped-SMILES stereochemistry.

* **Primary level (M1):** PBE0 with D3(BJ) dispersion, `def2-TZVP(-f)` on all atoms (automatic heavy-element ECP on iodine), CPCM(chloroform), RIJCOSX. Separate restricted singlet (S0) and unrestricted triplet (T1) TightOpt optimizations (`MaxIter 400`, 12 cores).
* **Vertical excited states:** Tamm–Dancoff TD-DFT at each optimized S0 minimum, `NRoots 8`, `DoNTO true`, `UPOP true` with `IROOTLIST/TROOTLIST 1,2,3`. ORCA prints triplet roots with an offset of 8, so printed `STATE 9` = T1 and `STATE 10` = T2.
* **Method sensitivity (M2):** the same eight S0/T1 optimizations repeated with the range-separated hybrid `wB97X-D3BJ` (same basis, solvent and convergence criteria).
* **Spatial electronic evidence (M4/M5):** MO coefficients and the AO overlap matrix were exported to JSON and the printed TDA amplitudes were reprojected with `code/project_transition_amplitudes.py`. The symmetrically orthogonalized AO representation is `L = C S^{1/2}` (the MO rows satisfy `C S C^T = I`, verified to < 6×10⁻¹² for all three donors). Löwdin hole/particle weights are diagonal blocks of `t t^T` / `t^T t` with `t = L_occ^T D L_virt`; Mulliken weights are `diag(hole_ao S)` with `hole_ao = C_occ^T D D^T C_occ`. **Only configurations printed by ORCA (weight ≥ 0.01) are used, renormalized within that subset**; printed weight sums are 0.89–0.99 per state, so these are printed-subset approximations, not complete Omega matrices.

**Definitions kept strictly separate throughout:**

* *Vertical* S1/T1/T2 energies are TD-DFT excitation energies at the S0 minimum, relative to electronic S0 **at that same geometry**. They are not experimental absorption maxima and not relaxed triplet gaps.
* *Adiabatic* ΔE(T1−S0) = E_electronic(T1 minimum) − E_electronic(S0 minimum) from the separately optimized minima. **No ZPE or thermal correction is included anywhere.**
* *Margin* = signed donor-minus-rubrene T1 energy under one fixed convention; positive means the donor triplet lies above rubrene T1.

---

## 2. Vertical excitation energies at each S0 minimum (PBE0-D3BJ/def2-TZVP(-f)/CPCM(chloroform), eV)

| Species | S1 | T1 | T2 | S1−T1 | T2−S1 | Dominant T1 configuration (weight) |
|---|---|---|---|---|---|---|
| IR780 | 2.179 | 1.078 | 2.324 | 1.101 | +0.145 | 144a→145a (0.9796) |
| Cy1 | 2.070 | 1.018 | 2.228 | 1.052 | +0.158 | 160a→161a (0.9730 / printed-subset 0.9883) |
| Cy2 | 2.110 | 1.366 | 2.096 | 0.744 | −0.014 | 143a→144a (0.9670) |
| rubrene | 2.370 | 1.266 | 2.552 | 1.104 | +0.182 | 139a→140a (0.9551) |

Source logs: IR780 [job_e7ec6390ea594b5883c0af921a11d59c](../outputs/execution_jobs/job_e7ec6390ea594b5883c0af921a11d59c/stdout.log); Cy1 [job_93420dd03acd435394bafc3eb34b69df](../outputs/execution_jobs/job_93420dd03acd435394bafc3eb34b69df/stdout.log); Cy2 singlet [job_23441d95c357480f9f774006bf60337b](../outputs/execution_jobs/job_23441d95c357480f9f774006bf60337b/stdout.log) and triplet [job_71010d3627e442dfba2bbab07a2641fa](../outputs/execution_jobs/job_71010d3627e442dfba2bbab07a2641fa/stdout.log); rubrene [job_5be17fc8c35c45088d178cf84e121ec1](../outputs/execution_jobs/job_5be17fc8c35c45088d178cf84e121ec1/stdout.log). Consolidated in [verified_energetics.json](../outputs/execution_jobs/job_a0c84b98356d42b290fd9133b5c21f99/outputs/verified_energetics.json).

Cy2 is the only sensitizer whose **T2 lies essentially on top of S1** (−0.014 eV), whereas IR780, Cy1 and rubrene have T2 0.15–0.18 eV above S1. Cy2 also has by far the smallest vertical S1−T1 splitting (0.744 eV vs 1.05–1.10 eV).

---

## 3. Electronic adiabatic triplet gaps and signed donor-minus-rubrene margins

All eight minima were verified for charge, multiplicity, atom count, elemental composition, `THE OPTIMIZATION HAS CONVERGED` and `ORCA TERMINATED NORMALLY` before any energy was used.

| Species | E(S0) / Ha | E(T1) / Ha | ΔE_ad(T1−S0) / eV | Signed margin vs rubrene / eV |
|---|---|---|---|---|
| IR780 | −1966.551158066795 | −1966.513251578924 | **1.0315** | **+0.0564** |
| Cy1 | −2482.228068012250 | −2482.192542106383 | **0.9667** | **−0.0084** |
| Cy2 | −6107.485427494643 | −6107.440181164729 | **1.2312** | **+0.2561** |
| rubrene | −1616.056393717611 | −1616.020558886883 | **0.9751** | 0 (reference) |

Primary job IDs: IR780 S0 `job_8057565803a4430bb37e73f6e2f375d3`, T1 `job_76bfda536cd44919a911b705159d96db`; Cy1 S0 `job_b3dac1d13bf44dbd819ff73141ea1c76`, T1 `job_c0d65ce5ab6a4ed1a3983fcb34d02266`; Cy2 S0 `job_79f504231c2549fd8348c19b4d0a8f8f`, T1 `job_389df8e0270b4985ac550ce2104a26f3`; rubrene S0 `job_baf30630ca60459cb27dcad749fee5a8`, T1 `job_e4933adb5cfc4faeac56952cee332192`.

### 3.1 Sensitivity to energy convention

| Donor | Adiabatic margin / eV | Vertical margin / eV |
|---|---|---|
| IR780 | +0.0564 | −0.1880 |
| Cy1 | −0.0084 | −0.2480 |
| Cy2 | +0.2561 | +0.1000 |

**Cy2 is the only donor whose margin is positive under both conventions.** IR780 flips sign, and Cy1 is negative under both.

### 3.2 Sensitivity to the exchange–correlation functional (matched re-optimization of all eight minima)

| Donor | PBE0-D3BJ / eV | wB97X-D3BJ / eV | Change / eV | Sign stable? |
|---|---|---|---|---|
| IR780 | +0.0564 | −0.0967 | −0.1531 | **No** |
| Cy1 | −0.0084 | −0.1490 | −0.1406 | Yes (negative) |
| Cy2 | +0.2561 | +0.2170 | −0.0391 | Yes (positive) |

wB97X-D3BJ gaps themselves: IR780 1.0074, Cy1 0.9551, Cy2 1.3211, rubrene 1.1041 eV. Note that rubrene's own gap shifts by +0.129 eV between functionals — i.e. donor/acceptor errors do **not** cancel, and no generic uncertainty range is used here as a total error bound. Source: [method_sensitivity.json](../outputs/execution_jobs/job_f7d59f0de97e4ed6a0b5ff591b662ad3/outputs/method_sensitivity.json), `job_f7d59f0de97e4ed6a0b5ff591b662ad3`.

### 3.3 Compatibility classification

* **IR780 — unresolved / only conditionally compatible.** +0.056 eV at PBE0-D3BJ but −0.097 eV at wB97X-D3BJ and −0.188 eV vertically. The sign of the triplet offset is not resolved by the tested methods.
* **Cy1 — near-degenerate, at best marginally/conditionally compatible.** −0.008 eV at PBE0-D3BJ (essentially degenerate with rubrene T1 within any method sensitivity) and clearly negative (−0.149 eV) at wB97X-D3BJ; vertical −0.248 eV.
* **Cy2 — the only sign-stable positive margin.** +0.256 / +0.217 eV adiabatically and +0.100 eV vertically: exothermic donor→rubrene triplet transfer is consistently supported across both functionals and both conventions.

---

## 4. Spatial electronic evidence: heavy-element *presence* ≠ heavy-element *participation*

Löwdin hole/particle weights of the printed-subset-renormalized transition densities at each S0 minimum (full per-atom data and NTOs in the linked JSON; summary in [participation_summary.json](../outputs/execution_jobs/job_8ea8258cb5144c719ac5e844cd75d02d/outputs/participation_summary.json), `job_8ea8258cb5144c719ac5e844cd75d02d`).

| Donor / state | Heavy-element hole weight | Heavy-element particle weight | Other major contributions |
|---|---|---|---|
| IR780 S1 | Cl 0.0012 | Cl 0.0192 | C 0.8343, N 0.1305 (hole) |
| IR780 T1 | Cl 0.0005 | Cl 0.0196 | C 0.8343, N 0.1310 (hole) |
| IR780 T2 | Cl 0.0660 | Cl 0.0183 | C 0.8016 (hole) |
| Cy1 S1 | **I 0.0633** | I 0.0082 | C 0.7765, N 0.1284 (hole) |
| Cy1 T1 | **I 0.0103** | I 0.0081 | C 0.8311, N 0.1210 (hole) |
| Cy1 T2 | I 0.0689 (Cl 0.0548) | I 0.0085 | C 0.7533 (hole) |
| Cy2 S1 | **Se 0.4705** | Se 0.0687 | C 0.4474, O 0.0669 (hole) |
| Cy2 T1 | **Se 0.0740** | Se 0.0687 | C 0.8023, N 0.0940 (hole) |
| Cy2 T2 | **Se 0.4705** | Se 0.0888 | C 0.4474 (hole) |

Two independent, directly computed observations:

1. **Cy1's iodines barely participate in the states that matter.** Only ~1 % of the T1 hole and <1 % of the T1 particle sit on iodine, and just 6.3 % of the S1 hole. Large iodine character appears only in much higher roots (e.g. S3 hole I = 0.42, S8 hole I = 0.93). The "heavy-atom" label of Cy1 therefore does not translate into heavy-element character of S1 or T1.
2. **Cy2's selenium strongly and selectively marks a specific pair of states.** Se carries 47 % of the S1 hole, and the *same* Se-dominated hole reappears in T2 (47 %), which lies only 0.014 eV below S1. In contrast, Cy2 T1 is an ordinary polymethine ππ* state (C hole 0.80, Se hole only 0.074).

Net excited-minus-ground Mulliken charge changes on Se (Cy2, `job_b47d7839029445558f673186be2342a9`, [Cy2_vertical_populations.json](../outputs/execution_jobs/job_b47d7839029445558f673186be2342a9/outputs/Cy2_vertical_populations.json)) corroborate the state assignment: singlet IROOT1 Δq(Se) = +0.430 e and triplet IROOT2 Δq(Se) = +0.420 e, versus triplet IROOT1 (T1) Δq(Se) = +0.008 e. These are **net state-density changes, not transition-density weights**, and are reported separately for that reason.

---

## 5. What this does — and does not — explain about the 7 % / 9 % / 23 % contrast

* Triplet-energy compatibility **alone does not order the experimental yields.** Cy2 (23 %) is indeed the only donor with a robustly positive triplet margin, but IR780 (7 %) and Cy1 (9 %) have near-zero, sign-unresolved or negative margins yet still give comparable, non-zero yields. The yield ordering is therefore not a simple function of the donor–rubrene T1 offset.
* The molecular electronic distinction that *does* track the contrast is **state-specific heavy-element participation combined with singlet–triplet energetics**: Cy2 uniquely combines (i) a strongly Se-localized S1 hole, (ii) a T2 of the same Se-hole character lying essentially degenerate with S1 (−0.014 eV), (iii) the smallest vertical S1−T1 gap (0.744 eV), and (iv) the only sign-stable positive donor→rubrene triplet margin. Cy1's iodines are electronically almost spectators in S1/T1 and its triplet is essentially degenerate with or below rubrene's; IR780 has no heavy element on the chromophore at all and an unresolved triplet offset.
* **These are electronic-structure observations, not calculated rates.** No ISC rate, triplet-transfer rate or upconversion quantum yield was computed; explicit spin–orbit coupling was not evaluated (out of scope), so the Se/I participation weights are evidence about *which states carry heavy-element character*, not a quantitative heavy-atom enhancement factor. Because Cy1 and Cy2 differ in much more than the heteroatom, the contrast cannot be assigned to an isolated heavy-atom substitution effect.

---

## 6. Failed, cancelled and superseded attempts (recorded, not used as evidence)

* `wB97X-D3` combined with a separate `D3BJ` keyword is a fatal ORCA error ("Non-parameterized functional used for dispersion correction"). Decks `code/IR780_T1_wB97XD3.inp`, `code/Cy1_S0_wB97XD3.inp`, `code/Cy1_T1_wB97XD3.inp` and jobs `job_38a4ced3d19441a78d8638847e2d8662`, `job_2ea87e3574ff4c41bfc230ba923d0826`, `job_94a92fa0d49e435b9bd668c887a9cb31` were cancelled; the working keyword is `wB97X-D3BJ`.
* Cy2 T1 wB97X-D3BJ (`job_2437a02fec244f9a83f86083cd6a4b65`) was cancelled by an operator host migration (`source_host_stopped`). Its last geometry is a **partial, unconverged** structure and was used only as a restart guess; the converged result comes from the restart `job_a775d5d0da0b420eb3fdf4e098307816` under a new submission key.
* Early transition-projection jobs `job_a6a8c28dedab4f0bad200dd26080764f`, `job_87ed2d0f82c84cf9b7d2898a23d445cf`, `job_a037516035ca40e9b50ecc352ec43942` used an incorrect AO hole/particle construction and were superseded by the corrected, normalization-checked projection (`job_5a86de4c88424182b76a3f681d804e05`, `job_1504ed9786394cfcabdd96c7e278b944`, `job_f82889c5158e415cb06c5076722e43d1`). Their numbers are not reported.
* `job_3519d184acb14bbd9b289ff75a27d75a` and `job_107d6395f7ad4bdab5764dbabc6b018e` ended with `result_missing` diagnostics and contributed no results.
* `ZORA-def2-TZVP(-f)` was abandoned for Cy1 because it supplies no main basis functions on iodine; the all-electron/ECP `def2-TZVP(-f)` treatment was used consistently for every species instead.
* A planned solvent-free sensitivity arm (decks `code/IR780_sensitivity_PBE0_nosolvent_*.inp`, `code/rubrene_sensitivity_PBE0_nosolvent_*.inp`) was **not run**; the functional-sensitivity arm was performed instead. Solvent sensitivity therefore remains untested.

---

## 7. Limitations and remaining questions

1. The functional comparison is a *direct matched-method sensitivity test*, not a total uncertainty bound; basis-set, solvent-model and higher-correlation effects were not scanned.
2. Transition-partition weights use only ORCA-printed amplitudes (≥0.01) renormalized within that subset (printed weight sums 0.89–0.99), and Löwdin/Mulliken partitions are basis-set dependent; they support qualitative element-participation contrasts, not exact populations.
3. Triplet minima were located by unrestricted triplet optimization and verified converged, but no frequency calculations were run, so true-minimum character and any ZPE/thermal contributions are unquantified.
4. Implicit CPCM(chloroform) with no counterions and no explicit rubrene–sensitizer complex: intermolecular geometry, exciplex/contact effects and diffusion are outside the model.
5. No explicit SOC, no ISC or energy-transfer kinetics, no upconversion-efficiency prediction; the supplied yields are model-derived experimental summaries without covariance, so no quantitative yield correlation was fitted.
6. Remaining questions: would explicit SOC magnitudes track the Se/I participation pattern; does the near-degenerate Cy2 S1/T2 pair provide a real ISC channel; how do explicit donor–acceptor contact geometries shift the triplet margins; and can IR780/Cy1's non-zero yields be explained by near-degenerate (thermally activated or entropy-assisted) transfer?

---

## 8. Key artifact index

| Content | Path |
|---|---|
| Consolidated verified energetics | `outputs/execution_jobs/job_a0c84b98356d42b290fd9133b5c21f99/outputs/verified_energetics.json` |
| Two-functional margin sensitivity | `outputs/execution_jobs/job_f7d59f0de97e4ed6a0b5ff591b662ad3/outputs/method_sensitivity.json` |
| Element-resolved participation summary | `outputs/execution_jobs/job_8ea8258cb5144c719ac5e844cd75d02d/outputs/participation_summary.json` |
| Full transition partitions (per-atom, NTOs) | `outputs/execution_jobs/job_f82889c5158e415cb06c5076722e43d1/outputs/IR780_transition_analysis.json`, `.../job_5a86de4c88424182b76a3f681d804e05/outputs/Cy1_transition_analysis.json`, `.../job_1504ed9786394cfcabdd96c7e278b944/outputs/Cy2_transition_analysis.json` |
| Cy2 net excited-state populations | `outputs/execution_jobs/job_b47d7839029445558f673186be2342a9/outputs/Cy2_vertical_populations.json` |
| Analysis code | `code/consolidate_energetics.py`, `code/analyze_sensitivity.py`, `code/project_transition_amplitudes.py`, `code/parse_orca_populations.py`, `code/summarize_participation.py` |
| Optimized structures | `outputs/execution_jobs/<job_id>/outputs/optimize_geometry/orca/<hash>/job.xyz` for each minimum in §3 |
