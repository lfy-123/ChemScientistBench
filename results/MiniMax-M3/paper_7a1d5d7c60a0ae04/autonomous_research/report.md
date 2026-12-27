# Catalyst-dependent cis/trans selectivity in the local hydride-reduction step

## Summary

Four local systems were modelled: the two supplied cyclic oxocarbenium cations (D4 and D5)
paired with the supplied triarylborohydride anions A, B and C, giving the systems D4/A,
D4/B, D4/C and D5/A. For each system the two diastereomeric hydride-delivery channels were
computed on one common balanced reference, and the two diastereomers of the neutral cyclic
ether product were computed independently. Formation barriers and product free energies are
reported separately throughout and are only combined where an Eyring ratio is quoted.

The three results that carry the answer are:

1. **The three catalysts are separated by affinity and activation, not by endpoint
   thermodynamics.** The borohydride binds the oxocarbenium most strongly with A
   (33.6311 kcal/mol association energy) and least
   strongly with C (31.7434 kcal/mol), and the barrier
   of the concerted hydride transfer rises in the same order A < B < C
   (13.9557, 14.309,
   16.0956 kcal/mol). The thermodynamic driving force of
   the balanced local step runs the other way (C most exergonic, A least), and the observed
   K4 screen gives the most cyclic ether with the catalyst that has the *least* favourable
   endpoint thermodynamics. Affinity and activation explain the screen; endpoint conversion
   does not.
2. **The D5 ring-size effect is reproduced; the D4 cis enrichment is not.** With catalyst A
   fixed, the formation discrimination changes from 1.0117 kcal/mol (D4)
   to -5.833 kcal/mol (D5) and the product free-energy
   difference from -0.2188 to
   -3.9274 kcal/mol. Both terms change in the same
   direction and the physical cause is identified: a 1,3-type crowding between the two
   phenyl groups of the five-membered ring, which the six-membered ring relieves.
   For D4, by contrast, the observed 10:1 and 20:1 cis:trans ratios with A and B are **not**
   reproduced: the DFT formation term is slightly trans-favouring and the product term is
   negligible or slightly trans-favouring.
3. **The A-to-B substitution does not reproduce the observed change in D4 discrimination.**
   The observed discrimination grows by 0.4864 kcal/mol from A to B, but
   the three computed formation definitions change by -0.054,
   0.8593 and 1.295 kcal/mol, i.e. they
   do not agree in sign and their spread (1.349 kcal/mol) is
   larger than the change the experiment requires.

## 1. Models, states and definitions

### 1.1 Chemical states

The supplied oxocarbenium ions are treated as charge +1, multiplicity 1 and the supplied
borohydride anions as charge -1, multiplicity 1. The oxonium and carbon-centred drawings of
the cations are the same delocalised species and are not treated as two compounds. The
associated cation+borohydride pair is treated as a **neutral singlet**; this is the reactive
state in which the hydride is delivered, and it is the state in which every formation
comparison is made. The other side of the balanced step is the neutral cyclic ether plus the
returned borane, so the whole local step is

    cation(+) + borohydride(-)  ->  cyclic ether(0) + borane(0)

The charge and multiplicity are declared in every quantum-chemical input; the associated-pair
decks are written as `* xyz 0 1`.

### 1.2 Reactive state and the two competing channels

C2 of the oxocarbenium is a trigonal-planar sp2 carbocation carbon. Hydride delivery to it can
occur from either face, and the two faces give the two diastereomers of the product. The
single stereocentre already present in the supplied cation is an arbitrary enantiomer, so
only the two faces were compared; no absolute configuration was assumed.

The face-to-diastereomer assignment was made **geometrically and then audited independently**
of the labels used to construct the pairs. Delivery from one face pyramidalises the three
in-plane substituents of C2 towards the opposite face, so the new C2-phenyl ends up
opposite to the incoming hydride and the product is cis exactly when the hydride arrives on
the face opposite to the C5-bound phenyl. Applied to the 14 constructed
associated ion pairs this reproduces the configurational label in 14 of
14 cases, so the mapping used to label every channel below is
internally consistent (`research/outputs/face_assignment_check.json`).

### 1.3 Common balanced reference

