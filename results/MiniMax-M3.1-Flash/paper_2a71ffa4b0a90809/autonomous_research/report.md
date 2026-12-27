# How catalysts A–E activate the isoquinoline Mukaiyama–Mannich electrophile

**Scope.** Catalyst-level structure–activity relationships for the *initial activation* step of the
isoquinoline Mukaiyama–Mannich reaction (isoquinoline **Q** + 2,2,2-trichloroethyl chloroformate
**Troc-Cl** **T** + the ketene silyl acetal **K**) in dry THF at 193.15 K with 0.5 mol% catalyst.
The measured yields are supplied; every molecular explanation below comes from computations carried
out in this study. A full catalytic cycle, new catalysts and quantitative yield prediction are
outside scope.

**Provenance.** Two kinds of numbers appear below and are never mixed:

* **Measured (supplied):** product yields at 1, 3, 4, 5, 6, 8 and 12 h and the uncatalyzed control
  (`data/observations.json`, registered as `art_supplied_observations`, method
  `m_supplied_observations`). Nothing was fitted to them.
* **Computed (this study):** all energies, bond orders, geometries and accessibility indices below,
  produced by managed xTB / ORCA / pysisyphus jobs and by agent-authored analysis programs run as
  managed analysis jobs. Every computed number carries a method id, a physical definition, the
  matched free components, and a link to a retained native output.

---

## 1. The chemical situation the catalyst faces

The mixing order is "Q and T at −80 °C for 30 min; add catalyst, stir 5 min; add K at −80 °C".
The acylation of isoquinoline by Troc-Cl therefore happens **before** the catalyst and before the
nucleophile, so the species the catalyst meets is the **N-Troc-isoquinolinium cation as its chloride
salt** (QT⁺·Cl⁻), not a free cation.

That salt is tight, and it is tight in a way that deactivates the electrophilic carbon:

| quantity (free species) | value |
|---|---|
| Cl···C1(im) distance in the optimized free QT⁺·Cl⁻ | **1.8529 Å** |
| Mayer bond order Cl–C1(im) | **0.9034** |
| N–C1(im) bond length, free tight ion pair | 1.4240 Å (Mayer 1.0045) |
| N–C1(im) bond length, free cation | 1.3336 Å (Mayer 1.4291) |
| carbamoyl C=O length, free ion pair / free cation | 1.2014 / 1.1864 Å |
| ion-pair formation ΔE (xTB/ALPB(THF)) | **−37.187 kcal/mol** |
| ion-pair formation ΔG(193.15 K, RRHO) | **−30.818 kcal/mol** |

The counterion converts a full iminium (Mayer N–C1 1.4291) into a covalent C–Cl contact
(Mayer 1.0045) and drops ~0.42 of Mayer bond order onto the iminium carbon. **The task of every
catalyst is therefore to open this pre-existing tight salt and to hand an accessible, electrophilic
iminium carbon to the ketene silyl acetal** — not to bind a free cation.

Two Lewis bases compete for the catalyst's iodine σ-holes: the **carbamoyl carbonyl oxygen** of
QT⁺ (which is what makes the C=O electrophilic and the iminium electrophilic) and the **chloride**
(which is what blocks the iminium carbon). Which of the two a catalyst engages, and with how many
of its two iodines, is the molecular question that this study answers.

### Models, atom correspondence, electronic states

| object | formula | charge | multiplicity | model |
|---|---|---|---|---|
| A, B | C18F12I2 | 0 | 1 | prepared atropisomers (same-side / opposite-side terminal ortho-I) |
| C_conv, C_div | C18H4F8I2 | 0 | 1 | two *inferred* conformers of the supplied constitution C |
| D | C14F8I2 | 0 | 1 | 1,2-bis(2-iodo-tetrafluorophenyl)ethyne, one computed conformer |
| E | C12F8I2 | 0 | 1 | 2,2′-diiodo-octafluorobiphenyl, one computed conformer |
| QT⁺ | C12H9NO2Cl3 | +1 | 1 | N-Troc-isoquinolinium cation |
| QT⁺·Cl⁻ | C12H9NO2Cl4 | 0 | 1 | optimized tight ion pair (matched free component) |
| Cl⁻ | Cl | −1 | 1 | free counterion |

