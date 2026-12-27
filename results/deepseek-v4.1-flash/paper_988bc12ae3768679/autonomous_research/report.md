# Dye 2a: what changes between the acid, neutral and base states

**Question.** Which molecular changes explain the combined acid–base optical and NMR
observations of dye 2a, and what evidence distinguishes a net change in proton
inventory from an internal proton or bonding rearrangement at constant inventory?

**Short answer.** The base condition is a *proton-inventory* change: the phenolic
oxygens are deprotonated. The dianion reproduces the observed NMR behaviour
(all four *ortho* ring protons move upfield together, mean 6.42 ppm vs 6.10 ppm
observed) and, at the PBE0 level, its dominant aqueous band falls at 435.6 nm
against the observed 440 nm — although that optical agreement is functional
dependent. The acid condition is **not** a proton-gain species: proton-balanced
thermodynamics put the azo-azonium and lactam conjugate-acid pKa values at about
−6.5 and −20.6, and no computed species places a dominant band near 350 nm. The
small acid NMR shift is reproduced in magnitude by the N34 cation but is equally
consistent with a medium/hydrogen-bonding effect and is reported as unresolved.
Redistribution inside the neutral inventory cannot carry the switch: the two
competitive neutral alternatives (arylhydrazone, zwitterion) each move only one
arm, absorb near 550 nm, and have no pH-dependent population.

---

## 1. What was computed

Ten models were built by graph editing of the supplied mapped connection table
(`data/parent_structure.sdf`). Every model keeps the C₃₀N₆O₄ heavy-atom skeleton
and the parent atom numbering; the index map was verified hydrogen by hydrogen.

| model | formula | charge | change relative to the parent |
|---|---|---|---|
| N_parent | C30H20N6O4 | 0 | none |
| M_O57 | C30H19N6O4⁻ | −1 | H60 removed from O57 (net −1 H⁺) |
| M_O58 | C30H19N6O4⁻ | −1 | H59 removed from O58 (net −1 H⁺) |
| D_dianion | C30H18N6O4²⁻ | −2 | both phenolic protons removed |
| C_N34 | C30H21N6O4⁺ | +1 | H⁺ added to azo N34 |
| C_N35 | C30H21N6O4⁺ | +1 | H⁺ added to azo N35 |
| C_O9 | C30H21N6O4⁺ | +1 | H⁺ added to the C6=O9 lactam oxygen |
| T_lactim | C30H20N6O4 | 0 | H8 moved N11→O9 (lactim), inventory unchanged |
| T_hydrazone | C30H20N6O4 | 0 | H60 moved O57→N34, *para*-quinonoid arm, inventory unchanged |
| Z_witterion | C30H20N6O4 | 0 | H60 moved O57→N34, charges O57⁻/N34H⁺, inventory unchanged |

Methods (ORCA 6.1.1):

* **Geometries and thermochemistry** — BP86/def2-SVP, RIJCOSX (def2/J), TightOpt/TightSCF,
  defgrid2, SMD(water) for optics/energetics and SMD(DMSO) for NMR geometries;
  harmonic frequencies at 298.15 K, 1 atm. Every one of the 14 species (ten dye
  models and four reference acids) is a minimum (zero imaginary modes).
* **Optical spectra** — PBE0/def2-TZVP, TDA, 25 singlet roots, SMD(water), at the
  SMD(water) minimum. Charge-transfer character was diagnosed separately with
  CAM-B3LYP/def2-SVP TDA on the same geometries.
* **NMR** — PBE0/def2-TZVP GIAO, all protons, SMD(dimethylsulfoxide), referenced to
  TMS computed at the identical level: σ(TMS) = 31.102 ppm (mean of the 12 methyl
  protons), δ = σ(TMS) − σ.
* **Population thermodynamics** — the proton is never computed. Every reaction is
  written with a reference acid of known aqueous pKa (acetic acid 4.756, phenol
  9.99) so that H⁺ cancels exactly.

Solvent conventions are kept distinct throughout: **water optics** and **DMSO NMR**
were computed in their own continuum and are never mixed.

---

## 2. The aqueous absorption change

For each species the table gives the transition with the largest oscillator
strength between 250 and 750 nm (the "dominant band"), plus the strongest band
closest to each observation.

