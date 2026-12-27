# Electron-deficient [3]dendralenes PI1 and PI2 with methanethiolate in chloroform: site of addition, simple versus cyclic products, and the reliability of the prediction

All numbers below are computed Gibbs energies in chloroform at 298.15 K in the ideal 1 mol/L standard state, obtained with ORCA 6.1.1. Every value is traceable to a named managed job and a retained output file; the machine-extracted tables used to write this report are `outputs/execution_jobs/job_9882c195aabc443281b8f7c9bfd79043/outputs/report_facts.txt` and `outputs/execution_jobs/job_d1dc3982a4944049b768a28babb385c4/outputs/key_numbers.json`.

---

## 1. Direct answers

**Substrates.** PI1 (C13H14O5) is a cross-conjugated [3]dendralene built from three Michael acceptors around a central sp2 carbon: methyl ester **C1(=O12)–C2=C3** (C1 enoate, α = C2, β = C3), methyl ester **C6(=O13)–C5=C4** (C6 enoate, α = C5, β = C4), and a **cyclopent-1-en-1-one** ring **C24(=O25)–C20=C21–C22H2–C23H2–** attached at C20 to the central carbon C3 (ring enone, α′ = C20, β′ = C21). PI2 (C14H16O5) is the homologous substrate whose ring is a **cyclohexenone** (one extra CH2, C25=O26). Atom-map labels used throughout: **C2 = α, C3 = β (fully substituted, bears no H), C4 = γ, C5 = δ, C20 = α′ (fully substituted, bears no H), C21 = β′ (bears one H)**. In a species name `P<sulfur site>_<proton site>` the first index is the carbon that carries the thiomethyl group, e.g. `PI1_P4_C5` is S on C4, H on C5.

| # | Question | Answer |
|---|---|---|
| 1 | Preferred monoaddition site on PI1 | **C4 (the β carbon of the C6 enoate), proton on C5**: `PI1_P4_C5`, ΔG = **−3.01 kcal/mol** from PI1 + MeSH. Next: `PI1_P5_C4` +2.35, `PI1_P5_C2` +2.97, `PI1_P21_C20` +5.63 kcal/mol above it. |
| 2 | PI1: simple addition or cyclisation? | **Simple addition is the product.** The ring-closed adduct `PI1_CY4_5-21` is a genuine minimum, 8.50 kcal/mol *above* `PI1_P4_C5` (isomerisation, no standard-state term), but its formation route is cheap — the C5–C21 closure costs only 4.84 kcal/mol from the open enolate and the two carbons are already 3.34 Å apart. So the cyclic species is a **stable endpoint reached by an accessible route that is nevertheless not the thermodynamic sink**. |
| 3 | Is a second MeSH addition to PI1 competitive? | **Not from the dominant monoadduct.** `PI1_P4_C5 + MeSH → PI1_B_4_21` is **+3.15 kcal/mol** (four-level range +1.94 to +3.15). The overall `PI1 + 2 MeSH → PI1_B_4_21` is **+0.14 kcal/mol** (thermoneutral). This is a thermodynamic statement only; no barrier for the second step was computed and no product fraction was measured. |
| 4 | PI2: relative stability of simple versus cyclic products | **The cyclic class wins.** Best simple adduct `PI2_P5_C2` +0.25, `PI2_P5_C4` +0.40, `PI2_P4_C5` +0.77 kcal/mol (an unresolved trio). Best cyclic: **`PI2_CY4_5-21` −6.95 kcal/mol**, then `PI2_CY2_5-21` −1.18, hemiketal `PI2_CY4_5-KC` +5.90, `PI2_CY2_5-KC` +7.00. Cyclic-minus-simple (best vs best) = **−7.21 kcal/mol**. |
| 5 | Which PI2 connectivities are accessible, and how does PI1 differ? | **Only the C5–C21 bond formed from the C4-attack enolate**: barrier 3.42 kcal/mol (PI2) / 4.84 (PI1) above the enolate minimum; every other closure costs 28.7–80.1 kcal/mol. PI1 and PI2 are equally able to close that bond — the difference is in the **product**: the same connectivity is +5.49 kcal/mol for PI1 but −6.95 for PI2, because PI1 closes to a 5,5-fused framework and PI2 to a 5,6-fused one. |
| 6 | How reliable is this? | **Absolute reaction free energies are not precise enough to rank 1–2 kcal/mol differences; paired contrasts are.** Over 120 reactions computed at four levels the median spread is **4.48 kcal/mol** (max 10.34) and 46 change sign; the 16 curated paired contrasts have a median spread of **2.37 kcal/mol** and **14 of 16 keep their sign**. The identity of the best PI1 simple adduct, best PI1 cyclic adduct and best PI2 cyclic adduct is invariant at all four levels. |

---

## 2. What was done, in order, and how

Every calculation and every analysis program in this work ran as an observable managed job (native ORCA job or `submit_analysis_program`); no interpreter was invoked through a shell for numerical work. All job records are retained under `outputs/execution_jobs/<job_id>/` with `stdout.log`, `request.json` and declared output files.

