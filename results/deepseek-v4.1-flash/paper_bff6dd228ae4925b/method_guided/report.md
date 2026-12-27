# Charge-separation destinations in the cis-Pd₂L₂F₂ cages C_P and C_T

**Question.** Which ligand or metal charge-separation destinations are energetically plausible in
C_P = cis-[Pd₂(P)₂(F)₂]⁴⁺ and C_T = cis-[Pd₂(T)₂(F)₂]⁴⁺ under explicit physical references, and how
robust are their relative driving tendencies to the supplied inputs and remaining model uncertainty?

**Short answer.** All four destinations are downhill under the shared reference model:

| cage | channel | ΔG (eV) | E_00 envelope (eV) | calibrated ΔG (eV) |
|---|---|---|---|---|
| C_P | P\* → F | **−0.707** | −0.825 … −0.651 | −0.707 (unchanged) |
| C_P | P\* → Pd | **−0.790** | −0.908 … −0.734 | **−0.241** |
| C_T | T\* → F | **−1.090** | −1.100 … −1.079 | −1.090 (unchanged) |
| C_T | T\* → Pd | **−2.099** | −2.109 … −2.088 | **−1.637** |

The robust statement is about **C_T**: the metal site is the preferred internal electron sink, by
0.55 eV on the calibrated scale (1.01 eV raw), and the supplied input envelope moves that by
±0.01 eV. The **C_P** ligand-versus-metal choice is **not resolved**: the raw route arithmetic
favours Pd by 0.08 eV, the calibrated treatment favours fluorenone by 0.47 eV, and both numbers sit
inside or near the model uncertainty. Fluorenone and Pd are near-degenerate in C_P.

Two caveats carry as much weight as the numbers. First, "Pd destination" is an **orbital**
description in C_T, not a clean Pd(I) species: only 0.40 of the added spin lands on Pd. Second, the
computed cage HOMO–LUMO gaps (1.29 eV and 0.20 eV) are far below the supplied optical gaps
(2.74 and 2.88 eV), so the four-channel frame assumes a locally excited P\*/T\* state that was not
verified. Nothing here establishes kinetics.

---

## 1. What was built and how

### 1.1 Ligands

The three identities were rebuilt from the atom-mapped SMILES in `computational_route.md`
(`code/01_ligands.py`) and checked against the stated formulas: P = C₂₇H₁₇N₃S (48 atoms),
T = C₄₇H₃₉N₃O (90 atoms), F = C₂₃H₁₄N₂O (40 atoms). Each was relaxed with GFN2-xTB
(tblite 0.4.0 through ASE 3.29.0); the resulting minima are `code/native/P_global_min.xyz`,
`T_global_min.xyz`, `F_global_min.xyz`.

A restraint-free conformer search (42 / 48 / 32 converged structures, `code/05_conformer_envelope.py`,
`outputs/ligand_envelope_summary.json`) established the accessible N···N spans:

* **P**: 18.17 – 18.96 Å within 5.8 kcal mol⁻¹ — essentially rigid.
* **T**: 17.15 – 22.64 Å within 20.9 kcal mol⁻¹ — flexible, but never short.
* **F**: 13.51 – 14.27 Å within 14.9 kcal mol⁻¹.

No unstrained conformer of P or T comes anywhere near the ~14.3–14.6 Å span a lantern of this size
requires. **Both donor ligands must be compressed by 2.4–3.5 Å.** That set the construction strategy
and made a strain analysis mandatory rather than optional.

### 1.2 Cage construction

Rigid placement of four long ditopic ligands between two Pd nodes interpenetrated in every naive
attempt. The working construction (`code/14_cage_bulge.py`) uses each ligand's **body bulge** — the
maximum perpendicular offset of its aromatic body from the N···N chord — as the ordering principle:

1. select, for each ligand, the conformer with the largest bulge at the required chord length
   (P 4.03 Å, T 6.12 Å, F 1.02 Å);
2. place node A and node B at Pd···Pd = 14.0 Å with N radius 2.05 Å, donor strands at azimuths
   45°/135° and acceptor strands at 225°/315°;
3. align each ligand's bulge with the radially outward direction so the long bodies wrap *outside*
   the axis;
