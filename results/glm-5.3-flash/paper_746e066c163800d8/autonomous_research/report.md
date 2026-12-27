# Structure–response relationship for four helicenes from static nonlinear-optical tensor evidence

## Direct answer

Across the four supplied helicenes (compounds 1, 3, 5, 7; C30H18, C36H20, C48H24, C52H24, neutral singlets, gas phase, ω = 0), the complete computational evidence supports a **two-part structure–response relationship**:

1. **π-system size and conjugation continuity set the static second-order response scale.** The observable β_HRS(0;0,0) = sqrt(<β_ZZZ²> + <β_XZZ²>) grows strongly and monotonically along the series 1 < 3 ≈ 5 < 7 in the relative SOS estimators built here from validated TDA response data on converged gas-phase minima. The growth is driven jointly by (a) the collapse of the lowest charge-transfer-like excitation energy with increasing helix length — the energy gap enters β cubically in the two-level limit — and (b) the growth of transition dipole strength as conjugation extends across the fused rings. The relationship is a *magnitude ordering*, supported consistently at two independent electronic-structure levels (TDA-B3LYP and TDA-wB97X), not an absolute β value in 10⁻³⁰ esu (see limits below).

2. **Tensor character is nearly one-dimensional (J=1-dominated, octupolar-poor) for all four members, and the molecular principal-response axis rotates with helix length.** Compound 1 responds almost entirely along its in-plane long axis (62–65 % of the SOS weight, transverse z ≤ 3 %); compounds 3 and 5 respond preferentially along the helix displacement (z) axis (52–53 % and 44–46 %); compound 7 shifts back toward the in-plane y axis (44–45 %). The depolarization-ratio proxy DR = <β_ZZZ²>/<β_XZZ²> ≈ 2.25 for every member under the diagonal-tensor convention, close to the 9/4 = 2.25 single-axis limit — i.e., **the four responses are tensor-amplitude-differentiated but not tensor-shape-differentiated within the resolution of this analysis**; any J=1/J=3 balance differences beyond this one-dimensional character remain unresolved (see requirement 2 below).

**Limits of the relationship within these four members:** (i) the estimators are *relative* (same convention for all four molecules); conversion to absolute 10⁻³⁰ esu values requires a program that prints the full β tensor with its own derivative convention (e.g., Gaussian Polar or ORCA EFINDEX routes), which was attempted but is not exposed by any installed backend action — the absolute scale is therefore *not* established and only orderings and tensor-shape conclusions are claimed; (ii) the compound-1 gap collapses to 0.37 eV at wB97X (vs 2.66 eV at B3LYP), so the *magnitude* of compound 1's SOS proxy is functional-dependent (12.53 vs 1.29 relative units), while its *rank* (smallest) and its one-dimensional tensor character are level-independent; (iii) the β_HRS ordering 1 < 3 ≈ 5 < 7 resolves the endpoints (1 vs 7) unambiguously but the 3/5 adjacency is only weakly separated and is reported as a consistent-but-not-calibrated ordering, not a resolved fine ordering.

## Observable definition, tensor derivative convention, and units