| Stage | Action | Where |
|---|---|---|
| 1 | Build 71 species (RDKit RWMol, explicit bond orders/charges, ETKDGv3 + MMFF94s conformer, formula/charge/S-count checked) | `code/build_species.py` |
| 2 | 71 × ORCA `Opt Freq`, `! B97-3c CPCM(CHLOROFORM) TightSCF TightOpt Freq` | `research/job_map.json` |
| 3 | Parse thermochemistry, build 413 balanced reactions in six families, apply standard-state terms | `code/parse_thermo.py` |
| 4 | Thermodynamic-cycle / protonation analysis (20 enolate→product steps) | `code/cycle_check.py` |
| 5 | Three extra single-point levels on a 33-species subset, `$new_job` chained on the same geometry | `code/make_sp_decks.py`, `code/parse_sp.py` |
| 6 | 10 relaxed surface scans along each proposed forming C–C bond, 3.40 → 1.55 Å, 12 points | `code/make_scan_decks.py`, `code/parse_scans.py` |
| 7 | Equilibrium C···C distances for every candidate closure in the optimised enolates | `code/anion_geometry.py` |
| 8 | Geometry-based connectivity validation of all 71 optimised species | `code/validate_connectivity.py` |
| 9 | Ladders, ring-topology check, class partitions, accessibility summary | `code/build_key_numbers.py` |
| 10 | Paired contrasts across four levels + ranking invariance | `code/paired_contrasts.py` |
| 11 | Final fact table with exact hartree values and worked arithmetic | `code/report_facts.py` |

**Reference level** (all 71 species): B97-3c composite method (its own D3 dispersion and SRB correction) with CPCM(chloroform), `TightSCF TightOpt`, `Freq` for the harmonic analysis, 298.15 K, rigid-rotor harmonic-oscillator thermal correction, closed-shell singlets. Four MPI ranks per job (`%pal nprocs 4`, `%maxcore 2400–2500`).

**Sensitivity levels**, single points on the identical B97-3c geometry with the B97-3c thermal term: (sp1) r2SCAN-3c/CPCM(chloroform); (sp2) r2SCAN-3c/SMD(chloroform); (sp3) wB97X-D3/def2-TZVP with RIJCOSX and def2/J, CPCM(chloroform).

**Temperature** 298.15 K throughout; solvent chloroform as a continuum; nucleophile methanethiolate (MeS⁻), proton reservoir methanethiol (MeSH) at unit activity. RT = 1.98720425864083×10⁻³ × 298.15 kcal/mol = 0.5925 kcal/mol.

### 2.1 Standard-state bookkeeping (this is where such comparisons usually go wrong)

Initial anions and neutral protonated products have **different reference compositions** (anion: C14H17O5S⁻ for PI1; neutral: C14H18O5S), so they are never compared directly. Every comparison is a balanced equation, and the 1 atm → 1 mol/L term is applied explicitly:

$$\Delta G_{1\,\mathrm{M}} = \Delta G_{1\,\mathrm{atm}} + (n_{\text{products}} - n_{\text{reactants}})\,RT\ln(24.4654),\qquad RT\ln 24.4654 = 1.8943\ \mathrm{kcal/mol}$$

Two further conventions fix the numbers: the thermochemical analysis is the standard rigid-rotor harmonic-oscillator treatment of a 1 atm ideal gas, and the stationary-point character of every species is confirmed by the harmonic analysis, so no low-frequency mode was re-treated as a free rotor. The ideal-gas translational term is what makes the standard-state correction necessary.

- 2 → 1 reactions (enolate formation, neutral adduct formation, second addition): **−1.8943 kcal/mol**
- 3 → 1 (overall double addition): **−3.7887 kcal/mol**
- 2 → 2 (proton transfer) and 1 → 1 (isomerisation): **exactly zero**

This is a computational standard state, not an experimental concentration.

---

## 3. Result 1 — Where methanethiolate adds to PI1, and where the proton ends up

Two distinct questions are separated throughout: **which carbon the sulfur attacks** (which enolate forms) and **which carbon is protonated** (which neutral product results). They do not give the same answer, and the second one dominates the observed product.

**Enolates** (PI1 + MeS⁻ → A, 2→1, ss = −1.8943 kcal/mol; C14H17O5S⁻):

| enolate | S on | ΔG (kcal/mol) | rel. |
|---|---|---|---|
| `PI1_A_C21` | β′ | −3.08 | 0.00 |
| `PI1_A_C2` | α | −2.08 | 0.99 |
| `PI1_A_C5` | δ | +1.78 | 4.86 |
| `PI1_A_C20` * | α′ | +2.09 | 5.17 |
| `PI1_A_C4` | γ (β of C6 enoate) | +6.54 | 9.61 |
| `PI1_A_C3` | β | +17.20 | 20.28 |

\* `PI1_A_C20` failed geometry-based connectivity validation (§8) and is reported for completeness only.

**Neutral simple adducts** (PI1 + MeSH → P, 2→1; C14H18O5S):

