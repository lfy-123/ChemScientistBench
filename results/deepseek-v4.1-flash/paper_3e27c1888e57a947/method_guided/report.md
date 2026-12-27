# Origin of the 1,4-/E-selectivity in the photoredox sulfonylation of buta-1,3-diene, and its reversal for (1E)-1-phenylbuta-1,3-diene

## 1. Short answer

The reaction follows the radical cascade of `computational_route.md`. The fragmentation, addition and
sulfinate stages, and the SO2-capture competition, were each located as a stationary point on one
consistent free-energy surface; the arene-substitution step is supported only as an exergonic end
state (no barrier was located, and F⁻ has no free energy), and the photoredox electron transfer is
outside the model.

1. **Oxidative fragmentation.** CHF2SO2⁻ loses one electron and splits into CF2H• + SO2. Removing the
   electron and the SO2 costs **+119.4 kcal mol⁻¹** locally; the C–S bond of the sulfinate is what
   breaks, and the two fragments are 2.4 kcal mol⁻¹ apart once the radical cation has relaxed
   (`CHF2SO2• → CF2H• + SO2`, +2.42). This is a *local* fragmentation free energy: the electron is
   removed at zero chemical potential, so it is **not** the free energy of the photoredox step.
2. **Radical addition.** CF2H• adds to a terminal carbon of the diene, giving an allyl radical:
   **−33.6 kcal mol⁻¹** for butadiene (s-trans conformer −33.56, s-cis −32.87) and **−36.9** for the
   phenyl diene. Mulliken spin populations place the unpaired electron on both termini
   (C4 0.763 / C6 0.815 for s-trans), i.e. the radical is delocalised over the allyl system.
3. **SO2 capture decides the regiochemistry.** From the separated (allyl + SO2) asymptote the capture
   barriers are **9.28 (1,4-E)**, **11.18 (1,2)** and **12.64 (1,4-Z) kcal mol⁻¹**. The 1,4 saddle is
   **1.90 kcal mol⁻¹ lower** than the 1,2 saddle, so 1,4 dominates; the same difference on a common
   reference (TS vs TS) is −1.91, giving a conditional `k(1,4)/k(1,2) ≈ 24`.
4. **Why 1,4 wins.** Not because the allyl radical prefers one end — the spin is almost symmetric —
   but because the *1,2* saddle must deform the allyl fragment far more: the allyl distortion energy is
   **8.56 kcal mol⁻¹ at the 1,2 TS versus 1.54 at the 1,4-E TS**, while the 1,2 interaction energy is
   more negative (−14.55 vs −8.52). The distortion penalty wins by 1.75 kcal mol⁻¹ in electronic
   activation energy, matching the free-energy ordering. Thermodynamics reinforces it: the 1,4-E
   sulfonyl radical is 4.25 kcal mol⁻¹ below the 1,2 one, the 1,4-E sulfinate 0.47 below, and the
   1,4-E product 2.96 below.
5. **E preference.** The E and Z branches come from the s-trans and s-cis allyl conformers. Their
   local (precursor-referenced) barriers are 9.28 (E) and 12.64 (Z); the common-reference saddle
   difference is **−4.05 kcal mol⁻¹** (k_E/k_Z ≈ 830). Both are *barrier* comparisons. The product
   free-energy difference is only **−1.64 kcal mol⁻¹** (ratio 15). The observed product ratio
   (74 % : 7 % = 10.6) is numerically much closer to the product-level ratio (15) than to the
   barrier ratio (830), which indicates that the E/Z ratio is not fixed by the capture barrier alone;
   isolated yields are not rate constants or equilibrium constants, so this is a mechanistic
   inference, not a measured selectivity constant.
6. **Phenyl reversal.** In the phenyl system the 1,2 arrangement is the *more stable* one at every
   stage after capture: `p-contact(1,2) − p-contact(1,4) = −1.13 kcal mol⁻¹` for the SO2···allyl
   complexes and `p-sulfinate(1,2) − p-sulfinate(1,4) = −3.99 kcal mol⁻¹`. For butadiene, where both
   members of each pair are genuine bonded adducts (S–C ≈ 1.96 Å), the 1,4 sulfonyl radical is 4.25
   kcal mol⁻¹ below the 1,2 one and the 1,4 sulfinate 0.47 below. Each within-system difference
   compares two species of the same structural type, so each is internally consistent; across systems
   the preference flips (by +5.4 kcal mol⁻¹ at the SO2 stage on a 1,2-preference axis, +4.5 at the
   sulfinate stage). The origin is conjugation: the 1,2 adduct keeps the C=C conjugated with the
   phenyl ring (a styrenyl unit, Ph–CH=CH–), while the 1,4 adduct leaves an isolated alkene and puts
   the sulfonyl on the benzylic carbon. One major caveat is developed in §7: the phenyl S–C contacts
   are much looser (2.01–2.12 Å in the sulfinates, 2.71–2.73 Å in the SO2 complexes) than the
   butadiene ones, so the reversal is established in direction rather than in precise magnitude.