4. relax with GFN2-xTB, charge +4 singlet, holding only the eight Pd–N contacts as harmonic
   restraints (k = 0.5 Eh Å⁻² at 2.05 Å).

Both cages converge (`outputs/cage_bulge_report.json`, `outputs/cage_topology.json`):

| | C_P | C_T |
|---|---|---|
| Pd···Pd (Å) | 14.545 | 14.342 |
| Pd–N range (Å) | 1.996 – 2.046 | 2.012 – 2.140 |
| min. inter-ligand contact (Å) | 2.34 (H···H) | 2.38 (H···O) |
| donor body bulge (Å) | 4.03 | 6.12 |
| F body bulge (Å) | 1.02 | 1.02 |
| PdN₄ plane dihedral (deg) | 36.3 | 19.1 |

The last row is the interesting one. Both cages reach the same node separation, but **C_T does it
with nearly coplanar PdN₄ planes while C_P needs 36° of node counter-rotation.** T pays for its
shallower twist by bulging much further (6.1 Å vs 4.0 Å).

Earlier constructors (`cage-build-v1..v3`, `cage-final-build-v1/v2`, `cage-twisted-v1`,
`cage-cylinder-v1`, `cage-helical-v1`, `cage-uff-v3/v4`) are all retained in the job record; they
failed by interpenetration, by leaving Pd–N contacts unsatisfied, or (for UFF) because RDKit's UFF
parameter set has no Pd entry.

### 1.3 Ligand strain inside the cage

Constraint-based strain protocols failed repeatedly (section 6), so strain was measured **without any
constraint**. Each ligand is cut out of the relaxed cage with its coordinates frozen, both pyridyl N
are capped with H at 1.01 Å toward Pd, and the GFN2 energy is compared with the minimum of the
*identically capped* free ligand (fmax 0.01 eV Å⁻¹). Validation: releasing the frozen fragment
recovers the same energy to within 0.02 eV, so the number is a genuine strain and not an artefact of
the cut (`code/25_ligand_cage_strain.py`, `code/29_strain_diag.py`,
`outputs/ligand_cage_strain.json`, `outputs/strain_diagnostic.json`).

| ligand | free span (Å) | in-cage span (Å) | strain (eV) | strain (kcal mol⁻¹) |
|---|---|---|---|---|
| P1 / P2 in C_P | 18.168 | 15.336 / 15.299 | 0.486 / 0.551 | 11.2 / 12.7 |
| F1 / F2 in C_P | 14.228 | 13.509 / 13.561 | 0.772 / 0.564 | 17.8 / 13.0 |
| T1 / T2 in C_T | 17.208 | 14.795 / 14.814 | 0.802 / 0.846 | 18.5 / 19.5 |
| F1 / F2 in C_T | 14.228 | 13.790 / 13.868 | 0.963 / 0.789 | 22.2 / 18.2 |

**Totals: 2.37 eV (C_P) and 3.40 eV (C_T).** The ligands survive the compression — the residual
forces at the frozen geometry are ~1 eV Å⁻¹ RMS, dominated by 0.05–0.06 Å shortening of the
pyridyl N–C bonds — which is why a physically sensible cage exists at all. But the compression is
real and large.

Because all four ligands are present in both the neutral and the charge-separated states, this strain
**largely cancels in the within-cage ligand-versus-metal comparison**. It does **not** cancel in the
C_P-versus-C_T comparison, where the 1.03 eV strain difference is the same size as the driving-force
differences being discussed.

---

## 2. Electronic structure of the intact cages

r2SCAN-3c / CPCM(acetonitrile) single points (ORCA 6.1.1, DefGrid3, TightSCF) on the unchanged
GFN2 geometries; fragment-resolved Löwdin reduced orbital populations per MO over the five fragments
(Pd, donor₁, donor₂, F₁, F₂). All eleven ORCA jobs terminated normally, SCF converged in 13–51 cycles.

### 2.1 Donation is ligand-centred in both cages

| | C_P | C_T |
|---|---|---|
| HOMO index / energy | MO 405 / −5.042 eV | MO 539 / −4.516 eV |
| HOMO composition | 28.6 % P1 + 2.1 % P2 π, **0 % Pd** | 2.8 % T1 + 25.9 % T2 π, 0.1 % Pd |
| HOMO−LUMO gap | 1.293 eV | 0.197 eV |