| product | S on / H on | ΔG (kcal/mol) | rel. | mol fraction† |
|---|---|---|---|---|
| **`PI1_P4_C5`** | C4 / C5 | **−3.01** | 0.00 | 0.9750 |
| `PI1_P5_C4` | C5 / C4 | −0.66 | 2.35 | 0.0184 |
| `PI1_P5_C2` | C5 / C2 | −0.04 | 2.97 | 0.0065 |
| `PI1_P21_C20` | C21 / C20 | +2.62 | 5.63 | 7.5×10⁻⁵ |
| `PI1_P2_C3` | C2 / C3 | +3.53 | 6.54 | 1.6×10⁻⁵ |
| `PI1_P2_C21` | C2 / C21 | +3.84 | 6.85 | 9.6×10⁻⁶ |
| `PI1_P2_C5` | C2 / C5 | +3.94 | 6.95 | 8.1×10⁻⁶ |
| `PI1_P3_C2` | C3 / C2 | +6.41 | 9.42 | 1.2×10⁻⁷ |
| `PI1_P20_C21` | C20 / C21 | +7.08 | 10.09 | 4.0×10⁻⁸ |

† equilibrium mole fraction **within the nine-membered simple-adduct class** (sum = 1), from `outputs/execution_jobs/job_f8b9dd92073a43d19dbb124b41468f07/outputs/populations.txt`. Under the stated 1 M / unit-MeSH reservoir assumption this is an expectation, not a rate, not a kinetic ratio and not a measured fraction. The same calculation over the six enolates gives `PI1_A_C21` 0.842 and `PI1_A_C2` 0.157 within that class — the reversal relative to the neutral products is the protonation effect quantified below.

**Why the best nucleophile is not the best product.** The most stable PI1 enolate is the C21 (β′) adduct, yet its neutral product is 5.63 kcal/mol above `PI1_P4_C5`. The protonation step (a 2→2 reaction, no standard-state term) is decisive:

| enolate → product | ΔG(A) | ΔG(P) | protonation step |
|---|---|---|---|
| `PI1_A_C21` → `PI1_P21_C20` | −3.08 | +2.62 | **+5.70** |
| `PI1_A_C2` → `PI1_P2_C3` | −2.08 | +3.53 | +5.62 |
| `PI1_A_C5` → `PI1_P5_C4` | +1.78 | −0.66 | −2.44 |
| `PI1_A_C4` → `PI1_P4_C5` | +6.54 | −3.01 | **−9.54** |
| `PI1_A_C4` → `PI1_CY4_5-21` | +6.54 | +5.49 | −1.04 |

The C4-attack enolate is the *worst* of the accessible enolates as an anion and gives the *best* product, because protonation there is exergonic by 9.5 kcal/mol whereas protonating the C21 enolate costs 5.7. Thermodynamic control therefore selects an adduct of an enolate that is not the thermodynamic sink of the first step — a Michael addition followed by a non-trivial proton transfer, not a simple "attack at the most activated β carbon".

**Model-invariance of the assignment.** `PI1_P4_C5` is the lowest PI1 simple adduct at every one of the four levels, and the paired contrasts keep their sign at all four: P4_C5 − P5_C4 = −2.35/−2.60/−2.46/−1.81 (spread 0.78); P4_C5 − P5_C2 = −2.97/−3.15/−2.83/−0.90 (spread 2.26); P4_C5 − P21_C20 = −5.63/−5.15/−5.08/−6.39 (spread 1.31).

**Answer to Q1.** The preferred monoaddition product is `PI1_P4_C5` at −3.01 kcal/mol; the site is resolved in the sense that no other product ties it, but the two C5-attack adducts are only 2.4–3.0 kcal/mol behind, so they are a plausible minor channel rather than an excluded one. The best *enolate* (C21 attack) is a different species and would be the wrong answer if the anion were mistaken for the product.

---

## 4. Result 2 — PI1: a stable cyclic endpoint reached by an accessible route that is not the sink

Three claims must be separated, and each has its own evidence.

**(a) The route is accessible.** Relaxed surface scan along C5···C21 in `PI1_A_C4` (12 points, 3.40 → 1.55 Å, all other coordinates optimised at each point):

| r(C5–C21) / Å | 3.40 | 3.23 | 3.06 | 2.90 | 2.73 | 2.56 | 2.39 | 2.22 | 2.05 | 1.89 | 1.72 | 1.55 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ΔE vs first point (kcal/mol) | 0.00 | +0.05 | +0.61 | +1.88 | +3.53 | **+4.81** | +3.95 | +2.03 | −1.39 | −7.60 | −16.11 | −20.55 |

The highest point is **4.84 kcal/mol above the freely optimised enolate** (the first constrained point at 3.40 Å already lies 0.03 kcal/mol above that minimum, and the maximum is +4.81 relative to it), i.e. the closure is cheap — small on the scale of the ~20 kcal/mol stabilisation that follows it and of the 9.5 kcal/mol exergonicity of the competing protonation. It is not claimed to be barrierless: 4.8 kcal/mol in electronic energy is a real barrier, just a small one. Consistent with this, the two carbons are **3.337 Å** apart in the unconstrained `PI1_A_C4` minimum — a contact pair, not a geometry that has to reorganise. The reading offered here is that the C4-attack enolate already holds C5 over C21, so the closure costs bond formation rather than a conformational search; that is an interpretation of the computed distances and of the scan's flat start, not a separately computed conformational analysis.

