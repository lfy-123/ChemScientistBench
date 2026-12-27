# Static HRS response and tensor character of four helicenes

**Paper id:** `paper_746e066c163800d8`
**Scope:** gas-phase neutral singlets, static limit (ω = 0). Observable
β_HRS = sqrt(⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩) with an isotropic orientational average, reported in 10⁻³⁰ esu.
Tensor character reported separately as ρ = ‖β(J=3)‖ / ‖β(J=1)‖ and as the J=3 share of β_HRS².

Every number below is produced by `outputs/analysis/report_numbers.json`, which is recomputed
from `outputs/analysis/final_metrics.json`, which is recomputed from the Gaussian logs. No value
was typed by hand. `report/results.json` carries the same evidence with SHA-256 hashes.

---

## 1. Direct answer

Across the eight four-molecule protocols computed, the static HRS response of these four helicenes
is **not** a monotone function of framework extension, and the ordering it does have is only partly
resolved.

At the **highest internally consistent level** — B3LYP/6-311+G(d,p) static CPHF on the
frequency-verified B3LYP/6-31G(d) minima — the response is

| molecule | formula | β_HRS (10⁻³⁰ esu) | β_HRS (au) | ratio to 1 | B1 (au) | B3 (au) | ‖β‖ (au) | ρ = B3/B1 | J=3 share of β_HRS² | η = β_HRS/‖β‖ |
|---|---|---|---|---|---|---|---|---|---|---|
| compound_1 | C30H18 | **1.283** | 148.47 | 1.000 | 300.35 | 144.74 | 333.41 | 0.482 | 9.1 % | 0.445 |
| compound_3 | C36H20 | **1.439** | 166.60 | 1.122 | 97.58 | 518.87 | 527.96 | 5.317 | 92.4 % | 0.316 |
| compound_7 | C52H24 | **1.566** | 181.30 | 1.221 | 136.60 | 549.17 | 565.91 | 4.020 | 87.4 % | 0.320 |
| compound_5 | C48H24 | **2.243** | 259.57 | 1.748 | 447.83 | 489.40 | 663.37 | 1.093 | 33.9 % | 0.391 |

Ordering low → high **1 < 3 < 7 < 5**, span only a factor **1.75**. The cheaper primary protocol
(B3LYP/6-31G(d) on GFN2-xTB geometries) gives **1 < 7 < 3 < 5** with a span of **2.51** — the same
four-member set, the same extremes, a reversed middle. Both orderings are reported as such; neither
is presented as "the" ordering of the molecules.

Three statements are robust, each with its stated exception:

1. **compound_1 has the smallest response in 7 of 8 protocols**; the single exception is the
   B3LYP-geometry protocol, where compound_7 is smaller.
2. **compound_5 exceeds compound_7** (8 of 8 protocols) and is the largest response in 6 of 8; the
   two protocols where compound_3 overtakes it are the ones on B3LYP or MMFF geometries.
3. **The responses span less than a factor 2.5**, while the linear polarizability spans a factor 2.04
   and the tensor norm a factor 1.99 *within* the highest-level cell — i.e. the molecules differ far
   less in HRS response than in size.

Everything else about the ordering is protocol-dependent. The pairs 1 vs 7 (7 of 8), 3 vs 5 (6 of 8)
and 3 vs 7 (**4 of 8 — an exact split**) reverse between protocols and are therefore **unresolved**,
not merely uncertain.

**Why the response is not a size effect.** The largest molecule, compound_7 (C52H24, 15 rings,
5 peri fusions, α_iso = 744 Bohr³, the largest of the four) has the second-largest response at the
highest level but the *second smallest* under the primary protocol. β_HRS does not track ring count,
carbon count, peri-fusion count, radius of gyration, helical span or α_iso: rank correlations of
β_HRS with every one of these are |ρ_s| ≤ 0.4 at n = 4, against ρ_s = 1.0 for α_iso with the same
descriptors.

