# Triplet–S1 electronic connection in four phenanthrimidazole–aryl molecules

**Question.** How can triplet excitation connect to the lowest singlet excited state S1 in
the four supplied molecules at the level of molecular electronic evidence, and how does
aromatic substitution affect that account?

## 1. Short answer

In all four molecules the lowest triplet **T1 is the same physical single excitation as
S1** — same leading orbital promotion in 13 of the 16 method/geometry combinations (8 of 8
at the relaxed T1 geometry), configuration-space overlap 0.38–0.99, five-fragment
hole/particle distance 0.008–0.225 — while the triplets that actually sit within 0.3 eV of
S1 are, apart from three B3LYP cases in An-mP and Py-mP, a *different* excitation. The electronic connection is
therefore a **character match across a spin-forbidden gap**, not a near-degeneracy: the
vertical S1–T1 gap is 0.71–1.62 eV at the S0 geometry and shrinks to 0.41–0.97 eV when S1
is evaluated vertically at the relaxed T1 geometry, above adiabatic T1 energies of
1.73–2.40 eV.

Aromatic substitution acts in two robust ways. It (i) **relocates the S1 destination
density onto the pendant fused aryl** — the pendant share of the S1 particle density rises
from 0.17 (Ph-mP, benzene) to 0.86 (An-mP, anthracene) under CAM-B3LYP and from 0.20 to
0.95 under B3LYP — and (ii) **lowers both S1 and T1** (S1 4.04 → 3.71 eV, T1 2.96 → 2.09 eV
at CAM-B3LYP; adiabatic T1 2.40 → 1.73 eV). It does **not** produce a monotone sequence:
An-mP (anthracene, 14 pendant carbons) is the extremum of every data set, and Py-mP
(pyrene, 16 carbons) lies between An-mP and Na-mP. Fine ordering beyond that, and any
trend in oscillator strength or in the S1–T1 gap, is method dependent and is not claimed.

No rate, kinetic dominance, spin–orbit coupling or device quantity is claimed; none was
computed.

## 2. What was computed, and how

Everything below is a managed-run result: ORCA 6.1.1 native jobs plus Python analysis
programs, all archived under `outputs/execution_jobs/<job_id>/` with the exact input decks
in `outputs/orca_inputs/`.

| Stage | Method | Purpose |
|---|---|---|
| Geometry | `! B3LYP D3BJ def2-SVP RIJCOSX def2/J TightSCF Opt`, RKS for S0 and UKS (M = 3) for T1 | one S0 and one T1 reference geometry per molecule |
| Vertical response (primary) | CAM-B3LYP/def2-SVP, TDA, 20 singlet + 12 triplet roots, NTOs, Loewdin per-MO populations | state energies, oscillator strengths, spatial character |
| Vertical response (cross-check) | B3LYP/def2-SVP, TDA, 12 + 12 roots, same geometry | functional sensitivity |
| Geometry cross-check | both functionals at each molecule's relaxed T1 geometry | separates vertical response from relaxation |
| Analysis | Python/numpy on the ORCA output | fragment decomposition, configuration overlap, criteria, energetics, geometry change |

Molecules (identity files used unmodified, every atom explicit, identity `atom_id` = XYZ
row):

| id | formula | C2-appended aryl | pendant carbons |
|---|---|---|---|
| Ph-mP | C34H24N2 | benzene (phenyl) | 6 |
| Na-mP | C38H26N2 | naphthalene | 10 |
| An-mP | C42H28N2 | anthracene | 14 |
| Py-mP | C44H28N2 | pyrene | 16 |

All four share the phenanthro-imidazole core, an N-(4-methylphenyl) substituent and a
phenylene linker between imidazole C2 and the pendant aryl.

### 2.1 Spatial representation (defined, normalized)

Each molecule is partitioned by graph topology into five fragments: **core** (the fused
phenanthro-imidazole system, 25 atoms), **linker** (the phenylene ring bonded to imidazole
C2, 10 atoms), **pendant** (the fused aryl attached to the linker: 11/17/23/25 atoms),
**n_aryl** (the N-(4-methylphenyl) ring, 10 atoms) and **methyl** (4 atoms). The partition
covers every atom exactly once, hydrogens included.

* Per MO, the Loewdin reduced orbital populations are summed over each fragment and
  normalized by the MO's own printed total (ORCA omits rows below 0.1 %).