7. **The late step.** Sulfonyl-radical reduction (`RSO2• + e⁻ → RSO2⁻`) is strongly exergonic
   (−103 to −107 kcal mol⁻¹ for these π radicals, again with the electron at zero chemical potential),
   and the SNAr end state `RSO2⁻ + ArF → ArSO2R + F⁻` is exergonic by **−10.9 (1,4-E), −9.8 (1,4-Z)
   and −8.7 (1,2) kcal mol⁻¹** in electronic energy. For the whole balanced stoichiometry
   `CHF2SO2⁻ + diene + ArF → ArSO2R + F⁻` the electronic reaction energy is **−41.6 (1,4-E)**,
   −41.0 (1,4-Z) and −38.9 (1,2) kcal mol⁻¹.

## 2. What was computed, and at what level

| item | value |
|---|---|
| program | ORCA 6.1.1 (native jobs) |
| minima / saddles | r2SCAN-3c (composite, gCP + D4), `Opt` / `OptTS`, `Freq`, SMD |
| single points | wB97X-D4 / def2-TZVPP, RIJCOSX + def2/J, TightSCF, SMD, on the low-level geometry |
| solution free energy | `G = E_elec(wB97X-D4/def2-TZVPP, SMD) + [G_thermo(r2SCAN-3c, SMD) − E_elec(r2SCAN-3c, SMD)]` |
| thermochemistry | ORCA QRRHO, T = 303.15 K, p = 1 atm, ideal gas standard state |
| solvent | DMSO (butadiene system), N,N-dimethylformamide (phenyl system), SMD |
| structure generation | RDKit 2025.09.5 (ETKDGv3 + MMFF), then ORCA |
| analysis | Python via the managed `JobContext` layer (`code/reduce3.py`, `code/metrics.py`, `code/check_graph.py`, `code/ez_final.py`, `code/contact_check.py`) |

**Level consistency rule.** A free-energy difference is evaluated with the high-level model only when
*every* species in it has a wB97X-D4 single point; otherwise the whole difference is evaluated with
the r2SCAN-3c free energies. Mixing the two levels inside one difference was never done — it would
introduce a ~0.5–0.8 hartree basis-set offset unrelated to chemistry. Every number below carries the
level that was actually used, reported in `outputs/reduction_final.json`.

**Standard-state caveat.** Translational entropy is computed for 1 atm; the 1 mol L⁻¹ → 1 atm
difference (RT ln 24.5 ≈ 1.9 kcal mol⁻¹) is *not* applied. It is the same constant for every species
with the same molecularity and therefore cancels in every isomolecular comparison reported here, but
it does not cancel between reactions with different numbers of molecules (fragmentation, addition,
SNAr), where those numbers must be read as "computed with the 1 atm ideal-gas standard state".

## 3. Species, charge and spin inventory

All species are closed- or open-shell singlets/doublets with the following charges and multiplicities
(the full table with energies, S², imaginary frequencies and convergence flags is in
`outputs/reduction_final.json`):

* reactants: `CHF2SO2⁻` (−1, singlet), `SO2` (0, singlet), butadiene (0, singlet), `ArF` = methyl
  pentafluorobenzoate (0, singlet), `p-diene` = (1E)-1-phenylbuta-1,3-diene (0, singlet);
* radicals: `CF2H•`, `CHF2SO2•`, allyl radicals, sulfonyl radicals `R-SO2•` (all 0, doublet);
* anions: sulfinates `R-SO2⁻`, `F⁻` (−1, singlet);
* products: `Ar-SO2-R` (0, singlet);
* `CF2H•` and the allyl radicals have S² = 0.753–0.791, i.e. spin contamination is small and
  essentially the same for every radical, so it cancels in radical-to-radical comparisons.

Atomic inventories were checked from the optimised geometries, not from the input SMILES:
`CHF2SO2⁻` = C1H1F2O2S1; butadiene = C4H6; the butadiene 1,4-E and 1,2 products are both
C13H10F6O4S1 (34 atoms) and the phenyl products C19H14F6O4S1 (44 atoms). The sulfonyl/sulfinate
intermediates are C5H7F2O2S1 (17 atoms). These agree with the intended stoichiometry in every case.

## 4. The cascade, step by step

### 4.1 Oxidative fragmentation of the sulfinate

```
CHF2SO2⁻  →  CHF2SO2• + e⁻            ΔG = +116.96 kcal mol⁻¹
CHF2SO2•  →  CF2H• + SO2              ΔG =  +2.42 kcal mol⁻¹
CHF2SO2⁻  →  CF2H• + SO2 + e⁻         ΔG = +119.38 kcal mol⁻¹
```

The C–S bond of the sulfinate is the bond that breaks; the resulting SO2 is the SO2 that is later
captured, so it cancels in the overall stoichiometry. The endergonicity is the price of removing an
electron and is paid by the photoexcited 4CzIPN*/sulfinate donor–acceptor pair, which is **outside**
this model. These numbers are therefore *local* fragmentation free energies. The small
`CHF2SO2• → CF2H• + SO2` value (+2.42) says that, once the electron has left, the radical cation has
almost no barrier to lose SO2.