**What does explain the differences.** An exact factorisation, β_HRS = ‖β‖ · η(ρ) with
η = sqrt[(2/9 + (2/21)ρ²)/(1 + ρ²)], lets the two channels be separated. Pooled over the 33 tensors
computed, 99.3 % of the variance of ln β_HRS sits in ln‖β‖ and only 0.7 % in ln η: the response
differences are carried by the **tensor amplitude**, and the dipolar/octupolar partition changes how
efficiently that amplitude is converted into HRS intensity by at most a factor 1.44. Within a single
protocol the ordering of β_HRS is identical to the ordering of ‖β‖ in six of the eight protocols and
differs in two (CAM-B3LYP, B3LYP-geometry).

**Tensor character.** Only **compound_3 has a protocol-robust character**: ρ = 1.82–42.6 across eight
protocols (always > 1, so J=3-norm dominated) and the J=3 share of β_HRS² is 59–99.9 %. Compounds 1 and
5 are stably J=1-dominated *in HRS intensity* (J=3 share 9–39 % and 9–37 %) but their amplitude
classification is **unresolved** because ρ crosses 1. Compound_7 is **unresolved on both measures**
(ρ 0.62–6.63; J=3 share 14–95 %). Following the task's instruction, these balances are reported as
unresolved under the demonstrated sensitivity, not classified.

**Physical basis, and its limits.** The supported statement is a two-channel one: the conjugated
framework fixes the attainable tensor amplitude and the linear response, while the fusion topology
fixes how that amplitude is split between the dipolar (J=1) and octupolar (J=3) irreducibles, and the
HRS rotational average weights the two differently (2/9 vs 2/21 per unit squared norm). This is an
**association-level** account. No single structural descriptor orders the response, and the geometry,
basis and functional variations each move β_HRS by tens of per cent — enough to reorder the middle of
the series. A **unique causal attribution is not established**, and no calibrated error bound is
claimed: the numbers quoted are sensitivity ranges over the protocols actually computed.

---

## 2. Definitions, conventions and units

**Tensor derivative convention.** β_ijk = ∂³E/∂F_i∂F_j∂F_k with the 1/n! factor excluded, evaluated at
zero field, in atomic units; the printed tensor is symmetrised over all six index permutations
(Kleinman). Gaussian prints the ten independent components in the lower-tetrahedral order
xxx, xxy, yxy, yyy, xxz, yxz, yyz, zxz, zyz, zzz, and prints the same table twice (early `K=` blocks
and the final labelled `Beta(0;0,0)` table). Both parses agree to printed precision in every log; the
labelled table is used.

**Decomposition.** b_i = Σ_j β_ijj;
β(J=1)_ijk = (1/5)(δ_ij b_k + δ_ik b_j + δ_jk b_i); β(J=3) = β − β(J=1).
B1 = ‖β(J=1)‖, B3 = ‖β(J=3)‖, ρ = B3/B1, with B1² = (3/5)|b|².

**Rotational averages.** Exact sixth-rank direction-cosine average over the 15 perfect matchings,
⟨u_i u_j u_k u_l u_m u_n⟩ = (1/105) Σ_pairings. The route closed forms are recovered identically:

  ⟨β_ZZZ²⟩ = (9/45)B1² + (6/105)B3²,  ⟨β_XZZ²⟩ = (1/45)B1² + (4/105)B3²

so that β_HRS² = (2/9)B1² + (2/21)B3² and DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩ is a pure function of ρ,
DR = (0.2 + 0.057142857ρ²)/(0.022222222 + 0.038095238ρ²).

**Two different classifications, two different thresholds.** *Amplitude* dominance compares the tensor
norms and switches at ρ = 1. *HRS-intensity* dominance compares the contributions to β_HRS² and
switches at ρ = sqrt(7/3) = 1.528, because ⟨β_ZZZ²⟩ and ⟨β_XZZ²⟩ weight the two channels by 2/9 and
2/21. They are reported separately and never interchanged. Measured cases inside the window
1 < ρ < 1.528, where J=3 has the larger norm but J=1 still dominates the intensity: compound_5 with
6-311+G(d,p) (ρ = 1.058, J=1 share 67.6 %) and compound_1 with 6-311+G(d,p) (ρ = 1.228, J=1 share
60.7 %).

