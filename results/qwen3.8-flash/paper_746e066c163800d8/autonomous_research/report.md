# Static first hyperpolarizability and tensor character of four helicenes

**Paper:** `paper_746e066c163800d8` · **Category:** computational molecular geometry
**Systems (supplied, `data/systems.json`):** compound_1 C30H18, compound_3 C36H20, compound_5 C48H24, compound_7 C52H24 — neutral singlet closed shell, no geometries and no response ordering supplied.
**Scope:** only these four members. All numbers below come from managed native/analysis jobs; every value is traceable to a `job_id`, an output path and a SHA-256 in `report/results.json` / `outputs/evidence_hashes.json`.

---

## 1. Direct answer

Within the four supplied helicenes the static first hyperpolarizability is **not monotonic in molecular size**, and the four members are **distinguishable by tensor character**, but two of the three fine orderings and one of the four tensor balances are **not resolved** by the evidence at the demonstrated level of sensitivity.

Reference protocol: ORCA 6.1.1, PBE0/def2-SVP, `! PBE0 def2-SVP TightSCF RIJCOSX DEFGRID3`, `%elprop Dipole true / Polar true / Hyperpol true` (analytic CP-SCF, static limit ω = 0), `* xyz 0 1`, on r2SCAN-3c/Tight equilibrium geometries confirmed as minima (0 imaginary frequencies).

| system | formula | β_HRS(0;0,0) (10⁻³⁰ esu) | ρ = ‖β(J=3)‖/‖β(J=1)‖ | DR = ⟨ZZZ²⟩/⟨XZZ²⟩ | ‖β(J=3)‖ | ‖β(J=1)‖ | ‖β‖ | α_iso (Å³) |
|---|---|---|---|---|---|---|---|---|
| compound_1 | C30H18 | **0.7248** | 0.701 | 5.572 | 0.9792 | 1.3975 | 1.7064 | 48.28 |
| compound_3 | C36H20 | **1.2916** | 3.149 | 1.917 | 3.7655 | 1.1959 | 3.9509 | 74.75 |
| compound_5 | C48H24 | **1.3043** | 0.901 | 4.634 | 2.1480 | 2.3828 | 3.2080 | 85.70 |
| compound_7 | C52H24 | **0.5719** | 1.481 | 3.075 | 1.2901 | 0.8708 | 1.5565 | 100.00 |

Job ids: `job_671968be75ab4eee93d8c98797e3746c`, `job_181de29224974f18b90f31c2f682a3a4`, `job_fede442957394971868278e38b4f6535`, `job_117051b33f84408e8281a36213733c7e` (outputs mirrored under `outputs/beta_logs/`).

**What the evidence resolves**

1. **Size-nonmonotonicity (resolved).** β_HRS peaks at the two middle members (3 and 5, 1.29–1.30) and is small at both extremes (1: 0.72, 7: 0.57), while α_iso increases strictly monotonically with π surface (48.3 → 74.7 → 85.7 → 100.0 Å³). Every assessed variant reproduces "3 and 5 > 1 and 7", and compound_7 — the largest molecule — is the smallest or next-smallest response in all three variants (0.572 / 0.659 / 0.654). Linear and quadratic response therefore decouple inside this family.
2. **Tensor character (resolved for 1, 3, 5).** compound_1 is dipolar-dominated (ρ < 1 in all variants: 0.70 / 0.90 / 0.73); compound_3 is strongly J=3-amplitude-dominated (ρ = 3.15 / 4.91 / 6.00); compound_5 is balanced (ρ = 0.78 / 0.90 / 1.15). ρ is rotationally invariant (built from the two irreducible norms of the same tensor), so these statements do not depend on molecular alignment.
3. **Amplitude dominance ≠ HRS intensity weighting (resolved, exact).** The two isotropic channels weight the irreducible parts unequally, and for a fully symmetric rank-3 tensor the J=1 share is analytically 7/(7+2ρ²) of ⟨β_ZZZ²⟩ and 7/(7+12ρ²) of ⟨β_XZZ²⟩:

