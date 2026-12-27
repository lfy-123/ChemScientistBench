# Structure–Response Relationship for Four Supplied Helicenes: Static HRS and Tensor Character

## Direct answer

Using gas-phase neutral singlet B3LYP-D3BJ/def2-SVP geometries and analytic static (ω = 0)
first-hyperpolarizability tensors from ORCA 6.1.1 (LibXC B3LYP, CPSCF), with the defined
isotropic observable β_HRS = √(⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩), the four supplied helicenes give:

| molecule | formula | benzene rings | β_HRS (10⁻³⁰ esu) | ρ = ‖β(J=3)‖/‖β(J=1)‖ | DR | α_iso (Å³) |
|---|---|---|---|---|---|---|
| compound_1 | C30H18 | 7 | 0.711 | 0.83 | 4.96 | 49.0 |
| compound_3 | C36H20 | 9 | 1.135 | 3.77 | 1.80 | 74.7 |
| compound_5 | C48H24 | 13 | 1.211 | 0.89 | 4.67 | 86.8 |
| compound_7 | C52H24 | 15 | 0.494 | 1.15 | 3.79 | 101.0 |

**Resolved ordering by β_HRS** (all six pair differences exceed the demonstrated 0.5 % tensor
noise by factors of 4.5–61×, so all comparisons are numerically resolved):

compound_5 (1.211) > compound_3 (1.135) > compound_1 (0.711) > compound_7 (0.494)

**Structure–response relationship established within this four-member family:**

1. **β_HRS does not scale with framework extension.** The polarizability grows monotonically
   with size (α_iso: 49.0 → 74.7 → 86.8 → 101.0 Å³, strictly following the ring count
   7 → 9 → 13 → 15), but β_HRS is non-monotonic: it rises from compound_1 to compound_3/5 and
   then falls by a factor of 2.45 to compound_7 — the largest molecule has the weakest static
   first hyperpolarizability. Framework extension alone (more fused rings, larger conjugated
   π system) predicts the linear polarizability but *not* the hyperpolarizability in this series.

2. **Tensor character, not amplitude, tracks the non-monotonicity.** The dipolar/octupolar
   balance ρ = ‖β(J=3)‖/‖β(J=1)‖ is what distinguishes the members:
   - compound_1 and compound_5 are dipolar-dominant (ρ = 0.83, 0.89; dipolar squared-norm
     fraction 0.59 and 0.56) with strongly Z-polarized HRS intensity (DR ≈ 5.0, 4.7; ZZ
     intensity fraction 0.83, 0.82).
   - compound_3 is decisively **octupolar** (ρ = 3.77; octupolar squared-norm fraction 0.93;
     DR = 1.80, ZZ fraction 0.64) — the only member whose tensor-amplitude dominance sits in
     the J = 3 sector, and it carries the largest absolute octupolar norm ‖β(J=3)‖ = 394.7 a.u.
     (2.4–4.1× the other members).
   - compound_7 is nearly balanced but slightly octupolar-leaning (ρ = 1.15; dipolar fraction
     0.43), with the *smallest* absolute amplitude in both sectors (‖β(J=1)‖ = 96.8,
     ‖β(J=3)‖ = 111.7 a.u.).

3. **Geometry connects the two regimes.** The optimized structures show compound_1 as a compact
   single helix (terminal-ring interplanar angle 28.1°, pitch 4.80 Å), compound_3 as an
   extended, more open helical framework (pitch 8.29 Å) whose near-planar terminal rings
   (22.4°) support a strongly 2D-like (octupolar) charge-displacement tensor, and compound_5/7
   as progressively larger multi-ring frameworks (pitches 7.94/8.70 Å) with compound_7 the most
   twisted-symmetric (terminal angle 15.6°) — a geometry that combines high polarizability with
   strong internal cancellation of the dipolar sector. The supported physical picture: β_HRS in
   these hydrocarbon helicenes is governed by the interplay of helical pitch/terminal-ring
   orientation with (a) the size-driven growth of each sector and (b) symmetry-driven
   cancellation; α responds to size alone, β does not.

**What the evidence does and does not resolve:**
- Resolved: the full ordering of β_HRS; the octupolar classification of compound_3 (ρ = 3.77 is
  far outside any demonstrated numerical spread); the dipolar classification of compound_1 and
  compound_5; the near-balance of compound_7 as *slightly* octupolar-leaning.
- Unresolved: whether compound_7's ρ = 1.15 balance would flip classification under a different
  method/basis (we retain the stated convention rather than reclassifying); a unique causal
  attribution of compound_7's amplitude collapse to one specific geometric feature (pitch, twist,
  or ring fusion pattern are correlated in these four members and no intervention grid is in
  scope). The relationship is an association established within the four supplied members;
  prediction of new derivatives is outside scope.