**Unit conversion.** 1 au of β = e³a₀³/Eh² = **8.639220678 × 10⁻³³ esu** (CODATA-2018), cross-checked
against an independent SI route.

**What this is not.** β_HRS is the rotationally averaged HRS amplitude defined above. It is not
β_total, not a single Cartesian component, and not β_vec. A scalar total hyperpolarizability would
give a different number and a different ordering; the whole point of the decomposition is that the
rotational average selects a specific combination of the two irreducibles.

---

## 3. What was computed

All scientific computation ran through the managed execution layer (`submit_native_job` for
Gaussian 16 Rev. C.01, `submit_analysis_program` for Python analyses). Native inputs and outputs are
retained at their workspace paths; every evidence entry in `results.json` carries a SHA-256.

### 3.1 Structures

The supplied `data/systems.json` defines connectivity only, so geometries had to be generated.

* **Geometry set 1 (GFN2-xTB).** RDKit ETKDGv3 with `useRandomCoords=True,
  useBasicKnowledge=False, useExpTorsionAnglePrefs=False, ignoreSmoothingFailures=True,
  boxSizeMult=5.0, randomSeed=20261206`, MMFF94 pre-relaxation, then GFN2-xTB (xTB 6.7.1) verytight.
* **Geometry set 2 (B3LYP).** B3LYP/6-31G(d) `Opt=(VeryTight,MaxCycle=200)`
  `SCF=(Tight,MaxCycle=512) NoSymm Int(Grid=UltraFine)`.

Heavy-atom Kabsch RMSD between the two sets is 0.303, 0.264, 0.467, 0.412 Å for compounds 1, 3, 5, 7
— genuinely different structures, not a refinement.

**Stationary-point character.** All four B3LYP geometries were verified by harmonic frequency
analysis:

| molecule | modes found | 3N−6 | imaginary | smallest positive (cm⁻¹) | ZPE (au) | minimum |
|---|---|---|---|---|---|---|
| compound_1 | 138 | 138 | 0 | 38.17 | 0.3816 | yes |
| compound_3 | 162 | 162 | 0 | 35.59 | 0.4401 | yes |
| compound_5 | 210 | 210 | 0 | 19.93 | 0.5604 | yes |
| compound_7 | 222 | 222 | 0 | 21.60 | 0.5857 | yes |

Compound_5's optimisation had stopped at the 200-step cap with converged forces but an unmet
VeryTight displacement criterion (6.3 × 10⁻⁵ vs 6 × 10⁻⁶ Å). The frequency job on that geometry found
a stationary point at Gaussian's standard thresholds with zero imaginary modes, so that geometry is a
minimum and the earlier "not characterised" caveat is retired.

### 3.2 Response calculations — eight four-molecule protocols

| cell | response method | basis | geometry | role |
|---|---|---|---|---|
| **A (primary)** | B3LYP static CPHF (analytic) | 6-31G(d) | GFN2-xTB | baseline |
| PBE1PBE | PBE1PBE static CPHF (analytic) | 6-31G(d) | GFN2-xTB | true PBE0 hybrid (25 % HF) |
| PBE0-DH | PBE0-DH `Polar=DoubleNumer` | 6-31G(d) | GFN2-xTB | double hybrid (Gaussian keyword `PBE0`) |
| CAM | CAM-B3LYP `Polar=DoubleNumer` | 6-31G(d) | GFN2-xTB | range-separated functional |
| **C** | B3LYP static CPHF (analytic) | 6-311+G(d,p) | GFN2-xTB | basis |
| **B** | B3LYP static CPHF (analytic) | 6-31G(d) | B3LYP Opt | geometry |
| MMFF | B3LYP static CPHF (analytic) | 6-31G(d) | RDKit/MMFF94 | force-field geometry |
| **D (highest)** | B3LYP static CPHF (analytic) | 6-311+G(d,p) | B3LYP Opt | basis × geometry |

Cells A, B, C and D form a complete **2 × 2 design** at fixed response method, which is what allows
basis and geometry effects to be separated rather than confounded. Cell D is the highest internally
consistent level affordable (768–1288 basis functions, 1–6 h per molecule). The rotated-geometry run
(compound_1, rigid rotation) is a null test, not a protocol variant.