* Per state, hole and particle fragment vectors are the weight-averaged sums over the
  printed NTO pairs (singlets) or TDA configurations (triplets), renormalized over the
  resolved pairs. Every state used in a claim has resolved weight fraction 1.000, hole and
  particle sums 1.000.
* `ct_amount = 0.5 · Σ_f |particle_f − hole_f|`; labels use a fixed rule (CT if
  max|net| ≥ 0.35, LE if the dominant hole and particle fragments coincide, else mixed).
  The labels are coarse by construction; the numbers carry the claims.
* Correspondence between spins uses two independent measures: signed configuration overlap
  `O = |Σ_ia c_ia(S1)·c_ia(T1)| / (‖c(S1)‖·‖c(T1)‖)` from the printed TDA amplitudes, and
  the phase-insensitive fragment distance `0.5·(TV_hole + TV_particle)`.

Three pre-declared criteria are applied identically everywhere: **P1** energy proximity
|E(Tn) − E(S1)| ≤ 0.30 eV, **P2** configuration overlap ≥ 0.50, **P3** fragment distance
≤ 0.10.

### 2.2 Validation of the representation

* NTO-based and configuration-based S1 character agree: for every molecule the T1 NTO and
  configuration labels are identical and their fragment distance is 0.000; for S1 the
  distance is 0.003–0.087.
* The separate singlet-only and triplet-containing runs used identical SCF orbitals —
  HOMO/LUMO energies agree to < 1×10⁻⁵ Eh, S1 energies to < 1 meV, and the leading
  configuration and |amplitude| are the same in all four molecules
  (`outputs/analysis/cross_manifold_check.json`). The cross-manifold overlap is therefore
  meaningful.
* All eight optimisations converged with normal termination; T1 ⟨S²⟩ = 2.021–2.040.

## 3. State energies and spatial excitation evidence

Vertical values at each molecule's own S0 geometry (first block) and at its relaxed T1
geometry (second block). "overlap" is T1↔S1; "pendant" is the pendant share of the S1
particle density.

| molecule | functional | geom | S1 / eV | f(S1) | T1 / eV | ΔE(S1−T1) / eV | overlap | pendant |
|---|---|---|---|---|---|---|---|---|
| Ph-mP | CAM-B3LYP | S0 | 4.04 | 1.00 | 2.96 | 1.08 | 0.76 | 0.17 |
| Ph-mP | B3LYP | S0 | 3.53 | 0.99 | 2.74 | 0.78 | 0.95 | 0.20 |
| Ph-mP | CAM-B3LYP | T1 | 3.31 | 1.94 | 2.05 | 1.25 | 0.97 | 0.20 |
| Ph-mP | B3LYP | T1 | 3.02 | 1.86 | 1.92 | 1.10 | 0.99 | 0.22 |
| Na-mP | CAM-B3LYP | S0 | 4.05 | 0.98 | 2.90 | 1.15 | 0.54 | 0.42 |
| Na-mP | B3LYP | S0 | 3.46 | 0.76 | 2.75 | 0.71 | 0.82 | 0.49 |
| Na-mP | CAM-B3LYP | T1 | 3.18 | 1.70 | 1.82 | 1.36 | 0.95 | 0.51 |
| Na-mP | B3LYP | T1 | 2.78 | 1.46 | 1.73 | 1.05 | 0.85 | 0.54 |
| An-mP | CAM-B3LYP | S0 | 3.71 | 0.55 | 2.09 | 1.62 | 0.95 | 0.86 |
| An-mP | B3LYP | S0 | 3.10 | 0.16 | 2.01 | 1.08 | 0.38 | 0.95 |
| An-mP | CAM-B3LYP | T1 | 3.14 | 0.57 | 1.43 | 1.71 | 0.96 | 0.87 |
| An-mP | B3LYP | T1 | 2.70 | 0.43 | 1.43 | 1.28 | 0.68 | 0.91 |
| Py-mP | CAM-B3LYP | S0 | 3.80 | 1.45 | 2.37 | 1.43 | 0.81 | 0.73 |
| Py-mP | B3LYP | S0 | 3.12 | 0.68 | 2.27 | 0.85 | 0.52 | 0.82 |
| Py-mP | CAM-B3LYP | T1 | 3.22 | 1.68 | 1.70 | 1.52 | 0.87 | 0.76 |
| Py-mP | B3LYP | T1 | 2.73 | 1.14 | 1.65 | 1.07 | 0.64 | 0.79 |