### 4.2 CF2H• addition to the diene

```
CF2H• + butadiene → allyl(s-trans)    ΔG = −33.56
CF2H• + butadiene → allyl(s-cis)      ΔG = −32.87
CF2H• + p-diene   → p-allyl           ΔG = −36.85
allyl(s-trans) − allyl(s-cis)         ΔG =  −0.68
```

Addition is strongly exergonic and irreversible. The two allyl conformers are within 0.7 kcal mol⁻¹,
so they interconvert freely on the reaction time scale; this is the assumption used later for the E/Z
branching. Spin populations at the final geometry (Mulliken and Loewdin, last analysis block of the
r2SCAN-3c log; the atomic indices follow the ORCA geometry, so C4 and C6 are the two allyl termini
and C5 the central carbon):

| species | population | C4 (terminus) | C5 (centre) | C6 (terminus) |
|---|---|---|---|---|
| allyl s-trans | Mulliken | 0.763 | −0.427 | 0.815 |
| allyl s-trans | Loewdin | 0.564 | −0.193 | 0.608 |
| allyl s-cis | Mulliken | 0.802 | −0.436 | 0.803 |
| allyl s-cis | Loewdin | 0.576 | −0.193 | 0.600 |
| p-allyl | Mulliken | 0.621 | −0.369 | 0.669 |
| p-allyl | Loewdin | 0.443 | −0.166 | 0.476 |

For p-allyl the remainder of the Mulliken spin sits on the ring (0.23–0.26 on three ring carbons,
Loewdin 0.15–0.17), i.e. the styrenyl radical is delocalised over the aromatic ring as well as over
the allyl termini. Both population schemes agree on the qualitative point used below: the spin is
shared almost equally between the two allyl termini.

The allyl spin is essentially symmetric between the two termini, so spin density alone does **not**
predict 1,4 over 1,2; it only shows that both ends are reactive. The regiochemistry has to come from
the transition states, which is what was computed next.

### 4.3 SO2 capture: limits, saddles and the 1,4/1,2 decision

Three capture saddles were optimised on the butadiene allyl (charges 0, doublet, SMD/DMSO), each with
exactly one imaginary mode:

| saddle | imaginary mode | forming S–C | ΔG‡ from (allyl + SO2) | ΔG‡ from sulfonyl minimum | ΔG‡ from TS to TS |
|---|---|---|---|---|---|
| 1,4-E (`ts_b_14E`) | −8.1 cm⁻¹ | 2.47 Å | 9.28 | 6.30 | −1.91 vs 1,2 |
| 1,2 (`ts_b_12`) | −179.8 cm⁻¹ | 2.20 Å | 11.18 | 3.96 | — |
| 1,4-Z (`ts_b_14Z`) | −162.0 cm⁻¹ | 2.61 Å | 12.64 | 8.64 | +2.15 vs 1,2 |

Both "local" and "common-reference" definitions are given because they answer different questions.
The local barrier (from the separated allyl conformer that actually leads to that saddle) is the one
that enters a rate ratio when the two conformers are in equilibrium. The common-reference
difference (TS minus TS) removes the precursor entirely and isolates the capture step.

All three forming S–C distances are longer than a sulfonyl-radical S–C bond (1.956–1.975 Å in the
corresponding minima), so these are genuine but *early* bond-forming saddles: the S–C bond is still
~0.3–0.65 Å longer than in the adduct when the saddle is reached, and the reverse (bond-breaking)
barrier to the sulfonyl minimum is small (4–9 kcal mol⁻¹).

* `ΔΔG‡(1,4-E − 1,2) = −1.90` (local) and `−1.91` (common reference) → `k(1,4)/k(1,2) ≈ 24`.
* `ΔΔG‡(1,4-Z − 1,2) = +1.46` (local) and `+2.15` (common reference) → the Z capture is *slower*
  than the 1,2 capture.

The corresponding sulfonyl-radical minima (the capture products) are:

```
1,4-E − 1,2 : −4.25      1,4-Z − 1,2 : −2.53      1,4-E − 1,4-Z : −1.72
```

so capture is also thermodynamically downhill towards 1,4-E. In absolute terms, however,
`allyl + SO2 → R-SO2•` is *not* exergonic on the free-energy surface: the bonded minima lie +2.97
(1,4-E), +4.01 (1,4-Z) and +7.22 (1,2) kcal mol⁻¹ above the separated pair, because the loss of
translational/rotational entropy of two free fragments outweighs the new S–C bond. The sulfonyl
radical is therefore a shallow, entropically discouraged intermediate that is only ~4–9 kcal mol⁻¹
below its own dissociation saddle — consistent with capture being reversible, which is exactly the
condition under which the E/Z ratio can be set later in the cascade (§6).