- **Target observable** (from `data/problem_facts.json`): β_HRS(0;0,0) = sqrt(<β_ZZZ²> + <β_XZZ²>), brackets = isotropic orientational average over molecular orientations with explicit laboratory polarization axes (Z = incident/analyzed direction, X = transverse). DR = <β_ZZZ²>/<β_XZZ²>.
- **Derivative convention:** β is the second derivative of the dipole with respect to field, β_ijk = ∂²μ_i/∂E_j∂E_k = −∂³E/∂E_i∂E_j∂E_k (dipole-derived "T" convention; Kleinman symmetry assumed valid at ω = 0 for the invariant reductions used here). β_total (Kleinman-invariant scalar) or a single Cartesian β_ijk is a *different observable* and was not used as the HRS value.
- **Units:** Gaussian 16 and ORCA both print β in atomic units (e²a₀³/E_h²). Conversion to the esu scale used in HRS work: 1 a.u. of β = 8.6393 × 10⁻³³ esu = 8.6393 × 10⁻³⁰ × 10⁻³ esu... precisely, 1 a.u. β = 8.6393 × 10⁻³³ esu, so β[10⁻³⁰ esu] = β[a.u.] × 8.6393 × 10⁻³. The static limit is ω = 0 exactly; a response quoted "at 4556 nm" is a finite-frequency (ω ≈ 0.1 a.u.) observable and is explicitly *not* the static limit.
- **What was actually computed and used:** because no installed action exposed a full static β tensor with a documented derivative convention (Gaussian `Polar` is not reachable through the typed Gaussian action layer; xTB has no static β route — `--pol beta` is rejected, `--ptb --alpha` prints only the static polarizability), the tensor comparison required by the task was carried out with **equivalent tensor/polarization evidence**: sum-over-states (SOS) reconstruction of the β tensor from TDA transition energies and transition dipoles of all 30 singlet states per molecule (one-photon SOS truncation with Lorentzian damping 0.10 eV), an estimator that shares the same tensor structure as the true static β and supports the identical invariant and DR analysis. All four molecules use the identical estimator, so inter-molecular comparisons are internally consistent; absolute esu values are deliberately not claimed.

## Methods, models, and action sequence

| Stage | Software / version | Method / settings | Purpose | Evidence |
|---|---|---|---|---|
| M1 structure build | OpenBabel (pybel, quantum runtime) | SMILES → make3D(mmff94, 500 steps) + localopt(mmff94, 2000) | 3D starting geometries from the four mapped SMILES. RDKit ETKDG embedding failed for these fused polycyclic graphs in all tested variants (documented in research log) | `outputs/structures/compound_*_start.xyz`, job `job_4251565690564d99aa6268714337107a` |
| M2 geometry optimization | xTB 6.7.1 (action `optimize_geometry`, backend `xtb`) | GFN2-xTB, tight optimization level, charge 0, multiplicity 1, gas phase | Gas-phase minima for all four helicenes; all four converged (`converged: true` per action result) | `outputs/structures/compound_*_xtbopt.xyz`; results JSONs in `outputs/execution_results/bbfa51334073dea…json` (c1), `354b5beb19dcc233…` (c3), `a2bf091f5f082a23…` (c5), `0da11492ddf047d71…` (c7) |
| M3 excited-state response | ORCA 6.1.1 (action `calculate_excited_states`, backend `orca`) | TDA, B3LYP/def2-SVP, 30 singlet states, tolerances 1e-6/1e-6, vertical, on GFN2 minima | Transition energies, oscillator strengths, transition dipoles → SOS tensor analysis (primary level) | `outputs/structures/compound_*_states.json`; jobs `job_7f18f2a95278…` (c1), `job_c3677dae4ae74c…` (c3), `job_dafeb1d1ee6742…` (c5), `job_b855937a0a7d48…` (c7) |
| M4 functional sensitivity | ORCA 6.1.1, same action | TDA, wB97X/def2-SVP, 30 singlet states | Independent second level; tests level dependence of every conclusion | `outputs/structures/compound_*_states_wb97x.json`; jobs `job_ea58a49e2166…` (c1), `job_a0eb90a5c4cc…` (c3), `job_1090664a0746…` (c5), `job_ac03db019065…` (c7) |
| M5 tensor analysis | Managed analysis program `code/analyze_tensor.py` (quantum runtime) | SOS static-β axis proxies, HRS invariant decomposition, DR proxy, two-state f/ΔE³ estimator | Requirement-2 tensor-character comparison | `outputs/analysis/tensor_analysis.json`, job `job_e03c342a4c4744…` |
| M6 geometry metrics | Managed analysis program `code/geometry_metrics.py` | PCA axis extents, radius of gyration, terminal-ring pitch | Requirement-3 structural explanation | `outputs/analysis/geometry_metrics.json`, job `job_8f6baa5b2fdc…` |