Pendant share of the S1 **particle / hole** density (five-fragment normalization):

| molecule | pendant C | CAM-B3LYP S0 | B3LYP S0 | CAM-B3LYP T1 | B3LYP T1 |
|---|---|---|---|---|---|
| Ph-mP | 6 | 0.17 / 0.05 | 0.20 / 0.04 | 0.20 / 0.09 | 0.22 / 0.11 |
| Na-mP | 10 | 0.42 / 0.12 | 0.49 / 0.07 | 0.51 / 0.32 | 0.54 / 0.33 |
| An-mP | 14 | 0.86 / 0.45 | 0.95 / 0.48 | 0.87 / 0.77 | 0.91 / 0.79 |
| Py-mP | 16 | 0.73 / 0.37 | 0.82 / 0.29 | 0.76 / 0.64 | 0.79 / 0.61 |

Two regimes are visible. For Ph-mP and Na-mP the S1 hole stays on the core (hole share
0.75/0.79 at CAM-B3LYP S0) and the excitation is core→linker or core→pendant charge
transfer. For An-mP and Py-mP the hole moves onto the pendant as well (0.45/0.37) and the
excitation is largely pendant-local; at the relaxed T1 geometry this becomes a pendant-local
LE state in both. T1 follows the same pattern (hole on pendant 0.50/0.50 at CAM-B3LYP S0 for
An/Py against 0.07 for Ph-mP).

Neighbouring states were identified explicitly. The singlet S1–S2 gap is 0.15–0.38 eV, S2
never shares S1's character (overlap 0.00–0.10), and no other singlet state in any data set
reaches an overlap above 0.13 with S1. The singlet manifold therefore offers no alternative
character partner for a triplet→S1 account: the only singlet state that resembles T1 is S1
itself. The full inventory of every computed singlet and
triplet state, with its offset from S1, leading pair, overlap and fragment distance, is in
`outputs/analysis/state_inventory.csv` (416 rows).

## 4. The triplet→S1 electronic account, per molecule

The account has three elements: **(a)** an energy placement, **(b)** a character match, and
**(c)** what the neighbouring states do *not* provide. The triplet with the largest
configuration overlap to S1 is T1 in 12 of the 16 method/geometry combinations; the four
exceptions are Na-mP under CAM-B3LYP at S0 (T2, 1.01 eV below S1, overlap 0.56), An-mP
under B3LYP at S0 (T3, +0.04 eV, 0.83) and Py-mP under B3LYP at both geometries (T2,
−0.35/−0.20 eV, 0.59/0.66). In every case the character partner lies far from the group of
states that are merely *close* to S1, which are core-, pendant- or n-aryl-local excitations
with overlaps below 0.23 unless noted.