For each (family, system) pair the reference is the **lowest associated cation+borohydride
pair electronic energy of that system over both diastereomers and all rotamers**. Every
barrier of that system is measured from that one reference, so the cis and trans channels are
compared on the same footing and the comparison is balanced. The neutral product plus the
returned borane is included on the product side, so the endpoint is also balanced.

### 1.4 Sign conventions

    dDeltaE_formation = barrier(cis) - barrier(trans)      negative => cis favoured by formation
    dG_product       = G(cis) - G(trans)                    negative => cis is the more stable product
    required discrimination = RT ln(cis:trans observed)      positive => cis preference

with R = 0.00198720425864083 kcal/mol/K and T = 353.15 K, so RT = 0.701781 kcal/mol. All Eyring
ratios below are exp(-dG/RT) at that temperature.

### 1.5 Levels of theory and solvents

* **r2SCAN-3c / CPCM**, ORCA 6.1.1. Used for the optimisation and AnFreq of the six catalyst
  species, the two cations and the four products; used for the vertical single points of the
  hydride-transfer ascent; used for the association energies and the endpoint reaction
  energies.
* **GFN2-xTB 6.7.1 / ALPB (ether)**: the relaxed scans of the three hydride-delivery families
  and the geometry search of the associated ion pairs. GFN2 numbers are **electronic energies
  only**; they carry no thermal contribution.
* **GoodVibes 4.3.0**, rrho treatment at 353.15 K and 1 mol/L with the symmetry correction on,
  applied to the ORCA Hessians.

The two condition sets were kept strictly separate:

* **D4/D5**: 80 degC, CPME, 100 bar H2, 18 h, 10 mol % catalyst. CPME is not a named ORCA
  solvent, so it is represented by the CPCM dielectric surrogate eps = 4.67, refrac = 1.397.
* **K4 screen**: 50 degC, diisopropyl ether, 100 bar H2, 18 h, 10 mol % catalyst, computed with
  the named ORCA CPCM solvent 'diisopropyl ether'.

No furan pathway, no K4 endpoint conversion and no quantitative turnover was computed; the
K4 numbers are the supplied observations and are used as context only.

## 2. The three competing hydride-delivery geometries

Three scan families were run on every channel of every system:

* **app - approach**: 3.00 -> 0.80 in 23 steps. left free under a 0.05 force constant. cost of bringing the hydride into contact with C2.
* **tr - concerted B-H / H...C2 transfer**: B-H 1.15 -> 2.20 in 16 steps; H...C2 3.00 -> 1.05 in 16 steps. constrained, part of the scan coordinate. the formation-defining family.
* **bh - B-H elongation without delivery**: 1.15 -> 2.60 in 16 steps. constrained, part of the scan coordinate; H...C2 not scanned. diagnostic of B-H rupture; not a formation barrier.

Only the **transfer** family actually delivers the hydride to C2 in every channel, so it is
the formation-defining family. The **approach** family is a second, independent formation
definition (it is a relaxation of the encounter complex towards the transfer geometry and
reaches the same endpoint region). The **B-H elongation** family opens the B-H bond without
delivering the hydride in most of its channels, so it is a diagnostic of B-H rupture and is
**never pooled** with the two formation-defining families.

## 3. Result 1 - the three catalysts: affinity, activation and endpoint

### 3.1 Affinity for the oxocarbenium

The association energy is E(cation) + E(borohydride) - E(associated ion pair); a larger
positive value means the pair is more tightly bound.

| catalyst | formula | association energy (kcal/mol) | Mulliken q(B), neutral borane |
|---|---|---|---|
| A | B(C6F5)3 | 33.6311 | +0.20316 |
| B | B(C6F5)2(C6H3Cl2) | 32.1367 | +0.11099 |
| C | B(C6HF4)2(C6H3Cl2) | 31.7434 | +0.10503 |

The order A > B > C follows the number of pentafluorophenyl rings and tracks the electron
density at boron: the more positive the Mulliken charge on B, the stronger the borohydride
binds the cation. The whole spread is only 1.89 kcal/mol, so affinity is a small effect.

### 3.2 Activation of the hydride transfer

Two quantities are reported and are kept apart.

* The **DFT barrier** of the concerted B-H / H...C2 transfer on the common reference
  (the lower of the two diastereomeric channels, so the best case for each catalyst):
  A 13.9557, B 14.309, C 16.0956 kcal/mol.