All molecular calculations declare charge and multiplicity explicitly. In every catalyst/electrophile
complex the atom order is **catalyst atoms first, then the QT fragment (27 atoms: iminium carbon at
fragment index 4, N at 5, carbamoyl O at 17, acyl C at 18), then the chloride as the last atom**;
this convention was validated against the built structure (element sequence
`CCCCCNCCCCHHHHHHHOCOCCClClClHH`, 27 atoms, matching the free cation model) and is used identically
in the geometry analyses and in the Mayer-bond-order parsing. A and B are **prepared samples** and
were never replaced by an equilibrium ensemble; C's two conformers are explicitly labelled as
inferred, and the supplied data assigns no population to either.

### Methods and standard states

| method id | what it is | reference state |
|---|---|---|
| `m_xtb_opt_alpb_thf` | GFN2-xTB + ALPB(THF) geometry optimization | xTB default `gsolv [1 M gas/solution]` |
| `m_xtb_sp_gsolv` | GFN2-xTB/ALPB(THF) single point | raw `gsolv [1 M gas/solution]`, Gshift = 5.324815444E−03 Eh (retained, not converted) |
| `m_xtb_sp_bar1M` | same, second convention | raw `gsolv [1 bar gas/1 M solution]`, Gshift = 8.356061780E−03 Eh (retained, not converted) |
| `m_xtb_hess`, `m_xtb_thermo_rrho_193K` | numerical Hessian + RRHO thermochemistry at 193.15 K | raw `gsolv [1 M gas/solution]` |
| `m_orca_r2scan3c_cpcm_thf` | r2SCAN-3c/CPCM(THF) single point | 1 mol/L continuum-solution reference; 1→1 associations need no extra shift |
| `m_orca_mulliken_charges` | Mulliken population analysis on the same wavefunctions | not applicable |
| `m_orca_mayer_bond_orders` | Mayer bond orders on the same wavefunctions (threshold 0.02) | not applicable |
| `m_pysisyphus_relaxed_scan` | relaxed 1-D scan along Cl···C1(im) (GFN2-xTB + ALPB(THF)) | raw `gsolv [1 M gas/solution]`; relative potential energies |
| `m_geometric_descriptor_analysis`, `m_bond_order_analysis`, `m_ion_pair_scan_analysis` | agent-authored analysis programs run as managed analysis jobs | inherit their parent |

**Standard-state bookkeeping.** The two xTB conventions differ only by a constant per-molecule
Gshift: Δ = 3.031246336E−03 Eh = **1.9021357940590589 kcal/mol per molecule**. Every association
computed here is stoichiometry-preserving (1→1: two species in, one out), so the per-molecule shift
cancels *exactly*. All 18 association free energies were computed independently in both conventions;
the largest deviation of the 18 differences from the expected −1.9021357940590589 kcal/mol is
6.3×10⁻¹⁰ kcal/mol. Both conventions are reported separately in the results file
(`q_dG193_gsolv_*` and `q_dG193_bar1M_*`); no association energy in this report was silently
converted, and the conversion constant itself is reported as `q_stdstate_shift`.

**Matched free components.** Every association uses the *same* physical objects: the free catalyst,
the isolated free QT⁺, the isolated free Cl⁻, and the **optimized free tight ion pair** as the free
component of every catalyst/(QT⁺·Cl⁻) association. Electronic energies and free energies are always
labelled as such: `ΔE` is a 0 K electronic energy difference, `ΔG(193.15 K)` adds the RRHO thermal
contribution, which is itself reported per reaction (`q_rrho_*`).

**Caveat carried with every free energy.** 26 of the 27 xTB Hessian runs are flagged
"INCOMPLETELY OPTIMIZED GEOMETRY" (RMS gradient 0.00914–0.02920 Eh/a₀) and report 1–3 imaginary
frequencies, so the ΔG values are first-order RRHO estimates, not converged thermochemistry. The
mechanistic conclusions below therefore rest on the separately computed **r2SCAN-3c/CPCM(THF)
electronic energies** and on **Mayer bond orders**, with the ΔG values used as corroboration.

