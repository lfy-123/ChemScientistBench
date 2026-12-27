# Dye 2a: what the acid–base optical and NMR changes actually are

**Paper id** `paper_988bc12ae3768679` · machine-readable results in `report/results.json`

## Answer in one paragraph

The base-side change is a **net double deprotonation of the two phenolic groups** — the bis-phenolate
C30H18N6O4²⁻ (species **B2**). It is the only species tested that simultaneously (i) moves the four
phenol-adjacent aromatic protons (map ids 45, 46, 55, 56) together by −0.773 ppm against the observed
−0.70 ppm, (ii) collapses their 0.22 ppm inequivalence to 0.026 ppm — i.e. a single line at 6.10 ppm
rather than a resolved pair — and (iii) produces a strongly allowed band (f = 2.86) red-shifted from the
neutral bright state by ~104 nm through a phenolate/azo → lactam charge transfer, consistent in direction
with the observed 440 nm base maximum. A *single* phenolic deprotonation is excluded by (ii): the
mono-phenolates leave two protons at ~6.65 ppm and two at ~7.5 ppm (spread 0.88 ppm). An **internal
rearrangement of the unchanged neutral inventory cannot explain the principal switch**: the best neutral
tautomer (T2, bis azo-hydrazone) reproduces only 79 % of the base change and *no* tautomer produces a
positive, acid-like change, so net proton exchange is required. The **acid side remains unresolved**: no
tested protonated form puts its dominant visible band at 350 nm, while the forms that best match the
observed +0.15 ppm shift (azonium dications A22 +0.199, A12 +0.115 ppm) absorb at 485–524 nm instead.

## What was computed

| Layer | Software | Settings |
|---|---|---|
| Candidate construction | RDKit (analysis runtime `core`) | graph built from the supplied mapped connection table; every add/del/move of H and every formal charge logged per atom-map id; ETKDGv3 + MMFF94 conformers (32, RMS-pruned) |
| Geometries | ORCA 6.1.1 | `! r2SCAN-3c Opt CPCM(Water)` and `CPCM(DMSO)`, TightSCF, MaxIter 200 |
| Optics | ORCA 6.1.1 | full TD-DFT (`tda false`, 24 roots), CAM-B3LYP/def2-SVP RIJCOSX, CPCM(Water); per-MO Mulliken populations for fragment projection |
| Method checks | ORCA 6.1.1 | PBE0/def2-SVP (N0, A1, B2, T2) and CAM-B3LYP/ma-def2-SVP (N0, B1) at the same geometries |
| NMR | ORCA 6.1.1 | `! PBE0 def2-TZVP def2/J CPCM(DMSO) TightSCF NMR` (GIAO) at the DMSO minimum |
| Reference | ORCA 6.1.1 | one TMS molecule, identical protocol; δH = σiso(mean of 12 methyl H) − σiso(sample), **σref = 31.6145 ppm** (spread 0.004 ppm), never refitted |

All scientific work ran as observable managed jobs: **117 jobs** (91 native ORCA, 26 programmable
Python analysis), 5 failed and superseded. Totals: 120 020 s wall, 263.4 allocated core-hours.

Species set (19, charges −2…+2, H18…H22, all closed-shell singlets, 274 electrons):
N0 neutral; acid A1/A2 (azonium), A3 (lactam O9–H), A4 (phenol O–H, *collapsed*), A5/A6 (ring-N–H),
A7 (bis-O–H), A8 (bis-ring-N–H), A12/A22 (bis-azonium); base B1/B5 (mono-phenolate), B2 (bis-phenolate),
B3 (lactam N anion), B4 (phenolate + N anion); neutral tautomers T1/T2 (azo-hydrazone), T3 (lactam–lactim).

## Stage 1 — proton inventory is explicit and audited

Every species was built as a graph operation on the mapped parent (C30H20N6O4, 60 atoms, 274 electrons,
20 mapped protons; parent integrity re-checked from `data/parent_identity.json`). A nearest-heavy-atom
audit (`outputs/inventory_audit.json`) then confirmed, for the *relaxed* geometries in both media, that
each hydrogen is attached to the heavy atom it was built on: heteroatom X–H distances 0.97–1.03 Å,
**36 of the 37 models unchanged** (19 species in water, 18 in DMSO — every species except A4 has a
DMSO minimum).

