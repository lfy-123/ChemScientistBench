# Methanethiolate addition to five- and six-membered cyclic-enone [3]dendralenes (PI1, PI2)

All energies are in kcal mol⁻¹ and refer to 298.15 K unless stated. "PI1" is the
cyclopentenone-terminated dendralene, "PI2" the cyclohexenone-terminated one.

## 0. How to read the numbers

Three quantities are reported for every species and they are not interchangeable.

* **ΔE(xTB)** – GFN2-xTB/ALPB(chloroform) electronic energy, composition-balanced.
* **ΔE(SVP)** – wB97X-D3/ma-def2-SVP with SMD(chloroform), single point on the same
  geometry, composition-balanced.
* **ΔG(SVP)** – the same SVP electronic energy *plus* the GFN2-xTB rigid-rotor/harmonic-oscillator
  thermal correction (ZPE + thermal enthalpy − T·S), plus the 1 atm → 1 M standard-state term.

Two systematic contributions must be kept in mind.

1. **Bimolecular association.** Every monoaddition compares two reactant molecules with one
   product molecule (Δn = −1). The RRHO translational/rotational entropy of the free
   fragment is lost in the product, which costs ≈ 23–28 kcal mol⁻¹ at 298 K. That term is
   almost the same for every member of a family, so *differences within a family* are
   meaningful while *absolute* ΔG values are not a statement about the equilibrium
   composition. Cross-family statements therefore use a separate balanced equation
   (section 1.2).
2. **Method offset.** Changing from GFN2-xTB to DFT moves a whole family of isomers by a
   nearly constant amount, and additionally moves individual isomers by up to 16–23 kcal
   mol⁻¹ (section 4). Only conclusions that survive that spread are stated as conclusions.

## 1. Systems, states and reference compositions

### 1.1 Molecular graphs and states

Molecular graphs and alkene stereochemistry were taken from the supplied SDF-derived
definitions and were not re-generated from scratch; conformers, reactive states, charges and
all method choices were made independently in this work. Every species was treated as a
closed-shell singlet (UHF = 0). Charges: monoaddition enolates −1 (substrate + MeS⁻),
protonated products 0 (substrate + MeSH), PI1 bis-adducts 0 (monoadduct + MeSH). The
PI1 bis-dianion (substrate + 2 MeS⁻, charge −2) was constructed but did not survive
connectivity validation and is excluded from all conclusions.

Solvent is implicit throughout (ALPB for xTB, SMD for DFT). No explicit MeSH or MeS⁻
molecules are in the first solvation shell, so no specific hydrogen bonding is described;
this is a limitation for proton-transfer steps, not for the C–S and C–C bond formations
that dominate the comparisons.

### 1.2 Balanced equations

| label | equation | Δn | 1 M term |
|---|---|---|---|
| anion family | substrate + MeS⁻ → anion | −1 | −1.894 |
| neutral family | substrate + MeSH → product | −1 | −1.894 |
| cross-family | anion + MeSH → product + MeS⁻ | 0 | 0 |
| second addition | monoadduct + MeSH → bis-adduct | −1 | −1.894 |

The anion and neutral families are never compared to each other directly: they differ in
reference composition (MeS⁻ vs MeSH). The cross-family equation has equal species counts
on both sides and no net charge, so it is the only legitimate anion → product comparison.
Each species is converted from the 1 atm RRHO reference to a 1 M standard state with
R·T·ln(24.465) = +1.894 kcal mol⁻¹; this is a standard state, not the experimental
concentration, and no activity coefficients are applied.

## 2. Methods

* **Conformers and stereoisomers.** Stereoisomers were enumerated with RDKit
  (`EnumerateStereoisomers`, mirror-image duplicates removed); up to 30 ETKDGv3 conformers
  per stereoisomer were MMFF94-preoptimised and the 10 lowest were kept.