## Methods, conventions and units

**Hyperpolarizability derivative convention.** ORCA 6.1.1 reports β_ijk as the third
derivative of the total SCF energy with respect to three static electric-field components,
β_ijk = ∂³E_total/∂F_i∂F_j∂F_k, evaluated analytically through CPSCF at ω = 0 (static limit;
4556 nm finite-frequency values would be a different observable). The Kleinman symmetry of the
printed tensor was verified exactly (max pair asymmetry 0.00 a.u. for all four molecules).

**Units.** 1 a.u. of β = 8.6393 × 10⁻³³ esu; β_HRS[10⁻³⁰ esu] = β_HRS[a.u.] × 8.6393 × 10⁻³.
α converted with 1 a.u. = 0.1481847 Å³. β_total or any single Cartesian component is a
different observable and was not substituted.

**Orientational averaging and irreducible decomposition.** The exact isotropic averages were
computed from the raw symmetric β tensor using the exact rank-6 rotational-moment identity
⟨n_a n_b n_c n_d n_e n_f⟩ = (1/105) Σ(15 pairings) Πδ for the doubled (Z) axis, and the
orthogonal-column identity Σ_A⟨b_AZZ²⟩ = ⟨u·u⟩ for the single (X) axis, giving
⟨β_XZZ²⟩ = (⟨u·u⟩ − ⟨β_ZZZ²⟩)/2 by the X/Y symmetry of the two axes orthogonal to Z.
B1² = ‖β(J=1)‖² and B3² = ‖β(J=3)‖² were obtained by exact inversion of the definitional route
relations ⟨β_ZZZ²⟩ = (9/45)B1² + (6/105)B3² and ⟨β_XZZ²⟩ = (1/45)B1² + (4/105)B3², so the
reported norms are exactly consistent with those formulas. The whole averaging pipeline was
validated inside the managed analysis job against a 200 000-orientation Monte Carlo of a
random fully-symmetric tensor (relative deviations 0.17 % and 0.46 %, within MC noise).
ρ is reported as the norm ratio ‖β(J=3)‖/‖β(J=1)‖; the dipolar/octupolar squared-norm
fractions are kept distinct from it, and the HRS intensity contributions (9/45, 6/105, 1/45,
4/105 weighting) are reported separately so tensor-amplitude dominance is not conflated with
the differently weighted orientationally averaged intensity.

**Calculation stages.**
1. Identity: mapped SMILES parsed (all explicit [H:n] kept); bijective atom-map bookkeeping;
   formulas verified C30H18/C36H20/C48H24/C52H24; neutral singlet.
2. Geometry: RDKit ETKDG 3D embedding + MMFF94s relaxation; two members (compound_3,
   compound_7) initially received element-mislabeled XYZ rows (a generation-script bug), which
   was detected by topology verification, corrected, and the affected structures were
   re-prepared through a GFN2-xTB repair optimization before DFT refinement.
3. B3LYP-D3BJ/def2-SVP gas-phase optimizations (ORCA 6.1.1, TightSCF, 12 cores): all four
   converged (RMS gradient ≤ 2.8 × 10⁻⁴, MAX ≤ 1.5 × 10⁻³ Eh/bohr).
4. Static response: single-point LibXC-B3LYP/def2-SVP TightSCF with %elprop Polar+Hyperpol
   (analytic CPSCF), SCF converged in 12–15 cycles.
5. Analysis: exact isotropic averaging, J = 1/J = 3 inversion, DR, α, helical geometry
   descriptors, series comparison and ±0.5 % tensor-noise sensitivity — all as managed
   analysis jobs.

## Evidence links (native inputs/outputs and reproducible analysis)

