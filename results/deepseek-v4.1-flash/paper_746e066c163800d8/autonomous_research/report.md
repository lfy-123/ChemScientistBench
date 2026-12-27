# Static hyperpolarizability and tensor character of four fused-ring hydrocarbons: what the evidence resolves

**Paper:** `paper_746e066c163800d8`
**Scope:** gas-phase, neutral, singlet, static limit (ω = 0) molecular first hyperpolarizability of the four supplied graphs C30H18, C36H20, C48H24 and C52H24. No new derivatives, no finite-frequency response, no bulk or device properties.

---

## 1. Direct answer

For the four supplied molecules the static HRS response is a **comparable-magnitude** quantity
(0.84–1.59 × 10⁻³⁰ esu at the production level), and the informative structure–response relation in this
set is **tensor character, not amplitude**. Two statements survive every electronic-structure setting used:

1. **Irreducible composition.** compound_1 is **J = 1 (dipolar) amplitude dominant**,
   ρ = ‖β(J=3)‖/‖β(J=1)‖ = 0.88 (0.61–0.94 over settings), with 75 % of the HRS intensity carried by J = 1.
   compound_3 is **J = 3 (octupolar) amplitude dominant**, ρ = 6.40 (2.81–7.74), with 95 % of the intensity
   from J = 3. compound_5 is **amplitude-balanced** (ρ = 1.33, 0.88–1.33) but still **intensity-J = 1
   dominant** (57 %) — the concrete case showing that "which irreducible is bigger" and "which irreducible
   dominates the measured HRS intensity" are *different* classifications. compound_7's balance is
   **unresolved** (ρ spans 1.23–68.7): its J = 1 norm collapses to 3.35 a.u. at PBE0/TZVP, so no class is
   assigned rather than choosing a convention.
2. **Orientation of the dipolar axis.** The J = 1 part of a rank-3 tensor is a vector; in the molecular frame
   it lies **along** the molecular long axis for compound_1 (0.0–0.3°) and compound_5 (0.2–1.1°) and
   **almost perpendicular** to it for compound_3 (85.5–88.9°) and compound_7 (86.4–90.0°), in *all* methods.
   This bimodality is the most robust structural signature found.

What is **not** resolved: the amplitude ordering. Only compound_3 > compound_1, compound_5 > compound_1 and
compound_3 > compound_7 keep their sign across all five settings; compound_1 vs compound_7,
compound_3 vs compound_5 and compound_5 vs compound_7 reverse. The PBE0 ordering
compound_5 > compound_3 > compound_7 > compound_1 is therefore a **property of the PBE0 model family**, not
of the molecules, and is reported as such.

Two further results shape the interpretation: the four graphs are **not** a homologous series (only
compound_1 is purely cata-condensed), and at the B97-3c level all four relax to **puckered, locally
near-planar ribbons**, not to wound single-handed helices.

---

## 2. The observable, the tensor convention and the units

**Observable reported.** β_HRS = √(⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩), where ⟨…⟩ is the isotropic average over molecular
orientations and Z, X are *laboratory* axes: Z along the polarization of the fundamental, X a perpendicular
laboratory axis in the detection plane. The average is performed exactly by Gauss–Legendre quadrature over
the ZYZ Euler angles of SO(3) with weights summing to exactly 1 (32 × 64 × 64 nodes), cross-checked against a
300 000-sample quaternion Monte-Carlo (agreement 1 × 10⁻⁴ relative). A single Cartesian component such as
β_zzz, and the "β_total" norm, are **different observables** and are never quoted as the result.

**Tensor convention.** ORCA's `STATIC HYPERPOLARIZABILITY TENSOR` block is the dipole-derivative
(dield-response) convention

  β_ijk = −∂³E/∂F_i∂F_j∂F_k = ∂²μ_i/∂F_j∂F_k,