The C_P HOMO is phenothiazine π (the N-methylphenothiazine donor); the C_T HOMO is
triarylamine/fluorene π (the 4-methoxyaniline-centred donor). Neither has any metal character, so
ground-state donation is a ligand property in both cages and the supplied oxidation potentials are
being assigned consistently with the calculation.

The 0.53 eV higher HOMO of C_T is a real substituent effect: the free-ligand orbital gaps are nearly
equal (P 2.53 eV, T 2.34 eV) and both ligands are fluorenone-bridged in the same way, so this is the
better donor strength of the triarylamine centre, not a size artefact.

### 2.2 Acceptance is *not* the same orbital in the two cages

This is the central electronic finding.

**C_P** — the LUMO (MO 406, −3.750 eV) is **fluorenone π\*** (20 % F2, 1 % F1, 1 % Pd). The
Pd-dominated level is a *higher* virtual, MO 409 at −3.283 eV with 33 % Pd, **0.47 eV above the
LUMO**.

**C_T** — the LUMO itself (MO 540, −4.319 eV) is **45 % Pd**. The fluorenone-dominated virtual is
MO 542 at −3.772 eV, **0.55 eV above** the Pd level.

So the two cages have opposite orbital orderings by construction of their donor strengths, and the
Pd level differs between them by **1.04 eV** (−3.283 vs −4.319 eV) while the donor HOMOs differ by
only 0.53 eV. The cage-to-cage contrast is carried by the metal acceptor.

Part of that is geometric. The isolated [Pd(py)₄]²⁺ PdN₄ model has its Pd-dominated LUMO at
−4.815 eV; stretching two Pd–N bonds from 2.05 to 2.30 Å raises it by 0.27 eV
(`outputs/orca_out/Pdpy4.out`, `Pdpy4d.out`). C_T has the *longer* Pd–N bonds and yet the *lower*
Pd level, so the dominant term cannot be the Pd–N distance — the near-coplanar PdN₄ planes of C_T
(19° vs 36°) and the correspondingly stronger Pd d–pyridyl/fluorenone π interaction are the
plausible explanation. This is an interpretation of two structures, not a controlled variation.

### 2.3 Where an added electron actually goes

Separate UKS doublet ΔSCF runs on the one-electron-reduced cages at the same geometries
(`outputs/dscf_summary.json`, `outputs/final_summary.json`):

| | C_P⁻ | C_T⁻ |
|---|---|---|
| attachment energy | −3.577 eV | −4.004 eV |
| ⟨S²⟩ | 0.755 | 0.756 |
| spin on F | **0.940** | 0.432 |
| spin on Pd | 0.037 | **0.396** |
| spin on donor | 0.023 | 0.172 |
| charge δ on F | −0.932 | −0.522 |

In C_P the added electron is essentially pure fluorenone radical anion (94 % of the spin, 0.93 e of
charge); only 2 % of the spin and 0.05 e remain on the phenothiazine ligands. In C_T it is **delocalised** over fluorenone (43 %), Pd (40 %) and T (17 %). The C_T "Pd
destination" is therefore a mixed F/Pd/T state, not a discrete Pd(I) centre — this deserves as much
emphasis as the large driving force that favours it.

---

## 3. The four PET balances

### 3.1 Convention

Exactly as specified in the route:

```
ΔG_PET_model(D* → A) = E_ox(D) − E_red(A) − E_00(D) − E_C      (eV, potentials V vs Fc/Fc+)
E_C = 0.04 eV, positive, subtracted
```

For the metal channel, `E_red_eff[V] = −ε_Pd[eV] − 4.8`, where ε_Pd is the Pd-associated accepting
level. Supplied inputs (`data/system.json`): C_P E_ox = +0.470 V, E_red = −1.600 V (MeCN);
C_T E_ox = +0.340 V, E_red = −1.490 V (DMSO); E_00 = 2.737 eV (P, range 2.681–2.855) and
2.880 eV (T, range 2.869–2.890).

The Pd level used is **not** assumed to be the first unoccupied orbital; it is the virtual with the
largest Pd contribution (MO 409 in C_P, MO 540 in C_T).

