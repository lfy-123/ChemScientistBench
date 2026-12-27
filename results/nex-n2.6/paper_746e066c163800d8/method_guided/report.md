# Static hyperpolarizability and tensor character of four helicenes

**Paper:** `paper_746e066c163800d8` · **Mode:** paper reproduction (method-guided) · **Date:** 2026-12-08

## Research question

Establish the structure–response relationship for the four supplied helicenes — compound_1 (C30H18, 7 rings), compound_3 (C36H20, 9 rings), compound_5 (C48H24, 13 rings) and compound_7 (C52H24, 15 rings) — from the static (ω = 0) gas-phase neutral-singlet first hyperpolarizability, reported as

  β_HRS = √(⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩)  (isotropic orientational averaging, 10⁻³⁰ esu),

together with the irreducible J = 1 / J = 3 tensor character (ρ = ‖β(J=3)‖/‖β(J=1)‖) and the HRS depolarization ratio DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩.

## Answer (headline)

**The static response is not monotonic with framework extension.** At the primary level (B3LYP/def2-TZVP response on B3LYP-D3(BJ)/def2-SVP geometries):

| compound | rings | β_HRS (10⁻³⁰ esu) | ρ = √(B3²/B1²) | DR | J=3 intensity fraction |
|---|---|---|---|---|---|
| compound_1 | 7  | 0.880 | 0.85  | 4.87 | 0.23 |
| compound_3 | 9  | 1.092 | 7.68  | 1.57 | 0.96 |
| compound_5 | 13 | **1.272** | 1.15a | 3.78 | 0.36 |
| compound_7 | 15 | **0.552** | 8.54  | 1.56 | 0.97 |

a — ρ straddles 1 across levels (0.77–1.15): the dipolar/octupolar balance of compound_5 is **not resolved**.

* The ascending order **compound_7 < compound_1 < compound_3 < compound_5** holds at **all three stable levels** (B3LYP/def2-TZVP, B3LYP/def2-SVP, CAM-B3LYP/def2-TZVP); every adjacent pair is sign-resolved.
* β per ring falls monotonically (0.126 → 0.121 → 0.098 → 0.037 ×10⁻³⁰ esu/ring): the response grows sub-linearly with conjugation length and collapses for the largest member.
* Character: compound_1 is dipolar-amplitude-dominant (ρ < 1 at every level, DR ≈ 5); compound_3 and compound_7 are strongly octupolar (ρ ≫ 1, DR ≈ 1.56–1.57, essentially the pure-octupole limit of 1.5); compound_5 is borderline.
* Geometrically, the terminal-ring twist collapses from ≈27° (compounds 1/3) to ≈6° (compounds 5/7): framework extension changes the topology, not just the length.

## Methods

1. **Structure generation** — RDKit 2025.09.5 ETKDG failed to embed these fused helicenes; fixed by 2D-depiction + Gaussian z-perturbation + MMFF94 folding (compounds 1/3) and AddHs + seed-sweep embedding (compounds 5/7). Cross-checked with Open Babel gen3d (structures ~0.27 Eh higher, rejected). Single-conformer representation justified by CREST/GFN2: one conformer within 5 kcal/mol per compound; four independent starts converge to identical GFN2 energies.
2. **Geometry + frequencies** — ORCA 6.1.1, B3LYP-D3(BJ)/def2-SVP, TightSCF, RIJCOSX, opt (TolRMSG 3×10⁻⁵) + analytic Hessian. All four are true minima (0 imaginary frequencies). compound_5's combined job hit the 46080 MB memory cap during the Hessian; its converged geometry was retained and the minimum character confirmed by a standalone frequency job (180000 MB).
3. **Static response** — ORCA 6.1.1 analytic third derivatives (`%elprop Polar true / Hyperpol true`), ω = 0, TightSCF + RIJCOSX, 12 cores each:
   * **primary:** LibXC(B3LYP)/def2-TZVP (native B3LYP cannot supply the third derivative of B88 — all 12 first-attempt jobs exited 55);
   * sensitivity: LibXC(B3LYP)/def2-SVP, CAM-B3LYP/def2-TZVP, LibXC(B3LYP)/ma-def2-TZVP.
4. **Tensor analysis** — from the 27 raw Cartesian β_ijk: ‖β‖² with explicit multiplicities; v_i = Σ_j β_ijj; B1² = (3/5)|v|²; B3² = ‖β‖² − B1²; ρ = √(B3²/B1²); **exact** orientational averages ⟨β_ZZZ²⟩ = B1²/5 + 2B3²/35 and ⟨β_XZZ²⟩ = B1²/45 + 4B3²/105; β_HRS = √(⟨β_ZZZ²⟩+⟨β_XZZ²⟩) × 8.6393×10⁻³ (10⁻³⁰ esu per a.u.); DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩; 4×10⁶-rotation Monte Carlo cross-check; Kleinman-symmetry audit; ring-geometry descriptors from RDKit.

### Numerical validation