### 3.3 Validation

Four logically independent checks of the implementation, plus two of the chemistry pipeline:

* **Closed forms.** Exact sixth-rank contraction versus the route formulas over all 33 analysed
  tensors: maximum relative deviation **2.1 × 10⁻¹⁶**; DR(ρ) versus the contraction,
  **1.6 × 10⁻¹⁵**.
* **Independent quadrature.** Deterministic Gauss–Legendre SO(3) quadrature of the rotated tensor
  agrees with the exact average to **7 × 10⁻¹⁴**.
* **Analytic benchmarks.** 1-D tensor (1/7, 1/35), dipolar tensor (3/25, 1/75), octupolar tensor and a
  random tensor all reproduce their closed forms or Monte-Carlo estimates. An index error in the
  pairing table was found and corrected earlier in the run; all checks above are post-correction.
* **Finite field** (compound_1, ±0.002 au along x, y, z, archive-precision dipoles at 10⁻⁷ au):
  α matches CPHF to **0.11 %**, the nine β_ijj magnitudes to **1.8 %** in norm, after one global sign
  factor (−1.0) fixed by α and not fitted to β.
* **Orientation null test.** Rigid rotation of compound_1 changes β_HRS by **6.3 × 10⁻⁵** relative.
* **Printed-α check.** Parsed isotropic α matches Gaussian's printed value to < 0.01 Bohr³ in every
  run; the analytic and double-numerical PBE0-DH α agree to **2.0 × 10⁻⁵** relative.

---

## 4. Results

### 4.1 All eight protocols, all four molecules

β_HRS in 10⁻³⁰ esu; ρ dimensionless. Ordering is low → high.

| protocol | 1 | 3 | 5 | 7 | ordering |
|---|---|---|---|---|---|
| A B3LYP/6-31G(d), GFN2 | 0.6054 | 0.9560 | 1.5209 | 0.7436 | 1 < 7 < 3 < 5 |
| PBE1PBE/6-31G(d), GFN2 | 0.6174 | 0.9834 | 1.6964 | 0.9279 | 1 < 7 < 3 < 5 |
| PBE0-DH/6-31G(d), GFN2 | 0.5891 | 0.7575 | 1.8265 | 1.0654 | 1 < 3 < 7 < 5 |
| CAM-B3LYP/6-31G(d), GFN2 | 0.4402 | 0.8284 | 1.2495 | 0.9092 | 1 < 3 < 7 < 5 |
| C B3LYP/6-311+G(d,p), GFN2 | 0.9116 | 1.1057 | 2.1755 | 1.1566 | 1 < 3 < 7 < 5 |
| B B3LYP/6-31G(d), B3LYP geom | 0.8487 | 1.5826 | 1.3167 | 0.6543 | 7 < 1 < 5 < 3 |
| MMFF B3LYP/6-31G(d), MMFF94 | 1.0215 | 2.4927 | 2.2045 | 1.8815 | 1 < 7 < 5 < 3 |
| D B3LYP/6-311+G(d,p), B3LYP | 1.2826 | 1.4393 | 2.2425 | 1.5663 | 1 < 3 < 7 < 5 |

ρ by the same layout:

| protocol | 1 | 3 | 5 | 7 |
|---|---|---|---|---|
| A | 0.912 | 4.861 | 0.778 | 0.978 |
| PBE1PBE | 0.832 | 5.327 | 0.648 | 0.784 |
| PBE0-DH | 0.768 | 42.604 | 0.477 | 0.618 |
| CAM | 1.009 | 21.772 | 0.548 | 1.207 |
| C | 1.228 | 12.787 | 1.058 | 3.596 |
| B | 0.537 | 2.833 | 1.175 | 6.631 |
| MMFF | 0.508 | 1.824 | 1.007 | 1.007 |
| D | 0.482 | 5.317 | 1.093 | 4.020 |

### 4.2 Pairwise ordering robustness

A pair is called resolved only if no protocol containing both members inverts it.