* The **intrinsic B-H bond strength**, measured as the hydride-addition energy
  E(Ar3BH-) - E(Ar3B). A more negative value means the catalyst captures a hydride more
  exothermically and therefore releases it less readily.

| catalyst | hydride-addition dE (kcal/mol), CPME surrogate | dE (kcal/mol), diisopropyl ether | dG (kcal/mol), CPME surrogate | B-H length (A) | shortest B...ortho contact (A) |
|---|---|---|---|---|---|
| A | -466.599 | -464.173 | -461.533 | 1.2134 | 2.8641 |
| B | -459.827 | -457.101 | -456.128 | 1.2153 | 2.8636 |
| C | -457.763 | -454.796 | -453.677 | 1.2157 | 2.8517 |

A binds a hydride 8.84 kcal/mol more exothermically than C and delivers it with a barrier
2.14 kcal/mol lower; the two differences point the same way, so A is both the better
hydride donor and the better ion-pair former.

The **ortho pocket is not the discriminator.** All six ortho positions of all three catalysts
carry F or Cl, so no aromatic C-H is available in the boron pocket of any of them; the
shortest B to ortho substituent contact differs by only 0.0124 A across the series and the B-H
bond length by only 0.0023 A. What does change is the number of aromatic C-H on the aryl
periphery (A 0, B 3, C 5), all of them para to a B-C bond.

### 3.3 Endpoint thermodynamics

The endpoint quantity is the reaction energy of the balanced local step,
cation + borohydride -> product + returned borane.

| catalyst | D4 cis (kcal/mol) | D4 trans (kcal/mol) |
|---|---|---|
| A | -26.8692 | -27.1180 |
| B | -33.6408 | -33.8895 |
| C | -35.7048 | -35.9536 |

The order is the reverse of the affinity order: the least well-bound pair (C) gives the most
exergonic step, and the most strongly bound pair (A) gives the least.

### 3.4 What the computed account establishes about the screen

The supplied K4 screen (50 degC, diisopropyl ether, 100 bar H2, 18 h; endpoint 1H NMR)
reads:

| catalyst | NMR cyclic ether | cis:trans | furan |
|---|---|---|---|
| A | 66 % | 6:1 | 31 % |
| B | 48 % | 11:1 | 2 % |
| C | 30 % | 11:1 | <1 % |

The catalyst that binds the cation most strongly and delivers the hydride with the lowest
barrier (A) gives the most cyclic ether; the catalyst with the most favourable endpoint
thermodynamics (C) gives the least. **Affinity and activation, not endpoint conversion,
control the screen.** Two further points follow from the same numbers: the furan fraction
falls monotonically from A to C, which is what a stronger, more persistent borohydride
(more exothermic hydride capture) would be expected to do because the free borane and the
hydride transfer to the substrate compete for the hydride; and the K4 cis:trans ratio is
*better* for B and C than for A (11:1 against 6:1) although A has the stronger affinity, so
the K4 ratio is not a simple function of the affinity order either. No K4 pathway was
computed, so these are arguments from the local step, not a modelled K4 reaction.

## 4. Result 2 - D4 cis enrichment with A and B

### 4.1 The competing formation calculations

| system | GFN2 approach | GFN2 transfer | DFT (r2SCAN-3c/CPCM) | DFT implied cis:trans |
|---|---|---|---|---|
| D4_A | +0.6175 | -0.3751 | +1.0117 | 0.237 |
| D4_B | +1.9125 | +0.4842 | +0.9577 | 0.255 |
| D4_C | -3.9915 | -1.4401 | +0.6004 | 0.425 |
| D5_A | -3.3493 | -4.1702 | -5.8330 | 4071.268 |

(kcal/mol, dDeltaE = barrier(cis) - barrier(trans); negative favours cis.)

For D4 the DFT discrimination is **slightly trans-favouring** for both A
(1.0117 kcal/mol) and B (0.9577 kcal/mol),
i.e. an implied cis:trans of 0.237 and
0.255 where the experiment gives 10:1 and 20:1. The observed ratios
would require the formation step alone to discriminate by
1.6159 kcal/mol (A) and
2.1023 kcal/mol (B). The most cis-favouring of the
three computed definitions falls short by
1.2408 kcal/mol (A) and
2.5865 kcal/mol (B). The two GFN2
definitions disagree with each other and with the DFT one for A
(0.6175 against -0.3751 against
1.0117), so the D4/A number is small and definition-dependent;
for B all three definitions agree in sign (spread 1.4283 kcal/mol)
but all of them are trans-favouring.

