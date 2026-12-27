# Catalyst-dependent cis/trans selectivity in the borohydride reduction of cyclic oxocarbenium ions (D4/D5) and the A/B/C borane screen

All energies are in kcal/mol. Unless stated otherwise they are Gibbs free energies at **B97-3c / CPCM(ε = 4.76, n = 1.4189; CPME-like)**, 353.15 K, with ORCA 6.1.1 quasi-RRHO thermochemistry. "cis − trans" means G(cis) − G(trans), so a negative value favours cis. Experimental ratios are converted with ΔG = −RT ln(ratio) at 353.15 K (RT = 0.7018 kcal/mol): 10:1 corresponds to −1.62, 20:1 to −2.10, and the lower bound ">20:1" to "≤ −2.10".

---

## 1. Direct answer

1. **Catalyst function (A vs B vs C)**

   *Affinity.* The three boranes differ mainly in Lewis acidity:
   - **Hydride affinity** (from borane + borohydride free energies): B is 6.6 weaker than A, and C is 8.2 weaker than A.
   - **Water binding.** ΔG(1 M) is +7.2 for A, +10.9 for B and +10.9 for C. The electronic binding energies ΔE are −11.8, −8.1 and −8.4.
   - **Brønsted acidity of the water adducts** (relative to A): B's aqua adduct is 2.8 pKa units less acidic and C's is 3.8 units less acidic. Including water binding, the borane + H2O → hydroxoborate route is 8.3 less favourable for B and 9.8 less favourable for C.

   *Activation.* In the local step, hydride transfer to the D4 cation is essentially barrierless for all three catalysts. The best TS lies only 1.4–2.1 above the separated ions at 1 M (0.6 for C).

   *Endpoint conversion.* Hydride transfer is strongly exergonic:

   | Catalyst | ΔG(D4 cation + HB⁻ → cis-THF + borane) |
   |---|---|
   | A | −19.9 |
   | B | −26.4 |
   | C | −28.1 |

   *What this says about the screen.* The local reduction step is therefore never limiting. Ether yield falls in the order A > B > C (K4: 66 > 48 > 30% by NMR; D4: 94 vs 31% isolated). This follows the falling hydride affinity and Lewis acidity, i.e. the ability to generate the borohydride/H⁺ pair from H2 and to keep the cycle turning over. A weaker hydride affinity leaves the hydride harder to make but more reactive once made. Furan formation (31 / 2 / <1%) follows the much stronger Brønsted acidity and less unfavourable water binding of the A·OH2 adduct, i.e. acid-mediated dehydration.

   The computation also predicts that B and C give the same D4 face selectivity: ΔΔG‡ = −2.24 (B) and −2.30 (C). This parallels their identical K4 ratios (11:1 for both, versus 6:1 for A).

2. **D4 cis enrichment.** Product stability does **not** cause it. The isolated THF ethers favour *trans* slightly:
   - ΔG(cis − trans) = +0.60 (best conformers) and +0.75 (Boltzmann ensemble).
   - The same sign holds at r2SCAN-3c (+0.73) and ωB97X-D4/def2-TZVP (+0.49).
   - The cis preference is therefore kinetic, set in hydride delivery.

   Formation ΔΔG‡(cis − trans), B97-3c:

   | Catalyst | Best TS | Boltzmann ensemble | Implied cis:trans (best) | Experiment |
   |---|---|---|---|---|
   | B | −2.24 | −1.91 | 24:1 | 20:1 (−2.10) |
   | A | +0.36 | +0.36 | 0.6:1 | 10:1 (−1.62) |

   - **B** is reproduced quantitatively.
   - **A** is **not** reproduced. The best TS pair is near-degenerate with a slight trans bias, and r2SCAN-3c and ωB97X-D4 single points increase that bias to +1.2 and +1.5.
   - For A our model therefore does not explain the observed 10:1 cis enrichment. Possible reasons are given in Limitations and §5.6.

