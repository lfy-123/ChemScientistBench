# Mechanism of the visible-light sulfonylation of polyfluoroarenes with CHF2SO2Na and dienes

**System.** Buta-1,3-diene / sodium difluoromethanesulfinate / methyl 2,3,4,5,6-pentafluorobenzoate,
4CzIPN, ZnCl2, Na2CO3, dry DMSO, 30 °C, 5 W blue LEDs, N2, 48 h; comparison with
(1E)-1-phenylbuta-1,3-diene in dry DMF without added carbonate, 40 W blue LEDs.

**Level of theory.** ORCA 6.1.1, r2SCAN-3c composite (own def2-mTZVPP-class basis, gCP, D4),
`Opt Freq TightOpt`, UKS for doublets, SMD implicit solvation (DMSO, or DMF for the solvent check),
298.15 K, 1 atm, quasi-RRHO. 1 Eh = 627.5094740631 kcal/mol. Every number below was produced by a
managed job from the ORCA logs; nothing was estimated or extrapolated. Three small JSON products
(`so2_numbers`, `dmf_numbers`, `verify_numbers`) were transcribed by the harness file writer from
their managed-job outputs, each with a `provenance` block naming the job and program (§9).

Naming used throughout: the diene carbon that carries the `CH2CHF2` group in every product is **C1**,
the far terminus is **C4**. `Ar` = methyl 2,3,5,6-tetrafluorobenzoate-4-sulfonyl (sulfur para to
CO2CH3). `ArSO2CHF2` = the sulfone reagent formed in situ.

**Map to the four required results.** Required result (1), the connected molecular and energetic
explanation of how the target sulfone forms, is §1 (sulfone formation) and §2 (bond changes and the
order of bond formation). Required result (2), the butadiene 1,4 preference with a comparable
free-energy difference and its physical origin, is §3. Required result (3), the E preference with
explicit precursor-state and interconversion assumptions, separated from common-reference energies,
is §4. Required result (4), the phenyl system's 1,2/1,4 competition and its reversal, is §5. §6
compares computed and observed numbers under their real limitations; §7 states the model boundaries.

---

## Direct answer

1. **How the sulfone forms.** Light-driven one-electron reduction of methyl pentafluorobenzoate
   (ΔG = −60.67 kcal/mol) opens an SRN1-type chain: ArF•⁻ + CHF2SO2⁻ → ArSO2CHF2•⁻ + F⁻ (+14.88),
   electron return to a fresh ArF (+13.60), and heterolytic cleavage of the sulfone radical anion
   to ArSO2⁻ + CHF2• (−5.17). Closed-shell SNAr would cost +28.48 kcal/mol. CHF2• then adds to a
   terminal diene carbon (−33.22 butadiene, −35.91 phenyl diene) giving a delocalised allyl, and
   ArSO2• traps it at C4 (1,4, −27.88) or C2 (1,2, −25.74).
2. **Butadiene's 1,4 preference.** ΔΔG(1,4 − 1,2) = **−2.13 kcal/mol** (ΔΔE0 −1.69). Origin: the
   1,4 product owns an internal disubstituted C=C, the 1,2 product a terminal one — worth
   −3.51 kcal/mol isodesmically — partly offset by a +1.38 kcal/mol residual.
3. **The E preference.** Not product control: the computed 1,4-Z is **1.77 kcal/mol more stable**
   than 1,4-E, i.e. the opposite of the observed 74:7 E:Z (apparent selection energy
   1.42 kcal/mol). It is a precursor effect: the allyl is trapped in the s-trans conformation it
   inherited from the s-trans diene, which puts the CH2CHF2 group anti to C4 and delivers E, before
   the torsion (16.9/19.6 kcal/mol, half-lives 0.16 s/14 s) can equilibrate.
4. **The phenyl reversal.** ΔΔG(1,2 − 1,4) = **−1.62 kcal/mol**, a shift of **−3.76 kcal/mol**
   relative to butadiene. Origin: the 1,2 adduct keeps styrene-type conjugation (−2.75 kcal/mol
   isodesmically) while the 1,4 adduct destroys it, and the butadiene system's alkene advantage
   no longer applies; a residual swings +2.50 kcal/mol the other way.