### 3.2 Arithmetic

**C_P, P\* → F** (experimental fluorenone-associated reduction)

```
ΔG = 0.470 − (−1.600) − 2.737 − 0.04 = −0.707 eV
```

E_00 at 2.855 eV → −0.825; at 2.681 eV → −0.651.

**C_P, P\* → Pd** (ε_Pd = −3.283 eV → E_red_eff = 3.283 − 4.8 = −1.517 V)

```
ΔG = 0.470 − (−1.517) − 2.737 − 0.04 = −0.790 eV        (range −0.908 … −0.734)
```

**C_T, T\* → F**

```
ΔG = 0.340 − (−1.490) − 2.880 − 0.04 = −1.090 eV        (range −1.100 … −1.079)
```

**C_T, T\* → Pd** (ε_Pd = −4.319 eV → E_red_eff = −0.481 V)

```
ΔG = 0.340 − (−0.481) − 2.880 − 0.04 = −2.099 eV        (range −2.109 … −2.088)
```

### 3.3 The reference-model offset, and why it matters most in C_P

`−ε − 4.8` is a conversion convention, not a measured Pd(II/I) potential, so it carries an unknown
additive offset. That offset can be *measured* on the fluorenone channel, where an independent
experimental cage reduction exists:

```
offset = E_red(exp) − (−ε_F-dominated[eV] − 4.8)
```

* **C_P**, MO 406 at −3.750 eV → −1.050 V predicted vs −1.600 V experimental → **offset −0.550 V**
* **C_T**, MO 542 at −3.772 eV → −1.028 V predicted vs −1.490 V experimental → **offset −0.462 V**

Two important points follow.

First, the offsets are **consistent to 0.088 V** across two chemically different cages, which is good
evidence that the conversion has a roughly constant systematic offset rather than an arbitrary one.
The residual ambiguity on a *differential* comparison is therefore only ±0.044 V.

Second, using the offset turns the raw Pd column into a reference-consistent one:

* C_P: E_red_eff = −1.517 + (−0.550) = **−2.066 V** → ΔG = **−0.241 eV**
* C_T: E_red_eff = −0.481 + (−0.462) = **−0.943 V** → ΔG = **−1.637 eV**

Note the self-consistency check this provides: with the calibrated fluorenone level, C_P's
F-dominated virtual (−3.750 eV) and Pd level (−3.283 eV) are 0.47 eV apart, and the calibrated
ligand and metal driving forces differ by 0.466 eV. In C_T the gap is 0.55 eV and the calibrated
difference is 0.547 eV. **The calibrated treatment reproduces the computed orbital ordering in both
cages**, which is why it is the more defensible statement — and why it is the calibrated column that
overturns the C_P ranking.

---

## 4. Answering the question

### 4.1 Which destinations are plausible

All four, in the weak sense that each is exergonic by more than five times the Coulomb term (the
smallest magnitude is 0.241 eV, six times E_C). But the four are not equally plausible, and the
distinctions differ by cage.

**C_T is decided.** The Pd/PdN₄ site is favoured by 0.55 eV on the calibrated scale (1.01 eV raw).
The supplied E_00 envelope is only 0.021 eV wide and the residual reference uncertainty is 0.044 V,
so no combination of the supplied inputs reverses this ordering. T\* injection into the metal/
fluorenone manifold is the strongly preferred channel.

**C_P is not decided.** The raw route arithmetic puts the Pd destination ahead by 0.083 eV; the
calibrated treatment puts fluorenone ahead by 0.466 eV. That 0.55 eV swing is entirely due to how
the computed Pd reference is placed on the experimental potential scale. The honest statement is
that **in C_P the fluorenone π\* manifold (MO 406/407) and the Pd d level (MO 408/409) lie within
0.5 eV of one another and both are viable destinations**, with fluorenone slightly favoured by the
calibrated arithmetic and by the fact that the actual ΔSCF reduction localises 94 % of the added
electron on fluorenone.

### 4.2 Chemical origin of the difference