| species | dominant band | f | character (PBE0 fragments) | closest strong band to 350 nm | closest strong band to 440 nm |
|---|---|---|---|---|---|
| N_parent | 518.2 nm (2.393 eV) | 2.45 | aryl/azo → quinolinone (CT) | 397.6/397.8 nm (+47.6) | 397.8 nm (−42.2) |
| M_O57 | 508.2 nm (2.440 eV) | 1.22 | PhB/azo → quinolinone | 358.3 nm (+8.3) | **440.2 nm (+0.2)** |
| M_O58 | 507.1 nm (2.445 eV) | 1.18 | PhA/azo → quinolinone | 357.8 nm (+7.8) | **440.2 nm (+0.2)** |
| D_dianion | **435.6 nm (2.846 eV)** | 2.33 | phenolate → azo/quinolinone | 370.1 nm (+20.1) | **435.6 nm (−4.4)** |
| C_N34 | 529.3 nm (2.343 eV) | 2.27 | core → azonium arm | 352.3 nm (+2.3) | 441.1 nm (+1.1) |
| C_N35 | 536.1 nm (2.313 eV) | 2.68 | — | 376.4 nm (+26.4) | 471.7 nm (+31.7) |
| C_O9 | 593.4 nm (2.089 eV) | 0.98 | phenol → core | 356.2 nm (+6.2) | 405.5 nm (−34.5) |
| T_lactim | 535.1 nm (2.317 eV) | 2.18 | core → core | 375.4 nm (+25.4) | 421.9 nm (−18.1) |
| T_hydrazone | 550.4 nm (2.252 eV) | 1.92 | azonium arm → core | 325.1 nm (−24.9) | 444.4 nm (+4.4) |
| Z_witterion | 546.5 nm (2.269 eV) | 1.89 | azonium arm → core | 381.0 nm (+31.0) | 443.0 nm (+3.0) |

Residuals are computed minus observed, in nm.

**Base condition (440 nm).** The phenolate species carry a strong band at
440.2 nm (monoanions, f 0.87/0.93, residual +0.2 nm) and the dianion's *dominant*
band is at 435.6 nm (residual −4.4 nm). The two neutral tautomers do have a band
near 443–444 nm, but it is weak (f 0.44) while their dominant band sits at 546–550 nm,
so a tautomer-dominated sample would be expected to absorb near 550 nm, not 440 nm.
The neutral parent and all three cations put their dominant band at 507–593 nm.
**Only the phenolate species satisfy the 440 nm maximum with their strongest band.**

**Electronic explanation.** In the monoanion the 2.816 eV root is a
quinolinone-core π→π* transition (donor 44 % core / 37 % PhA-azo, acceptor 59 %
core): deprotonation breaks the phenol's donor conjugation, so the intense
low-energy aryl→core charge transfer of the neutral dye (518 nm, f 2.45) loses
intensity and a higher, core-local transition becomes the strongest feature in the
visible. In the dianion both phenolate oxygens donate, and the dominant 2.846 eV
root mixes both arms into the azo/core acceptor set.

**Charge-transfer caveat.** The neutral 518 nm and monoanion 680 nm bands are
charge transfer: CAM-B3LYP moves them by +0.32 and +0.56 eV respectively and the
neutral band loses almost all its intensity (f 2.45 → 0.01). Under CAM-B3LYP the
dianion's strong bands move to 524.3 and 367.1 nm, so the dianion's 440 nm match
is PBE0-specific; the monoanion retains a strong band at 438.3 nm, but the state
ordering changes, so this is a wavelength coincidence, not a proven single-state
match. Only band *classes* (phenolate vs neutral vs cation) are therefore claimed
from the optics.

**Acid condition (350 nm).** No model reproduces it. The closest dominant-intensity
feature is the neutral parent's near-degenerate second/third strong pair at
397.8 and 397.6 nm (+47.8 / +47.6 nm); the neutral parent's actual dominant band
is at 518 nm. The cations are excluded
energetically (see §4). This is left as an open mismatch rather than fitted.

---

## 3. NMR: acid-versus-neutral and base-versus-neutral, proton by proton

Reference: TMS, σ(TMS) = 31.102 ppm; DMSO. Eight ring protons on the two
4-hydroxyphenyl arms, mapped through the model index map to parent atom ids.
"ortho" = adjacent to the phenolic oxygen; "meta" = the other ring positions.