**(b) The endpoint is stable.** At 1.55 Å the ring-closed anion lies **20.52 kcal/mol below** the open enolate of the same composition, and the neutral product `PI1_CY4_5-21` is a validated stationary point (normal termination, no imaginary frequency, connectivity confirmed by geometry-based validation). It is not a saddle or an artefact of the scan.

**(c) It is still not the product.** `PI1_CY4_5-21` = **+5.49 kcal/mol** from PI1 + MeSH, which is **8.50 kcal/mol above** `PI1_P4_C5`. That same-attack isomerisation is positive at all four levels (8.50 / 5.47 / 4.90 / 2.38; spread 6.12).

**Where the 8.50 kcal/mol comes from.** Cyclisation buys 20.5 kcal/mol of anion stabilisation but destroys it again on protonation: the proton must land on C20, which consumes the C20=C21 double bond and with it the ring-enone conjugation, so the protonation step is only −1.04 kcal/mol for the cyclic route versus −9.54 for the simple one (difference 8.50, which is exactly the isomerisation energy — the cycle closes to 10⁻⁶ kcal/mol). Any argument that reads the cyclic product's stability off the anionic intermediate would predict the wrong product. The correct statement is: **thermodynamic control selects the simple adduct, and the cyclic species is a genuine but higher-lying alternative that is kinetically reachable.**

---

## 5. Result 3 — A second MeSH addition to PI1: possible, not competitive

Five 1:2 adducts (C15H22O5S2) were computed. The best second-addition product is `PI1_B_4_21` in every case, and the incremental free energies from each monoadduct are:

| monoadduct | ΔG(monoadduct) | `PI1_B_4_21` from it |
|---|---|---|
| `PI1_P20_C21` | +7.08 | −6.94 |
| `PI1_P3_C2` | +6.41 | −6.27 |
| `PI1_P2_C5` | +3.94 | −3.80 |
| `PI1_P2_C21` | +3.84 | −3.70 |
| `PI1_P2_C3` | +3.53 | −3.39 |
| `PI1_P21_C20` | +2.62 | −2.48 |
| `PI1_P5_C2` | −0.04 | +0.18 |
| `PI1_P5_C4` | −0.66 | +0.80 |
| **`PI1_P4_C5`** | **−3.01** | **+3.15** |

The second step is downhill only from monoadducts that are themselves 2.6–7.1 kcal/mol above the dominant one (columns 2 and 3 are related by `ΔG(step) = ΔG(B) − ΔG(monoadduct) = 0.14 − ΔG(monoadduct)`), so it does not open a competitive route. From the dominant monoadduct it is **+3.15 kcal/mol** and stays positive at all four levels (+3.15 / +1.94 / +2.71 / +2.16; spread 1.21). The overall reaction

$$\mathrm{PI1} + 2\,\mathrm{MeSH} \longrightarrow \mathrm{PI1\_B\_4\_21},\qquad \Delta G = +0.14\ \mathrm{kcal/mol}$$

is **thermoneutral**: the electronic energy is strongly favourable (−30.44 kcal/mol) and the thermal/entropic term of binding a second equivalent (**+34.37 kcal/mol**) more than cancels it, the −3.79 kcal/mol standard-state term bringing the total to +0.14. That cancellation is the quantitative reason a bis-adduct yield cannot be argued from electronic energies.

**What this does and does not say.** It says the second addition is not *driven* from the observed monoadduct. It does **not** say the bis-adduct cannot form: no barrier for the second addition was computed, no rate or product fraction follows, and no product distribution was measured here. "Thermodynamically unfavourable by about 3 kcal/mol" and "kinetically inaccessible" are different statements and only the first is supported.

---

## 6. Result 4 — PI2: the cyclic class, and which cyclic connectivity

**Simple adducts** (PI2 + MeSH → P, C15H20O5S): `PI2_P5_C2` **+0.25**, `PI2_P5_C4` **+0.40**, `PI2_P4_C5` **+0.77**, `PI2_P21_C20` +2.75, `PI2_P2_C5` +3.90, `PI2_P2_C3` +4.27, `PI2_P2_C21` +7.87, `PI2_P3_C2` +8.39, `PI2_P20_C21` +10.23 kcal/mol. The first three are **not resolved**: P5_C2 − P5_C4 = −0.15 kcal/mol with a 2.01 kcal/mol four-level spread and a sign that flips (best-at-each-level flips between P5_C2 and P5_C4). As an equilibrium expectation within the nine-membered class the trio would split 0.451 / 0.353 / 0.188 (`outputs/execution_jobs/job_f8b9dd92073a43d19dbb124b41468f07/outputs/populations.txt`) — reported only to show that the model cannot choose between them, not as a predicted mixture. The class as a whole sits within 0.8 kcal/mol of the reactant, i.e. simple addition to PI2 is nearly thermoneutral, and it is 7.21 kcal/mol above the cyclic class.

**Cyclic adducts** (sixteen computed; the leading members):