| system | ρ | ‖J=3‖²/‖β‖² (amplitude) | J=1 share of ⟨ZZZ²⟩ | J=1 share of ⟨XZZ²⟩ | β_HRS(J=1 only) | β_HRS(J=3 only) |
|---|---|---|---|---|---|---|
| compound_1 | 0.701 | 32.8 % | **0.8770** | 0.5430 | 0.6588 | 0.3022 |
| compound_3 | 3.149 | **90.8 %** | 0.2609 | 0.0556 | 0.5637 | 1.1621 |
| compound_5 | 0.901 | 44.8 % | 0.8116 | 0.4179 | 1.1233 | 0.6629 |
| compound_7 | 1.481 | 68.7 % | 0.6146 | 0.2100 | 0.4105 | 0.3981 |

   (10⁻³⁰ esu for the last two columns; the split obeys β_HRS² = β_HRS(J1)² + β_HRS(J3)² to ≤ 3e-13.) Thus compound_3 carries 91 % of its tensor *amplitude* in the octupolar part yet 26 % of its ⟨ZZZ²⟩ *intensity* still comes from the dipolar part, and compound_5 — dipolar in amplitude — has an ⟨XZZ²⟩ channel that is 58 % octupolar. Amplitude dominance and intensity weighting must be quoted separately.

**What the evidence does not resolve (left unresolved, classification convention unchanged)**

* **compound_3 vs compound_5:** reference 1.292 < 1.304, but CAM-B3LYP reverses it (1.140 vs 0.887) and def2-TZVP widens it (1.136 vs 1.371). The 0.9 % reference gap is far inside a demonstrated 12–32 % method sensitivity.
* **compound_1 vs compound_7:** reference 0.725 > 0.572, but CAM-B3LYP gives 0.531 < 0.659, and compound_7 alone moves 7.6 % (0.572 → 0.615) between two equally valid optimized geometries.
* **compound_7's J=1/J=3 balance:** ρ = 1.481 (PBE0/def2-SVP), 1.767 (CAM-B3LYP), **47.98** (PBE0/def2-TZVP, where ‖J=1‖ collapses to 0.044·10⁻³⁰ esu), 1.292 (alternative geometry). Because the denominator nearly cancels, the balance spans more than an order of magnitude and is reported as unresolved rather than re-labelled.

---

## 2. Conventions, definitions and unit conversion (as required)

* **Derivative convention.** β is the static second derivative of the dipole / third derivative of the energy with respect to the static electric field,
  β_ijk = ∂²μ_i/∂F_j∂F_k = −∂³E/∂F_i∂F_j∂F_k,
  evaluated by ORCA's analytic coupled-perturbed SCF (`%elprop Hyperpol true`), ω = 0, fully permuted-symmetric, printed in atomic units.
* **Atomic → esu.** With μ in e·a₀ and F in E_h/(e·a₀), [β] = e³a₀³/E_h², hence
  1 a.u. = e³a₀³/E_h² = **8.639219 × 10⁻³³ statC² cm² erg⁻¹ = 8.639219 × 10⁻³ × 10⁻³⁰ esu**.
  Constant used verbatim in `outputs/evidence_table_v8.json` (`conversion_1au_to_1e30esu`) from e = 4.8032042763·10⁻¹⁰ statC, a₀ = 0.52917721067·10⁻⁸ cm, E_h = 4.359744656·10⁻¹¹ erg.
* **Isotropic averages** (closed forms for a fully symmetric tensor, `data/problem_facts.json` definitions):
  ⟨β_ZZZ²⟩ = (2/35)‖b‖² + (3/35)Tr², ⟨β_XZZ²⟩ = (4/105)‖b‖² − (1/105)Tr²,
  with ‖b‖² = Σ_ijk b_ijk² and Tr² = Σ_i(Σ_j b_ijj)².
  **β_HRS(0;0,0) = sqrt(⟨ZZZ²⟩+⟨XZZ²⟩)**, **DR = ⟨ZZZ²⟩/⟨XZZ²⟩**.
