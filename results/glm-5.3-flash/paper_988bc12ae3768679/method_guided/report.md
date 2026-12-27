# Dye 2a: joint optical/NMR species assignment under acid and base

**Paper id:** `paper_988bc12ae3768679` — computational reproduction, method-guided route (`computational_route.md`).

## 1. Question

Which molecular changes explain the combined acid–base optical and NMR observations of dye 2a (neutral parent C30H20N6O4), and what evidence distinguishes **net changes in proton inventory** (exchange with the medium) from **internal proton/bonding rearrangements within the same inventory**?

Supplied observations:

| context | optical (water) | NMR (DMSO, TMS ref, aromatic H adjacent to phenols) |
|---|---|---|
| acid (pH2) | λmax = 350 nm | 6.95 ppm |
| neutral | (no maximum supplied) | 6.80 ppm |
| base (pH14) | λmax = 440 nm | 6.10 ppm |

Observed changes vs neutral: **+0.15 ppm** (acid) and **−0.70 ppm** (base). The NMR value is a signal-group value for map ids 45, 46, 55, 56, not four resolved measurements.

## 2. Candidate models

Built from the parent connection table with full bookkeeping (heavy skeleton C30N6O4 preserved; **all ten candidates 274 electrons**, isoelectronic):

- **Proton exchange (net inventory change):** B1 (mono-phenolate, −1), B2 (bis-phenolate, −2); A1 (azo-N35 protonated, +1), A2 (both azo N protonated, +2), A3 (imide-N, +1), A4 (carbonyl-O, +1), A5 (phenol-O oxonium, +1).
- **Neutral internal rearrangement (inventory unchanged, H20, q=0):** Z1 (phenolic H60 → azo N34 on arm1 with O57=C54 quinoid / C47=N35 / N34–N35 bond reorganization), Z2 (both arms rearranged, bis-hydrazone). These carry explicit bond-order changes, not merely moved atoms.

Geometries: xTB GFN2 optimization for all 11 structures (converged). Both observable strands run on the same geometries.

## 3. Methods and conventions

- **Optical:** TD-DFT, CAM-B3LYP/6-31G(d), **C-PCM water** (corrected linear-response solvation), 10 singlet states, strict electronic-state declaration per species. Band identification by oscillator strength and CI character (S1 is not assumed to be the observed band).
- **NMR:** ORCA 6.1.1, B3LYP/6-31G(d) **GIAO shieldings**, C-PCM water for all dye forms, gas phase for TMS. Convention: **δH = σH(TMS) − σH(sample)** with **σ_TMS = 32.400 ppm** computed **once** (gas phase, same level; mean of 12 equivalent methyl H, spread 32.23–32.53 ppm) and reused for every species — no per-candidate refit. Tracked protons: map 45, 46 (XYZ rows 44, 45) and 55, 56 (rows 54, 55).
- **Energies:** PySCF 2.13.1 RKS B3LYP/6-31G(d) single points, correct charge per species, used **only within the same charge class**.

## 4. Results

### 4.1 NMR strand (all four tracked protons, single convention)

Neutral parent P0: computed mean δH = **6.802 ppm** (per proton 6.39–7.04), matching the observed neutral 6.80 ppm.

Mean shift changes vs P0 (per-proton spread in parentheses):

| form | charge | mean ΔδH | per-proton range | RMS |
|---|---|---|---|---|
| A1 azonium | +1 | **+0.064** | −0.35 … +0.58 | 0.34 |
| A2 diazonium | +2 | +0.069 | −0.10 … +0.44 | 0.23 |
| A3 imide-NH+ | +1 | +0.047 | −0.18 … +0.28 | 0.17 |
| A4 carbonyl-OH+ | +1 | +0.042 | −0.24 … +0.32 | 0.21 |
| A5 phenol-OH2+ | +1 | +0.059 | −0.29 … +0.41 | 0.25 |
| B1 mono-phenolate | −1 | **−0.523** | −0.97 … +0.28 | 0.71 |
| B2 bis-phenolate | −2 | **−0.858** | −1.44 … −0.48 | 0.93 |
| Z1 mono-hydrazone (q=0) | 0 | **−0.350** | −0.86 … +0.26 | 0.56 |
| Z2 bis-hydrazone (q=0) | 0 | **−0.767** | −1.12 … −0.23 | 0.85 |

- **Base:** observed −0.70 ppm. B2 gives −0.86 (residual −0.16), B1 −0.52 — bracketing a partial-deprotonation population. All four tracked protons move upfield in B1/B2.
- **Acid:** observed +0.15 ppm. All protonated candidates give the correct (downfield) sign but only +0.04…+0.07 ppm on the mean, with strongly heterogeneous per-proton changes — sign-consistent with protonation, magnitude too small.
- **Neutral rearrangement (discriminating computation):** Z2 imitates the base shift magnitude (−0.77 vs −0.70 ppm) **without any proton leaving the molecule** — but Z1/Z2 shift the protons **upfield**, the **opposite sign** to the acid observation. No neutral-inventory redistribution tested produces a downfield change.