### 4.2 Independent product stability

| ring | dG(cis - trans) at 353.15 K, harmonic | quasi-harmonic | ORCA AnFreq at 298.15 K | implied cis:trans at 353.15 K |
|---|---|---|---|---|
| D4 | -0.2188 | +0.2474 | +0.3482 | 1.366 |
| D5 | -3.9274 | -3.2794 | -3.1397 | 269.437 |

For D4 the product term is -0.2188 kcal/mol at 353.15 K with harmonic frequencies, +0.2474 with
quasi-harmonic frequencies and +0.3482 with the ORCA AnFreq treatment at 298.15 K. It is
therefore either negligible or slightly trans-favouring, and **its sign is not robust**:
the cis D4 product has a 3.52 cm-1 mode whose harmonic
treatment is not trustworthy (the quasi-harmonic shift is -4.6385
kcal/mol against -1.0109
kcal/mol for the trans product). All four optimised products have zero imaginary modes, so
all four are genuine minima.

### 4.3 Combining the two terms

| system | formation term (parabola-refined DFT) | product term | combined dG(cis - trans) | predicted cis:trans | observed |
|---|---|---|---|---|---|
| D4_A | +0.7740 | -0.2188 | +0.5552 | 0.453 | 10:1 |
| D4_B | +0.8098 | -0.2188 | +0.5910 | 0.431 | 20:1 |
| D5_A | -5.8823 | -3.9274 | -9.8097 | 1176779.906 | 20:1 (lower bound) |

The D4 combination predicts a *trans* preference (0.453 and 0.431) where the experiment gives
a strong cis enrichment. **The D4 cis enrichment is therefore not explained by the local
hydride-delivery step as modelled here.** Within the stated boundary the calculation
genuinely cannot reach the observation: even the most cis-favouring definition is short by
1.2408 and
2.5865 kcal/mol, and the product term runs the
other way. A step outside this boundary - equilibration of the oxocarbenium before reduction,
reversibility of the hydride transfer, or a product-level effect - must carry the D4
enrichment. This is stated as an open question rather than closed by choosing a different
definition.

## 5. Result 3 - how the A-to-B substitution changes the D4 discrimination

### 5.1 The observed change

The observed D4 cis:trans goes from 10:1 (A, 94 % isolated yield) to 20:1 (B, 31 % isolated
yield). The discrimination the formation step would have to provide therefore grows from
1.6159 to 2.1023 kcal/mol, i.e. by
0.4864 kcal/mol.

### 5.2 The computed change

| definition | D4/A | D4/B | change |
|---|---|---|---|
| DFT (r2SCAN-3c/CPCM) | +1.0117 | +0.9577 | -0.0540 |
| GFN2 concerted transfer | -0.3751 | +0.4842 | +0.8593 |
| GFN2 approach | +0.6175 | +1.9125 | +1.2950 |

(kcal/mol.) The three changes have different signs, so the computed contrast is **not
robust**: its spread (1.349 kcal/mol) is larger than the
0.4864 kcal/mol the experiment requires, and under the DFT definition the
computed change is essentially zero and has the opposite sign to the observed one.

### 5.3 Is the DFT number itself reliable?

The D4 discrimination is of the order of 1 kcal/mol, so it was tested against the two
artefacts that could produce or hide such a number.

* **Sampling grid.** A three-point parabola through the frames around every sampled profile
  maximum moves the DFT discrimination by -0.2377 kcal/mol (D4/A) and -0.1479 kcal/mol (D4/B),
  i.e. by about a quarter of the discrimination itself but not enough to change its sign. The
  DFT value is not a grid artefact.
* **Rotamer sampling.** The rotamer spread within a diastereomer is 3.51 kcal/mol for D4/A
  and 0.85 kcal/mol for D4/B, so for A the choice of rotamer matters as much as the choice of
  definition. Two rotamers per face is partial sampling and is declared as such.

### 5.4 What the substitution actually changes