3. **A → B change in D4 discrimination.** The computed ΔΔΔG‡(B − A) is:

   | Level | ΔΔΔG‡(B − A) |
   |---|---|
   | B97-3c | −2.6 |
   | r2SCAN-3c // B97-3c | −3.5 |
   | ωB97X-D4/def2-TZVP // B97-3c | −3.2 |
   | Experiment | −0.49 (from −1.62 to −2.10) |

   - The **direction** is robust: at all three levels, in the best-TS and ensemble treatments, and in the independent restrained single-point screen of 36 guesses per face (Boltzmann ΔE +0.28 for A → −2.01 for B).
   - The **magnitude** is overestimated by about 2–3 kcal/mol, entirely because of the A side.
   - **Physical origin** (distortion/interaction analysis, aryl-contact analysis):
     - In the trans-face TS, the C5-phenyl (syn to the approaching borohydride) stacks face-to-face on a borate aryl ring.
     - With A that ring is a C6F5 group at 3.7 Å, an arene–perfluoroarene contact. The interaction energy then favours trans by 5.4, which outweighs the smaller cation distortion of the cis TS (−1.6).
     - With B (and C) the stacking partner is the 2,6-dichlorophenyl ring at 4.0 Å. The trans interaction advantage halves to 2.4, while the cis TS keeps a 4.0 kcal/mol lower cation distortion. The net result is cis by −2.5 (ΔE).
     - B and C TSs are also earlier (C2···H 1.70–1.73 vs 1.64 Å for A), consistent with their more exergonic transfer.

4. **Ring-size effect with A fixed.** For D5 (THP) both quantities strongly favour cis, and both agree with experiment (>20:1, ≤ −2.10):

   | Quantity (D5, A) | B97-3c | r2SCAN-3c | ωB97X-D4 |
   |---|---|---|---|
   | Formation ΔΔG‡ (best TS; ensemble −3.00; implied 62:1) | −2.89 | −3.16 | −2.75 |
   | Product ΔG(cis − trans) (ensemble −2.71) | −2.72 | −2.71 | −2.40 |

   **Physical origin:**
   - cis-2,6-Diphenyl-THP is a chair with both phenyls equatorial.
   - trans-THP must place one phenyl axial: |cos(C–Ph, ring normal)| = 0.98, which costs about 2.7.
   - The same preference already operates in the half-chair TS. The cis TS keeps both phenyls pseudo-equatorial (|cos| 0.36/0.37), whereas the trans TS has 0.64/0.52 and a smaller imaginary frequency (−223 vs −389 cm⁻¹).
   - The distortion term reflects this: the cation distortion is 4.0 smaller in the cis TS.

   For D4 (THF) the flexible five-membered ring pseudorotates. It has no well-defined axial penalty, so the ethers are nearly isoenergetic (+0.6) and the formation preference becomes catalyst-dependent. Going from five- to six-membered rings therefore turns a product-neutral, catalyst-sensitive selectivity into a product- and TS-encoded cis preference.

---

## 2. Models, states and reference

- **Species**
  - Cations: D4 oxocarbenium C16H15O⁺ (32 atoms) and D5 C17H17O⁺ (35 atoms), charge +1, singlet. Atom mapping follows `data/local_reduction_structures.json`; the supplied stereocentre was kept, and the C2 face attacked defines cis/trans.
  - Borohydrides (charge −1, singlet):
    - A: C18HBF15⁻
    - B: C18H4BCl2F10⁻
    - C: C18H6BCl2F8⁻ — built from borane C, because only the A/B borohydrides were supplied.
  - Neutral products: cis/trans 2,5-diphenyl-THF (C16H16O) and 2,6-diphenyl-THP (C17H18O), each returned with the neutral borane.
- **Reference state:** the separated cation + borohydride, common to the cis and trans channels of each competition. ΔΔG‡ is therefore reference-independent. Absolute barriers are given at 1 atm and at 1 M (shift 2.36 per species).
- **Electronic structure**
  - B97-3c / CPCM(ε 4.76, refractive index 1.4189) with TightSCF and defgrid2 for all optimisations and frequencies.
  - TSs: OptTS with an exact initial Hessian (Calc_Hess, Recalc_Hess 20), TS_Mode = B–H bond, MaxIter 250.
  - Freq at 353.15 K with the ORCA quasi-RRHO treatment.
  - Single-point checks on the B97-3c geometries: r2SCAN-3c and ωB97X-D4/def2-TZVP (def2/J, RIJCOSX), same CPCM. The B97-3c (G − E) correction was transferred unchanged.
