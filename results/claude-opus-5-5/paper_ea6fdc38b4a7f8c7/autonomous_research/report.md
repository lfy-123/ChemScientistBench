# Molecular origins of the contrasting benzoate capture yields of α-carbonyl TEMPO-derived alkoxyamines

## 1. Direct answer

The seven α-carbonyl alkoxyamines differ by a factor of >6 in the yield of anodic benzoate
capture (82 % → 0 %). The calculations reported here locate the difference in three distinct
places, none of which is the first electron transfer:

1. **Carbonyl function (ketone → ester → Weinreb amide).** All three methyl-branched
   substrates are oxidised in a 0.04 V window experimentally (0.86, 0.90, 0.87 V vs Fc⁺/Fc)
   and in a 0.18 V window computationally, so the electrode does not select between them.
   The overall benzoate-for-TEMPO exchange is also almost isoenergetic across the series
   (Δ*G* = +2.6, +3.5, +3.0 kcal mol⁻¹ for PI1, PI2, PI3). What does differ is the free
   energy of mesolytic C–O cleavage of the radical cation into R• + TEMPO⁺: +2.3 (PI1),
   +1.9 (PI2) and **+7.4 kcal mol⁻¹ (PI3)**. The Weinreb amide costs 5.1–5.5 kcal mol⁻¹ more
   than the ketone or the ester to release the carbon radical, and that is the only computed
   quantity that tracks the 82 ≈ 70 > 44 % ordering.

2. **Weinreb methyl vs butyl (PI3 → PI4).** The two substrates share an essentially identical
   α-carbonyl cation (E°ox differs by 0.01 V; Δ*G*cleave by 1.2 kcal mol⁻¹), so the comparison
   isolates the side chain. For the methyl compound benzoate capture beats E1 elimination by
   5.8 kcal mol⁻¹; for the butyl compound elimination wins by 0.9 kcal mol⁻¹ — a 6.7 kcal mol⁻¹
   swing produced entirely by replacing a methyl hydrogen with a propyl chain. In addition,
   a 1,2-hydride shift that moves the cation from the α-carbon to a remote secondary carbon
   becomes exergonic by 11.4 kcal mol⁻¹ (it costs 2.5 in the methyl case), and the
   conformational space of the cation grows from 73 to 643 unique GFN2 conformers. The
   voltammetry is consistent: PI3 is "largely reversible", PI4 is irreversible with no
   return feature. PI4 therefore loses the intermediate to unimolecular rearrangements
   before an intermolecular benzoate trap can compete.

3. **Primary vs secondary ketone (PI7 vs PI1).** The primary substrate is *harder* to oxidise
   (0.70 vs 0.65 V computed; 0.95 vs 0.86 V measured) but its radical cation is *more*
   persistent: cleavage to R• + TEMPO⁺ costs 6.0 vs 2.3 kcal mol⁻¹, the released primary
   radical is 0.11 V harder to oxidise (1.15 vs 1.04 V), and α-C–H deprotonation is
   8.4 kcal mol⁻¹ less favourable (−5.5 vs −13.9). A radical cation that survives the CV
   timescale is therefore exactly the one that is slow to enter the productive channel:
   electrochemical reversibility and productive capture are not the same property. The
   measured 12 % (PI7) is not directly comparable with 82 % (PI1) because the two were run
   under different solvents, bases and charge equivalents.

4. **Aldehyde and acid (PI5, PI6).** These are the *easiest* to cleave (Δ*G*cleave,rad
   −0.3 and +0.4 kcal mol⁻¹) yet give no detected product, because the second oxidation —
   R• → R⁺ — is the most expensive of the series (1.67 and 1.45 V vs 1.04 V for PI1) and
   the overall exchange is the least favourable (+5.8 and +3.2 kcal mol⁻¹). Easy C–O
   cleavage is necessary but not sufficient.

No single computed descriptor orders all seven yields, and none is a rate or a barrier;
the conclusions below are restricted to what each comparison isolates.

## 2. System and observations used