in atomic units, at zero frequency (no `%freq`/`*freq` keyword, no response keyword implying ω ≠ 0).
Because it is a third derivative of the energy it is symmetric under all six permutations of (i,j,k); this
was verified on the printed numbers (maximum permutation defect 5 × 10⁻⁹ relative to the largest component).

**Unit conversion.** 1 a.u. of β = 8.641251 × 10⁻³³ esu; results in 10⁻³⁰ esu are
β[a.u.] × 8.641251 × 10⁻³. Example: compound_1 at PBE0/def2-TZVPD has
⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩ = 9 466 a.u.², β_HRS = 97.29 a.u. = **0.841 × 10⁻³⁰ esu**.

**Depolarization ratio.** DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩. The denominator is non-zero for all four molecules
(DR between 1.50 and 6.10), so no divergent case arises.

---

## 3. Method and its validation

### 3.1 Electronic structure and geometry

| role | level | purpose |
|---|---|---|
| geometry (production) | B97-3c, ORCA 6.1.1 | all response calculations, all scans |
| geometry (sensitivity) | PBE0/def2-SVP | geometry-effect branch |
| response (production) | PBE0/def2-TZVPD | reported β_HRS, DR, ρ |
| response (sensitivity) | PBE0/def2-TZVP, PBE0/def2-SVP, HF/def2-SVP (all four); CAM-B3LYP/def2-SVP (compound_1) | basis and functional spreads |
| response (torsion) | PBE0/def2-SVP on 35–38° twisted geometries (c1, c3, c5) | torsion sensitivity |
| excited states | PBE0/def2-SVP TD-DFT, 12 roots | optical-gap context |
| vibrations | B97-3c Hessian, compound_1 | minimum character |

Analytic static hyperpolarizabilities in ORCA exist only for SCF-type references. A B3LYP pilot
**failed** (exit 55): *"Third functional derivative of a B88 exchange-containing functional requested …
not available natively with ORCA"*. Native PBE0 was therefore adopted, and a `LIBXC(PBE0)` cross-check
reproduced the native tensor to ~10⁻⁴ a.u., confirming the native analytic path.

### 3.2 The irreducible decomposition, and why the first attempt was wrong

β_ijk is a third derivative of the energy, so it lives in **Sym³(ℝ³)**, dimension 10, which under SO(3)
decomposes as

  Sym³ = D^(J=3) [7] ⊕ D^(J=1) [3] — **each irreducible exactly once**.

An earlier version of this analysis used the 18-dimensional Kleinman space (β_ijk = β_ikj), which
decomposes as J = 3[7] ⊕ J = 2[5] ⊕ **J = 1[3] ⊕ J = 1[3]**: two copies of J = 1 plus a J = 2 block that
the static limit forbids. Any residual non-full-permutation content of the printed tensor leaks into those
extra blocks. That decomposition was **discarded** and rebuilt on Sym³; the earlier ρ values are superseded.

The Sym³ decomposition is implemented with the quadratic Casimir J² = Σ_a M_aᵀ M_a of the rank-3 SO(3)
generators restricted to the 10-dimensional symmetric subspace, and verified as follows.

| test | result | analytic expectation |
|---|---|---|
| β_zzz-only tensor | ⟨ZZZ²⟩ = 0.1428…, ⟨XZZ²⟩ = 0.02857…, DR = 5.0000000 | 1/7, 1/35, DR = 5 |
| ‖J1‖², ‖J3‖² for that tensor | 0.60000, 0.40000 | 0.6, 0.4 |
| pure octupolar β_xyz | ‖J1‖ < 10⁻¹⁶, ‖J3‖ = 2.449490, DR = 1.5000000 | J = 3 only, DR = 1.5 |
| reconstruction error of the projection | ≤ 2 × 10⁻¹⁶ | 0 |
| Sym³ inside the Kleinman space | 1.1 × 10⁻¹⁶ | 0 |

### 3.3 The two closure identities used as the real check