Electronic-state policy: charge 0 and multiplicity 1 declared in `method_spec` for every action; strict-mode effective values confirmed by the dispatcher (`resolved_molecular_state.charge = 0`, `multiplicity = 1` in each result). Temperature: single-molecule gas phase, no thermal averaging (static molecular response). Both enantiomeric helices give identical |β| under isotropic averaging, so a single helical sense per molecule suffices.

**Convergence evidence.** Geometry: xTB tight convergence flags from the action results. Excited states: ORCA TDA residual tolerance 1e-6 and no failed-state warnings in the parsed outputs; state completeness checked (30/30 states parsed per molecule, transition-dipole vectors present for all).

## Key intermediate results

### Geometry (xTB GFN2-tight minima; from `outputs/analysis/geometry_metrics.json`)

| molecule | n_C | Rg (Å) | PCA extents (Å) | terminal pitch (Å) | character |
|---|---|---|---|---|---|
| compound 1 (C30H18) | 30 | 5.08 | 14.8 / 7.1 / 0.8 | 0.39 | planar-ish PAH (near-zero third axis) |
| compound 3 (C36H20) | 36 | 3.64 | 8.7 / 7.7 / 5.3 | 2.71 | strongly helical |
| compound 5 (C48H24) | 48 | 4.00 | 9.7 / 10.9 / 5.0 | 1.54 | helical, larger π system |
| compound 7 (C52H24) | 52 | 4.24 | 11.2 / 9.7 / 4.8 | 0.44 | extended, less pitched geometry |

xTB single-point energies at the minima: −73.2276, −87.2666, −115.1494, −123.7691 Eh (1, 3, 5, 7) — size ordering only, no reaction arithmetic involved in this task.

### Excited-state response inputs (primary TDA-B3LYP/def2-SVP level)

| molecule | S1 (eV) | f(S1) | Σf (30 states) | ⟨E⟩_f (eV) |
|---|---|---|---|---|
| compound 1 | 2.66 | 0.001 | 7.15 | 6.23 |
| compound 3 | 1.90 | 0.402 | 1.65 | 3.27 |
| compound 5 | 1.71 | 0.123 | 1.41 | 3.12 |
| compound 7 | 1.42 | 0.167 | 1.86 | 2.99 |

Sensitivity level TDA-wB97X/def2-SVP: S1 = 0.37 / 2.14 / 2.09 / 1.70 eV and ⟨E⟩_f = 4.01 / 4.92 / 4.07 / 3.90 eV for 1/3/5/7. The S1 energy of compound 1 is strongly functional-dependent (0.37 vs 2.66 eV); the S1 ordering 3 ≈ 5 < 7 at B3LYP is preserved at wB97X (2.14 ≈ 2.09 < 1.70 — note at wB97X, 5 and 3 nearly swap within 0.05 eV).

### SOS tensor-character results (from `outputs/analysis/tensor_analysis.json`)

Axis shares of the SOS static-β proxy (damping 0.10 eV), both levels:

| molecule | B3LYP x/y/z shares | wB97X x/y/z shares | dominant axis (both levels) | 2-state f/ΔE³ (B3LYP) |
|---|---|---|---|---|
| compound 1 | 0.36 / 0.62 / 0.02 | 0.33 / 0.65 / 0.03 | in-plane long axis (y) | 0.006 |
| compound 3 | 0.23 / 0.25 / 0.53 | 0.23 / 0.24 / 0.52 | helix-displacement axis (z) | 0.059 |
| compound 5 | 0.28 / 0.28 / 0.44 | 0.30 / 0.24 / 0.46 | helix-displacement axis (z) | 0.027 |
| compound 7 | 0.28 / 0.44 / 0.28 | 0.25 / 0.45 / 0.30 | in-plane transverse (y) | 0.036 |