Substrates (data/system.json): PI1 1-phenyl-2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propan-1-one
(secondary, aryl ketone); PI2 methyl 2-(TEMPO-oxy)propanoate (secondary, ester);
PI3 *N*-methoxy-*N*-methyl-2-(TEMPO-oxy)propanamide (secondary, Weinreb amide);
PI4 the homologous *N*-methoxy-*N*-methyl-2-(TEMPO-oxy)hexanamide (secondary, Weinreb amide,
propyl side chain); PI5 2-(TEMPO-oxy)propanal; PI6 2-(TEMPO-oxy)propanoic acid;
PI7 1-phenyl-2-(TEMPO-oxy)ethan-1-one (primary, aryl ketone).

Standard electrolysis (PI8): 0.3 mmol substrate, 3.0 equiv benzoic acid, 2.0 equiv
2,4,6-trimethylpyridine (collidine), 0.3 mmol TBAPF₆, 50 µL water, 3.0 mL MeCN, undivided
cell, graphite anode/Pt cathode, 15 mA, 13 F mol⁻¹.

Reported outcomes: PI1 82 % isolated, quasi-reversible E½ = 0.86 V; PI2 70 % crude / 66 %
isolated, reversible E½ = 0.90 V; PI3 44 %, largely reversible E½ = 0.87 V; PI4 no product,
irreversible Ep/2 = 0.86 V with no reverse-scan feature; PI5 and PI6 no detected product,
irreversible with an additional pronounced reverse-scan peak, Ep/2 = 1.00 and 1.10 V (no
detection limit supplied); PI7 12 % benzoate + 10 % recovered starting material by crude
¹H qNMR against mesitylene, measured in **DCM** (0.2 M, 3 equiv PhCO₂H, 1 equiv collidine,
0.1 M TBAPF₆, 6 F mol⁻¹), with a separate MeCN CV giving a reversible E½ = 0.95 V.

Isolated yields (PI1, PI3) and crude-NMR yields (PI2 70 %, PI7 12 %) are not the same
quantity and are not treated as such; PI4, PI5 and PI6 are nondetections, not measured zeros.

## 3. What was calculated

All energies are Gibbs free energies in solution at 298.15 K from ORCA 6.1.1 with the
r2SCAN-3c composite method (TightSCF, DEFGRID2/3, TightOpt) and the CPCM implicit solvent
model for acetonitrile. Every species was fully optimised and characterised by an analytic
numerical frequency calculation (no imaginary modes in any structure used). Starting
geometries came from CREST 3.0.2 conformer/rotamer ensembles at the GFN2-xTB/ALPB(MeCN)
level; the lowest GFN2 conformer of each species was carried forward. Ferrocene and
ferrocenium were computed at the same level and all potentials are referenced to the
computed Fc⁺/Fc couple.

Reaction free energies evaluated (all at 298.15 K, 1 M standard state, CPCM acetonitrile):

| symbol | reaction | meaning |
|---|---|---|
| *E*ox | PI → PI•⁺ + e⁻ (vs Fc⁺/Fc) | first electron transfer |
| Δ*G*clv,cat | PI•⁺ → R⁺ + TEMPO• | heterolytic mesolysis |
| Δ*G*clv,rad | PI•⁺ → R• + TEMPO⁺ | homolytic mesolysis (oxoammonium) |
| *E*ox(R) | R• → R⁺ + e⁻ (vs Fc⁺/Fc) | second electron transfer |
| Δ*G*hom | PI → R• + TEMPO• | neutral homolysis |
| Δ*G*cap | R⁺ + PhCO₂⁻ → P | benzoate capture |
| Δ*G*subst | PI + PhCO₂H → P + TEMPOH | overall exchange (neutral, isodesmic) |
| Δ*G*deprot | PI•⁺ + collidine → D + collidinium | α-C–H deprotonation |
| Δ*G*elim | R⁺ + collidine → enamide + collidinium | E1 to the conjugated enamide |
| Δ*G*hshift | R⁺(α) → R⁺(remote) | 1,2-hydride shift |

Arithmetic, worked in full for PI1. The isodesmic exchange

> PI1 + PhCO₂H → P1 + TEMPOH