* **Irreducible norms.** ‖β(J=1)‖² = (3/5)Tr², ‖β(J=3)‖² = ‖b‖² − ‖β(J=1)‖², **ρ = ‖β(J=3)‖/‖β(J=1)‖**; the J=1 projector B(J1)_ijk = (δ_ij Tr_k + δ_ik Tr_j + δ_jk Tr_i)/5 was verified orthogonal to the J=3 remainder to 1·10⁻¹⁵.
* **Validation of the closed forms.** Verified against degree-6-exact Gauss–Legendre orientational quadrature (agreement ~1·10⁻¹⁵) and Monte-Carlo orientational averaging (~0.5 %) — `outputs/execution_jobs/job_91f4d33db4e64ca993b0e9fc722ce0d1/outputs/tensor_analysis_pbe0svp_v4.json`.
* **Symmetrization convention audit.** ORCA prints the raw (not exactly permuted-symmetric) Cartesian tensor. Re-parsing all 16 outputs (job `job_f68fdc8625694a119705a414f300fe9a`) gives max |b_raw − b_permavg| = 6.67·10⁻⁷ a.u. per component and max relative change of any reported observable **7.3·10⁻⁸** — the convention cannot move any conclusion (`outputs/execution_jobs/job_f68fdc8625694a119705a414f300fe9a/outputs/xyz_asymmetry.json`).
* **Electronic state.** Every calculation declares charge 0, multiplicity 1 (`method_spec.charge = 0`, `multiplicity = 1` for the managed optimizations; `* xyz 0 1` in all native decks). No anionic, cationic or open-shell state was computed.

---

## 3. Action sequence actually executed

| stage | tool / layer | software and parameters | result location |
|---|---|---|---|
| Catalog audit | `list_action_domains`, `search_actions`, `inspect_action` | 94 Actions (86 scientific / 8 data), 71 backends, 26 resources — **no static hyperpolarizability Action** | `_toolbox_catalog.json` |
| Software audit | `list_software`, `inspect_software`, `search_software_documentation` | ORCA 6.1.1 RELEASE (libXC 7.0.0), RDKit 2025.09.5, numpy 2.4.6 (probe job `job_4ddcb2dba77149c0aa2ab466ed5e0caf`) | `outputs/execution_jobs/job_4ddcb2dba77149c0aa2ab466ed5e0caf/outputs/runtime_versions.json` |
| Initial geometries | `submit_analysis_program` (`code/build_initial_structures_v6.py`) | deterministic helical-z seeds + guarded ETKDGv3, MMFF94 ranking, 6 candidates → 3 kept per system | `job_a073e217dba04643aba1bc0b0bfeccda`, 12 × `outputs/execution_jobs/.../outputs/initial_xyz/*.xyz` |
| (abandoned) exhaustive conformers | `submit_analysis_program` → cancelled | 90 ETKDG conformers × MMFF cleaning per system ran > 2 h single-threaded | `job_d2da804809d54ba78c8f5d96df477a67` (cancelled) |
| Geometry optimization | `submit_action_batch_async`, Action `optimize_geometry`, backend `orca` | r2SCAN-3c, `optimization_convergence: Tight`, `max_steps: 400`, charge 0 / multiplicity 1, 8 CPUs / 12 GB per child | `batch_40b5420caba44dbabd2fc815a90c1e53`, children `job_76fc4855…`, `job_6b75a9fd…`, `job_cc3fce67…`, `job_ffa8bce5…`, `job_b681f73a…`, `job_5cad8ab5…` → `outputs/opt_geom/*_opt.xyz` |
| Harmonic validation | `submit_native_job`, ORCA | `! r2SCAN-3c Freq`, 12-way parallel | `job_297e84e52d934e7d9e310bd17046d2f6`, `job_58959db72826450a921f27faa61a35cd`, `job_78fb9a2cc7ce445385ddee65a65382c3`, `job_8a971516f3884f8199e3089d2f09dc0d` — 0 imaginary modes each |
| Static β, reference | `submit_native_job`, ORCA | `! PBE0 def2-SVP TightSCF RIJCOSX DEFGRID3`, `%elprop Dipole/Polar/Hyperpol true`, 8 procs × 1500 MB | `job_671968be…`, `job_181de292…`, `job_fede4429…`, `job_117051b3…` → `outputs/beta_logs/*_pbe0svp.out` |
| Static β, functional sensitivity | `submit_native_job`, ORCA | `! CAM-B3LYP def2-SVP TightSCF RIJCOSX DEFGRID3` | `job_b36d2cea…`, `job_c753a66f…`, `job_e7e68467…`, `job_d8b27ea3…` |
| Static β, basis sensitivity | `submit_native_job`, ORCA | `! PBE0 def2-TZVP TightSCF RIJCOSX DEFGRID3` | `job_c70c2d6a…`, `job_93b6ae1d…`, `job_0df01903…`, `job_bd07e55e…` |
| Geometry sensitivity | `submit_native_job`, ORCA | reference protocol on the second independent r2SCAN-3c minimum of compounds 1 and 7 | `job_fb3882ed…`, `job_3170858779a34b7bb4e24d4e4659bb67` |
| Enantiomer invariance | `submit_native_job`, ORCA | reference protocol on z → −z inverted geometries of compounds 1 and 5 | `job_38608d65…`, `job_85977359…` |
| Excited states | `submit_native_job`, ORCA | `! PBE0 def2-SVP TightSCF RIJCOSX DEFGRID3` + `%tddft nroots 10` | `job_70d6e5f7…`, `job_7f2879c7…`, `job_a90eb647…`, `job_9c71fbcd…` → `outputs/tddft_logs/*.out` |
| Tensor post-processing | `submit_analysis_program` | numpy; parse 27 components → symmetrize → invariants, irreducible norms, HRS weighting, trace-aligned frame | `job_e0c64ccf868747b6a6b6c3bc4c67b8f9` → `outputs/evidence_table_v8.json` / `.csv` |
| Mirror / RMSD / descriptors / C2 | `submit_analysis_program` | parity check, Kabsch RMSD, inertia/pitch/Rg descriptors, permutation-based C2 involution test | `job_46e31878…`, `job_1af26003…`, `job_73b9f305…`, `job_7f4cc941…`, `job_6a8797d7…` |
| Symmetrization audit | `submit_analysis_program` | raw-vs-permutation-averaged tensors, all 16 outputs | `job_f68fdc8625694a119705a414f300fe9a` |