Two analytic identities were used as closure tests on **every** one of the 23 computed tensors:

  (i) ⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩ = (2/9)‖β(J=1)‖² + (2/21)‖β(J=3)‖²,
  (ii) DR(ρ) = (1/5 + (2/35)ρ²) / (1/45 + (4/105)ρ²).

Measured residuals: identity (i) ≤ 3 × 10⁻¹³ relative; identity (ii) ≤ 2.5 × 10⁻¹³. The numerically
recovered per-irreducible weights agree with the analytic values to all printed digits:
J = 1 → 0.20000 (ZZZ), 0.02222 (XZZ); J = 3 → 0.05714 (ZZZ), 0.03810 (XZZ), i.e. exactly
1/5, 1/45, 2/35, 4/105. Because J = 1 enters the orientational average 2/9 = 0.2222 and J = 3 only
2/21 = 0.0952, the J = 3 amplitude overtakes the J = 1 amplitude in the **intensity** only when

  ρ > ρ* = √(7/3) = **1.528**.

This number, not ρ = 1, is the meaningful intensity crossover, and it is the reason compound_5
(ρ = 1.33) is amplitude-J = 3-dominant yet intensity-J = 1-dominant.

---

## 4. Results

### 4.1 Production values (PBE0/def2-TZVPD, B97-3c geometries, gas phase, ω = 0)

| | C30H18 (1) | C36H20 (3) | C48H24 (5) | C52H24 (7) |
|---|---|---|---|---|
| **β_HRS / 10⁻³⁰ esu** | **0.841** | **1.030** | **1.589** | **0.917** |
| β_HRS / a.u. | 97.29 | 119.25 | 183.91 | 106.14 |
| DR = ⟨ZZZ²⟩/⟨XZZ²⟩ | 4.744 | 1.605 | 3.368 | 1.743 |
| ‖β(J=1)‖ / a.u. | 179.10 | 58.72 | 294.59 | 77.39 |
| ‖β(J=3)‖ / a.u. | 156.68 | 375.85 | 390.70 | 322.97 |
| **ρ = ‖J3‖/‖J1‖** | **0.875** | **6.401** | **1.326** | **4.173** |
| HRS share of J = 1, h₁ | 0.753 | 0.054 | 0.570 | 0.118 |
| HRS share of J = 3, h₃ | 0.247 | 0.946 | 0.430 | 0.882 |
| J = 1 axis vs molecular long axis | 0.3° | 85.5° | 0.2° | 90.0° |
| α_iso / a.u. | 357.3 | 539.8 | 622.1 | 720.5 |

### 4.2 Sensitivity: the same quantities across settings

β_HRS (10⁻³⁰ esu):

| setting | c1 | c3 | c5 | c7 |
|---|---|---|---|---|
| PBE0/TZVPD | 0.841 | 1.030 | 1.589 | 0.917 |
| PBE0/TZVP | 0.858 | 1.001 | 1.373 | 0.614 |
| PBE0/SVP | 0.700 | 1.155 | 1.326 | 0.586 |
| PBE0/SVP on PBE0/SVP geometry | 0.840 | 1.593 | 1.307 | 0.658 |
| HF/SVP | 0.374 | 2.104 | 0.535 | 0.983 |
| CAM-B3LYP/SVP | 0.513 | — | — | — |
| PBE0/SVP on 35–38° twisted geometry | 0.601 | 7.029 | 1.632 | — |

compound_3's twisted value (7.03 × 10⁻³⁰ esu) is a factor 6.09 above its quasi-planar value and is
discussed in §4.6; it dominates no other comparison because it is a non-equilibrium single point.

ρ:

| setting | c1 | c3 | c5 | c7 |
|---|---|---|---|---|
| PBE0/TZVPD | 0.875 | 6.401 | 1.326 | 4.173 |
| PBE0/TZVP | 0.762 | 7.736 | 1.141 | 68.731 |
| PBE0/SVP | 0.733 | 3.323 | 0.883 | 1.234 |
| PBE0/SVP on PBE0/SVP geometry | 0.606 | 2.808 | 1.016 | 3.102 |
| HF/SVP | 0.864 | 3.059 | 1.065 | 6.117 |
| CAM-B3LYP/SVP | 0.941 | — | — | — |
| PBE0/SVP on 35° twisted geometry | 0.988 | — | 1.137 | — |