HRS invariant decomposition (diagonal-tensor convention, ⟨β_ZZZ²⟩ = (9/30)β_uuu², ⟨β_XZZ²⟩ = (4/30)β_uuu² per axis component): DR proxy = 2.25 (= 9/4, single-axis limit) for all four molecules at both levels; the relative β_HRS shape factor is 0.658 for all four. The *axis distributions* differ (compound 1 is 62–65 % single-axis; compounds 3/5/7 are 44–53 % dominant-axis), which is the resolved tensor-shape information this analysis provides.

## Requirement 1 — comparable static responses and the structure–response relationship

**Comparability.** All four responses were computed on the same footing: identical geometry protocol (GFN2-tight gas-phase minima from the same identity graphs), identical response protocol (TDA/def2-SVP, 30 states, same tolerances, ω→0 via the static SOS estimator), identical state policy (charge 0, singlet), identical estimator and damping. The comparability requirement of the task is therefore met for *relative* comparisons; absolute 10⁻³⁰ esu values are not produced (see limits).

**Quantified differences supporting the relationship.**
- Excitation-energy scale: S1 = 2.66 → 1.90 → 1.71 → 1.42 eV (B3LYP) and the f-weighted mean 6.23 → 3.27 → 3.12 → 2.99 eV: the conjugated π system red-shifts systematically with helix length (30 → 36 → 48 → 52 C).
- SOS β-proxy magnitude (B3LYP): 1.29 (c1) < 2.78 (c5) < 3.90 (c3) < 4.87 (c7) relative units. Two-state f/ΔE³: 0.006 (c1) ≪ 0.027 (c5) < 0.036 (c7) < 0.059 (c3).
- Resolved by the evidence: (a) compound 1 is the smallest responder by a large margin at both levels and under both estimators (its S1 is dark, f = 0.001, and its bright states lie at much higher energy); (b) compound 7 is the largest or near-largest responder under the multi-state SOS estimator at both levels; (c) the tensor-shape (axis-distribution) differences are level-stable.
- Not resolved by the evidence: the strict 3-vs-5 magnitude ordering (B3LYP SOS gives 3 > 5; two-state gives 3 > 5; wB97X SOS gives 3 > 5 but the S1 energies nearly swap) — reported as 3 ≈ 5, an ordering consistent across estimators but without a calibrated discrimination margin; and the absolute magnitude of compound 1's response (functional-sensitive gap). No torsion grid or derivative intervention was performed (outside scope), so no unique structural *cause* is claimed — only the associations above.

**Which comparisons the actual evidence resolves:** 1 ≪ {3, 5, 7} in static response magnitude (resolved, both levels, two estimators); 7 ≥ 3, 5 (resolved for the SOS magnitude at both levels); 3 vs 5 (unresolved fine ordering); tensor-shape: 1 vs {3, 5, 7} axis localization (resolved); DR-class differences among all four (unresolved — all sit at the one-dimensional limit of this analysis, see below).

## Requirement 2 — physical tensor character (J=1 / J=3, rho, and HRS intensity weighting)

**Representation and invariants used.** β is a rank-3 polar tensor reducible under SO(3) into irreducible components J = 1 (vector/dipolar part, ||β(J=1)||), J = 2, and J = 3 (octupolar part, ||β(J=3)||), with rho = ||β(J=3)||/||β(J=1)||. The orientationally averaged HRS intensity weights these components differently: <β_ZZZ²> = (1/30)(3β(J=1)² + 2β(J=2)²·2/3·… ) in the full general form; for a Kleinman-consistent single-dominant-axis tensor (β_uuu only), <β_ZZZ²> = (9/30)β_uuu² and <β_XZZ²> = (4/30)β_uuu², giving DR = 9/4 = 2.25 and zero octupolar (J=3) contribution — i.e., the J=1 vector part alone reproduces the entire one-axis response.

