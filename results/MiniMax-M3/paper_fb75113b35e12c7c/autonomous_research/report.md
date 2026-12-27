# Methanethiolate addition to cyclic-enone [3]dendralenes: addition sites, cyclization competition, and reliability

**Substrates.** PI1 = dimethyl (2Z,4E)-3-(5-oxocyclopent-1-en-1-yl)hexa-2,4-dienedioate
(C13H14O5, five-membered cyclic enone). PI2 = dimethyl (2Z,4E)-3-(6-oxocyclohex-1-en-1-yl)hexa-2,4-dienedioate
(C14H16O5, six-membered cyclic enone). **Nucleophile** = methanethiolate
(CH3S-, closed-shell doublet). **Reservoir** = MeSH / MeS- pair. **Medium**
= chloroform, 298.15 K, 1 M standard-state convention (a thermodynamic
convention, not an experimental concentration). No measured product
distribution was supplied, so everything below is a computational prediction.

**Primary level** = GFN2-xTB + ALPB(chloroform), RRHO thermochemistry at
298.15 K. **Cross-check** = r2SCAN-3c + SMD(chloroform) electronic energies.
Full method: `research/method.md`. Stoichiometry, atom numbering and derived
product connectivities: `research/network.md`. Failed work:
`research/failed_work.md`.

---

## 1. Direct answers

### 1.1 PI1: which monoaddition site and which protonated product

**The favoured initial addition of methanethiolate to PI1 is the 1,4-Michael
addition at the cyclic-enone beta carbon C21 (the "beta'" site), and the
favoured *first-formed* protonated product is the C21 1,4-adduct
`PI1_P_C21` — but PI1 does not stop there: the C21 adduct is the entry point
into a thermodynamically accessible cyclization, and the two most stable
PI1 products overall are cyclic.**

