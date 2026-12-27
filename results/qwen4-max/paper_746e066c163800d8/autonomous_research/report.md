# Static hyper-Rayleigh response of four helicenes: structure–response relationship and tensor character

**Paper ID:** paper_746e066c163800d8
**Systems (defined only by the supplied mapped graphs in `data/systems.json`):**
compound_1 (C30H18, [7]helicene, cata-fused), compound_3 (C36H20, 9 rings, 2 peri-internal C),
compound_5 (C48H24, 13 rings, 6 peri-internal C), compound_7 (C52H24, 15 rings, 10 peri-internal C).
All neutral closed-shell singlets, gas phase, zero optical frequency (static limit).

---

## 1. Question and scope

Establish comparable static first-hyperpolarizability responses
β_HRS = √(⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩) for all four molecules, characterize the tensor via its
irreducible J=1 (vector) and J=3 (septor) parts with ρ = ‖β(J=3)‖/‖β(J=1)‖, and formulate a
structure–response relationship, distinguishing what the evidence resolves from what remains
unresolved under demonstrated sensitivity. Out of scope: new derivatives, finite-frequency
response, bulk performance, prescribed torsion grids, unique structural causality.

## 2. Methods (all calculations are managed, observable jobs)

1. **Identity from graphs (RDKit, managed analysis).** The supplied mapped SMILES were parsed,
rings (SSSR) and peri-internal carbons (3-ring membership) counted, and every 3D structure used
below was verified VF2-isomorphic to the supplied graph (bond orders stripped; distance-perceived
C–C < 1.60–1.75 Å, C–H < 1.30 Å, unique H attachment).
2. **3D starts.** ETKDG embedding failed and obabel `--gen3d` produced spurious transannular bonds
for these fully fused helicenes; identity-correct starts were therefore built by a graph-driven
helical ribbon construction (BFS ring-fusion placement, shared-edge fusion twisted 15° per fusion,
spring relaxation) and verified exactly at 1.60 Å.
3. **Pre-optimization:** GFN2-xTB (xtb 6.7.1), `--opt tight`, charge 0, uhf 0.
4. **Geometries + minimum validation:** Gaussian 16 C.01, B3LYP/6-31G(d) `Opt Freq`,
SCF=Tight, Int=UltraFine, `0 1`. All four converged with **no imaginary frequencies**
(lowest modes 35.16 / 40.59 / 28.08 / 21.73 cm⁻¹ for c1/c3/c5/c7).
5. **Static tensor:** Gaussian 16 `Polar` (analytic CPHF, ω=0) with **B3LYP/6-311+G(d,p)** at each
DFT minimum. Convention: **T convention β = ∂²μ/∂E²** as printed by Gaussian (atomic units,
standard orientation); at ω=0 Kleinman symmetry is exact, so the 10 printed K-block components
(xxx, xxy, xyy, yyy, xxz, xyz, yyz, xzz, yzz, zzz) reconstruct the fully symmetric β_ijk.
**Unit conversion: 1 au β = 8.6393×10⁻³³ esu**; β_HRS reported in 10⁻³⁰ esu.
6. **HRS analysis (managed Python).** J=1 part β¹_ijk = (δ_ij b_k + δ_ik b_j + δ_jk b_i)/5 with
b_i = Σ_j β_ijj; J=3 septor β³ = β − β¹ (symmetric traceless, trace verified < 10⁻⁹ au).
Isotropic orientational averages (explicit lab axes Z = instrument axis, X ⊥ Z):
   - ⟨β_ZZZ²⟩ = (2‖β‖² + 3‖b‖²)/35 = ‖J1‖²/5 + 2‖J3‖²/35
   - ⟨β_XZZ²⟩ = (4‖β‖² − ‖b‖²)/105 = ‖J1‖²/45 + 4‖J3‖²/105
   - β_HRS² = (2/9)‖J1‖² + (2/21)‖J3‖², DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩
   An independent 96×96 SO(3) quadrature (Gauss–Legendre in cos β, uniform γ, analytic α, with
   orthonormal-frame assertions) reproduces the analytic averages to < 10⁻¹³ relative for all four
   molecules. (An earlier analysis version had a non-orthonormal lab frame; the analytic
   cross-check exposed it and the corrected version is the one reported.)