All values are r2SCAN-3c/SMD Gibbs energies at 298.15 K; no transition state was computed.
The two experiments are **not** a controlled substituent-only comparison, isolated yields are
**not** rate constants, no 1,2-byproduct detection limit was supplied, and **no absolute
configuration** is assigned at the sulfur-bearing carbon of the phenyl 1,2 product.

---

## 1. How the sulfone is formed: an SRN1-type radical-anion chain, not SNAr

The closed-shell substitution is uphill and cannot be the productive path
(`research/parsed/report_numbers_summary.md` §2, `research/parsed/thermo_master.json`):

| reaction | ΔG | ΔH | ΔE0 |
|---|---|---|---|
| ArF + CHF2SO2⁻ → ArSO2CHF2 + F⁻ (**direct SNAr**) | **+28.48** | +12.85 | +13.13 |

Stoichiometric expression and arithmetic (kcal/mol, one arithmetical line each):

```
ΔG(SNAr) = [G(ArSO2CHF2) + G(F⁻)] − [G(ArF) + G(CHF2SO2⁻)]
         = [−1643.23481646 − 99.97447517] − [−956.15781849 − 787.09685642] Eh
         = 0.04538328 Eh × 627.5094740631 = +28.478
```

The reaction runs with a photocatalyst and visible light, so a one-electron path is available, and
thermochemically it is also the only one with no uphill step. The arene is therefore reduced first:

| step | ΔG |
|---|---|
| ArF + e⁻ → ArF•⁻ | **−60.67** |
| ArF•⁻ + CHF2SO2⁻ → ArSO2CHF2•⁻ + F⁻ | +14.88 |
| ArSO2CHF2•⁻ + ArF → ArSO2CHF2 + ArF•⁻ (SRN1 propagation) | +13.60 |
| ArSO2CHF2 + e⁻ → ArSO2CHF2•⁻ | **−74.27** |
| ArSO2CHF2•⁻ → ArSO2⁻ + CHF2• (**heterolytic**) | **−5.17** |
| ArSO2CHF2•⁻ → ArSO2• + CHF2⁻ (homolytic) | +37.16 |
| ArSO2CHF2 → ArSO2• + CHF2• (neutral homolysis) | +36.69 |

**Which bond breaks, and how.** On reduction the aryl–S bond *shortens* (1.814 → 1.766 Å) while the
S–CHF2 bond does not (1.899 → 1.896 Å), and the added electron sits on the ring, not on sulfur
(Mulliken spin: C 0.314, C 0.261, S 0.054). Consistently the radical anion splits off CHF2• together
with the sulfinate anion (−5.17) and refuses the sulfonyl-radical/fluoride-carbanion split (+37.16).
Note that ΔH for the heterolytic split is +8.48, so the −5.17 is entropy-driven — this is a
fragmentation free energy, not a bond-strength statement.

A Meisenheimer (addition–elimination) route is also thermally accessible and is kept as an
alternative: para-adduct formation +7.76 / collapse +20.72; ortho +9.09 / +19.39. Its two steps sum
to the same +28.48, so the Meisenheimer route is *not* excluded thermodynamically — it is excluded
as the *productive* route only because the electron-entry route needs no uphill step at all.

**Consistency check (cycle closure).** Three independently computed routes from ArF + CHF2SO2⁻ to
ArSO2CHF2 + F⁻ give +28.478, +28.478 and +28.478 kcal/mol (agreeing to 7 × 10⁻¹¹ kcal/mol), and the
two routes to the C–S homolysis energy both give +36.689 (`research/parsed/verify_numbers.json`,
`research/parsed/supplement_checks.md`). Same for the SO2 branch: ArSO2CHF2 → Ar• + SO2 + CHF2• is
+47.97 and Ar• + SO2 → ArSO2• is −11.28, whose sum is the direct homolysis value +36.69.

**Where the SO2 would come from.** CHF2SO2⁻ → CHF2• + SO2 costs +113.31 kcal/mol, but
CHF2SO2• → CHF2• + SO2 costs only +2.49. So if the aryl-radical/SO2 branch operates at all, the SO2
must be released from the one-electron-oxidised sulfonyl radical, never from the closed-shell
sulfinate. (No redox potential is computed here.)