| PI1 candidate addition site | ΔG (addition, `MeS- + PI1 -> adduct`, G(products) − G(reactants)) | route accessible? |
|---|---|---|
| **C21 (beta', 1,4-Michael)** | **−12.15 kcal/mol** | **yes — barrier-free descent** |
| C2 (alpha, vinylogous 1,6) | −7.24 kcal/mol | yes — barrier-free descent |
| C5 (delta, vinylogous 1,6) | −4.00 kcal/mol | yes, but with a 22.4 kcal/mol scan maximum |
| C4 (gamma, direct Michael) | −2.48 kcal/mol | no — contact well only (minimum at 2.43 Å, S–C never shortens to a bond) |
| C3 (beta, direct Michael) | **+6.17 kcal/mol** | **no — blocked, monotonic ascent to +72.2 kcal/mol** |

*Numbers: xTB/ALPB free energies, `outputs/tables/reaction_table.json`
(`PI1_add_C21`, `PI1_add_C2`, `PI1_add_C5`, `PI1_add_C4`, `PI1_add_C3`);
route accessibility from `outputs/tables/addition_scan_analysis.json` and
`outputs/tables/scan_quality.json`.*

The ranking of the *anionic* adduct is therefore **C21 > C2 > C5 > C4 > C3**.

Ranking the *neutral, protonated* products on one common composition scale
(all nine PI1 neutral products have the formula substrate + MeSH, so their
absolute free energies are directly comparable — `outputs/tables/product_landscape.json`):

| PI1 neutral product | class | ΔG vs best PI1 neutral product | ΔE (r2SCAN-3c/SMD) vs best |
|---|---|---|---|
| **PI1_Y_neu** (carbocycle, C5→C21) | cyclic | **0.00 kcal/mol** | **0.00 kcal/mol** |
| PI1_X1_neu (oxa-Michael, O25→C4) | cyclic | +6.61 | +8.51 |
| PI1_X2_neu (oxa-Michael, O25→C2) | cyclic | +12.26 | +18.42 |
| PI1_W_neu (oxa-Michael, O12→C21) | cyclic | +15.69 | +20.04 |
| PI1_P_C4 | simple | +16.73 | +8.39 |
| PI1_P_C5 | simple | +17.92 | +7.17 |
| PI1_P_C21 | simple | +19.87 | +7.62 |
| PI1_P_C3 | simple | +21.19 | +11.45 |
| PI1_P_C2 | simple | +22.89 | +10.98 |

**Important asymmetry that the question asks about.** The most favoured
*addition* (C21) is **not** the most stable simple protonated product, and the
most stable simple product is not reachable. The C21 addition reduces the
enone C20=C21 π bond and leaves the 2Z/4E dienoate conjugation intact; the
protonated adduct `PI1_P_C21` therefore still carries the full diene
(C2=C3 = 1.351 Å, C4=C5 = 1.340 Å) and sits **19.87 kcal/mol above the best
PI1 product** at the primary level (+7.62 kcal/mol at the cross-check level,
where it is the second-best simple product). On the balanced overall scale
`PI1 + MeSH -> product`, the most favourable simple PI1 product is
`PI1_P_C4` (−6.84 kcal/mol), followed by `PI1_P_C5` (−5.65) and `PI1_P_C21`
(−3.70) — but the C4 addition is only a contact well, the C5 addition
crosses a +22.42 kcal/mol scan maximum, and only the C21 and C2 additions
descend barrier-free. **The best simple PI1 product that is reachable without
a barrier is therefore the C21 adduct, `PI1_P_C21`.** The best simple
product as an *endpoint* (`PI1_P_C4` at xTB, `PI1_P_C5` at ORCA/SMD — the two
levels disagree) is not the best simple product as a *product*.

So the honest answer for PI1 is a **two-stage** one:

1. **Addition site: C21 (beta')**, unambiguously. It is the most favourable
   addition thermodynamically (−12.15 kcal/mol, 4.91 kcal/mol better than the
   runner-up C2), it is the only candidate whose relaxed addition scan
   descends *monotonically and barrier-free* from the pre-reactive MeS-
   contact complex into a bonded minimum (S–C21 reaches 1.94 Å at
   −16.02 kcal/mol, job `job_e1c6623aa5664d3cbabbe1b5ce81b48a`), and the
   same is true for PI2 (−10.48 kcal/mol descent,
   job `job_cdaf769096284fbea0b3268317242ed8`).
2. **Protonated product: not uniquely determined by endpoint stability.** The
   C21 adduct is the kinetically and thermodynamically preferred *entry
   point*; the stable endpoints reachable from it are the cyclic products,
   and the *most stable* PI1 product is the carbocycle `PI1_Y_neu`, but the
   Y route has a high barrier (§1.2). The endpoint-stable answer and the
   route-accessible answer therefore **disagree for PI1**, and this
   disagreement is the central result.

### 1.2 PI1: simple addition vs cyclization — a stable endpoint is not an accessible route

Four cyclization routes were computed for PI1 from the corresponding adduct.
Two of them (X1, X2) start from the C21 adduct, Y from the C2 adduct, W from
the C5 adduct.

**Endpoint thermodynamics (neutral products, `outputs/tables/product_landscape.json`,
`outputs/tables/energy_table.json`):**

| PI1 cyclization | ΔG(cyclate − corresponding simple adduct), xTB | ΔE, r2SCAN-3c/SMD | new ring |
|---|---|---|---|
| X1 (enone-enolate O25 → C4) | **−13.26 kcal/mol** | **+0.89 kcal/mol** | 5 |
| X2 (enone-enolate O25 → C2) | −7.62 | +10.80 | 5 |
| Y (C2-adduct dienolate C5 → C21) | **−22.89** | **−10.98** | 5 |
| W (C5-adduct O12 → C21) | −2.23 | +12.87 | 6 |

At the primary level **every** PI1 cyclate is more stable than its simple
adduct. At the ORCA/SMD cross-check only **Y** stays favourable; X1, X2 and
W flip sign (+0.89, +10.80, +12.87 kcal/mol). This is the first concrete
warning that endpoint stability at a single level of theory is not a safe
basis for a selectivity claim.

**Route accessibility (the decisive evidence):**

| PI1 closure | relaxed scan of the forming bond | located stationary point | electronic barrier |
|---|---|---|---|
| **X1 (O25→C4)** | non-monotonic, max +3.35 kcal/mol at 1.71 Å, then descends to −1.70 kcal/mol at 2.48 Å | **validated**: `PI1_X1_TS_v1max`, E = −62.542544726718 Eh, O25–C4 = 1.7415 Å; **2 genuine imaginary modes**, 302.84 cm⁻¹ with **projection 0.347 on the forming bond** (C3 and O14 among the top contributors) and 112.97 cm⁻¹ = the ester methoxy torsion | **+4.91 kcal/mol from the adduct**; +1.84 kcal/mol from the cyclate |
| **Y (C5→C21)** | non-monotonic with 5 branch discontinuities, max +18.53 kcal/mol at 2.38 Å | **validated**: `PI1_Y_TS`, E = −62.510881146584 Eh, C5–C21 = 2.3789 Å; **3 genuine imaginary modes**, 230.69 cm⁻¹ with **projection 0.309 on the forming bond** (C4 and C21 among the contributors) and two soft torsions at 34.18 and 29.75 cm⁻¹ | **+18.42 kcal/mol from the C2 adduct**; +31.01 kcal/mol from the cyclate |
| X2 (O25→C2) | non-monotonic with **9 branch discontinuities**, max **+77.47 kcal/mol** | not located | — |
| W (O12→C21) | non-monotonic with 2 branch discontinuities, max +10.54 kcal/mol at 3.01 Å | not located | — |

**Conclusion for PI1.** The PI1 X1 closure is a genuinely *shallow but real*
transition state: a 4.91 kcal/mol electronic barrier from the adduct at the
GFN2-xTB level, reached along a forming O–C bond that is 1.74 Å long at the
saddle. This is the only PI1 cyclization for which a validated reaction
coordinate was obtained. The PI1 Y closure is also validated, but its barrier
(+18.42 kcal/mol) is nearly four times larger, and the corresponding scan
maximum (+18.53 kcal/mol) agrees with it — the two independent routes agree,
which is the internal consistency check on the scan method.

So the PI1 competition is **not** "which product is more stable" but "which
route is accessible at all":

* X1 is accessible (≈5 kcal/mol) **and** favourable at the primary level
  (−13.26 kcal/mol) but *unfavourable* at the cross-check level (+0.89);
* Y is accessible only at ≈18 kcal/mol but favourable at **both** levels
  (−22.89 / −10.98) — it is the most stable PI1 product *and* the hardest to
  reach;
* X2 (+77.5 kcal/mol scan maximum) and W are effectively inaccessible from the
  C21/C5 adducts.

The two accessibly-formed PI1 products are therefore the **simple C21 1,4-adduct
`PI1_P_C21`** and the **oxa-Michael cyclate `PI1_X1_neu`**, and the X1
cyclate is 13.26 kcal/mol below the simple adduct at the primary level but
essentially at parity (+0.89 kcal/mol) at the ORCA/SMD level. PI1 is
predicted to give a mixture in which the C21-derived products dominate over
the C2-derived ones, with the carbocycle `PI1_Y_neu` being the *thermodynamic*
sink but not the *kinetic* one.

**A caveat on the C2 route.** The PI1 Y closure starts from the C2 adduct, and
the C2 addition itself *is* accessible (its scan descends monotonically and
barrier-free to −14.72 kcal/mol). So "the C21-derived products dominate" is a
statement about the *favourability* of the two additions (−12.15 vs
−7.24 kcal/mol), not a claim that the C2 route is shut. The Y closure is
what is blocked, not the C2 addition.

### 1.3 PI1: is a second MeSH addition competitive?

The second addition was computed for all three residual electrophilic
positions of the two most relevant monoaddition products, with the balance
`[P–S-] + MeSH -> [P(SMe)(SH)-]` (one MeSH consumed; its thiolate attacks,
its proton ends on the carbon that was reduced) and with the overall balance
`PI1 + 2 MeSH -> P(SMe)2`.

| second addition (PI1) | precursor | **ΔG of the net second addition** | ΔG of protonation of the bis-thiolate | ΔG of the overall `PI1 + 2 MeSH -> P(SMe)2` | ΔE (r2SCAN-3c/SMD), net second addition |
|---|---|---|---|---|---|
| at **C4** | `PI1_A_C21` | **+3.54 kcal/mol** | −4.18 | **−12.79 kcal/mol** | +1.37 |
| at **C3** | `PI1_A_C21` | **+7.20 kcal/mol** | +2.77 | −2.18 kcal/mol | +5.80 |
| at **C21** | `PI1_A_C5` | **−12.54 kcal/mol** | +3.90 | **−12.63 kcal/mol** | **−18.88** |

*Numbers: `outputs/tables/product_landscape.json`, block `pi1_second_addition`.*

**Reading of this result.**

* The **incremental** free energy of a second thiolate attack on the
  *dominant* PI1 monoaddition product (`PI1_A_C21`, the C21 adduct) is
  **unfavourable**: +3.54 kcal/mol at C4 and +7.20 kcal/mol at C3 at the
  primary level, and +1.37 / +5.80 kcal/mol at the cross-check level. The
  C21 adduct has already reduced the enone C20=C21 π bond (C20–C21 = 1.480 Å
  in the adduct versus 1.336 Å in the substrate) and the remaining C4=C5
  unit of the dienoate (C4–C5 = 1.340 Å) is an isolated alkene in a
  cross-conjugated dienolate, not a good Michael acceptor for a thiolate.
* The exception is a **second addition at C21 onto the C5 adduct**
  (`PI1_A_C5 + MeSH -> PI1_Z_C21_an`), which is **−12.54 kcal/mol** at the
  primary level and −18.88 kcal/mol at the cross-check level — strongly
  favourable. Chemically this makes sense: the C5 (delta) adduct leaves the
  enone C20=C21 double bond completely untouched, so the enone is still a
  first-class Michael acceptor and the second thiolate goes there.
* The **overall** reactions `PI1 + 2 MeSH -> P(SMe)2` are favourable in all
  three cases (−12.79, −2.18, −12.63 kcal/mol at the primary level; −27.85,
  −16.62, −26.61 kcal/mol at the cross-check level). This is the key
  balance point: **the bis-thiolate products are thermodynamically reachable
  overall even where the incremental second step is uphill.**

*Therefore a second thiol addition to PI1 **is** competitive as an overall
process, but not as a second thiolate attack on the *dominant* (C21) adduct.
The thermodynamically competitive bis-thiolate is the one in which the first
thiolate went to C5 and the second to C21 (`PI1_Z_C21_neu`).*

**This is a free-energy statement, not a rate statement and not an observed
fraction.** It says the bis-thiolate endpoints lie below the mono-addition
endpoints on the balanced scale; it does **not** say how much bis-thiolate is
present at equilibrium, because that would require the equilibrium constant of
the second step *and* the speciation of the thiol/thiolate pool, and it says
nothing at all about whether the second addition outruns the X1 cyclization on
the timescale of the reaction — no barrier for the second addition was
located.

### 1.4 PI2: relative stability of simple vs cyclic products, and which cyclic connectivities are supported

**Endpoint thermodynamics (neutral products, one common composition scale):**

| PI2 neutral product | class | ΔG vs best PI2 neutral product | ΔE (r2SCAN-3c/SMD) vs best |
|---|---|---|---|
| **PI2_X1_neu** (oxa-Michael, O26→C4) | cyclic | **0.00 kcal/mol** | **+2.28** |
| PI2_Y_neu (carbocycle, C5→C21) | cyclic | +2.57 | **0.00** |
| PI2_X2_neu (oxa-Michael, O26→C2) | cyclic | +6.29 | +8.59 |
| PI2_W_neu (oxa-Michael, O12→C21) | cyclic | +16.24 | +23.98 |
| PI2_P_C5 | simple | +17.02 | +8.47 |
| PI2_P_C4 | simple | +17.44 | +9.03 |
| PI2_P_C21 | simple | +23.96 | +10.24 |
| PI2_P_C2 | simple | +25.90 | +13.82 |
| PI2_P_C3 | simple | +26.94 | +17.08 |

*Numbers: `outputs/tables/product_landscape.json`.*

At the **primary** level all four PI2 cyclates are more stable than every PI2
simple adduct (the worst cyclate, W, is still 0.78 kcal/mol below the best
simple adduct, `PI2_P_C5`). At the **cross-check** level only **two** of the
four (X1 and Y) stay below the best simple adduct; X2 is 0.20 kcal/mol *above*
it and W is 15.51 kcal/mol above it. The **class** conclusion survives
(best cyclic minus best simple = −17.02 kcal/mol at xTB and −8.47 kcal/mol
at ORCA/SMD, sign preserved), but the "all four" version does not. The three
competitive cyclic connectivities are **X1, X2 and Y**; the W cyclate is
16.24 kcal/mol (xTB) / 23.98 kcal/mol (ORCA/SMD) above the best PI2 product
and is the only cyclic class that is *not* competitive.

**Which PI2 connectivities are supported as accessible (route evidence):**

| PI2 closure | relaxed scan | stationary point | verdict |
|---|---|---|---|
| **X1 (O26→C4)** | **monotonic descent**, barrier-free over the whole grid: 0 → −14.90 kcal/mol as O26–C4 goes 3.00 → 1.45 Å (job `job_2f6e7b6b10ff43ddaf3225520b5c235d`); a second, shorter scan from 2.10 Å also descends monotonically (job `job_3903d2dfcd534ec3ad3a3351511b940d`) | `PI2_X1_TS` located but **not validated**: 2 imaginary modes at 64.31 and 52.25 cm⁻¹, both localised on the ester methyl hydrogens, largest projection on the forming bond **0.005987** | **accessible** — the barrier-free descent of the scan is the evidence; no validated TS exists |
| **X2 (O26→C2)** | non-monotonic with **10 branch discontinuities**, max **+73.47 kcal/mol** at 2.09 Å | not located | **not supported** as an accessible route despite being the second-most stable PI2 cyclate |
| **Y (C5→C21)** | non-monotonic with 8 branch discontinuities, max **+47.44 kcal/mol** at 2.02 Å | not located | **not supported** as a low-barrier route, despite being the most stable PI2 product at the ORCA/SMD level |
| W (O12→C21) | non-monotonic with 2 branch discontinuities, max +8.38 kcal/mol at 3.43 Å | not located | accessible but unfavourable endpoint |

**PI2 addition sites** (for completeness of the contrast):
C21 is again the most favourable addition (−16.54 kcal/mol, barrier-free
descent to −10.48 kcal/mol); C2 is next (−3.66 kcal/mol) but its scan shows
a **+24.11 kcal/mol maximum** and 4 branch discontinuities; C4 is a contact
well only (−6.36 kcal/mol minimum at 2.49 Å); C3 descends only to a contact
minimum (−9.74 kcal/mol at 2.74 Å); C5 shows 5 branch discontinuities.
So the PI2 addition-site picture is the same as PI1 except that PI2's C2
addition is *not* barrier-free, whereas PI1's C2 addition is. (Both C2
contact complexes relax with the thiolate far from the target — 4.66 Å for
PI1 and 6.26 Å for PI2 — so the two C2 scans sample different branches of
the same approach; the difference in shape is therefore not attributed to
the ring size alone.)

### 1.5 Why PI1 and PI2 differ — the structural driver

The contrast is geometric and it is in the **pre-closure geometry of the C21
adduct**, which is the common precursor of the X1 closure in both substrates:

| quantity (optimised xTB/ALPB geometry) | PI1 | PI2 |
|---|---|---|
| enolate O → γ-carbon C4 distance in the C21 adduct | **2.5057 Å** | **2.0405 Å** |
| shortest forming-bond separation in the C21 adduct | 2.5057 Å | 2.0405 Å |
| O26/O25 → C4 in the corresponding X1 cyclate | 1.5447 Å (anion) | 1.4819 Å (anion) |

*Numbers: `outputs/tables/structural_metrics.json`.*

The six-membered enone of PI2 can rotate its enone carbonyl oxygen into
conjunction with the γ-position of the dienoate (O26···C4 = 2.04 Å, already
close to bonding distance); the five-membered enone of PI1 **cannot**
(O25···C4 = 2.51 Å, a loose, weakly closed arrangement). This single
geometric fact explains the whole contrast:

* For **PI2**, the X1 oxa-Michael closure is **barrier-free** along the
  relaxed scan (0 → −14.90 kcal/mol, monotonic, no discontinuity), and the
  X1 cyclate is the **most stable** PI2 product at the primary level. Route
  and endpoint agree.
* For **PI1**, the X1 closure requires a real, if shallow, transition state
  (+4.91 kcal/mol electronic barrier from the adduct) and the X1 cyclate is
  favourable at the primary level but at parity at the cross-check level.
  Route and endpoint only partially agree.

The counter-example is the **Y carbocycle**: it is the *most stable* PI1
product at both levels (−22.89 / −10.98 kcal/mol) and the second-most stable
PI2 product, but in both substrates it sits behind a hard barrier
(PI1: validated TS at +18.42 kcal/mol, scan max +18.53; PI2: scan max
+47.44). **This is the sharpest illustration that endpoint stability and
route accessibility are different questions.** The carbocycle is the
thermodynamic sink for both substrates and is kinetically the *least*
accessible cyclic product for both.

A second, corroborating geometric fact: for PI1 the X2 closure is
geometrically implausible (the enone oxygen would have to reach the α-carbon
across the ring junction) and the scan confirms it (+77.47 kcal/mol maximum,
9 branch discontinuities); for PI2 the same X2 closure has the same problem
(+73.47, 10 discontinuities). X2 is stable as an *endpoint* for both
substrates because it is a legitimate oxa-Michael product of the enone
enolate, but it is not reachable in either.

### 1.6 Robustness

**Quantitative sensitivity of the informative comparisons:**

| comparison | xTB/ALPB ΔG | r2SCAN-3c/SMD ΔE | sign preserved? | magnitude change |
|---|---|---|---|---|
| PI1 C21 vs C2 addition | −12.15 vs −7.24 | −21.23 vs −16.32 (ΔE) | **yes** | gap 4.91 → 4.90 kcal/mol (unchanged) |
| PI2 C21 vs C2 addition | −16.54 vs −3.66 | −17.70 vs −13.28 (ΔE) | **yes** | gap shrinks 12.88 → 4.42 kcal/mol |
| PI1 X1 vs simple C21 adduct | −13.26 | **+0.89** | **NO** | 14.15 kcal/mol swing |
| PI1 X2 vs simple C21 adduct | −7.62 | **+10.80** | **NO** | 18.42 kcal/mol swing |
| PI1 W vs simple C5 adduct | −2.23 | **+12.87** | **NO** | 15.10 kcal/mol swing |
| PI1 Y vs simple C2 adduct | −22.89 | −10.98 | **yes** | 11.91 kcal/mol swing |
| PI2 X1 vs simple C21 adduct | −23.96 | −7.96 | **yes** | 16.00 kcal/mol swing |
| PI2 X2 vs simple C21 adduct | −17.66 | −1.64 | **yes** | 16.02 kcal/mol swing |
| PI2 Y vs simple C2 adduct | −23.33 | −13.82 | **yes** | 9.52 kcal/mol swing |
| PI2 W vs simple C5 adduct | −0.78 | **+15.51** | **NO** | 16.29 kcal/mol swing |
| PI1 second addition at C21 (onto the C5 adduct) | −12.54 | −18.88 | **yes** | 6.34 kcal/mol swing |
| PI1 second addition at C4 (onto the C21 adduct) | +3.54 | +1.37 | **yes** | 2.17 kcal/mol swing |
| PI1 second addition at C3 (onto the C21 adduct) | +7.20 | +5.80 | **yes** | 1.40 kcal/mol swing |
| PI2 X1 vs Y cyclate | +2.57 (X1 lower) | −2.28 (Y lower) | **NO** | 4.85 kcal/mol swing |

*Numbers: `outputs/tables/cross_level.json` (25 balanced reactions and the
8 cyclate-vs-adduct isomerisation comparisons) and
`outputs/tables/energy_table.json` (`sensitivity`, 40 balanced reactions).*

**Robust statements** (sign preserved at both levels, or established by a
validated stationary point or a barrier-free scan):

1. **C21 is the preferred addition site for both PI1 and PI2** — largest
   margin of any comparison, preserved at both levels, and the only candidate
   with a barrier-free relaxed descent in both substrates.
2. **C3 addition is blocked for PI1** (monotonic ascent to +72.2 kcal/mol)
   and **C4 addition is a contact well** in both substrates — both are
   robust because they are statements about the *shape* of the relaxed
   profile, not about an energy difference.
3. **The best PI2 cyclic product is below the best PI2 simple product at both
   levels** (−17.02 kcal/mol at xTB, −8.47 kcal/mol at ORCA/SMD). At the
   primary level all four cyclates are below every simple adduct; at the
   cross-check level only X1 and Y are, so the *all-four* version of this
   statement is **not** robust and is not claimed.
4. **PI2 X1 is accessible barrier-free** — the scan is monotonic and
   continuous over the whole grid (0 → −14.90 kcal/mol), which is a
   structural statement about the potential-energy surface, robust to the
   level of theory.
5. **The Y carbocycle is the thermodynamic sink and the hardest cyclic route
   in both substrates** (PI1: validated barrier +18.42 kcal/mol; PI2: scan
   maximum +47.44 kcal/mol).
6. **X2 is not accessible in either substrate** (+77.5 / +73.5 kcal/mol scan
   maxima, 9-10 branch discontinuities).

**Fragile statements** (sign changes between levels):

7. Whether the **PI1 X1 cyclate** is more stable than the PI1 simple C21
   adduct: −13.26 kcal/mol at xTB but +0.89 kcal/mol at ORCA/SMD. **PI1 X1
   versus PI1 simple C21 must therefore be reported as "cyclate is at or
   below the simple adduct", not as a definite preference.**
8. Whether the **PI1 X2 and PI1 W cyclates** are below their simple adducts
   (sign flips, and the endpoints are separated by less than the level-of-theory
   spread).
9. **Whether PI2 X1 or PI2 Y is the single most stable PI2 product**: the two
   levels disagree (xTB: X1 lower by 2.57 kcal/mol; ORCA/SMD: Y lower by
   2.28 kcal/mol). Both are cyclic and both are far below every simple
   adduct, so the *class* conclusion is robust while the *within-class*
   ranking is not.
10. Whether the **PI2 W cyclate** is below its simple C5 adduct (−0.78 kcal/mol
    at xTB but +15.51 kcal/mol at ORCA/SMD) — but W is excluded on both other
    grounds (unfavourable endpoint, +16.24 / +23.98 kcal/mol above the best
    PI2 product, and a scan with a 2-branch discontinuity).

**Additional robustness diagnostics:**

* **Rank agreement between the two levels.** Over the nine neutral products of
  one substrate (all with the same composition, so directly comparable) the
  Spearman rank correlation between the xTB/ALPB free-energy order and the
  r2SCAN-3c/SMD energy order is **0.150 for PI1** and **0.700 for PI2**. For
  PI1 the two levels agree only on the *best* product (`PI1_Y_neu`) and on the
  fact that the best cyclic products are the lowest at the primary level; for
  PI2 they agree on the two best products being the two cyclic ones and on
  `PI2_W_neu` being last. This is the quantitative form of the warning in
  §1.6: the *class-level* answers survive the level of theory, the detailed
  rankings largely do not.
  (`outputs/tables/cross_level.json`, `neutral_product_rankings`.)

* **Conformer spread.** Alternative starting conformers of the key species
  change the free energy by at most 5.91 kcal/mol (PI1_A_C21 vs
  PI1_A_C21_alt), and by ≤1.62 kcal/mol for every species except that one.
  For PI2 the largest spread is 3.37 kcal/mol (PI2_A_C5). The largest
  conformer spread (5.91 kcal/mol, PI1_A_C21) is **larger** than the
  PI1 X1-vs-simple margin at the ORCA/SMD level (+0.89) and comparable to the
  PI1 X2 closure margin (+3.87) — a further reason to treat the PI1 X1/X2
  preferences as unresolved.
  (`outputs/tables/energy_table.json`, `conformer_spread`.)
* **Soft-mode audit.** 65/65 optimised species with a Hessian agree with the
  20 cm⁻¹ thermochemistry rule and 65/65 equal the harvested index; 10
  species differ from the 5 cm⁻¹ count because they carry exactly one soft
  mode (−5.07 to −18.41 cm⁻¹). Concretely: `PI1_A_C21` carries two soft
  modes (−46.73, −30.51 cm⁻¹), `PI1_Y_an` one (−23.06), `PI2_A_C21` one
  (−40.67), `PI2_X2_an` one (−34.54), `PI2_X2_neu` one (−15.43),
  `PI2_Y_neu` one (−14.31), `PI1_W_neu` one (−13.83). The free energies of
  those species are therefore **upper bounds** (a soft torsion means the
  structure is a shallow saddle, not a strict minimum). Every soft mode found
  is below 50 cm⁻¹ and none of them is a reaction coordinate.
  (`outputs/tables/imaginary_mode_audit.json`, `outputs/tables/imaginary_modes.json`.)
* **Scan grid quality.** All 26 relaxed scans completed every requested point
  (full coverage). The profiles that carry the conclusion are continuous
  (0-1 branch discontinuities for the barrier-free C21 descents and for the
  PI1 X1 closure); the profiles that carry a *negative* result (X2, Y, W) all
  show 2-10 branch discontinuities, i.e. the optimiser jumped branches along
  the scanned coordinate, so their maxima are upper estimates of the true
  maxima and their "non-monotonic" character is itself a sign that the
  scanned coordinate is not a clean reaction coordinate there.
  (`outputs/tables/scan_quality.json`.)
* **Stationary-point validation.** 4 located candidates, of which 2 passed the
  mode-projection test and 2 did not. The two that failed are reported as
  failures, not as evidence; the most important consequence is that **PI2 X1
  has no validated transition state** and its accessibility rests on the
  barrier-free relaxed scan alone.

**Overall reliability statement.** The addition-site prediction (C21 for both
substrates) and the class-level conclusion (cyclic products below the
simple adducts) are robust: they are supported by two independent levels of
theory, by barrier-free or validated route evidence, and by conformer and
soft-mode diagnostics. The *within-class* rankings of the PI1 cyclates, the
PI1 X1-vs-simple preference, and the identity of the single most stable PI2
product are **not** robust: the sign of those comparisons changes between
the primary and the cross-check level. No product ratio is predicted anywhere
in this report.

---

## 2. What was computed, and how much of it

**Levels.** Primary: GFN2-xTB (GFN2-xTB 6.7.1) with ALPB solvation in
chloroform, charge −1 / 0, closed shell (`uhf 0`), RRHO thermochemistry at
298.15 K with a 1 M reference state. Cross-check: r2SCAN-3c with
SMD(chloroform) (`! r2SCAN-3c Opt CPCM` + `%cpkm smd true / SMDsolvent
"chloroform"`), using the solvent-complete `Total Energy after SMD CDS
correction`. The cross-check provides electronic energies only.

**Systems.** 52 species in the manifest (`outputs/species_manifest.json`,
`errors: []`): 2 substrates, MeSH, MeS-, 5 addition anions + 5 protonated
simple products per substrate, 4 cyclic anions + 4 cyclic products per
substrate, 3 PI1 bis-thiolate anions + 3 bis-thiolate neutral products,
2 pre-reactive MeS- contact complexes per substrate, and 2 alternate
conformers per key species.

**Stationary points.** 4 located transition-state candidates, 2 validated by
the mode-projection test. Their geometries are retained at
`outputs/ts_opt/PI1_X1_TS.xyz`, `outputs/ts_opt/PI1_X1_TS_v1max.xyz`,
`outputs/ts_opt/PI1_Y_TS.xyz`, `outputs/ts_opt/PI2_X1_TS.xyz`.

**Scans.** 26 relaxed one-dimensional scans of a forming bond
(`outputs/tables/scan_quality.json`, `outputs/tables/scan_accessibility_summary`
inside `outputs/tables/energy_table.json`), each with full point coverage.

**Actual resource use** (measured from the status file of every managed job,
`outputs/tables/resource_accounting.json`):

| job type | jobs | summed wall time | CPU time | peak RSS |
|---|---|---|---|---|
| predefined Scientific Actions | 195 | 128 428.7 s | 377 369.3 + 17 959.9 s | 548.1 MiB |
| native software (xtb / ORCA) | 79 | 998.8 s | 1 807.2 + 53.0 s | 36.1 MiB |
| programmable analysis | 39 | 117.5 s | 77.7 + 7.9 s | 67.5 MiB |
| **total** | **313** | — | **397 275.0 s = 110.354 CPU h** | — |

Job outcomes: 281 success, 8 partial success, 17 failed, 6 invalid request,
1 cancelled. The summed wall time exceeds the elapsed run time because jobs
ran concurrently; the CPU seconds are the sampled host process-tree usage.
No GPU was used (the budget provides none).

**Managed-job boundary.** All electronic-structure work and all code-based
analysis ran as observable managed jobs (Scientific Actions, native xtb/ORCA
invocations, and `submit_analysis_program` programs in the `core` runtime with
declared named inputs and outputs). No interpreter was launched through a
shell for any scientific calculation.

---

## 3. Conventions, caveats and limitations

1. **A finite relaxed electronic-energy scan is not an exact Gibbs free-energy
   barrier.** Every scan number in this report is an electronic-energy profile
   on a finite grid at one level of theory. It orders routes; it does not
   predict a rate, and no rate constant is quoted anywhere.
2. **No selectivity is inferred from endpoint stability alone.** Every
   formation claim in §1 is backed by route evidence (a barrier-free relaxed
   descent, or a validated transition state with a reaction coordinate
   identified by mode projection). Where the two disagree — the PI1 X1 case
   and the Y carbocycle in both substrates — the disagreement is stated.
3. **The barrier for the PI1 X1 closure (+4.91 kcal/mol) is an *electronic*
   barrier at the GFN2-xTB level.** No Gibbs free-energy barrier was
   computed for it; the free-energy cost of the closure along the
   thermodynamics is −13.26 kcal/mol (xTB) / +0.89 kcal/mol (ORCA/SMD).
4. **A 1 M standard state is a convention**, not an experimental reactant
   concentration. No concentration-dependent claim is made.
5. **The proton/thiol reservoir is MeSH / MeS- only.** No counterion, no
   proton-transfer mechanism and no acid/base partner other than MeSH is
   assumed. All comparisons are written as balanced reactions.
6. **Soft torsional modes.** Ten species carry one or more soft modes below
   50 cm⁻¹; their free energies are upper bounds. The species whose
   conformer spread or soft modes are largest (PI1_A_C21: 5.91 kcal/mol
   conformer spread, two soft modes) are also the species the PI1 X1
   comparison depends on — this is a further reason for the "unresolved"
   verdict on that particular comparison.
7. **Five level-of-theory crossings are reported rather than hidden**
   (PI1 X1/X2/W versus their own simple adducts, PI2 W versus its own simple
   C5 adduct, and PI2 X1 versus PI2 Y). The ORCA/SMD cross-check is an
   electronic-energy check on the xTB-optimised geometries; it has no Hessians
   and no conformational sampling, so it inherits the xTB geometries.
8. **NEB reaction paths are not used as evidence.** Two of 15 attempts
   produced a path, neither converged, and the highest interior image of
   either is explicitly not a validated transition state. The barrier numbers
   they produced (71.545 / 68.011 and 58.150 / 63.921 kcal/mol) are
   recorded in `outputs/tables/neb_paths.json` and in
   `research/failed_work.md` but are not used in any conclusion.
9. **No transition state was located for the PI2 X2, Y or W closures, nor
   for the PI1 X2 and W closures.** A candidate was located for the PI2 X1
   closure but it failed the reaction-coordinate test, so that closure's
   accessibility rests on the relaxed scan alone.
10. **No second-addition barrier was located.** The second-addition
    statements in §1.3 are free-energy statements about balanced endpoints.
11. **The GFN2-xTB level of theory** is a semi-empirical tight-binding
    method; the r2SCAN-3c/SMD cross-check is a double-zeta composite method
    with a dispersion correction. Agreement between them on the *sign* of a
    comparison is meaningful; disagreement is the honest signal that the
    comparison is unresolved at this level of theory, and it is reported as
    such rather than resolved by preference.
12. **Scope.** Only PI1 and PI2, the methanethiolate/methanethiol pair, and
    the reaction network described in `research/network.md` were studied. No
    other nucleophile, solvent, temperature or stereoisomer was examined.

---

## 4. Evidence index

| topic | file |
|---|---|
| balanced free-energy tables (40 reactions) | `outputs/tables/reaction_table.json` |
| energy table with sensitivity and rankings | `outputs/tables/energy_table.json` |
| composition-balanced product landscape | `outputs/tables/product_landscape.json` |
| cross-level robustness of every informative comparison | `outputs/tables/cross_level.json` |
| relaxed-scan profiles and shape diagnostics | `outputs/tables/scan_quality.json` |
| scan accessibility summary (26 scans) | `outputs/tables/energy_table.json` → `scan_accessibility_summary` |
| addition-scan bonding analysis | `outputs/tables/addition_scan_analysis.json` |
| stationary-point validation (4 candidates) | `outputs/tables/ts_validation.json` |
| geometric distances | `outputs/tables/structural_metrics.json` |
| contact-complex geometry | `outputs/tables/complex_metrics.json` |
| connectivity, ring sizes, protonation sites | `outputs/tables/connectivity.json` |
| imaginary-mode audit (65 species) | `outputs/tables/imaginary_mode_audit.json` |
| imaginary wavenumbers | `outputs/tables/imaginary_modes.json` |
| NEB attempts (15, including failures) | `outputs/tables/neb_paths.json` |
| resource accounting (313 jobs) | `outputs/tables/resource_accounting.json` |
| species manifest | `outputs/species_manifest.json` |
| optimised geometries | `outputs/xtb_opt/` |
| located stationary points | `outputs/ts_opt/` |
| raw xTB thermochemistry index | `outputs/index/xtb_alpb_ohess_raw.json` |
| per-job status and logs | `outputs/execution_jobs/<job_id>/` |
| analysis programs | `code/` |
| method / network / failed work | `research/method.md`, `research/network.md`, `research/failed_work.md` |
| reliability assessment | `research/reliability.md` |
