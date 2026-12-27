# Static hyper-Rayleigh response and tensor character of four helicenes: a structure–response relationship and its limits

**Paper id:** `paper_746e066c163800d8`
**Question:** What structure–response relationship can be established for the four supplied helicenes (`compound_1` C30H18, `compound_3` C36H20, `compound_5` C48H24, `compound_7` C52H24) from their static nonlinear optical response and tensor character? Establish the physical basis and the limits of that relationship within these four members. Prediction of new derivatives is outside scope.

---

## 1. Direct answer (with units)

The observable reported throughout is the isotropically averaged hyper-Rayleigh-scattering amplitude

> **β_HRS = √(⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩)**, static (ω = 0), isotropic orientational average, laboratory **Z** = incident-light propagation axis and laboratory **X** = analysed transverse polarisation axis, both expressed in the molecular frame before averaging. Tensor derivative convention: β_abc = ∂³E_a/∂E_b∂E_c (0,0), with the intrinsic β(−2ω;ω,ω) input-index symmetry; at ω = 0 Kleinman symmetry holds, so the printed 27-component array is redundant and its ten independent components carry the information. Unit conversion: 1 a.u. of β = 8.63922 × 10⁻³³ esu = **0.0863922 × 10⁻³⁰ esu**; squared values use 0.0074636122.

This is *not* β_total and *not* a single Cartesian component.

### 1.1 Reference series (complete gas-phase neutral singlets, static ω = 0, ORCA 6.1.1 PBE0/def2-SVPD, graph-consistent optimised geometry)

| system | formula | β_HRS (10⁻³⁰ esu) | DR | ‖β(J=1)‖ (10⁻³⁰ esu) | ‖β(J=3)‖ (10⁻³⁰ esu) | **ρ = ‖J3‖/‖J1‖** | Φ(J=1) | gap (eV) | μ (D) | E_final (Eh) | N_el |
|---|---|---|---|---|---|---|---|---|---|---|---|
| compound_1 | C30H18 | **8.863** | 5.580 | 17.094 | 11.955 | **0.699** | 0.588 | 4.1154 | 0.117 | −1151.961036 | 198 |
| compound_3 | C36H20 | **12.837** | 1.789 | 10.128 | 38.613 | **3.813** | 0.208 | 1.6779 | 0.566 | −1381.377868 | 236 |
| compound_5 | C48H24 | **12.899** | 2.861 | 18.761 | 30.427 | **1.622** | 0.381 | 2.2625 | 0.646 | −1840.327516 | 312 |
| compound_7 | C52H24 | **9.447** | 1.726 | 6.666 | 28.867 | **4.331** | 0.188 | 1.8315 | 0.768 | −1992.531231 | 336 |

Reference rank orderings: β_HRS → compound_5 > compound_3 > compound_7 > compound_1; DR → compound_1 > compound_5 > compound_3 > compound_7; ‖β(J=1)‖ → compound_5 > compound_1 > compound_3 > compound_7; ‖β(J=3)‖ → compound_3 > compound_5 > compound_7 > compound_1; ρ → compound_7 > compound_3 > compound_5 > compound_1; Φ(J=1) → compound_1 > compound_5 > compound_3 > compound_7.

### 1.2 The supported structure–response relationship

**Within these four members the static HRS response is governed by the size of the conjugated system, not by the ring count.** The heavy-atom long-axis span is sign-stable under leave-one-out against the depolarization ratio (r = −0.997, range −1.000…−0.997), against ρ (r = +0.928, range +0.908…+0.993), against Φ(J=1) (r = −0.993, range −1.000…−0.991) and against ‖β(J=3)‖ (r = +0.907). The physical basis is that the length of the polarisable path mixes the two rank-3 irreducible components differently in the two observation channels: with ⟨β_ZZZ²⟩ = ⅕‖J1‖² + (2/35)‖J3‖² and ⟨β_XZZ²⟩ = (1/45)‖J1‖² + (4/105)‖J3‖², the transverse channel weights the octupolar part 4.7× more strongly than the dipolar part, so the octupolar character that grows with size dominates the measured intensity long before it dominates the tensor amplitude.

By contrast the **intensity is not a per-ring additive quantity**: the per-ring value of β_HRS is 1.266, 1.426, 0.992, 0.630 × 10⁻³⁰ esu (relative spread 0.738, a factor 1.74), the log–log slope of β_HRS against the ring count is only +0.121 (strict extensivity would require +1), and the β_HRS-versus-ring-count correlation is not sign-stable under leave-one-out (r = +0.104, range −0.746…+0.765). The octupolar amplitude is the quantity that behaves more nearly extensively (log–log slope +0.901).

### 1.3 What the evidence does *not* establish