The comparison is not "P is a worse donor than T" at the orbital level (0.53 eV) — it is "the Pd
acceptor is 1.04 eV lower in C_T". T's flatter, more strongly conjugated binding geometry
(19° PdN₄ dihedral, 6.1 Å body bulge) stabilises the Pd-dominated virtual far more than P's
36°-counter-rotated, 4.0 Å-bulge arrangement does. The consequence for the cage as a whole is
stark: the C_T HOMO–LUMO gap collapses to 0.20 eV.

### 4.3 Structural accommodation versus thermodynamic feasibility

These are kept separate throughout:

* **Structural accommodation** (what the cage can physically do) is settled: both cages exist as
  intact PdN₄ lanterns with sensible contacts, at the price of 2.37 eV (C_P) / 3.40 eV (C_T) of
  intramolecular ligand strain. This is a *construction* result and is independent of the PET
  arithmetic.
* **Conditional thermodynamic feasibility** (whether the charge-separated state is downhill) is the
  ΔG table. It is conditional on the four supplied inputs and on the reference model, and it says
  nothing about whether the transfer happens.

The two interact only weakly: because the same four ligands are present before and after transfer,
strain cancels within a cage; it enters only in comparing C_P with C_T, where the 1.03 eV difference
is comparable to the effects being discussed.

### 4.4 What is *not* established: kinetics

No electronic couplings, transfer rates, reorganisation energies, branching fractions, lifetimes,
or new spectra were computed, and none are required. **A negative ΔG is a thermodynamic statement
only.** Moreover, two structural facts argue that the real photophysics may not follow the
four-channel picture at all:

* the computed cage orbital gaps (1.29 eV in C_P, 0.20 eV in C_T) are far below the supplied optical
  E_00 (2.74 / 2.88 eV). The cages have low-lying charge-transfer states that the four-channel frame
  does not contain;
* in C_T, the "Pd" acceptor orbital is only 45 % Pd and the reduced state spreads 60 % of its spin
  off the metal.

Establishing whether P\*/T\* survives as a local exciton in the intact cage, and where the electron
actually ends up on ultrafast timescales, is outside this task and was not attempted.

---

## 5. Model assumptions and uncertainties

### 5.1 Quantified

| source | size | effect |
|---|---|---|
| E_00 digitisation/normalisation envelope | ±0.087 eV (P), ±0.011 eV (T) | moves ΔG by 0.17 / 0.02 eV; never changes a sign |
| reference-model offset, differential | 0.088 V spread → ±0.044 V | below the C_T margin, comparable to the C_P raw gap |
| reference-model offset, absolute | ≈ −0.5 V | moves the raw Pd column by ~0.5 eV; **this is what decides C_P** |

The E_00 envelopes are explicitly *not* confidence intervals or total error bounds, and no combined
error bar was constructed from them.

### 5.2 Not quantified (systematic, could be larger)

* **Solvent mismatch.** C_P's inputs are MeCN, C_T's are DMSO, and both calculations use
  CPCM(MeCN). A differential solvent shift of order 0.1 V between the two cages is plausible.
* **N-hexyl vs N-methyl on P.** The P optical/electrochemical data refer to the N-hexyl analogue;
  the computed ligand is N-methyl. The substituent sits on the phenothiazine nitrogen that carries
  the donor lone pair, so this is not negligible — and its size was not computed.
* **Free-ligand optical data applied to the cage.** See 4.4.
* **Constrained geometry as a model, not a minimum.** The target spans are 2.4–3.5 Å shorter than any
  accessible free-ligand conformer; the relaxed cages are GFN2 structures with only eight Pd–N
  restraints, and no DFT relaxation or normal-mode validation was performed.
* **Fragment weights.** Löwdin reduced populations summed per fragment do not sum to unity for
  diffuse virtuals (the C_T LUMO sums to 0.54), so "Pd weight 0.45" means 45 % of the *reported
  fragment population*, not 45 % of the whole orbital.
* **Spin populations.** Mulliken values are basis- and functional-sensitive in absolute terms; the
  qualitative 0.94-vs-0.40 localisation contrast is large enough to survive that, the individual
  numbers are not.
* **The PdN₄ model anion is strongly spin-contaminated** (⟨S²⟩ = 1.43 for a doublet). Its absolute
  attachment energy (−4.62 eV) is not quoted as a result; only the direction and size of the
  Pd–N-stretch shift (0.27 eV) are used.