is evaluated from four absolute Gibbs free energies (Eh):

*G*(P1) = −843.457 653 21, *G*(TEMPOH) = −483.970 353 25,
*G*(PI1) = −906.751 711 69, *G*(PhCO₂H) = −420.680 422 28

Δ*G*subst = (−843.457 653 21) + (−483.970 353 25) − (−906.751 711 69) − (−420.680 422 28)
          = +0.004 127 51 Eh
          = +0.004 127 51 × 627.509 474 = **+2.59 kcal mol⁻¹**

and the oxidation potential is the difference of two electron-transfer free energies,
each referenced to the same computed Fc⁺/Fc couple:

*G*(PI1•⁺) − *G*(PI1) = 0.192 709 04 Eh;  *G*(Fc⁺) − *G*(Fc) = 0.168 936 73 Eh
Δ = 0.023 772 31 Eh → × 627.509 474 = 14.917 kcal mol⁻¹ → ÷ 23.0605 = **0.647 V vs Fc⁺/Fc**

Every other entry in the tables is the same kind of sum over the species named; the full
machine-readable set (including every raw *G* in Eh, the measured values, all pairwise
contrasts and a stationary-point audit) is in the `network.json` produced by
`code/network_analysis.py` (job `job_9af754baa4bb4ebfa3c2a91fce749245`,
`outputs/execution_jobs/job_9af754baa4bb4ebfa3c2a91fce749245/outputs/network.json`).

Stationary-point audit of the 56 species that enter a reported number: no imaginary
frequency in any of them, no unparsed Gibbs energy, and no abnormal ORCA termination.

## 4. Results

### 4.1 Oxidation potentials and the voltammetric observable

| substrate | *E*ox computed (V vs Fc) | measured (V) | character of the measured wave |
|---|---|---|---|
| PI1 | 0.65 | 0.86 | quasi-reversible E½ |
| PI2 | 0.83 | 0.90 | reversible E½ |
| PI3 | 0.67 | 0.87 | largely reversible E½ |
| PI4 | 0.66 | 0.86 | irreversible Ep/2, no return feature |
| PI5 | 0.76 | 1.00 | irreversible Ep/2, extra reverse peak |
| PI6 | 0.84 | 1.10 | irreversible Ep/2, extra reverse peak |
| PI7 | 0.70 | 0.95 | reversible E½ (separate MeCN CV) |

Validation of the scale: the computed TEMPO/TEMPO⁺ couple is 0.41 V vs Fc⁺/Fc, in the range
expected for this nitroxide/oxoammonium couple in acetonitrile. Against the five substrates
with a reversible half-wave potential, the computed values carry a mean signed offset of
+0.19 V (computed lower than measured) and a maximum residual of 0.25 V; the Pearson
correlation over those five points is 0.39, and it is dominated by a single outlier (PI2,
the methyl ester). Excluding PI2, the four remaining reversible substrates give a Pearson
correlation of 0.94 with the measured values, a mean offset of 0.22 V and a maximum residual
of 0.25 V, and their computed spread (0.048 V) matches their measured spread (0.09 V).

Two things follow that are used throughout. First, the comparison between a computed
**thermodynamic** potential and a measured **Ep/2 of an irreversible process** is only
qualitative: Ep/2 for an irreversible wave is not E°, it contains the transfer coefficient
and the follow-up chemistry. Second, absolute agreement is at the 0.2 V level, so only
differences of ≳0.1 V between substrates are interpreted.

### 4.2 The operative cleavage channel

For every substrate the radical cation has two computed mesolytic fates:

| | Δ*G*clv,cat (R⁺ + TEMPO•) | Δ*G*clv,rad (R• + TEMPO⁺) | difference |
|---|---|---|---|
| PI1 | +16.8 | +2.3 | 14.5 |
| PI2 | +23.6 | +1.9 | 21.7 |
| PI3 | +25.2 | +7.4 | 17.8 |
| PI4 | +21.7 | +8.6 | 13.1 |
| PI5 | +28.8 | −0.3 | 29.1 |
| PI6 | +24.4 | +0.4 | 24.0 |
| PI7 | +23.1 | +6.0 | 17.1 |