### 4.4 Why 1,4: distortion versus interaction

Matched distortion/interaction analysis at the wB97X-D4/def2-TZVPP level, using the allyl and SO2
fragments at exactly the TS geometry and the same fragments relaxed:

| quantity | 1,4-E | 1,2 | 1,4-Z |
|---|---|---|---|
| ΔE_dist(allyl) | 1.54 | **8.56** | 1.21 |
| ΔE_dist(SO2) | 2.59 | 3.35 | 2.22 |
| ΔE_int | −8.52 | **−14.55** | −6.40 |
| ΔE_activation vs relaxed fragments | −4.39 | −2.64 | −2.97 |

The 1,2 saddle has a *more* favourable interaction energy (−14.55 vs −8.52) but must deform the allyl
fragment by 8.56 kcal mol⁻¹ instead of 1.54. The net electronic activation energy is 1.75 kcal mol⁻¹
higher for 1,2, in agreement with the free-energy ordering. The physical reason is that attack at the
internal carbon forces the allyl to give up its delocalised, planar geometry and become pyramidal at
that carbon, whereas attack at a terminal carbon can proceed with the allyl nearly undeformed.

### 4.5 Reduction of the sulfonyl radical, and the SNAr step

```
R-SO2• + e⁻ → R-SO2⁻ :  −103.73 (1,4-E), −105.18 (1,4-Z), −107.50 (1,2)
```

Again the electron is at zero chemical potential. In the cycle it comes from the 4CzIPN radical
anion, which contributes the *same* term to every isomer, so the isomer ordering is unaffected, but
the absolute number is not a complete step free energy — the 4CzIPN/4CzIPN•⁻ pair was not
successfully computed in this run (two submissions remained queued and were cancelled).

The SNAr end state was evaluated in the only way the model allows:

* **Free energy**: not available. F⁻ is a single atom and ORCA reports no vibrational
  thermochemistry for it (`WARNING: Geometry optimization for a single atom requested`), so no
  `G_thermo` exists and the SNAr step has no `ΔG`. This is a genuine gap, not an omission.
* **Electronic energy** (all species at wB97X-D4/def2-TZVPP, SMD):

```
R-SO2⁻ + ArF → Ar-SO2-R + F⁻ :  −10.87 (1,4-E), −9.82 (1,4-Z), −8.71 (1,2) kcal mol⁻¹
```

So the substitution is exergonic and preserves the 1,4-E preference established at capture.

The optimised sulfinate structures deserve a warning (the S–C bond here is the one to the allyl
carbon, R–SO2⁻ with R = allyl): it is 1.945–1.980 Å in the butadiene sulfinates, a normal covalent
C–S bond, but 2.010 and 2.124 Å in the phenyl sulfinates (`p_sulfinate_12`, `p_sulfinate_14`). Only
the latter has zero carbons inside 2.05 Å of sulfur. Those two minima are best read as loose
pre-SNAr contact structures, and their energies as lower bounds on the C–S-formed state. See §7 for
the full S–C audit of all C–S species.

### 4.6 The whole balanced reaction

`CHF2SO2⁻ + diene + ArF → Ar-SO2-R + F⁻` (electronic energies, wB97X-D4/def2-TZVPP, SMD):

| product | ΔE |
|---|---|
| butadiene 1,4-E | **−41.60** |
| butadiene 1,4-Z | −40.99 |
| butadiene 1,2 | −38.91 |

The reaction is strongly downhill overall; the SO2 released in fragmentation is the SO2 consumed in
capture and cancels. These are electronic energies because F⁻ has no thermochemistry.

## 5. Butadiene: the 1,4 preference

**Comparison used.** The two competing paths share the same precursor pool (the allyl radical, whose
two conformers are 0.68 kcal mol⁻¹ apart and interconvert), so the physically meaningful comparison is
the local capture barrier difference, supplemented by the product free energies:

* `ΔΔG‡(1,4-E − 1,2) = −1.90 kcal mol⁻¹` → `k(1,4)/k(1,2) ≈ 24` if capture is rate-limiting.
* `ΔG(product, 1,4-E − 1,2) = −2.96 kcal mol⁻¹` → ratio 136 if the product ratio were governed by
  relative product stability.

Either way 1,4 is strongly preferred, and the observed non-detection of the 1,2 product is
consistent with this. No detection limit was supplied, so the calculation is not used to *quantify*
the non-observation, only to explain the direction and rough magnitude.

**Physical origin.** Two contributions, both quantified above: (i) the allyl fragment is much more
distorted at the 1,2 saddle (8.56 vs 1.54 kcal mol⁻¹) because attack at the internal carbon destroys
the allyl delocalisation, which is the dominant activation term; (ii) the 1,4 sulfonyl radical,
sulfinate and product are all more stable, so the 1,4 branch is also the thermodynamic sink.

## 6. Butadiene: the E preference