7. **Sensitivity variants (compound_1):** (a) `Polar` with 6-31G(d) instead of 6-311+G(d,p) at the
same geometry; (b) 6-311+G(d,p) `Polar` at the GFN2-xTB geometry. These are **robustness screens,
not calibrated error bounds**.

## 3. Results

### 3.1 Comparable static responses (required result 1)

| System | rings / peri C | β_HRS (10⁻³⁰ esu) | ρ = ‖J3‖/‖J1‖ | DR | ‖J1‖ (au) | ‖J3‖ (au) | J=1 share of β_HRS² |
|---|---|---|---|---|---|---|---|
| compound_1 | 7 / 0 (cata) | **2.351** | 0.413 | 7.31 | 557.3 | 230.0 | 93.2% |
| compound_3 | 9 / 2 | **74.05** | 0.967 | 4.38 | 15362.6 | 14856.7 | 71.4% |
| compound_5 | 13 / 6 | **6.097** | 1.010 | 4.23 | 1248.9 | 1260.8 | 69.6% |
| compound_7 | 15 / 10 | **1.564** | 4.052 | 1.76 | 135.5 | 548.9 | 12.4% |

**Ordering: compound_3 ≫ compound_5 > compound_1 > compound_7.** Quantified differences:
c3/c5 = 12.1×, c3/c1 = 31.5×, c3/c7 = 47.3×, c5/c1 = 2.59×, c5/c7 = 3.90×, c1/c7 = 1.50×.
The response is **not monotonic in ring count or π-electron count**: the 9-ring peri-fused c3
exceeds both larger members by an order of magnitude.

**Resolved vs unresolved:** all six pairwise β_HRS orderings survive a uniform relative shift of
the largest demonstrated sensitivity (31%, see §3.3). The smallest gap (c1 vs c7, 1.50×) is the
first that would be at risk under larger-than-demonstrated perturbations. Absolute magnitudes
carry unquantified functional/basis error (single functional, one response basis).

### 3.2 Tensor character (required result 2)

- **compound_1** is clearly vector-dominated (ρ = 0.413): the twisted cata ribbon retains a large
  dipolar/vector response along its helical framework.
- **compound_3 and compound_5** are near-balanced (ρ = 0.967 and 1.010).
- **compound_7** is strongly septor-dominated (ρ = 4.052): its flattened, nearly
  centrosymmetric-like 2D ribbon suppresses the vector part almost completely (‖J1‖ = 135 au).

**Amplitude dominance ≠ intensity contribution.** The isotropic average weights the irreducible
parts differently: β_HRS² = (2/9)‖J1‖² + (2/21)‖J3‖². Hence c7, with only 5.7% of its tensor
amplitude (squared norm) in J=1, still draws 12.4% of its HRS intensity from J=1; conversely c3's
51.7% J=1 amplitude share becomes 71.4% of intensity. DR follows consistently
(7.31 → 4.38 → 4.23 → 1.76; the octupolar-like limit DR → 1.5 is approached by c7).

**Unresolved balance:** the c3-vs-c5 ρ ordering (ratio 1.044) lies far inside the demonstrated
basis sensitivity (ρ shifted +75% for c1 when diffuse functions were removed). Which of c3/c5 is
marginally more septor-like is **not resolved** and is reported as such. Their qualitative regime
(neither strongly vector- nor strongly septor-dominated) is robust.

### 3.3 Sensitivity of the comparisons (required result 3, part 1)

Demonstrated on compound_1 (controlled single-variable changes):

| Variation | Δβ_HRS | Δρ | ρ before → after |
|---|---|---|---|
| 6-311+G(d,p) → 6-31G(d) (basis) | **−31.2%** | **+74.8%** | 0.413 → 0.721 |
| DFT geometry → GFN2-xTB geometry | −0.8% | −4.4% | 0.413 → 0.395 |

Basis set (diffuse functions) dominates; geometry relaxation is minor. Applying the largest
demonstrated shift as a uniform worst-case screen: **all six β_HRS pair orderings are robust;
the c3/c5 ρ ordering is not.** These are sensitivity comparisons, **not calibrated error bounds**;
they were demonstrated on one member and their transferability to the larger peri systems is an
assumption of the screen, not a proven bound.