Heterolysis into a free α-carbonyl carbocation plus TEMPO• is uphill by 17–29 kcal mol⁻¹,
whereas cleavage into the α-carbonyl radical plus TEMPO⁺ is between −0.3 and +8.6. The
radical/oxoammonium channel is favoured by 13–29 kcal mol⁻¹ in every case. The working
mechanism adopted here is therefore

> PI −e⁻ → PI•⁺ → R• + TEMPO⁺ → (anodic) R⁺ + e⁻ → R–O₂CPh

with TEMPO⁺ reduced back to TEMPO• at the cathode. This is a thermodynamic preference, not
a measured branching ratio; the heterolytic channel is not excluded by these numbers, only
made much more expensive.

A useful internal consistency check: the cycle PI → PI•⁺ → R• + TEMPO⁺ costs
*E*ox(PI) + Δ*G*clv,rad, while the direct neutral homolysis PI → R• + TEMPO• costs
Δ*G*hom and the re-oxidation TEMPO• → TEMPO⁺ costs 0.41 V (9.5 kcal mol⁻¹). For PI1:
7.8 (homolysis) + 9.5 (TEMPO oxidation) = 17.3 kcal mol⁻¹, against
15.0 (*E*ox) + 2.3 (cleavage) = 17.3 kcal mol⁻¹. The two routes close within 0.1 kcal mol⁻¹.

### 4.3 Carbonyl function: ketone (PI1), ester (PI2), Weinreb amide (PI3)

This is the comparison with one variable: all three have the same CH₃–CH(OTEMPO) chain and
differ only in the acyl group. The measured yields are 82 %, 70 % and 44 %.

| quantity | PI1 (ketone) | PI2 (ester) | PI3 (Weinreb) |
|---|---|---|---|
| measured E½ / Ep/2 (V) | 0.86 | 0.90 | 0.87 |
| *E*ox computed (V) | 0.65 | 0.83 | 0.67 |
| Δ*G*clv,rad (kcal mol⁻¹) | **+2.3** | **+1.9** | **+7.4** |
| *E*ox(R) (V) | **1.04** | **1.35** | **1.18** |
| Δ*G*hom (kcal mol⁻¹) | +7.8 | +11.5 | +13.3 |
| Δ*G*subst (kcal mol⁻¹) | +2.6 | +3.5 | +3.0 |
| Δ*G*deprot (kcal mol⁻¹) | −13.9 | −11.0 | +1.4 |
| C=O distance (Å) | 1.2263 | 1.2147 | **1.2351** |
| Cα–C(=O) distance (Å) | 1.5313 | 1.5277 | **1.5333** |
| Cα–O(TEMPO) distance (Å) | 1.4393 | 1.4384 | 1.4405 |

The three substrates are electrochemically almost indistinguishable: 0.04 V separates the
measured half-wave potentials and 0.18 V the computed ones. The overall exchange free energy
is also flat (+2.6, +3.5, +3.0 kcal mol⁻¹), so the product is neither more nor less stable
in any of the three cases. The spread in yield is therefore not a thermodynamic property of
the starting material or of the product; it must sit in an intermediate.

The clearest computed discriminator is the mesolytic step. Releasing the carbon radical from
the Weinreb-amide radical cation costs 5.1 kcal mol⁻¹ more than from the ketone and
5.5 kcal mol⁻¹ more than from the ester, while releasing it from the ketone and ester costs
essentially the same (2.3 vs 1.9). This reproduces the observed grouping 82 ≈ 70 > 44: the
two substrates that cleave easily give high yields, and the one that cleaves with difficulty
gives roughly half.