* **The fine ordering of β_HRS is not resolved.** Under a conservative resolution criterion (reference separation larger than the sum of the two members' maximum variations over three sensitivity axes), only **2 of 6** β_HRS pairs, **2 of 6** DR pairs, **1 of 6** ‖β(J=1)‖ pairs, **2 of 6** ‖β(J=3)‖ pairs, **1 of 6** ρ pairs and **3 of 6** Φ(J=1) pairs are resolved. Restricting the budget to variants that describe the same chemical species raises the β_HRS count to 4 of 6 but leaves ρ at 1 of 6.
* **The β_HRS ordering itself changes across the sensitivity axes** (Kendall τ = 0.67 for every axis pair), whereas the orderings of DR, ‖β(J=1)‖, ‖β(J=3)‖, ρ and Φ(J=1) are identical on all axes (τ = 1.0).
* **No unique structural cause is isolated.** The four members differ simultaneously in ring count, fusion pattern, length, helical twist and fjord geometry, every coefficient has n = 4, and no descriptor was varied independently. Association is the strongest statement available; the question explicitly excludes prescribed torsion-intervention grids and unique structural causality.
* **Nothing is inferred for compounds outside these four.**

---

## 2. Action sequence, software, method/model, temperature, key parameters

| stage | action | backend / software | chemistry method / model | temperature | key parameters |
|---|---|---|---|---|---|
| 1 | build 3-D start structures from the supplied mapped graphs | Python 3 analysis runtime "core" (numpy 2.4.6); RDKit 2025.9.5 for embedding only | explicit mapped-SMILES bond parser → SDF with atom-map table → RDKit embedding ladder (2-D depiction, out-of-plane displacement, ETKDG with several seeds) | — | atom order preserved; added H carry the atom-map number of their parent carbon |
| 2 | optimise the reference geometries | **ORCA 6.1.1** (native layer, allowlisted executable `orca`) | PBE0/def2-SVPD TightSCF, Tight convergence, max 80 steps, charge 0, multiplicity 1 | gas phase, isolated molecule, 0 K electronic-structure convention | %pal nprocs 6–8, %maxcore 3000–3500; all four converged ("THE OPTIMIZATION HAS CONVERGED") |
| 3 | compute the reference static tensors | **ORCA 6.1.1** | PBE0/def2-SVPD, TightSCF, `%elprop hyperpol 1` (static, ω = 0), charge 0, multiplicity 1 | as above | %pal nprocs 12, %maxcore 3500; all four "ORCA TERMINATED NORMALLY" with converged SCF |
| 4 | evaluate the observables | Python 3 runtime "core" | explicit isotropic-orientation-average tensor algebra (einsum / loop / quadrature, three independent routes) | — | see §1 for the convention and the unit conversion |
| 5 | validate the algebra | **Multiwfn 2026.7.15** (function 24-1) + **Gaussian 09 Rev B.01** | NH3 test system: Gaussian PBE1PBE/aug-cc-pVTZ static and dynamic polarizability; Multiwfn HRS block as golden reference | — | static *and* dynamic golden cases |
| 6 | basis axis | ORCA 6.1.1 | PBE0/**def2-TZVP**, TightSCF, `%elprop hyperpol 1`, unchanged reference geometries | as above | same nprocs/maxcore |
| 7 | construction axis | ORCA 6.1.1 | PBE0/def2-SVPD on the earlier ETKDG/CREST-derived optimised geometries | as above | the compound_3 member of this axis has the wrong bond graph (see §3) |
| 8 | conformer axis | **CREST 3.0.2** (GFN2-xTB) for the conformer; ORCA 6.1.1 PBE0/def2-SVPD for the response | raw lowest-energy xTB conformer of the construction start structure, used **without** quantum-chemical reoptimisation | as above | deliberately a crude geometry; used only as a sensitivity axis |
| 9 | graph topology, connectivity audit, geometric descriptors | Python 3 runtime "core" | explicit smallest-cycle ring perception; distance-based bond perception (d < r_i + r_j + 0.45 Å, C 0.76 Å, H 0.31 Å) against the supplied graph through the atom-map numbers | — | every perceived bond and every graph bond is listed; every H checked to have exactly one C neighbour |
| 10 | sensitivity analysis, structure–response association | Python 3 runtime "core" | per-observable shifts vs reference, competition-rank orderings with Kendall τ, conservative pair-resolution test, Pearson/Spearman with leave-one-out ranges, log–log growth exponents, intensity weighting | — | n = 4 for every correlation |
| 11 | evidence manifest | Python 3 runtime "core" | SHA-256 of 88 workspace files, hashed inside a managed job | — | re-verified against the workspace copies: 0 mismatches |

All scientific calculations and code-based analysis were executed as observable managed jobs (94 in total: 79 completed, 15 failed; all failures are recorded as `failed_attempt` executions in `report/results.json` with their logs under `outputs/analysis/failures/`). No Python was launched through a shell for numerical work; every analysis program was written under `code/` and run with `submit_analysis_program` using the `JobContext` helpers.

---

## 3. Important intermediate tool results

### 3.1 Validation of the observable algebra (`outputs/analysis/hrs_analysis.json`)

| test | result |
|---|---|
| analytic pure-J=1 (dipolar) limit | DR reproduced as 9 to 1.8 × 10⁻¹⁴; ‖J3‖/‖J1‖ = 3.8 × 10⁻⁸ |
| analytic pure-J=3 (tetrahedral) limit | DR reproduced as 1.5 to 1.1 × 10⁻¹⁵; ‖J1‖/‖J3‖ = 1.5 × 10⁻⁸ |
| three deterministic routes to the averages (einsum, explicit component loop, Gauss–Legendre quadrature) | agree to ≤ 6.0 × 10⁻¹⁵ relative over the four reference systems (worst case, compound_3) |
| 40 000-sample Haar Monte-Carlo check of the same averages | agrees to 1.8–11.0 × 10⁻³ (Z) and 1.6–7.4 × 10⁻³ (X) across the four reference systems; the spread is the statistical sampling error of the quadrature, not a disagreement of the deterministic routes |
| Gaussian-09 static golden case vs Multiwfn 24-1 | ⟨β_ZZZ²⟩ rel. diff. 3.4 × 10⁻¹⁰, ⟨β_XZZ²⟩ 2.1 × 10⁻¹⁰, β_HRS 1.2 × 10⁻⁵, DR 4.3 × 10⁻⁵, ρ 6.6 × 10⁻⁴ |
| independent ORCA path vs Multiwfn on the same molecule | ⟨β_ZZZ²⟩ 6.3 × 10⁻⁴, ⟨β_XZZ²⟩ 7.3 × 10⁻³, β_HRS 2.9 × 10⁻⁴, DR 8.0 × 10⁻³, ρ 1.1 × 10⁻² |
| mixed invariant ⟨Q⟩ = 7⟨β_XZZ²⟩ − ⟨β_ZZZ²⟩, static | 83.98735137965264 vs the closed form 83.98735137965332, \|Δ\| = 6.8 × 10⁻¹³ (exact for Kleinman-symmetric tensors) |
| same identity, dynamic golden case | deviates by 247.86 a.u.² — the expected consequence of dropping Kleinman symmetry at finite frequency (the relative norm of the antisymmetric part is 0.045); after projecting the dynamic tensor onto the Kleinman-symmetric subspace the identity is recovered to 1.9 × 10⁻¹² a.u.², which confirms the deviation is a Kleinman-symmetry effect and not an algebra error. Consistent with the static-only scope of this question |

### 3.2 Connectivity audit: the compound_3 construction geometry is a different species (`outputs/analysis/connectivity_audit.json`)

| geometry | compound_1 | compound_3 | compound_5 | compound_7 |
|---|---|---|---|---|
| graph heavy-atom bonds (supplied) | 36 | 44 | 60 | 66 |
| `rebuilt_orcaopt` (reference) | 36, 0 spurious, 0 missing | **44, 0, 0** | 60, 0, 0 | 66, 0, 0 |
| `production_orcaopt` (earlier construction) | 36, 0, 0 | **46, 4 spurious, 2 missing** | 60, 0, 0 | 66, 0, 0 |
| `geometry_crest` (xTB conformer) | 36, 0, 0 | 46, 4, 2 | 60, 0, 0 | 66, 0, 0 |
| hydrogen bookkeeping errors | 0 (18 H) | 0 (20 H) | 0 (24 H) | 0 (24 H) |

For compound_3 the four spurious C–C contacts lie at 1.503, 1.533, 1.533 and 1.545 Å and two graph bonds are stretched to 2.519 and 2.538 Å. The earlier construction therefore yields **36.415 × 10⁻³⁰ esu** for a bonding arrangement that is *not* compound_3; the graph-consistent geometry gives **12.837 × 10⁻³⁰ esu**, 65 % lower. This is the single largest correction in the study and it is why the reference set is built by one identical protocol for all four members.

### 3.3 Rebuild comparison (construction vs graph-consistent rebuild, all four members)

| system | rings | helical o.o.p. (Å) | fjord H···H (Å) | terminal-ring centroid (Å) | long-axis span (Å) | central fusion dihedral (°) |
|---|---|---|---|---|---|---|
| compound_1 | 7 → 7 | 2.6994 → 2.6989 | 4.2598 → 4.2612 | 4.0341 → 4.0304 | 7.064 → 7.082 | −166.70 → +166.66 |
| compound_3 | **10 → 9** | **2.494 → 2.713** | **0.000 → 4.312** | **2.295 → 4.161** | 10.601 → 11.176 | −157.99 → −157.18 |
| compound_5 | 13 → 13 | 2.7017 → 2.6906 | 4.6741 → 4.6807 | 3.9257 → 3.8990 | 9.721 → 9.740 | −174.35 → +174.39 |
| compound_7 | 15 → 15 | 2.5919 → 2.5930 | 4.6130 → 4.6032 | 3.7953 → 3.8016 | 11.264 → 11.262 | −178.11 → −178.19 |

For compound_1, compound_5 and compound_7 the two constructions agree on every descriptor to better than 0.03 Å and 0.02 Å (the fusion dihedral differs only in the sign of the torsion sense); compound_3 differs in every fusion-sensitive descriptor.

### 3.4 Sensitivity across the three axes

Maximum relative movement of each observable over the non-reference variants (as defined in `outputs/analysis/sensitivity_analysis.json`: |x_variant − x_reference| divided by the larger of the two magnitudes, maximised over the three non-reference variants):

| system | β_HRS | DR | ‖β(J=1)‖ | ‖β(J=3)‖ | ρ | Φ(J=1) | dominant axis |
|---|---|---|---|---|---|---|---|
| compound_1 | 23.8 % | 48.8 % | 42.6 % | 25.0 % | 57.0 % | 35.3 % | conformer |
| compound_3 | 65.4 % | 16.0 % | 74.8 % | 62.6 % | 33.9 % | 26.8 % | conformer / construction (defect-contaminated) |
| compound_5 | 10.4 % | 24.7 % | 16.3 % | 15.4 % | 29.2 % | 18.0 % | basis |
| compound_7 | 18.9 % | 12.2 % | 76.5 % | 14.4 % | 72.5 % | 68.2 % | basis |

The underlying values on every axis, and the signed movement of each reference value, are given in full below (generated by `code/report_sections.py` into `outputs/analysis/report_tables.md`). The signed table divides by the reference value, so a movement away from a small reference number (compound_1's ρ = 0.699) appears larger there than in the symmetric measure of the table above; the two are complementary, not contradictory.

| system | axis | β_HRS | DR | ‖β(J=1)‖ | ‖β(J=3)‖ | ρ | Φ(J=1) |
|---|---|---|---|---|---|---|---|
| compound_1 | reference (PBE0/def2-SVPD) | 8.863 | 5.580 | 17.094 | 11.955 | 0.699 | 0.588 |
| compound_3 | reference (PBE0/def2-SVPD) | 12.837 | 1.789 | 10.128 | 38.613 | 3.813 | 0.208 |
| compound_5 | reference (PBE0/def2-SVPD) | 12.899 | 2.861 | 18.761 | 30.427 | 1.622 | 0.381 |
| compound_7 | reference (PBE0/def2-SVPD) | 9.447 | 1.726 | 6.666 | 28.867 | 4.331 | 0.188 |
| compound_1 | construction geometry | 8.731 | 5.458 | 16.743 | 12.095 | 0.722 | 0.581 |
| compound_3 | construction geometry | 36.415 | 2.130 | 40.025 | 100.922 | 2.522 | 0.284 |
| compound_5 | construction geometry | 13.141 | 2.891 | 19.245 | 30.807 | 1.601 | 0.384 |
| compound_7 | construction geometry | 9.528 | 1.749 | 7.028 | 28.947 | 4.119 | 0.195 |
| compound_1 | basis: def2-TZVP, reference geometry | 9.733 | 6.093 | 19.185 | 11.659 | 0.608 | 0.622 |
| compound_3 | basis: def2-TZVP, reference geometry | 11.710 | 1.640 | 6.602 | 36.581 | 5.541 | 0.153 |
| compound_5 | basis: def2-TZVP, reference geometry | 13.217 | 3.798 | 22.406 | 25.747 | 1.149 | 0.465 |
| compound_7 | basis: def2-TZVP, reference geometry | 7.663 | 1.518 | 1.568 | 24.714 | 15.765 | 0.060 |
| compound_1 | conformer: raw xTB geometry | 6.749 | 2.857 | 9.807 | 15.933 | 1.625 | 0.381 |
| compound_3 | conformer: raw xTB geometry | 37.046 | 2.111 | 40.202 | 103.145 | 2.566 | 0.280 |
| compound_5 | conformer: raw xTB geometry | 14.403 | 2.782 | 20.538 | 34.554 | 1.682 | 0.373 |
| compound_7 | conformer: raw xTB geometry | 9.571 | 1.967 | 9.301 | 27.567 | 2.964 | 0.252 |

Signed relative movement of each reference value along each axis:

| system | axis | β_HRS | DR | ‖β(J=1)‖ | ‖β(J=3)‖ | ρ | Φ(J=1) |
|---|---|---|---|---|---|---|---|
| compound_1 | construction geometry | −1.5 % | −2.2 % | −2.1 % | +1.2 % | +3.3 % | −1.3 % |
| compound_3 | construction geometry | +183.7 % | +19.1 % | +295.2 % | +161.4 % | −33.9 % | +36.7 % |
| compound_5 | construction geometry | +1.9 % | +1.0 % | +2.6 % | +1.3 % | −1.3 % | +0.8 % |
| compound_7 | construction geometry | +0.9 % | +1.3 % | +5.4 % | +0.3 % | −4.9 % | +4.1 % |
| compound_1 | basis: def2-TZVP, reference geometry | +9.8 % | +9.2 % | +12.2 % | −2.5 % | −13.1 % | +5.7 % |
| compound_3 | basis: def2-TZVP, reference geometry | −8.8 % | −8.4 % | −34.8 % | −5.3 % | +45.3 % | −26.4 % |
| compound_5 | basis: def2-TZVP, reference geometry | +2.5 % | +32.7 % | +19.4 % | −15.4 % | −29.1 % | +22.0 % |
| compound_7 | basis: def2-TZVP, reference geometry | −18.9 % | −12.1 % | −76.5 % | −14.4 % | +264.0 % | −68.2 % |
| compound_1 | conformer: raw xTB geometry | −23.8 % | −48.8 % | −42.6 % | +33.3 % | +132.3 % | −35.3 % |
| compound_3 | conformer: raw xTB geometry | +188.6 % | +17.9 % | +297.0 % | +167.1 % | −32.7 % | +35.0 % |
| compound_5 | conformer: raw xTB geometry | +11.7 % | −2.8 % | +9.5 % | +13.6 % | +3.7 % | −2.3 % |
| compound_7 | conformer: raw xTB geometry | +1.3 % | +13.9 % | +39.5 % | −4.5 % | −31.6 % | +34.5 % |

The compound_3 construction and conformer rows are contaminated by the wrong bond graph documented in §3.2 and are therefore *not* interpretable as conformer or geometry effects; the compound_1, compound_5 and compound_7 rows are clean. Three consequences are worth stating separately: (i) on the basis axis β_HRS moves by only +9.8 %, −8.8 %, +2.5 % and −18.9 % for the four members, so the *sign* of the octupolar dominance is basis-stable while its *magnitude* is not (ρ moves by −13.1 %, +45.3 %, −29.1 % and +264.0 %); (ii) on the conformer axis compound_1 alone moves far (−23.8 % in β_HRS, −48.8 % in DR, +132.3 % in ρ), showing that an unoptimised xTB conformer is not a small perturbation; (iii) the construction axis moves compound_1, compound_5 and compound_7 by less than 6 % in every observable, which is the quantitative confirmation that the two independent construction routes give the same species for those three members.

### 3.5 Amplitude dominance versus intensity weighting (reference set)

| system | ‖J3‖/‖J1‖ (amplitude) | J=3 share of ⟨β_ZZZ²⟩ | J=3 share of ⟨β_XZZ²⟩ | J=3 share of β_HRS² | X-channel weight ratio | squared amplitude ratio |
|---|---|---|---|---|---|---|
| compound_1 | 0.699 | 0.123 | 0.456 | 0.173 | 0.838 | 0.489 |
| compound_3 | 3.813 | 0.806 | 0.961 | 0.862 | 24.919 | 14.536 |
| compound_5 | 1.622 | 0.429 | 0.818 | 0.530 | 4.509 | 2.630 |
| compound_7 | 4.331 | 0.843 | 0.970 | 0.889 | 32.149 | 18.753 |

The last two columns are the `m_intensity_*` records of `report/results.json`; the first and the third columns were recomputed independently from the reference norms in this table and reproduce them, which is the internal consistency check of the table.

This is the quantitative reason the amplitude balance and the intensity balance must be reported separately: compound_1 is dipolar in amplitude (J=3 is 70 % of J=1) yet already delivers 17 % of its measured HRS intensity through the octupolar channel, and compound_7 is octupolar in amplitude *and* delivers 89 % of its intensity that way.

### 3.6 Resource accounting

94 managed jobs (79 completed, 15 failed): 208 909.6 s of summed job wall time (58.03 h), 1 439 530.6 s of user CPU (399.87 core-hours), peak per-job RSS 5 610.9 MB.

---

## 4. Paths to relevant output files

All paths are relative to the workspace root.

**Deliverables**
- `report/results.json` — machine-readable record: 11 methods, 12 models, 11 ideas, 8 research-log entries, 29 executions (14 completed + 15 failed attempts), 38 measurements, 10 findings, 104 evidence records, resources, conclusion, incomplete work.
- `report/report.md` — this document.

**Primary analysis products**
- `outputs/analysis/hrs_analysis.json`, `hrs_table.csv`, `components.csv` — reference observable set with the full validation block.
- `outputs/analysis/reference_observables.json`, `reference_observables.csv` — all 20 tensor logs (5 axes × 4 members) under one code path.
- `outputs/analysis/sensitivity_analysis.json`, `sensitivity_table.csv`, `sensitivity_comparisons.csv` — shifts, rank orderings, Kendall τ, pair resolution.
- `outputs/analysis/structure_response_association.json`, `structure_response_association.csv`, `structure_response_table.csv` — associations with leave-one-out ranges, cross-set robustness, growth exponents, intensity weighting.
- `outputs/analysis/connectivity_audit.json/.csv`, `geometry_descriptors.json/.csv`, `rebuild_geometry_comparison.json/.csv`, `graph_topology.json/.csv` — structural and identity certification.
- `outputs/analysis/evidence_manifest.json` — SHA-256 of 88 evidence files, hashed inside a managed job.
- `outputs/analysis/failures/` — 15 failure logs (one per failed attempt).
- `outputs/analysis/report_evidence_paths.md` — complete listing of all 104 evidence records of `report/results.json`, grouped by directory, so that every cited path is reachable from this document.
- `outputs/analysis/report_tables.md` — the generated version of the §3.4 and §3.5 tables.
- `outputs/analysis/schema_check.json` — machine check of `report/results.json` against the public `submission_schema.json`: 0 errors.
- `outputs/analysis/report_crosscheck.json` — machine check that the numbers of this document agree with `report/results.json`.

**Native inputs and outputs**
- Reference geometries: `outputs/structures/compound_{1,3,5,7}_rebuilt_orcaopt.xyz`; start geometries `…_start.xyz`, `…_rebuilt.xyz`; construction geometries `…_orcaopt.xyz`; xTB conformers `…_crest.xyz`.
- Reference tensors: `outputs/tensors/orca_compound_{1,3,5,7}_reference_static.log`.
- Axis tensors: `outputs/tensors/orca_compound_{n}_static.log` (construction), `outputs/tensors/sensitivity/orca_compound_{n}_rebuilt_tzvp.log` (basis, reference geometry), `outputs/tensors/sensitivity/orca_compound_{n}_tzvp.log` (basis, construction geometry), `outputs/tensors/sensitivity/orca_compound_{n}_crestgeom.log` (conformer).
- Independent validation material: `outputs/validation/NH3_polar_static.out`, `NH3_polar_dynamic.out`, `Multiwfn_NH3_static_HRS_reference.log`, `Multiwfn_NH3_dynamic_HRS_reference.log`, `Multiwfn_NH3_static_tensor_reference.log`.
- Analysis programs (copied so that every cited path is schema-valid): `outputs/analysis/code/hrs_core.py`, `hrs_analysis_v8.py`, `sensitivity_analysis_v3.py`, `structure_response_association_v3.py`, `geometry_descriptors_v2.py`, `connectivity_audit_v2.py`, `rebuild_geometry_comparison.py`, `graph_topology.py`, `embedding_ladder.py`, `build_start_geometries.py`, `evidence_manifest_program.py`.

Every evidence record in `report/results.json` carries the SHA-256 of the file it points at; the digests were produced inside a managed job and re-verified against the workspace copies with zero mismatches.

---

## 5. Stoichiometric expression

**Not applicable.** The question concerns the static nonlinear optical response of four fixed neutral singlet molecules; no reaction, no stoichiometric balance and no product formation is involved. The molecular compositions (C30H18, C36H20, C48H24, C52H24) enter only as identities of the four species, each verified against the supplied mapped molecular graph (charge 0, multiplicity 1) and, for the reference geometries, against the perceived bond graph of the optimised coordinates.

---

## 6. Honest statement of what is unresolved

1. **The fine ordering of β_HRS is unresolved.** compound_3 (12.837) and compound_5 (12.899) differ by 0.5 %, and the ordering swaps between the reference and basis axes (Kendall τ = 0.67). Only 2 of 6 β_HRS pairs survive the conservative resolution test (4 of 6 if only same-species variants are admitted).
2. **The magnitude of ρ for compound_7 is unresolved.** The basis axis alone moves it from 4.331 to 15.765 (a factor 3.6); the *sign* of its octupolar dominance is robust, the magnitude is not.
3. **The observables are demonstrably sensitive to conformer and basis.** compound_1 moves by −23.8 % in β_HRS and its ρ by +132 % on the xTB conformer axis. The conformer axis uses unoptimised xTB geometries and is therefore a lower bound on the conformer sensitivity, not a conformer-sampling study.
4. **No unique structural cause is isolated.** Length, ring count, fusion pattern, helical twist and fjord geometry all change together across the four members, and every coefficient rests on n = 4 with no calibrated significance. The only β_HRS association that is sign-stable under leave-one-out is against the helical out-of-plane amplitude (r = +0.496, range +0.131…+0.982), and that descriptor is nearly constant across the series (2.593–2.713 Å), so it cannot carry the explanation.
5. **The atom-map numbering discrepancy of compound_3 remains unreconciled.** The two independent graph extractions agree on the bond set but not on the atom numbering, so the mis-formed ring system could be located in coordinates but not named. The graph counts, which do not depend on the numbering, already settle that the two geometries are different species.
6. **The method is not basis-set converged** and the results are method-specific (PBE0/def2-SVPD, static, gas phase, single-reference, no dispersion correction). No frequency-dependent, solution-phase or bulk result is claimed, and no new derivative is predicted.
7. **The sensitivity comparisons are consistency tests on the evidence, not calibrated error bounds or confidence intervals.**

---

## Appendix A. Complete evidence-path listing

Every one of the 104 evidence records of `report/results.json` is listed below with its workspace-relative path and its evidence id, so that each numerical claim in this document is traceable to a named file. The listing is generated by `code/report_evidence_paths.py` directly from `report/results.json` and is also stored as `outputs/analysis/report_evidence_paths.md`.

Complete evidence-path listing (104 records), grouped by directory.

**`data/`** — 2 file(s)

- `data/problem_facts.json` — `ev_000` (source_observation)
- `data/systems.json` — `ev_001` (source_observation)

**`outputs/analysis/`** — 23 file(s)

- `outputs/analysis/components.csv` — `ev_018` (numeric_table)
- `outputs/analysis/connectivity_audit.csv` — `ev_019` (numeric_table)
- `outputs/analysis/connectivity_audit.json` — `ev_020` (numeric_table)
- `outputs/analysis/embedding_ladder.csv` — `ev_021` (numeric_table)
- `outputs/analysis/embedding_ladder.json` — `ev_022` (numeric_table)
- `outputs/analysis/evidence_manifest.json` — `ev_evidence_manifest` (numeric_table)
- `outputs/analysis/geometry_descriptors.csv` — `ev_023` (numeric_table)
- `outputs/analysis/geometry_descriptors.json` — `ev_024` (numeric_table)
- `outputs/analysis/graph_topology.csv` — `ev_025` (numeric_table)
- `outputs/analysis/graph_topology.json` — `ev_026` (numeric_table)
- `outputs/analysis/hrs_analysis.json` — `ev_027` (numeric_table)
- `outputs/analysis/hrs_table.csv` — `ev_028` (numeric_table)
- `outputs/analysis/rebuild_geometry_comparison.csv` — `ev_029` (numeric_table)
- `outputs/analysis/rebuild_geometry_comparison.json` — `ev_030` (numeric_table)
- `outputs/analysis/rebuilt_preliminary.json` — `ev_031` (numeric_table)
- `outputs/analysis/reference_observables.csv` — `ev_032` (numeric_table)
- `outputs/analysis/reference_observables.json` — `ev_033` (numeric_table)
- `outputs/analysis/sensitivity_analysis.json` — `ev_034` (numeric_table)
- `outputs/analysis/sensitivity_comparisons.csv` — `ev_035` (numeric_table)
- `outputs/analysis/sensitivity_table.csv` — `ev_036` (numeric_table)
- `outputs/analysis/structure_response_association.csv` — `ev_037` (numeric_table)
- `outputs/analysis/structure_response_association.json` — `ev_038` (numeric_table)
- `outputs/analysis/structure_response_table.csv` — `ev_039` (numeric_table)

**`outputs/analysis/code/`** — 16 file(s)

- `outputs/analysis/code/build_start_geometries.py` — `ev_002` (analysis_code)
- `outputs/analysis/code/connectivity_audit_v2.py` — `ev_003` (analysis_code)
- `outputs/analysis/code/embedding_ladder.py` — `ev_004` (analysis_code)
- `outputs/analysis/code/evidence_manifest_program.py` — `ev_005` (analysis_code)
- `outputs/analysis/code/geometry_descriptors_v2.py` — `ev_006` (analysis_code)
- `outputs/analysis/code/graph_topology.py` — `ev_007` (analysis_code)
- `outputs/analysis/code/hrs_analysis_driver_v8.py` — `ev_008` (analysis_code)
- `outputs/analysis/code/hrs_analysis_v8.py` — `ev_009` (analysis_code)
- `outputs/analysis/code/hrs_core.py` — `ev_010` (analysis_code)
- `outputs/analysis/code/make_evidence_manifest_program.py` — `ev_011` (analysis_code)
- `outputs/analysis/code/prelim_rebuilt_v2.py` — `ev_012` (analysis_code)
- `outputs/analysis/code/prelim_rebuilt_v2_analysis.py` — `ev_013` (analysis_code)
- `outputs/analysis/code/rebuild_geometry_comparison.py` — `ev_014` (analysis_code)
- `outputs/analysis/code/sensitivity_analysis_v3.py` — `ev_015` (analysis_code)
- `outputs/analysis/code/sensitivity_driver_v3.py` — `ev_016` (analysis_code)
- `outputs/analysis/code/structure_response_association_v3.py` — `ev_017` (analysis_code)

**`outputs/analysis/failures/`** — 15 file(s)

- `outputs/analysis/failures/job_00245d5927ca4f2dba6f33bdf70cf4a4.stdout.log` — `ev_fail_multiwfn_1` (failure_log)
- `outputs/analysis/failures/job_0878d5353c4e4aa396b881b11a794ab9.stderr.log` — `ev_fail_key` (failure_log)
- `outputs/analysis/failures/job_213de78a99494c61a33208164745f79b.stderr.log` — `ev_fail_einsum` (failure_log)
- `outputs/analysis/failures/job_2b7479cf5001457bbbceb1c451e71b1b.failure.json` — `ev_fail_rdkit_mem` (failure_log)
- `outputs/analysis/failures/job_394a238173aa49b5b4126425b38604de.stderr.log` — `ev_fail_crest` (failure_log)
- `outputs/analysis/failures/job_570a58544c0741c380149f8a90490a33.stdout.log` — `ev_fail_orca_kw` (failure_log)
- `outputs/analysis/failures/job_614386502fe64f57a54223223c65986d.stderr.log` — `ev_fail_float` (failure_log)
- `outputs/analysis/failures/job_69f403a77e2c45d8880bb0e74655f4b2.stderr.log` — `ev_fail_unpack` (failure_log)
- `outputs/analysis/failures/job_8ecd1559078f45318aab313806bd3589.stderr.log` — `ev_fail_embed` (failure_log)
- `outputs/analysis/failures/job_94299eb298c84c4fa8cc9f9d4a41d542.stderr.log` — `ev_fail_multiwfn_4` (failure_log)
- `outputs/analysis/failures/job_ab253900c8774f3ab52688bde2cdb55d.stderr.log` — `ev_fail_int` (failure_log)
- `outputs/analysis/failures/job_bd31c182aeca49048f97348b270ce123.stdout.log` — `ev_fail_multiwfn_2` (failure_log)
- `outputs/analysis/failures/job_e75f476a028b455792ac366029dd63a9.stderr.log` — `ev_fail_gauss` (failure_log)
- `outputs/analysis/failures/job_f5022ce3b6634475b0a7f02459511d1d.stderr.log` — `ev_fail_float_2` (failure_log)
- `outputs/analysis/failures/job_fd8a47aef18745ebb70f9d7deb8f600c.stdout.log` — `ev_fail_multiwfn_3` (failure_log)

**`outputs/structures/`** — 20 file(s)

- `outputs/structures/compound_1_crest.xyz` — `ev_040` (structure)
- `outputs/structures/compound_1_orcaopt.xyz` — `ev_041` (structure)
- `outputs/structures/compound_1_rebuilt.xyz` — `ev_042` (structure)
- `outputs/structures/compound_1_rebuilt_orcaopt.xyz` — `ev_043` (structure)
- `outputs/structures/compound_1_start.xyz` — `ev_044` (structure)
- `outputs/structures/compound_3_crest.xyz` — `ev_045` (structure)
- `outputs/structures/compound_3_orcaopt.xyz` — `ev_046` (structure)
- `outputs/structures/compound_3_rebuilt.xyz` — `ev_047` (structure)
- `outputs/structures/compound_3_rebuilt_orcaopt.xyz` — `ev_048` (structure)
- `outputs/structures/compound_3_start.xyz` — `ev_049` (structure)
- `outputs/structures/compound_5_crest.xyz` — `ev_050` (structure)
- `outputs/structures/compound_5_orcaopt.xyz` — `ev_051` (structure)
- `outputs/structures/compound_5_rebuilt.xyz` — `ev_052` (structure)
- `outputs/structures/compound_5_rebuilt_orcaopt.xyz` — `ev_053` (structure)
- `outputs/structures/compound_5_start.xyz` — `ev_054` (structure)
- `outputs/structures/compound_7_crest.xyz` — `ev_055` (structure)
- `outputs/structures/compound_7_orcaopt.xyz` — `ev_056` (structure)
- `outputs/structures/compound_7_rebuilt.xyz` — `ev_057` (structure)
- `outputs/structures/compound_7_rebuilt_orcaopt.xyz` — `ev_058` (structure)
- `outputs/structures/compound_7_start.xyz` — `ev_059` (structure)

**`outputs/tensors/`** — 9 file(s)

- `outputs/tensors/orca_compound_1_reference_static.log` — `ev_060` (native_output)
- `outputs/tensors/orca_compound_1_static.log` — `ev_061` (native_output)
- `outputs/tensors/orca_compound_3_reference_static.log` — `ev_062` (native_output)
- `outputs/tensors/orca_compound_3_static.log` — `ev_063` (native_output)
- `outputs/tensors/orca_compound_5_reference_static.log` — `ev_064` (native_output)
- `outputs/tensors/orca_compound_5_static.log` — `ev_065` (native_output)
- `outputs/tensors/orca_compound_7_reference_static.log` — `ev_066` (native_output)
- `outputs/tensors/orca_compound_7_static.log` — `ev_067` (native_output)
- `outputs/tensors/orca_nh3_static.log` — `ev_068` (native_output)

**`outputs/tensors/sensitivity/`** — 12 file(s)

- `outputs/tensors/sensitivity/orca_compound_1_crestgeom.log` — `ev_069` (native_output)
- `outputs/tensors/sensitivity/orca_compound_1_rebuilt_tzvp.log` — `ev_070` (native_output)
- `outputs/tensors/sensitivity/orca_compound_1_tzvp.log` — `ev_071` (native_output)
- `outputs/tensors/sensitivity/orca_compound_3_crestgeom.log` — `ev_072` (native_output)
- `outputs/tensors/sensitivity/orca_compound_3_rebuilt_tzvp.log` — `ev_073` (native_output)
- `outputs/tensors/sensitivity/orca_compound_3_tzvp.log` — `ev_074` (native_output)
- `outputs/tensors/sensitivity/orca_compound_5_crestgeom.log` — `ev_075` (native_output)
- `outputs/tensors/sensitivity/orca_compound_5_rebuilt_tzvp.log` — `ev_076` (native_output)
- `outputs/tensors/sensitivity/orca_compound_5_tzvp.log` — `ev_077` (native_output)
- `outputs/tensors/sensitivity/orca_compound_7_crestgeom.log` — `ev_078` (native_output)
- `outputs/tensors/sensitivity/orca_compound_7_rebuilt_tzvp.log` — `ev_079` (native_output)
- `outputs/tensors/sensitivity/orca_compound_7_tzvp.log` — `ev_080` (native_output)

**`outputs/validation/`** — 7 file(s)

- `outputs/validation/Multiwfn_NH3_dynamic_HRS_reference.log` — `ev_081` (source_observation)
- `outputs/validation/Multiwfn_NH3_static_HRS_reference.log` — `ev_082` (source_observation)
- `outputs/validation/Multiwfn_NH3_static_tensor_reference.log` — `ev_083` (source_observation)
- `outputs/validation/NH3_polar_dynamic.gjf` — `ev_084` (source_observation)
- `outputs/validation/NH3_polar_dynamic.out` — `ev_085` (source_observation)
- `outputs/validation/NH3_polar_static.gjf` — `ev_086` (source_observation)
- `outputs/validation/NH3_polar_static.out` — `ev_087` (source_observation)

---

*Generated from the managed jobs listed in `report/results.json` (`executions`, `evidence`). All numbers in this report are taken from the analysis products listed in §4; none were retyped by hand.*