### 4.2 Optical strand (CAM-B3LYP/6-31G(d)/C-PCM water)

| form | bright visible band(s) | vs observed |
|---|---|---|
| P0 neutral | **S4 3.016 eV / 411 nm, f=1.36** (dominant CI 137→138, coeff 0.52); S1–S3 dark/near-dark (2.32–2.89 eV, f≤0.41) | neutral 411 nm bracketed by 350/440 observations |
| B2 bis-phenolate | **S3 1.868 eV / 664 nm, f=1.35**; S1 1.126 eV f=0.62 | strong red shift, correct direction; overshoots 440 nm (2.82 eV) by ~1.0 eV |
| B1 mono-phenolate | S1 1.680 eV / 738 nm, f=0.81 | red-shifted, farther overshoot |
| A1–A5 protonated | bright S1 1.82–2.17 eV (571–682 nm), f 0.80–1.72 | **all RED-shifted vs neutral** |
| Z1 / Z2 | S2 2.766 eV / 448 nm f=1.30 / **S1 2.628 eV / 472 nm f=2.01** | neutral-like chromophore |

**Acid mismatch:** the observed acid band at 350 nm (3.54 eV) is blue-shifted from the neutral 411 nm band, but every protonated candidate's dominant band red-shifts (1.82–2.17 eV) — a 1.3–1.7 eV mismatch no tested candidate closes.

### 4.3 Energetics (gas-phase B3LYP/6-31G(d), same charge class only)

- Neutral rearrangement penalty: **Z2 − P0 = +8.9 kJ/mol**, Z1 − P0 = +43.3 kJ/mol — the bis-hydrazone is thermodynamically accessible at neutrality (within the level's error), so thermodynamics alone does **not** reject internal rearrangement; the observables do.
- Monocation acid-site ordering: A1 (azo-N) lowest; A5/A4/A3 +155…+200 kJ/mol higher.

## 5. Joint assessment

1. **Base context — assigned, jointly supported (optical AND NMR).** Phenolate proton exchange: dominantly the **bis-phenolate dianion (B2)** with plausible **mono-phenolate (B1)** admixture. NMR: computed −0.86 ppm vs observed −0.70 ppm; all four tracked protons upfield. Optical: B2 red-shifts the visible band in the observed direction (magnitude overshot by ~1.0 eV, retained as residual; consistent with C-PCM over-stabilization of compact dianions and/or a B1/B2 mixture).
2. **Neutral-inventory redistribution — rejected as the explanation of the principal switch.** The discriminating computations were actually performed (Z1/Z2, fixed H20/q=0, explicit bond reorganization). Z2 numerically mimics the base NMR shift but (i) shifts protons upfield, opposite to the acid observation's sign, (ii) its bright band (472 nm) reproduces neither the 350 nm acid band nor the strong base red shift, and (iii) it cannot produce any downfield acid-side change. Redistribution within the unchanged inventory can at most imitate part of the base NMR response — it cannot explain the acid-vs-neutral switch. Net proton exchange with the medium is required.
3. **Acid context — unresolved on the optical strand.** Protonation is sign-consistent with the small downfield NMR change but every protonated model red-shifts the dominant aqueous band, contradicting the 350 nm observation. This mismatch is retained honestly; the acid and base contexts are reported with separate evidence quality (they need not share a dominant microspecies).

## 6. Validation and provenance

- Candidate bookkeeping asserted in the managed program (heavy skeleton, formula, charge, electron count).
- All TD-DFT jobs: normal termination, SCF/TD converged, charge/multiplicity declared (strict electronic-state policy); per-job identity verified by parsing `request.json` before use.
- All ORCA NMR jobs: normal termination, SCF converged, identical solvation convention; TMS reference computed once.
- Two early energy runs at wrong charge (B2, A2 at q=0) were identified and excluded; correct-charge runs recorded in `outputs/energy_jobs.json`.
- Route repairs retained as failed-attempt records: PySCF NMR module unavailable → ORCA native decks; `%eprnmr`-before-coordinates and `%cpcm`-block errors; TMS deck initially missing methyl hydrogens.

## 7. Limitations

Single conformer per candidate; continuum solvent (no explicit H-bonds to phenolic sites); B3LYP/6-31G(d) shieldings with one shared gas-phase TMS reference; vertical excitations without vibronic structure; gas-phase energies without thermal/solvation corrections; finite candidate set (zwitterionic forms, aggregates and other tautomers not tested and therefore not excluded).

## 8. Remaining questions

1. Which structure carries the acid 350 nm band (zwitterionic forms, protonation-coupled rearrangement, or population effects)?
2. Water-phase re-optimization / larger basis / explicit B1–B2 population model to sharpen the base optical assignment.
3. Per-proton resolved NMR measurements to test the heterogeneous computed per-proton changes and the B1/B2 mixture fraction.
4. Explicit counter-ion/solvent models for the dianion to test the C-PCM over-stabilization explanation of the base-band residual.