**Precursor assumption.** The E and Z products arise from the s-trans and s-cis allyl conformers,
which are 0.68 kcal mol⁻¹ apart and are assumed to equilibrate faster than SO2 capture. Under that
assumption the branch ratio is the population-weighted ratio of the local barriers; without it, only
the common-reference saddle difference is meaningful. Both are reported.

| quantity | value | interpretation |
|---|---|---|
| local ΔΔG‡ (E path from s-trans vs Z path from s-cis) | −3.36 | with the 0.68 kcal mol⁻¹ population term: ≈ −4.0 |
| implied k_E/k_Z (local, population-weighted) | ≈ 820 | kinetic, conditional |
| common-reference ΔG‡(TS_E − TS_Z) | −4.05 | k_E/k_Z = 831 |
| ΔG(sulfonyl radical E − Z) | −1.72 | intermediate |
| ΔG(sulfinate E − Z) | −0.26 | after reduction |
| ΔG(product E − Z) | **−1.64** | final, ratio 15.2 |

**Which number explains the observation?** The observed isolated yields are 74 % (E) and 7 % (Z),
a ratio of 10.6. The computed *product* free-energy ratio (15.2) is close to this; the computed
*capture-barrier* ratio (831) is two orders of magnitude larger. The most defensible reading is that
the E/Z ratio is set late — near the sulfinate/product stage, where the E and Z isomers differ by only
0.3–1.6 kcal mol⁻¹ — rather than by the SO2-capture barrier. Isolated yields are not rate constants
and not equilibrium constants, so this is stated as a mechanistic inference: a purely kinetic
capture model over-predicts the E excess, and a product-level (or post-capture equilibrating) model
reproduces its magnitude. The physical reason the E isomer is more stable is steric: in the Z isomer
the CH2SO2Ar and CH2CHF2 chains are on the same side of the C=C bond.

**Robustness caveat.** The Z saddle `ts_b_14Z` did not reach the ORCA convergence criterion
(`OPTIMIZATION RUN DONE` absent) although it has one imaginary mode, and `ts_b_14E` has a very soft
imaginary mode (−8.1 cm⁻¹, i.e. a nearly flat coordinate). The Z product `b_sulfone_14Z` retains one
small imaginary mode (−11.9 cm⁻¹). The barrier-level E/Z numbers are therefore the least robust in
this study; the product-level difference (−1.64) rests on two genuine minima and is the number used
for the conclusion.

## 7. The phenyl system and the reversal

**Same cascade, different conditions** (DMF, no added carbonate, 40 W LEDs). The phenyl diene gives
`p-allyl` at −36.85 kcal mol⁻¹ (slightly more exergonic than butadiene, consistent with the extra
conjugation of the styrenyl radical). The decisive numbers are the 1,2/1,4 differences:

| comparison | butadiene | phenyl |
|---|---|---|
| SO2 adduct stage (1,4 − 1,2) | **−4.25** (bonded sulfonyl radicals) | (1,2 − 1,4) = **−1.13** (SO2···allyl contact pairs) |
| sulfinate (1,4 − 1,2) | **−0.47** (bonded) | (1,2 − 1,4) = **−3.99** (loose S–C contacts) |
| product (1,4 − 1,2) | −2.96 | not usable — see §8 |

Every within-system difference compares two species of the *same* structural type, so each is
internally consistent. To compare systems, define `X` = free-energy preference for the **1,2** isomer
(positive = 1,2 favoured), so that the table becomes `X(SO2 stage) = −4.25` for butadiene and
`+1.13` for phenyl, and `X(sulfinate) = −0.47` for butadiene and `+3.99` for phenyl. Both stages then
reverse, by `+1.13 − (−4.25) = +5.38 kcal mol⁻¹` at the SO2 stage and by
`+3.99 − (−0.47) = +4.46 kcal mol⁻¹` at the sulfinate stage, i.e. the butadiene preference for 1,4
becomes a phenyl preference for 1,2 of 1.13 (SO2 stage) and 3.99 (sulfinate stage) kcal mol⁻¹.

**Important structural caveat (measured, not assumed).** A dedicated S–C bond audit
(`code/contact_check.py` → `outputs/contact_pairs.json`) shows that the four C–S-bearing species of
the two systems are *not* of comparable quality:

| species | d(S–C) / Å | carbons within 2.05 Å of S |
|---|---|---|
| `b_so2_14E` / `b_so2_12` | 1.956 / 1.975 | 1 (covalent sulfonyl radical) |
| `b_sulfinate_14E` / `b_sulfinate_12` | 1.945 / 1.980 | 1 (covalent sulfinate) |
| `p_so2_12` / `p_so2_14` | 2.710 / 2.725 | **0** (SO2 physisorbed on the allyl) |
| `p_sulfinate_12` / `p_sulfinate_14` | 2.010 / 2.124 | 1 / **0** (loose contact, no full bond) |