**Per-molecule spread of β_HRS:** c1 2.29×, c3 2.10×, c5 2.97×, c7 1.68×. This demonstrated spread is
larger than every pair difference in the series, which is why the report is built on sign stability rather
than on a single ranking. **It is a demonstrated spread over a finite set of settings, not a calibrated
error bound or confidence interval.**

### 4.3 Which comparisons are resolved

Each molecule pair was classified by the sign of β_HRS(a) − β_HRS(b) in each setting.

| pair | all 5 settings | PBE0 family (4 settings) | verdict |
|---|---|---|---|
| compound_3 > compound_1 | 5/5 | 4/4 | **resolved** |
| compound_5 > compound_1 | 5/5 | 4/4 | **resolved** |
| compound_3 > compound_7 | 5/5 | 4/4 | **resolved** |
| compound_5 > compound_7 | 4/5 (reverses under HF) | 4/4 | PBE0-specific |
| compound_3 > compound_5 | 2/5 (reverses under PBE0) | 1/4 | **unresolved** |
| compound_1 vs compound_7 | 3/5 | 3/4 | **unresolved** |

The nearest-neighbour pairs within the PBE0 ordering (c3/c5, c5/c7) are exactly the ones that flip;
the only PBE0-robust inequalities are those against compound_1 plus c3 > c7.

### 4.4 Tensor character: amplitude versus intensity

| molecule | ρ range over settings | amplitude class | h₁ range | intensity class |
|---|---|---|---|---|
| compound_1 | 0.61–0.94 | J = 1 dominant (**stable**) | 0.72–0.86 | J = 1 dominant (**stable**) |
| compound_3 | 2.81–7.74 | J = 3 dominant (**stable**) | 0.04–0.23 | J = 3 dominant (**stable**) |
| compound_5 | 0.88–1.33 | balanced; straddles 1 (**stable below 1.528**) | 0.57–0.75 | J = 1 dominant (**stable**) |
| compound_7 | 1.23–68.7 | straddles 1.528 by 50× (**unresolved**) | 0.0005–0.61 | straddles 0.5 (**unresolved**) |

compound_5 is the clearest physical statement of the distinction: at PBE0/TZVPD and PBE0/TZVP the
octupolar **amplitude** is the larger one, yet the dipolar part still supplies most of the **HRS intensity**,
because the isotropic average weights J = 1 more heavily.

### 4.5 Geometry: what these structures actually are

Two descriptor families disagreed, so both were audited explicitly.

* Ring–plane angles between fused neighbours are 7.9–11.4° (mean), which naively suggests significant
  inter-ring twist.
* The two-atom fusion dihedral C(inner A)–C(shared)–C(shared)–C(inner B) deviates from planar (180°) by
  only **1.3–2.5°** on average.
* Per-ring planarity RMS is 0.042–0.059 Å, and the whole carbon skeleton is 0.98–1.20 Å RMS out of its
  best-fit plane.

The reconciliation is that the non-planarity is **distributed ring puckering inside a locally near-planar
ribbon**, not coherent inter-ring torsion. Four independent checks support this:

1. **Relaxed scan.** Driving one central fusion dihedral from planar over 35–38° in 6–7 steps with
   everything else relaxed costs 8.6 (c1), 9.1 (c3), 9.7 (c5), 9.9 (c7) kcal/mol, monotonically; the
   quadratic fits give k = 0.0073–0.0086 kcal mol⁻¹ deg⁻² (22–25 kcal mol⁻¹ rad⁻²).
