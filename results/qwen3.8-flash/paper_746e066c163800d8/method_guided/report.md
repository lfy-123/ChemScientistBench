# Static first-hyperpolarizability (HRS) response and tensor character of four helicenes

**Paper reproduction run** — `paper_746e066c163800d8`
Gas-phase, neutral, singlet, zero optical frequency (ω = 0). Observable:
β_HRS = sqrt(⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩) with an isotropic (Haar) orientational average
over molecular orientations and fixed laboratory axes Z (parallel) / X (perpendicular),
reported in 10⁻³⁰ esu.

---

## 1. Direct answer

Within the supplied four-member helicene family (1 = C30H18, 3 = C36H20,
5 = C48H24, 7 = C52H24), the structure–response relationship established by the
computed evidence is:

1. **Framework extension does not predict the response ordering.** The static
   β_HRS (CAM-B3LYP/def2-SVPD, tight r2SCAN-3c minima, 10⁻³⁰ esu) is

   | molecule | formula | 6-rings | β_HRS (10⁻³⁰ esu) | ‖β(J=1)‖ (a.u.) | ‖β(J=3)‖ (a.u.) | ρ = ‖J3‖/‖J1‖ | DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩ | J=1 share of HRS intensity |
   |---|---|---|---|---|---|---|---|---|
   | 1 | C30H18 | 7  | **0.614** | 121.8 | 135.9 | 1.12 | 3.89 | 0.65 |
   | 3 | C36H20 | 9  | **2.715** | 506.8 | 661.2 | 1.30 | 3.41 | 0.58 |
   | 5 | C48H24 | 13 | **1.009** | 172.0 | 272.3 | 1.58 | 2.92 | 0.48 |
   | 7 | C52H24 | 15 | **0.796** |  67.7 | 279.9 | 4.13 | 1.75 | 0.12 |

   Resolved ordering: **3 ≫ 5 > 7 > 1** (β_HRS(3)/β_HRS(5) = 2.69; 5/7 = 1.27;
   7/1 = 1.30; 5/1 = 1.64). This ordering is preserved by every method combination
   tested (CAM-B3LYP, PBE0, LibXC(B3LYP) on def2-SVPD; CAM-B3LYP on def2-SVP and
   def2-TZVPD; and an alternative equivalent minimum for 5 and 7), so it is a
   resolved feature of the evidence, and it is **non-monotonic in framework size**:
   the response peaks at the second member (3) and then declines while the π-system,
   radius of gyration (Rg_C = 3.20→4.26 Å) and linear polarizability
   (α_iso = 348→517→601→694 a.u.) continue to grow.

2. **The tensor character evolves systematically toward the octupolar (J=3) side with
   progressive peripheral annulation of the 7-ring helicene ribbon.** All four members
   have ‖β(J=3)‖ > ‖β(J=1)‖ (ρ > 1) under the primary method, and ρ increases
   (1.12 → 1.30 → 1.58 → 4.13) while the depolarization ratio falls from the dipolar
   value toward the octupolar limit (DR → 1.5): compound 1 is balanced-to-dipolar,
   compounds 3–5 are moderately J=3-dominant, and compound 7 is strongly octupolar
   (J=3 carries ≈ 88 % of the orientationally averaged HRS intensity).
   **Amplitude dominance and intensity dominance differ**: because ⟨β_ZZZ²⟩ and
   ⟨β_XZZ²⟩ weight B1² and B3² differently ((9/45, 6/105) and (1/45, 4/105)
   respectively), compounds 1 and 3 still draw the majority of their HRS intensity
   (65 %, 58 %) from the J=1 part even though ‖J=3‖ > ‖J=1‖ in the tensor norm.