| pair | variants | second larger | second smaller | resolved? | ratio range |
|---|---|---|---|---|---|
| 1 vs 3 | 8 | 8 | 0 | **yes** (1 < 3) | 1.12 – 2.44 |
| 1 vs 5 | 8 | 8 | 0 | **yes** (1 < 5) | 1.55 – 3.10 |
| 5 vs 7 | 8 | 0 | 8 | **yes** (7 < 5) | 0.49 – 0.85 (β₇/β₅) |
| 1 vs 7 | 8 | 7 | 1 | no | 0.77 – 2.07 |
| 3 vs 5 | 8 | 6 | 2 | no | 0.83 – 2.41 |
| 3 vs 7 | 8 | 4 | 4 | no | 0.41 – 1.41 |

The 3 vs 7 split is exactly even: the primary, PBE1PBE, B3LYP-geometry and MMFF protocols put 3 > 7,
the PBE0-DH, CAM-B3LYP, basis and highest-level protocols put 7 > 3. Neither group is independent:
three of the four "3 > 7" protocols share the GFN2 geometry, and two of the four "7 > 3" protocols
share the 6-311+G(d,p) basis. The tie is therefore best read as "the 3–7 gap is smaller than the
protocol sensitivity", not as balanced evidence on both sides.

### 4.3 Per-molecule sensitivity (ranges, not error bars)

| molecule | n protocols | β_HRS range (10⁻³⁰ esu) | ratio | ρ range | ρ ratio | η range |
|---|---|---|---|---|---|---|
| compound_1 | 9 | 0.440 – 1.283 | 2.91 | 0.482 – 1.228 | 2.55 | 0.382 – 0.445 |
| compound_3 | 8 | 0.758 – 2.493 | 3.29 | 1.824 – 42.604 | 23.4 | 0.309 – 0.353 |
| compound_5 | 8 | 1.250 – 2.243 | 1.79 | 0.477 – 1.175 | 2.46 | 0.385 – 0.446 |
| compound_7 | 8 | 0.654 – 1.882 | 2.88 | 0.618 – 6.631 | 10.7 | 0.313 – 0.433 |

(compound_1 has one extra protocol because the rotated-geometry run is counted there.)

Two observations. First, **ρ is far less transferable than β_HRS**: it is a ratio of two small
differences of tensor components and amplifies protocol variation by factors of 2.5 to 23, whereas the
amplitude — a norm — moves by only 1.8 to 3.3. Second, **η is remarkably stable**: across every tensor
computed it lies within 0.309–0.446, a band of a factor 1.44.

### 4.4 Amplitude versus character

The exact identity β_HRS = ‖β‖ · η(ρ) was verified numerically to 4 × 10⁻¹⁶ for all 33 tensors. Its
consequences:

* ‖β‖ spans 128.1 – 817.5 au (factor **6.38**); η spans 0.309 – 0.446 (factor **1.44**).
* Covariance decomposition of ln β_HRS: **99.3 % from ln‖β‖, 0.7 % from ln η**.
* Rank correlation of β_HRS with ‖β‖ inside a protocol: **1.0 in six of eight protocols**, 0.8 in
  CAM-B3LYP and B3LYP-geometry — precisely the two protocols where the β_HRS and ‖β‖ orderings differ.

The molecule that converts its tensor norm least efficiently is **compound_3 in seven of the eight
protocols** (η = 0.309–0.353 against 0.38–0.45 for the others); the exception is the B3LYP-geometry
protocol, where compound_7 is lowest (η = 0.313). That is the quantitative signature of the octupolar
channel being down-weighted 3:7 relative to the dipolar channel in the HRS intensity, and it produces
direct norm-versus-amplitude inversions. In the CAM-B3LYP protocol compound_7 has a smaller tensor norm
than compound_3 (274.6 vs 310.3 au) yet a larger HRS amplitude (0.909 vs 0.828 × 10⁻³⁰ esu), because
compound_3 converts only 0.309 of its norm against 0.383 for compound_7. In the B3LYP-geometry cell
compound_7's norm (241.8 au) exceeds compound_1's (223.1 au) while its HRS amplitude (0.654) falls
below compound_1's (0.849).