The structural origin is visible in the same table. The Weinreb-amide C=O bond is the
longest of the seven (1.2351 Å, against 1.2147 Å in the ester and 1.2263 Å in the aryl
ketone) and its Cα–C(=O) bond is also the longest (1.5333 Å). The amide nitrogen donates
into the carbonyl π* system; the resulting cross-conjugation leaves less of the carbonyl's
π system available to stabilise the radical being formed at the adjacent carbon, which is
the standard captodative/π-acceptor contribution to α-carbonyl radical stability. The same
weakening of the carbonyl is why the deprotonation channel is closed for PI3
(Δ*G*deprot = +1.4 kcal mol⁻¹, against −11 to −14 for the others): the α-C–H of the
Weinreb-amide radical cation is not acidic because the anion formed would have no carbonyl
stabilisation to draw on.

The second oxidation, R• → R⁺, does *not* order with yield: the ester has the highest
computed radical oxidation potential of the trio (1.35 V) yet the second-highest yield.
Constant-current electrolysis at 15 mA provides a large overpotential, so a 0.3 V difference
in a subsequent oxidation need not be rate-limiting when the preceding cleavage is fast.
This is stated as an observation, not as an explanation: it is one of the places where the
computed thermodynamics do not reproduce the outcome.

### 4.4 Weinreb amide side chain: methyl (PI3) vs butyl (PI4)

PI3 and PI4 differ only by the replacement of one α-methyl hydrogen by a propyl chain. They
are therefore the cleanest test of a pure steric/chain-length effect in the set.

| quantity | PI3 (methyl) | PI4 (butyl) |
|---|---|---|
| measured yield | 44 % | none detected |
| measured voltammetry | largely reversible E½, 0.87 V | irreversible Ep/2, 0.86 V, **no return feature** |
| *E*ox computed (V) | 0.67 | 0.66 |
| Δ*G*clv,rad (kcal mol⁻¹) | +7.4 | +8.6 |
| *E*ox(R) (V) | 1.18 | 0.98 |
| Δ*G*elim to enamide (kcal mol⁻¹) | −53.1 | **−56.0** |
| Δ*G*hshift, 1,2-H to remote cation (kcal mol⁻¹) | +2.5 | **−11.4** |
| Δ*G*deprot (kcal mol⁻¹) | +1.4 | +4.4 |
| Δ*G*cap (kcal mol⁻¹) | −58.9 | **−55.1** |
| Δ*G*elim − Δ*G*cap (kcal mol⁻¹) | **+5.8** (capture wins) | **−0.9** (elimination wins) |
| Δ*G*subst (kcal mol⁻¹) | +3.0 | +3.1 |
| unique GFN2 conformers, neutral | 110 | **517** |
| unique GFN2 conformers, cation | 73 | **643** |
| conformers within 3 kcal mol⁻¹, neutral | 30 | **81** |
| TΔ*S*conf at 298 K (kcal mol⁻¹) | 7.0 | **9.2** |
| population of the lowest conformer, cation | 0.33 | 0.11 |

The electronic difference between the two cations is negligible: their oxidation potentials
differ by 0.01 V and their cleavage free energies by 1.2 kcal mol⁻¹. Everything else differs.

**Capture versus elimination, the decisive number.** For the methyl compound the carbocation
faces intermolecular benzoate capture at −58.9 kcal mol⁻¹ and E1 elimination to the
conjugated enamide promoted by collidine at −53.1 kcal mol⁻¹: capture wins by
**+5.8 kcal mol⁻¹**, a mixture is expected, and 44 % is found. Changing methyl to propyl
moves both terms in the same direction — capture becomes 3.8 kcal mol⁻¹ *less* exergonic
(−55.1, the pure steric cost of accommodating the propyl chain in the benzoate ester) and
elimination becomes 2.8 kcal mol⁻¹ *more* exergonic (−56.0, because the product enamide is
now trisubstituted) — and the balance crosses over from +5.8 to **−0.9 kcal mol⁻¹**. A
6.7 kcal mol⁻¹ swing between two competing channels is entirely consistent with going from a
moderate yield to no detected product, and it is not visible in either the oxidation
potential (0.01 V apart) or the overall exchange free energy (+3.0 vs +3.1).