3. **Physical basis (supported association, not isolated causation).** All four
   identities are helicene ribbons whose *longest ring chain is 7 rings* in every case
   (graph BFS over the fused-ring adjacency: chain = 7, 7, 7, 7); increasing size is
   realized as **peri/benzo annulation of the ribbon** (7 → 9 → 13 → 15 total rings),
   which geometrically flattens the helix: mean adjacent-ring interplane twist
   11.5° (1) → 26.1° (3) → 12.9° (5) → 12.8° (7), terminal-ring twist
   28.9° → 40.7° → 8.2° → 8.1°. The response trend follows this twist evolution:
   the dipolar vector-trace amplitude a_i = Σ_j β_ijj (hence B1) is largest exactly
   where the helical opening is largest (3), and it collapses toward zero as the
   ribbon flattens and extends (7), leaving a nearly pure octupolar tensor. β_HRS is
   driven to its maximum by the *coincidence* of large J=1 and the largest J=3 norm.

**Limits of the relationship.** The fine ordering of the tensor character between
5 and 7, and the J=1/J=3 classification of compound 1, are *unresolved under
demonstrated sensitivity* (details in §5): ρ(1) spans 0.90–1.12 across functionals
and basis sets, straddling the dipolar/octupolar boundary, and under B3LYP the
5-vs-7 ρ order reverses. Prediction for new derivatives is out of scope.

---

## 2. Action sequence, software, methods and key parameters

All quantum calculations: **ORCA 6.1.1** (operator-configured executable, OpenMPI
4.1.8 runtime), gas phase, neutral singlets (`charge 0`, `multiplicity 1` explicit in
every request; electronic-state policy strict). Structure preparation:
**RDKit 2025.09.5** (ETKDGv3 + MMFF94) in the managed `core` analysis runtime;
**OpenBabel** gen3D attempt (native job). All post-processing (tensor decomposition,
rotational averaging, Monte-Carlo verification, geometry descriptors) ran as managed
`submit_analysis_program` jobs in the `core` runtime with declared inputs/outputs.

Sequence (dependency order):

1. **Seed geometries** (job `job_2a2d9f05d06c4bce82c0f95710db4bcf`,
   `code/prepare_embed5.py`): identity check of the four mapped graphs against the
   supplied formulas (all match: 30C+18H, 36C+20H, 48C+24H, 52C+24H); ETKDG embedding
   succeeded for 5 and 7; for the [7]-type and 9-ring skeletons, embedding failed, so a
   deterministic *helical seed* was built (2D depiction coordinates + monotonic
   z-offset along the ring-fusion graph) and relaxed with MMFF94.
2. **DFT geometry optimization** — Action `optimize_geometry`, backend `orca`,
   method **r2SCAN-3c**, `optimization_convergence = Tight`, batch of 14 items
   (`batch_bdbc9a64bd354d658acdece1653fdb94`), all converged. For 5 and 7 the six
   distinct MMFF conformers all converge to one and the same DFT minimum
   (rotationally invariant sorted-distance fingerprints agree to ≤ 5×10⁻⁴ Å), and two
   numerically distinct minima (ΔE ≤ 0.2 mEh ≈ 0.004 kcal/mol) were retained per
   molecule for a geometry-sensitivity control.
3. **Stationary-point validation** — ORCA native `r2SCAN-3c Freq` jobs for the four
   primary geometries (`job_b3ba39ef…`, `job_3d2f3b69…`, `job_92643269…`,
   `job_418c20d3…`): **zero imaginary frequencies in all four** → true minima.
4. **Static β tensors** — ORCA native single-point jobs,
   `! CAM-B3LYP def2-SVPD VeryTightSCF`, `%elprop HyperPol 1 end`
   (analytic third derivative of the energy w.r.t. three electric-field perturbations,
   12-way MPI, 16 GB):
   - primaries: `job_bfcf5353…` (1), `job_b278dbc8…` (3), `job_073383d3…` (5),
     `job_0a3947e7…` (7);
   - alternative-geometry controls: `job_8a749ab0…` (5), `job_2f4de59a…` (7);
   - functional controls (same geometry, same basis): PBE0 ×4
     (`job_1f537b31…`, `job_62bb010a…`, `job_f19e11ec…`, `job_e3024af5…`),
     LibXC(B3LYP) ×4 (`job_6c63713b…`, `job_70c172aa…`, `job_77e3a8f5…`,
     `job_ff97cd81…`);
   - basis controls: CAM-B3LYP/def2-SVP ×2 (`job_2034ade0…`, `job_9c4aaa83…`),
     CAM-B3LYP/def2-TZVPD ×4 (`job_4056af4c…`, `job_5e2a3841…`,
     `job_66586bfc…`, `job_8fcc3e9f…`).
   Two failures were diagnosed and repaired: native `B3LYP` has no third
   functional derivative in ORCA (exit 55 → switched to `LibXC(B3LYP)`; the first
   LibXC keyword form also failed, exit 66, and was corrected to `! LibXC(B3LYP)`).