### 4.5 Classification stability

| molecule | amplitude (ρ > 1?) | classes seen | HRS intensity (J=3 share > 0.5?) | classes seen |
|---|---|---|---|---|
| compound_1 | **unresolved** | J1 and J3 | **J1-dominated** | J1 only |
| compound_3 | **J3-dominated** | J3 only | **J3-dominated** | J3 only |
| compound_5 | **unresolved** | J1 and J3 | **J1-dominated** | J1 only |
| compound_7 | **unresolved** | J1 and J3 | **unresolved** | J1 and J3 |

"Unresolved" here means the classification flips between protocols that are all defensible: for
compound_1, ρ = 1.228 with 6-311+G(d,p) but 0.482 at the highest level; for compound_7, ρ = 6.63 in
the B3LYP-geometry cell but 0.618 with PBE0-DH. Reporting either side as *the* character would
overstate what the evidence supports.

---

## 5. Structure–response physics

### 5.1 Geometry is a first-order effect

At fixed B3LYP/6-31G(d) response level, moving from GFN2-xTB to B3LYP/6-31G(d) minima changes β_HRS
by **+40 % (1), +66 % (3), −13 % (5) and −12 % (7)** and permutes the ordering from 1 < 7 < 3 < 5 to
7 < 1 < 5 < 3. Two of six pairwise relations reverse (1 vs 7, 3 vs 5); four (1 < 3, 1 < 5, 7 < 3,
7 < 5) are common to both.

The structural shift is measured, not assumed. Heavy-atom RMSD is 0.303, 0.264, 0.467, 0.412 Å, and
the shift tracks the response in a **basis-dependent** way: the rank correlation of RMSD with the
fractional β_HRS shift is **−1.0 at 6-31G(d)** but only **−0.4 at 6-311+G(d,p)**. Cumulative-twist
change ranks with Δρ at 0.8 in both cells. With four points these are associations, not a calibrated
structure–property relation, and the basis dependence of the RMSD correlation warns that even the
*sign* of such a relation is not a settled property of the family.

### 5.2 Basis and geometry are not additive (the 2 × 2 design)

| molecule | basis A→C (6-31G(d)→6-311+G(d,p), GFN2) | basis B→D (same, B3LYP geom) | geometry A→B (GFN2→B3LYP, 6-31G(d)) | geometry C→D (same, 6-311+G(d,p)) | interaction |
|---|---|---|---|---|---|
| compound_1 | +50.6 % | +51.1 % | +40.2 % | +40.7 % | +0.5 pp |
| compound_3 | +15.7 % | −9.1 % | +65.5 % | +30.2 % | −35.4 pp |
| compound_5 | +43.0 % | +70.3 % | −13.4 % | +3.1 % | +16.5 pp |
| compound_7 | +55.5 % | +139.4 % | −12.0 % | +35.4 % | +47.4 pp |

The basis shift is the largest single perturbation tested: +16 % to +139 % depending on molecule and
geometry. The geometry shift ranges from −13 % to +66 %. They are **strongly non-additive** for
compounds 3, 5 and 7 (interaction terms of −35, +17 and +47 percentage points), which is why no
single-variable sensitivity scan could have predicted the highest-level ordering from the cheaper
cells. Compound_1 is the exception: its two effects are almost exactly additive (+40 % geometry at
either basis, +51 % basis at either geometry).

### 5.3 Functional

The three functional series disagree in the middle of the ranking:

* **PBE1PBE (true PBE0 hybrid, 25 % HF):** 1 < 7 < 3 < 5, closest to the primary B3LYP ordering.
* **PBE0-DH (double hybrid):** 1 < 3 < 7 < 5, closest to the basis and highest-level orderings.
* **CAM-B3LYP (range-separated):** 1 < 3 < 7 < 5.

All three agree on 1 < 3 and 1 < 5 and on 7 < 5. This is a real methodological finding, not a
bookkeeping detail: **the two functionals that the literature calls "PBE0" give different orderings**.

### 5.4 A naming correction that changes the interpretation of four runs