| molecule | functional | geom | states within 0.3 eV of S1 | nearest in energy (ΔE, overlap) | largest overlap (ΔE) | mean overlap within 0.3 eV |
|---|---|---|---|---|---|---|
| Ph-mP | CAM-B3LYP | S0 | 4 | T7 (0.07 eV, 0.05) | T1 (1.08 eV, 0.76) | 0.10 |
| Ph-mP | B3LYP | S0 | 5 | T4 (0.01 eV, 0.13) | T1 (0.78 eV, 0.95) | 0.11 |
| Ph-mP | CAM-B3LYP | T1 | 3 | T3 (0.17 eV, 0.15) | T1 (1.25 eV, 0.97) | 0.05 |
| Ph-mP | B3LYP | T1 | 3 | T2 (0.08 eV, 0.00) | T1 (1.10 eV, 0.99) | 0.04 |
| Na-mP | CAM-B3LYP | S0 | 6 | T8 (0.04 eV, 0.00) | T2 (1.01 eV, 0.56) | 0.06 |
| Na-mP | B3LYP | S0 | 4 | T5 (0.10 eV, 0.00) | T1 (0.71 eV, 0.82) | 0.17 |
| Na-mP | CAM-B3LYP | T1 | 1 | T3 (0.06 eV, 0.05) | T1 (1.36 eV, 0.95) | 0.05 |
| Na-mP | B3LYP | T1 | 1 | T2 (0.24 eV, 0.45) | T1 (1.05 eV, 0.85) | 0.45 |
| An-mP | CAM-B3LYP | S0 | 7 | T6 (0.03 eV, 0.04) | T1 (1.62 eV, 0.95) | 0.03 |
| An-mP | B3LYP | S0 | 4 | T3 (0.04 eV, 0.83) | T3 (0.04 eV, 0.83) | 0.37 |
| An-mP | CAM-B3LYP | T1 | 3 | T3 (0.04 eV, 0.00) | T1 (1.71 eV, 0.96) | 0.08 |
| An-mP | B3LYP | T1 | 2 | T2 (0.06 eV, 0.63) | T1 (1.28 eV, 0.68) | 0.52 |
| Py-mP | CAM-B3LYP | S0 | 8 | T8 (0.00 eV, 0.13) | T1 (1.43 eV, 0.81) | 0.04 |
| Py-mP | B3LYP | S0 | 4 | T3 (0.06 eV, 0.47) | T2 (0.35 eV, 0.59) | 0.30 |
| Py-mP | CAM-B3LYP | T1 | 3 | T3 (0.01 eV, 0.07) | T1 (1.52 eV, 0.87) | 0.03 |
| Py-mP | B3LYP | T1 | 1 | T2 (0.20 eV, 0.66) | T2 (0.20 eV, 0.66) | 0.66 |

**Ph-mP.** S1 is a core→core/linker charge-transfer state (hole core 0.79, particle core
0.41 + linker 0.36). T1 shares its leading promotion (120→121, weight 0.86 in S1, 0.74 in
T1) and its fragment pattern (distance 0.036); the overlap is 0.76 under CAM-B3LYP and 0.95
under B3LYP, and 0.97/0.99 at the relaxed geometry. The four–five triplets within 0.3 eV of
S1 are core-local π→π* states (T7, T5, T4) and an n-aryl-local state (T6) with overlaps
0.00–0.23. The structural response is also consistent: the C2–linker bond contracts by
0.075 Å on triplet formation, the largest of the four molecules, and the linker carries the
largest heavy-atom displacement (0.33 Å).

**Na-mP.** S1 is core→pendant charge transfer (hole core 0.75, particle pendant 0.42 +
linker 0.25). Under CAM-B3LYP the T1 leading promotion differs (132→134 vs 133→134), yet
the fragment character is still similar (distance 0.22) and the overlap 0.54; under B3LYP
the two states share the leading promotion outright (overlap 0.82), and at the relaxed
geometry the overlap is 0.95. Here the two criteria genuinely disagree at the S0 geometry,
and this is the one molecule where the CAM-B3LYP/B3LYP pair indicator changes. The triplets
near S1 are again core- or pendant-local singlets of the same manifold (T8, T7, T6, T9,
T10, T5; overlaps ≤ 0.22).

**An-mP.** S1 is a pendant-centred excitation (particle pendant 0.86, hole split core 0.45 /
pendant 0.45). T1 shares the leading promotion 146→147 (weight 0.89 in S1, 0.51 in T1) and
the fragment pattern (distance 0.070); overlap 0.95 at CAM-B3LYP S0 and 0.96 at CAM-B3LYP
T1. The B3LYP S0 value is only 0.38 — but the fragment distance there is 0.015, i.e. the two
states are spatially almost identical and the low overlap comes from the shared secondary
pair 145→147 entering with opposite sign. This is exactly why overlap is never used alone.
An-mP is also the one molecule where a genuinely near-degenerate character-matched pair
appears: under B3LYP, T3 at +0.040 eV has overlap 0.83 with S1 and the same fragment pattern
(distance 0.10). Under CAM-B3LYP no such state exists — the seven triplets within 0.3 eV
have mean overlap 0.03.

**Py-mP.** S1 is core→pendant charge transfer (hole core 0.50, particle pendant 0.73). Its
leading promotion is 152→153; T1's is 151→153, but the two share 152→153 and 151→154 and the
overlap is 0.81 (0.52 under B3LYP, 0.87/0.64 at the relaxed geometry) with fragment distance
0.10. The eight triplets within 0.3 eV of S1 (down to T8 at −0.002 eV) are pendant-local
excitations with mean overlap 0.04; the largest overlap among them is 0.13.