* Explicit 27-component ‖β‖² equals the multiplicity form for every entry.
* Monte Carlo averages match the exact relations within **0.15 %** (MC standard error 0.05–0.07 %); B1²/B3² recovered from the MC averages agree with the Cartesian construction.
* Kleinman asymmetry ≤ 3×10⁻⁶ a.u. for all stable entries (0.003–0.114 only for the diverged ma-def2-TZVP runs).
* DR values lie inside the theoretical bounds [1.5 (pure octupole), 9 (pure J=1)].
* An intermediate analysis (v1) used a 15-pairing 6th-rank delta formula — the moment formula of a random *unit vector*, not of a Haar rotation matrix — which produced wrong ⟨β_XZZ²⟩ (e.g. compound_3: 3170 vs the true 6210 a.u.²) and was discarded; the exact relations above are the convention-consistent implementation.

## Results at all levels

β_HRS (10⁻³⁰ esu):

| compound | B3LYP/def2-TZVP | B3LYP/def2-SVP | CAM-B3LYP/def2-TZVP | B3LYP/ma-def2-TZVP |
|---|---|---|---|---|
| compound_1 | 0.880 | 0.709 | 0.677 | 0.961 |
| compound_3 | 1.092 | 1.140 | 0.885 | diverged |
| compound_5 | 1.272 | 1.217 | 1.043 | diverged |
| compound_7 | 0.552 | 0.494 | 0.602 | diverged |

Irreducible decomposition (B1², B3² in a.u.²; primary level):

| compound | B1² | B3² | ‖β‖² | amplitude J3 fraction | intensity J3 fraction |
|---|---|---|---|---|---|
| compound_1 | 35 730 | 25 557 | 61 287 | 0.42 | 0.23 |
| compound_3 | 2 739 | 161 427 | 164 166 | 0.98 | 0.96 |
| compound_5 | 62 122 | 82 789 | 144 911 | 0.57 | 0.36 |
| compound_7 | 569 | 41 492 | 42 062 | 0.99 | 0.97 |

**Diffuse-basis instability.** ma-def2-TZVP diverges for the three small-gap members (HOMO–LUMO gaps 0.051–0.073 Eh): ‖β‖² = 2.7×10¹⁵ (c3), 1.0×10¹³ (c5), 3.3×10¹⁸ (c7) a.u.² with max |β_ijk| up to 1.6×10⁹ a.u. and Kleinman asymmetry up to 0.114, while the SCF energies match the stable runs to ~1.5 mEh. These entries are excluded; compound_1-ma is well behaved. The stable def2-TZVP/def2-SVP/CAM-B3LYP results agree in every ordering conclusion.

## Structure–response interpretation (and its limits)

* Extending the helix from 7 to 13 rings raises β_HRS by ~45 %, but the per-ring efficiency drops steadily — the response grows sub-linearly with conjugated length.
* The 15-ring compound_7 breaks the trend completely: the smallest total response of the family despite the smallest gap. Its response is almost purely octupolar (DR ≈ 1.56), i.e. the octupolar character increases with size, but the vectorial (dipolar) part that carries the HRS sum collapses.
* The two structural regimes (twisted short helices vs nearly parallel terminal rings) co-vary with size, so with only four supplied structures the geometric correlate is descriptive — **no unique causal attribution is claimed**, and no derivatives were generated.

**Resolved:** the β_HRS ordering (c7 < c1 < c3 < c5), the non-monotonicity, the dipolar character of compound_1, the octupolar character of compounds 3 and 7, the falling per-ring efficiency.
**Unresolved:** compound_5's dipolar/octupolar balance (ρ straddles 1); the quantitative ρ of the small-B1 systems (directionally robust, magnitude uncertain); the mechanism of the compound_7 collapse.

## Scope and limitations

Static (ω = 0) electronic response only — no finite-frequency dispersion (the route explicitly notes that a 4556 nm response would not be the static limit), no vibrational contribution, no environment or bulk effects. Single conformer per compound (gas-phase minima; no thermal averaging). Absolute β_HRS carries a 20–40 % level dependence; all comparative conclusions are stated only where they hold at every stable level. ORCA flagged small HOMO–LUMO gaps for compounds 3/5/7 — these are the hardest cases for static response convergence and the likely source of the ma-def2-TZVP instability.

## Key artifacts

| artifact | path |
|---|---|
| final analysis (v3) | `outputs/execution_jobs/job_d058410f92ee4348af2d30d1082416a4/outputs/analysis/beta_results.json` (+ `beta_summary.csv`) |
| analysis program | `outputs/execution_jobs/job_d058410f92ee4348af2d30d1082416a4/code/agent_program.py` (source: `code/analyze_beta_v2.py`) |
| primary response logs | `outputs/execution_jobs/job_6a2dc10b…/stdout.log` (c1), `job_65034b68…` (c3), `job_b79a0ea8…` (c5), `job_6a79ec53…` (c7) |
| optimized geometries | `outputs/execution_jobs/job_e69cc807…/outputs/opt_geoms/compound_*_opt.xyz` (+ `opt_validation.json`) |
| opt+freq logs | `job_f2fdc767…` (c1), `job_32d6d446…` (c3), `job_5eb6c704…` (c5, memory-killed Hessian), `job_e4ac0c39…` (c7), `job_f864db56…` (c5 standalone freq) |
| superseded v1 analysis | `outputs/execution_jobs/job_840d4bf4…/outputs/analysis/beta_results.json` |
| structured summary | `report/results.json` (methods, models, ideas, research log, executions, measurements, findings, evidence with SHA-256, resources, conclusion, incomplete work) |

All hashes and the full evidence list are in `report/results.json`.