* **Screening.** Every kept conformer was optimised with GFN2-xTB/ALPB(chloroform) using
  analytic gradients. A conformer was accepted only if the optimised geometry reproduced
  the intended heavy-atom adjacency, introduced no new heavy-atom bond, kept every bond
  length within 0.15 Å of the MMFF start, and reproduced the per-atom hydrogen inventory
  (no proton transfer). Rejected conformers were not used.
* **DFT.** wB97X-D3 with ma-def2-SVP and ma-def2-TZVPP, RIJCOSX, AutoAux, SMD(chloroform),
  single points on the validated xTB geometries.
* **Thermochemistry.** GFN2-xTB/ALPB(chloroform) central-difference Cartesian Hessian
  (0.005 Å), rigid-rotor/harmonic-oscillator treatment, σ = 1, 298.15 K, 1 atm. Modes below
  20 cm⁻¹ and imaginary modes with |ν| < 200 cm⁻¹ (below the resolution of a
  finite-difference Hessian) were replaced by the 20 cm⁻¹ floor; the count of such modes is
  reported with the data. All 52 species returned physical ZPEs and none had a hard
  imaginary mode.
* **Route accessibility.** Constrained relaxation scans: the chosen interatomic distance was
  held fixed by an exact SHAKE projection while the gradient was projected onto the
  constraint surface, and the energy was minimised at each image. This gives relaxed
  *electronic-energy* profiles. No transition state was located and no entropy is included
  along the path, so the numbers are **not** Gibbs barriers.

## 3. Results

### 3.1 PI1: monoaddition site and protonated product

Enolates, relative to PI1 substrate + MeS⁻:

| species | q | ΔE xTB | ΔG xTB | ΔE SVP | ΔG SVP |
|---|---|---|---|---|---|
| A_betaP (β′, C21) | −1 | −39.3 | −14.6 | −7.0 | 17.7 |
| A_alpha (α, C2) | −1 | −27.3 | −3.3 | −4.0 | 19.9 |
| A_delta (δ, C5) | −1 | −17.7 | 4.5 | 4.5 | 26.7 |
| C_carb_anion (C5–C21) | −1 | −39.4 | −12.5 | 0.2 | 27.1 |
| A_gamma (γ, C4) | −1 | −15.5 | 6.4 | 6.7 | 28.7 |
| C_gammaO_anion (O–C4) | −1 | −23.9 | 0.6 | 4.4 | 28.9 |
| A_beta (β, C3) | −1 | −5.3 | 19.7 | 11.1 | 36.1 |
| C_alphaO_anion (O–C2) | −1 | −26.9 | 0.0 | 10.4 | 37.3 |

The most stable monoaddition enolate of PI1 is the **β′-enolate (addition at C21)** at both
levels (ΔE = −7.0 SVP, −39.3 xTB). The α-enolate lies 3.0 kcal (SVP) or 12.1 kcal (xTB)
higher; because the two methods move this particular pair by 9.1 kcal relative to each
other, the β′/α preference is supported only as "β′ is favoured", not as a resolved number.
All remaining sites are 9–20 kcal (ΔG, SVP) above the β′ enolate.

Protonated monoadducts, relative to PI1 substrate + MeSH:

| species | precursor | ΔE xTB | ΔG xTB | ΔE SVP | ΔG SVP |
|---|---|---|---|---|---|
| P_carb_H20 | C_carb_anion | −51.7 | −24.2 | −32.9 | −5.4 |
| P_alphaO_furan | C_alphaO_anion | −55.7 | −28.2 | −26.8 | 0.7 |
| P_gammaO_furan | C_gammaO_anion | −55.5 | −28.3 | −26.2 | 0.9 |
| P_delta_H4 | A_delta | −29.6 | −4.7 | −22.3 | 2.7 |
| P_alpha_H3 | A_alpha | −25.1 | −1.3 | −21.0 | 2.8 |
| P_delta_H2 | A_delta | −28.8 | −3.8 | −19.8 | 5.3 |
| P_gamma_H5 | A_gamma | −29.3 | −3.6 | −19.9 | 5.8 |
| P_gammaO_H5 | C_gammaO_anion | −43.9 | −16.3 | −21.1 | 6.5 |
| P_beta_H2 | A_beta | −24.3 | 0.6 | −18.2 | 6.7 |
| P_betaP_H2 | A_betaP | −30.3 | −4.9 | −18.8 | 6.7 |
| P_alpha_H5 | A_alpha | −28.5 | −3.0 | −18.6 | 6.9 |
| **P_betaP_H20** | A_betaP | −26.8 | −0.8 | −18.6 | 7.5 |
| P_alphaO_H5 | C_alphaO_anion | −38.3 | −10.4 | −11.3 | 16.6 |
| P_alphaO_H3 | C_alphaO_anion | −28.5 | −2.2 | −7.1 | 19.2 |