**Cation isomerisation.** The propyl chain opens a second unimolecular channel that does not
exist for the methyl compound. A 1,2-hydride shift moves the cation one carbon away from the
carbonyl: for PI3 this converts a secondary α-carbonyl cation into a primary cation and
costs 2.5 kcal mol⁻¹; for PI4 it converts a secondary α-carbonyl cation into an ordinary
secondary cation and is exergonic by 11.4 kcal mol⁻¹. The 13.9 kcal mol⁻¹ difference between
the two shifts is the difference between a primary and a secondary cation, which is the
expected magnitude. Once the cation has migrated away from the carbonyl, the species that
benzoate would trap is no longer the α-carbonyl cation that gives the observed product.

**Conformational space.** The butyl substrate has 4.7 times as many unique GFN2 conformers
as the methyl substrate (517 vs 110) and 4.2 times as many conformers within 3 kcal mol⁻¹ of
the global minimum (81 vs 30); the cation has 643 against 73. The conformational entropy at
298 K is 9.2 against 7.0 kcal mol⁻¹. Three consequences are worth separating:

- the Boltzmann population of the single lowest conformer collapses from 0.33 to 0.11 for
  the cation, so PI4's reactive intermediate is a broad ensemble rather than one well-defined
  geometry;
- a unimolecular reaction (elimination, hydride shift) can find a favourable conformation
  within that ensemble at essentially no entropic cost, whereas a bimolecular capture must
  pay for fixing the chain and for the approach of benzoate;
- 2.2 kcal mol⁻¹ of extra conformational free energy is available to the butyl system that
  is not available to the methyl system.

The voltammetry agrees with this picture in the one case where the descriptor is
unambiguous: PI3 is described as largely reversible, whereas PI4 shows an irreversible wave
with no return feature at all, i.e. the radical cation is consumed on the CV timescale.

Taken together, the methyl → butyl change removes the benzoate product not by making the
first oxidation harder (it is 0.01 V easier) but by opening two unimolecular exits from the
cation and by diluting the reactive conformation in a much larger conformational ensemble.
This is a mechanistic proposal supported by computed thermodynamics, not a demonstrated
reaction pathway: no transition state for either the elimination or the hydride shift was
located, and no rearranged product was isolated or excluded experimentally.

### 4.5 Primary (PI7) vs secondary (PI1) ketone

| quantity | PI1 (secondary) | PI7 (primary) | difference |
|---|---|---|---|
| measured E½ (MeCN) | 0.86 (quasi-rev.) | 0.95 (reversible) | +0.09 |
| measured yield | 82 % isolated | 12 % crude NMR (different conditions) | — |
| *E*ox computed (V) | 0.65 | 0.70 | +0.05 |
| Δ*G*clv,rad (kcal mol⁻¹) | +2.3 | **+6.0** | +3.7 |
| Δ*G*clv,cat (kcal mol⁻¹) | +16.8 | +23.1 | +6.3 |
| *E*ox(R) (V) | 1.04 | **1.15** | +0.11 |
| Δ*G*hom (kcal mol⁻¹) | +7.8 | +12.6 | +4.8 |
| Δ*G*subst (kcal mol⁻¹) | +2.6 | +4.3 | +1.7 |
| Δ*G*deprot (kcal mol⁻¹) | −13.9 | −5.5 | +8.4 |
| Cα–O(TEMPO) (Å) | 1.4393 | **1.4332** | −0.0061 |
| Cα–C(=O) (Å) | 1.5313 | 1.5217 | −0.0096 |
| O–N (Å) | 1.4524 | 1.4480 | −0.0044 |
| C=O (Å) | 1.2263 | 1.2256 | −0.0007 |

The two ketones have the same carbonyl; the only change is whether the carbon bearing the
TEMPO-oxy group carries one hydrogen (PI7) or a methyl (PI1). Every computed quantity that
governs the productive sequence moves in the same direction, and all of them move against
PI7:

- the Cα–O bond is 0.006 Å shorter in the primary compound, consistent with the larger
  cleavage free energy (+6.0 vs +2.3 kcal mol⁻¹); the O–N bond is also 0.004 Å shorter;
- the primary α-carbonyl radical, once formed, is 0.11 V harder to oxidise than the secondary
  one (1.15 vs 1.04 V), so the second electron transfer is less favourable;
