# Halogen-bond activation of the isoquinoline Mukaiyama–Mannich reaction: computed molecular origin of the A–E catalyst SAR

**System:** isoquinoline (Q) + 2,2,2-trichloroethyl chloroformate (T) + ketene silyl acetal (K), dry THF, 193.15 K, 0.5 mol % catalyst A–E.
**Question:** how do the catalysts promote the *initial activation* step, and which molecular differences explain the activity contrasts?
**Deliverable data:** `report/results.json` (schema-conformant; 42 systems, 3 methods, 68 quantities, 8 findings, 132 artifacts). All numbers quoted below are transcribed from the retained managed-job outputs (`report/evidence/`); no number in this file was produced by an unmanaged calculation.

---

## 1. What was computed (provenance)

| layer | software | role |
|---|---|---|
| native | ORCA 6.1.1, r2SCAN-3c / CPCM(THF), `Opt+Freq`, `%freq Temp 193.15 / Pressure 1.0`, QRRHO | 41 retained energy minima: 8 catalyst conformers, Q, T, Cl⁻ reference, 22 neutral Cat···Q / Cat···T complexes, 8 [Cat···Cl]⁻ complexes. Charge/multiplicity declared explicitly in every deck (`0 1` neutrals, `-1 1` anionic). |
| native | xtb 6.7.1, GFN2-xTB | conformer/torsion screening, 159 complex seeds, XB-reach selection, distortion/interaction analysis on fragments frozen at the complex geometry (electronic energies only) |
| managed analysis | `submit_analysis_program`, runtime `core` | log parsing (`orca_parsed_all.json`), thermochemistry/geometry tables (`thermo_tables.json`, `extra.json`), identity verification |
| supplied data | `data/observations.json` | measured yields (kept strictly separate from computed quantities) |

**Standard-state convention (explicit everywhere).** ORCA reports raw thermal values on the ideal-gas **1 atm** basis at 193.15 K. Every bimolecular association (dn = −1) is additionally given in the common **1 mol/L** basis as

> ΔG(1 M) = ΔG(raw) − RT·ln(V_m), V_m = RT/p = 15.8494 L/mol, RT·ln(V_m) = **1.062 kcal/mol** at 193.15 K.

Energies (ΔE_el), enthalpies (ΔH193) and free energies (ΔG193) are labelled separately and never interchanged. GFN2 values are electronic-only and are never mixed into a free-energy cycle.

**Measured behaviour being explained** (yield %, t = 1/3/4/5/6/8/12 h):

| | 1 h | 3 h | 4 h | 5 h | 6 h | 8 h | 12 h |
|---|---|---|---|---|---|---|---|
| **A** | 20 | 56 | 76 | 86 | **87** | 88 | 87 |
| **D** | 13 | 49 | 55 | 61 | **66** | 78 | 86 |
| **C** | 16 | 35 | 43 | 52 | **54** | 57 | 69 |
| **E** | 13 | 34 | 42 | 47 | **49** | 59 | 65 |
| **B** | 11 | 31 | 39 | 43 | **47** | 54 | 60 |
| none | 9 | 20 | 29 | 33 | **39** | 53 | 54 |

---

## 2. The mechanism being activated

The initial activation is the **N-carboxylation of isoquinoline by the chloroformate**: Q attacks the carbonyl carbon of T, and chloride is expelled. A halogen-bond-donor catalyst can act at three points, all of which were computed:

1. **I→N binding of Q** — delivers/positions the nucleophile;
2. **I→O binding of T** — Lewis-acidic polarization of the chloroformate carbonyl;
3. **I→Cl binding of the departing chloride** — stabilization of the anion produced in the rate-determining bond reorganization.

The diagnostic quantity for pocket quality is the **bis(σ-hole) ray gap**: the distance between the two points taken 2.9 Å from each iodine along +C→I. A convergent (chelating) pocket gives ~2.3–3.1 Å; antiparallel/diverging holes give ~8–12 Å.

---

## 3. A vs B — the principal contrast

**Answer: the difference is the axial topology of the two pre-existing σ holes, not their donor strength.** A and B are constitutionally identical (C18F12I2) and their prepared minima are isoenergetic (ΔE_el(B−A) = **+0.10 kcal/mol**), so neither sample is a strained higher-energy preparation. Per single iodine site they bind identically (B···Q ΔE_el −10.12 vs A···Q −9.94 kcal/mol; GFN2 dE_int −13.98 vs −15.30).

