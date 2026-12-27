# Static nonlinear optical response and tensor character of four supplied helicenes

## 1. Direct answer

For the four supplied molecules (compound_1 C30H18, compound_3 C36H20, compound_5 C48H24, compound_7 C52H24), computed as **gas-phase neutral singlets in the static limit (ω = 0)** with a uniform pipeline (B3LYP/6-31G(d) optimized geometries + analytic CPHF static hyperpolarizability tensors), the isotropically averaged HRS response is:

| compound | formula | rings (fused-chain / branch) | β_HRS (10⁻³⁰ esu) | DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩ | ρ = ‖β(J=3)‖/‖β(J=1)‖ | ‖β(J=1)‖ (au) | ‖β(J=3)‖ (au) | μ (D) |
|---|---|---|---|---|---|---|---|---|
| compound_1 | C30H18 | 7 / 0 (linear) | **5.89** | 3.98 | 1.09 | 1179 | 1282 | 1.62 |
| compound_3 | C36H20 | 9 / 4 | **1.04** | 4.25 | 1.00 | 214 | 215 | 1.11 |
| compound_5 | C48H24 | 13 / 5 | **0.64** | 6.11 | 0.60 | 145 | 88 | 0.61 |
| compound_7 | C52H24 | 15 / 11 | **0.34** | 3.08 | 1.48 | 59 | 88 | 0.78 |

**Structure–response relationship established within this four-member family:** the static HRS response tracks molecular *architecture*, not size. The single linearly annulated, elongated (16.6 × 9.5 × 2.6 Å), strongly dipolar member — compound_1, a [7]helicene-type 7-ring chain — carries by far the largest response (5.89 × 10⁻³⁰ esu). The compact, heavily branched (peri-fused) annulations compound_5 and compound_7 quench the response to 0.64 and 0.34 × 10⁻³⁰ esu despite having the *most* rings and the *largest* polarizabilities (578 and 676 bohr³ vs 530 bohr³ for compound_1). Isotropic polarizability is anti-correlated with β_HRS across the four members, so π-system size alone does not drive β. The coarse ordering β_HRS(1) > β_HRS(3) > β_HRS(5) > β_HRS(7), spanning a factor 17.5, is resolved; fine ordering between the three smaller members and any unique structural attribution are not (see §5).

**Tensor character:** all four responses are mixed dipolar/octupolar. ρ = ‖β(J=3)‖/‖β(J=1)‖ is 1.09, 1.00, 0.60, 1.48 for compounds 1, 3, 5, 7; DR lies in 3.1–6.1, between the pure limits DR = 5 (1D dipolar-only tensor) and DR = 1.5 (T_d octupolar-only tensor). The J=1/J=3 norms are exact rotation/inversion invariants of the computed tensors (verified to 10⁻¹⁵), so the ρ values are unambiguous. Tensor-amplitude balance (ρ) must be distinguished from the *differently weighted* contributions of J=1 and J=3 to the HRS intensity ⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩: compound_7 has the smallest β_HRS yet an octupolar norm equal to compound_5's (87.7 vs 87.8 au) and the largest ρ, while compound_1's β_HRS is 5.7× compound_3's although their ρ are nearly equal.

## 2. Methods, software, and parameters

| stage | software / layer | settings |
|---|---|---|
| 3D structure generation | RDKit 2025.09.5 + Open Babel (managed `submit_analysis_program`, runtime `quantum`) | mapped SMILES with only atom-map numbers stripped; `Chem.AddHs`; 2D coords; OBBuilder deterministic 3D; MMFF94 (SD 2000, CG 500). H inventories validated against task formulas (C30H18, C36H20, C48H24, C52H24) *before* 3D generation |
| geometry optimization | Gaussian 16 Rev C.01 (native `submit_native_job`) | `#p B3LYP/6-31G(d) Opt Int=UltraFine`, charge 0, multiplicity 1, gas phase, 8–12 cores |
| static response | Gaussian 16 Rev C.01 (native) | `#p B3LYP/6-31G(d) Polar Int=UltraFine` at the optimized geometries (static, analytic CPHF third derivatives), 16 cores, 30 GB |
| HRS / tensor analysis | managed Python (numpy), `code/hrs_analysis.py` | full Kleinman symmetrization; isotropic SO(3) average by Euler-angle quadrature (40×72×72) cross-validated by 2×10⁵-sample random-quaternion Monte Carlo; unit conversion 1 au β = 8.6393×10⁻³³ esu = 0.86393×10⁻³⁰ esu |
| structure–response & invariance | `code/structure_response.py` | ring-fusion topology, inertia extents, terminal-ring centroid distance, pitch projection; 50-random-rotation and inversion invariance checks |
| geometry sensitivity | `code/geometry_sensitivity.py` + two extra Gaussian Polar jobs | same Polar method at the *unoptimized* MMFF geometries of compound_1 and compound_5 |