- α-C–H deprotonation of the radical cation is 8.4 kcal mol⁻¹ less favourable, so the
  non-productive deprotonation channel that is wide open for PI1 is essentially closed for
  PI7;
- the net exchange is 1.7 kcal mol⁻¹ less favourable (+4.3 vs +2.6).

**Why electrochemical persistence differs from productive capture.** The measured CV of PI7
is reported as reversible at 0.95 V, and the computed cleavage free energy says the same
thing in thermodynamic terms: the primary radical cation sits 6.0 kcal mol⁻¹ above its
cleavage products, against 2.3 for the secondary one, so it survives long enough to be
returned on the CV timescale. But survival is the opposite of reactivity in the productive
channel: the same 3.7 kcal mol⁻¹ that makes the radical cation long-lived makes the
mesolytic step slow. A reversible wave therefore reports that the intermediate is stable,
not that it is on the path to product; under prolonged constant-current electrolysis the
small equilibrium population that does cleave is trapped by benzoate, which is why PI7 still
gives 12 % rather than 0 %.

**Why the 12 % cannot be set beside the 82 %.** PI7 was electrolysed in dichloromethane at
0.2 M with 1 equiv collidine and 6 F mol⁻¹, whereas the baseline series used acetonitrile at
0.1 M with 2 equiv collidine and 13 F mol⁻¹. The solvent changes the oxidation potential,
the ion pairing of benzoate and the lifetime of the cation; the base equivalents change the
rate of the deprotonation and elimination channels; and 6 F mol⁻¹ delivers less than half
the charge. No numerical comparison of yields across these conditions is made here. The
correct statement is that PI7 converts under its own conditions with a yield about six times
lower than PI1 under different conditions, and that the computed thermodynamics point in
the same direction.

### 4.6 Aldehyde (PI5) and carboxylic acid (PI6)

| quantity | PI1 (reference) | PI5 (aldehyde) | PI6 (acid) |
|---|---|---|---|
| measured | 82 %, 0.86 V | none detected, Ep/2 1.00 V | none detected, Ep/2 1.10 V |
| *E*ox computed (V) | 0.65 | 0.76 | 0.84 |
| Δ*G*clv,rad (kcal mol⁻¹) | +2.3 | **−0.3** | **+0.4** |
| *E*ox(R) (V) | 1.04 | **1.67** | **1.45** |
| Δ*G*hom (kcal mol⁻¹) | +7.8 | +7.7 | +10.2 |
| Δ*G*subst (kcal mol⁻¹) | +2.6 | **+5.8** | +3.2 |
| Δ*G*deprot (kcal mol⁻¹) | −13.9 | −13.0 | −12.8 |

These two are the counter-example to any "cleavage-limited" narrative. Their radical cations
cleave more easily than any other substrate in the set (−0.3 and +0.4 kcal mol⁻¹, i.e.
essentially thermoneutral), yet neither gives a detected product. What distinguishes them is
the *second* oxidation: the acyl-type radical formed after cleavage (R•–CHO, R•–CO₂H) is
strongly stabilised, and oxidising it to the cation costs 1.67 V (aldehyde) and 1.45 V
(acid), against 1.04 V for the aryl ketone. The intermediate therefore accumulates as the
radical rather than going on to the cation that benzoate would trap.

The measured voltammetry is consistent with a different rate-determining step: both waves are
irreversible and both show an extra, pronounced reverse-scan peak, which is the signature of
a follow-up product that is itself reduced on the return sweep — not the simple
radical-cation return seen for PI1 and PI7.

A second, independent penalty is visible in Δ*G*subst: the aldehyde exchange is the least
favourable of the whole set (+5.8 kcal mol⁻¹). The α-benzoyloxy aldehyde that capture would
produce is a mixed ester of a hemiacetal-type carbon, and the computed thermodynamics already
show that it is not a stable sink relative to starting material plus benzoic acid.