- **Validation**
  - Each block must show a converged optimisation and a frequency block.
  - Minima must have 0 imaginary modes. TSs must have exactly one imaginary mode below −100 cm⁻¹ (B–H/C–H transfer).
  - |ν| < 20 cm⁻¹ is treated as numerical noise; it occurred once, −6.5 cm⁻¹ in D4Btrans1.
  - Duplicates (|ΔE| < 0.1) are counted once in ensembles.
  - Stereochemistry was confirmed by a plane-independent signed-volume test at C2 and C5 (`code/10_geometry.py`). Every TS and product label is consistent.

## 3. Workflow (investigations)

| ID | What | Method | Status |
|---|---|---|---|
| I1 | Monomers: cations, borohydrides, boranes, ethers (5 conformers each) | RDKit ETKDG + GFN2-xTB/ALPB → B97-3c Opt+Freq | completed |
| I2 | Hydride-delivery guesses | Random docking with GFN2 C2–H 1.55 Å / B–H 1.33 Å restraints, both faces, deduplicated (`code/02_dock.py`, `03_select.py`) | completed. GFN2 ranks trans lower for A, B and C (e.g. +1.9 for C), so it was not used for ranking |
| I3 | Restrained single-point screen, 36 guesses per face (D4A, D4B) | B97-3c/CPCM SP (`code/13_spscreen.py`) | completed |
| I4 | TS optimisation, round 0 (guess 0 of each face) | OptTS + Freq | completed |
| I5 | TS round 1 (guess 1, hybrid Hessian) | OptTS with Hybrid_Hess | **failed**: 5 of 6 hit MaxIter 250 without converging (D5A_trans_1 converged). Superseded by I6 |
| I6 | TS round 2 (guesses 1–2, exact Hessian) | OptTS + Freq | completed except D4B_cis_1. **That run was cancelled** after it drifted ~5 kcal/mol uphill over 61 cycles |
| I7 | Lewis-acid descriptors: boranes, aqua and hydroxo adducts, water | B97-3c Opt+Freq | completed. The first multi-job decks (`research/mono/lewis1.inp`, `lewis2.inp`) gave wrong energies for later `$new_job` blocks of different composition, so those species were rerun as standalone jobs (`research/mono2`, `research/mono3`) |
| I8 | D4 + C TSs | Docking of borohydride C (I2), then OptTS (`research/tsC`) | partial. Docked guesses gave TSs 2.3 above B-seeded ones; D4Ccis0 collapsed to a reactant-like complex and was cancelled |
| I9 | D4 + C TSs seeded from the converged B TSs (para-F → H) | `code/16_mutate_BtoC.py`, OptTS + Freq (`research/tsC2`) | completed. Lowest C TSs; the stacking pattern is the same as for B |
| I10 | Method sensitivity | r2SCAN-3c and ωB97X-D4 SPs (`research/sp_hl`) | completed |
| I11 | Distortion/interaction | Fragment SPs at TS geometries (`research/distint`, `code/15_distint.py`) | completed |
| I12 | Geometry and contact descriptors | `code/10_geometry.py`, `code/17_stacking.py` | completed |
| I13 | Final thermochemistry | `code/11_final_analysis.py` with `research/analysis/config_final_v2.json` | completed |

Analysis programs that failed and were superseded:
- `job_39d74de7…` and `job_fe0b0812…`: pilot docking index errors, because the hydride map index 100 was not in the hydride list. Fixed in the docking script.
- `job_4044f25c…`: a parser error on the "Eh" token. Replaced by `code/09_selectivity.py` and then `code/11_final_analysis.py`.

Logs for all of these are in `outputs/execution_jobs/<job_id>/`.

## 4. Intermediate results

### 4.1 Transition-state ensembles (B97-3c/CPCM, 353.15 K, G relative to the lowest TS of each competition)