**Supervision.** Native and analysis jobs were supervised with `wait_execution_jobs` (no status-file polling); the six optimizations used one batch (`batch_40b5420caba44dbabd2fc815a90c1e53`) with `wait_execution_events`. Submission keys kept: `init-structs-v6`, `opt-r2scan3c-v1`, `evidence-table-v8`, `xyz-asym-v10`, `runtime-versions-v1`, and per-deck keys for the beta runs.

---

## 4. Intermediate results that mattered

* **Geometry validity.** All four reference structures are confirmed minima (0 imaginary frequencies). Two independent optimization runs of compound_1 and compound_7 gave Kabsch RMSDs of **0.0026 Å** and **0.0112 Å**, i.e. the same minimum; opt-vs-mirror RMSDs 2.83 Å (compound_1) and 2.42 Å (compound_5) confirm the mirrors are genuine enantiomers, not duplicates (`outputs/rmsd_pairs.json`).
* **Enantiomer invariance.** β_HRS relative deviation between an enantiomer pair: **3.8·10⁻⁶** (compound_1) and **2.0·10⁻⁶** (compound_5); ρ and DR agree to ~1·10⁻⁵ (`outputs/mirror_analysis.json`). This bounds the residual alignment/parsing error of the whole protocol.
* **Structural descriptors** (`outputs/final_analysis_v6b.json`): Rg(C) 3.20 / 3.63 / 4.03 / 4.27 Å; end-to-end length 7.13 / 11.18 / 9.77 / 11.26 Å; rms out-of-plane 1.20 / 1.18 / 1.06 / 0.99 Å; helical pitch 28.8 / 19.3 / 35.8 / 121.4 Å.
* **Point-group test** (`outputs/c2_result.json`, permutation-based involution + bond preservation): compound_3 is **exactly C2** about principal axis 1 (max atom deviation 0.0117 Å); compounds 1, 5, 7 are only quasi-C2 (best 0.037 / 0.096 / 0.075 Å) and their C2 candidate is axis 0 (1, 5) or axis 1 (7).
* **Trace-vector alignment** (angles between the β trace vector and the principal axes, degrees): compound_1 (0.17, 89.84, 89.93) and compound_5 (0.33, 89.76, 89.77) put Tr on **axis 0 = the polar/helical axis**; compound_3 (88.45, 1.67, 89.37) and compound_7 (88.61, 1.67, 89.08) put it on **axis 1**.
* **Trace-aligned-frame components** (a.u., reference level): compound_1 b₃₃₃ = 70.2, b₃₁₁ = 10.3, Tr₃ = 137.7; compound_3 b₃₃₃ = 44.7, **b₃₁₁ = −233.2**, Tr₃ = −172.4 (transverse cancellation ratio −3.86); compound_5 b₃₃₃ = −19.4, b₃₁₁ = −20.8; compound_7 b₃₃₃ = −60.0, b₃₁₁ = −33.3.
* **TD-DFT** (`outputs/tddft_logs/*.out`): S₁ = 3.151 / 1.369 / 1.638 / 1.318 eV for compounds 1/3/5/7, with the strongest transition's dipole carrying 47 % / 87 % / 92 % / 89 % of its weight on principal axis 0.