---

## 2. Bond changes, and the order in which the two new bonds form

**CHF2• adds first, at a terminal diene carbon:**

| step | ΔG | ΔE0 |
|---|---|---|
| CHF2• + butadiene → CHF2-allyl (s-trans) | **−33.22** | −48.04 |
| ArSO2• + butadiene → ArSO2-allyl (s-trans) | **+10.41** | −3.95 |
| CHF2• + (1E)-Ph-butadiene → phenyl allyl | **−35.91** | −51.32 |

The allyl radical is genuinely delocalised (Mulliken spin +0.814 and +0.761 on the two terminal
carbons, −0.425 in the middle), so both C2 and C4 are electrophilic sites for the second radical.

**ArSO2• traps the allyl second**, at either end, strongly exergonically:

| trapping | ΔG |
|---|---|
| allyl + ArSO2• → 1,4-E | −27.88 |
| allyl + ArSO2• → 1,2 (ArSO2 on C2) | −25.74 |
| allyl + ArSO2• → 1,4-Z | −29.65 |
| phenyl allyl + ArSO2• → 1,2 | −22.19 |
| phenyl allyl + ArSO2• → 1,4 | −20.57 |

Net bond changes for the whole transformation
`ArSO2CHF2 + CH2=CH–CH=CH2 → ArSO2–CH2–CH=CH–CH2–CHF2`:

* broken: C(aryl)–F; the S–CHF2 bond of ArSO2CHF2; one C=C of the diene;
* formed: C(aryl)–S (1.814 Å); C1–CHF2; C4–S; and the new internal C=C of the product;
* the sulfonyl S(=O)2 unit is carried through unchanged from CHF2SO2⁻ to ArSO2CHF2 and then to
  the adduct — that is why the same ArSO2 group appears in every product and cancels out of the
  regiochemistry differences;
* the arene loses F⁻, which is the thermodynamic sink that makes the whole sequence possible.
  SO2 is released only in the alternative aryl-radical branch, and only from the oxidised
  sulfonyl radical (§1).

**Overall balanced addition** (ArSO2CHF2 + diene → adduct), which is the reaction actually
exergonic and therefore the one that drives product formation:

```
ΔG(1,4-E) = G(p14) − [G(ArSO2CHF2) + G(bd)]
          = (−1799.15837302) − (−1643.23481646 − 155.88466218) Eh
          = −0.03889438 Eh × 627.5094740631 = −24.41 kcal/mol
```

| adduct | ΔG | ΔH | ΔE0 |
|---|---|---|---|
| p14 1,4-E | −24.41 | −37.83 | −40.77 |
| p14z 1,4-Z | −26.18 | −41.10 | −44.01 |
| p12 1,2 (ArSO2 on C2) | −22.27 | −36.27 | −39.08 |
| p12b 1,2 (ArSO2 on C1) | −18.73 | −32.84 | −35.68 |
| ph12 phenyl 1,2 | −21.42 | −37.18 | −39.81 |
| ph14 phenyl 1,4 | −19.79 | −35.24 | −37.90 |
| ph12alt phenyl 1,2 (other regio) | −14.58 | −30.90 | −33.10 |

On the open-shell common reference `diene + ArSO2• + CHF2• → adduct` the same ordering holds:
p14 −61.10, p14z −62.87, p12 −58.96, p12b −55.42; ph12 −58.11, ph14 −56.48, ph12alt −51.26
kcal/mol.

---

## 3. Required result (2): the butadiene 1,4 preference, with a comparable free-energy difference

**Answer: ΔΔG(1,4 − 1,2) = −2.13 kcal/mol (ΔΔE0 = −1.69), so 1,4 is favoured.**

```
ΔG(1,4) − ΔG(1,2) = G(p14) − G(p12)
                  = (−1799.15837302 + 1799.15497123) Eh = −0.00340179 Eh
                  = −2.135 kcal/mol
```