* **No counterions, ion pairing, or crystal solvent**, by construction of the stated molecular
  systems. For a +4 cation this could shift potentials substantially.

### 5.3 One methodological caution

Ligand strain was evaluated at GFN2-xTB — the same level used to relax the cages. It is internally
consistent, and the release check validates that the frozen-geometry energy is a real strain, but it
was not re-evaluated at the DFT level and it excludes intermolecular (packing) strain, which is not
separable in a single-molecule model.

---

## 6. Rejected approaches (kept for the record)

Several strain protocols were tried and discarded; all jobs remain in
`outputs/execution_jobs/` with their logs.

* **ASE `FixBondLengths` with the tblite calculator** did not hold the N···N distance — every
  "strain" came back as 0.0 (isolated test confirmed the constraint was not applied).
* **Manual force projection** gave hysteretic, path-dependent energies: at a 15.0 Å target an
  approach from above returned a large spurious barrier, while the relaxed-restraint scan recorded
  32.5 kcal mol⁻¹ at 15.24 Å.
* **A 0.25 Å cascade** (`strain-cascade-v2`) died with "SCF not converged in 250 cycles" after 182 s.
* **Harmonic-bias scans v1–v4** and **gradual-constraint scans v1/v2** either returned zero strain or
  never satisfied the constraint. Only `span-pull-v2` produced a usable curve
  (`outputs/span_pull_report.json`); it agrees with the frozen-geometry estimate for F
  (21 kcal mol⁻¹ at 14.08 Å) but is 2–8× larger and non-monotonic for P and T, so it is used only as
  a qualitative upper bracket.
* **UFF assembly** was impossible: RDKit's UFF parameter set has no Pd parameters.

The final strain numbers come from the constraint-free frozen-geometry method of section 1.3, which
has no constraint that can fail to converge and which self-validates through the release check.

---

## 7. Reproducibility summary

**Software.** ORCA 6.1.1 (r2SCAN-3c, CPCM, DefGrid3, TightSCF, RIJCOSX); tblite 0.4.0 (GFN2-xTB)
via ASE 3.29.0; RDKit (ETKDGv3, SMILES parsing); numpy 2.4.6; the ResearchChemBench managed job
layer (`submit_native_job`, `submit_analysis_program`).

**Levels.** Cages: +4 singlet, 178 / 262 atoms, GFN2-xTB relaxation with eight Pd–N restraints
(k = 0.5 Eh Å⁻², 2.05 Å), then unchanged single-point r2SCAN-3c/CPCM(acetonitrile) with
`Print[P_OrbEn]`, `Print[P_ReducedOrbPopMO_L]`, `Print[P_Mulliken]`. Reduced species: UKS doublets at
charge +3 on identical geometries. PdN₄ model: [Pd(py)₄]²⁺, Pd–N 2.05 Å plus a 2.30 Å variant.
Strain: frozen in-cage fragments, two pyridyl N capped with H at 1.01 Å toward Pd, versus the
identically capped free-ligand minimum, fmax 0.01 eV Å⁻¹, 1 eV = 23.060548 kcal mol⁻¹.

**Execution.** 57 managed jobs: 39 succeeded, 18 failed (all failure modes documented in section 6
or in the individual `collection.json` files). All twelve ORCA native jobs terminated normally. Peak
resources per job were 16 cores / 60 GB (C_T single point and its anion); the run stayed within the
48-core / 200-GB task budget by running jobs sequentially.

**Artifacts.** All native inputs, ORCA outputs, analysis programs and job collections are kept at
their original workspace paths and enumerated in `results.json → reproducibility.artifact_index`.
Key entry points: `outputs/cage_bulge_report.json` (construction), `outputs/cage_topology.json`
(fragment maps), `outputs/orbital_analysis.json` (per-MO fragment weights),
`outputs/pet_analysis.json` and `outputs/pet_analysis_calibrated.json` (four channels),
`outputs/dscf_summary.json` (ΔSCF and spin), `outputs/ligand_cage_strain.json` and
`outputs/strain_diagnostic.json` (strain), `outputs/report_numbers.json` (every number in this
report, with units and provenance).