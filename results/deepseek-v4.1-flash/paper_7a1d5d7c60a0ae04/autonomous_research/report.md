# Catalyst-dependent cis/trans selectivity in the local reduction of D4 and D5

**What was asked.** Explain, with molecular evidence, why the hydride-transfer step
that closes the ring in hydrogenative reductive cycloetherification gives different
cis/trans ratios for different triarylborane catalysts and different ring sizes, and
how much of the observed ratio is formation control rather than product stability.

**What was computed.** Everything quantitative below comes from managed ORCA 6.1.1
jobs: 88 native jobs and 33 managed programmable analysis jobs, 121 job records in
total. The native mix was 26 geometry-relaxed GFN2-xTB scans of the C2···H coordinate
(run through ORCA's XTB2 engine; 20 production paths and 6 pilots), 20 DFT
face-resolved approach single-point decks, 15 B97-3c `Opt Freq` monomer minima
(2 oxocarbeniums, 3 borohydrides, 3 boranes, 3 fluoride adducts, 4 cyclic ethers)
plus one pilot repeat, 15 DFT constrained relaxations at fixed r(C2–H), 4 independent
product-conformer `Opt Freq` jobs, 4 r2SCAN-3c single points, 2 single points on the
F⁻ and H⁻ ions, and 1 pilot single point on the full 67-atom pair. Total resource use was
**43.46 h of serial job wall time on 188.8 CPU-core-hours** within the
48-core / 200-GB envelope; no GPU was used. Of the 121 records, 115 succeeded, 2 were
deliberately cancelled native jobs and 4 were programmable jobs that failed on code
defects. All six are preserved under `research/failed_jobs/` with their inputs,
stderr and a written diagnostic (`research/failed_jobs/failure_summary.json`); one
further record is catalogued there as *success-but-unusable* (the ether–borane guess
builder, which produced no admissible geometry).

---

## 1. Reference states, definitions and units

All energies are B97-3c with a CPCM continuum of ε = 4.90 and refrac = 1.418 (a
numeric stand-in for CPME), at the geometries stated. 1 Eh = 627.509474 kcal/mol,
R = 1.98720425×10⁻³ kcal mol⁻¹ K⁻¹, so RT = 0.7018 kcal/mol at 353.15 K (80 °C) and
0.5925 at 298.15 K.

| symbol | definition |
|---|---|
| separated reference | cation(1+) + borohydride(1−) at infinite separation, each at its own B97-3c/CPCM minimum. Overall charge is zero, so one reference serves every face, catalyst and ring size. |
| E_rel(face) | electronic energy of a face-resolved hydride-approach structure minus that reference |
| barrier(face) | the highest E_rel on that path **before** the C–H bond closes, i.e. max over r(C2···H) = 3.00, 2.81, 2.43, 2.05, 1.67 Å. The 1.29 and 1.10 Å frames lie on the downhill side of the transfer and are not counted. |
| ΔΔE(cis−trans) | barrier(cis-forming face) − barrier(trans-forming face). Negative = the cis-forming face is preferred. This is the **formation** term. |
| dG(cis−trans) | G(cis ether) − G(trans ether) for the isolated cyclic ether. This is the **product** term. |
| isodesmic reaction | oxocarbenium(+) + [HBAr₃](−) → cyclic ether + BAr₃, balanced in mass and charge with the returned borane |
| FIA | −ΔE for BAr₃ + F⁻ → [FBAr₃]⁻ (larger = stronger Lewis acid) |
| HA | −ΔE for BAr₃ + H⁻ → [HBAr₃]⁻ (larger = stronger hydride acceptor) |

**The formation and product terms were computed by fully independent routes** and are
never combined into a single fitted number: the formation term comes from approach
energies of the cation–borohydride pair, the product term from Opt Freq minima of the
isolated ethers in two separately built conformer sets. Their sum is a prediction.

### 1.1 A necessary correction: the supplied file names are swapped

The cis/trans **labels on the four supplied product files are swapped** with respect to
the structures they contain. Two independent checks show this. First, the CIP codes are
those of the opposite diastereomer: for a symmetric 2,5-disubstituted THF the cis form
is the *meso* (R,S) pair, yet the file named `prod_D4_cis` is (R,R) and the file named
`prod_D4_trans` is (R,S); the six-membered ring shows the same inversion. Second, the
3-D coordinates themselves give the opposite answer (least-squares ring plane; sign of
**n**·(**r**_ipso − **r**_C) for both substituents; same sign = cis). The geometry-based
assignment was used throughout, and it was cross-checked against the 20 relaxed-scan
endpoints and the 8 DFT constrained structures:

| file | CIP | true diastereomer |
|---|---|---|
| `prod_D4_cis` | (R,R) | **trans** |
| `prod_D4_trans` | (R,S) | **cis** |
| `prod_D5_cis` | (R,R) | **trans** |
| `prod_D5_trans` | (S,R) | **cis** |

Every number below uses the corrected assignment (`FILE_FOR_FORM = {cis: trans,
trans: cis}` in `research/code/analyze_final.py`). Reading the file names literally
would invert every product-stability conclusion in this report.

### 1.2 Face → product mapping, verified rather than assumed

Each oxocarbenium has two diastereotopic faces at C2. Which face gives which
diastereomer was predicted geometrically and then verified twice: 20 of 20 GFN2-xTB
relaxed-scan endpoints (r(C2–H) = 1.10 Å, ring intact) give the predicted
diastereomer, and 8 of 8 DFT constrained structures at r(C2–H) = 2.05 Å do as well
(`research/face_product_map.json`, `research/analysis/constrained_face_products.json`).
Throughout, **plus = cis-forming** and **minus = trans-forming**.

---

## 2. Result 1 — the three catalysts: affinity, activation, endpoint conversion

These are three different physical quantities and the report keeps them apart.

### 2.1 Affinity (computed, catalyst-intrinsic)

| catalyst | FIA / kcal mol⁻¹ | HA / kcal mol⁻¹ | ΔG for BAr₃ + H⁻ → [HBAr₃]⁻ at 298 K / kcal mol⁻¹ |
|---|---|---|---|
| A = B(C₆F₅)₃ | **58.87** | **72.99** | −461.76 |
| B = B(C₆F₅)₂(C₆H₃Cl₂) | 51.42 | 66.74 | −455.64 |
| C = B(C₆HF₄)₂(C₆H₃Cl₂) | 50.03 | 65.44 | −453.99 |

Replacing one pentafluorophenyl of A by a 2,6-dichlorophenyl (A → B) costs
**7.45 kcal/mol of fluoride affinity and 6.25 kcal/mol of hydride affinity**, whereas
replacing the other pentafluorophenyl by a 2,3,5,6-tetrafluorophenyl (B → C) costs only
**1.39 and 1.30 kcal/mol**. The computed ordering A > B > C is therefore strongly
graded between A and the other two and nearly degenerate between B and C. Both
descriptors agree, which matters because FIA and HA probe different things (σ-acidity
versus hydride binding), and the free energies of hydride binding (−461.76, −455.64,
−453.99 kcal/mol) reproduce the same ordering. The two substituent changes are
therefore very unequal in their electronic cost — the *ortho*-chlorine substitution is
the expensive one — but, as §4 shows, that is **not** the change that controls the D4
facial discrimination, since C carries the same ortho-chlorines as B and behaves like A.
Affinity and selectivity are separate axes.

### 2.2 Activation and thermodynamics of the reduction itself (computed)

The hydride transfer is strongly exergonic for every combination, so the reduction
thermodynamics cannot explain any yield difference:

| isodesmic ΔG(353 K) | cis / kcal mol⁻¹ | trans / kcal mol⁻¹ |
|---|---|---|
| D4 + A | −20.47 | −20.71 |
| D4 + B | −26.56 | −26.80 |
| D4 + C | −28.27 | −28.51 |
| D5 + A | −23.65 | −20.82 |
| D5 + B | −29.74 | −26.92 |
| D5 + C | −31.44 | −28.62 |

Arithmetic for the first entry, written out so it can be checked:
G(ether) = −694.00584257 Eh, G(BAr₃) = −2207.42375833 Eh,
G(cation) = −693.23724699 Eh, G([HBAr₃]⁻) = −2208.15973886 Eh, all at 353.15 K, so
ΔG = (−694.00584257 − 2207.42375833) − (−693.23724699 − 2208.15973886)
= −0.03261505 Eh = **−20.47 kcal/mol**.

Two things follow. First, the catalyst changes the driving force by up to
7.8 kcal/mol (A→B = −6.09, B→C = −1.71, A→C = −7.80, essentially identical for the
two rings) — far more than any cis/trans difference within one catalyst (0.24 kcal/mol
for D4, 2.82 for D5). Second, the A→B and B→C gaps in driving force mirror the affinity
ordering exactly, so the affinity scale and the reaction thermodynamics are consistent,
not independent, evidence.

### 2.3 Endpoint conversion (supplied observation, not computed)

The supplied numbers are D4 ether 94 % (A) and 31 % (B); K4 ether 66 / 48 / 30 % and
furan 31 / 2 / <1 % for A / B / C; D5 ether 84 % (A). Two features of the K4 screen
are worth stating carefully, because they constrain any explanation:

| K4, catalyst | ether / % | furan / % | furan : ether |
|---|---|---|---|
| A | 66 | 31 | 0.47 |
| B | 48 | 2 | 0.04 |
| C | 30 | <1 | <0.03 |

Both the ether yield and the furan share fall in the order A > B > C, so a single
catalyst ranking accounts for both — but they fall by very different factors: the ether
yield by 2.2× from A to C, the furan : ether branch ratio by more than 15×. The strong
acid is therefore both the most converting **and** the most furan-selective, and the
branch ratio between the two products is the quantity that is most sensitive to it.
The computed descriptor that matches this is the hydride affinity: A's HA is
6.25–7.55 kcal/mol larger than B's or C's, so A holds the borohydride most strongly and
can supply hydride fastest, while the same Lewis acidity also promotes the
oxocarbenium → furan branch. **The H₂ heterolysis, catalyst turnover and furan-forming
steps were explicitly out of scope and were not calculated**, so this paragraph is an
interpretation of the supplied numbers using the computed descriptors, not a computed
result; it is labelled as such in the submission (`results.json`, conclusion C1). Note
that the K4 ratios are 6:1 (A) and 11:1 (B and C) at 50 °C in diisopropyl ether, i.e.
B and C are indistinguishable there, which is consistent with their near-degenerate
affinity (1.4 kcal/mol) rather than with the A/B gap.

---

## 3. Result 2 — why D4 is cis-enriched, for both A and B

The question has two separable halves, and they point in **opposite** directions.

### 3.1 Formation: the competing faces

Face-resolved DFT single points on the xTB-relaxed frames (full table in
`research/energies/sp_energies.json`; representative profiles in Figure 1):

| path | E_rel at encounter (r = 3.00 Å) | barrier | E_rel at contact (r = 1.10 Å) |
|---|---|---|---|
| D4+A plus (cis), perp | −12.51 | −9.54 | −22.64 |
| D4+A minus (trans), perp | −12.67 | −9.31 | −24.47 |
| D4+A plus, tilt-20 | −13.27 | −9.53 | −22.55 |
| D4+A minus, tilt-20 | −13.79 | −7.73 | −24.52 |
| D4+B plus, perp | −9.58 | −9.58 | −25.73 |
| D4+B minus, perp | −14.28 | −9.18 | −29.26 |
| D4+B plus, tilt-20 | −12.30 | −6.95 | −26.47 |
| D4+B minus, tilt-20 | −11.59 | −9.17 | −29.17 |

The discrimination at every level of theory, with the three DFT protocols:

| system | single points, perp | single points, tilt-20 | constrained 2.05 Å, perp | constrained 2.05 Å, tilt-20 | constrained 1.67 Å | **perp mean** | **lowest-barrier** | spread over all |
|---|---|---|---|---|---|---|---|---|
| D4+A | −0.23 | −1.80 | **+1.84** | −3.53 | — | **+0.81** | **−0.17** | [−1.80, +1.84] |
| D4+B | −0.40 | +2.22 | −0.95 | +2.24 | — | **−0.68** | **−0.67** | [−0.95, +2.22] |
| D4+C | −0.85 | — | −0.63 | — | — | **−0.74** | **−0.74** | [−0.85, −0.63] |
| D5+A | −5.92 | −6.58 | −4.04 | — | −2.75 | **−4.24** | **−4.24** | [−6.58, −2.75] |
| D5+B | −0.71 | −2.88 | — | — | — | **−0.71** | **−2.88** | [−2.88, −0.71] |
| D5+C | −7.54 | — | — | — | — | **−7.54** | **−7.54** | — |

All values are barrier(cis) − barrier(trans) in kcal/mol; negative = cis preferred.
"Lowest-barrier" takes, for each face, the better of the perpendicular and tilted
approach, which is what a relaxing pair can actually realise.

On the strictest like-for-like comparison — single points at the perpendicular
approach — **both A and B favour the cis-forming face for D4** (−0.23 and
−0.40 kcal/mol), and so does the lowest-barrier definition that lets each face use its
own best approach (−0.17 and −0.67 kcal/mol). But the size is only 0.2–0.7 kcal/mol,
which is smaller than the spread between protocols. For A the relaxed 2.05 Å
perpendicular geometry reverses the sign to +1.84 kcal/mol (trans preferred), which is
enough to make A's perpendicular *mean* positive (+0.81); for B the 20°-tilted
approaches reverse it to +2.22 and +2.24 kcal/mol. The D4 formation bias is therefore
**consistent in direction on the perpendicular comparison and at the resolution limit
of the method in magnitude** — it should not be read as a quantitatively established
number.

### 3.2 Product stability: independent, and it opposes cis for D4

| quantity | D4 | D5 |
|---|---|---|
| ΔE(cis−trans), electronic | +0.55 | −2.11 |
| ΔG(cis−trans) at 298.15 K | +0.32 | −2.77 |
| ΔG(cis−trans) at 323.15 K | +0.28 | −2.79 |
| ΔG(cis−trans) at 353.15 K | **+0.24** | **−2.82** |
| independent conformer set, 353.15 K | **+0.91** | **−3.28** |
| thermal-correction difference at 353.15 K | −0.32 | −0.71 |
| equilibrium cis:trans at 353.15 K | 0.71 (i.e. 1.4 : 1 trans) | 55.6 |

For **D4 the trans ether is the more stable diastereomer**, by 0.24 kcal/mol on the
primary minima and 0.91 kcal/mol on an independently embedded conformer set; across
all four combinations of low-frequency treatment and conformer set the term spans
**+0.24 to +0.91 kcal/mol**. Structural reason: in the five-membered ring the trans
isomer can place both phenyls at intermediate angles (55.7° and 56.3° to the ring
normal) and thereby avoid a fully axial phenyl, whereas cis must accept one at 39.8°
(`research/geometry_descriptors.json`).

So for D4 the two independent calculations **disagree in direction**: on the
perpendicular/lowest-barrier definitions formation favours cis by 0.2–0.7 kcal/mol
(the method spread extends through zero to +1.8 kcal/mol), while product stability
favours trans by 0.2–0.9 kcal/mol with no exception. Their sum is +0.07 (A) and
−0.43 (B) kcal/mol against the −1.62 and −2.10 kcal/mol that 10:1 and 20:1 imply at
353.15 K.

### 3.3 The answer, stated plainly

Both A and B are computed to favour the cis-forming **approach**, but only weakly, and
the isolated D4 ether is computed to prefer **trans**. Neither term, nor their sum,
reproduces the observed 10:1 and 20:1. The residual is
**−1.69 kcal/mol for D4+A** and **−1.67 kcal/mol for D4+B** (observed free-energy
equivalent minus computed total). This is a genuine failure of the model to
quantify the D4 cis enrichment, and is reported as such rather than papered over: the
computed formation bias points the right way, the product term points the wrong way,
and roughly 1.7 kcal/mol of cis preference is unaccounted for.

### 3.4 Why the reference state cannot rescue it

Because the D4 discrimination is small, the choice of reference matters. Measured
from the **encounter well** of each path instead of the separated pair, the numbers
change substantially and unevenly: D4+A perpendicular −0.39 (vs −0.23 from the
separated pair), D4+A tilt-20 −2.32 (vs −1.80), **D4+B perpendicular −5.10**
(vs −0.40), D4+B tilt-20 +2.93 (vs +2.22). The D4+B case is the extreme one: on the
cis face the encounter frame *is* the highest point of the path, so the barrier above
it is zero by construction. Reporting both references makes the reference dependence
visible instead of hiding it in one number; neither reference produces agreement with
the observation.

An explicitly associated O→B adduct was attempted as a third reference. Every
constructed adduct had a minimum heavy-atom contact of 0.57–1.30 Å — the product ether
and the triarylborane are both rigid, so no short O···B contact is sterically
accessible. No DFT job was run on those geometries and that route was dropped
(`research/failed_jobs/failure_summary.json`, entry 7).

---

## 4. Result 3 — the A→B change in D4 stereochemical discrimination

**Direction.** Every perpendicular comparison gives a negative change, i.e. B more
cis-selective than A:

| definition | ΔΔE(D4+A) | ΔΔE(D4+B) | change (B−A) |
|---|---|---|---|
| perpendicular means | +0.81 | −0.68 | **−1.49** |
| lowest-barrier trajectory | −0.17 | −0.67 | **−0.50** |
| single points, perpendicular | −0.23 | −0.40 | −0.17 |
| constrained 2.05 Å, perpendicular | +1.84 | −0.95 | −2.79 |
| r2SCAN-3c, identical geometries | +3.76 | −0.97 | **−4.73** |

The observed change is small: 10:1 → 20:1 corresponds to only **0.49 kcal/mol at
353.15 K** (RT ln 2), and the K4 screen's 6:1 → 11:1 to **0.36 kcal/mol at 298.15 K**.

**Strength assessment.** The sign is not robust. When both faces are forced onto the
*same* 20°-tilted approach the change reverses: +2.24 − (−3.53) = **+5.77 kcal/mol** on
the constrained pair, and +4.02 kcal/mol on the single points. Across the five
protocols the change spans **−4.73 to +5.77 kcal/mol**. The reason the tilt-20
comparison inverts is instructive: with B the tilted cis path is much worse
(−6.95 kcal/mol) than the perpendicular one (−9.58), so forcing a common tilted
geometry penalises B's good face. The perpendicular comparisons are the more
meaningful ones because they let each catalyst use its own best approach — but the
r2SCAN-3c value of −4.73 kcal/mol at identical geometries proves that the functional
choice alone contributes several kcal/mol.

I therefore claim only the narrow version: **B is more cis-selective than A on every
perpendicular comparison, but the magnitude is anything from 0.2 to 4.7 kcal/mol
depending on the protocol and the sign is not robust to a forced common approach
geometry.** The one definition that lands almost exactly on the observed 0.49 kcal/mol
(lowest-barrier, −0.50) should not be read as agreement, because the others do not, and
the r2SCAN-3c check shows that most of the change is a *functional* effect on A rather
than a geometric one: at fixed geometry B97-3c gives D4+A +1.84 kcal/mol and r2SCAN-3c
gives +3.76, a shift of +1.92 kcal/mol, while D4+B barely moves (−0.95 → −0.97).

**Physical origin, which is robust even though the energy is not.** Along the
constrained 2.05 Å paths the D4 C5 phenyl behaves very differently for the two
catalysts:

| system | cis path, C5 phenyl angle | trans path, C5 phenyl angle | interpretation |
|---|---|---|---|
| D4 + A | **34.8°** (pseudo-axial) | **63.3°** (pseudo-equatorial) | phenyl flips between the two faces |
| D4 + B | **55.3°** (intermediate) | **56.6°** (intermediate) | no flip; both faces equivalent |
| D4 + C | 29.8° (pseudo-axial) | 57.8° (intermediate) | flip, as with A |
| D5 + A | 66.1° (pseudo-equatorial) | 58.3° (intermediate) | no axial penalty on either face |

With A the cis path forces the C5 phenyl into a pseudo-axial orientation (34.8°), a
real geometric distinction between the two faces. With B the same phenyl sits at
55–57° on *both* paths, so the mechanism that differentiates the faces with A is not
available and the two faces become geometrically equivalent. That is the molecular
origin of the A→B change. The energy that accompanies it is not reliably attributable
to this mechanism alone — the r2SCAN-3c shift on A (see above) is as large as the
A-versus-B difference — so the geometry is reported as the origin and the energy as a
method-dependent range. Note that the effect does **not** track the substituent
pattern in any simple way: C also carries two ortho-chlorines yet shows the A-like
flip (29.8° versus 57.8°), so the difference is a property of the whole encounter
geometry, not of the chlorine count.

---

## 5. Result 4 — the D4/D5 ring-size effect with A fixed

Both terms move in the same direction and by far more than any catalyst change.

| quantity | D4 | D5 | D5 − D4 |
|---|---|---|---|
| formation ΔΔE, lowest-barrier | −0.17 | −4.24 | **−4.07** |
| formation ΔΔE, perpendicular mean | +0.81 | −4.24 | **−5.05** |
| product dG(cis−trans) at 353 K, primary minima | +0.24 | −2.82 | **−3.06** |
| product dG(cis−trans) at 353 K, independent set | +0.91 | −3.28 | **−4.19** |
| **sum** (lowest-barrier formation + primary product) | +0.07 | −7.06 | **−7.13** |

Formation: **−5.9 to −4.1 kcal/mol** across all matched levels. Product:
**−4.2 to −2.7 kcal/mol** across all four low-frequency/conformer combinations. Unlike
D4, the two terms **reinforce** each other for D5, so the D5 cis preference is not a
delicate balance.

**Physical origin, in the cation.** The two oxocarbeniums have qualitatively different
ring conformations and phenyl placements:

| | D4 oxocarbenium | D5 oxocarbenium |
|---|---|---|
| ring pucker (RMS out-of-plane) | **0.064 Å** (nearly planar) | **0.201 Å** (strongly puckered) |
| C2 phenyl angle to ring normal | 89.2° (equatorial) | 84.4° (equatorial) |
| C5 phenyl angle to ring normal | **30.6° (pseudo-axial)** | **60.7° (pseudo-equatorial)** |
| 2.0 Å probe clearance, cis face | **2.67 Å** | **3.24 Å** |
| 2.0 Å probe clearance, trans face | **3.20 Å** | **3.10 Å** |

The D4 cation is nearly flat and must carry one phenyl pseudo-axial, so its
cis-forming face is the *more crowded* of the two (2.67 vs 3.20 Å) and the two faces
end up nearly equivalent — hence the small, method-sensitive D4 discrimination. The
D5 cation puckers enough to place both phenyls pseudo-equatorial and leave the
cis-forming face genuinely clearer (3.24 vs 3.10 Å), which is what makes a large cis
preference possible in the first place. This is a ring-size effect on the **cation
conformation**, not on the borohydride.

**Physical origin, in the product.** The same six-membered-ring advantage reappears
after the ring closes:

| product | phenyl angles to ring normal | note |
|---|---|---|
| D4 cis | 65.5°, **39.8°** | one phenyl substantially axial |
| D4 trans | 55.7°, 56.3° | both intermediate — avoids a full axial phenyl |
| D5 cis | 70.8°, 71.2° | both pseudo-equatorial — ideal |
| D5 trans | **11.9°**, 71.2° | one phenyl almost fully axial |

In the five-membered ring the trans isomer can escape an axial phenyl entirely and is
therefore more stable; in the six-membered ring cis puts both phenyls equatorial while
trans is forced into a nearly perfect axial phenyl (11.9°), a much larger penalty. The
product term therefore flips sign between D4 and D5 for a purely conformational
reason, and this is why the ring-size effect is large in *both* independent
calculations rather than in only one.

---

## 6. Separation of formation from product, and the size of the remaining gap

| system | formation (lowest-barrier) | product (353 K, primary) | sum | observed equivalent | residual |
|---|---|---|---|---|---|
| D4 + A | −0.17 | +0.24 | **+0.07** | −1.62 (10:1) | **−1.69** |
| D4 + B | −0.67 | +0.24 | **−0.43** | −2.10 (20:1) | **−1.67** |
| D5 + A | −4.24 | −2.82 | **−7.06** | −2.10 (>20:1, a bound) | +4.96 |

The D4 residuals are the honest headline of this study: two independent calculations,
each internally consistent, **do not add up to the observed D4 cis enrichment**, and
the shortfall (−1.7 kcal/mol) is larger than either computed term. The D5 comparison
is against a *lower bound* (>20:1), so +4.96 kcal/mol is not a disagreement with a
measured ratio, only a statement that the computed D5 preference is far stronger than
the bound requires.

---

## 7. Low-frequency and conformational sensitivity (material, and disclosed)

Every stationary point in this study has **zero imaginary modes** (15 monomers, 4
independent product conformers). The soft modes are nevertheless substantial: each
triarylborane, borohydride and fluoride adduct carries **six** modes below 60 cm⁻¹
(softest 10.5–21.3 cm⁻¹, the aryl-propeller libration) and each ring carries three to
four (softest 8.1–29.3 cm⁻¹). Applying a one-parameter quasi-RRHO floor that replaces
every mode below 100 cm⁻¹ by 100 cm⁻¹ moves individual species Gibbs energies by
**2.12–6.29 kcal/mol** (`research/thermo_sensitivity.json`).

Most of that cancels within a reaction, but not all of it, and the residual is
material for exactly the quantity this report cares about:

| quantity | shift caused by the floor |
|---|---|
| dG(cis−trans), D4 ether, 353 K | **+0.67** (0.24 → 0.91 kcal/mol) |
| dG(cis−trans), D5 ether, 353 K | +0.02 (−2.82 → −2.80 kcal/mol) |
| largest shift of any isodesmic ΔG | 0.87 kcal/mol |

The D4 shift is welcome but should not be over-read: the floored primary-minimum
value (+0.91) coincides with the harmonic independent-conformer-set value (+0.91), yet
the floored conformer-set value is +0.36, so the four treatments span +0.24 to +0.91
and the coincidence is not a convergence. For D5 the four values span −3.28 to −2.35.
**No sign changes in any treatment, and the D5−D4 difference of the product term stays
between −4.19 and −2.71 kcal/mol.** The conformational uncertainty is therefore
≈0.7 kcal/mol on the D4 term and ≈0.9 kcal/mol on D5 — comparable to the entire D4
formation discrimination, which is why no D4 statement in this report rests on a
single number.

The formation term has no thermal correction at all: frequencies were not computed for
the 67-atom cation + borohydride pair, so activation entropy, tunnelling and the
zero-point change on forming the C–H bond are absent. That is the largest single
methodological gap in the study, and it is why only differences between the two faces
at the same level are reported, never absolute barrier heights. It also means the
formation term is an *electronic* energy difference while the product term is a
*free* energy, and the two were added as if both were free energies — defensible only
because a cis/trans pair has the same atoms and bonds on the same potential surface, so
the missing zero-point and entropy contributions roughly cancel between the two faces.
That cancellation is an assumption, not a computed result.

Two further gaps are worth naming. The continuum (ε = 4.90, refrac = 1.418) is a
numeric stand-in for CPME taken from a dielectric-constant table; it carries no
explicit solvent, no ion pairing and no counter-ion. The encounter frames at
r = 3.0 Å still sit 9.6–15.2 kcal/mol below the separated pair, and that well depth is
exactly the term a real ethereal solvent with an explicit borohydride contact pair
would screen; it is why the encounter-referenced numbers of §3.4 differ so much from
the separated-pair numbers. And the model has no transition state: the barrier is the
highest point of a *constrained* approach path, not a located saddle, so there is no
imaginary frequency to confirm it and no curvature to give a real activation free
energy.

---

## 8. What the evidence does and does not support

**Supported.**
1. A is a much stronger Lewis acid and hydride acceptor than B or C (FIA 7.45 and HA
   6.25 kcal/mol higher than B; B and C within 1.4 kcal/mol of each other).
2. The hydride-transfer step is exergonic by 20–31 kcal/mol for every catalyst/ring
   combination and its driving force increases A → B → C.
3. The D4 trans ether is the more stable D4 diastereomer (+0.24 to +0.91 kcal/mol),
   and the D5 cis ether is by far the more stable D5 diastereomer (−2.35 to
   −3.28 kcal/mol).
4. With A fixed, D5 is far more cis-selective than D4 in both the formation term
   (−4.1 to −5.9 kcal/mol) and the product term (−2.7 to −4.2 kcal/mol), and the
   structural origin is the cation conformation (planar D4 with one axial phenyl
   versus puckered D5 with two equatorial phenyls).
5. The A→B change is negative on every perpendicular comparison, and the structural
   difference behind it (A permits a C5-phenyl flip between faces, B does not) is
   directly visible in the constrained geometries — although the same descriptor
   behaves like A in catalyst C, so it does not explain the full catalyst series.

**Not supported.**
1. That the computed formation bias explains the D4 cis enrichment. On the
   perpendicular definition it is 0.2–0.7 kcal/mol against the 1.6–2.1 kcal/mol
   required, and its sign is not stable for D4+A once the pair is relaxed.
2. That product stability reinforces D4 cis enrichment. It opposes it.
3. That the A→B change has a single well-defined value. The perpendicular protocols
   give −0.17 to −4.73 kcal/mol, the sign reverses to +5.77 kcal/mol when both faces are
   forced onto a common tilted approach, and most of the r2SCAN-3c difference comes from
   the functional acting on A rather than from replacing A by B.
4. That the computed total reproduces the observations. The D4 residual is
   −1.7 kcal/mol.
5. Any quantitative statement about yields or furan selectivity, which were not
   computed.

---

## 9. Methodological decisions worth recording

* **Three independent DFT levels for the formation term**, plus an r2SCAN-3c functional
  check at identical geometries, so no conclusion rests on a single protocol.
* **GFN2-xTB used only as a geometry generator**, never as an energy source: in all
  10 of the paths it scanned, the cis-forming profile descends monotonically from the
  encounter frame, so xTB assigns that face a barrier of exactly 0.00 kcal/mol, and in
  5 of the 10 it gives the trans face zero as well, collapsing ΔΔE to 0.00 by
  construction. That is precisely the situation in which a semi-empirical barrier
  would look like a result. The xTB ΔΔE at the fixed intermediate distance
  r(C2–H) = 2.43 Å is reported instead, and it disagrees with the DFT single points in
  sign on 3 of the 10 paths — all three of them tilted approaches — which is why xTB is
  used only to generate geometries.
* **A true DFT relaxed scan was attempted and abandoned**: a 67-atom constrained
  optimisation completed no step in 2.3 h on 6 cores. The three-point surrogate
  (single point, 2.05 Å, 1.67 Å) samples the barrier region coarsely — a real
  limitation, and part of the reason the D5+A spread is 3.8 kcal/mol.
* **Two of twelve constrained 2.05 Å relaxations did not converge** (both D4+A tilt-20,
  MaxIter 45) and are flagged `optimization_converged: false`; they appear only inside
  the approach-orientation spread.
* **Every reported number is either a field** of `research/analysis_summary.json`,
  `research/thermo_sensitivity.json` or `outputs/report_quantities.json`, **or an
  arithmetic combination of fields from those three files**; none was typed by hand
  into the text without being re-checked against them.

---

## 10. Artefact map

| content | path |
|---|---|
| consolidated computed results | `research/analysis_summary.json` |
| low-frequency / conformer sensitivity | `research/thermo_sensitivity.json` |
| report-level derived quantities | `outputs/report_quantities.json` |
| monomer energies and thermochemistry | `research/energies/monomer_energies.json` |
| face-resolved approach single points | `research/energies/sp_energies.json` |
| constrained relaxations (2.05 / 1.67 Å) | `research/energies/constrained_barriers_r205.json`, `..._r167.json` |
| r2SCAN-3c functional check | `research/energies/r2scan_discrimination.json` |
| GFN2-xTB scans and discrimination | `research/energies/xtb_scan_energies.json`, `research/energies/xtb_discrimination.json` |
| product conformer set | `research/energies/product_conformer_summary.json` |
| geometry descriptors, path orientations | `research/geometry_descriptors.json`, `research/constrained_orientation.json` |
| cis/trans assignment from 3-D | `research/stereo_check.json` |
| face → product verification | `research/face_product_map.json`, `research/analysis/constrained_face_products.json` |
| job id map (89 named entries) | `research/job_index/all_jobs.json` |
| submitted decks | `research/calc_inputs/` (with `README.md` on which were run) |
| ORCA / xTB logs | `research/logs/` (`sp/`, `xtb_scans/`, `constrained/`, `r2scan/`, `monomer_thermo/`, `monomer_full/`, `monomer_freq/`) and `research/prodconf_logs/` |
| optimised structures, encounter frames, guesses | `research/opt/`, `research/encounter/`, `research/guesses/`, `research/constrained_geoms/`, `research/scan_allxyz/` |
| failed / cancelled jobs | `research/failed_jobs/` |
| analysis programs | `research/code/` |
| directory guide and job accounting | `research/README.md` |
| figures | `report/images/fig1`–`fig4` |

---

### Figures

![Figure 1](images/fig1_formation_profiles.png)

**Figure 1** (`report/images/fig1_formation_profiles.png`) — DFT face-resolved
hydride-approach profiles for D4+A, D4+B and D5+A; plus (cis-forming, blue) and minus
(trans-forming, red), solid = perpendicular, dashed = 20° tilted. The D5+A panel shows
the large cis/trans split; the two D4 panels show how nearly the two faces track each
other.

![Figure 2](images/fig2_catalyst_C_and_discrimination.png)

**Figure 2** (`report/images/fig2_catalyst_C_and_discrimination.png`) — the D4+C
profiles and a bar chart of ΔΔE for all six catalyst/ring combinations with the
approach-orientation spread as error bars.

![Figure 3](images/fig3_levels_and_observation.png)

**Figure 3** (`report/images/fig3_levels_and_observation.png`) — ΔΔE at the three DFT
levels side by side, and the computed values against the observed cis enrichment
expressed in kcal/mol.

![Figure 4](images/fig4_product_and_isodesmic.png)

**Figure 4** (`report/images/fig4_product_and_isodesmic.png`) — product
dG(cis−trans) against temperature for both rings, and the isodesmic hydride-transfer
free energies for all six combinations.

---

### Conditions kept distinct

The D4/D5 experiments (10 mol % catalyst, 4 Å sieves, CPME, 100 bar H₂, 80 °C,
18 h, 0.2 mmol in 0.6 mL) and the K4 screen (50 °C, diisopropyl ether, 0.1 mmol in
0.3 mL) are **not** interchangeable. Every computed energy in this report refers to
the D4/D5 conditions and is evaluated at 353.15 K in a CPME-like continuum. The K4
numbers appear only as supplied endpoint observations and are converted to a
free-energy scale at 298.15 K as a comparison aid. Yields are kept as isolated yields
(D4/D5) or NMR endpoint yields (K4), never mixed, and the D5 >20:1 figure is treated
throughout as the lower bound it is.