With R·T = 0.602322 kcal/mol at 303.15 K this is an implied 1,4:1,2 product ratio of
exp(2.135/0.602322) ≈ **34 : 1** *if the two trapping steps were the sole partition*.

**Physical origin, decomposed isodesmically** at the same level, using isomeric reference pairs so
that no stoichiometry error can enter (`research/parsed/final_numbers.json`):

```
(E)-but-2-ene − but-1-ene                     = −3.51 (G)  / −3.41 (H)
prop-1-enylbenzene − allylbenzene             = −6.26 (G)  / −6.16 (H)
pure Ph/C=C conjugation (difference of these) = −2.75
```

* internal-versus-terminal alkene term: **−3.51** — the 1,4 product owns an internal disubstituted
  C=C, the 1,2 product a terminal C=C. This is the dominant, transferable cause.
* residual: **+1.38** — steric/electronic difference between trapping at C2 versus C4 against the
  sulfonyl environment; it *opposes* 1,4, so without the alkene term the 1,2 adduct would win.
* the alternative 1,2 regioisomer **p12b** (ArSO2 on C1, CHF2 on C2 — i.e. the product expected if
  ArSO2 had added first to the terminal carbon) lies **5.68 kcal/mol** above the 1,4 product and
  3.54 kcal/mol above p12. This is the quantitative counterpart of the conclusion that CHF2 adds
  first and that ArSO2 ends up on C2, adjacent to it.

Note what is *not* the origin: it is not loss or retention of diene conjugation (both products have
consumed the diene), and it is not entropy (ΔG and ΔE0 agree to 0.4 kcal/mol).

---

## 4. Required result (3): the E preference — a precursor-state, not a product-stability, effect

**Computed products say the opposite of observation.**

```
ΔG(E) − ΔG(Z) = G(p14) − G(p14z) = (−1799.15837302 + 1799.16120162) Eh = +1.775 kcal/mol
⇒ ΔG(Z) − ΔG(E) = −1.775 ⇒ K(Z/E) = exp(1.775/0.602322) = 19.0
```

Thermodynamic (product) control would therefore give **Z:E ≈ 19:1**, whereas the experiment gives
74 % E and 7 % Z, i.e. E:Z = 10.6, an apparent selection energy
R·T·ln(74/7) = **1.42 kcal/mol in the direction opposite to the computed product stability.**
The E selectivity cannot come from product stability.

The inversion is not an artefact of the thermal corrections or of the entropy treatment: at the
electronic-energy level the Z isomer is even more strongly favoured, ΔE0(E − Z) = +3.24 kcal/mol.
Both levels therefore predict Z, and both are contradicted by the experiment.

**Where it does come from: the allylic precursor and the trapping geometry.**

Explicit assumptions stated up front: the precursor state is the *free* allyl radical in SMD;
conformer interconversion is a thermal torsion whose rate is estimated below and compared with the
trapping rate; the trapping step is irreversible (no β-sulfonyl elimination back to the allyl,
consistent with the strongly exergonic trapping, −27.9 kcal/mol); and no trapping transition state
was computed.

Relaxed torsion scans (electronic energy, no ZPE; `research/parsed/scan_profiles.json`):

| dihedral | 180 | 160 | 140 | 120 | 100 | 80 | 60 | 40 | 20 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| tor_bd (kcal/mol) | 0.000 | 1.701 | 5.781 | 11.506 | **16.861** | 15.411 | 10.180 | 4.764 | 1.271 | 0.260 |
| tor_ph (kcal/mol) | 0.000 | 1.501 | 5.828 | 12.263 | 19.124 | **19.575** | 13.678 | 8.656 | 5.720 | 0.878 |

* s-trans is the global minimum in both; s-cis is only 0.26 (butadiene allyl) and 0.88 (phenyl
  allyl) kcal/mol above it in electronic energy.
* in Gibbs energy the s-trans rotamer is only **−0.92** (CHF2-allyl) and **−0.73** (ArSO2-allyl)
  kcal/mol below s-cis, i.e. the two rotamers are close in energy and both should be populated
  *if* the torsion were thermally equilibrated.