| Competition | cis TSs (rel. G; imag. freq) | trans TSs (rel. G; imag. freq) |
|---|---|---|
| D4 + A | 0.36 (−438), 0.81, 0.97 | **0.00** (−597), 0.12, 0.18 |
| D4 + B | **0.00** (−518), 0.21 | 2.24 (−812), 2.68, 4.18 |
| D4 + C | **0.00** (−469, B-seeded), 0.14 (B-seeded), 2.24 (docked) | 2.30 (−767, B-seeded), 2.31, 2.39, 2.55 |
| D5 + A | **0.00** (−389), 0.01, 1.26 | 2.89 (−223), 3.19, 3.30 |

Barriers from the separated ions at 1 M:

| Competition | cis | trans |
|---|---|---|
| D4 + A | 2.13 | 1.77 |
| D4 + B | 1.42 | 3.66 |
| D4 + C | 0.56 | 2.86 |
| D5 + A | 2.39 | 5.29 |

These barriers are small. Hydride delivery from a free borohydride to these oxocarbenium ions is fast and irreversible, since the reaction free energies are −20 to −28. The selectivity is therefore kinetically controlled at this step.

Additional TS energy differences for the best TS pairs (cis − trans):

| Pair | ΔE | ΔH |
|---|---|---|
| D4A | +1.64 | +1.79 |
| D4B | −2.50 | −2.15 |
| D4C | −2.54 | −2.19 |
| D5A | −2.12 | −2.33 |

### 4.2 Method sensitivity (ΔΔG cis − trans; ΔE in parentheses)

| Comparison | B97-3c | r2SCAN-3c | ωB97X-D4/TZVP |
|---|---|---|---|
| TS D4 + A | +0.36 (+1.64) | +1.17 (+2.45) | +1.47 (+2.76) |
| TS D4 + B | −2.24 (−2.50) | −2.34 (−2.61) | −1.76 (−2.02) |
| TS D4 + C | −2.30 (−2.54) | −2.40 (−2.64) | −1.79 (−2.03) |
| TS D5 + A | −2.89 (−2.12) | −3.16 (−2.39) | −2.75 (−1.97) |
| THF product | +0.60 (+0.56) | +0.73 (+0.69) | +0.49 (+0.45) |
| THP product | −2.72 (−2.08) | −2.71 (−2.07) | −2.40 (−1.76) |
| A → B change in D4 TS ΔΔG | −2.60 | −3.51 | −3.23 |

### 4.3 Restrained single-point screen (I3; ΔE cis − trans, 36 frames per face)

| System | Lowest frames | Boltzmann (353 K) |
|---|---|---|
| D4A | +0.83 | +0.28 |
| D4B | −2.49 | −2.01 |

This sample is independent of the TS optimisations and shows the same A/B contrast.

### 4.4 Distortion / interaction (B97-3c ΔE, cis − trans)

| Pair | ΔΔE_dist(cation) | ΔΔE_dist(borohydride) | ΔΔE_int | ΔΔE‡ |
|---|---|---|---|---|
| D4 + A | −1.57 | −2.19 | **+5.40** | +1.64 |
| D4 + B | −4.03 | −0.87 | +2.39 | −2.50 |
| D4 + C | −4.08 | −0.92 | +2.47 | −2.54 |
| D5 + A | **−4.02** | +4.31 | −2.41 | −2.12 |

Per-TS values are in `research/results/distortion_interaction.json`. The cation distortion is 13.4–17.7 and the interaction energy −36 to −41.

### 4.5 Geometry and contacts (best TSs)

| TS | C2···H (Å) | B–H (Å) | \|cos\| Ph@C2 / Ph@C5 | Face-to-face aryl stacks (centroid distance) |
|---|---|---|---|---|
| D4A cis | 1.64 | 1.36 | 0.45 / 0.82 | Ph@C2–C6F5 3.41 |
| D4A trans | 1.59 | 1.39 | 0.38 / 0.62 | Ph@C2–C6F5 3.42; **Ph@C5–C6F5 3.71** |
| D4B cis | 1.70 | 1.36 | 0.58 / 0.58 | Ph@C2–C6F5 3.40 |
| D4B trans | 1.72 | 1.37 | 0.46 / 0.61 | Ph@C2–C6F5 3.36; **Ph@C5–Cl2C6H3 4.01** |
| D4C cis (B-seeded) | 1.71 | 1.35 | 0.58 / 0.58 | Ph@C2–C6HF4 3.43 |
| D4C trans (B-seeded) | 1.73 | 1.37 | 0.46 / 0.61 | Ph@C2–C6HF4 3.38; **Ph@C5–Cl2C6H3 4.02** |
| D5A cis | 1.60 | 1.42 | 0.37 / 0.36 | Ph@C2–C6F5 3.77 |
| D5A trans | 1.63 | 1.34 | 0.64 / 0.52 | Ph@C2–C6F5 3.40; Ph@C5–C6F5 3.69 |

