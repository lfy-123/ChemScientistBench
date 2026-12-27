# Case 12 — Mechanism and cis/trans selectivity of the thioxanthone-sensitized ring-expansive cyclopropanation of S

**Direct answer.** Under thioxanthone (10 mol%) / 395 nm LED / DMSO / N2 / room-temperature conditions, substrate **S** (methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate) reaches its triplet surface, undergoes a **barrierless 5-exo addition of the terminal alkene carbon C8 to the ketone carbonyl carbon C18** (profile maximum 1.75 kcal/mol), then **cleaves the original ring bond C18–C5 with carbonyl re-formation (2.63 kcal/mol barrier)** to give the ring-expanded 1,3-diradical **D2** (radicals at C5 and C7; 1.5 kcal/mol below D1 at xTB, 12.4 kcal/mol at DFT). Intersystem crossing occurs at this **open diradical**, where the T1–S0 gap collapses to **9.3 kcal/mol** (cis-arranged conformer: 16.0 kcal/mol) versus 73–75 kcal/mol at closed-cage geometries. Singlet closure C5–C7 is barrierless from both precursor arrangements, and the matched comparison gives **E_trans – E_cis = +18.66 kcal/mol**: the **cis product relative configuration (CO2Me and Ph on the same face of the cyclopropane)** is predicted to be favored in formation. Product stability (P_trans – P_cis = 18.96 kcal/mol xTB / 25.39 kcal/mol DFT) points the same way but is reported separately from the formation comparison, per the authorized route.

---

## 1. Models and conditions

| model id | method | conditions | role |
|---|---|---|---|
| `model_xtb` | GFN2-xTB, xtb 6.7.1, ALPB(DMSO) | opt vtight, Hessian/RRHO at 298.15 K, uhf = 0 (singlet) / 2 (triplet) | geometries, relaxed scans, thermochemistry, state screening |
| `model_dft` | wB97X-D4/def2-SVP, ORCA 6.1.1, CPCM(DMSO) | single points at xTB geometries; TD-DFT (native `%tddft` block, nroots 6–8, triplets true/false) | refined state energies, vertical gaps, state characters |
| `model_struct` | RDKit 2025.09.5, ETKDGv3 + MMFF/UFF | 30–300 conformers per molecule; cis/trans imposed and verified by cyclopropane-plane face tests | structure seeds, connectivity validation against `data/molecules.json` bond tables |

All energies are electronic single-point energies unless labeled Gibbs (G, RRHO 298.15 K, 1 atm, ALPB/CPCM DMSO implicit solvent, isolated-molecule standard state). Sensitizer is not part of the thermodynamic cycles (substoichiometric, 10 mol%). Geometry files: `outputs/final_structs/*.xyz`; scans: `outputs/execution_jobs/job_*/xtbscan.log`.

## 2. Reactive-state access (question 1)

| quantity | TD-DFT / DFT | xTB | evidence |
|---|---|---|---|
| TXO S1 (bright, vertical) | 4.21 eV = 97.1 kcal/mol (f = 0.167) | — | `ev_orca_txo_tddft` |
| TXO T1 (vertical) | 3.358 eV = **77.4 kcal/mol** (TD-DFT); UDFT gap 76.17 | 59.69 | `ev_orca_txo_tddft_trip`, `m_txo_t1_vert_dft`, `m_txo_t1_vert_xtb` |
| S T1 (vertical) | 3.884 eV = **89.6 kcal/mol** (TD-DFT); UDFT gap 99.78, alkene/aryl-conjugated (spin: C8 0.23, C9 0.69, C11 0.71, C13 0.59) | 85.64, carbonyl n→π* (spin: C18 0.43, O19 0.47) | `ev_orca_s_tddft`, `ev_orca_s_trip`, `m_s_t1_vert_dft`, `m_s_t1_vert_xtb` |
| ΔE_ET (vertical, TD-DFT) | **+12.13 kcal/mol** (endergonic) | — | `m_t1_tddft` |

**Interpretation.** At matched vertical definitions, energy transfer from TXO T1 to the substrate T1 is endergonic (12.1 kcal/mol at TD-DFT; 23.6 kcal/mol at UDFT with a different resolved T1 character). The xTB and DFT vertical solutions disagree on T1 character (carbonyl n→π* vs alkene-conjugated π→π*) — a method sensitivity recorded as an unresolved item. What makes the reactive state accessible is the **adiabatic** comparison: the substrate T1 surface relaxes steeply downhill to diradical minima far below the vertical origin — D1 at −34.3 kcal/mol and D2 at −36.5 kcal/mol relative to the vertical T1 at xTB; **−58.6 kcal/mol for D2 at DFT** (`m_t1_to_d2_dft`). Once nuclear relaxation is included, the S T1 surface lies well below the TXO T1 (77.4 kcal/mol), so the 395 nm photon (72.4 kcal/mol) exciting TXO, followed by ET/ISC and relaxation onto the diradical basin, is energetically consistent. A photon energy alone does not establish the reactive state; the adiabatic diradical energies do. No ET/ISC rates were computed (out of scope).