**What this establishes, and what it does not.** The evidence establishes that in every
molecule there exists a triplet state — T1 — whose electronic wavefunction is the same
single-excitation pattern as S1, separated from it by a spin-forbidden gap; and that the
states which *are* close in energy to S1 are different excitations. That is the electronic
prerequisite for a triplet→S1 route. It does **not** establish a rate, a dominant pathway or
even that the route is fast: spin–orbit coupling matrix elements, vibrational overlap and
dynamics were not computed, and the size of the gap (0.7–1.7 eV) is only an energetic
obstacle, not a rate.

## 5. Energy scales kept separate

| molecule | ΔE(S1−T1) vertical, CAM-B3LYP | vertical, B3LYP | adiabatic T1 (B3LYP-D3BJ) | E(T1,min)→S1 vertical, B3LYP |
|---|---|---|---|---|
| Ph-mP | 1.08 | 0.78 | 2.40 | 0.62 |
| Na-mP | 1.15 | 0.71 | 2.37 | 0.41 |
| An-mP | 1.62 | 1.08 | 1.73 | 0.97 |
| Py-mP | 1.43 | 0.86 | 1.96 | 0.76 |

The first two columns are pure vertical response at the S0 geometry. The last column adds
the S1 vertical excitation at the relaxed T1 geometry to the adiabatic T1 energy; both terms
come from the B3LYP family, so that column is internally consistent. The CAM-B3LYP
counterpart (0.81–1.41 eV) mixes functionals and is reported in
`outputs/analysis/energy_ledger.json` but not used in a claim. The relaxation lowers the
energy needed to reach S1 from T1 by 0.09–0.30 eV relative to the vertical-at-S0 gap, which
is why the geometry cross-check matters even though the pathway account itself is vertical.

## 6. How aromatic substitution acts

**General relationship (supported).**

1. *Destination density follows the pendant.* The pendant share of the S1 particle density
   rises steeply from the phenyl to the anthracenyl pendant and then falls back for pyrene
   (0.17 → 0.42 → 0.86 → 0.73 CAM-B3LYP S0; 0.20 → 0.49 → 0.95 → 0.82 B3LYP S0), with
   Pearson r = 0.94 against the pendant carbon count in each of the four data sets. The S1
   hole moves onto the pendant in the same direction, turning the excitation from
   core→pendant charge transfer into a pendant-local excitation.
2. *Energies fall as the conjugated system grows.* S1 falls 4.04 → 3.71 eV and T1 2.96 →
   2.09 eV (CAM-B3LYP S0), S1 3.53 → 3.10 eV and T1 2.74 → 2.01 eV (B3LYP S0), and the
   adiabatic T1 energy 2.40 → 1.73 eV. Pearson coefficients versus pendant carbons are
   −0.66 to −0.94 for S1 and −0.79 to −0.84 for T1.
3. *The correspondence itself is substitution-insensitive.* The T1↔S1 overlap is 0.38–0.99
   and the fragment distance 0.008–0.225 in every molecule and every method; the leading
   promotion is shared in at least one functional for every molecule. Substitution changes
   **which** orbital pair carries the excitation and **where** it sits, not whether the two
   spin manifolds share it.

**Anthracene is the extremum, pyrene is not (revised hypothesis).** An-mP is lowest in S1
and T1, largest in ΔE(S1−T1) (1.62/1.08 eV), smallest in S1 oscillator strength
(0.55/0.16) and most pendant-local in S1 (0.86/0.95) — in *all four* data sets. Py-mP, with
two more pendant carbons, sits between An-mP and Na-mP in T1 energy, ΔE(S1−T1) and pendant
share in all four data sets and in S1 energy in three of the four (it is the highest in the
CAM-B3LYP T1-geometry set). A strict
"larger pendant → more of everything" statement is therefore refuted; the supportable
statement is a trend plus an extremum at anthracene.

**Unsupported fine ordering (explicitly not claimed).**

* *Oscillator strength.* The Pearson coefficient versus pendant carbon count changes sign
  between methods: +0.18 (CAM-B3LYP S0), −0.67 (B3LYP S0), −0.52 (CAM-B3LYP T1), −0.77
  (B3LYP T1). The only robust feature is that An-mP has the smallest S1 oscillator strength
  in all four data sets.