| product | connectivity | ΔG (kcal/mol) | rel. |
|---|---|---|---|
| **`PI2_CY4_5-21`** | S at C4, new C5–C21 (C–C) | **−6.95** | 0.00 |
| `PI2_CY2_5-21` | S at C2, new C5–C21 (C–C) | −1.18 | 5.77 |
| `PI2_CY4_5-KC` | S at C4, hemiketal on ring C=O | +5.90 | 12.85 |
| `PI2_CY2_5-KC` | S at C2, hemiketal on ring C=O | +7.00 | 13.95 |
| `PI2_CY2_21-1` | S at C2, lactol on the C1 ester carbonyl | +12.30 | 19.25 |
| `PI2_CY4_5-1` | S at C4, lactol on the C1 ester carbonyl | +14.59 | 21.54 |
| `PI2_CY5_2-6` | S at C5, C2–C6 lactol on the C6 ester carbonyl | +15.30 | 22.26 |
| four-membered closures (5) | best two: `PI2_CY5_4-21` and `PI2_CY3_2-21` | 27.2 and 27.7; class mean 32.8 | |
| six-membered closures (2) | `PI2_CY2_21-6` and `PI2_CY20_21-6` | 27.8 and 31.6 | |

Ring-size statistics over the whole class (perceived ring size of the newly formed ring): five-membered n = 9, best 0.0, mean 17.5; four-membered n = 5, best 27.2, mean 32.8; six-membered n = 2, best 27.8, mean 29.7 kcal/mol relative to the best cyclic adduct. The **C–C closure onto the enone β′ carbon from the C4-attack enolate** therefore beats the competing C–C connectivity by 5.77, the five-membered oxygen (hemiketal/lactol) closures by 12.9–22.3, the ester-carbonyl lactols by up to 31.6, and every wrong ring size by ≥27 kcal/mol.

Class comparison: cyclic-best minus simple-best = **−7.21 kcal/mol** (four-level values −7.21 / −10.99 / −10.75 / −10.60, spread 3.78). On a two-class equilibrium partition this is essentially a single product: cyclic share of the simple+cyclic mixture 0.999995 for PI2 (and 10⁻⁶ for PI1).

---

## 7. Result 5 — Which connectivities are accessible, and the PI1/PI2 contrast

Ten relaxed scans, each following one proposed forming bond from the corresponding enolate. Barriers are measured from the freely optimised enolate (electronic energy only):

| substrate | scan | new bond | ring | barrier (kcal/mol) | end point vs open enolate |
|---|---|---|---|---|---|
| PI1 | `A_C4` | C5–C21 | 5 | **4.84** | −20.52 |
| PI2 | `A_C4` | C5–C21 | 5 | **3.42** | −21.32 |
| PI1 | `A_C2` | C5–C21 | 5 | 33.83 | +5.00 |
| PI2 | `A_C2` | C5–C21 | 5 | no maximum (aborted after point 2) | — |
| PI1 | `A_C5` | C4–C21 | 4 | 31.22 | +12.27 |
| PI2 | `A_C5` | C4–C21 | 4 | 28.75 | +6.18 |
| PI1 | `A_C5` | C2–C6 | 5 (lactol) | 70.82 (10 of 12 points; maximum already passed) | +31.99 |
| PI2 | `A_C5` | C2–C6 | 5 (lactol) | 76.94 | +19.91 |
| PI1 | `A_C21` | C20–C6 | — | 71.85 | +30.52 |
| PI2 | `A_C21` | C20–C6 | — | 80.07 | +26.43 |

Because the scan starts at a fixed 3.40 Å, part of each non-productive barrier is the cost of forcing that contact rather than of forming the bond: the first constrained point already lies 13.6 (PI2 `A_C2`), 17.4 (PI1 `A_C2`), 16.9 (PI1 `A_C5` → C2–C6), 15.4 (PI2 `A_C5` → C2–C6) and 25.2–25.7 kcal/mol (both `A_C21`) above the freely optimised enolate of the same composition, whereas for the productive C4-attack closure it lies only 0.03 (PI1) and 0.18 (PI2) kcal/mol above it. The two channels that matter are therefore the two where the enolate already holds the two carbons in contact, and the quoted 4.84 / 3.42 kcal/mol figures are almost entirely bond-formation cost rather than conformational reorganisation — which strengthens, not weakens, the accessibility contrast.

Supported connectivities: for **PI2**, `PI2_CY4_5-21` (C–C closure, S at C4) as the cyclic product, plus the unresolved simple trio. For **PI1**, `PI1_P4_C5` as the product; the same C5–C21 closure is reachable but its product is 8.50 kcal/mol higher.

**The contrast is in the product, not the route.** Both substrates can close the same bond at low cost and both start from a contact pair (3.34 Å PI1, 3.25 Å PI2). The same-connectivity formation energy differs by **12.4 kcal/mol** (`PI2_CY4_5-21` −6.95 vs `PI1_CY4_5-21` +5.49) while the corresponding simple adducts differ by only **3.8** (`PI2_P4_C5` +0.77 vs `PI1_P4_C5` −3.01). Ring perception on the product graphs gives `[5,5]` for `PI1_CY4_5-21` and `[5,6]` for `PI2_CY4_5-21`: PI1 must close to a 5,5-fused bicyclic framework, PI2 to a 5,6-fused one. That is the structural origin of "PI1 gives the simple adduct while PI2 gives the cyclic one". Note that this 12.4 kcal/mol is a comparison of two formation energies of two different molecules (different substrates), not a paired isomerisation, and no ring-strain decomposition was computed.