2. **Re-optimisation.** Starting unconstrained from the twisted end point returns to the *same* minimum:
   heavy-atom RMSD 0.00049 Å (c1) and 0.00060 Å (c5); energy differences +9.2 × 10⁻⁵ and
   −6.3 × 10⁻⁵ kcal/mol.
3. **Hessian.** compound_1 has 144 modes, 6 zeros (translations/rotations), **0 imaginary**, lowest real
   mode 45.08 cm⁻¹: a genuine minimum of the B97-3c surface.
4. **PBE0 geometry.** PBE0/def2-SVP optimisation gives heavy-atom RMSD only 0.13–0.28 Å from B97-3c,
   with the same fusion-dihedral statistics.

*This is a statement about the B97-3c (and PBE0/def2-SVP) potential-energy surface, not about the real
molecules.* B97-3c's treatment of inter-ring steric repulsion in helical aromatics is not validated here,
so a wound helix is not excluded — only not supported by these models.

### 4.6 Response versus torsion

At fixed PBE0/def2-SVP, going from the quasi-planar ribbon to the 35–38° twisted geometry changes the
response at the 15–25 % level, with the **sign differing between molecules**:

| | β_HRS(twist)/β_HRS(planar) | ρ planar → twist | J = 1 axis tilt |
|---|---|---|---|
| compound_1 | 0.859 (−14 %) | 0.733 → 0.988 | 0.1° → 15.3° |
| compound_3 | **6.087 (+509 %)** | 3.323 → 0.892 | 88.9° → 12.8° |
| compound_5 | 1.231 (+23 %) | 0.883 → 1.137 | 0.6° → 15.8° |

All three move towards a more balanced tensor and rotate the dipolar axis 13–16° away from the long axis.
compound_3 is not a small perturbation: one torsional coordinate changes its response by a factor of six
and **flips its tensor classification** from octupolar-dominant/across-axis (ρ = 3.32, axis at 88.9°) to
balanced/along-axis (ρ = 0.89, axis at 12.8°). The twisted geometry was verified to be unstrained (maximum
C–C bond 1.463 Å, no bond longer than 1.65 Å), so this is a genuine near-cancellation between large tensor
components, not a corrupted structure. No common torsional trend applies to the set, and the reported
classifications should be read as describing the optimised quasi-planar geometries.

### 4.7 Response versus size, polarizability and gap

α_iso increases monotonically 357 → 540 → 622 → 720 a.u. (c1 → c7) while β_HRS peaks at compound_5, and
β_HRS/α_iso is non-monotonic (2.35, 1.91, 2.55, 1.27 × 10⁻²⁷ esu/a.u.). TD-DFT gives
S₁ = 3.166, 1.670, 1.782, 1.486 eV and HOMO–LUMO gaps 4.14, 1.59, 2.26, 1.81 eV. The Pearson correlation
of log β_HRS with log S₁ over the four molecules is only **−0.37**; the smallest-gap molecule (compound_7)
is not the largest scatterer, and the largest-gap molecule (compound_1) is not the smallest by the margin
the gap ratio would suggest. Gap control is therefore **refuted** for this set (four points: descriptive,
not predictive).

### 4.8 Topology: not a homologous series

| | rings | fusion bonds | ring-adjacency branch points | C/ring | cata-condensed? |
|---|---|---|---|---|---|
| C30H18 (1) | 7 | 6 | 0 | 4.286 | **yes** (C = 4n+2, H = 2n+4, n = 7) |
| C36H20 (3) | 9 | 10 | 4 | 4.000 | no |
| C48H24 (5) | 13 | 18 | 5 | 3.692 | no |
| C52H24 (7) | 15 | 24 | 11 | 3.467 | no |

Only compound_1 is a [7]helicene skeleton; the others are progressively more highly fused and branched.
Any "increasing helicene length" narrative is therefore invalid for this set.

### 4.9 Descriptor association with the tensor-character split

Ten descriptors were tested for separating {c1, c5} (dipolar axis along the long axis) from {c3, c7}
(dipolar axis across it):

