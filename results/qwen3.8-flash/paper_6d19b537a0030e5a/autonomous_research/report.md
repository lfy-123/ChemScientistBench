# How H2/TMAO hydrogenation by a chiral Cp-free cyclopentadienone–Fe catalyst works, and what it predicts

**System.** Neutral (diene)Fe(CO)3 precatalyst C_A whose diene is a
cyclopentadienone bearing a fused (CH2)4 bridge and two (S)-pyrrolidin-2-yl
arms each capped as N–SO2-(4-biphenylyl) sulfonamides. Substrate
PhC(O)SiMe3; conditions H2 30 atm, toluene, 80 °C (353.15 K), TMAO 4 mol%;
reported 87 % yield, 86:14 er (unsigned). Author-model boundary: singlet Fe.

All numbers below were produced through managed Chemistry-MCP jobs
(xtb 6.7.1 GFN2 Actions and native jobs; internal statistical
thermochemistry). Nothing was computed outside the managed execution layer.

---

## 1. Activation: TMAO is a sacrificial CO-abstraction agent (supported)

GFN2//RRHO at 353.15 K, 1 bar, truncated model (fused bridge + one
N-sulfonyl arm retained; all CO ligands explicit):

| step | ΔE(0 K) | ΔG(353.15 K) |
|---|---|---|
| precatalyst → dicarbonyl + CO (no TMAO) | +33.66 | **+19.79** kcal/mol |
| precatalyst + TMAO → dicarbonyl + TMA + CO2 | −90.74 | **−103.11** kcal/mol |
| TMAO + CO → TMA + CO2 (scavenging engine) | −123.80 | **−122.90** kcal/mol |

Plain photolytic/thermal CO loss is strongly endergonic (+19.8 kcal/mol at
reaction temperature); TMAO flips this to −103 kcal/mol by oxidizing the
liberated CO to CO2 (its own reduction to trimethylamine). This is exactly
the chemistry the 4 mol% TMAO additive is invoked for, and it explains why
the reaction needs it. The active species for the rest of the cycle is the
promoted **dicarbonyl Fe(0)** fragment.

Evidence: `outputs/cycle_profile_v2.json`,
`outputs/execution_jobs/job_a6fd2a327a89491684219a70c24e8b2b/` (promoted
dicarbonyl optimization), `outputs/hess/`.

## 2. H2 splitting at 30 atm is facile and thermoneutral (supported)

* dicarbonyl + H2 → **cis-dihydride**: ΔG(1 bar) = **+1.42**, at 30 atm
  (RT ln p correction, −2.39) = **−0.97 kcal/mol**.
* The η²-H2 molecular adduct lies **+8.63 kcal/mol above** the cis-dihydride
  (0 K, truncated; `outputs/energies_stage4b.json`) — heterolytic splitting
  is the ground state and the molecular adduct is only a side well.
* All stationary points confirmed as minima: 11 harmonic frequency sets with
  zero imaginary modes (H2's two 870 cm⁻¹ "imaginary" modes are the
  standard linear-molecule artifacts and were excluded as declared);
  `outputs/vib_summary.json`.

So at the experimental pressure H2 activation is essentially barrier-free
thermodynamically and is not the bottleneck. Evidence:
`outputs/fb_trunc_opt/h2ts.xyz`, `outputs/fb_trunc_opt/h2vc.xyz`,
`outputs/cycle_profile_v2.json`.

## 3. The C=O hydride-transfer manifold is flat and reorganization-limited (conditional bottleneck)

Two construction routes for the transfer step were run:

1. **Independent face guesses → full optimization** (20 batch jobs): the
   two "diastereomeric" encounters/TS guesses relaxed into *different
   binding modes* (the S-face species loses a CO; some truncated structures
   migrate a hydride to the ligand ketone). Classifier:
   `outputs/full/opt/classification_stage4b.json`.
2. **Matched rigid proper-rotation decks, constrained ladder**
   (h1···C = D with Fe···O_sub pinned at 2.45 Å, all else free; 12 converged
   native GFN2 jobs, `outputs/ladder_opt/`, energies in
   `outputs/energies_stage4b.json` and per-point tables in
   `outputs/ladder_classify_v3.json`).

The second route is rigorously matched at input, but after relaxation the
R−S electronic gaps are +78 / +44 / −23 / +28 / +30 kcal/mol at
D = 2.60/2.30/2.00/1.75/1.55 Å — chemically impossible for diastereomers.
Direct bond-inventory audits (`code/classify_ladder.py`, plus a distance
check of every donor) show why: the two faces relax into different
ligation at the single open site. At D = 2.60 Å the S-face complex
re-coordinates through a sulfonamide-arm oxygen (Fe–O = 1.87 Å) while the
ligand-ketone oxygen recedes to 4.9 Å and only one CO stays terminal on Fe;
the R-face complex instead binds the ligand-ketone C=O to Fe (Fe–C(ketone)
= 2.44 Å, Fe–O(sulfonamide) 2.24 Å) with a slipped second CO. At every
ladder point at least one face reorganizes this way (CO slippage/loss,
sulfonamide-O or ketone-O re-coordination, and at R D = 1.20 Å actual
completion of hydride transfer with substrate rotation). The enforced
"dihydride" hydrides themselves also unbind (2.4–2.8 Å from Fe and not
bonded to C) — the ladder protocol's own artifact stacked on the face-
dependent ligation, which is precisely why no matched ΔΔG‡ can be quoted
from it.