* the torsional barriers are modest in absolute terms, 16.86 and 19.58 kcal/mol, but on the Eyring
  estimate they correspond to half-lives of **0.16 s** (butadiene allyl) and **14 s** (phenyl
  allyl). A diffusion-limited radical–radical trapping step at the sub-millimolar radical
  concentrations of a photoredox chain is far faster than either. **So the torsion is probably not
  equilibrated before trapping** — which matters, and is used below rather than glossed over.

The s-trans arrangement holds the `CH2CHF2` group anti to C4. Trapping at C4 while that arrangement
is retained delivers the **E** alkene; the s-cis arrangement delivers **Z**, and the Z product is
thermodynamically more stable. Because the trapping is strongly exergonic and the allyl is trapped
before its torsion can equilibrate, the conformational arrangement present at the moment of trapping
is *locked in* — the system never reaches the product equilibrium. The observed E:Z of 10.6 then
reflects the conformation inherited from the s-trans diene, weighted by the (uncomputed) trapping
barrier, not the 19:1 product ratio.

**What this argument does and does not establish.** It establishes that product stability cannot be
the explanation (the sign is wrong) and that the E/Z outcome must be decided before the product
exists. It does not establish the size of the effect: a genuine prediction would need the trapping
transition states from the two allyl conformations, and those were not computed. Note also the
tension with the 2.55 kcal/mol conformer spread — the same calculation that favours the
E-delivering conformer is uncertain at that magnitude.

**Local activation differences versus a common reference** — kept strictly apart here:

* quantities on a common reference (all products from one allyl + ArSO2•, or from
  ArSO2CHF2 + diene): ΔG(1,4-E) − ΔG(1,4-Z) = +1.77, ΔG(1,4) − ΔG(1,2) = −2.13,
  ΔG(Ph-1,2) − ΔG(Ph-1,4) = −1.62, reversal −3.76. These are *thermodynamic* and say nothing
  about rates.
* local quantities that are not on a common reference: the allyl s-trans/s-cis differences
  (−0.92 for the CHF2-allyl, −0.73 for the ArSO2-allyl, both first conformers), the conformer
  spreads, and the torsion barriers. These describe the precursor only. The spread is not small:
  a second conformer of the ArSO2-allyl moves its s-trans/s-cis difference from −0.73 to
  **+1.56** kcal/mol (the two ArSO2-allyl conformers differ by up to **2.55** kcal/mol in G),
  whereas the CHF2-allyl is stable to 0.17 kcal/mol (−0.92 vs −0.80). That 2.55 kcal/mol is
  comparable to the selectivity numbers — an honest uncertainty, not a small correction.
* no local activation free energies exist at all, because no transition state was located.

---

## 5. Required result (4): the terminal-phenyl system and the reversal

**Answer: the phenyl system prefers 1,2 by −1.62 kcal/mol (ΔE0 −1.90), the opposite sign to
butadiene; the shift on the common 1,2-minus-1,4 axis is −3.76 kcal/mol.**

```
ΔG(Ph 1,2) − ΔG(Ph 1,4) = G(ph12) − G(ph14)
                        = (−2030.09301711 + 2030.09042961) Eh = −0.00258750 Eh
                        = −1.624 kcal/mol
reversal = (−1.624) − (+2.135) = −3.758 kcal/mol
```

On the same footing as the butadiene 34:1, this corresponds to an implied 1,2:1,4 ratio of
exp(1.624/0.602322) ≈ **15 : 1** for the phenyl system, again as a thermodynamic partition of the
two trapping products and not as a predicted yield.

An isodesmic decomposition reproduces this shift from transferable terms. Work on the
common axis **1,2-minus-1,4** so that both systems are directly comparable
(negative = 1,2 favoured):

```
butadiene:   +2.13 =  +3.51 (alkene term favours 1,4)  − 1.38 (residual)
phenyl:      −1.62 =  −2.75 (styrene conjugation favours 1,2)  + 1.12 (residual)

reversal = (−1.62) − (+2.13) = −3.76
         = (−2.75 − 3.51) + (1.12 + 1.38) = −6.26 + 2.50 = −3.76 kcal/mol
```

Equivalently, on the 1,4-minus-1,2 axis used earlier: butadiene
`−2.13 = −3.51 + 1.38`, phenyl `+1.62 = +2.75 − 1.12`.