Note on ring labels: `code/17_stacking.py` labels rings by their substituents, and its 1.75 Å bond cutoff misses C–Cl bonds. The rings were therefore identified from the atom order: for B and C, the third B-bound ipso carbon (atom index 55) is the 2,6-Cl2C6H3 ring. The labels in the table are these corrected ones.

### 4.6 Products

| Ether pair | ΔG cis − trans (best) | ΔG cis − trans (ensemble) | Conformation |
|---|---|---|---|
| THF | +0.60 | +0.75 | cis: one pseudo-axial Ph (\|cos\| 0.77); trans: both pseudo-axial (0.92) or both intermediate (0.55) |
| THP | −2.72 | −2.71 | cis: diequatorial chair (0.32/0.32); trans: one axial Ph (0.98) |

ΔG_rxn (ion pair → ether + borane), cis / trans:

| System | cis | trans |
|---|---|---|
| D4 + A | −19.9 | −20.5 |
| D4 + B | −26.4 | −27.0 |
| D4 + C | −28.1 | −28.7 |
| D5 + A | −23.8 | −21.1 |

### 4.7 Borane descriptors (353.15 K; relative values are positive when less favourable than for A)

| Catalyst | Rel. hydride affinity | ΔG water binding (1 M) | ΔE water binding | Rel. aqua deprotonation (pKa units) | Rel. hydroxide route |
|---|---|---|---|---|---|
| A | 0 | +7.2 | −11.8 | 0 (0) | 0 |
| B | +6.6 | +10.9 | −8.1 | +4.6 (+2.8) | +8.3 |
| C | +8.2 | +10.9 | −8.4 | +6.1 (+3.8) | +9.8 |

Definitions:
- Hydride affinity is from G(HB⁻) − G(B).
- Aqua deprotonation is G(hydroxoborate⁻) − G(aqua adduct). The proton and its solvation cancel between catalysts.
- Hydroxide route is G(B–OH⁻) − G(B) − G(H2O).

## 5. Discussion

### 5.1 What the performance screen means

The supplied observations do not change the following chemistry:
- All three borohydrides reduce the oxocarbenium ion with tiny barriers.
- The step is more exergonic for B and C, because their boranes bind hydride less strongly.

The local reduction therefore does not discriminate the catalysts by rate. What differs is the Lewis acidity of the boranes:
- It controls how easily H2 is split by a borane/ether frustrated Lewis pair.
- It also controls how strongly water, the by-product, is bound and acidified.

A is the strongest Lewis acid by 6.6–8.2 kcal/mol (hydride) and 3.7 kcal/mol (water binding). Its aqua adduct is the strongest Brønsted acid, by 2.8 and 3.8 pKa units relative to B and C. These trends account for the observations:
- **Highest turnover for A:** highest ether yields, D4 94% isolated and K4 66% NMR.
- **Most acid-mediated dehydration for A:** 31% K4 furan, against 2% (B) and <1% (C).
- **B and C are weaker on both counts.** C is the weakest Lewis acid of the three, matching its lowest K4 ether yield (30%) and lowest furan (<1%).

These are thermodynamic descriptors, not rates. The yields are 18 h endpoints, so no rate constant is inferred.

### 5.2 D4: why cis, and why B more than A

The THF products are nearly isoenergetic, with trans ahead by 0.5–0.7 at all three levels. The observed cis enrichment must therefore come from the irreversible hydride delivery. Computed borohydride transfers are strongly exergonic (−20 to −28), so reversal is not expected.