**Convention and units (stated explicitly):**
- Tensor: β_abc = ∂²μ_a/∂F_b∂F_c, static (ω=0), Gaussian16 analytic CPHF. Gaussian prints the 10 independent components (xxx, xxy, xyy, yyy, xxz, xyz, yyz, xzz, yzz, zzz; it labels xyy→"yxy", xyz→"yxz", xzz→"zxz", yzz→"zyz") in atomic units, as **plain tensor elements without the 1/n! factor** — no derivative-convention rescaling is therefore needed.
- The static limit justifies full Kleinman permutation symmetrization of the tensor before averaging.
- Observable: β_HRS(0;0,0) = √(⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩) with an isotropic orientational average over SO(3); Z is the laboratory propagation axis and X a transverse polarization axis. β_total or a single Cartesian component would be a different observable and is not reported as such.
- Units: β in au × 0.86393 → 10⁻³⁰ esu (statvolt⁻¹ cm⁴).
- DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩ (denominators are non-vanishing for all four members).
- J=1/J=3: irreducible decomposition of the fully symmetric rank-3 tensor; B⁽¹⁾ᵢⱼₖ = (δᵢⱼVₖ + δᵢₖVⱼ + δⱼₖVᵢ)/5 with V = contraction of β; B⁽³⁾ = β − B⁽¹⁾; norms are Frobenius norms.
- All reported quantities are invariant under the P/M enantiomer choice (verified by explicit inversion of the tensor frame).

## 3. Action sequence and key intermediate results

1. **Embedding.** Direct RDKit ETKDG embedding of the map-stripped SMILES **failed** for compounds 1 and 3 under all tested seeds/parameter variants (standard, random-coords, multi-conformer, KDG, box-size, chirality-off; see `outputs/execution_jobs/job_d498d0d238be4197b62a8bda4ec597ac/outputs/diag_embed2.json`). Diagnostics also showed that stripping the bracketed `[H]` branches loses hydrogens (C36H19, C52H21) — map-strip-only cleaning preserves the correct inventories. The adopted pipeline (RDKit parse → AddHs → OBBuilder → MMFF94) produced validated structures for all four (48, 56, 72, 76 atoms).
2. **Optimization.** All four B3LYP/6-31G(d) optimizations converged ("Optimization completed — Stationary point found", Normal termination): E = −1153.8471475 (1), −1383.8000661 (3), −1843.6862634 (5), −1996.1605978 au (7). Compound_1: Max Force 4.6×10⁻⁵ (< 4.5×10⁻⁴), RMSD 5.1×10⁻⁹, RMSF 9.2×10⁻⁶.
3. **Response.** All four static `Polar` jobs terminated normally with the complete 10-component β tensors (au). Example, compound_1 (au): xxx=607.9, xxy=−2644.8, xyy=473.4, yyy=−406.7, xxz=508.2, xyz=98.1, yyz=79.7, xzz=68.0, yzz=1.7, zzz=−8.6.
4. **HRS analysis.** Quadrature and Monte-Carlo averages agree within 1% for every compound (e.g. compound_1: ⟨β_ZZZ²⟩ 371712 vs 368010 au²). The pipeline reproduces the exact reference limits DR = 5 (1D tensor) and DR = 1.5 (β_xyz, T_d tensor). Final values in the table above (`outputs/beta_hrs_summary.json`).
5. **Structure–response.** Ring-fusion topology: compound_1 = 7-ring linear chain, 0 branch rings; compound_3 = 9 rings, 4 branch rings; compound_5 = 13 rings, 5 branch rings; compound_7 = 15 rings, 11 branch rings. Inertia extents (Å): 16.6×9.5×2.6 (1), 13.4×10.1×5.1 (3), 11.6×13.3×6.8 (5), 13.5×11.5×6.6 (7). Isotropic polarizabilities (bohr³): 530.4, 407.3, 578.0, 675.6 — monotone in size, anti-correlated with β_HRS.
6. **Sensitivity.** β_HRS at the unoptimized MMFF geometries: compound_1 1.11 (−81% vs optimized), compound_5 1.61 (+154%); DR and ρ also shift substantially (ρ: 0.61 vs 1.09 for compound_1; 0.98 vs 0.60 for compound_5).

## 4. Evidence and output files