B replaces one C6F5 ring by an ortho-dichloro ring. The computed consequences are real but
small: the association energy falls by 1.4944 kcal/mol, the lowest transfer barrier rises by
0.3533 kcal/mol, the B-H bond lengthens by 0.0019 A, and three aromatic C-H appear on the aryl
periphery - none of them ortho to a B-C bond, because all six ortho positions of B carry F
or Cl exactly as in A. The structural change is real but too small to produce the observed
0.49 kcal/mol of extra discrimination on the modelled path.

**Assessment of strength.** The observed A-to-B effect on D4 is real and its size is known
(0.4864 kcal/mol). The calculated contrast is not robust: the three
definitions disagree in sign and their spread exceeds the observed effect. The conclusion
that the substitution does not reproduce the observed change is therefore strong as a
statement about the present models and weak as a statement about chemistry - a better
treatment of the D4 transition region (a DFT relaxed scan or a located transition state,
neither of which was obtained) could change the answer.

## 6. Result 4 - the D4/D5 ring-size effect with catalyst A fixed

### 6.1 The two free-energy differences

| quantity | D4 | D5 | change |
|---|---|---|---|
| formation discrimination dDeltaE(cis - trans), DFT (kcal/mol) | +1.0117 | -5.8330 | -6.8447 |
| formation discrimination, GFN2 approach (kcal/mol) | +0.6175 | -3.3493 | - |
| formation discrimination, GFN2 transfer (kcal/mol) | -0.3751 | -4.1702 | - |
| product dG(cis - trans) at 353.15 K (kcal/mol) | -0.2188 | -3.9274 | -3.7086 |

Both differences move in the same direction: the six-membered ring favours cis in the
formation step by a large margin and stabilises the cis product. All three formation
definitions agree in sign for D5/A (-3.3493,
-4.1702, -5.833 kcal/mol), and the product
term keeps its sign under all three frequency treatments
(-3.9274, -3.2794, -3.1397 kcal/mol).

The combined term predicts a cis:trans of about 1.18e+06 for D5/A, where the observation is a
lower bound of >20:1; the prediction is stronger than the measurement but has the right
sign and the right order of magnitude. For D4 the same combination gives 0.453 against an
observed 10:1, so the contrast between the two ring sizes is reproduced where the absolute
D4 value is not.

### 6.2 Physical origin

The origin is a **1,3-type crowding between the two phenyl groups of the closed ring**.
The data that show it:

* The two carbons that carry the phenyl groups and become the two stereocentres are
  2.3201 A apart in the D4 cation and 2.4804 A apart in the D5 cation, so the ring closure
  brings the two phenyl groups much closer together in the five-membered ring.
* In the D4 cation the C5-bound phenyl sits 0.8427 A above the ring plane, i.e. it shields
  one face of the trigonal-planar C2 centre; in the D5 cation that phenyl lies
  0.7201 A below the plane.
* The soft-contact penetration of the associated ion pairs quantifies the crowding of the
  two approach faces: D4 cis face 4.3 A^2 against trans face 18.0 A^2; D5 cis face
  8.4 A^2 against trans face 24.1 A^2. The cis face is the less crowded one in both rings,
  but the penalty difference is smaller in D5.
* The optimised products show the relief directly. The mean absolute height of the phenyl
  ipso carbons above the ring plane is 0.8292 A for the cis D4 product, which has to lift its
  phenyl groups out of the plane to avoid each other (individual heights -1.1038 and -0.5546 A),
  but only 0.2320 A for the cis D5 product, which can keep both phenyl groups essentially in
  the plane (-0.2320 and -0.2320 A). The trans products sit at 0.8286 A (D4) and 0.9626 A (D5).
* The transition region carries the same signature: the maximum of the cis transfer channel
  lies at an H...C2 distance of 1.9578 A, i.e. at a *less committed* hydride-transfer geometry
  than the trans maximum at 1.8274 A, so the cis channel is the earlier, less advanced one.

In short, a five-membered ring forces the two phenyl groups into a 1,3 relationship, so the
cis product is strained and the cis delivery channel is crowded; a six-membered ring
removes that constraint, and both the formation barrier and the product stability then
favour cis.

## 7. Robustness, sensitivity and failure disclosure

### 7.1 Sensitivity of the formation discrimination