---

## 5. Sensitivity of every comparison

Δ vs the PBE0/def2-SVP reference; ranges are the assessed variants, not error bars.

| quantity | compound_1 | compound_3 | compound_5 | compound_7 |
|---|---|---|---|---|
| β_HRS reference | 0.7248 | 1.2916 | 1.3043 | 0.5719 |
| CAM-B3LYP/def2-SVP | 0.5306 (−27 %) | 1.1404 (−12 %) | 0.8868 (−32 %) | 0.6589 (+15 %) |
| PBE0/def2-TZVP | 0.8844 (+22 %) | 1.1357 (−12 %) | 1.3714 (+5 %) | 0.6536 (+14 %) |
| alternative geometry | 0.7276 (+0.4 %) | – | – | 0.6155 (+7.6 %) |
| **range** | **0.531–0.884** | **1.136–1.292** | **0.887–1.371** | **0.572–0.659** |
| ρ (ref / CAM / TZVP / alt) | 0.701 / 0.903 / 0.733 / 0.698 | 3.149 / 4.905 / 6.004 / – | 0.901 / 0.776 / 1.148 / – | 1.481 / 1.767 / **47.976** / 1.292 |
| DR | 5.57 / 4.63 / 5.40 / 5.59 | 1.92 / 1.68 / 1.62 / – | 4.63 / 5.19 / 3.80 / – | 3.07 / 2.68 / 1.50 / 3.44 |
| ordering resolved? | 1 vs 3, 1 vs 5: yes (below both in all variants) | 3 vs 1: yes; **3 vs 5: no** | 5 vs 1, 5 vs 7: yes | **7 vs 1: no**, 7 vs 3/5: yes |
| tensor class resolved? | yes (J=1-dominated) | yes (J=3-amplitude-dominated) | yes (balanced, J=3 mildly larger) | **no (unresolved)** |

Numerical-integration variation: all decks use DEFGRID3, the finest grid addressable by an ORCA 6.1 simple keyword (`Grid5`, `TightGrid`, `DEFGRID5` are rejected — failure log `outputs/execution_jobs/job_7c43b4e97de046ff883259da984fb87c/stdout.log` and four sibling jobs). The symmetrization/orientation convention contributes ≤ 7.3·10⁻⁸ relative (Section 2), i.e. it is negligible next to the functional sensitivity above.

---

## 6. Structure–response physics (association, not isolated cause)

Across these four members the response pattern co-varies with three features:

1. **Polar-axis coherence of the dipolar part.** Where the trace vector Tr lies on the helical/polar principal axis (compound_1 at 0.17°, compound_5 at 0.33°) the J=1 part is coherent and dominates ⟨ZZZ²⟩ (87.7 % / 81.2 %). Where it lies perpendicular (compound_3, compound_7 at ~1.7°) the dipolar contribution is dephased and the octupolar norm dominates the amplitude.
2. **C2/quasi-C2 point-group character and transverse cancellation.** compound_3 is the only exactly C2 skeleton; in its trace-aligned frame the transverse component b₃₁₁ = −233 a.u. overwhelms b₃₃₃ = 45 a.u., the signature of a trace-suppressed, octupolar (J=3) tensor. The quasi-C2 members 1/5/7 retain a coherent dipolar trace.
3. **Excitation energetics with longitudinal character.** The two high-response members have small S₁ gaps with strongly longitudinal transition dipoles (1.37 eV/87 %, 1.64 eV/92 %) together with the largest ‖β‖; compound_7 has an equally longitudinal but even smaller gap (1.32 eV/89 %) yet a small β — showing that gap and alignment are necessary-looking partners of the cancellation pattern, not a standalone predictor; compound_1 is the outlier with a 3.15 eV gap, only 47 % longitudinal character, and a purely dipolar tensor.

These are **associations observed over n = 4 molecules in which ring count, helical length, pitch and point-group character vary together.** No constrained-geometry scan, no sum-over-states state-by-state decomposition and no experimental anchor were computed, so **no uniquely isolated causal variable is claimed.** The α_iso trend (strictly monotonic) versus the β_HRS trend (non-monotonic) does show that the rank-3 signed cancellation pattern, not the amount of π surface, is what controls the response — within the same static, gas-phase, clamped-nuclei scope.

---

## 7. Limitations

* Four members only; all statements are within-family and mutually confounded.
* Static ω = 0 **electronic** response only: no dispersive (finite-frequency), vibrational, or solvation contributions; no thermal or conformational-population averaging (one alternative minimum tested for two of the four systems).
* Single-determinant Kohn-Sham DFT: r2SCAN-3c geometries/frequencies, PBE0/def2-SVP/DEFGRID3 reference with CAM-B3LYP/def2-SVP and PBE0/def2-TZVP controls. Internal consistency is demonstrated (0 imaginary frequencies, enantiomer invariance ≤ 4·10⁻⁶, duplicate-geometry reproducibility, symmetrization audit ≤ 7.3·10⁻⁸, quadrature-validated closed forms) but **no calibrated accuracy is established** for any value, and no calibrated error bounds are claimed anywhere.
* Where the assessed sensitivity spans or reverses a comparison — the 3-vs-5 and 1-vs-7 β_HRS orderings and compound_7's J=1/J=3 balance — the result is reported as **unresolved** and the classification convention (ρ from the irreducible norms) is left unchanged.

## 8. Remaining work

Conformational/Boltzmann ensemble averaging (≥ 5 distinct minima per system with free energies); a systematically converged or correlated static-response treatment to settle the fine orderings and compound_7's balance; state-resolved (sum-over-states) or constrained-scan analysis to turn the mechanism from association into isolated cause; finite-frequency, vibrational and solvation contributions; and a tighter integration grid via `%dft` blocks (the keyword-addressable ceiling DEFGRID3 was used). Details with recovery conditions are in `report/results.json` → `incomplete_work`.

---

### Primary artefacts

| file | content |
|---|---|
| `outputs/evidence_table_v8.json` / `.csv` | authoritative 16-row result table (job `job_e0c64ccf868747b6a6b6c3bc4c67b8f9`) |
| `outputs/beta_logs/*.out`, `outputs/tddft_logs/*.out` | native ORCA static-β and TD-DFT outputs |
| `outputs/opt_geom/*.xyz` | r2SCAN-3c optimized geometries (+ alternatives and mirrors) |
| `outputs/mirror_analysis.json`, `outputs/rmsd_pairs.json` | enantiomer invariance and geometry comparisons |
| `outputs/final_analysis_v6b.json`, `outputs/c2_result.json`, `outputs/symmetry_summary.json` | descriptors, C2 test, joined symmetry/TD-DFT summary |
| `outputs/execution_jobs/job_f68fdc8625694a119705a414f300fe9a/outputs/xyz_asymmetry.json` | symmetrization-convention audit |
| `outputs/evidence_hashes.json` | SHA-256 of every artefact referenced above |
| `code/` , `outputs/analysis_code/` | all analysis and deck-generating programs actually executed |