| item | path |
|---|---|
| supplied identities | `data/systems.json`, `data/problem_facts.json` |
| structure generation program | `outputs/analysis_code/gen_structures.py` (also at `code/gen_structures.py`; job `job_c7bc91d570cb4131bbbe6111a26f07b7`) |
| corrected compound_3/7 inputs | `outputs/xyz_input/compound_3.xyz`, `outputs/xyz_input/compound_7.xyz` |
| xTB repair jobs | `outputs/execution_jobs/job_57f9499e2e364a53b40835973fc13731/`, `job_c6b44e64e42e469fb51e1813dbb914bb/` |
| B3LYP optimization decks/outputs | `outputs/orca_inputs/*_b3lyp_opt*.inp`; jobs `job_cfb468dad35f4e50879af665df2ab410` (c1), `job_672e908ae0364b85a815d0578e276bdb` (c3), `job_f8bb33fe5c864463a585d89291fd2976` (c5), `job_c93f11d54077442caed5a56d8a02d8f0` (c7) |
| optimized geometries | `outputs/structures_final/compound_{1,3,5,7}_b3lyp_def2svp_opt.xyz` |
| static response decks/outputs | `outputs/orca_inputs/*_libxc_b3lyp_polar.inp`; jobs `job_b43b60dff9a04300a2bc06794936a323` (c1), `job_bf1418ed2e1243e9bc22230655181068` (c3), `job_7065f0c762b340e6a4fc7d0ab1ddb5d9` (c5), `job_73546c81389547538bf3905288d0d35b` (c7) |
| raw extracted tensors | `outputs/response_tensors_raw.json` |
| averaging/decomposition program | `outputs/analysis_code/hrs_analysis.py` (also at `code/hrs_analysis.py`; job `job_51ba12088d4f4cfda418e373880e2452`) |
| HRS results | `outputs/hrs_summary.json` |
| moment-identity diagnostic | `outputs/analysis_code/diag_rot.py` (jobs `job_1995e932a7904f01af8ff19bd3168b10`, `job_1f704545b88e43e78bcdddc36bb11ef1`) |
| geometry descriptors | `outputs/helix_geometry_descriptors.json` |
| series/sensitivity program | `outputs/analysis_code/series_analysis.py` (job `job_a182c426f394433182af0d929a16fbee`) |
| series results | `outputs/series_comparison.json` |

## Per-molecule detail (a.u.)

| molecule | ⟨β_ZZZ²⟩ | ⟨β_XZZ²⟩ | B1² | B3² | ‖β(J=1)‖ | ‖β(J=3)‖ | β_HRS (a.u.) |
|---|---|---|---|---|---|---|---|
| compound_1 | 5633.6 | 1136.5 | 23572.6 | 16083.2 | 153.5 | 126.8 | 82.28 |
| compound_3 | 11092.6 | 6177.5 | 10958.2 | 155766.1 | 104.7 | 394.7 | 131.42 |
| compound_5 | 16189.4 | 3467.3 | 65930.9 | 52556.5 | 256.8 | 229.3 | 140.20 |
| compound_7 | 2586.7 | 683.3 | 9370.8 | 12469.9 | 96.8 | 111.7 | 57.18 |

Note how amplitude dominance and HRS-intensity weighting diverge: compound_5 has the largest
dipolar norm (256.8 a.u.) yet compound_3 has the largest octupolar norm; compound_5's larger
dipolar sector contributes to its leading β_HRS through the (9/45) weighting, while
compound_3's octupolar dominance is diluted in the HRS intensity by the smaller (6/105) and
(4/105) weights — which is exactly why β_HRS(ordering) ≠ ‖β(J=3)‖(ordering).

## Sensitivity and limitations

- ±0.5 % relative noise on every β component (400 draws, consistent with TightSCF-level
  tensor stability) changes β_HRS by ≤ 1.7 × 10⁻² 10⁻³⁰ esu (peak-to-peak); every pair
  separation exceeds the combined half-widths by 4.5–61×. This is a demonstrated numerical
  sensitivity, **not** a calibrated confidence interval and not a method error bar.
- The compound_3 vs compound_5 difference (0.076 × 10⁻³⁰ esu, ratio 1.07) is numerically
  resolved but is small; the physical claim "compound_5 ≥ compound_3" rests on the stated
  convention and method and should not be extrapolated to other methods.
- compound_7's balance (ρ = 1.15) is treated per the stated convention as
  octupolar-leaning-but-balanced; no alternative classification convention was introduced.
- Geometry/response associations (pitch, terminal-ring angle, sector cancellation) are
  established on four members; the same four structures make pitch, twist angle and fusion
  topology collinear, so unique causal attribution to any single descriptor is not supported.
- The two replaced geometries (compound_3, compound_7) make the series-level statement
  independent of the initial-generation method for those members only in the sense that both
  xTB-repaired and B3LYP-optimized geometries were verified to retain the mapped connectivity;
  the reported response uses the B3LYP-optimized structures for all four members uniformly.

## Deviations and their effects

- ORCA's native `B3LYP` lacks third functional derivatives for Hyperpol; the LibXC spelling of
  the same B3LYP functional (LibXC ID 402) was used for the response stage. This changes the
  functional implementation, not the definition; geometry was optimized with native B3LYP-D3BJ.
- Two of the four initially generated geometries (compound_3, compound_7) contained mislabeled
  element rows from the structure-generation script; detected by bond-topology verification
  against the mapped graph, and the affected members were re-prepared (corrected element
  labels + GFN2-xTB repair optimization) before DFT. The first compound_3 B3LYP run
  (168 cycles, non-converged) and compound_7 run (228 cycles, non-converged) ran on the
  invalid inputs and were withdrawn; all reported results come from the corrected inputs.
- No frequency-dependent response, solvent, packing, or derivative-family calculations were
  performed, per scope.