5. **Analysis** — managed programs:
   - `code/tensor_final.py` → `outputs/analysis/tensor_analysis_final.json`,
     `outputs/analysis/tensor_analysis_tzvpd.json`: parse the 27 fully symmetric raw
     Cartesian components β_ijk (a.u.), permutation symmetry verified in-file
     (max deviation 0–1×10⁻⁶ a.u.), irreducible decomposition
     B1² = (3/5)‖a‖², a_i = Σ_j β_ijj; B3² = Σβ² − B1²; ρ = √(B3²/B1²);
     ⟨β_ZZZ²⟩ = (9/45)B1²+(6/105)B3²; ⟨β_XZZ²⟩ = (1/45)B1²+(4/105)B3²;
     β_HRS = √(⟨β_ZZZ²⟩+⟨β_XZZ²⟩) × 0.00863922 → 10⁻³⁰ esu.
     The same program verified analytic controls: a synthetic pure-J=1 tensor gives
     ρ ≈ 10⁻⁸, DR = 9.0; a synthetic traceless pure-J=3 tensor gives B1² = 0,
     DR = 1.5 — confirming the representation and the weights used.
   - `code/mc_orient_check.py` → `outputs/analysis/mc_orientation_check.json`:
     independent 200 000-sample Haar-rotation Monte-Carlo of β_ZZZ, β_XZZ for the four
     primary tensors. Closed-form vs Monte-Carlo relative deviation of β_HRS ≤ 0.15 %
     (DR agrees to 0.6 %) — the rotational-average formulas and the tensor convention
     are mutually consistent.
   - `code/geom_descriptors2.py` → `outputs/analysis/geom_descriptors.json`: ring
     enumeration, helix-axis extent, terminal/inter-ring twist, Rg.

## 3. Physical definitions, conventions, units

- **Derivative convention.** ORCA `%elprop HyperPol` computes the *analytic third
  derivative of the total ground-state energy* with respect to three uniform electric
  field perturbations (μ = −∂E/∂F), i.e. β_ijk = −∂³E/∂F_i∂F_j∂F_k in atomic units,
  static (all frequencies zero), fully permutation-symmetric — checked per tensor
  (§2.5). The laboratory-axis convention of β_HRS = √(⟨β_ZZZ²⟩+⟨β_XZZ²⟩) is taken
  directly from `data/problem_facts.json`; β_total or any single Cartesian component
  is a different observable and is reported only as a diagnostic
  (β_total = √(Σβ²): 182.5, 833.1, 322.0, 288.0 a.u. for 1, 3, 5, 7).
- **Unit conversion.** 1 a.u. of β = 8.63922×10⁻³³ esu = 0.00863922×10⁻³⁰ esu
  (conversion factor table, local Multiwfn manual `local_0000_Multiwfn_manual_2026.9.1.pdf.txt`,
  offset ≈ 1054771: "β 1 a.u. … 8.63922×10⁻³³ esu"). All HRS values quoted above are
  in 10⁻³⁰ esu.
- **Irreducible representation.** Rank-3 tensor under SO(3) → J=1 (dipolar) +
  J=3 (octupolar) irreps with squared norms B1² = (3/5)‖trace-vector‖² and
  B3² = ‖β‖² − B1²; ρ = ‖β(J=3)‖/‖β(J=1)‖ = √(B3²/B1²) as required. Classification
  convention fixed at ρ = 1 (amplitude dominance); no convention was changed anywhere.