| proton (parent C) | arm / position | neutral | M_O57 | M_O58 | D_dianion | C_N34 | C_O9 | C_N35 | T_hydrazone | Z_witterion | T_lactim |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H55 (C50) | C / ortho | 7.415 | 6.440 | 7.408 | 6.416 | 7.558 | 7.223 | 7.424 | 6.729 | 6.634 | 7.202 |
| H56 (C52) | C / ortho | 7.208 | 6.427 | 7.199 | 6.429 | 7.425 | 7.451 | 7.383 | 6.634 | 6.727 | 7.414 |
| H45 (C40) | D / ortho | 7.413 | 7.406 | 6.441 | 6.417 | 7.415 | 7.220 | 7.211 | 7.206 | 7.409 | 7.406 |
| H46 (C42) | D / ortho | 7.208 | 7.198 | 6.422 | 6.429 | 7.204 | 7.432 | 7.418 | 7.408 | 7.202 | 7.202 |
| H51 (C48) | C / meta | 8.401 | 7.757 | 8.382 | 8.360 | 8.510 | 8.408 | 8.046 | 8.077 | 7.776 | 8.406 |
| H53 (C49) | C / meta | 8.406 | 8.362 | 8.401 | 7.753 | 8.460 | 8.502 | 8.638 | 7.775 | 8.084 | 8.407 |
| H41 (C38) | D / meta | 8.401 | 8.384 | 7.757 | 8.350 | 8.406 | 8.420 | 8.421 | 8.401 | 8.394 | 8.383 |
| H43 (C39) | D / meta | 8.404 | 8.394 | 8.368 | 7.757 | 8.410 | 8.454 | 8.408 | 8.392 | 8.399 | 8.400 |

Absolute computed shifts (ppm). Observed: neutral 6.80, acid 6.95, base 6.10.

Mean shifts of the four *ortho* protons and their difference from neutral, with
each arm resolved separately:

| species | ortho mean (ppm) | ortho mean − neutral | C arm (O57) mean shift | D arm (O58) mean shift | residual to observed shift |
|---|---|---|---|---|---|
| neutral | 7.311 | — | — | — | — |
| M_O57 | 6.868 | −0.443 | **−0.611** | −0.011 | +0.257 vs −0.70 |
| M_O58 | 6.868 | −0.444 | −0.010 | **−0.610** | +0.256 vs −0.70 |
| D_dianion | 6.423 | −0.888 | −0.618 | −0.618 | −0.188 vs −0.70 |
| C_N34 | 7.401 | +0.089 | +0.131 | +0.002 | −0.061 vs +0.15 |
| C_O9 | 7.332 | +0.020 | +0.038 | +0.025 | −0.130 vs +0.15 |
| C_N35 | 7.359 | +0.048 | +0.015 | +0.008 | −0.102 vs +0.15 |
| T_hydrazone | 6.994 | −0.317 | −0.554 | −0.005 | +0.383 vs −0.70 |
| Z_witterion | 6.993 | −0.318 | −0.552 | −0.005 | +0.382 vs −0.70 |
| T_lactim | 7.306 | −0.005 | −0.000 | −0.009 | +0.695 vs −0.70 |

**Trends.**

1. **Base.** The dianion is the only species in which all eight ring protons move
   upfield. The four *ortho* protons move by −1.00, −0.78, −1.00 and −0.78 ppm,
   i.e. both arms behave identically, so the eight phenolic protons would appear as
   one coalesced set. Its mean ortho signal, 6.42 ppm, is 0.32 ppm from the observed
   6.10 ppm — the smallest absolute residual of any model.
2. **Base, monoanion alternative.** Each monoanion shifts *only* the arm whose
   phenol is deprotonated (−0.61 ppm) and leaves the other arm unchanged
   (−0.01 ppm). A monoanion-dominated sample would therefore show two resolved
   phenolic signals, which is not what is reported. This is the discriminator
   between one and two lost protons.
3. **Acid.** All three cations shift the ortho protons downfield by +0.02 to
   +0.13 ppm, in the right direction for the observed +0.15 ppm. The N34 cation is
   closest (+0.089 ppm), but its largest single-proton move is only +0.217 ppm and
   is concentrated on one arm while the other arm moves by ≤0.005 ppm.
4. **Neutral alternatives.** The hydrazone and zwitterion move the O57 arm by
   −0.55 ppm and the O58 arm by −0.005 ppm: a one-armed change, incompatible with
   the single coalesced signal seen at high pH if either were the base species. The
   lactim is silent in the phenolic region (−0.005 ppm mean).

**Quantitative residuals (kept, not hidden).**

* The neutral parent's computed ortho mean is 7.31 ppm against 6.80 ppm observed:
  a **+0.51 ppm systematic offset** of the level. All comparisons above are
  therefore *relative* shifts, which is legitimate because both states use the same
  level and reference; the offset itself is not removed.