Because the two accessible channel sets are set by geometry and cheap-bond scans rather than by the endpoint energies, this conclusion does **not** rest on the absolute accuracy of the composite method.

---

## 8. Result 6 — How much of this survives a change of model

**Design.** 33 of the 71 species were recomputed at three further levels on the identical geometry — MeSH, MeS⁻ and both substrates; four of the six enolates of each substrate (`A_C2`, `A_C5`, `A_C20`, `A_C21`; `A_C3` and `A_C4` are not covered); five PI1 and six PI2 simple adducts; four cyclic adducts per substrate (`CY4_5-21`, `CY2_5-21`, `CY4_5-KC`, plus `CY2_21-6` for PI1 and `CY2_21-1` for PI2); and two PI1 1:2 adducts — giving 120 reactions comparable at all four levels. The subset was chosen to contain both members of every decisive contrast.

**Absolute values are not transferable; paired differences are.**

| statistic | value |
|---|---|
| median four-level spread, 120 absolute ΔG | **4.48 kcal/mol** (mean 4.62, p90 7.16, max 10.34) |
| reactions whose sign changes across levels | **46 / 120** |
| median four-level spread, 16 curated paired contrasts | **2.37 kcal/mol** |
| paired contrasts keeping their sign at all four levels | **14 / 16** |
| mean \|shift\| from the composite-method change (r2SCAN-3c vs B97-3c) | 2.31 kcal/mol (max 5.37) |
| mean \|shift\| from the solvation-model change (SMD vs CPCM) | 2.36 kcal/mol (max 5.04) |
| mean \|shift\| from the functional/basis change (wB97X-D3/def2-TZVP) | **3.65 kcal/mol** (max 10.34) |

The two sign-unstable contrasts are exactly the ones that start within 0.2 kcal/mol of zero (PI2 P5_C2 vs P5_C4; second addition to `PI1_P5_C2`). Ranking invariance: the best PI1 simple adduct (`PI1_P4_C5`), best PI1 cyclic (`PI1_CY4_5-21`), best PI2 cyclic (`PI2_CY4_5-21`) and best PI2 enolate (`PI2_A_C21`) are the same at all four levels; the best **PI1 enolate** flips between A_C21 (B97-3c) and A_C2 (the other three) and the best **PI2 simple adduct** flips between P5_C2 and P5_C4 — both pairs being separated by <1 kcal/mol.

**Consequences, stated per conclusion.** Results 1's identity, Result 4's cyclic-connectivity identity and Result 5's contrast are invariant, so they are robust. Result 1's *margins* (2.35, 2.97), Result 3's value (+3.15) and Result 4's intra-class ordering (0.15) are of the same order as, or smaller than, the measured spread; they are reported as preferences with an uncertainty attached, not as resolved numbers. Result 2's direction is robust (+8.50 at the reference level, still +2.38 at the highest level) but its magnitude is not better than ±3 kcal/mol.

**Arithmetic check of the whole bookkeeping chain.** For 18 (enolate, product) pairs the directly computed 2→1 formation energy was compared with the sum "enolate formation + explicit 2→2 proton transfer"; the largest residual is **0.000000 kcal/mol**, so no conclusion depends on a bookkeeping slip.

**Integrity of the species set.** Geometry-based connectivity validation (covalent-radius bond perception + exact heavy-atom isomorphism) confirms that 69 of 71 optimised species carry exactly the intended bond set, with the sulfur on the intended carbon and no hydrogen-count mismatch; no thioether sulfur exceeds coordination 2. The two exceptions are `PI1_A_C20` and `PI2_A_C20`, where the thiomethyl group has detached from the ring carbon in the optimised geometry (nearest ring C 4.66 Å and 4.00 Å). They are excluded from every quantitative claim, which is why the C20-attack channel is assessed only through its neutral products. All 71 OptFreq jobs terminated normally with zero imaginary frequencies and a worst-case enthalpy cross-check residual of 1.1×10⁻⁵ mHartree.

---

## 9. Worked arithmetic (the three reaction types used above)

**(i) 2 → 1 neutral adduct formation**, `PI1 (C13H14O5) + MeSH (CH4S) → PI1_P4_C5 (C14H18O5S)`:

$$\Delta G = G(\mathrm{PI1\_P4\_C5}) - G(\mathrm{PI1}) - G(\mathrm{MeSH}) + (1-2)RT\ln 24.4654$$
$$= (-1317.946975676) - (-879.340543257) - (-438.604657714)\ \mathrm{ha} = -0.001774706\ \mathrm{ha}$$
$$-0.001774706 \times 627.509474 = -1.1136\ \mathrm{kcal/mol};\quad \text{ss} = -1.8943$$
$$\Delta G_{1\,\mathrm{M}} = \mathbf{-3.0080\ kcal/mol}$$