## 3. Skeletal pathway: bond formation, cleavage, ring expansion (question 2)

The product connectivity (bicyclo[5.1.0]octanone) requires: new bond **C8–C18**, loss of **C18–C5**, retention of C7–C8 (from C7=C8), and new bond **C5–C7**. Sequence on the triplet surface:

1. **C8–C18 formation (5-exo-trig radical addition).** Relaxed scan of d(C8,C18) 4.70 → 1.55 Å (16 points, uhf = 2, `ev_scan_addition`): the profile descends monotonically after the van der Waals region; **maximum 1.75 kcal/mol** above the start — effectively barrierless. Product: bicyclic alkoxy/alkyl diradical **D1** (C8–C18 1.545 Å, C18–O19 1.295 Å, radicals C7 and O19), a true triplet minimum (0 imaginary modes, `ev_xtb_d1_hess`), E = −55.5721 Eh (−34.3 kcal/mol vs vertical T1).
2. **C18–C5 cleavage with carbonyl re-formation.** Relaxed scan of d(C5,C18) 1.65 → 2.80 Å (`ev_scan_cleavage`): barrier **2.63 kcal/mol**; C18=O19 re-forms (1.211 Å in D2). Product: ring-expanded 1,3-diradical **D2** (radicals C5, C7), triplet minimum (0 imaginary modes), E = −55.5755 Eh, **1.5 kcal/mol below D1** (xTB); DFT refinement: D2 − D1 = −12.4 kcal/mol (`ev_orca_d1_trip` vs `ev_orca_d2_trip`).
3. **D2 conformer ensemble.** Eight conformers c0–c7 optimized (`ev_xtb_d2_conformers`): c0–c4 trans-arranged (ester C3 and phenyl ipso C9 on opposite faces of the C5–C7–C19 cyclopropane plane; −55.5705 to −55.5755 Eh), c5–c7 cis-arranged (−55.5676 to −55.5687 Eh). Lowest cis conformer c6 lies **4.99 kcal/mol** above c0 (`m_cis_precursor_cost`).

Arithmetic for the key DFT comparisons (Eh):
- S vertical T1: −845.828279419546 − (−845.987282477691) = 0.159003 Eh = 99.78 kcal/mol
- D2 vs S vertical T1: −845.921666408335 − (−845.828279419546) = 0.093387 Eh = **−58.60 kcal/mol**
- D2 vs D1: −845.921666408335 − (−845.901930085125) = 0.019736 Eh = −12.38 kcal/mol

## 4. Intersystem crossing region

T1–S0 electronic gaps at fixed geometries (xTB singlet SP at triplet-minimum coordinates, `ev_xtb_d2c0_sing`, `ev_xtb_d2a_cis_sing`, `ev_xtb_d2a_trans_sing`):

| geometry | gap (kcal/mol) |
|---|---|
| open D2 c0 (trans-arranged) | **9.26** |
| open D2 c6 (cis-arranged) | 15.96 |
| closed cage D2a cis | 73.6 |
| closed cage D2a trans | 74.8 |

Along the closure coordinate the surfaces diverge steeply: a triplet relaxed scan of d(C5,C7) from cis-arranged D2 c6 rises **+30.8 kcal/mol** while closing (`ev_scan_close_c6_trip`), whereas both singlet closure scans descend monotonically. ISC is therefore located at the **open ring-expanded diradical**, before C5–C7 closure; closure itself runs on S0. Caveat: xtb cannot represent a broken-symmetry singlet for this even-electron diradical, so the open-geometry singlet is a forced closed shell and the 9.3 kcal/mol gap is an upper bound; no MECP optimization was performed.

## 5. cis/trans formation preference (question 3)

**Precursor definition (explicit).** The common ISC precursor is the **singlet at the D2 triplet-minimum geometry** (E_prec = −55.590278 Eh). Both selectivity comparisons start from this single defined state, so they measure the *formation* branch, not product stability.

**Matched singlet closure comparisons** (relaxed scans d(C5,C7) → 1.51 Å, uhf = 0):
- from cis-arranged c6 (`ev_scan_close_c6`): endpoint −55.660508 Eh, configuration stays **cis** (face test); ΔE_cis = −55.660508 − (−55.590278) = 0.070230 Eh = **−44.07 kcal/mol** (`m_closure_cis`)
- from trans-arranged c0 (`ev_scan_close_c0`): endpoint −55.630774 Eh, configuration stays **trans**; ΔE_trans = −55.630774 − (−55.590278) = 0.040496 Eh = **−25.41 kcal/mol** (`m_closure_trans`)
- **ΔΔE = ΔE_trans − ΔE_cis = +18.66 kcal/mol** (`m_dd_closure`) → cis formation favored

Both scans are monotonically downhill — **closure is barrierless on S0 from either arrangement**, so the endpoint energy difference is the formation preference.

**Matched triplet closed-cage comparison** (true minima with C5–C7 already formed, 0 imaginary modes): E(D2a_trans) − E(D2a_cis) = −55.520592 − (−55.523401) = **+1.76 kcal/mol** electronic (`m_dd_closure_triplet`); Gibbs (RRHO 298.15 K): −55.270099 − (−55.271963) = **+1.17 kcal/mol** (`m_gibbs_dd_closure`). Same sign — an independent check of the cis preference.