* *ΔE(S1−T1).* +0.84 and +0.83 (CAM-B3LYP S0 and T1) but +0.55 and +0.30 (B3LYP S0 and T1)
  — direction reproduced, strength not.
* *Correlation strength.* n = 4; all coefficients are descriptive. The Ph-mP/Na-mP energy
  ordering is within 0.02 eV and is not resolved.
* *State labels.* "CT" and "LE" recur across molecules and states; they are a coarse
  summary of the fragment vectors and are never counted as independent evidence.

## 7. Functional and geometric sensitivity

* **CAM-B3LYP vs B3LYP.** CAM-B3LYP blue-shifts S1 by 0.29–0.68 eV and T1 by 0.00–0.21 eV,
  i.e. it enlarges the vertical gap — the expected behaviour of a range-separated functional
  on charge-transfer states. The same-pair indicator changes for exactly one of the eight
  geometry-matched comparisons (Na-mP at S0). The B3LYP-only near-degenerate,
  character-matched triplet in An-mP (T3, +0.04 eV, overlap 0.83) and in Py-mP at the T1
  geometry (T2, −0.20 eV, overlap 0.66) is the single most method-dependent finding in this
  work; B3LYP is known to underestimate charge-transfer energies, so this may be an artefact
  and is reported as unresolved rather than promoted to a claim about a real near-degeneracy.
* **S0 vs T1 geometry.** At the relaxed T1 geometry the overlaps are uniformly higher
  (0.64–0.99) and the same-pair indicator holds in all eight combinations, because the
  geometry is already the triplet's own. That is a consistency check, not independent
  evidence for the vertical account.
* **Structure.** On triplet formation the heavy-atom mean displacement is largest on the
  pendant for Na/An/Py (0.29–0.40 Å) and on the linker for Ph-mP (0.33 Å); the C2–linker
  bond contracts by 0.075 Å (Ph), 0.026 Å (Na), 0.002 Å (An) and 0.006 Å (Py), and the
  core/pendant interplanar angle closes by 2–12° (An-mP is the most twisted molecule at
  47°/35°). The structural response thus tracks where the excitation sits.

## 8. Limitations

* Vertical TDA response only — no band maxima, 0-0 energies, emission or solvent. The THF
  1×10⁻⁵ mol/L measurement is context and was not reproduced.
* Two functionals, one valence basis (def2-SVP). Neither functional is a benchmark; the
  B3LYP near-degeneracy in An-mP/Py-mP is unresolved.
* Fragment projection of Loewdin populations resolves *where* density sits at five-fragment
  level only, and inherits ORCA's 0.1 % print threshold.
* Overlap is phase-sensitive; it is always reported with the fragment distance.
* Triplet manifold truncated at 12 roots, singlet at 12–20. The window covers all triplets
  up to at least S1 + 0.5 eV.
* No SOC, Franck–Condon factors, dynamics or rates. The account is electronic support only.
* n = 4 for every substitution correlation.

## 9. Reproduction

```text
code/prep_structures_v5.py      # identity-ordered 3D structures + 5-fragment partition
code/analyze_states.py          # ORCA parser, fragment character, overlap, pathways
code/substitution_trends.py     # per-molecule trends (superseded by final_evidence.py)
code/adiabatic_geometry.py      # adiabatic T1 energies, S0->T1 displacement
code/pathway_criteria.py        # P1/P2/P3 criteria, state inventory
code/energy_ledger.py           # vertical/adiabatic/vertical-at-T1 ledger, proximity stats
code/structural_response.py     # fragment displacement, bridge bonds, interplanar angles
code/overlap_decomposition.py   # leading vs secondary overlap contributions
code/cross_manifold_check.py    # singlet-run vs triplet-run orbital consistency
code/final_evidence.py          # consolidated evidence table
code/build_results.py           # report/results.json assembly (SHA256 computed from files)
```

Every ORCA deck is in `outputs/orca_inputs/`, every stdout in
`outputs/execution_jobs/<job_id>/stdout.log`, every derived table in `outputs/analysis/`,
and `outputs/analysis/artifact_index.json` records the SHA256 and job metadata for all of
them. Nine managed jobs failed during pipeline development (three structure-preparation
attempts, one memory-limit ORCA run, five analysis-parser versions); they are recorded as
`CR-F01`–`CR-F09` and contribute no numbers.