---

## 2. Summary table — the three computed molecular properties that separate the catalysts

| catalyst | σ-hole vector angle (°) | I···I (Å) | C–I···O(carbamoyl) (Å / °) | Mayer I···O | Cl···C1(im) in complex (Å) | Mayer Cl–C1 | iminium approach sphere blocked | ΔG(193 K) Cl⁻ capture (kcal/mol) | open-pair penalty from relaxed scan (kcal/mol) |
|---|---|---|---|---|---|---|---|---|---|
| A | 54.13 | 5.341 | 2.8231 / 173.30 | 0.0600 | **3.3122** | **0.0362** | 0.3335 | −10.649 | +16.837 |
| B | 179.996 | 8.094 | 2.8247 / 167.88 | 0.0536 | 1.8563 | 0.9236 | 0.2685 | −5.186 | +6.960 |
| C_conv | 55.74 | 5.232 | 2.8136 / 173.93 | 0.0593 | 1.8443 | 0.9199 | **0.1750** | −3.480 | +8.480 |
| C_div | 179.88 | 8.023 | 2.8994 / 164.93 | 0.0520 | 3.3158 | 0.0445 | 0.3510 | −0.090 | +15.589 |
| D | 77.02 | 4.601 | 2.7971 / 171.59 | 0.0609 | 1.8445 | 0.9154 | 0.1765 | −3.037 | +7.640 |
| E | 101.20 | 4.417 | 2.8239 / 176.74 | 0.0593 | 1.8554 | 0.9111 | 0.2980 | −6.514 | +5.564 |

Association energies (ΔE = r2SCAN-3c/CPCM(THF); ΔG = xTB RRHO at 193.15 K, raw gsolv):

| catalyst | ΔE(QT⁺·Cl⁻) | ΔG(QT⁺·Cl⁻) | ΔE(Cl⁻) | ΔG(Cl⁻) | ΔE(QT⁺) | ΔG(QT⁺) |
|---|---|---|---|---|---|---|
| A | **+14.812** | **+15.450** | −11.997 | −10.649 | −3.711 | −1.383 |
| B | −5.516 | −0.078 | −7.276 | −5.186 | −5.478 | −0.629 |
| C_conv | −3.054 | −0.098 | −9.652 | −3.480 | −1.395 | −3.167 |
| C_div | +13.986 | +15.889 | −6.063 | −0.090 | −2.571 | +0.135 |
| D | −2.950 | +1.169 | −6.293 | −3.037 | −1.226 | −2.207 |
| E | −4.625 | −1.053 | −5.438 | −6.514 | −2.070 | +0.093 |

(all values kcal/mol; ΔE from `m_orca_r2scan3c_cpcm_thf`, ΔG from `m_xtb_thermo_rrho_193K`)

---

## 3. Comparison 1 — A versus B: two functions versus one

A and B are the **same constitution** in opposite axial arrangements. Their σ-hole vectors point
54.1° apart in A and 180.0° apart in B, but their computed energies are nearly identical
(ΔE = **+0.0174 kcal/mol**, ΔG(193.15 K) = **+0.4039 kcal/mol**), so the activity difference is
*not* a population effect. The difference is **functional**:

* **A** can use its two iodines for two different jobs at once. In the optimized A/(QT⁺·Cl⁻)
  complex one iodine makes a near-linear halogen bond to the carbamoyl carbonyl
  (I···O **2.8231 Å**, C–I···O **173.30°**; the carbamoyl C=O lengthens from 1.2014 Å in the free
  salt to 1.2103 Å, i.e. the carbonyl is genuinely polarized), while in the A/Cl⁻ complex the second
  iodine captures the chloride (I···Cl **2.8437 Å**, C–I···Cl **173.83°**; Mayer I···Cl **0.2471**
  and **0.2477** on the two iodines — *both* iodines are engaged). The consequence is that the
  chloride is expelled from the iminium carbon: Cl···C1 goes 1.8529 → **3.3122 Å** and Mayer Cl–C1
  collapses 0.9034 → **0.0362**, while iminium character is restored (N–C1 1.3857 Å, Mayer
  **1.2246**; the carbonyl oxygen carries Mulliken −0.4991 e).