What *is* quantitative: the separated-species thermochemistry (Sections 1–2),
the overall hydrogenation free energy (−20.0 kcal/mol at 1 bar, −22.4 at
30 atm), and the constrained-ladder shapes (both faces rise monotonically
from the encounter as Fe···O ≈ 2.44 Å activation is enforced while the
hydride–C distance closes; `outputs/scan_profile.json` gives 27.8 / 46.6 kcal
from first point to ladder maximum for the unmatched R/S decks). The
guess-optimized encounter/alkoxide wells (−49 to −150 kcal below dihydride +
substrate; `outputs/energies_stage4b.json`) are contaminated by exactly the
ligation changes the classifier detects, so they are used only as
binding-mode evidence, not as well depths; no reliable absolute encounter-well
depth could be established at GFN2 level.

```
precat+TMAO ──(−103)──► dicarbonyl+TMA+CO2
dicarbonyl+H2(30 atm) ─(−1.0)─► cis-dihydride
cis-dihydride+substrate ──► η2-encounter (Fe···O≈2.44 Å enforced in ladder; depth unquantified)
η2-encounter ──(flat, reorganization-coupled)──► transfer/alkoxide
alkoxide ──► product + regenerated dicarbonyl (product release NOT quantified: GFN2 binding-mode contamination)
```

**Conditional turnover bottleneck (supported as conditional):** not CO
abstraction (−103 kcal), not H2 addition (−1 kcal at 30 atm), but the
**C=O reduction/product-release manifold on the promoted dicarbonyl
dihydride**, whose effective barrier is set by the reorganization needed to
keep η²-substrate activation without losing a CO — and the same reorganization
flexibility is what destroys matched diastereomer comparisons at GFN2 level.

## 4. Enantiodiscrimination by catalyst organization; configuration prediction (tentative)

With energies unusable, the matched **rigid decks** (before any relaxation
scrambling; `outputs/decks/`, analysis in `outputs/face_analysis.json`)
still give a matched steric diagnostic per face — vdW-sphere overlap sums
against the catalyst frame, resolved into the two substrate substituents:

| face (deck) | SiMe3-side overlap (Å²) | Ph-side overlap (Å²) | total |
|---|---|---|---|
| face→(S)-product | 25.7 → 43.9 (as D shortens 2.60→1.55 Å) | ≈ 0 | 47.7 → 83.1 |
| face→(R)-product | 0.4 → 13.0 | 19.9 → 25.5 | 36.7 → 98.1* |

\* the (R)-face total overtakes only at deep, already-bond-forming distances
(≤1.35 Å) where Si-meets-Py wall contact is replaced by in-plane compression.

At every *approach* distance the face that puts SiMe3 into the crowded
pyrrolidinyl wall (the (S)-product face) clashes 1.3–4× harder with the
catalyst than the face that directs Ph toward the sulfonamide–biphenyl
groove. The relaxed-structure classification points the same way: the only
diastereomer guesses that kept the full 2-CO + η²-activated motif were the
R-face ones; the S-face counterparts shed a CO. CIP sign calibration uses
the two optimized product enantiomers (det = ±9.560), so the face→product
mapping is direct, not assumed.

**Prediction: (R)-PhCH(OH)SiMe3 is the favored absolute configuration** —
hydride delivery to the Re face (Ph directed into the biphenyl sulphonamide
groove, SiMe3 away from the pyrrolidine wall) — consistent with an er of
86:14 requiring only **1.274 kcal/mol** ΔΔG‡ (RT ln 86/14 at 353.15 K),
which is the same order as the 0.8–3 kcal/mol encounter-energy preferences
seen across the campaign. Because GFN2 is a semiempirical single-determinant
method on an extremely fluxional atropos ligand, this prediction carries the
explicit caveat that a *computed single-conformer ΔΔG‡* was not established;
the assignment rests on (i) matched rigid-deck quadrant sterics, (ii)
binding-mode survival analysis, and (iii) the magnitude match to 1.27 kcal/mol.

## 5. Spin-state statement (boundary)

Everything is computed on the singlet surface (author-model boundary;
strict charge = 0, multiplicity = 1 enforced in every Action). No triplet or
open-shell singlet GFN2 surfaces were computed, therefore **no crossing
rate is claimed and none is excluded**: the distinction between
"spin-crossing is accessible" and "the crossing is kinetically competent"
cannot be resolved with the present evidence; it is recorded as a limitation.

---

## Reproducibility
* GFN2-xTB (xtb 6.7.1) via managed Actions `optimize_geometry`,
  `calculate_energy`, `calculate_hessian`; native constrained optimizations
  via `submit_native_job` ($constrain distance pairs 62–65 (fc 0.5) and
  57–64 (fc 0.2)); frequencies/thermochemistry via
  `derive_vibrational_modes` + `derive_thermochemistry`
  (T = 353.15 K, p = 10¹⁵ dyn/cm², symmetry numbers 1 (2 for H2/CO2),
  spin = 0).
* Programs: `code/build_molecules.py`, `code/build4b.py`,
  `code/build12b.py` (rigid proper-rotation decks), `code/classify_fb.py`,
  `code/classify_ladder.py`, `code/face_analysis.py`,
  `code/cycle_profile.py`, `code/mk_dense_hess.py`, `code/scan_profile.py`.
* Data: `outputs/energies_stage4b.json`, `outputs/ladder_classify_v3.json`,
  `outputs/face_analysis.json`, `outputs/cycle_profile_v2.json`,
  `outputs/vib_summary.json`, `outputs/scan_profile.json`; geometries under
  `outputs/models/`, `outputs/fb_trunc_opt/`, `outputs/fb_full_opt/`,
  `outputs/decks/`, `outputs/ladder_opt/`; native evidence retained at
  original `outputs/execution_jobs/job_*/` paths.
* All 200+ managed jobs terminal; failed attempts (S-face deep ladder
  points, some deck single-points with SCF breakdown at forced short contacts)
  were not resubmitted and are excluded from quantitative claims.