For B and C the cis face is favoured by 2.2–2.3 (B97-3c), −2.3/−2.4 (r2SCAN-3c) and −1.8 (ωB97X-D4). This matches the 20:1 ratio for B and is consistent with the K4 11:1 ratios.

The decomposition shows two contributions:
- The cis-face TS needs less distortion of the oxocarbenium (−4.0). Hydride enters anti to the C5-phenyl, and both phenyls stay in balanced pseudo-equatorial/intermediate positions (|cos| 0.58/0.58).
- In the trans-face TS the hydride enters syn to C5-Ph, which forces Ph@C5 toward the borate. There it can only stack on the electron-rich, Cl-flanked 2,6-dichlorophenyl ring at 4.0 Å, which recovers only part of the penalty (ΔΔE_int +2.4).

With A, all three aryls are C6F5. The C5-phenyl in the trans TS forms a close (3.7 Å) arene–perfluoroarene stack, so the trans TS gains 5.4 in interaction. This roughly cancels the cation-distortion preference for cis. The calculated D4A competition is then within ±1.5 of zero at every level, with the sign tilted to trans.

The model therefore reproduces the direction of the A → B effect, larger cis preference with B, and identifies its origin: removing the C6F5 stacking partner from the trans-face approach.

### 5.3 Robustness of the A→B contrast

The contrast is robust in sign:
- Best-TS ΔΔΔG‡ is −2.6 (B97-3c), −3.5 (r2SCAN-3c) and −3.2 (ωB97X-D4).
- Ensemble ΔΔΔG‡ is −2.3.
- Electronic energies alone (ΔE) give −4.1.
- The independent 36-frame restrained screen gives −2.3 (ΔE, Boltzmann).

It is **not** quantitatively accurate. Experiment implies −0.49 (10:1 → 20:1), so the computed change is 2–3 kcal/mol too large. The error is entirely on the A side: experiment −1.62, calculation +0.36 to +1.47. Using a C-type borohydride gives the same result as B (−2.30 vs −2.24), consistent with K4 (B and C both 11:1).

### 5.4 D5 vs D4 with A

D5 is the case where the products and the TSs give the same answer. The chair geometry of THP imposes an axial phenyl on the trans isomer (ΔG +2.7). The early half-chair TS already reflects this:
- The trans TS has pseudo-axial character (|cos| 0.64/0.52 vs 0.37/0.36).
- The trans TS has a 4.0 larger cation distortion.
- The trans TS has a softer imaginary mode (−190 to −223 cm⁻¹ vs −354 to −483 cm⁻¹), indicating a flatter, later saddle.

The computed formation preference (−2.9 to −3.2; 62:1 at B97-3c) and the product preference (−2.4 to −2.7) are both consistent with the observed lower bound (>20:1, ≤ −2.10). The five-membered THF has no such conformational lock: product ΔG +0.6, and the formation preference is decided by weak catalyst–substrate contacts.

### 5.5 Stoichiometric bookkeeping

Each reaction below was checked atom by atom.
- D4 hydride transfer: C16H15O⁺ + C18HBF15⁻ (A) → C16H16O + C18BF15 (charge 0). TS C34H16BF15O (67 atoms) = 32 + 35.
- D4 + B: C16H15O⁺ + C18H4BCl2F10⁻ → C16H16O + C18H3BCl2F10. TS 67 atoms.
- D4 + C: C16H15O⁺ + C18H6BCl2F8⁻ → C16H16O + C18H5BCl2F8. TS 67 atoms.
- D5 + A: C17H17O⁺ + C18HBF15⁻ → C17H18O + C18BF15. TS 70 atoms.
- Water binding: BAr3 + H2O → Ar3B·OH2 (1 M standard state for each species; +2.36 per bimolecular association).
- Aqua deprotonation (relative): Ar3B·OH2 → Ar3B–OH⁻ + H⁺. Compared between catalysts, the H⁺ term cancels.
- Ratio conversion: ΔG = −RT ln(cis/trans), with RT = 0.0019872 × 353.15 = 0.7018 kcal/mol.

### 5.6 Why A may be underestimated (hypotheses not resolved here)