| descriptor | c1, c5 | c3, c7 | separates? |
|---|---|---|---|
| all-carbon axial extent / Å | 7.11, 9.73 | 11.13, 11.23 | **yes** |
| compactness R_g/L | 0.449, 0.413 | 0.325, 0.378 | **yes** |
| radial extent / Å | 8.86, 12.08 | 8.71, 10.88 | no |
| in-plane winding / ° | 614, 146 | 46, 12 | (yes, but degenerate for c1) |
| ring count | 7, 13 | 9, 15 | no |
| fusion bonds | 6, 18 | 10, 24 | no |
| branch points | 0, 5 | 4, 11 | no |
| ring-normal dispersion / ° | 22.6, 18.1 | 21.9, 17.2 | no |
| out-of-plane RMS / Å | 1.20, 1.04 | 1.17, 0.98 | no |

The separating descriptors are all measures of **elongation along the long axis**, consistent with the
dipolar axis lying along that axis in the compact pair and across it in the elongated pair. With four
molecules and correlated descriptors — elongation and ring count cannot be disentangled — this is an
**association, not an isolated cause**.

---

## 5. What the evidence does and does not support

**Supported**
* The production β_HRS, DR and ρ values in §4.1, with the machinery validated against analytic limits and
  two closure identities at the 10⁻¹³ level.
* The amplitude-versus-intensity distinction and the crossover ρ* = 1.528 (§3.3, §4.4).
* The J = 1 axis classification (along vs across the long axis), stable in every method **at the optimised
  geometries**; for compound_3 it is conditional on staying near the quasi-planar structure (§4.6).
* The relative sizes of the three error sources: functional ≫ basis ≈ geometry (§5.1).
* That the four graphs are not a homologous series (§4.8).
* That at B97-3c these molecules are puckered near-planar ribbons, not wound helices (§4.5).

**Unresolved**
* The full β_HRS ordering; only three of six pairs are sign-stable (§4.3).
* compound_7's J = 1/J = 3 balance and even its intensity class (§4.4).
* Whether a genuinely wound conformer exists at a higher level of theory (§4.5).
* Which specific structural feature *causes* the tensor-character split (§4.9).

**Refuted / withdrawn**
* That the graphs form a homologous [n]helicene series (I1).
* That the Kleinman 18-dimensional space is the right carrier space (I3) — it contains two J = 1 copies
  and a forbidden J = 2 block.
* That amplitude dominance equals intensity dominance (I5).
* That the optical gap controls the response (I6): r = −0.37 over the four points.

### 5.1 Size of the three sensitivity axes (isolated one at a time)

| axis | variation | effect on β_HRS |
|---|---|---|
| functional | PBE0/SVP → HF/SVP | 0.40× (c5) to 1.82× (c3); reverses c3/c5 |
| basis | SVP → TZVPD at fixed PBE0 and geometry | 0.89× (c5) to 1.57× (c7) |
| geometry | B97-3c → PBE0/SVP at fixed PBE0/SVP | 0.99× (c1) to 1.38× (c3), RMSD 0.13–0.28 Å |
| torsion | planar → 35–38° twisted, one coordinate | 0.86× (c1), 1.23× (c5), **6.09× (c3)** |

The functional axis dominates. A 0.13 Å geometry change producing 20–40 % changes in a third-derivative
property is a direct warning that these responses are governed by near-cancellation between large tensor
components, so both the geometry and the electronic-structure level must be tight for any comparison to be
meaningful.

---

## 6. Files and reproduction

**Deliverables**
* `report/results.json` — machine-readable results: methods, models, research log, executions, measurements,
  findings, evidence with SHA-256, resources, conclusion, incomplete work.
* `report/report.md` — this document.