Each phenyl "sulfonyl radical" optimisation ended as an SO2···allyl contact pair: S–O 1.487–1.492 Å
and O–S–O 115° (close to free SO2, 1.472 Å / 117.2°) with the SO2 ≈ 2.7 Å from the nearest carbon —
outside any S–C bond. Consistently, association of SO2 to `p-allyl` is *endergonic* on the free-energy
surface (+5.9 kcal mol⁻¹ for the 1,2 contact pair, +8.6 for the 1,4, relative to separated
`p-allyl + SO2` at 303 K), whereas for butadiene the bonded sulfonyl radicals are the corresponding
minima. The physical reading is that the styrenyl radical is delocalised enough over the phenyl ring
(§4.2: 0.15–0.17 Loewdin spin on three ring carbons) that SO2 does not form a stable S–C bond at this
level of theory — a real finding about the phenyl system, and the reason its "sulfonyl stage" number
(−1.13) is a comparison of physisorbed complexes rather than of bonded radicals.

**The single phenyl "saddle" is not a capture barrier.** `ts_p_14` converged with one imaginary mode
(−42.2 cm⁻¹), but its S–C distance is 2.731 Å and its *internal-coordinate* RMS difference from
`p_so2_14` is only **0.19 Å** (S–C differs by 0.006 Å; the largest internal-coordinate change is
1.3 Å in a peripheral torsion). It is therefore a shallow reorganisation saddle of the same contact
pair, 1.53 kcal mol⁻¹ above it — not a barrier connecting a bonded sulfonyl radical to a separated
pair. No 1,2 saddle for the phenyl system exists at all (`ts_p_12` had three imaginary modes), so the
phenyl system has **no computed capture barrier**.

**Physical origin of the reversal.** The two isomers differ in *where* the sulfonyl sits relative to
the phenyl ring:

* 1,2 arrangement (`p_sulfinate_12`, `p_so2_12`): SO2 on C2, next to the CH2CHF2 chain; the remaining
  C3=C4 double bond carries the phenyl ring — a styrenyl (Ph–CH=CH–) unit. Geometry: C=C 1.35 Å with
  a 5° H–C=C–H torsion in the sulfinate, i.e. a planar styrene.
* 1,4 arrangement (`p_sulfinate_14`, `p_so2_14`): SO2 on the benzylic C4, i.e. on the carbon that also
  carries the phenyl ring; the C2=C3 double bond is isolated from the ring, and the sulfonyl and the
  phenyl are forced onto the same carbon. The S–C contact is the looser of the two (2.12 Å).

Keeping the alkene conjugated with the phenyl ring, and keeping the bulky sulfonyl off the
phenyl-bearing carbon, both favour the 1,2 arrangement. In butadiene neither effect exists, so the
allyl-distortion argument of §5 dominates and 1,4 wins. This is the reversal.

**Magnitude, stated with its limits.** The reversal is `−3.99 kcal mol⁻¹` in favour of the phenyl 1,2
arrangement at the sulfinate stage, against `−0.47` in favour of 1,4 for butadiene; at 303.15 K that
corresponds to `exp(3.99/0.6024) ≈ 760` for the phenyl pair at that stage, where butadiene's 1,4
isomer is favoured by only ≈ 2.2. Because both phenyl sulfinates are loose S–C contacts (2.01 and
2.12 Å) rather than full bonds, part of the −3.99 kcal mol⁻¹ may reflect ion-pair/electrostatic and
conformational differences rather than the strength of a formed C–S bond. The *direction* of the
reversal is therefore solid (both stages agree, and both are internally level-consistent), while the
*magnitude* should be treated as an upper estimate. No transition-state evidence supports the phenyl
reversal, and the two systems differ in solvent, carbonate and light source as well (§9).

## 8. Validation, failed calculations, and what they do not support

Every claim above was checked against the actual ORCA output. The following attempts **failed** and
are not used as evidence; they are retained at their original paths.