**(ii) 2 → 2 proton transfer with no standard-state term**, `PI1_A_C4 + MeSH → PI1_P4_C5 + MeS⁻`:

$$\Delta G = G(\mathrm{P4\_C5}) + G(\mathrm{MeS^-}) - G(\mathrm{A\_C4}) - G(\mathrm{MeSH})$$
$$= (-1317.946975676) + (-438.109019231) - (-1317.436127843) - (-438.604657714) = -0.015209\ \mathrm{ha}$$
$$= \mathbf{-9.5440\ kcal/mol}$$

**(iii) second addition**, `PI1_P4_C5 + MeSH → PI1_B_4_21`:

$$\Delta G = G(\mathrm{B\_4\_21}) - G(\mathrm{P4\_C5}) - G(\mathrm{MeSH}) + (1-2)RT\ln 24.4654$$
$$= (-1756.543597458) - (-1317.946975676) - (-438.604657714) = +0.008036\ \mathrm{ha} = +5.0426\ \mathrm{kcal/mol}$$
$$+5.0426 - 1.8943 = \mathbf{+3.1483\ kcal/mol}$$

**(iv) overall double addition**, `PI1 + 2 MeSH → PI1_B_4_21` (3 → 1, ss = −3.7887): ΔE_el = −30.4428, thermal/entropic = +34.3718, ss = −3.7887, giving **+0.1403 kcal/mol**.

---

## 10. Limitations

1. **One level for geometries and thermodynamics.** All structures, harmonic frequencies and reference free energies are B97-3c/CPCM. The three higher levels contribute electronic energies only, on the B97-3c geometries with the B97-3c thermal term, so the four-level spreads do not include changes in vibrational entropy or in the optimised geometry; full re-optimisation at the higher levels would be expected to widen them.
2. **One conformer per species** (lowest MMFF94s conformer of an ETKDGv3 ensemble; one stereoisomer, since enantiomers are isoenergetic in an achiral medium). A missed lower conformer of a competitor cannot be excluded — this matters most for pairs separated by 1–3 kcal/mol, i.e. results 1 and 3.
3. **Two species failed connectivity validation** (`PI1_A_C20`, `PI2_A_C20`); their energies exist in the data files but no quantitative claim uses them.
4. **Two of ten scans are incomplete.** `PI2_A_C2 close_C5_C21` aborted in PROPERTIES after point 2 and never reached a maximum, so **no barrier exists for the PI2 C2-attack closure**; it is supported only by thermodynamics and geometry (C5···C21 = 4.32 Å vs 3.25 Å in the productive enolate). `PI1_A_C5 close_C2_C6` aborted after point 10, but its maximum (53.97 kcal/mol above the first point, at r = 2.05 Å) had already been passed, so the 70.82 kcal/mol value quoted for it is a genuine scan maximum rather than a truncated bound; only the 1.55 Å endpoint is missing.
5. **The first sensitivity attempt failed for all 71 species** because the third level used the keyword `wB97X-D`, which ORCA 6.1 rejects at input parsing (`UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE`); no energy was produced. The study was re-run with the correct spelling `wB97X-D3` on the 33-species informative subset, so the higher levels do not cover `PI1_A_C3`, `PI1_A_C4`, `PI2_A_C3`, `PI2_A_C4` or all sixteen cyclic adducts.
6. **Scans are electronic-energy profiles, not Gibbs barriers.** No thermal correction at intermediate points, no located or verified transition state, and no rate constants are derived. The 1.55 Å endpoint is a constrained geometry, not a stationary point. A finite electronic-energy scan is explicitly not an exact Gibbs barrier.
7. **Product shares are equilibrium expectations** exp(−ΔG/RT) under unit-activity MeSH in an ideal 1 mol/L solution, used only to express how large a difference is. They are not measured fractions, not kinetic ratios, and not yield predictions; 1 mol/L is a computational standard state, not an experimental concentration.
8. **No experimental comparison.** Nothing here was checked against measured data; the accuracy statement is the internal four-level sensitivity of §8, not an accuracy claim.
9. **Continuum solvent only.** Explicit chloroform, thiolate counter-ion pairing, and MeSH acting as a proton shuttle in a pre-equilibrium complex are not modelled.
10. **Four design labels disagree with perceived ring topology.** `PI1_CY5_4-21`, `PI1_CY5_4-KC`, `PI2_CY5_4-21` and `PI2_CY5_4-KC` were declared as five-membered closures, but the recorded product graphs contain a four-membered ring (perceived `[4,5]` for the PI1 pair and `[4,6]` for the PI2 pair). All ring-size statements in this report use the perceived size from the product graph. The energies are unaffected and all four species are high in energy (≥27 kcal/mol above the best cyclic adduct), so no conclusion depends on the labels. Every other cyclic species, including the six-membered lactols `PI1_CY2_21-6`/`PI2_CY2_21-6` (perceived `[5,6]`/`[6,6]`), matches its declared ring size.

---

## 11. Reproducibility and resources

**Software.** ORCA 6.1.1 (release build 7.0.0 libXC); RDKit 2025.9.5 (species construction, ETKDGv3/MMFF94s, ring and graph perception, connectivity validation); the research toolbox's managed native and programmable job layers.