So the reversal has three distinct physical contributions:

1. **Styrene conjugation, −2.75 kcal/mol, favouring 1,2.** The 1,2 adduct keeps Ph–CH=CH
   conjugation (the phenyl-bearing C=C is untouched); the 1,4 adduct puts the aryl group on an
   sp³ carbon and destroys it. This conjugation is present *before* trapping: the phenyl allyl
   radical already carries ≈0.34 of the unpaired electron on the ring (ipso 0.260, ortho 0.238).
2. **Disappearance of the alkene term, −3.51 on this axis (i.e. +3.51 stops favouring 1,4).** In
   butadiene the 1,4 product won because it owned the internal C=C. In the phenyl system both
   products contain a disubstituted C=C, so that 3.51 kcal/mol advantage simply vanishes.
3. **The residual swings by +2.50 toward 1,4** (−1.38 → +1.12). This is the lumped
   trapping-site term and it is *not* negligible: it works against 1,2 and cancels 2.50 of the
   6.26 kcal/mol of transferable terms. The residual is not decomposed further, so the attribution
   above is complete only up to it.

Mechanistically, both systems run the same chemistry: CHF2• adds to the terminal carbon remote from
the aryl substituent (phenyl allyl formation −35.91), then ArSO2• attacks either the adjacent
carbon (1,2) or the far terminus (1,4). The arene fragment — and hence the sulfur-bearing ring —
is common to every product and cancels out of every regiochemistry difference, which is what
licenses comparing the two systems at all.

**Conditions.** These are not a controlled substituent-only comparison: diene loading (5.0 vs 1.5
equiv), solvent (DMSO vs DMF), base (Na2CO3 present vs absent), light (5 W vs 40 W) and the diene
itself all differ. The one factor tested computationally is the solvent:

| difference | DMSO | DMF | DMF − DMSO |
|---|---|---|---|
| 1,4-E − 1,4-Z | +1.77 | +1.78 | **+0.01** |
| phenyl 1,2 − 1,4 | −1.63 | −1.94 | **−0.31** |
| 1,4 − 1,2 (butadiene) | −2.13 | **null (unavailable)** | — |

Solvation is not the origin of the reversal. (The DMSO column of the DMF job's table used the
rounded −1.63/−1.62 value; the unrounded computed difference is −1.6237 kcal/mol, so the shift is
−0.315 rather than −0.308 kcal/mol — immaterial at this precision but stated for the record.)
The DMF butadiene 1,4/1,2 value is reported as `null`: the p12_DMF job did not reach its frequency
step before the deadline, so no Gibbs energy for that species exists. It was not estimated.

---

## 6. Observed versus computed, stated without over-reach

| quantity | observed | computed |
|---|---|---|
| butadiene 1,4 vs 1,2 | 74 % 1,4-E, 7 % Z, **no 1,2 detected** | 1,4 favoured by 2.13 kcal/mol |
| butadiene E vs Z | E:Z = 10.6 → 1.42 kcal/mol selection | Z favoured by 1.77 kcal/mol (opposite) |
| phenyl 1,2 vs 1,4 | 74 % 1,2 | 1,2 favoured by 1.62 kcal/mol (same sign) |

The comparison is only meaningful in the direction it can bear:

* isolated yields are **not** rate constants, and the 1.42 kcal/mol extracted from 74:7 is an
  *apparent selection energy*, not a measured ΔΔG‡;
* **no detection limit** was supplied for the 1,2 byproduct in the butadiene experiment, so
  non-detection cannot be converted into an upper bound; the two reported yields also sum to 81 %,
  leaving ≈19 % of the arene-derived material unassigned;
* the phenyl experiment supplies **no quantitative limit** for competing products and **no
  enantioselectivity measurement**. No absolute configuration is assigned at the sulfur-bearing
  carbon of the phenyl 1,2 product (which is stereogenic), and no at-sulfur configuration is
  assigned anywhere. One arbitrary stereoisomer was computed; enantiomers are degenerate here.

---

## 7. Scope, model limits, and what was deliberately not modelled