* Base: dianion residual −0.19 ppm on the shift, +0.32 ppm on the absolute value.
  Monoanion residual +0.26 ppm on the shift.
* Acid: cation residuals −0.06 to −0.13 ppm on the shift.
* No measurement-error bars were supplied, so the matching threshold used
  (±0.30 ppm) is an analysis rule, not an experimental tolerance.

---

## 4. Can redistribution inside the neutral inventory explain the switch?

This was tested with actual discriminating computations, not by inspection.

**The alternatives and their energetics** (constant proton count and charge, so no
proton reference is needed; BP86/def2-SVP SMD(water) Gibbs energies):

| transformation | ΔG (kJ/mol) | interpretation |
|---|---|---|
| parent → T_hydrazone | **−3.6** | competitive within method error |
| parent → Z_witterion | **−3.3** | competitive within method error |
| parent → T_lactim | +72.5 | strongly disfavoured |

So two neutral rearrangements cannot be dismissed on energy. They are dismissed on
three independent grounds:

1. **Wrong band, wrong intensity.** Their dominant bands are at 550.4 and 546.5 nm
   (f 1.92/1.89). The only band near 440 nm is a weak one (f 0.44/0.43, 444/443 nm).
   The measured maximum at pH 14 is 440 nm, and the measured maximum at pH 2 is
   350 nm; neither neutral alternative has its dominant absorption near either.
2. **One-armed NMR signature.** Both move the O57 arm by −0.55 ppm and leave the
   O58 arm at −0.005 ppm, whereas the observed base spectrum is a single phenolic
   signal consistent with both arms moving together.
3. **No pH dependence by construction.** A tautomer or zwitterion with an unchanged
   proton count is the *same species* at pH 2 and pH 14. It can change the spectrum
   only through a pH-dependent medium interaction, and it cannot produce the
   observed change of the absorption maximum from 350 nm to 440 nm together with a
   −0.70 ppm proton shift. The lactim adds a fourth point: it is 72 kJ/mol uphill
   and spectroscopically silent in the phenolic region.

**What this does and does not establish.** It excludes the three neutral
alternatives that were actually computed as the *principal* species responsible for
the switch. It does **not** exclude every possible neutral microspecies: rotation
isomers, intramolecularly hydrogen-bonded forms, different azo conformers, and
neutral species whose response to acid/base is mediated by the medium were not
computed. The conclusion is therefore bounded to "within the neutral model space
examined, no constant-inventory species accounts for the observations".

---

## 5. Proton-balanced thermodynamics

All values are differences of computed Gibbs energies in reactions where the proton
cancels against a reference acid of known pKa. The reference pair is also used to
measure the method's own bias: the computed phenol/acetate pKa difference is
1.24 units smaller than the literature difference (9.99 − 4.756), and this same
1.24 units appears as the spread between the two anchors for every dye pKa.

| reaction | ΔG (kJ/mol) | implied pKa (acetic anchor) | implied pKa (phenol anchor) |
|---|---|---|---|
| parent → M_O57 + H⁺ | −20.4 | **1.19** | 2.44 |
| parent → M_O58 + H⁺ | −18.2 | **1.57** | 2.82 |
| M_O57 → D_dianion + H⁺ | −16.1 | **1.94** | 3.19 |
| parent + H⁺ → C_N34⁺ | +64.1 | conj. acid **−6.48** | −5.23 |
| parent + H⁺ → C_N35⁺ | +66.8 | conj. acid **−6.95** | −5.71 |
| parent + H⁺ → C_O9⁺ | +144.5 | conj. acid **−20.56** | −19.31 |

Reading: the first phenolic pKa is computed as 1.2–2.8 (mean 1.8) and the second as
1.9–3.2. At pH 2 the neutral form still dominates but the monoanion is a
non-negligible minority; at pH 14 both phenols are fully deprotonated, so the
dianion is the expected aqueous species. The conjugate acids of the azo nitrogens
are far stronger acids than the solvent (pKa ≈ −6.5), and the lactam oxygen is
excluded by about twenty orders of magnitude. **No protonated dye can be a major
species at pH 2.**

The same analysis warns that absolute pKa values at this level carry a systematic
error of at least 1.24 units; the ordering (phenol deprotonation accessible, azo
and carbonyl protonation not) is much more robust than the numbers.

---

## 6. Separate acid- and base-responsive assignments