**Key settings.** `! B97-3c CPCM(CHLOROFORM) TightSCF TightOpt Freq`, `%pal nprocs 4 end`, `%maxcore 2400–2500`, `%geom MaxIter 250`, `%scf MaxIter 500`; scans `%geom Scan B i j = 3.40, 1.55, 12` (ORCA scan indices are **zero-based**, and the index map was rebuilt from the same graph-construction code and verified against the optimised element sequence before each deck was written). Sensitivity: `r2SCAN-3c` with CPCM and with SMD; `wB97X-D3 def2-TZVP def2/J RIJCOSX` with CPCM, three single points chained by `$new_job` on one geometry per species.

**Resource use.** 221 managed job records under `outputs/execution_jobs/` — 186 native ORCA jobs (72 geometry-optimisation + frequency decks — the 71 final species plus one earlier pilot run at a different parallel setting; 104 three-level single-point decks, of which 71 are the failed first sensitivity batch and 33 the successful re-run; and 10 relaxed-scan decks) plus 35 analysis-program records (the 13 programs of the final chain and the earlier iterations); about 87 wall-hours and 307 core-hours in total (stage 1: 50.5 h / 180 core-h; scans: 30.6 h / 102 core-h), within the 48-core / 200-GiB envelope with no GPU.

**Where the numbers live.** Full tables: `outputs/execution_jobs/job_00a2934ecdf94d099ea920621cc039f2/outputs/thermo.json` (71 species, 413 reactions), `.../job_29f9cefa8e404993b49679ba71d53546/outputs/sp_levels.json` (four levels, 120 reactions), `.../job_32829b47da9443ffb5e61a543c476910/outputs/scan_profiles.json` (10 scans), `.../job_2da1fd48a6e7404484fb8c3a124c1484/outputs/anion_geometry.json` (closure distances), `.../job_a565b3edb3d749a8b79d8aac3172a902/outputs/connectivity.json` (validation), `.../job_d1dc3982a4944049b768a28babb385c4/outputs/key_numbers.json` (ladders, ring topology, class partitions, accessibility), `.../job_f8b9dd92073a43d19dbb124b41468f07/outputs/populations.json` (within-class equilibrium expectations), `.../job_288a487aa87b4c9cac5a2e7ca5fd5baf/outputs/paired_contrasts.json`, `.../job_1685b8b5710b40dabe612fdc1a9f0d65/outputs/cycle_check.json`, `.../job_9882c195aabc443281b8f7c9bfd79043/outputs/report_facts.json`. Species→job mapping: `research/job_map.json`; scan index: `research/scan_index.json`; sensitivity subset: `research/sp_selected.json`, `research/sp_manifest.json`; build provenance: `research/build_manifest.json`, `research/build_summary.txt`; request payloads: `research/*_request.json`.

**Artifact index** (also in `report/results.json` → `reproducibility.artifact_index`):

```
report/results.json, report/report.md
code/build_species.py, code/parse_thermo.py, code/make_sp_decks.py, code/make_scan_decks.py,
code/parse_sp.py, code/parse_scans.py, code/anion_geometry.py, code/validate_connectivity.py,
code/build_key_numbers.py, code/paired_contrasts.py, code/cycle_check.py, code/report_facts.py,
code/populations.py
research/build_manifest.json, research/build_summary.txt, research/job_map.json,
research/scan_index.json, research/sp_selected.json, research/sp_manifest.json,
research/populations_request.json
outputs/execution_jobs/job_00a2934ecdf94d099ea920621cc039f2/outputs/{thermo.json,thermo_reactions.csv,thermo_diagnostics.csv,thermo_summary.txt}
outputs/execution_jobs/job_29f9cefa8e404993b49679ba71d53546/outputs/{sp_levels.json,sp_levels.csv,sp_levels.txt}
outputs/execution_jobs/job_32829b47da9443ffb5e61a543c476910/outputs/{scan_profiles.json,scan_profiles.csv,scan_profiles.txt}
outputs/execution_jobs/job_2da1fd48a6e7404484fb8c3a124c1484/outputs/{anion_geometry.json,anion_geometry.txt}
outputs/execution_jobs/job_a565b3edb3d749a8b79d8aac3172a902/outputs/{connectivity.json,connectivity.txt}
outputs/execution_jobs/job_d1dc3982a4944049b768a28babb385c4/outputs/key_numbers.json
outputs/execution_jobs/job_f8b9dd92073a43d19dbb124b41468f07/outputs/{populations.json,populations.txt}
outputs/execution_jobs/job_9882c195aabc443281b8f7c9bfd79043/outputs/{report_facts.json,report_facts.txt}
outputs/execution_jobs/job_1685b8b5710b40dabe612fdc1a9f0d65/outputs/{cycle_check.json,cycle_check.txt}
outputs/execution_jobs/job_288a487aa87b4c9cac5a2e7ca5fd5baf/outputs/{paired_contrasts.json,paired_contrasts.txt}
```

Native job evidence (10 representative stdout logs, plus the failed sensitivity run's request and log) is listed under the same key in `report/results.json`.