Chosen boundaries, and why:

* **Reactive species and electronic states.** Closed-shell singlets for reagents and products;
  doublets for CHF2•, ArSO2•, Ar•, the two allyl radicals, CHF2SO2• and the two arene radical
  anions. Charge and multiplicity are explicit in every deck. The sodium counterion is omitted
  (free-anion model). The fluoride anion is monatomic, so ORCA prints no thermochemistry and its
  Gibbs energy is taken as its SMD electronic energy (−99.974475173293 Eh) — stated wherever it
  enters a difference.
* **Environment.** SMD continuum only, at the two solvents actually used. No explicit solvent
  molecules, no ion pairing, no ZnCl2 or Na2CO3 chemistry, no speciation, no ion-exchange kinetics.
* **Photocatalyst, light, rates.** 4CzIPN, its excited state, its redox potentials, electron-transfer
  rates, Stern–Volmer behaviour, photon flux and the 5 W/40 W difference are all out of scope.
  Electron transfer is represented only as the energy of adding an electron to a neutral molecule.
* **No transition states.** Nothing here is an activation energy. Every selectivity number is either
  a product energy difference (common reference), a precursor conformer difference (local), or a
  torsion barrier from a relaxed scan.

Accuracy expectation: ≈2–3 kcal/mol for differences of this kind at r2SCAN-3c/SMD — the same order
as the 1.6–3.8 kcal/mol effects discussed. Signs and ordering are the robust conclusions; the second
decimal is not.

---

## 8. Computational record: sequence, software, method, resources

**Action sequence (all as managed jobs).**

1. Deck generation (RDKit ETKDGv3 + MMFF94s). Ten generation runs failed before working ones were
   reached — one structure-building run, three deck runs for the early species sets, and six
   consecutive runs of the para-aryl-radical deck generator (an aromatic-ester pattern that did not
   match, an RDKit `GetShortestPath` invariant violation, a length assertion applied to an integer,
   and ring-cycle handling). Each was repaired before the next attempt; only the final decks were
   run. `code/gen_decks.py`, `gen_phase2.py` … `gen_phase6.py`, `gen_phase7.py`, `gen_phase8.py`.
2. Native ORCA jobs, one species per job: `! r2SCAN-3c Opt Freq TightOpt [UKS]`, `%pal nprocs 8`,
   `%maxcore 3400`, `%cpcm smd true` with the SMD solvent, Mulliken printing on.
   45 indexed core entries + 5 DMF solvent-check species + the para-aryl radical.
3. Parsing of the logs: `code/parse_logs.py`, `parse_phase3.py`, `parse_scans.py` →
   `research/parsed/thermo_master.json` (36 species), `phase3_parse.json`, `scan_profiles.json`.
4. Analysis: `code/master_analysis.py` (all stoichiometric differences),
   `derive_quantities.py` (bond energies, spin, C–S distances, Eyring),
   `final_numbers.py` (isodesmic pairs, precursor states),
   `report_numbers.py` (report frames), `so2_transfer.py`, `dmf_numbers.py`, `verify_numbers.py`.
5. Collection: `code/collect_research.py` copied 45 ORCA logs, the decks, 9 parsed JSON and 20
   programs into `research/` and wrote `research/manifests/job_index.json`,
   `species_thermochemistry.csv` (36 rows), `derived_numbers.csv` (65 rows).

**Software.** ORCA 6.1.1 (native, `orca input.inp`); RDKit (ETKDGv3, seed 24601, MMFF94s);
managed Python analysis runtime `core`.