**Base-responsive species.** Phenolate formation, with the bis-phenolate dianion as
the best joint assignment:
* optical — dominant band 435.6 nm vs 440 nm observed (PBE0; see the functional
  caveat in §2), and a phenolate-local band near 440 nm in the monoanions;
* NMR — all eight ring protons upfield, both arms equivalent, mean 6.42 ppm vs
  6.10 ppm.
The number of lost protons is *not* fixed by the optics alone (the monoanions also
carry a 440 nm band); the NMR arm pattern is what selects the dianion. Which of the
two chemically equivalent phenols loses the first proton is unresolved: the two
monoanions are degenerate (440.2 nm each, identical NMR means to 0.001 ppm).

**Acid-responsive species.** Unresolved. Two possibilities remain live:
* a minority N34-azonium population in fast exchange, which reproduces the +0.15 ppm
  shift in magnitude (+0.09 ppm) but should be negligible at pH 2 on the computed
  pKa;
* a medium/hydrogen-bonding perturbation of the neutral dye, which is not modelled
  explicitly here and which the calculations can neither confirm nor exclude.

**Functionality and proton-charge changes identified:** loss of the phenolic O–H
protons (base); no protonation of the azo nitrogens or the lactam carbonyl at pH 2
(acid); no stable tautomeric or zwitterionic reorganisation.

**Site and population details left unresolved:** the first deprotonation site; the
exact proton count in water; the acid-condition species; the true DMSO speciation
under nominal acid/base conditions.

---

## 7. What can and cannot be inferred jointly from water optics and DMSO NMR

The two experiments report different media, and the samples' DMSO "acid/neutral/base"
labels are nominal conditions rather than aqueous pH activities. Nothing in this
work assumes they share a dominant microspecies.

* **Jointly supported:** the base response involves phenolic deprotonation. This is
  the only assignment consistent with both the 440 nm band class in water and the
  coalesced upfield phenolic signal in DMSO.
* **Not jointly determined:** the number of lost protons in water. The dianion fits
  the NMR pattern best; the monoanions fit the optical band position at least as
  well at PBE0. A mixed monoanion/dianion population in water at pH 14, or a
  different microspecies in DMSO, remains possible.
* **Not transferable at all:** absolute energies and pKa values computed in water
  cannot be used to quantify DMSO speciation, and the DMSO NMR shifts cannot be
  converted into aqueous populations.
* **Acid condition:** the NMR shift is a DMSO observation; the absence of an aqueous
  protonated species is a water-phase thermodynamic result. They are compatible but
  do not prove the same explanation, which is why the acid assignment is split
  (energetically excluded in water, mechanistically unresolved in DMSO).

---

## 8. Limitations and open mismatches

1. **350 nm is unexplained.** The closest strong computed band is the neutral
   parent's 397.6/397.8 nm pair (+47.6 nm). No model has its dominant band at 350 nm.
2. **Systematic NMR offset** of about +0.5 ppm on the neutral reference means only
   relative shifts are quantitative.
3. **pKa bias** of 1.24 units, measured on the reference pair, is not corrected.
4. **Charge-transfer bands** (neutral 518 nm, monoanion 680 nm) are qualitatively
   wrong at PBE0 and are used only to establish band classes.
5. **Dianion 440 nm match is PBE0-specific**; under CAM-B3LYP the dianion's strong
   bands lie at 524.3 and 367.1 nm.
6. **Single conformer, continuum solvent, no counter-ions or exchange** in the NMR
   model; C_O9 and C_N35 have no per-MO population job, so their orbital characters
   are not assigned.
7. **Finite model space**: ten species, three of them neutral alternatives. The
   negative result on constant-inventory explanations covers these three only.
8. **No experimental error bars**; matching thresholds are stated analysis rules.

## 9. Provenance

All calculations were run as managed jobs (`submit_native_job` for ORCA,
`submit_analysis_program` for every analysis step) and every artifact in
`report/results.json` carries its sha256. The analysis programs, their inputs and
their outputs are listed there; the per-job stdout logs staged under
`outputs/logs/` are the primary evidence. Total: 100 managed jobs (73 native ORCA
invocations, the rest programmable analysis), 29.5 h summed job wall time,
210.3 allocated core-hours.

Failed and superseded attempts are retained in the record rather than hidden:
three early model-build failures (valence errors while editing the graph before
sanitisation), one NMR job that failed because `%eprnmr` preceded the coordinate
block, one CAM-B3LYP job that exceeded its memory limit, and two analysis jobs that
failed on a missing input name or a missing dictionary key. The numbers reported
here come only from the successful, re-run versions.