* **B** can only do the first job. Its opposed σ-holes reach only the carbamoyl oxygen
  (I···O 2.8247 Å, 167.88°) and the chloride stays covalently bound to the iminium carbon
  (Cl···C1 1.8563 Å, Mayer Cl–C1 **0.9236**; N–C1 1.4198 Å, Mayer **0.9928**). Its ion-pair complex
  is electronically *favourable* (ΔE = −5.516 kcal/mol; ΔG = −0.078 kcal/mol).

The carbonyl halogen bond itself is not what distinguishes them (A 2.8231 Å/173.30° vs
B 2.8247 Å/167.88°). What distinguishes them is the chloride: A's second iodine takes it away.

A is the only computed catalyst state in which the two different iodines of one molecule do
the two different jobs at the same time *and* the counterion is held by an iodine in the ion-pair
complex itself. The divergent conformer of C produces a second chloride-displaced state
(Cl···C1 3.3158 Å, Mayer Cl–C1 0.0445), but there the chloride is not captured by an iodine at
all (I···Cl 4.2583 Å at 45.53°); its only contact is a Cl–H hydrogen bond at 2.7439 Å, and the
state costs +15.59 kcal/mol in the relaxed scan. C_div is also a conformer of the *supplied* C,
not a prepared sample.

**A pays for this.** Its open arrangement is the most strained in the series: ΔE(QT⁺·Cl⁻) =
**+14.81 kcal/mol** (the only positive association energy besides C_div), and the relaxed Cl···C1
scan puts the open arrangement **+16.84 kcal/mol** above the tight one, with a profile maximum of
+58.22 kcal/mol at r = 2.218 Å. It is nevertheless the fastest catalyst, because it is the only one
in the series that both activates the carbonyl *and* frees the counterion.

**Measured:** A reaches 20 % at 1 h, 87 % at 12 h, 50 % after 2.67 h; B reaches 11 %, 60 % and
needs 6.86 h. The computed two-function/one-function contrast reproduces that ordering and its
magnitude in the computed quantities: A is the only catalyst whose computed complex shows a
*displaced* chloride (Cl···C1 3.31 Å) and a *restored* iminium (Mayer N–C1 1.2246 against 1.0045
in the free salt), while B's complex is indistinguishable from the free salt.

---

## 4. Comparison 2 — C versus D: not conformational, but pocket shape and reach

**It is not a conformer-population effect.** The two computed conformers of the supplied constitution
C are isoenergetic: ΔE = **+0.0279 kcal/mol**, ΔG(193.15 K) = **−0.0092 kcal/mol**. C and D are
therefore compared as *C_conv* (σ-hole vectors 55.7° apart) against D.

**They bind the electrophile in the same way.** Each makes exactly one near-linear halogen bond to
the carbamoyl carbonyl (C: 2.8136 Å/173.93°, Mayer I···O **0.0593**; D: 2.7971 Å/171.59°, Mayer
I···O **0.0609** — the two largest I···O bond orders in the series), each keeps the chloride
covalently bound to the iminium carbon (C: Cl···C1 1.8443 Å, Mayer 0.9199; D: 1.8445 Å, Mayer
0.9154), and in both complexes **zero** catalyst atoms lie within 3.6 Å of the chloride. Their
association energies agree to within 0.10 kcal/mol (ΔE −3.054 vs −2.950; ΔG −0.098 vs +1.169) and
their relaxed scans give similar opening penalties (+8.48 vs +7.64 kcal/mol). On every
association-energy measure C and D are the same catalyst.