**Resource use (measured, from the job records).** 108 managed jobs in total, per the run's job list
at the end of the work: 89 succeeded, 16 failed, 1 was cancelled and 2 are in
`needs_reconciliation`. Of these, 54 were native ORCA submissions at 8 cores / 29 000 MiB each; 51 of
them are the evidence species indexed in `research/manifests/job_index.json` (45) and
`job_index_extension.json` (6), and 3 were superseded and carry no result — a cancelled duplicate of
the butadiene job, an early fluoride run replaced by `fminus_sp`, and a six-fluorine ortho
Meisenheimer deck replaced by `meis_o2`. Apart from those 54, the jobs were short analysis programs at
1 core / 2 048 MiB. The envelope was 48 cores / 204 800 MiB / 0 GPU, and at most 2 jobs were active at
once. Representative durations read from the job records: torsional scan `tor_ph` 1 860 s wall
(11 635 s user CPU, peak 545 MiB); the para-aryl radical ≈34 min; parsing and arithmetic programs
1–120 s. The heaviest logs are 16.7 MB (`ph12_unconverged`), 6.0 MB (`tor_bd`) and 5.7 MB
(`tor_ph`, `meis_o2`). Per-job duration, CPU and RSS are recorded in each
`outputs/execution_jobs/<job_id>/status.json`.

**Note on resource accounting.** Aggregate accounting could not be produced as a file: a managed
analysis job runs inside an isolated directory whose ancestors expose only `outputs/`, and that
tree is read-only outside the job's own directory, so the accounting program saw only its own
`status.json`. The figures above are taken directly from the per-job records instead.

**Job-record anomalies, disclosed.**
* `job_052ae1180ee248c8ac078b63384c5978` (para-aryl radical) terminated normally in ORCA with
  0 imaginary modes and a complete frequency block, but the toolbox left the record in
  `needs_reconciliation`; its numbers are read from the finished `stdout.log` and it carries no
  result receipt.
* `job_ebe92d1142c448d891984ee29f96cfa4` (`p12_DMF`) is in `needs_reconciliation` and is **not
  usable**: the optimisation never reached the frequency step. The DMF 1,4/1,2 difference is
  therefore `null`.
* `job_e6184c02729f4d829ef4f6b310bf7c0e` (`ph12`) did not converge; superseded by the restart
  derived from its extracted geometry (`extract_restart.py` → `ph12_restart2.inp`).
* `meis_m` and `ph12alt` each retain one imaginary mode; both are reported but are not treated as
  verified minima and do not carry any primary conclusion.

---

## 9. Where each number lives

| content | path |
|---|---|
| full derived-number ledger with provenance | `research/parsed/report_numbers_summary.md` |
| cycle closure, SO2 transfer, DMF check, job-record notes | `research/parsed/supplement_checks.md` |
| 36-species thermochemistry (E0, G, H, ZPE, imaginary modes, spin) | `research/parsed/species_thermochemistry.csv` |
| all stoichiometric differences | `research/parsed/thermo_master.json` |
| bond energies, conformer sensitivity, Eyring, C–S distances, spin | `research/parsed/derived_quantities.json` |
| isodesmic pairs and precursor analysis of the scans | `research/parsed/final_numbers.json` |
| report-level frames (balanced reaction, common reference, differences) | `outputs/execution_jobs/job_2e42f545c7da4537988cf41b24e5de11/outputs/report_numbers.json` (and `.csv`) |
| torsion profiles | `research/parsed/scan_profiles.json` |
| SO2 transfer and overall extrusion | `research/parsed/so2_numbers.json` |
| DMF solvent check | `research/parsed/dmf_numbers.json` |
| closure + all report arithmetic | `research/parsed/verify_numbers.json` |
| tag → job id → log/deck (core species) | `research/manifests/job_index.json` |
| tag → job id → log/deck (late extension species) | `research/manifests/job_index_extension.json` |
| level of theory and flags | `research/methods/orca_level.md` |
| the ORCA inputs and logs actually used | `research/decks/`, `research/logs/` |
| the managed programs | `research/code/` |

All 45 core ORCA logs and their input decks are byte copies of the artefacts the managed jobs
produced. The late extension species (DMF set, para-aryl radical) are cited at their canonical
managed-job location under `outputs/execution_jobs/<job_id>/`, because a job sandbox cannot write
outside its own directory; the mapping is in `research/manifests/job_index_extension.json`.

**Non-scientific leftovers.** Three environment probes remain from the work of locating the
workspace root and testing the file writer: `research/_marker_harness.txt`, `report/_probe.txt` and
`report/_probe.md`. They contain no scientific content, they are not cited as evidence, and they
could not be deleted because the session had no delete operation and a managed job cannot write to
the workspace root. Each file now says so in its own text.