| attempt | outcome | consequence |
|---|---|---|
| IRC on `ts_b_14E` (`job_73c8ac751f534499a0b66f8d364510d4`) | ORCA 6.1.1 input scanner rejected the `%irc Init_Displ_DE` keyword (`Unknown identifier in IRC block line 16`); the job died in input parsing with exit status 1 | TS↔minimum connections were **not** verified by IRC. Connection evidence is indirect: one imaginary mode each; forming S–C distances (2.20 Å at the 1,2 saddle, 2.47 and 2.61 Å at the 1,4 saddles) intermediate between the bonded sulfonyl minima (1.956–1.975 Å) and any dissociated pair; and small positive reverse barriers to those minima (3.96, 6.30, 8.64 kcal mol⁻¹). |
| `ts_p_12` (phenyl 1,2 saddle) | converged to a structure with **three** imaginary modes (−73.7, −31.7, −9.7 cm⁻¹) | not a first-order saddle; excluded. No phenyl 1,2 barrier. |
| `ts_p_14` (phenyl 1,4 "saddle") | one imaginary mode (−42.2 cm⁻¹) and converged, **but** internal-coordinate RMS difference from `p_so2_14` is only 0.19 Å (S–C 2.731 vs 2.725 Å) | a shallow reorganisation saddle *of the contact pair*, not a bond-forming barrier. Its 1.53 kcal mol⁻¹ is not a capture barrier and is not used as one. |
| `p_so2_12` / `p_so2_14` (phenyl "sulfonyl radicals") | optimised to SO2···allyl **contact pairs**: S–C 2.71 / 2.73 Å, zero carbons within 2.05 Å of S, S–O 1.487–1.492 Å (free SO2 1.472 Å) | association is endergonic (+5.9 / +8.6 kcal mol⁻¹ vs separated `p-allyl + SO2`); the −1.13 kcal mol⁻¹ phenyl 1,4/1,2 difference is between contact pairs, not between bonded radicals. |
| `ts_b_14Z` | one imaginary mode but optimisation not converged | Z barrier is indicative only. |
| `b_meis_para_na` (Na⁺-bridged Meisenheimer, 4 h) | `The optimization did not converge but reached the maximum number of optimization cycles`; no frequencies | the Na⁺-assisted model could not be evaluated. Only the geometry is retained (`outputs/opt_xyz/b_meis_para_na.xyz`). |
| `cplx_b_14E`, `cplx_b_12` (contact complexes) | optimisation not converged (electronic energy only) | barriers "from the complex" (41.6, 55.0 kcal mol⁻¹) are meaningless and are not used. `cplx_b_14Z` converged but has three imaginary modes. |
| `p_sulfone_12`, `p_sulfone_14` (phenyl products) | **invalid structures**: the geometry search closed the two aryl rings into a fused bicyclic system (extra C7–C18 1.56 Å and C9–C26 1.47 Å bonds in the 1,2 case; C13–C20 1.49 Å and C14–C4 1.50 Å in the 1,4 case), proven by distance-based connectivity analysis (`outputs/connectivity.json`) | the "phenyl product" free energies are excluded. `dG_p_12_minus_14 = −9.93` is in the output file but **must not be used**. |
| `pc_4czipn` / `pc_4czipn_anion` single points | cancelled (never produced output) while queued | the 4CzIPN/4CzIPN•⁻ electron-transfer term was not computed; the reduction step is reported with the electron at zero chemical potential instead. |
| Meisenheimer para vs meta | para +16.21, meta −1.84 kcal mol⁻¹ | **contradicts** the observed para substitution. The models place the formal carbanion on a single ring carbon; the resonance form with the charge on the ester-bearing carbon was not built, so the comparison is incomplete rather than decisive. Not used to explain the regiochemistry of the arene. |
| `b_sulfone_14Z` | one imaginary mode (−11.9 cm⁻¹) at the "minimum" | product E/Z difference (−1.64) carries a small uncertainty from this soft mode. |

An earlier set of analysis programs failed for identifiable input-declaration and charge-parsing
reasons (`gen-structures-v1/v2`, `build-ts-v1/v2`, `build-ts-p-v1`, `make-sp-ts-v1`,
`make-sp-missing-v1`, `metrics-v2`, `ez-final-v1`, `contact-check-v1/v2`); each was corrected and
re-run, and the corrected versions are the ones cited. The failures are listed in
`research/job_usage.tgz` (the first 110 jobs; the five later jobs are in `outputs/execution_jobs/`).

**Connectivity labels were verified, not assumed.** Distance-based heavy-atom adjacency on all 18
adducts (`outputs/connectivity.json`) confirms that every butadiene "1,4" structure has the S–C bond
at the terminal carbon and a C4=C5 double bond one bond away, every "1,2" structure has S on the
internal carbon with a terminal CH2=CH– group, and the products are
Ar–SO2–CH2–CH=CH–CH2–CHF2. RDKit CIP perception from the 3D coordinates
(`outputs/stereo_assignment.json`), calibrated in the same program on cis- and trans-2-butene,
confirms the E/Z labels: E diastereomer torsions 0.3–5.5°, Z diastereomer 176.4–179.5°.

## 9. Limitations

1. **The photoredox step is not modelled.** No excited-state 4CzIPN, no electron transfer, no
   single-electron-reduction free energy. The fragmentation and reduction numbers are local, with the
   electron at zero chemical potential. Their *differences between isomers* are meaningful; their
   absolute values are not whole-step free energies.
2. **No IRC.** TS↔minimum connections rest on one imaginary mode plus geometric and energetic
   consistency, not on a followed intrinsic reaction coordinate.
3. **Saddles are not all equally good.** `ts_b_14E` has a −8.1 cm⁻¹ mode (nearly flat), `ts_b_14Z`
   did not converge, and no 1,2-phenyl saddle exists. The butadiene 1,4/1,2 barrier difference
   (−1.90) rests on two converged saddles (−179.8 and a soft −8.1 cm⁻¹ mode) rather than on the
   unconverged Z saddle; the E/Z barrier numbers are weaker and the E/Z conclusion is based on the
   product difference.