**Primary data** (`outputs/response/`)
* `c{1,3,5,7}_pbe0_tzvpd.out` — production static β and α (PBE0/def2-TZVPD).
* `c{1,3,5,7}_pbe0_tzvp.out`, `c{1,3,5,7}_pbe0_svp.out` — basis ladder.
* `c{1,3,5,7}_hf_svp.out`, `c1_camb3lyp_svp.out` — functional sensitivity.
* `c{1,3,5,7}_pbe0_svp_onPBE0geom.out` — geometry sensitivity.
* `c{1,3,5}_pbe0_svp_twist35.out` — torsion sensitivity.
* `c{1,3,5,7}_tddft_pbe0_svp.out` — vertical excitation energies and oscillator strengths.
* `c1_freq_b973c.out` — harmonic frequencies.

**Geometries** (`outputs/geometries/`)
`{1,3,5,7}_opt_b973c.xyz`, `{1,3,5,7}_opt_pbe0svp.xyz`, `{1,3,5,7}_scan_twist.xyz`,
`{1,5}_opt_from_twist.xyz`.

**Scans, logs, failure records**
`outputs/scans/c{1,3,5,7}_relaxscanact.dat` (energy profiles),
`outputs/logs/{c1,c5}_{opt_b973c,reopt_from_twist}.log`,
`outputs/failures/{c3_b3lyp_hyperpol_failure,c1_coarse_scan_gstep_failure,c3_coarse_scan_gstep_failure}.log`.

**Analysis outputs and code** (`outputs/`, `outputs/code/`)
* `j_decomposition.json` + `code/j_decomposition.py` — β_HRS, DR, ρ, J-norms, intensity shares, J = 1 axis,
  carrier-space definition, self-tests, closure residuals.
* `consolidated_analysis.json` + `code/consolidated_analysis.py` — ordering robustness, descriptor
  separability, TD-DFT gap context, torsion sensitivity, method spread.
* `scan_analysis.json` + `code/scan_analysis.py` — torsional stiffness and geometry RMSDs.
* `final_evidence.json` + `code/final_evidence.py` — frequencies, plane-twist statistics, re-optimisation.
* `structure_descriptors.json`, `geometry_audit.json`, `beta_full_analysis.json` — topology, geometry audit,
  and the first-pass analysis retained as the Monte-Carlo cross-check record.

All calculations and analyses were run as managed jobs; every job id is listed under
`research_log.trace_references` and every evidence file carries a SHA-256 in `results.json`.

---

## 7. Incomplete work (stated explicitly, not as evidence of non-identifiability)

1. **Reference-quality geometries.** Only B97-3c and PBE0/def2-SVP were compared; a frequency check was
   run for compound_1 only and a re-optimisation test for compound_1 and compound_5 only. Because the
   geometry finding contradicts the expectation of a wound helix, this is the single largest open risk to
   any structural attribution made here.
2. **A response method beyond global hybrids for all four.** Analytic third derivatives are unavailable for
   B88-containing functionals (B3LYP failed); CAM-B3LYP was run for compound_1 alone. This is exactly the
   gap that leaves the compound_3/compound_5 and compound_5/compound_7 orderings open.
3. **compound_7's balance.** ρ spans 1.23–68.7 across defensible settings; no class was assigned rather than
   adopting a convention that would hide the instability.
4. **compound_7's torsion response and a two-coordinate torsion map** were not computed; the twisted
   endpoint for compound_7 was produced only after the response budget had been committed elsewhere. The
   six-fold torsion sensitivity of compound_3 shows that a single-coordinate probe is not sufficient to
   decide which geometry is physically representative.
5. **No sum-over-states decomposition.** TD-DFT supplied energies and oscillator strengths but not the
   transition moment vectors needed to attribute the J = 3 amplitude to specific excited states, so the
   microscopic origin of the octupolar dominance of compound_3 and compound_7 is described, not explained.
6. **compound_5's PBE0 geometry job** converged and wrote its geometry, then error-terminated in a GUESS
   step. The converged geometry was used and is reported; the job is nevertheless recorded as failed.