Gaussian 16's keyword `PBE0` does **not** select the 25 %-exchange PBE0 hybrid. Every log in the
earlier PBE0 series prints `IExCor=1009 ... Ex+Corr=PBE0DH ... ScaHFX=0.500000`, i.e. the PBE0-DH
*double hybrid*. The local Gaussian manual is explicit: "The keyword is `PBE1PBE`. This functional
uses 25% exact exchange and 75% DFT exchange. It is known in the literature as PBE0." The four runs
labelled "PBE0" are therefore relabelled **PBE0-DH**, and the intended hybrid was rerun
(`PBE1PBE/6-31G(d)`, `ScaHFX=0.250000`, analytic Polar, 0.1–0.37 h per molecule).

This also reframes an earlier observation: the analytic PBE0-DH `Polar` path failed at 24 GB four
times and, when rerun at **96 GB** (19 410 s, ~95 GB peak RSS, normal termination), produced an
**Alpha table but no Beta block**. Analytic double-hybrid beta is not produced by this build for
systems of this size, so memory was not the only obstacle; the 96 GB run is reported as a **partial
failure** — it yields α only (which agrees with the double-numerical α to 2 × 10⁻⁵), not β. The
double-hybrid β series therefore rests on `Polar=DoubleNumer`, a different *implementation* of the
same static derivative, not a different observable.

### 5.5 Electronic and structural descriptors

Rank associations inside each four-molecule protocol, and the sign count across all eight:

| association | sign across protocols | primary value | comment |
|---|---|---|---|
| HOMO–LUMO gap vs ρ | **negative in 8 / 8** | −0.80 | smaller gap ⇒ more octupolar, reproducibly |
| α_iso vs ‖β‖ | **positive in 8 / 8** | +0.40 | larger linear response ⇒ larger tensor norm |
| carbon count vs ‖β‖ | **positive in 8 / 8** | +0.40 | amplitude grows with size |
| carbon count vs β_HRS | **not robust** | +0.40 (primary), −0.40 (B3LYP geom) | the HRS average destroys the size trend |

The first three are protocol-robust *signs*, which is the strongest statement four points can support.
The fourth is the crux of the scientific question: **the size trend is present in the tensor norm and
absent in the HRS amplitude**, because the conversion factor η falls as the tensor becomes more
octupolar, and octupolarity grows with the fusion topology.

Electronic descriptors (primary protocol): α_iso = 306, 481, 554, 648 Bohr³; gap = 3.86, 1.32, 2.02,
1.59 eV; dipole = 0.16, 0.56, 0.62, 0.78 D for compounds 1, 3, 5, 7. α_iso rises monotonically with
size; the gap does not, and neither tracks β_HRS.

### 5.6 What is association and what is cause

The evidence supports **associations**: the two-channel picture, the sign of the gap–ρ and
size–amplitude relations, the first-order size of the geometry and basis effects. It does **not**
support a unique cause, because:

1. No descriptor orders the response (|ρ_s| ≤ 0.4 for all of them), and the only perfect correlations
   (size measures with carbon count) are trivially collinear.
2. The descriptors themselves are not protocol-invariant: changing geometry moves β_HRS by up to
   +66 %, changing basis by up to +139 %.
3. The one structural quantity that rank-tracks the response shift perfectly at 6-31G(d) (heavy-atom
   RMSD, ρ_s = −1.0) drops to −0.4 at 6-311+G(d,p) — a four-point correlation that does not survive a
   change of basis is not a mechanism.

What *can* be said is where the response physics sits: in the tensor amplitude, which the framework
sets, modulated by a conversion factor that depends on how the fusion topology splits that amplitude
between the dipolar and octupolar channels.

---

## 6. Limits of the relationship within these four members

1. **Comparisons that the evidence resolves:** 1 < 3, 1 < 5, 7 < 5 in β_HRS; compound_3 octupolar on
   both measures; compounds 1 and 5 J=1-dominated in HRS intensity; 7 < 5 in all eight protocols;
   the refutation of a monotone size law.