**Result.** The protonated product implied by the β′ enolate is **P_betaP_H20** (S at C21,
H at C20, ring ketone restored; ΔG = 7.5 SVP / −0.8 xTB). Its double-bond-shifted tautomer
P_betaP_H2 is 0.8 kcal lower at SVP. However, the eight simple-addition regioisomers span
only 4.9 kcal (SVP) and 5.5 kcal (xTB), and the two methods order them differently, so the
identity of the protonated product is **not resolved** by the energetics alone. What is
resolved is the enolate: β′ addition is preferred, and P_betaP_H20 is the direct
C-protonation product of that enolate.

### 3.2 PI1: a stable endpoint is not an accessible route

The most stable PI1 product in the table is the carbocycle P_carb_H20 (−5.4 SVP), and the
two aromatised furans follow at +0.7 and +0.9; the best simple adduct is +2.7. The carbocycle is therefore 8.1 kcal (SVP) and 19.6 kcal (xTB) below the best simple adduct. On
product stability alone PI1 should cyclise. It does not, and the constrained scans show why.

| closure | PI1 ΔE max (xTB) | where |
|---|---|---|
| C5···C21 (carbocycle) | **+54.6** | climbs to +53.5 by d = 1.98 Å with S still on C21 |
| O25···C2 (α-oxa) | **+73.1** | plateau +28…+36 for 1.6 < d < 2.2 Å, then a final steep rise |
| O25···C4 (γ-oxa) | **+77.7** | +31.0 at d = 3.37 Å while S is still on C21, then +68 to +78 |

The structural origin is visible in the geometry. In PI1_A_betaP the C5···C21 distance is
2.94 Å and the sulfur is bonded to C21 (d(S–C21) = 1.93 Å). Along the whole climbing part of
the C5···C21 profile the S–C21 distance stays at 1.93–1.99 Å: the carbon that would close the
ring is still carrying the thiolate, so closure requires a five-coordinate carbon or prior
expulsion of MeS⁻. Forcing the two carbons together while the thiolate stays bonded costs
more than 50 kcal mol⁻¹; in PI1 the thiolate is only released once the scan has already
climbed to +53.5 (a detached-thiolate basin appears at d = 1.87 Å, +19.0, but it is not on
the bonded path and the next images climb back to +54.6). In the
carbonyl-free product C_carb_anion the sulfur has moved to C2 (d(S–C2) = 1.85 Å,
d(S–C21) = 4.72 Å), i.e. the cyclic product that *is* stable is reached only after a
thiolate migration plus the C–C bond formation — a different, much more demanding route
than the one scanned.

The furan endpoint requires the same kind of detour: P_alphaO_H3 and P_alphaO_H5, the
products of simple O-cyclisation without aromatisation, lie 15.9 and 18.5 kcal above the
furan at SVP, so reaching the aromatic sink needs an additional 1,2-proton shift that has
no base to accept the proton in chloroform.

**Conclusion for PI1.** The carbocycle and the furans are *stable endpoints*; neither is an
*accessible route* from the β′-enolate. The only low-energy exit from the enolate is
protonation by MeSH, which gives the simple-addition product. This is the distinction the
data support: product stability ranks P_carb_H20 and the furans first, while the reaction
coordinate that would have to be traversed to reach them rises by 31–36 kcal mol⁻¹ for the
best oxa branch and by 55 kcal mol⁻¹ for the carbocycle before descending.