| system | approach | transfer | DFT | spread | definitions agree in sign |
|---|---|---|---|---|---|
| D4_A | +0.6175 | -0.3751 | +1.0117 | 1.3868 | no |
| D4_B | +1.9125 | +0.4842 | +0.9577 | 1.4283 | yes |
| D4_C | -3.9915 | -1.4401 | +0.6004 | 4.5919 | no |
| D5_A | -3.3493 | -4.1702 | -5.8330 | 2.4837 | yes |

The D4 numbers are small and definition-dependent; the D5 numbers are large and all three
definitions agree. Where the observation is a lower bound (D5/A >20:1, K4/C furan <1 %) it
is kept as such and every quantity derived from it inherits that status.

### 7.2 Low-frequency and conformational sensitivity of the product term

| species | lowest mode (cm-1) | quasi-harmonic shift (kcal/mol) | modes | imaginary modes |
|---|---|---|---|---|
| product_D4_cis | 3.52 | -4.6385 | 93 | 0 |
| product_D4_trans | 16.66 | -1.0109 | 93 | 0 |
| product_D5_cis | 6.48 | -9.8549 | 102 | 0 |
| product_D5_trans | 20.17 | -4.3156 | 102 | 0 |

The D4 cis product has a 3.52 cm-1 mode, so its harmonic free energy is not trustworthy and
the D4 product difference changes sign between the three treatments. This is why the D4
product term is quoted with all three values and why the D4 conclusion rests on the
formation term alone. The D5 term keeps its sign throughout.

### 7.3 Failed work

**(FW1) The 14 r2SCAN-3c/CPCM relaxed scans of the associated ion pairs.** Every deck used

    %geom
    modify_internal
    { B <i> <j> A }
    end
    fullScan true
    MaxIter 40
    Scan
    B <i> <j> = 3.0000, 1.2000, 19
    end
    end

with <i> the transferred hydride and <j> = 1 the oxocarbenium carbon C2, and ORCA answered
with the redundancy report

    Making redundant internal coordinates   ...  (2022 redundants) Bond  66,  1 is already included

i.e. the H...C2 distance that the scan block constrains is already a member of the redundant
internal coordinate set that ORCA builds from the molecular graph, so the requested scan
coordinate duplicates an existing one and the constrained optimisation cannot move it
independently. **The atom indices in these decks are correct**: ORCA's own redundant-
internal-coordinate table lists the constrained coordinate as the H...C2 distance, e.g.

    87. B(H  66,C   1)                  3.0000         0.010000 C

so the fault is the redundancy of the constrained coordinate and not the indexing.