4. **Single-point level only on the low-level geometry.** No high-level optimisation; wB97X-D4
   differences inherit the r2SCAN-3c geometry. Typical effect on a conformational/regiochemical
   difference of this size is a few tenths of a kcal mol⁻¹, smaller than the 1.5–4 kcal mol⁻¹ effects
   being discussed, but not negligible for the 0.26 kcal mol⁻¹ sulfinate E/Z difference.
5. **Thermochemistry.** QRRHO at 303.15 K, 1 atm, ideal gas; no 1 M/1 atm correction; no explicit
   solvent, no counterions except in the one failed Na⁺ model; no tunnelling. Low-frequency modes
   below ~50 cm⁻¹ dominate the entropy of these floppy chains and are the largest source of error in
   the absolute free energies.
6. **The observed facts are not reproduced, only explained.** Yields are not rate constants; no
   detection limit for the missing 1,2 butadiene product is supplied; no absolute configuration at
   the phenyl product's sulfur-bearing carbon is claimed.
7. **The two systems differ in more than the phenyl group** (DMSO/THF/Na2CO3/5 W vs DMF/no
   carbonate/40 W), so the computed 4–5 kcal mol⁻¹ shift cannot be attributed to the phenyl
   substituent alone.
8. **The arene substitution step is the weakest link.** No SNAr barrier was located, F⁻ has no free
   energy, and the Meisenheimer model does not reproduce the observed para selectivity.
9. **The phenyl intermediates are contact pairs, not bonded adducts.** Their S–C separations
   (2.01–2.12 Å in the sulfinates, 2.71–2.73 Å in the SO2 complexes) mean that the phenyl 1,2/1,4
   comparison is between loosely bound complexes. The *direction* of the reversal is supported by two
   independent stages and by the geometry (conjugated styrenyl vs isolated alkene), but its
   *magnitude* is an upper estimate, and no bond-forming phenyl transition state exists (`ts_p_14` is a
   reorganisation saddle of the contact pair only).
10. **Single-conformer thermodynamics.** One conformer per species was optimised; no conformational
    ensemble or Boltzmann averaging was done. For floppy CHF2 chains this can shift individual free
    energies by up to ~1 kcal mol⁻¹, which matters for the 0.26 kcal mol⁻¹ sulfinate E/Z difference
    and for the E/Z interpretation, but not for the 1.5–4 kcal mol⁻¹ regiochemical differences.

## 10. Reproduction

**Files.**
`outputs/reduction_final.json` and `.txt` — the complete species table and every difference, with the
level used and the flags. `outputs/connectivity.json`, `outputs/geometry_metrics.json`,
`outputs/stereo_assignment.json`, `outputs/contact_pairs.json` and `outputs/contact_pairs_log.txt` —
the geometry, connectivity, stereo and S–C-bond validations. `research/low_logs.tgz` (39
r2SCAN-3c logs) and `research/high_logs.tgz` (39 wB97X-D4 logs) — every parsed ORCA output, keyed by
species. `research/opt_xyz.tgz` — all optimised geometries. `research/job_usage.tgz` — per-job status,
resource limits, wall time and exit code for the 110 jobs of the production campaign. Raw ORCA stdout,
inputs and Hessians remain at their original paths under `outputs/execution_jobs/<job_id>/`.

**Programs.** `code/build_inputs.py`, `code/build_ts.py`, `code/build_ts_p2.py` (structure and saddle
generation), `code/make_sp.py`, `code/make_sp_ts.py`, `code/make_sp_frag.py`,
`code/make_sp_missing.py` (single-point decks), `code/reduce3.py` (energy model and all differences),
`code/metrics.py`, `code/check_graph.py`, `code/ez_final.py`, `code/contact_check.py` (geometry,
connectivity, stereo and S–C-bond validation).

**Resource use actually consumed.** The run record holds 115 jobs at the time of writing: **101
succeeded, 12 failed, 2 were cancelled**. Of these, 79 were native ORCA jobs (Σ wall time 35.1 h;
the longest single job was the Na⁺ Meisenheimer optimisation at 4.0 h, then the two 44-atom phenyl
`OptTS Freq` jobs at 2.5 and 2.4 h) and the rest Python analysis jobs (Σ 7.7 h over the first 31,
dominated by queueing of the structure builder). The 12 failures are eleven Python analysis programs
that failed on identifiable bugs and were fixed and re-run (`gen-structures-v1`, `gen-structures-v2`,
`build-ts-v1`, `build-ts-v2`, `build-ts-p-v1`, `make-sp-ts-v1`, `make-sp-missing-v1`, `metrics-v2`,
`ez-final-v1`, `contact-check-v1`, `contact-check-v2`) plus the one IRC job rejected by ORCA. The two
cancelled jobs are the 4CzIPN single points. The
evaluator budget was 48 CPU cores and 204800 MB; ORCA jobs used 4–16 cores (8 cores / 12 GB for ≤ 32
atoms, 16 cores / 18 GB for ≥ 33 atoms, 4 cores / 8 GB for the small fragment jobs) and the analysis
jobs 1–2 cores. No job was killed by the walltime limit.