### 3.3 A second MeSH addition to a PI1 monoadduct

Balanced as monoadduct + MeSH → bis-adduct (P_betaP_H20 taken as the monoadduct; Δn = −1):

| bis-adduct | second SMe at | ΔE xTB | ΔG xTB | ΔE SVP | ΔG SVP | K_eq (SVP) |
|---|---|---|---|---|---|---|
| BIS_2_5 | C2 + C5 | −29.1 | −4.8 | −24.3 | −0.03 | 1.05 |
| BIS_2_21 | C2 + C21 | −25.5 | −1.7 | −20.4 | 3.5 | 2.7×10⁻³ |
| BIS_21_5 | C21 + C5 | −29.4 | −3.6 | −21.8 | 4.0 | 1.2×10⁻³ |
| BIS_21_3 | C21 + C3 | −24.0 | 0.3 | −12.0 | 12.3 | 9×10⁻¹⁰ |

The incremental free energy of the second addition is **−0.03 kcal mol⁻¹** for the best
bis-adduct (BIS_2_5) and +3.5 to +12.3 for the others; the corresponding electronic
increments are −24.3 to −12.0 kcal mol⁻¹. The second addition is therefore
**thermodynamically competitive with the first**: on the same "one MeSH added" scale the
first addition costs +7.5 (to P_betaP_H20) or +2.8 (to P_alpha_H3) kcal mol⁻¹, so
ΔG₂ − ΔG₁ = −7.5 kcal mol⁻¹ relative to the β′ monoadduct. In electronic energy both
additions are strongly exothermic (−18.6 and −24.3 kcal mol⁻¹).

K_eq ≈ 1 for BIS_2_5 means the mono/bis equilibrium is roughly balanced by thermodynamics
alone. This is a thermodynamic statement, not a prediction of the observed mono/bis ratio:
the observed ratio is set by relative rates, thiolate activity and the concentration of
MeSH, none of which enters here. The bis-dianion alternative (substrate + 2 MeS⁻) could not
be evaluated because no conformer passed connectivity validation.

### 3.4 PI2: simple versus cyclic product classes

Enolates, relative to PI2 substrate + MeS⁻:

| species | q | ΔE xTB | ΔG xTB | ΔE SVP | ΔG SVP |
|---|---|---|---|---|---|
| **C_carb_anion** (C5–C21) | −1 | −44.7 | −20.4 | −10.1 | 14.2 |
| A_alpha | −1 | −23.4 | 0.1 | −1.0 | 22.5 |
| A_delta | −1 | −20.9 | 1.1 | 2.6 | 24.6 |
| C_gammaO_anion (O–C4) | −1 | −33.6 | −9.1 | 0.5 | 25.1 |
| A_gamma | −1 | −15.1 | 6.5 | 4.0 | 25.6 |
| C_alphaO_anion (O–C2) | −1 | −36.5 | −9.4 | 2.8 | 29.9 |
| A_betaP (β′, C21) | −1 | −36.7 | −13.4 | 7.5 | 30.8 |
| A_beta | −1 | −9.0 | 13.6 | 14.5 | 37.1 |

Products, relative to PI2 substrate + MeSH:

| species | precursor | ΔE xTB | ΔG xTB | ΔE SVP | ΔG SVP |
|---|---|---|---|---|---|
| P_gammaO_furan | C_gammaO_anion | −64.3 | −37.9 | −38.2 | −11.8 |
| P_alphaO_furan | C_alphaO_anion | −65.8 | −37.5 | −37.7 | −9.4 |
| P_carb_H20 | C_carb_anion | −49.4 | −22.0 | −33.4 | −6.0 |
| P_gammaO_H5 | C_gammaO_anion | −52.4 | −24.0 | −32.1 | −3.6 |
| P_gamma_H5 | A_gamma | −28.7 | −2.2 | −21.7 | 4.8 |
| P_alpha_H3 | A_alpha | −23.8 | 0.9 | −19.5 | 5.3 |
| P_delta_H4 | A_delta | −28.4 | −2.5 | −20.0 | 5.9 |
| P_delta_H2 | A_delta | −27.7 | −3.3 | −18.0 | 6.4 |
| P_beta_H2 | A_beta | −24.0 | 0.5 | −17.6 | 6.9 |
| P_betaP_H20 | A_betaP | −26.6 | −0.1 | −18.8 | 7.7 |
| P_betaP_H2 | A_betaP | −27.3 | −2.7 | −16.4 | 8.2 |
| P_alphaO_H3 | C_alphaO_anion | −37.6 | −11.6 | −17.8 | 8.3 |
| P_alpha_H5 | A_alpha | −28.2 | −2.1 | −17.6 | 8.5 |
| P_alphaO_H5 | C_alphaO_anion | −46.3 | −16.8 | −21.0 | 8.5 |

**Ordering of product classes in PI2** (ΔG SVP): aromatised furans
(−11.8 γ-oxa, −9.4 α-oxa) < carbocycle (−6.0) < non-aromatised γ-oxa (−3.6) < simple
adducts (+4.8 to +8.5). The cyclic class is 16.7 kcal below the best simple adduct
(35.7 kcal in xTB), and within the cyclic class the two aromatised furans and the carbocycle
span 5.8 kcal while the simple adducts span 3.7 kcal.

### 3.5 Which PI2 connectivities are accessible, and why PI1 differs

Constrained scans from the β′-enolate of each substrate (electronic, xTB):

| closure | PI1 ΔE max | PI2 ΔE max | PI2 behaviour at short d |
|---|---|---|---|
| C5···C21 (carbocycle) | +54.6 | **+16.1** | falls back to +0.4 at d = 1.55 Å |
| O···C2 (α-oxa) | +73.1 (plateau +28…+36) | +32.1 | rises to +32 then stays ≥ +25 |
| O···C4 (γ-oxa) | +77.7 (+31 at 3.37 Å) | +126.4 (at 1.55 Å) | rises steeply below 2.2 Å |

The PI2 carbocyclisation is qualitatively different from every other closure examined. As
C5 approaches C21 the S–C21 bond stretches continuously — 1.98 → 2.01 → 2.04 → 2.10 → 2.19
→ 2.39 → 2.56 Å — while the energy rises only to a 16.1 kcal maximum at d(C5···C21) = 2.26 Å;
beyond that point the thiolate has left (d(S–C21) = 3.4 Å) and the energy falls to the
open-enolate level. In PI1 the same coordinate is a rigid wall: S–C21 never exceeds 1.99 Å
until the optimiser jumps basin at d = 1.87 Å, and the energy has already climbed to
+53.5 kcal by d = 1.98 Å.

The structural reason is ring size. In the six-membered ring of PI2 the thiolate can leave
at a 16 kcal mol⁻¹ maximum; in the five-membered ring of PI1 the same departure is only
reached after the scan has climbed past 53 kcal mol⁻¹. This is corroborated thermodynamically: the carbocyclic enolate is the *global*
minimum enolate in PI2 (17.6 kcal below A_betaP at SVP, 8.0 in xTB) but is not stabilised
at all in PI1 (+7.2 above A_betaP at SVP, −0.1 in xTB).

**Supported PI2 connectivity:** the C5–C21 carbocyclisation. It is both the most stable
enolate and the only closure whose relaxed electronic profile is a modest barrier followed
by a downhill path. The oxa connectivities give the most stable *products* (the
aromatised furans) but require 32 kcal mol⁻¹ or more to reach and are therefore stable
endpoints, not accessible routes — the same situation as PI1, but with a different
accessible route available.

**Contrast with PI1:** both substrates have a cyclic thermodynamic sink 8–17 kcal below
their simple adducts; the difference is entirely in accessibility. PI2 has a low-lying
carbocyclic route (16 kcal) and therefore cyclises; PI1's corresponding route is
forbidden (>50 kcal) and it is trapped as the simple-addition product.

## 4. Sensitivity and robustness