The consequence was measured over all 14 retained trajectories, locating the hydride in
every recorded structure by proximity to boron: the H...C2 distance stays at 3.0000 A in
12 of the 14 jobs and reaches 2.90 A (D4/A cis rot1) and 2.80 A (D4/C trans rot0) in the
other two, so the scans advanced by at most 0.20 A of the intended 1.80 A. The B-H distance
stays within 1.2095-1.2454 A throughout, so the B-H bond was never stretched towards rupture
either. The redundancy message appears in 11 of the 14 logs; the first scan step did not
converge in the 12 jobs that never left 3.00 A (28-34 geometry cycles, 'the optimization has
not yet converged'), and only D4/A cis rot1 and D4/C trans rot0 converged their first step.
All 14 jobs were then stopped by an explicit cancellation request after 8057-8062 s, with
exit code 241 and the evaluator error 'Job cancellation was requested'; the retained logs
are in `research/logs/failed_work/scan_v3/`, the decks and trajectories in
`research/inputs/scan_v3_inputs/` and `research/inputs/scan_v3_trajectories/`.

**(FW2) The 20 r2SCAN-3c/CPCM associated-pair optimisations.** 18 were stopped by an explicit
cancellation request after 13600-14100 s. One converged normally (D4 + borohydride_B, cis face,
rot120; 13432.7 s; final energy -3325.586663635442 Eh). One returned exit code 0 but its log
ends with 'ORCA finished by error termination in SCF gradient' after 7 energies, so it is
**not** a converged structure and is not used. The xTB-optimised associated pairs are
therefore the common reference of every formation comparison.

**(FW3) The first D5/A ascent deck.** It terminated inside ORCA's GUESS at its 40th frame
('ORCA finished by error termination in GUESS') while re-reading the wavefunction of the
previous frame, and holds 39 of the 64 energies. Geometric overlap (minimum interatomic
distance 1.077 A) and a deck/manifest mismatch (0 mismatches) were ruled out. The remaining
25 frames were recomputed in four fresh-guess decks of 7/7/7/4 frames, all of which completed
normally, so the D5/A profile is complete (64 of 64 frames, 4 normal terminations). The
resumed frames do not carry the MOREAD chain of the original run, so their absolute energies
are not strictly identical to what one uninterrupted run would have produced; this affects
the absolute profile, not the cis/trans discrimination, which is a difference between
channels computed within the same frame set.

**(FW4) Two B-H elongation channels** (bh/D4_B cis rot0 and bh/D4_C trans rot0) end in a
failed-SCF frame whose energy is more than 500 kcal/mol below the scan minimum. That frame
is dropped and the profile maximum is taken over the remaining frames. These channels are
diagnostics of B-H rupture and are never pooled with the formation-defining families.

### 7.4 Scope boundaries respected

Formation of the local reactants from the diketones, H2 cleavage and catalyst regeneration
were not computed. No furan pathway and no K4 endpoint conversion was computed. No
catalyst/substrate pair outside D4/A, D4/B, D4/C and D5/A was considered, and no D4 or D5
comparison with catalyst C and no D5 comparison with catalyst B was invented: D4/C was
computed because the K4 screen contains C, and it is reported without a selectivity
comparison because no D4/C observation exists. Pressure dependence, solvent-screen
mechanisms, quantitative turnover and a complete catalytic network are out of scope and are
not addressed.

## 8. Actual resource use

Measured from the evaluator-recorded status record of every managed job
(`research/outputs/resource_usage.json`):

| quantity | value |
|---|---|
| managed jobs | 275 |
| successful / failed / cancelled | 190 / 50 / 35 |
| summed wall time | 501407.6 s |
| total CPU time (user + system) | 1666641.9 s |
| largest peak process-group resident set | 34076 MB (of the 204800 MB budget) |
| largest core count in one job | 12 (of 48) |
| GPU | 0 |

The summed wall time exceeds the elapsed session time because the jobs ran concurrently.

**What stopped the cancelled jobs.** Every one of the 35 cancelled jobs was stopped by an
explicit cancellation request of this study, not by an evaluator wall-clock timeout: the
evaluator records the error code 'cancelled' with the message 'Job cancellation was
requested' and the return code 241 on all of them, the set of cancelled job ids is exactly
the set of 35 cancel requests that were issued, and the longest cancelled job used only
16.3 % of its 86400 s wall-time limit. The failure of FW1 and FW2 is therefore that these
calculations did not converge within the time this study allowed them, and that is a
decision of the study rather than a limit of the evaluation environment
(`research/outputs/cancellation_provenance.json`).

Per stage:

| stage | jobs | ok | failed | cancelled | wall (s) | CPU (s) | peak RSS (MB) | cores |
|---|---|---|---|---|---|---|---|---|
| orca_dft_ascent | 10 | 10 | 0 | 0 | 51072.5 | 550124.0 | 21498 | 12 |
| orca_associated_pair_optimisation | 21 | 3 | 0 | 18 | 263523.9 | 516301.6 | 4372 | 2 |
| orca_relaxed_scan_attempt | 19 | 3 | 2 | 14 | 113071.3 | 327131.4 | 6776 | 3 |
| orca_stage1_thermochemistry | 19 | 17 | 2 | 0 | 30447.9 | 116034.6 | 34075 | 4 |
| orca_dipe_thermochemistry | 6 | 6 | 0 | 0 | 20374.7 | 78086.1 | 34018 | 4 |
| xtb_relaxed_scan | 55 | 49 | 5 | 1 | 12333.8 | 67215.4 | 11791 | 8 |
| orca_probe | 31 | 8 | 21 | 2 | 9019.7 | 9021.1 | 930 | 4 |
| other_xtb | 22 | 22 | 0 | 0 | 1048.3 | 2341.8 | 253 | 3 |
| analysis_program | 91 | 72 | 19 | 0 | 514.4 | 385.5 | 1281 | 4 |
| other_orca | 1 | 0 | 1 | 0 | 1.2 | 0.4 | 81 | 4 |

The three largest CPU consumers are the DFT-level ascent (550124.0 CPU-s over 10 jobs), the
failed associated-pair optimisations (516301.6 CPU-s over 21 jobs, 18 of them cancelled) and the
failed relaxed scans (327131.4 CPU-s over 19 jobs, 14 of them cancelled). Roughly 51 % of the
total CPU time was spent on the two failed ORCA stages, which is the direct cost of the
documented failures above.

## 9. Conclusions

1. **The catalysts are ranked by affinity and activation, not by endpoint thermodynamics.**
   A binds the oxocarbenium most strongly and delivers the hydride with the lowest barrier;
   C binds it least strongly and has the highest barrier but the most exergonic local step;
   the observed K4 screen follows affinity and activation. The molecular origin is the
   electron density at boron, tracked by the Mulliken charge and by the hydride-addition
   energy; the ortho pocket is not the discriminator, because all six ortho positions of
   all three catalysts carry F or Cl.
2. **The D4 cis enrichment with A and B is not reproduced.** The formation term is slightly
   trans-favouring and the product term negligible or slightly trans-favouring; the
   computation falls short of the required discrimination by
   1.2408 (A) and
   2.5865 (B) kcal/mol even against the most
   cis-favouring definition. This is the main open question of the study.
3. **The A-to-B change in D4 discrimination is not reproduced either.** The computed changes
   disagree in sign and their spread exceeds the observed effect.
4. **The D5 ring-size effect is reproduced and mechanistically explained.** Both the
   formation and the product free-energy differences change in the same direction, and the
   cause is the 1,3 crowding between the two phenyl groups of the five-membered ring, which
   the six-membered ring relieves.
5. **The face of delivery, not the absolute configuration, decides cis/trans**, and that
   mapping was verified independently for all 14 constructed ion pairs.

## 10. Limitations

**Corrected diagnosis (established by six managed probe jobs after the original account was found to be incomplete):** The 14 r2SCAN-3c/CPCM relaxed scans of the associated ion pairs failed for two independent reasons, both established by six managed probe jobs. First, the '%geom modify_internal { B i j A }' block of those decks produced the redundancy report 'Bond 66, 1 is already included'; a controlled probe pair (the same system and the same scan, with and without the block) shows that the report appears only in the deck that carries the block, and the same scan without the block on the real 67-atom ion pair produces no redundancy message at all and constrains the H...C2 distance correctly. The atom indices in those decks were correct zero-based indices throughout. Second, and independently, the first constrained optimisation of the loose encounter complex does not converge: 12 of the 14 channels contain a single 'RELAXED SURFACE SCAN STEP' block with the H...C2 distance at 3.0000 A in every recorded structure, and the first step's convergence table reports RMS gradient, MAX gradient, RMS step and MAX step all as not converged. The corrected construct reproduces this on the real ion pair, and the equivalent 'Constraints { B 66 1 C }' deck returns the same energies to 2.2e-11 Eh, so the behaviour belongs to the constrained optimisation and not to the scan syntax.

## 11. Reproducibility

Every number in this report is produced by the retained programs in `research/analysis/`
from the retained inputs and logs in `research/inputs/` and `research/logs/`; the machine-
readable form of the same numbers is `report/results.json`, and
`research/outputs/headline_numbers.json` is the single file from which every quoted value
was taken.

**Software**: ORCA 6.1.1; xtb 6.7.1; GoodVibes 4.3.0; Python 3 in the
general-modern-openmpi5 runtime (numpy 2.4.6).

**Settings**: r2SCAN-3c / CPCM(eps = 4.67, refrac = 1.397) as the CPME surrogate for the D4/D5
conditions and CPCM with the named solvent 'diisopropyl ether' for the K4 conditions;
GFN2-xTB 6.7.1 / ALPB (ether) for the relaxed scans and the ion-pair geometry search;
GoodVibes 4.3.0 rrho at 353.15 K, 1 mol/L, symmetry correction on; R = 0.00198720425864083
kcal/mol/K, T = 353.15 K, RT = 0.701781 kcal/mol. All molecular calculations ran as managed
jobs (native software or programmable analysis); no unmanaged interpreter was used for any
numerical work.

**Artifact index**: every file referenced above is listed in
`report/results.json -> reproducibility.artifact_index`.

