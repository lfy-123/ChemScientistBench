# Dye 2a acid–base response: net proton inventory change versus internal rearrangement

**Paper:** `paper_988bc12ae3768679` · **Mode:** autonomous computational research · **Date:** 2026-12-09

## 1. Question

Which molecular changes explain the combined acid–base optical and NMR observations of dye 2a, and what evidence distinguishes **net changes in proton inventory** from **internal proton or bonding rearrangements within the same inventory**?

Observations to explain (supplied in `data/observations.json`):

| Probe | Medium | Acid | Neutral | Base |
|---|---|---|---|---|
| UV–Vis λmax | water | 350 nm (pH 2) | – (not supplied) | 440 nm (pH 14) |
| ¹H NMR, aromatic H adjacent to phenolic groups (maps 45, 46, 55, 56) | DMSO (TMS ref.), nominal acid/neutral/base | 6.95 ppm | 6.80 ppm | 6.10 ppm |

Dye 2a is the neutral C30H20N6O4 diketopyrrolopyrrole (DPP) core bearing two 4-(4-hydroxyphenylazo)phenyl arms (mapped parent in `data/parent_identity.json`; the four observed protons are the phenol-ring H's, maps 45/46/55/56).

## 2. Answer in brief

**The observations are explained by net changes in the proton inventory, not by internal rearrangement.**

* **Base (440 nm; NMR 6.10 ppm):** the dye is the **diphenolate dianion** (net loss of the two phenol protons). Computed deprotonation red-shifts the bright band by **+89 nm** (405.9 → 494.9 nm) versus **+90 nm observed** (350 → 440 nm), and all four mapped protons shift upfield **together** (calculated spread 0.01 ppm; offset-corrected average 6.03 vs 6.10 ppm, residual **−0.07 ppm**). The NTO character changes from an arm-localized azo-phenol ππ* transition (neutral) to a **both-phenolate→core charge transfer** (dianion).
* **Internal rearrangement tested and rejected:** the quinone-hydrazone tautomers (proton relocated O→N, *same* proton inventory as the neutral) do place a bright band at 435–439 nm — accidentally close to 440 nm — but they shift **only one arm's** protons (spread 0.63 ppm; corrected residual **+0.42 ppm**) and would add an N–H signal. Tautomerism alone therefore cannot explain the switch; **net proton loss is required**.
* **Acid, DMSO NMR (6.95 ppm):** reproduced by **azo-N-protonated cations** (corrected residual −0.06 ppm for mono-protonation at N34; +0.04 ppm for the dication); the computed downfield shift (+0.10 ppm) matches the observed +0.15 ppm. Azo-N protonation is energetically preferred over carbonyl O (+77 kJ/mol) and lactam N (+96 kJ/mol) protonation.
* **Acid, water UV (350 nm):** **no protonated species reproduces this band** — every computed cation (azo N34/N35, carbonyl O9, lactam N11, and the diprotonated dication) is *red*-shifted (452–485 nm) relative to the neutral 405.9 nm. The 350 nm band is consistent with the **neutral azo form** once the systematic computational red shift (~55 nm, calibrated on the base band) is applied. The water acid sample most likely remains the neutral azo dye; the DMSO acid sample is the protonated one (the two nominal "acid" observations probe different media — water UV vs DMSO NMR, as flagged in the supplied observations).

## 3. Computational protocol

All species were generated from the mapped parent SMILES with RDKit (explicit mapped H atoms kept; heavy-atom skeleton C30N6O4 and parent atom maps preserved; only protons added/removed/relocated).

| Stage | Method | Purpose |
|---|---|---|
| Geometry (water, DMSO) | ORCA 6.1.1, r2SCAN-3c, Opt TightSCF CPCM | structures, relative energies |
| Thermochemistry | xtb GFN2, ALPB, numerical Hessian | free-energy corrections |
| Optics | ORCA 6.1.1, CAM-B3LYP/def2-TZVP TDDFT, nroots 12, DoNTO (states 1–5), CPCM(water) | bands, oscillator strengths, NTOs |
| NMR | ORCA 6.1.1, B3LYP/def2-TZVP GIAO, CPCM(DMSO); TMS computed at the same level (σH = 31.786 ppm) | shieldings of maps 45/46/55/56 |
| Triangulation | PBE0/def2-TZVP TDDFT, CPCM(water) | functional dependence of band positions |
| Analysis | Python (numpy/RDKit) over raw logs and `orca_2json` MO/NTO exports | Mulliken fragment populations of NTO hole/particle |

Every calculation declares charge and multiplicity (all species: closed-shell singlets, 274 electrons). Raw logs, decks and JSON exports are preserved under `outputs/execution_jobs/` and bundled in `outputs/analysis/bundle.tgz`.

## 4. Species and proton inventory

| Species | Change vs neutral | Charge | Formula |
|---|---|---|---|
| N0 | none (reference) | 0 | C30H20N6O4 |
| A1_pheO57 | −H⁺ (O57) | −1 | C30H20N6O4⁻ |
| A2_phe2 | −2H⁺ (O57, O58) | −2 | C30H18N6O4²⁻ |
| A1_lactamN11 | −H⁺ (lactam N11) | −1 | C30H19N6O4⁻ |
| HZ1_armA | H relocated O57→N34 (arm A quinone-hydrazone); **same inventory** | 0 | C30H20N6O4 |
| HZ2_both | H relocated on both arms; **same inventory** | 0 | C30H20N6O4 |
| CAT_azN34 / CAT_azN35 | +H⁺ at azo N34 / N35 | +1 | C30H21N6O4⁺ |
| CAT_carbO9 / CAT_lactamN11 | +H⁺ at DPP O9 / N11 | +1 | C30H21N6O4⁺ |
| CAT2_bothAz | +2H⁺ (one per arm) | +2 | C30H22N6O4²⁺ |

## 5. Optics: bands and spatial character (water)

Bright band (lowest state with f ≥ 0.3), CAM-B3LYP/def2-TZVP/CPCM(water):

| Species | λ (nm) | f | NTO hole (core/armA/armB) | NTO particle | Assignment |
|---|---|---|---|---|---|
| N0 | 405.9 (S4) | 3.33 | 0.001/0.999/0.000 | 0.025/0.973/0.001 | arm-localized azo-phenol ππ* (dark arm-B states at 433 nm below: exciton splitting) |
| A2_phe2 | 494.9 (S1) | 3.29 | 0.142/0.419/0.439 | 0.535/0.228/0.238 | both-phenolate → core charge transfer |
| A1_pheO57 | 488.6 (S1) | 1.93 | 0.187/0.801/0.012 | 0.561/0.356/0.082 | phenolate→core CT |
| A1_lactamN11 | 417.8 (S4) | 3.35 | mixed | mixed | lactam-anion band |
| HZ1_armA | 439.1 (S1) | 2.13 | 0.295/0.695/0.010 | 0.456/0.494/0.050 | hydrazone chromophore |
| HZ2_both | 435.5 (S1) | 2.02 | 0.166/0.726/0.109 | 0.258/0.647/0.095 | hydrazone chromophore |
| CAT_azN34 | 457.8 (S1) | 2.59 | 0.270/0.695/0.035 | 0.146/0.837/0.017 | azo-NH⁺ arm transition |
| CAT_azN35 | 484.8 (S1) | 2.85 | 0.254/0.694/0.052 | 0.157/0.825/0.017 | azo-NH⁺ arm transition |
| CAT_carbO9 | 478.0 (S1, f=0.54); brightest S6 333.7 (f=1.11) | – | – | – | core-protonated, multi-band |
| CAT_lactamN11 | 452.0 (S1) | 1.41 | – | – | core-protonated |
| CAT2_bothAz | 469.8 (S1) | 3.68 | – | – | dication |

**Key optical facts**

1. Deprotonation (N0 → A2) red-shifts the bright band by **+89 nm** (computed) vs **+90 nm** observed (350 → 440 nm) — same direction and magnitude.
2. Every **protonated** species is *red*-shifted relative to the neutral (452–485 nm): protonation cannot produce the blue 350 nm water band.
3. The hydrazone tautomers land at 435–439 nm — accidentally close to the observed 440 nm — so **band position alone cannot distinguish** net deprotonation from tautomeric redistribution. The NMR does (§6).
4. Absolute positions are functional-sensitive: PBE0 gives N0 474.7 nm (f=2.43; a second bright state at 378.2 nm), A2 644.7/423.5 nm, CAT_azN34 506.9 nm. The **relative** same-method shifts, not absolute positions, carry the assignment.

## 6. NMR: the discriminating evidence (DMSO, B3LYP/GIAO, TMS-referenced)

Computed shifts of the four mapped protons (maps 45, 46, 55, 56); δ vs computed TMS; the neutral systematic offset (calc 7.345 − obs 6.80 = **+0.545 ppm**) is used to correct all species (stated convention; per-nucleus values in `outputs/analysis/nmr_table.csv`):

| Species (modelled condition) | per-H δ (45/46/55/56) | avg | spread | corrected avg | obs | residual |
|---|---|---|---|---|---|---|
| N0 (neutral) | 7.33/7.36/7.36/7.33 | 7.345 | 0.034 | (6.80 by construction) | 6.80 | — |
| **A2_phe2 (base)** | 6.57/6.58/6.57/6.57 | 6.573 | **0.010** | **6.028** | 6.10 | **−0.072** |
| A1_pheO57 (base alt.) | 7.36/7.33/6.57/6.58 | 6.960 | 0.784 | 6.415 | 6.10 | +0.315 |
| HZ1_armA (base alt.) | 7.33/7.36/6.73/6.84 | 7.066 | 0.628 | 6.521 | 6.10 | +0.421 |
| **CAT_azN34 (acid)** | 7.33/7.37/7.62/7.45 | 7.440 | 0.288 | **6.895** | 6.95 | **−0.055** |
| CAT_azN35 (acid alt.) | 7.34/7.37/7.56/7.35 | 7.402 | 0.221 | 6.857 | 6.95 | −0.093 |
| CAT_carbO9 (acid alt.) | 7.47/7.26/7.37/7.39 | 7.369 | 0.215 | 6.824 | 6.95 | −0.126 |
| CAT2_bothAz (acid alt., +2H⁺) | 7.63/7.45/7.45/7.62 | 7.539 | 0.172 | 6.994 | 6.95 | +0.044 |

**Why this decides the question:** the observed base response is a large **symmetric** upfield shift of all four protons. Only **net deprotonation** (A2) reproduces that pattern (spread 0.01 ppm, residual −0.07 ppm). The hydrazone tautomer — despite its accidentally correct 440 nm band — shifts only one arm (spread 0.63 ppm, residual +0.42 ppm) and would introduce an N–H signal that is not part of the observations. **Internal rearrangement within a fixed proton inventory is excluded as the explanation of the principal switch.**

## 7. Relative energies (same-inventory and site selectivity)

* Tautomers vs N0 (same proton inventory, water): HZ1_armA **+6.2 kJ/mol** (ΔG ≈ +9.6) — thermally accessible; HZ2_both **+91.6 kJ/mol** — inaccessible. Both fail NMR regardless.
* Anion sites: phenolate (A1_pheO57) is **12.5 kJ/mol** below the lactam anion (A1_lactamN11) → phenolate deprotonation preferred.
* Cation sites (vs CAT_azN34): N35 **+5.4**, carbonyl O9 **+77.2**, lactam N11 **+96.2 kJ/mol** → azo-N protonation preferred. (Absolute pKa values were **not** derived — CPCM ion solvation is not reliable enough; only site ordering is used.)

## 8. Joint species assignments (optics + NMR)

* **Base (pH 14 water; base DMSO NMR): diphenolate dianion A2_phe2** — net loss of two phenol protons. NMR pattern (symmetric, residual −0.07 ppm) + computed +89 nm red shift (+90 nm observed) + NTO character change to delocalized phenolate→core CT.
* **Acid (DMSO NMR 6.95): azo-protonated cation** (preferred site N34; mono- vs di-protonation both NMR-compatible, residuals −0.06/+0.04 ppm) — net proton gain at the azo nitrogens.
* **Acid (water pH 2, 350 nm): neutral azo form** (inference; see limitation 2) — no protonated species matches the blue position, and the neutral band maps onto 350 nm with the same systematic offset calibrated on the base band.

## 9. Limitations

1. Absolute TDDFT band positions are functional-sensitive (CAM-B3LYP vs PBE0 differ by ~70 nm for the neutral band); conclusions rest on same-method relative shifts and on NMR patterns, not absolute band matching.
2. The water pH2 assignment rests on a systematic-offset argument and on the media difference between the water UV and DMSO NMR experiments; it is an inference, not a direct match.
3. Implicit solvation only (CPCM/ALPB): no explicit water H-bonding to phenol/lactam/azo sites, no counterions or ion pairs; computed absolute pKa values were deemed unreliable and were not used.
4. The observed NMR signal is one group value for four nuclei (per the supplied `signal_scope` note); the comparison convention (per-nucleus and four-H average vs computed TMS, neutral-offset corrected) is stated explicitly.
5. The neutral bright state is S4 with three dark states below (exciton splitting of the two equivalent arms); only vertical excitations were computed (no excited-state geometry relaxation, no band shapes).
6. The xtb Hessian for N0 shows two small imaginary frequencies, so thermal corrections to relative energies are approximate; electronic relative energies are the primary quantities.
7. Only mono- and bis-hydrazone tautomers were tested as internal-rearrangement alternatives; other rearrangements (lactam–lactim, azo E/Z isomerization) were not considered.
8. Aggregation in water (a common cause of blue-shifted azo bands) is outside the single-molecule scope.

## 10. Failed/repaired attempts (summary)

* Five initial TDDFT jobs failed (ORCA 6.1 rejects the `TD(NSTATES=12)` simple-input keyword) → decks rewritten with a `%tddft` block only; all 10 species then converged.
* One CAT_azN35 Hessian job failed on a staging race → resubmitted after copying the geometry.
* First analysis run failed on an observation-key typo (`base2_nm`) → fixed and rerun.
* The TMS NMR log was initially missed by the bundle label pattern (trailing label text) → pattern fixed, bundle rebuilt.
* The NTO analysis initially used a wrong JSON path (`MolecularOrbitals` at top level) and missed the HZ1/HZ2 exports (short label aliases) → both fixed and rerun.

Full traces: `outputs/execution_jobs/<job_id>/` (stdout logs, decks, statuses); analysis bundle: `outputs/analysis/bundle.tgz`.