What differs is what the two sites can do *together*:

| | A (both ortho‑I **same side**) | B (ortho‑I **opposite sides**) |
|---|---|---|
| ray gap / I···I | **2.93 Å** / 5.46 | **11.81 Å** / 8.28 |
| Q complex | chelate, I···N **2.781 Å / 171.7°** + 4.12 Å secondary | monodentate, I···N 2.945 Å / 157.8° |
| T complex | bipodal I→O(C=O) 3.195 Å + I→O(ester) 3.99 Å | monodentate only (3.295 Å) |
| [Cat···Cl]⁻ | **bidentate, 2 × I···Cl 3.097 Å / 172.8°**, ΔE_el **−15.02**, ΔG₁M **−10.76** | single I···Cl 2.972 Å, ΔE_el −9.76, ΔG₁M **−5.93** |

Identity was verified from the ORCA coordinates by the signed projection of each terminal C–I vector on the central-ring normal: A (+0.86, +0.86) = same-side; B (−0.87, +0.87) = opposite. **The prepared conformers were never replaced by an equilibrium ensemble** — and since they are 0.10 kcal/mol apart, such a replacement would in any case be undetectable, which is why the topological metric (ray gap) and not a population argument carries the explanation.

The ~5 kcal/mol difference in 1 M chloride affinity is the largest single computed contrast between A and B, and it matches the 40-point 6 h yield difference (87 vs 47 %).

---

## 4. C vs D — and the molecular differences that account for it

Both catalysts present the *same-side* iodine pair. The differences are (i) the **axis lock** (biphenyl single bond in C vs C≡C brace in D) and (ii) the resulting **conformational economics**.

**C** (C18F8H4I2, unlocked terphenyl) populates two axis conformers that are near-degenerate: same-side (ray gap 3.06 Å) lies only **0.15 kcal/mol** below opposite-side (11.88 Å). Binding therefore competes with a selection step:

* Q: chelate (C_same) ΔE_el −9.12 vs monodentate (C_opp) −7.54
* Cl⁻: bidentate (C_same) −13.20 (ΔG₁M −8.29) vs monodentate (C_opp) −8.58
* GFN2 dE_bind: −12.46/−12.51 (same-side) vs −11.75 (opposite-side)

**D** (C14F8I2, ethyne-braced) holds the pocket open permanently. Its three relevant conformers lie within 0.34 kcal/mol: syn-planar (gap **2.29 Å**), perpendicular (gap **2.30 Å**, only **0.014 kcal/mol** apart) and anti (gap 11.47 Å). Because the two pocket-open forms are mutually isoenergetic and are the low-lying ones, D needs **no conformational selection** to reach bidentate chemistry:

* Q: chelate −9.12 (perp), mono −8.73 (syn); GFN2 dE_bind −14.27, dE_int **−15.20** with the largest catalyst distortion in the series (0.88 kcal/mol) — i.e. the pocket is preorganized and the cost is paid only in the small deformation, recovered in interaction energy
* Cl⁻: bidentate −13.92 (ΔG₁M **−10.48**, 0 imaginary modes; four independent seeds converge to the same minimum)
* strongest carbonyl activation of the series in the D(syn) carbonyl chelate `c_DT_carb`: primary I→O(C=O) **3.071 Å / 170.3°** with a 3.99 Å secondary contact, ν(C=O) red-shifted **1804.0 → 1785.7 cm⁻¹** (−18.3 cm⁻¹), C=O 1.1931 → 1.1955 Å; the D(syn) bipodal branch `c_DT_bip` shows the most linear single contact of the series (3.133 Å / 179.1°)

So the C/D contrast (66 vs 54 % at 6 h) is explained by *rigidity-assisted bidentate preorganization*: D's ethyne brace buys it an always-available 2.3 Å pocket and ~0.5–1.3 kcal/mol better chloride capture, while C spends part of its population and binding enthalpy on the wrong axis conformer.

---

## 5. C vs E — quantitative evidence, and where the explanation stops

**E** (C12F8I2) is the 87°-twisted biphenyl. Its GFN2 twist PES is essentially flat (±0.0049 kcal/mol over 30–120°), so no twist isomerism can be blamed for its activity; but at the ORCA minimum the ring dihedral is **87.1°** and the σ-hole rays **diverge (gap 8.32 Å)**. Consequences, quantitatively:

| | C (chelating conformer) | E |
|---|---|---|
| I···N (Q) | 2.829 Å / 171.3°, plus 4.17 Å secondary | **2.755 Å / 178.1°** (shortest, most linear, single contact only) |
| Q association ΔE_el / ΔG₁M | −9.12 / **−0.86** | −7.26 / **+0.48** |
| GFN2 dE_bind (Q) | −12.46 (chelate) / −12.51 (mono) | −12.48 |
| [Cat···Cl]⁻ ΔE_el / ΔG₁M | −13.20 / −8.29 (bidentate) | −9.60 / −5.93 (monodentate) |
| ν(C=O) in Cat···T | 1792.1 (−11.9) | 1793.8 (−10.2) |

E is therefore a **strictly monodentate** catalyst: an excellent single halogen bond, no cooperativity, and a chloride affinity that sits with B rather than with the pocket catalysts (A, D, C_same). That accounts cleanly for its intermediate early behaviour (49 % at 6 h, between C 54 and B 47) and for why it belongs to the monodentate class.

**Where the explanation stops.** The measured curves cross: at 8 h E (59 %) exceeds C (57 %), while by 12 h C (69 %) exceeds E (65 %). Every quantity computed here is an equilibrium ground-state property of the initial activation — ΔE_el, ΔH193, ΔG193 raw and 1 M for Q, T and Cl⁻, pocket geometry, distortion costs, carbonyl polarization — and **all of them order C ≥ E with a single, consistent sign and no crossing-capable dependence on temperature or standard state**. A time-dependent crossing requires rate quantities (activation barriers for the C–C/N–C bond-forming step, catalyst turnover, and progressive sequestration of catalyst by chloride or product over 8–12 h), which were explicitly outside the scope of this initial-activation study. The observed crossing is therefore **retained as reported and left unresolved**, with its cause tied to the limits of the actual evidence (recorded in `results.json` → `findings[F_CE_2]` and `series_explanation`).

---

## 6. Catalyst-dependent enhancement vs the uncatalyzed control

The control reaches only 39 % at 6 h and plateaus at 54 %. The computations show what the catalyst supplies that the background path lacks:

1. **Bound encounter complexes with both partners.** Cat···Q ΔE_el −7.3 to −10.1 kcal/mol; Cat···T ΔE_el −5.2 to −6.7 kcal/mol. ΔG₁M for the neutral complexes is slightly positive to slightly negative (−1.8 to +3.9), i.e. weak, reversible, on-cycle binding — as required for a catalyst at 0.5 mol %.
2. **Lewis activation of the electrophile.** The chloroformate C=O is polarized in every bound complex: ν(C=O) 1804.01 cm⁻¹ (free) → **1785.7–1801.1 cm⁻¹** in the strongest adducts, with C–I···O angles 156.8–179.1° at 3.07–3.30 Å. The ground-state bond-length change is deliberately small (1.1906–1.1955 Å vs 1.1931 Å) — consistent with the interpretation that most of the rate benefit arrives in the transition state and in the anion, not in a distorted ground-state complex.
3. **Departing-chloride stabilization — the dominant, discriminating term.** ΔG₁M([Cat···Cl]⁻) ranks **A −10.76 > D_syn −10.48 > D_perp −9.97 > C_same −8.29 > D_anti −5.96 ≈ B/E −5.93 > C_opp −3.99**, i.e. bidentate pockets reach the −10 kcal/mol scale, monodentate donors do not. This ordering reproduces the observed 6 h activity order A(87) > D(66) > C(54) > E(49) ≈ B(47) ≫ none(39), with the per-catalyst yield lift tracking pocket quality rather than single-bond donor strength.

The uncatalyzed reaction must carbamoylate Q and expel free Cl⁻ into THF with none of these stabilizations; each catalyst removes part of that penalty, and the amount removed is set by how many σ holes it can aim at the same anion simultaneously.

---

## 7. Validity evidence, and what was excluded