1. **Missing explicit environment.** The real hydride donor for A may be a contact ion pair, or an ether-solvated or H-bonded borohydride. Implicit CPCM cannot represent the specific C6F5–arene stacking competition with solvent (CPME) molecules.
2. **Limited conformational sampling** of the A trans TS ensemble (3 TSs per face). The trans TSs lie within 0.2 of each other, which suggests the stacking motif is well sampled, but other approach geometries are not excluded.
3. **Downstream processes.** A (the strongest acid) could epimerise the ether. This is *not* a resolution: the computed THF equilibrium slightly favours trans, so epimerisation would reduce, not raise, the cis fraction.
4. **Systematic DFT error** for arene–perfluoroarene dispersion and electrostatics. All three methods include dispersion, and all predict a trans bias for A.

---

## 6. Limitations

- Implicit solvation (CPCM, ε 4.76) only. There are no explicit CPME, ion-pair or counter-ion environments, and no H2/catalyst-regeneration steps (outside scope).
- The free borohydride + free cation reference is used. Ion-pair association free energies are not computed, so absolute barriers are approximate; ΔΔG‡ does not depend on this choice.
- TS sampling covered 2–4 converged TSs per face per competition. The searches were seeded from docking and, for C, from the converged B TSs. A docking-seeded C cis guess collapsed and was cancelled, and one B cis search drifted and was cancelled.
- Quasi-RRHO entropies at B97-3c were transferred to the higher-level single points. The thermal/entropic (G − E) terms shift the cis − trans differences by 0.3–1.3 kcal/mol (largest for D4A: ΔE +1.64 vs ΔG +0.36), so low-frequency modes matter at this level.
- The D4 + A competition disagrees in sign with experiment at every level tested, so the computed A→B magnitude (−2.6 to −3.5) is not quantitatively reliable.
- Borane descriptors were evaluated at 353.15 K in a CPME-like continuum, whereas the K4 screen ran at 323 K in diisopropyl ether (ε ≈ 3.9). Only relative trends are used.
- GFN2-xTB ranks the hydride-delivery faces incorrectly relative to DFT (trans favoured for all catalysts), so it served only for generating guesses.

## 7. Resource use

| Category | Jobs | Cores | Wall time per job |
|---|---|---|---|
| TS optimisations + frequencies | 31 | 8 each | 12,000–53,000 s (D4Ccis1: 51,448 s) |
| Monomer Opt+Freq | — | 4–8 | 2,300–61,000 s |
| 36-frame SP screens | 4 | 8 | 9,600–12,700 s |
| Higher-level SPs | — | 4–8 | 60–1,700 s |
| Fragment SPs | — | 4 | 50–120 s |
| Python analyses | — | 1 | 1–8 s |
| Docking | — | 48 | 50–480 s |

- **Totals:** 136 managed jobs (131 succeeded, 3 failed, 2 cancelled), about 2,270 reserved core-hours (Σ wall time × reserved cores), of which about 2,230 were native ORCA/xTB.
- **Peak memory:** about 26 GB RSS per 8-core TS job.
- The full ledger is in `research/results/job_ledger.txt`.

## 8. Key files

- **Final thermochemistry:** `research/results/final_thermochemistry.json` (copy of `outputs/execution_jobs/job_157aaa083bd14c2c8e2ad9f31a80e789/outputs/final.json`).
- **Method sensitivity:** `research/results/method_sensitivity.json` (from job_2efae06e…).
- **Distortion/interaction:** `research/results/distortion_interaction.json` (from job_d787808f…).
- **Geometry and contacts:** `research/results/geometry_descriptors*.json`, `research/results/aryl_contacts*.json`.
- **Restrained screen:** `research/results/spscreen.json`.
- **Configs:** `research/analysis/config_final_v2.json`, `config_highlevel_v3.json`, `config_distint_v2.json`.
- **Inputs:**
  - TS searches: `research/ts`, `research/ts2`, `research/tsC`, `research/tsC2`.
  - Monomers: `research/mono*`.
  - Single points: `research/sp_hl`, `research/distint`.
- **ORCA logs:** `outputs/execution_jobs/<job_id>/stdout.log`. The job IDs are listed in `research/analysis/config_*.json` and in `research/results/job_ledger.txt`.
- **Code:** `code/01`–`17_*.py`.