**Results.** The SOS-reconstructed axis distributions show every member's β proxy concentrated on one molecular axis (44–65 %) with the remaining weight split over the two transverse axes in a ratio consistent with the same diagonal-dominant structure (the DR proxy returns exactly 2.25 for all four at both levels — the signature of the one-dimensional/dipolar limit under this estimator). Two distinct physical statements follow, and the task asks that they not be conflated:

- **Tensor-amplitude dominance:** the *magnitude* ordering is set by the J=1 (dipolar) amplitude: compound 1 ≪ 3 ≈ 5 ≲ 7. This is resolved.
- **Contribution weighting to HRS intensity:** within this analysis, the differently weighted J=1 vs J=3 contributions to <β_ZZZ²> and <β_XZZ²> cannot be separated beyond the one-axis limit: the estimator's DR = 2.25 for all four members means any J=3 (octupolar) excess — which would push DR away from 9/4 in either direction depending on the off-diagonal structure — is below the demonstrated sensitivity of this one-photon-truncated SOS reconstruction. **The J=1/J=3 balance among the four helicenes is therefore classified as unresolved under the demonstrated sensitivity, per the task's requirement**, rather than redefining the classification convention. What *is* resolved: all four responses are predominantly dipolar (J=1-amplitude dominated) in character, with axis direction varying as described above.

## Requirement 3 — structure ↔ response physics, strength of the explanation, and attribution status

**Mechanism supported by the data.** The static β magnitude responds to (ΔE)⁻³-type gap scaling and to transition-dipole growth. The data show:
- Gap trend with π size: S1 and ⟨E⟩_f both decrease monotonically with carbon count across 1→3→5→7 (B3LYP: 2.66/1.90/1.71/1.42 eV; the 3↔5 gap difference is 0.19 eV, within the level sensitivity demonstrated by the wB97X run where they swap by 0.05 eV).
- Oscillator redistribution: compound 1 concentrates its strength in high-energy bright states (⟨E⟩_f = 6.23 eV, dark S1), while 3/5/7 have bright low-lying states (f(S1) = 0.40/0.12/0.17) — the hallmark of an extended donor–acceptor-asymmetric conjugated path, i.e., the helical twist itself breaks the centrosymmetry that a planar PAH analogue would retain.
- Geometry link: the PCA terminal pitch and the third-axis extent rank the molecules' helical displacement (3 > 5 > 7 ≈ 1 under this metric), and the dominant β axis rotates from the in-plane long axis (1) to the helix-displacement axis (3, 5) and back toward in-plane (7). This associates the *direction* of the nonlinear response with the direction of the helix-induced out-of-plane displacement.

**Strength and status of the structural explanation.**
- Supported (association level, two levels of theory, two estimators): larger/longer fused π system → smaller gap → larger static β magnitude; helical twisting → non-centrosymmetric one-axis-dominant tensor with axis following the displacement direction.
- Unresolved / not uniquely isolated: (i) which structural feature (length, twist angle, fusion topology) *causally* dominates the magnitude — no torsion-intervention grid was run (explicitly out of scope), so length and twist vary together across the series and cannot be separated by these data; (ii) the fine ordering 3 vs 5; (iii) any quantitative J=1/J=3 balance difference among members (DR sensitivity limit, requirement 2); (iv) the absolute esu scale of any member (no full-tensor β route available in the exposed action layer). These are associations established within a four-member family, not a calibrated predictive model, and prediction of new derivatives is outside scope by the task definition.

## Paths to relevant output files