2. **Comparisons it does not resolve:** the relative order of 1, 3 and 7; the dipolar/octupolar
   balance of 1, 5 and 7; whether the geometry effect is positive or negative for 5 and 7 (sign flips
   with basis); the absolute magnitude of any β_HRS to better than a factor ~2.
3. **Why:** the protocol sensitivity (1.8–3.3× in β_HRS, 2.5–23× in ρ) exceeds the gaps between
   adjacent members (1.09–1.59×). No amount of re-analysis of the existing tensors can close that gap;
   only a better-converged protocol can.
4. **What would narrow it:** a basis-extrapolated (aug-cc-pVDZ/cc-pVTZ) static Polar series on
   dispersion-corrected minima, with an ensemble average over the soft helical twist. None of these
   was affordable within the resource envelope, and none is claimed here.

---

## 7. Where the numbers live

| content | path |
|---|---|
| Every scalar quoted here (`S1`–`S8`) | `outputs/analysis/report_numbers.json` |
| Consolidated metrics, 33 tensors, 8 protocols | `outputs/analysis/final_metrics.json` |
| Per-protocol table and classification stability | `outputs/analysis/final_summary.json` |
| Amplitude/character split and sign robustness | `outputs/analysis/amplitude_decomposition.json` |
| 2 × 2 basis × geometry design | `outputs/analysis/protocol_design.json` |
| Descriptor associations and character stability | `outputs/analysis/descriptor_link.json` |
| Frequency characterisation | `outputs/analysis/frequency_check.json` |
| Geometry → response link | `outputs/analysis/geometry_response_link.json`, `outputs/analysis/geometry_comparison.json` |
| Primary HRS analysis and self-tests | `outputs/analysis/hrs_analysis_b3lyp_631gd.json` |
| Average-implementation verification | `outputs/analysis/hrs_average_verification.json` |
| Finite-field cross-check | `outputs/analysis/finite_field_beta_validation.json` |
| Structural descriptors and atom maps | `outputs/structures/structures_build_summary.json` |
| Primary / basis / geometry / highest-level logs | `outputs/gaussian/{b3lyp_631gd,sensitivity,optgeom,highlevel}/` |
| Functional series logs | `outputs/gaussian/{pbe1pbe,camb3lyp,sensitivity}/` |
| MMFF and rotated-geometry logs | `outputs/gaussian/polar/` |
| Frequency logs and decks | `outputs/gaussian/freq/`, `outputs/gaussian/decks_freq/` |
| Input decks | `outputs/gaussian/decks*/` |
| Analysis programs and their job records | `outputs/execution_jobs/<job_id>/` |

---

## 8. Limitations, stated plainly

1. **All numbers are protocol-specific.** Per-molecule β_HRS moves by a factor 1.8–3.3 and ρ by a
   factor 2.5–23 across the variants computed. These are sensitivity ranges, not calibrated errors;
   no confidence interval is claimed.
2. **Basis is not converged.** Two double-zeta-quality basis sets; the 6-311+G(d,p) shift is +16 % to
   +139 %. Absolute values would move with a larger basis, and the interaction with geometry is large.
3. **Geometry is not converged either.** Both geometry sets use B3LYP without dispersion, which is not
   a reliable minimiser for stacked aromatics. The frequency check establishes that the geometries are
   minima of *that* functional, not global minima.
4. **One conformer per molecule.** Helical-pitch variation is unsampled; the MMFF-versus-DFT comparison
   indicates it is not negligible (a factor 1.8 for compound_1).
5. **The double-hybrid series uses numerical derivatives.** Analytic PBE0-DH `Polar` produced no Beta
   block even at 96 GB, so PBE0-DH β rests on `Polar=DoubleNumer`; the 96 GB run is a documented
   partial failure.
6. **Four members.** Rank statistics have essentially no power; no quantitative scaling law is claimed,
   and nothing here should be extrapolated to other helicenes.
7. **Finite-field validation is partial.** Only β_ijj components, and only to a few per cent (O(h²)
   truncation).
8. **Static limit only.** No frequency dispersion, no vibronic contributions, no environment. β(0;0,0)
   is not β at an optical frequency, and no conclusion here transfers to a finite-frequency experiment
   without a dispersion calculation that was not performed.