- `report/results.json` — structured, evidence-linked record (methods, models, executions, measurements, findings, conclusion).
- `outputs/beta_hrs_summary.json` — β tensors, β_HRS, DR, J norms, ρ, conventions (`sha256` in results.json).
- `outputs/structure_response.json`, `outputs/structure_response.csv`, `outputs/structure_summary.json` — descriptors, ratios, invariance checks, topology.
- `outputs/geometry_sensitivity.json` — raw-vs-optimized geometry sensitivity.
- `outputs/compound_{1,3,5,7}_embedded.xyz`, `outputs/compound_{1,3,5,7}_b3lyp_opt.xyz` — starting and optimized geometries.
- `outputs/embed_manifest.json` — embedding provenance (seeds, force fields, atom ordering, H-count validation).
- `outputs/polar_logs/*_beta_section.txt` — extracted Gaussian β tensor sections (staged analysis inputs).
- Full native logs: `outputs/execution_jobs/job_1b91ca7e6f7c4fe2be41c09753011623` (opt c1), `job_d9698e3b8cfa4d409020252d2809d51f` (opt c3), `job_ab9894dbb44044c6ab6abe51bbdf53ff` (opt c5), `job_ac08f321bd37406ea4910deb49c4a1b2` (opt c7), `job_a3b8095455b14f3eacffa9435a6b4a3d` / `job_f23961df6e4d49d8875298675d7a397a` / `job_13537f5ef415461da4f938be166874d4` / `job_2d53a9cd8a8a4113b2fe456a50e41b45` (Polar c1/c3/c5/c7), `job_85ded49149e34304a7e3252dbea73014` / `job_127c4bfa300d46808da056f135671bf1` (sensitivity Polar).
- Analysis code: `code/hrs_analysis.py`, `code/structure_response.py`, `code/geometry_sensitivity.py`, `code/embed_helicenes_v6.py`.

## 5. Interpretation, sensitivity, and limits

**Which comparisons the evidence resolves.** The 17.5-fold overall span and the 5.7-fold separation of compound_1 from compound_3 are far larger than the <1% numerical averaging error and the demonstrated geometry sensitivity, so the *coarse* ordering and the special position of the linear helicene are supported. The adjacent gaps among compound_3, compound_5 and compound_7 (factors 1.64 and 1.89) are smaller than the demonstrated geometry-preparation sensitivity (−81% to +154% between MMFF and optimized geometries for two tested members), so the *fine* ordering of the three smaller members is not resolved at this evidence level.

**Attribution is association, not unique causation.** The four members differ simultaneously in ring count, branching, dipole moment (0.61–1.62 D), shape anisotropy and effective symmetry; with n = 4 and no structural intervention (torsion grids and new derivatives are outside scope) these descriptors cannot be disentangled. The dipolar J=1 norm tracks both the dipole and the annulation topology (J1/μ varies 76–728 across the family), so "dipolar character" alone does not explain the ordering either. The physically motivated reading — that linear annulation keeps the large longitudinal β components symmetry-allowed and mutually aligned, while compact peri-fused branching enforces approximate centrosymmetry that cancels them — is consistent with all computed evidence (β tensor patterns, polarizability anti-correlation, DR/ρ values) but is not uniquely isolated by it.

**Uncertainty status.** All measurement records carry `not_calibrated` uncertainty: a single method (B3LYP/6-31G(d)) and basis were used, with no diffuse-function or correlation-level benchmark, and the geometry sensitivity comparison (two members, one alternative geometry preparation) is a demonstrated sensitivity, not a calibrated error bound or confidence interval. Stationary-point character is established by gradient convergence only (no frequency verification). Reported β_HRS values are for the static limit; response at 4556 nm or any finite frequency is a different (out-of-scope) quantity. Enantiomer choice is immaterial for every reported observable.

## 6. Assumptions

- The mapped SMILES define complete molecular graphs; stripping only atom-map numbers preserves identity (map numbers identify graph atoms, and coordinates are freshly generated, so no coordinate-to-map table is required).
- One P/M enantiomer per compound is retained; all reported observables are enantiomer-invariant (verified numerically).
- B3LYP/6-31G(d) with the default Opt convergence is adequate for *comparable* geometries and responses across the family; this is a comparability choice, not a claim of absolute accuracy.
- The isotropic orientational average implements the HRS observable as defined in `data/problem_facts.json` for the static (Kleinman-symmetric) limit.

## 7. Resource accounting

30 managed jobs (embeddings, diagnostics, 4 optimizations, 6 Polar jobs, 5 analyses, plus failed attempts); summed wall time ≈ 45,337 s (with concurrency), ≈ 86.05 CPU core-hours, peak single-job memory ≈ 2.0 GB within the 48-core / 200 GB task envelope.