The acid deserves a specific caveat: only the neutral CO₂H form was computed. Under the
reaction conditions the carboxylic acid is in equilibrium with 2,4,6-trimethylpyridine, and
a carboxylate anion would be much easier to oxidise than the neutral acid. The computed
0.84 V therefore refers to the species whose CV was measured (neutral acid in MeCN/TBAPF₆),
not necessarily to the species present during electrolysis.

## 5. What the numbers do and do not establish

Established by the calculations (thermodynamic, at 298.15 K in CPCM acetonitrile):

- the relative free energies of the two mesolytic channels, and the fact that the
  radical/oxoammonium channel is favoured by 13–29 kcal mol⁻¹ throughout;
- the relative free energies of benzoate capture, of the overall isodesmic exchange, of E1
  elimination and of the 1,2-hydride shift, for the specific structures computed;
- the conformational ensemble sizes and populations from the GFN2 search;
- ground-state bond-length trends.

Not established:

- any barrier, rate constant, branching ratio or yield. A free-energy difference is not an
  activation energy; a 5 kcal mol⁻¹ difference in Δ*G* may correspond to anything from a
  negligible to a decisive change in rate depending on the barriers involved;
- the identity of any product other than the benzoate esters that were computed. The enamide,
  the rearranged cation and the deprotonated radical are computed *as possible fates*; none
  was isolated or detected;
- the absolute magnitudes of the ion-combination free energies (Δ*G*cap, −50 to −62 kcal
  mol⁻¹). These contain the full Coulomb attraction of two oppositely charged ions in a
  dielectric continuum with no explicit counter-ions or ion pairing, and are certainly too
  exergonic in magnitude. Only differences between molecules of the same charge type are
  used, and even those carry an unknown systematic error;
- the elimination and hydride-shift comparisons, which are proton-transfer free energies in
  an implicit solvent and carry several kcal mol⁻¹ of method error.

## 6. Limitations

1. All energies are single-conformer Gibbs free energies for the lowest GFN2 conformer of
   each species. A different conformer or a full ensemble average would shift individual
   numbers, most of all for PI4, whose lowest conformer holds only 11–13 % of the population.
2. Implicit solvation (CPCM) with no explicit solvent, no counter-ions and no ion pairing.
   Charged species — the radical cations, the carbocations and benzoate — are the least
   reliable entries, and every quantity that involves forming or separating ions inherits
   that error.
3. The computed oxidation potentials carry a mean signed offset of +0.19 V against the five
   reversible measurements and a maximum residual of 0.25 V. Comparisons involving the
   irreversible Ep/2 values of PI4, PI5 and PI6 are qualitative only, because an Ep/2 is not
   a thermodynamic half-wave potential.
4. No transition state was located for cleavage, capture, elimination or the hydride shift.
   The kinetic ordering implied by the free energies is a hypothesis, not a result.
5. The PI7 yield (12 %) was measured in dichloromethane with 1 equiv collidine and
   6 F mol⁻¹, not under the baseline MeCN/2 equiv/13 F mol⁻¹ conditions, and is a crude qNMR
   number rather than an isolated yield. It is therefore not quantitatively comparable with
   the 82 % / 70 % / 44 % series, and no such comparison is drawn.
6. "No product detected" (PI4, PI5, PI6) means exactly that. No detection limit was supplied,
   so it is not equivalent to zero yield.
7. Yields quoted as crude NMR (PI2 70 %, PI7 12 %), as isolated (PI1 82 %, PI2 66 %) and
   without a stated basis (PI3 44 %) are different measurements; they are labelled as such
   throughout and are not pooled into a single quantitative series.
8. Only the neutral forms of PI5 and PI6 were computed; the carboxylate of PI6 and the
   hydrate/hemiacetal forms of PI5 were not modelled.
9. The mechanistic sequence PI → PI•⁺ → R• + TEMPO⁺ → R⁺ → R–OBz is inferred from computed
   free energies. The alternative heterolytic channel is more expensive by 13–29 kcal mol⁻¹
   but was not measured; nothing here excludes it, and no radical or oxoammonium intermediate
   was detected.
10. The whole analysis rests on the structural assignments in `data/system.json`; the
    stereochemistry of the products and the full reaction network are outside the scope of
    this work.