One exception, kept and reported: **A4** (proton placed on phenol O57) converged with the added proton
0.975 Å from lactam **O10**, while O57 retains only its original H60 at 0.968 Å. The aryl oxonium is not a
minimum on this surface; A4's spectra therefore describe a lactam-O-protonated cation and are used only as
such.

## Stage 2 — NMR discrimination (DMSO, TMS)

Computed mean of map ids 45, 46, 55, 56 (spread over the four; change vs N0):

| species | mean δ (ppm) | spread | Δ vs N0 | per-proton 45 / 46 / 55 / 56 |
|---|---|---|---|---|
| N0 neutral (ref) | 7.429 | 0.222 | — | 7.324 / 7.536 / 7.540 / 7.318 |
| B1 mono-phenolate | 7.044 | 0.888 | −0.385 | 7.321 / 7.536 / 6.670 / 6.648 |
| B5 mono-phenolate | 7.042 | 0.881 | −0.387 | 6.650 / 6.670 / 7.531 / 7.318 |
| **B2 bis-phenolate** | **6.656** | **0.026** | **−0.773** | 6.644 / 6.670 / 6.644 / 6.666 |
| B3 lactam-N anion | 7.400 | 0.218 | −0.029 | — |
| B4 mixed dianion | 7.016 | 0.893 | −0.413 | — |
| T1 azo-hydrazone (A) | 7.153 | 0.709 | −0.276 | 7.533 / 7.323 / 6.824 / 6.933 |
| T2 bis azo-hydrazone | 6.878 | 0.109 | −0.551 | 6.824 / 6.932 / 6.932 / 6.823 |
| T3 lactam–lactim | 7.428 | 0.219 | −0.001 | — |
| A1 azonium (N35) | 7.486 | 0.235 | +0.057 | — |
| A2 azonium (N34) | 7.528 | 0.371 | +0.099 | — |
| A12 bis-azonium | 7.544 | 0.206 | +0.115 | — |
| **A22 bis-azonium** | **7.628** | 0.167 | **+0.199** | 7.545 / 7.712 / 7.547 / 7.708 |
| A3 lactam O9–H | 7.449 | 0.215 | +0.020 | — |
| A5 ring-N11–H | 7.455 | 0.231 | +0.026 | — |
| A6 ring-N12–H | 7.454 | 0.240 | +0.025 | — |
| A7 bis-O–H | 7.470 | 0.238 | +0.041 | — |
| A8 bis-ring-N–H | 7.479 | 0.253 | +0.050 | — |

**Reference convention and offset.** Absolute agreement is *not* claimed: the computed neutral group is
7.429 ppm against the supplied 6.80 ppm, a **+0.63 ppm systematic offset of the same sign for every
species**. All comparisons are therefore changes, with one TMS reference and no scaling.

Observed changes: acid − neutral **+0.15 ppm**, base − neutral **−0.70 ppm**.

## Stage 3 — optical discrimination (water, CAM-B3LYP/def2-SVP, full TD-DFT)

First, a check that matters for interpretation: the neutral **S1 (456.3 nm) is essentially dark
(f = 0.001)**; the bright state is **S4 at 411.7 nm (f = 2.87)**, 0.76 MO136→MO137 with the lactam core
carrying 0.48 of the acceptor population. Assignments are therefore made on the brightest state, not on S1.