A further geometrical/numerical sensitivity was encountered directly: the xTB-seeded DFT
optimization of compound_7 first converged to a **collapsed-helix structure with spurious
transannular bonds** (5 degree-4 carbons, inner-rim C–C down to 1.45 Å) that failed the graph
identity check. It was discarded; a direct B3LYP optimization from the graph-verified start
converged to the identity-correct minimum **0.72 E_h lower**. This documents that for the largest
peri-fused member the optimization pathway itself is a sensitivity channel, and that identity
verification (not mere convergence) is essential. Three earlier opt+freq jobs with truncated
decks (a shell header-rebuild bug removed 8 carbons) were detected via atom-count/energy checks,
cancelled, and never used for science.

### 3.4 Structure–response relationship (required result 3, part 2)

Quantified descriptors on the identity-mapped DFT minima:

| System | peri-internal C | mean fusion twist (°) | max ring nonplanarity (Å) | closest nonbonded C–C (Å) |
|---|---|---|---|---|
| compound_1 | 0 | 54.3 | 0.378 | 1.655 |
| compound_3 | 2 | 28.3 | 0.397 | 2.278 |
| compound_5 | 6 | 46.9 | 0.391 | 1.665 |
| compound_7 | 10 | 7.9 | **0.121** | 2.416 |

**Association:** peri-fusion progressively converts the twisted cata ribbon into flatter, more
two-dimensional π systems. The 15-ring c7 is nearly planar per ring (0.121 Å vs 0.38–0.40 Å for
the others) with small fusion twists — a flattened 2D peri-ribbon. This flattening accompanies
suppression of the vector part (‖J1‖: 557 → 15363 → 1249 → 135 au across c1/c3/c5/c7) and growth
of septor character, consistent with the symmetry argument that a flattened, nearly
centrosymmetric-like charge distribution suppresses the dipolar (J=1) response while leaving
octupolar (J=3) channels. The 9-ring c3 combines extended conjugation with **retained helical
twist** and a large vector part, giving the largest β_HRS; size alone does not predict response.

**Association, not isolated cause:** ring count, peri-fusion, helicity and conjugation length
co-vary across these four supplied systems; no controlled structural-perturbation series was
computed (out of scope). The relationship is therefore an associational structure–response
pattern supported by quantified descriptors and symmetry-consistent tensor decomposition, not a
uniquely isolated causal mechanism.

## 4. Conclusions

1. Comparable static β_HRS established for all four with explicit convention (T, ω=0,
   Kleinman-symmetric, standard orientation) and units (1 au = 8.6393×10⁻³³ esu):
   **c3 = 74.05 > c5 = 6.10 > c1 = 2.35 > c7 = 1.56 (×10⁻³⁰ esu)**; all orderings robust to the
   demonstrated sensitivity.
2. Tensor character spans vector-dominated (c1) through near-balanced (c3, c5) to
   septor-dominated (c7); amplitude and HRS-intensity weightings are explicitly distinguished;
   the c3/c5 balance is left unresolved under demonstrated sensitivity.
3. The structure–response pattern links peri-fusion-driven flattening to vector suppression and
   septor dominance, with the twisted 9-ring member as the response maximum; sensitivity effects
   (basis ≫ geometry; optimization-pathway collapse for c7) are documented and are not calibrated
   error bounds.

## 5. Limitations and incomplete work

- Single functional (B3LYP); baseline response basis 6-311+G(d,p); per-member basis convergence
  for c3/c5/c7 not computed (flagged, with recovery condition).
- Static electronic response only; no vibrational/nuclear-relaxation or finite-frequency terms
  (the question requires the static limit; 4556 nm data are not static).
- Gas phase, one (P) enantiomer; β_HRS and ρ are orientation-averaged and enantiomer-independent
  at this level.
- Four-member associational series cannot isolate a unique structural cause (designed derivatives
  or constrained scans are out of scope).

## 6. Evidence and reproducibility

All numbers derive from managed jobs under `outputs/execution_jobs/`; `report/results.json`
carries 46 evidence entries with SHA-256 hashes (Gaussian logs, extracted geometries, HRS
analyses, descriptors, sensitivity comparison, analysis code, and the documented failed
attempts). Key job chains per compound: graph start → GFN2-xTB → B3LYP/6-31G(d) Opt Freq →
B3LYP/6-311+G(d,p) Polar → HRS/J-decomposition analysis; compound_7 uses the direct-from-start
DFT route after the documented collapse. Analytic and quadrature orientational averages agree to
machine precision for every reported tensor.