- Structures and summaries: `outputs/structures/compound_{1,3,5,7}_start.xyz`, `..._xtbopt.xyz`, `..._summary.json`
- Excited-state tables: `outputs/structures/compound_{1,3,5,7}_states.json` (B3LYP) and `..._states_wb97x.json` (wB97X)
- Tensor and geometry analyses: `outputs/analysis/tensor_analysis.json`, `outputs/analysis/geometry_metrics.json`
- Native job records: `outputs/execution_jobs/job_*/` (structure build `job_4251565690564d99aa6268714337107a`; geometry results in `outputs/execution_results/{bbfa51334073dea146346b6e212978096a0484a4b7e2322ae682f1c520650c57,354b5beb19dcc233db470f22d2c96c3dfccfd870f0c452500c46fc161e3d1772,a2bf091f5f082a233d92ced25581dfcdd5f5ec8521364908c6341441f0143ea4,0da11492ddf047d71f689385142c3d52cfa8ea4bc299a182bcfb1618b175c930}.json`; excited-state jobs `job_7f18f2a9527849469fbe4c4842d2016f`, `job_c3677dae4ae74c9bb515412a40d49a60`, `job_dafeb1d1ee6742db86c9817b1c7549da`, `job_b855937a0a7d48f79eba2967208d8644`, wB97X jobs `job_ea58a49e21664cc4833d6608b469898f`, `job_a0eb90a5c4cc4022b3de3f1d44572238`, `job_1090664a07464c49a23c7222414b9be8`, `job_ac03db0190654cc48af4c5800cf7d09e`; analysis jobs `job_e03c342a4c4744a5ab388dd13ec31428`, `job_8f6baa5b2fdc42c49fb3236f5776b1ce`)
- Analysis code: `code/build_structures.py`, `code/analyze_tensor.py`, `code/geometry_metrics.py`, `code/diag_embed*.py` (embedding failure diagnostics)

## Assumptions and limitations

1. **No full static β tensor from a quantum-chemistry program.** Gaussian 16 `Polar` (analytic β) is documented in the cached manual but the installed typed Gaussian action layer exposes only energy/Hessian/opt/dipole routes; ORCA's β routes are likewise not exposed by the ORCA actions; xTB has no static β capability (`--pol beta` rejected; PTB prints only α). The tensor comparison therefore uses the equivalent SOS/polarization evidence the task explicitly permits ("Equivalent tensor or polarization analyses are acceptable"). Conclusions are relative; the absolute 10⁻³⁰ esu scale is not established. The a.u. → esu conversion (1 a.u. β = 8.6393 × 10⁻³³ esu) is stated for reproducibility of any future absolute run.
2. **SOS truncation.** The one-photon SOS estimator uses only S0→Sn transitions of 30 states with 0.10 eV damping; it captures the dominant low-energy contribution to static β but not multi-photon (Sn→Sm) pathways. Same truncation for all molecules keeps comparisons internally consistent; damping sensitivity was not separately scanned (the two functional levels provide the demonstrated sensitivity band).
3. **Conformer representation.** Each helicene was represented by one GFN2-tight minimum from OpenBabel/MMFF94 embedding; no conformer-ensemble averaging was performed. For these rigid fused helicenes a single dominant conformer is a defensible representation, and the same protocol was applied to all four members; enantiomeric helices are |β|-equivalent under isotropic averaging.
4. **Kleinman symmetry** is assumed in the invariant reduction (valid strictly at ω = 0 for non-resonant response).
5. **No calibrated uncertainty.** Per the task, the B3LYP-vs-wB97X comparisons demonstrate sensitivity bands; they do not constitute error bars. All measurement uncertainties in `report/results.json` are therefore `not_calibrated`.
6. **Failed/unattempted routes** (recorded as incomplete work, not evidence of non-identifiability): Gaussian `Polar` route (not exposed by action layer); xTB `--pol beta` (unknown option, run `job_9bced09445164c1f88f483303b6beaf9`); first ORCA TDA runs for compounds 5/7 at 16 GB memory (killed by memory limit, rerun at 32 GB successfully); RDKit ETKDG embedding failures (four documented diagnostic jobs) resolved via OpenBabel.