| species | S1 (nm / f) | brightest visible (state, nm, f) | strongest band in 320–380 nm (f) | dominant character of bright state |
|---|---|---|---|---|
| N0 | 456.3 / 0.001 | S4 411.7 / 2.87 | 324.8 (0.46) | aryl/azo → lactam core (Δ +0.285) |
| B2 | 515.6 / 2.86 | **S1 515.6 / 2.86** | 379.6 (0.62) | phenolate + azo → lactam (Δ +0.51) |
| B1 | 510.4 / 1.67 | S1 510.4 / 1.67 | 354.2 (0.63) | phenolate/aryl → lactam (Δ +0.44) |
| B5 | 508.5 / 1.62 | S1 508.5 / 1.62 | 354.6 (0.63) | as B1 (other arm) |
| B4 | 527.7 / 0.29 | S3 448.4 / 2.65 | 364.3 (0.36) | mixed |
| T1 | 456.2 / 0.004 | S2 447.5 / 1.90 | 334.1 (0.29) | azo/aryl → lactam (Δ +0.19) |
| T2 | 456.6 / 3.33 | S1 456.6 / 3.33 | 360.1 (0.22) | azo → azo/arylene (Δ +0.14) |
| T3 | 519.9 / 0.004 | S4 429.5 / 2.59 | 334.3 (0.60) | — |
| A1 | 507.5 / 2.35 | S1 507.5 / 2.35 | 358.1 (0.56) | azo/aryl → azo + aryl (Δ +0.22) |
| A2 | 474.9 / 2.14 | S1 474.9 / 2.14 | 370.7 (0.48) | as A1 |
| A3 | 493.9 / 0.49 | S4 444.2 / 1.41 | 341.5 (1.03) | — |
| A5 | 472.2 / 0.02 | S3 454.3 / 1.95 | 335.8 (0.57) | — |
| A6 | 473.4 / 0.15 | S3 454.0 / 2.24 | 336.3 (0.54) | — |
| A7 | 654.1 / 1.39 | **S1 654.1 / 1.39** | 346.8 (1.29) | — |
| A8 | 591.0 / 2.11 | S1 591.0 / 2.11 | 339.9 (0.75) | — |
| A12 | 524.2 / 3.41 | S1 524.2 / 3.41 | 325.8 (0.08) | azonium → azo (Δ +0.12) |
| A22 | 485.1 / 3.22 | S1 485.1 / 3.22 | 352.4 (0.08) | — |

\* T1's 334.1 nm value is its strongest sub-380 nm band; its bright maximum is 447.5 nm. B3 (lactam-N
anion) has no entry in the optical table at all: its water TD-DFT was not run, so B3 is a
**NMR-only** candidate and is judged on its shift alone (−0.029 ppm, i.e. it does not move the group).

Observed aqueous maxima: **350 nm (pH 2)** and **440 nm (pH 14)**; no neutral-water maximum was supplied.

## Stage 4 — joint assessment and the tautomer bound

Two-observable ranking (shift error first, then wavelength error; base target −0.70 ppm / 440 nm,
acid target +0.15 ppm / 350 nm):

**Base.** B2 (−0.073 ppm, +75.6 nm) ≫ B4 (−0.413, +8.4) ≈ B5 (−0.387, +68.5) ≈ B1 (−0.385, +70.4) ≫
B3 (−0.029, no band). B4's wavelength is close but its **spread is 0.893 ppm** and its shift only −0.41;
it is a mixed phenolate/lactam-N dianion and cannot give the single 6.10 ppm line.

**Acid.** A12 (−0.035 ppm, +174.2 nm), A22 (+0.049, +135.1), A2 (−0.051, +124.9), A1 (−0.093, +157.5),
then the lactam-protonated set A8/A7/A5/A6/A3 (shift −0.10 to −0.13, wavelength +94 to +304 nm). Every
acid candidate is a compromise: the shift ranking and the wavelength ranking are *anti-correlated*.

**Tautomer bound (the discriminating test).** With H20 and charge 0 unchanged:

* T2 reaches **−0.551 ppm** = 79 % of the base change → **21 % remains unexplained** without net exchange;
* T1 −0.276 ppm with a 0.709 ppm spread (only one arm reacts);
* T3 **−0.001 ppm** while shifting the bright band by +17.8 nm — a neutral rearrangement can move the
  optics and leave the aromatic shifts untouched, which is exactly why optics alone cannot distinguish
  tautomerisation from deprotonation and the joint observation can;
* **no** neutral tautomer gives a positive change (best = −0.001 ppm), so internal rearrangement alone
  cannot produce the acid observation at all.

## Mismatches retained (not explained away)