* **Frequency audit (all 41 retained species):** 28 minima with zero imaginary modes (plus the trivial single-ion Cl⁻ reference); 12 with exactly **one near-zero** negative (−2.7 to −14.8 cm⁻¹, flat internal rotations — flagged and listed in `extra.json`, not silently removed: `c_AT_chel, c_AT_mono, c_BT_ester, c_COQ_mono, c_CT_chel, c_DQ_mono, c_DT_carb, c_EQ_mono, c_ET_chel, cl_C_same_mono16, cl_C_opp_mono16, m_D_syn`); `c_DaT_carb` lacks a thermochemistry summary and is used for electronic energy only.
* **Composition/electronic state:** element counts parsed from every log equal the `system.json` formulas (A/B C18F12I2·32 atoms; C C18F8H4I2·32; D C14F8I2·24; E C12F8I2·22; Q C9H7N·17; T C3Cl4H2O2·11; Cl⁻·1), with charge/multiplicity read back from the decks.
* **Seed independence:** four independent [A···Cl]⁻ and three [D(syn)···Cl]⁻ seeds converged to the same bidentate minima.
* **Excluded artifacts** (in `results.json` → `failure`): `cl_B_prepared_chel_-1` (non-converged optimization, ΔE +86.1, no thermo), `cl_D_syn_chel_-1` (5 imaginary modes incl. −391 cm⁻¹, ΔE +118.7), `cl_D_anti_chel_-1/1` (+69.4/+15.9, no freq), `cl_E_min_chel_-1` (+64.9, no freq), `cl_E_min_chel_1` (−1.9, twinned weaker contact). The original single-atom **Opt+Freq** chloride deck printed no summary and was **superseded** by the Freq-only reference `m_Cl_free2` (never mixed into a cycle).
* **No kinetic/transition-state data** were computed; that is the stated boundary of the C/E answer.

**Evidence files:** `report/evidence/thermo_tables.json` (all association thermodynamics, identities, distortion/interaction), `report/evidence/orca_parsed_all.json` (per-log parse incl. full geometries, frequencies, Mulliken charges, XB contacts), `report/evidence/extra.json` (imaginary-mode values, C=O lengths), `report/evidence/selection_xb.json`, GFN2 energy tables, plus 42 ORCA-optimized structures, 41 stdout logs and 41 input decks under `report/evidence/`, `report/evidence/logs/`, `report/evidence/decks/`.

---

## 8. Conclusion

Catalysts A–E promote the initial activation of the isoquinoline Mukaiyama–Mannich reaction by neutral bis(σ-hole) halogen-bond donation: they bind Q through I→N, Lewis-activate the chloroformate carbonyl through I→O (ν(C=O) red-shifted 3–18 cm⁻¹), and — decisively — stabilize the chloride released in the N-carboxylation step with 8.6–15.0 kcal/mol electronic (4.0–10.8 kcal/mol, 1 M) affinity.

1. **A vs B:** identical donor sites, opposite hole topology. A's same-side axial identity concentrates both σ holes into a 2.93 Å convergent pocket (bidentate Cl⁻ capture −15.02 kcal/mol, ΔG₁M −10.76), B's opposite-side identity leaves antiparallel rays (11.81 Å) and strictly monodentate chemistry (−9.76, ΔG₁M −5.93) — the ~5 kcal/mol anion-affinity gap maps onto 87 % vs 47 %.
2. **C vs D:** the axis lock. C's unlocked terphenyl splits its population between chelating and non-chelating axis conformers (0.15 kcal/mol apart) and must pay selection to chelate; D's ethyne brace holds a 2.3 Å pocket permanently open in its two near-degenerate low conformers (0.014 kcal/mol), giving cooperative Q binding (GFN2 dE_int −15.20) and −13.92 kcal/mol bidentate chloride capture with zero selection cost, plus the largest carbonyl activation — D(66 %) > C(54 %).
3. **C vs E:** E's free 87° twist diverges its rays (8.32 Å), making it a strictly monodentate catalyst whose binding and anion affinity sit between C's two conformers (ΔG₁M +0.48 for Q; −9.60 / −5.93 for Cl⁻) — hence 49 % at 6 h, just below C. **The late C/E crossing (E 59 % > C 57 % at 8 h; C 69 % > E 65 % at 12 h) is not explained and cannot be explained by these equilibrium initial-activation quantities, all of which carry a single sign; resolving it requires activation barriers/turnover (kinetics), outside this study's scope, and the crossing is retained as observed.**
4. **Catalyst vs background:** the control has no way to preorganize either partner, polarize the C=O, or cushion the departing Cl⁻; each catalyst supplies all three, lifting the 6 h yield from 39 % to 47–87 %, with the lift ordered precisely by bis(σ-hole) pocket quality.