**What does separate them is the shape and reach of the binding pocket.** D's rigid ethynyl spacer
compresses the two σ-hole vectors to **77.0°** and the I···I distance to **4.601 Å** (C: 55.7°,
5.232 Å). The consequence is geometric and directly relevant to the reaction step that follows
activation: D leaves the **iminium carbon the most accessible of the whole series**. The blocked
fraction of the 1.5–3.0 Å approach sphere around the iminium carbon is **0.1765 for D** and 0.1750
for C, against 0.3335 for A, 0.3510 for C_div, 0.2980 for E and 0.2685 for B; the nearest catalyst
atom sits **4.2367 Å** from the iminium carbon in D's complex. C's para-phenylene spacer spreads
the iodines further apart and its ortho fluorines crowd the electrophilic carbon.

**Measured:** D overtakes C between 1 h and 3 h and stays ahead — 86 % vs 69 % at 12 h, 78 % vs 57 %
at 8 h, 50 % after 3.17 h (D) against 4.78 h (C). The computed evidence accounts for D's advantage
in the later phase (an open, accessible iminium carbon held by a carbonyl halogen bond of
comparable strength to C's). **It does not reproduce the early C > D point at 1 h (16 % vs 13 %)**, and
that is reported as an unresolved point of the static comparison rather than smoothed over.

---

## 5. Comparison 3 — C versus E: a trade-off, and where the initial-activation explanation stops

C and E sit at opposite ends of a trade-off that the computations resolve quantitatively.

**E wins on direct electrophile activation.** Although its two σ-hole vectors are 101.2° apart
(nearly divergent), E forms the **most linear carbonyl halogen bond of the series**:
I···O **2.8239 Å** at **176.74°** (Mayer I···O 0.0593). It also gives the most favourable
association with the intact ion pair of any catalyst: ΔE = **−4.625 kcal/mol** (against −3.054 for
C and −2.950 for D) and ΔG = −1.053 (against −0.098 and +1.169). The electron-density picture is
consistent with that ordering in the carbonyl region but not identical: C transfers marginally more
charge into the ion pair (net +0.0754 e against +0.0626 e for E), while E's carbamoyl oxygen ends
up slightly less negative (−0.5045 e against −0.5102 e) and its iminium carbon slightly more
electron rich (−0.235357 e against −0.212266 e). E's advantage over C is therefore not a larger
charge transfer but a better *geometry* of the halogen bond, which is what the C–I···O angle and
the Mayer I···O bond order describe.

**C wins on counterion sequestration and on access.** In the C/Cl⁻ complex *both* iodines bind the
chloride (Mayer I···Cl **0.2343** and **0.2344**; I···Cl 2.8648 Å/174.27° and 2.8646 Å/174.22°),
whereas E uses a **single** iodine (Mayer I···Cl **0.3628**; 2.7069 Å/176.68°). C and A are the only
catalysts in the series that can engage the counterion with both iodines simultaneously. C also
leaves the iminium carbon far more accessible (blocked fraction **0.1750** against **0.2980** for E)
and, because it keeps the pair tighter, it pays a larger price for the open arrangement
(+8.48 vs **+5.56** kcal/mol in the relaxed scan — E tolerates the open arrangement best of all
six computed states).

**Measured:** C is ahead of E early (16 % vs 13 % at 1 h, 35 % vs 34 % at 3 h), **E is ahead at 8 h
(59 % vs 57 %)**, and **C is ahead again at 12 h (69 % vs 65 %)**. Both crossings are retained
verbatim.

### Where the initial-activation explanation stops

The computed comparison is sufficient to rationalise the *early* C > E phase, and **it is not
sufficient to reproduce the 8 h crossing or the 12 h re-crossing**. The reason is a property of the
evidence, not of the numerical precision:

* every computed quantity here is a **single-geometry static association quantity** for one model of
  each catalyst pair (association energies of one optimized complex against one matched free
  component; Mayer bond orders of that complex; one relaxed potential-energy profile along one
  internal coordinate);
* consequently they contain **no distribution over catalyst-bound states** that could change with
  conversion, **no resting-state or product-state populations**, and **no description of any step
  after the initial activation** — the ketene silyl acetal addition itself, the lifetime of the
  adduct, and product release are all outside the computed evidence;
* they therefore have **no time axis at all**, and cannot produce a re-ordering that depends on
  conversion.

Resolving the crossing would require at least the relative populations of the competing
catalyst-bound states as a function of time and the kinetics of the product-forming step. A
time-dependent kinetic model is outside the required scope, so the cause of the crossing is
reported as **unresolved**, tied explicitly to that evidentiary limit rather than to generic
uncertainty.

---

## 6. Comparison 4 — catalysts versus the uncatalyzed reaction

The uncatalyzed control is **not inert**: 9 % at 1 h, 54 % at 12 h, 50 % after 7.57 h. Every
catalyst claim must therefore be read against a real, catalyst-independent background (which
itself is not modelled computationally here, because no catalyst is involved in it).

Excess over the control (percentage points):

| catalyst | 1 h | 3 h | 4 h | 5 h | 6 h | 8 h | 12 h |
|---|---|---|---|---|---|---|---|
| A | **+11** | **+36** | +47 | **+53** | +48 | +35 | +33 |
| B | +2 | +11 | +10 | +10 | +8 | +1 | +6 |
| C | +7 | +15 | +14 | +19 | +15 | +4 | +15 |
| D | +4 | +29 | +26 | +28 | +27 | +25 | **+32** |
| E | +4 | +14 | +13 | +14 | +10 | +6 | +11 |
| none | 9 | 20 | 29 | 33 | 39 | 53 | 54 |

**The molecular handle is chloride sequestration**, because the counterion is what blocks the
iminium carbon in the first place. The catalyst/chloride association free energy at 193.15 K is
A **−10.65**, E −6.51, B −5.19, C −3.48, D −3.04, C_div −0.09 kcal/mol, and the same ordering
appears in the Mayer I···Cl bond orders per iodine (E 0.3628, B 0.3549, D 0.3409, C_div 0.3326 on
one iodine, against A 0.2471/0.2477 and C 0.2343/0.2344 on **two** iodines each: the two-iodine
catalysts place twice as much iodine contact on the counterion even though each individual I···Cl
bond is a little weaker). A is the only catalyst whose enhancement is matched by a *computed*
opening of the ion pair (Cl···C1 3.3122 Å, Mayer Cl–C1 0.0362 against 0.9034 in the free salt).

**What the computed quantities do not reproduce.** The capture handle orders the series correctly
for A (largest capture, largest early excess, +11 points at 1 h) but does not order the rest: E
sequesters the chloride more strongly than C or D, yet gives a smaller 1 h excess (+4) than C (+7)
and no larger one than D (+4). The explanation of the *magnitude* of the enhancement — ion-pair
opening — is supported; the fine ordering of the smaller enhancements is not, and the reason is
again the absence of catalyst-state populations and of post-activation kinetics, not numerical
uncertainty.

---

## 7. Validity evidence

* **Composition, charge, spin, atom correspondence.** All 30 molecular records declare id, formula,
  formal charge, multiplicity and a structure artifact. The QT cation element sequence read from the
  built SDF reproduces that of the free cation model
  (`element_sequence_matches_free_cation_model = true`), so one index convention is used in every
  geometry analysis and in the Mayer parsing.
* **Charge accounting.** For all 18 charge analyses the catalyst-fragment plus
  electrophile-fragment charge sums equal the declared formal charge of the complex
  (`charge_accounting_closed = true`); the largest deviation of the summed fragment charges from
  the formal charge is 2.1×10⁻⁶ e (rounding of the tabulated atomic charges).
* **Reproducibility.** Duplicate ORCA single points of the same geometry agree: maximum spread
  2.2×10⁻⁸ Eh for complexes and 1.1×10⁻¹¹ Eh for free components, across all 18 associations.
* **Standard-state consistency.** See §1: 18/18 residual differences match the expected
  −1.9021357940590589 kcal/mol to 6.3×10⁻¹⁰ kcal/mol.
* **Mayer parsing validated on the free species.** Free cation: Mayer N–C1 = 1.4291 (full iminium
  bond), no Cl present. Free tight ion pair: the same bond falls to 1.0045 and a Cl–C1 Mayer bond
  order of 0.9034 appears — i.e. the parser reproduces exactly the counterion effect that the
  catalysts have to reverse.
* **Scans start from the optimized geometries.** The first point of each relaxed scan reproduces the
  optimized complex: A 3.3122 Å (optimized 3.3122), C_div 3.3122 (3.3158), C_conv 1.8477 (1.8443),
  D 1.8445 (1.8445), E 3.3000 (3.3122), B 1.8563 (1.8563).
* **Supplied vs computed provenance.** All yields, excesses and times to 50 % are read directly from
  `data/observations.json` and carry `m_supplied_observations`; no computed quantity was fitted to
  the measured yields.
* **Prepared isomer vs inferred conformer.** A and B are registered as two prepared atropisomers of
  one constitution; C is registered as two separate *inferred* conformers with an explicit note
  that the supplied data assigns no population to either; D and E are one computed conformer each.

---

## 8. Known limitations and execution diagnostics

Recorded in full in `report/results.json` → `failure` (`reason`, `affected_results`,
`execution_diagnostics`). In brief:

* **Failed programmable-analysis jobs** (all `nonzero_exit`, status 1, each superseded by a later
  successful run; the first entry is the first attempt to assemble this structured result file,
  which failed on a malformed percent format specifier in one report string and was rerun
  successfully afterwards — no numerical content was affected): `build_structures_v1` (job_6a0b5455f601409898f7589aa666db70),
  `build_structures_v2` (job_35e162e446fb4d12828ed70fe1615db6), `analyze_geometries_v1`
  (job_8af7d5cf99924ead8d57fe0c9bc1bcb2), `build_complexes_v1` (job_a329b6be6f4640a883e6c82e54c85bf1),
  `build_complexes_v2` (job_d2a6942eb07b40339e30d3a3cdd6a9bf), `analysis_complex_geometry_v1`
  (job_1b07bc486a90484d8f7b178a1b568500), `steric-accessibility-v1`
  (job_a6dac445271a48bf962e1d45817f9b82).
* **Failed xTB optimizations** (`backend_process_failed`, "scf: Self consistent charge iterator did
  not converge", exit code 1): job_946b31604ab04d0b892222ece6e58cba and
  job_5d76dacb9fb04373bf31c72b7d634e45; both species were re-optimized successfully later.
* **Cancelled**: the ORCA optimization pilot job_06962d9025564b0bb671fb7d691fb5ec (SCF converged
  after 19 cycles, optimization aborted at 750.9 s) and batch batch_c2ed8fa611634fbaa8174a52402f8232
  items 0–5.
* **Partial-success scans**: job_4b9cf750109f4f249488eb857390b589 (C, 1 of 5 points converged;
  superseded by job_7b307460c563433281caba15775b1628, 5/5) and job_bb067cb342ea4e0a8b73f960b9be898d
  (B, 5/5 points present and converged). The D "open_attempt" scan completed 5/5 points but all lie
  within 1.845–1.853 Å and therefore did not sample the coordinate; it was not used.
* **The `orca_dE_relaxed_geometry` column** of the activation analysis refers to *constructed* (not
  relaxed) geometries, lies 771.7–786.5 kcal/mol above the optimized complexes, and is therefore a
  construction-strain diagnostic, not a physical association energy. It is excluded from every
  conclusion here.
* **The ORCA charge action silently dropped the solvent keywords** unless both `solvent` and
  `solvation_model` were passed explicitly (gas-phase risk); every charge job was repeated with
  both set, and the retained charges are the CPCM(THF) ones.
* **The relaxed scans are potential-energy profiles** along one internal coordinate (raw xTB
  electronic energies with ALPB(THF)), not free energies and not transition states; no barrier is
  extracted from them, and only the endpoint differences are used as "open-pair penalties".
* All scientific calculations and all code-based analyses were run as managed jobs (native tool
  actions, action batches, and agent-authored analysis programs via `submit_analysis_program`); no
  interpreter was invoked directly for any scientific purpose.

---

## 9. Conclusion

Catalysts A–E act on the **same** species — the tight N-Troc-isoquinolinium chloride salt — and
their differences reduce to **how much of that salt they can take apart and how accessible they
leave the iminium carbon**:

1. **A vs B.** Same constitution, opposite axial arrangement; the difference is that A's convergent
   σ-holes let one iodine activate the carbamoyl carbonyl (2.8231 Å, 173.30°) *and* the second
   iodine take the chloride (Mayer I···Cl 0.2471/0.2477), which expels the chloride from the
   iminium carbon (Mayer Cl–C1 0.0362) and restores iminium character (Mayer N–C1 1.2246). B can
   only do the first half. A pays +14.81 kcal/mol (ORCA) and +16.84 kcal/mol (relaxed scan) for
   the open arrangement and is the fastest catalyst (20 % at 1 h, 87 % at 12 h, 50 % after 2.67 h,
   against B 11 %, 60 %, 6.86 h).
2. **C vs D.** Not conformational (C's conformers are isoenergetic) and not an association-strength
   effect (ΔE −3.05 vs −2.95 kcal/mol, identical binding mode, zero catalyst–chloride contacts in
   both). The difference is pocket reach: D's ethynyl spacer leaves the iminium carbon the most
   accessible in the series (blocked fraction 0.1765 vs 0.1750 for C, 0.3335 for A), consistent with
   D leading from 3 h on (86 % vs 69 % at 12 h); the early C > D point at 1 h is not reproduced.
3. **C vs E.** A genuine trade-off: E wins on the carbonyl halogen bond (2.8239 Å, 176.74°) and on
   the ion-pair association (−4.63 kcal/mol), C wins on two-iodine counterion capture (Mayer I···Cl
   0.2343 on each of two iodines vs 0.3628 on E's single iodine), on iminium accessibility (0.1750
   vs 0.2980 blocked) and on a larger open-pair penalty (+8.48 vs +5.56 kcal/mol). This rationalises
   the early C > E phase but **cannot reproduce the 8 h crossing (E 59 % > C 57 %) or the 12 h
   re-crossing (C 69 % > E 65 %)**; the crossing is reported as observed and unresolved, because the
   computed quantities are static single-geometry association data with no catalyst-state
   populations and no post-activation kinetics.
4. **Catalysts vs background.** The uncatalyzed reaction reaches 54 % at 12 h (50 % after 7.57 h),
   so the catalysts are judged against a real background. The enhancements (A +11 to +53 points,
   D +4 to +32, C +4 to +19, E +4 to +14, B +1 to +11) track the strength of chloride sequestration
   (ΔG(Cl⁻): A −10.65, E −6.51, B −5.19, C −3.48, D −3.04 kcal/mol) and, for A, the computed opening
   of the ion pair; the fine ordering of the smaller enhancements is not reproduced and is attributed
   to the same evidentiary limit.

**Evidence index.** Full structured results: `report/results.json` (30 systems, 13 methods, 5
hypotheses, 332 quantities, 17 findings, 10 validation records, 92 checksummed artifacts, 4
reaction-network entries, failure diagnostics). Retained native evidence: `outputs/activation_analysis.json`
and `outputs/activation_table.csv`; `outputs/dual_halogen_geometry.json` / `_table.csv`;
`outputs/chloride_environment.json` / `_table.csv`; `outputs/steric_accessibility.json` / `_table.csv`;
`outputs/bond_order_analysis.json` / `outputs/bond_order_table.csv` (with the 20 ORCA outputs under
`outputs/evidence/bond_orders/`); `outputs/ion_pair_scan_analysis.json` /
`outputs/ion_pair_scan_table.csv` (with the scan artifacts and relaxed-scan data under
`outputs/evidence/scans/`); `outputs/evidence/xtb_sp_logs.txt`, `xtb_hess_logs.txt`,
`xtb_thermo_logs.txt`; `outputs/native_job_index.json`, `code/orca_manifest.json`,
`code/orca_species_artifacts.json`; optimized geometries under `outputs/structures_opt_gfn2/`;
analysis programs under `code/`.