**Precursor cost.** Reaching the cis-arranged diradical conformers costs 4.99 kcal/mol (c6 vs c0) — an order of magnitude smaller than the 18.66 kcal/mol closure preference, so the conformer equilibrium does not overturn the prediction.

**Distinct from product stability** (question 4 distinction). E(P_trans) − E(P_cis) = −55.629507 − (−55.659722) = **+18.96 kcal/mol** xTB; DFT: −845.950698 − (−845.991164) = **+25.39 kcal/mol**; Gibbs difference +19.96 kcal/mol. These compare relaxed isolated products and are reported separately (`m_product_stability`, `m_gibbs_products`); the formation prediction rests on the matched precursor comparison above. Gibbs reaction energies from S (298.15 K): G(P_cis) − G(S) = **−1.81 kcal/mol**; G(P_trans) − G(S) = +18.15 kcal/mol.

## 6. Connecting selectivity to the skeletal pathway (question 4)

The full computed chain, with all energies in kcal/mol:

**S (S0) → [395 nm → TXO excitation] → S T1 (vertical 89.6–99.8 above S0; endergonic ET +12.1 from TXO T1 at 77.4) → adiabatic relaxation → D1 (−34.3 vs vertical T1) → [addition, ≤1.75 barrier] already merged → D2 (−36.5 xTB / −58.6 DFT) → ISC window (gap 9.3–16.0) → S0 diradical → barrierless closure → P_cis (−44.1 from common precursor) or P_trans (−25.4)**

Contrary pathways reconciled:
- **Triplet closure alternative.** Closed-cage triplet stationary points D2a_cis/D2a_trans are genuine minima (0 imaginary modes) and geometrically near-coincident with the corresponding singlet product minima, which could suggest a triplet closure route. However they lie **32.7–34.5 kcal/mol above the D2 triplet minimum** and **73–75 kcal/mol above their own singlet states**, and the triplet surface rises +30.8 kcal/mol along the closure coordinate — they are not competitive with ISC-then-close. No TS connecting D2 to D2a was located, so the exclusion is energetic, not connectivity-based (unresolved).
- **Naive cis-closure failures.** Hand-built/flipped cis closed-cage guesses either failed SCF convergence or relaxed back to open D2 (C5–C7 2.482 Å) under GFN1/GFN2 optimization (`ev_unconverged_attempts`) — the cis closed-cage basin is narrow and required graph-explicit embedding of the C5–C7 bond (`ev_d2a_build`) plus GFN1 preoptimization. This is a methodological finding about the potential-energy surface, consistent with a sloped-crossing region near the product geometry.
- **1,5-H-transfer** from the same T1 was retained as an uncomputed competing hypothesis per the authorized route (out of computed scope).

## 7. Validation evidence

- **Connectivity**: all five computed molecules match the supplied bond tables in `data/molecules.json`; mapped product bonds = S bonds − C18–C5 − C7=C8 + C8–C18 + C5–C7 (verified programmatically, `ev_struct_build`).
- **Minima**: Hessian on S, TXO, D1, D2 c0, D2a cis/trans, P_cis, P_trans — **0 imaginary modes** each.
- **Triplet spin**: ORCA ⟨S²⟩ = 2.01–2.06 for all triplets (acceptable contamination).
- **State characters**: Mulliken spin populations (xTB) and ORCA spin-density analysis (alkene-conjugated S T1; n→π* TXO T1).
- **cis/trans assignment**: cyclopropane-plane face tests at every construction and scan endpoint (sign of dot(normal, substituent vector)); cis endpoints stayed cis and trans endpoints stayed trans in all closure scans.
- **SCF/termination**: every ORCA job terminated normally with converged SCF; every xtb optimization converged (iteration counts in evidence).

## 8. Unresolved items

See `report/results.json` → `unresolved` (7 items): (1) endergonic vertical ET cannot certify sensitization without exciplex/ET modeling; (2) T1 character is method-sensitive (n→π* vs π→π*); (3) open-geometry singlet gap is an upper bound (no broken-symmetry xtb singlet, no MECP optimization); (4) TS structures for addition/cleavage not separately optimized with IRC; (5) 1,5-H-transfer path uncomputed; (6) triplet-closure alternative excluded energetically only; (7) xTB-level selectivity gap likely overestimated; no dr/yield predicted (out of scope).

## 9. Output files

- `report/results.json` — machine-readable submission (models, states, metrics, claims, evidence, unresolved)
- `outputs/final_structs/*.xyz` — all optimized geometries referenced by state ids
- `outputs/execution_jobs/job_*/xtbscan.log` — relaxed scan profiles (addition, cleavage, cis/trans closure, triplet closure)
- `outputs/energy_tables.json`, `outputs/metrics_calc.json` — consolidated intermediate energy tables
- `code/*.py`, `code/xcontrol_*` — reproducible build scripts and scan inputs