## 4. Intermediate results actually used

- Optimizations (r2SCAN-3c, Eh): 1: −1153.827171; 3: −1383.566242;
  5: −1843.310525 (selected; range over the six candidate basins −1843.31024…−1843.31052);
  7: −1995.762118 (range −1995.76186…−1995.76212). All `converged: true`.
- Identity checks after every extraction: atom counts 48/56/72/76, 30/36/48/52 C and
  18/20/24/24 H, charge 0, multiplicity 1 in the structure artifacts
  (`electronic_state_sources` present in each full result JSON).
- Raw tensor extraction: 27/27 components parsed for all 20 beta runs; ORCA
  observations show `normal_termination: true, scf_converged: true` for every one.
- Frequency checks: `final_frequency_block: 0` imaginary for 1, 3, 5, 7.
- Alternative-minima response control (CAM-B3LYP/def2-SVPD):
  5: β_HRS 0.997 vs 1.009 (−1.2 %), ρ 1.57 vs 1.58;
  7: 0.806 vs 0.796 (+1.3 %), ρ 3.87 vs 4.13 → the structural conclusions are not
  artifacts of the basin selected.
- Functional/basis control ranges (β_HRS, 10⁻³⁰ esu): 1: 0.53–0.80; 3: 2.66–2.80;
  5: 1.01–1.35; 7: 0.80–1.12. ρ control ranges: 1: 0.90–1.12; 3: 1.10–1.34;
  5: 1.27–2.23; 7: 1.96–5.56.

## 5. Required-result syntheses

**Result 1 — comparable responses and structure–response relation.**
Series β_HRS: 0.614 / 2.715 / 1.009 / 0.796 ×10⁻³⁰ esu for 1/3/5/7
(CAM-B3LYP/def2-SVPD at confirmed minima). Differences: 3−5 = 1.71, 3−7 = 1.92,
3−1 = 2.10, 5−7 = 0.21, 5−1 = 0.39, 7−1 = 0.18. Every adjacent difference except
5−7 and 7−1 is ≥ 6× the observed method-spread and ≥ 50× the geometry-variation
shift, and the *complete ordering 3 ≫ 5 > 7 > 1 survives all four method variants
and the alternative-minimum control*, so the ordering itself is resolved. The
informative structural description chosen is (i) helical twist (terminal and mean
adjacent-ring interplane angles), (ii) number of peripheral annulated rings vs the
invariant 7-ring helical chain length, (iii) linear polarizability/size measures
(Rg, span). Non-monotonicity of β_HRS along a strictly monotonic size progression
(rings 7→15, α_iso 348→694 a.u.) rejects "framework extension alone predicts the
response" within this family; twist/dipolar-coherence measures track the response
much better.

**Result 2 — tensor character.** Representation: irreducible J=1 + J=3 of the static
fully-symmetric rank-3 tensor, norms B1, B3 (a.u.), ratio ρ, plus the differently
weighted HRS-intensity shares and DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩ (limits: pure J=1 → DR = 9;
pure J=3 → DR = 1.5; both reproduced by the analysis code on synthetic controls, and
the rotational averages reproduced to 0.15 % by Monte-Carlo). Character:
- **1**: ρ = 1.12 (marginal J=3 amplitude dominance) but DR = 3.89 and 65 % of the
  intensity from J=1 — *dipolar-weighted observable on an almost balanced tensor*.
  Across the tested method space ρ(1) ∈ [0.90, 1.12]: the J=1/J=3 balance of compound 1
  is **unresolved under demonstrated sensitivity** (the classification convention was
  kept fixed; no re-labeling was performed).
- **3**: ρ = 1.30 (range 1.10–1.34), DR = 3.41 — J=3-amplitude-dominant but with the
  *largest* J=1 amplitude in the series; both irreps carry large intensity.