1. **Acid 350 nm is not reproduced.** Across ten protonated species, none has its global visible maximum
   inside 320–380 nm. The closest are A7 (346.8 nm, f = 1.29, but S1 at 654.1 nm is slightly stronger),
   A3 (341.5 nm, f = 1.03, global max 444.2 nm, f = 1.41), A8 (339.9 nm, f = 0.75, S1 591.0 nm) and
   A5/A6 (335.8/336.3 nm, f ≈ 0.55, global max 454 nm). This is a negative result over the tested set.
2. **B2 optics are 75.6 nm red of 440 nm.** Same-geometry PBE0/def2-SVP puts the same band at **437.2 nm**
   — nearly coincident with the observation — so the position is method-limited. The functional effect is
   species dependent and even reverses sign: N0 +70.3, A1 +36.3, B2 −78.4, T2 +75.7 nm. The diffuse basis
   changes only +9.3 nm (N0) and +0.7 nm (B1), so basis incompleteness is not the main error.
3. **Absolute NMR shifts are +0.63 ppm high** at the neutral point; per-proton differences below ~0.05 ppm
   are at the model's resolution (single conformer, no rovibrational or explicit-solvent averaging).
4. **A4 is not the species it was built as** (O57 → O10 proton migration).
5. **Media are not the same experiment.** The 350/440 nm values are aqueous at nominal pH 2/14; the
   6.95/6.80/6.10 ppm values are DMSO-referenced. No activity scale connects them, so a single species
   need not explain both observables in one medium — which is part of why the acid side is left open.

## Decision log (abridged; full record in `report/results.json`)

1. **Initial design** — build every candidate as a graph operation on the mapped parent so proton counts
   are auditable (`cal_01`, job `job_659f42830ced477f9ce758b9611ea4e1`).
2. **Base discrimination** — mono- vs bis-phenolate: the bis-anion collapses the four-proton pattern;
   the mono-anions split it into two pairs (`cal_05/06`, jobs `job_9628cd4ad8604c5281163477855a7d33`,
   `job_4aaa2b3ef2854a25907e0297d203647d`).
3. **Neutral control** — three tautomers built and computed; bound established (`cal_08/09/10`).
4. **Acid revision** — added ring-N (A5/A6), bis-O (A7) and bis-ring-N (A8) plus bis-azonium (A12/A22) to
   test whether *any* protonation puts the maximum at 350 nm (`cal_12/13/14/15/16`).
5. **Validation** — method spread (PBE0, ma-def2-SVP) and a proton-inventory audit of every relaxed model
   (`cal_17`, `cal_22`); the audit changed the interpretation of A4.
6. **Stopping** — three independent chemical families plus the no-exchange control give a stable ordering;
   further protonation sites would only add same-family members (`cal_23`).

## Files

| Path | Content |
|---|---|
| `outputs/nmr_shifts.json` | all TMS-referenced shifts, per-proton, group means/spreads, changes, residuals |
| `outputs/optical_results.json` | absorption tables, configurations, per-MO fragment projections, method checks |
| `outputs/joint_assessment.json` | base/acid rankings, tautomer test, asymmetry, 320–380 nm window test |
| `outputs/inventory_audit.json` | proton inventory/atom-mapping audit, all 19 species in water and DMSO (37 models) |
| `outputs/inventory_audit_extra.json` | supplementary audit of the dications A7 and A8 |
| `outputs/final_summary.json` | fractions of each observed change, tautomer bound, method spread |
| `outputs/*_manifest.json`, `outputs/*_structures/` | formulas, charges, electron counts, atom-map ids, operation logs, XYZ |
| `code/*.py` | candidate builders and the five analysis programs (all run as managed jobs) |
| `code/logs/`, `code/tdlogs/`, `code/mologs/`, `code/method/` | copies of the ORCA outputs cited above |

## Limitations

Single conformer per species; implicit solvation only (no explicit solvent, no counter-ions, no ion
pairing), which matters most for the di- and tri-charged models; Kohn–Sham orbital energies and Mulliken
projections are used only qualitatively; no experimental uncertainty was supplied, so no statistical
agreement test is possible and the method spread is the only error scale; charged species are computed as
isolated ions, so no pKa, speciation or population follows from these numbers; the tautomer bound is over
the three tested rearrangement motifs, not all tautomers; the assignment conclusion for the base depends on
the 6.10 ppm feature being one signal group, as supplied.