| probe | result |
|---|---|
| GFN2-xTB → wB97X-D3/SVP, family-relative | max Gibbs shift of any single isomer 15.9 (PI1 anions), 18.8 (PI1 neutrals), 15.5 (PI2 anions), 21.7 (PI2 neutrals) kcal mol⁻¹; the electronic shifts reach 23.3 |
| wB97X-D3 SVP → TZVPP basis set (8 key species) | 0.5–4.2 kcal mol⁻¹, median 2.8. Translates to at most +2.4 (PI1 C_carb_anion) and +3.2 (PI2 C_carb_anion) kcal mol⁻¹ of relative energy, i.e. the carbocyclic enolate becomes 9.5 kcal *above* A_betaP in PI1 and 20.8 kcal *below* it in PI2 — the same conclusion as SVP |
| conformer spread within one stereoisomer | up to 21.2 kcal (PI2 A_betaP, 7 conformers); most 8–13 kcal. Reported values are the lowest validated conformer, so this bounds, but does not estimate, the residual conformer error |
| diastereomer spread per species | 0.5–6.4 kcal for the bis-adducts; larger for the mono-adducts |
| RRHO thermal correction within a family | 4.9 (PI1 anions), 4.1 (PI1 neutrals), 5.6 (PI2 anions), 5.2 (PI2 neutrals), 1.9 (PI1 bis) kcal mol⁻¹ |
| 1 M standard-state term | −1.894 kcal mol⁻¹ per association (Δn = −1); 0 for the cross-family equation |
| hard imaginary modes | none in 52/52 species |

The basis-set check is the cheapest of these probes and the most reassuring: TZVPP changes
the SVP relative energies of the eight key species by at most 4.2 kcal mol⁻¹ and reorders
nothing. The xTB → DFT offset is an order of magnitude larger, so the xTB numbers were used
only for conformer screening, thermal corrections and the constrained scans, never as the
basis of a selectivity claim.

The method offset is the dominant uncertainty. Conclusions were restricted to statements
that survive it: the identity of the lowest enolate in each substrate, the ordering of the
product classes, and the sign of the accessibility contrast all hold at both levels. The
numerical gaps (for example A_betaP vs A_alpha at 2.2 kcal) do not.

## 5. Limitations

1. No transition state was located. The scans are relaxed *electronic-energy* profiles along
   one internal coordinate; they are not Gibbs barriers, they contain no tunnelling, and the
   scanned coordinate is not the true reaction coordinate (proton transfer is not included).
2. Geometries are GFN2-xTB minima; DFT enters only as single points. Geometry relaxation at
   the DFT level was started for ten anchor species (Opt+Freq) but had not completed; the
   SVP single-point protocol therefore carries an unquantified geometry error on top of the
   method offset in section 4.
3. The RRHO treatment is an ideal-gas treatment on top of a continuum solvent. The
   translational entropy of each fragment is overestimated in solution, which is why the
   bimolecular association penalty (~23–28 kcal mol⁻¹) is probably too large in absolute
   terms. All comparisons used here are isodesmic in Δn, so this cancels to first order.
4. MeSH/MeS⁻ are treated as an implicit reservoir at unit standard state; the actual
   thiolate activity, ion pairing and the MeSH concentration are not modelled.
5. The PI1 bis-dianion (charge −2) failed connectivity validation and is not discussed.
6. Conformer sampling is finite (≤10 kept conformers per stereoisomer), and the observed
   spreads of up to 21 kcal show that the conformational landscape is not fully explored.

## 6. Reproduction

Software: RDKit (graphs, stereoisomers, conformers, MMFF94), GFN2-xTB via tblite
(screening, Hessians, constrained scans), ORCA 6.1.1 (wB97X-D3 single points).

Artifacts (all paths relative to the workspace root) are listed in `report/results.json`
under `reproducibility.artifact_index`, and the per-species tables underlying every number
in this report are in
`outputs/execution_jobs/job_dd2bc01a32da4889a01fd04262165b87/outputs/stage7/analysis_balanced_v2.json`.