- **5**: ρ = 1.58 (range 1.27–2.23), DR = 2.92 — intermediate, mixed character.
- **7**: ρ = 4.13 (range 1.96–5.56), DR = 1.75 — strongly octupolar; the J=3 part
  dominates even the intensity (88 %).
Amplitude dominance vs intensity contribution are explicitly separated (e.g. 5 has
more B3² than B1² by a factor 2.5 in norm² yet only 52 % of its HRS intensity comes
from J=3; 7's ρ = 4.13 collapses to 88 % rather than ~99 % intensity share).

**Result 3 — structure ↔ physics connection and attribution limits.**
Within the family the dipolar amplitude B1 tracks the helical opening: 3 (terminal
twist 40.7°, mean adjacent twist 26.1°) has B1 = 507 a.u. and the maximum β_HRS; 7
(flattened, annulated ribbon: twist 8.1°/12.8° despite the largest framework) has
B1 = 68 a.u. and a near-pure octupolar tensor (ρ = 4.1); 1 (7 rings, moderate twist
28.9°) is balanced (ρ = 1.1); the dipole moment grows monotonically (0.13 → 0.66 D)
while the *nonlinear* dipolar tensor component does not — the collapse of B1 from 3 to
5/7 is the tensor-level signature of the annulation-induced flattening. This is a
**supported association**: in this four-member set, annulation extent and inter-ring
twist are collinear structural variables, so the design of the evidence cannot uniquely
isolate one of them (or conjugation length, or the specific bay/peri substitution
pattern) as *the* cause; a prescribed torsion-intervention grid is out of scope. What
remains supported: (a) the ordering 3 ≫ 5 > 7 > 1 and the size-non-monotonicity;
(b) monotonic trend of ρ upward along the annulation sequence; (c) the flattening–
dipolar-collapse association. What remains unresolved: (d) the J=1/J=3 balance of 1;
(e) the 5-vs-7 fine ordering of ρ/DR (reversed under B3LYP); (f) any causal ranking of
twist vs conjugation-area contributions.

## 6. Files

- Inputs (read-only): `data/systems.json`, `data/problem_facts.json`.
- Seeds: `outputs/structures/seeds/compound_{1,3,5,7}_seed.xyz`;
  embedding summary `outputs/analysis/embed_summary_v5.json`.
- Optimized structures: `outputs/structures/opt/{c1_s0,c3_s0,c5_c4,c7_c3}.xyz`
  (primary), `outputs/structures/opt/{c5_c0,c7_c0}.xyz` (alternative minima).
- ORCA outputs (all under `outputs/orca/resp/`, mirrored with provenance under
  `outputs/execution_jobs/<job_id>/stdout.log`):
  primary `c{1,3,5,7}_cam.out`; controls `c5alt_cam.out`, `c7alt_cam.out`,
  `c{1,3,5,7}_pbe0.out`, `c{1,3,5,7}_b3lyp.out`, `c{1,3}_camsyp.out`,
  `c{1,3,5,7}_cam_tzvpd.out`; frequencies `freq_c{1,3,5,7}.out`.
- Analysis products: `outputs/analysis/tensor_analysis_final.json`,
  `outputs/analysis/tensor_analysis_tzvpd.json`,
  `outputs/analysis/mc_orientation_check.json`,
  `outputs/analysis/geom_descriptors.json`.
- Analysis code (archived): `outputs/code/tensor_final.py`,
  `outputs/code/geom_descriptors2.py`, `outputs/code/mc_orient_check.py`,
  `outputs/code/prepare_embed5.py`.

## 7. Limitations

- Static (ω = 0) DFT response only; gas-phase single molecules.
- Method-space controls were three global functionals and three basis sets; the
  spreads quoted are observed sensitivity ranges, not calibrated error bars.
- P/M helicity: the observables used (squares of tensor components, irreducible norms)
  are enantiomer-invariant; only one helical enantiomer per identity was computed.
- Structural causality within the family is limited to associations (twist / annulation
  collinearity); torsion-intervention grids, finite-frequency response, new derivatives
  and bulk properties are outside scope by task definition.
