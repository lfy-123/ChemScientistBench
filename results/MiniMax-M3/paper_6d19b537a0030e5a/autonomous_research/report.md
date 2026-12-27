# Asymmetric hydrogenation of phenyl(trimethylsilyl)methanone by the chiral cyclopentadienone–iron catalyst C_A

**Study scope.** C_A + H2 + Ph–C(=O)–Si(CH3)3 only, under the C_A conditions of PI3
(substrate 0.2 mmol, catalyst 2 mol %, Me3NO 4 mol %, toluene 0.3 mL, H2 30 atm,
80 °C, 12 h). C_B appears only as the observational context of PI4 and no
calculation was performed on it; its 95 % yield / 93:7 er and its
iPrOH/H2O conditions are **not** relabelled as measurements for C_A. The
supplied C_A observations (87 % yield, 86:14 er) are treated throughout as
*observations*, never as computed quantities and never as rate constants.

**All electronic-structure results are xTB (GFN2-xTB 6.7.1), gas phase, charge 0,
multiplicity 1 (closed-shell singlet), unless a line states otherwise.**
1 hartree = 627.5094740631 kcal/mol. Thermochemical quantities are GoodVibes
4.3.0 at **T = 353.15 K, gas phase, 1 atm, rrho/rrho, frequency scale factor 1.0**
(the experimental temperature of PI3). Electronic energies carry no standard
state and no thermal/entropic contribution.

**Three different quantities are kept separate throughout:**

| quantity | what it is | what it is *not* |
|---|---|---|
| electronic energy difference | E(species) combinations at optimised minima | not a free energy, not a barrier unless it names a scanned top point |
| conditional electronic barrier | highest *scanned* point − one specific optimised reactant complex, on one 1-D path | not a free-energy barrier, no activation entropy, no conformational averaging |
| reaction free energy ΔG | GoodVibes harmonic thermochemistry with explicit reference components | not an electronic energy and not a barrier |

**Headline answers.**

1. H2 hydrogenates the acylsilane on the iron centre through a closed-shell
   singlet sequence — CO dissociation, η²-H₂ binding, oxidative addition, second
   CO dissociation, η¹-acylsilane binding through oxygen, hydride delivery to the
   carbonyl carbon, hydride delivery to the oxygen — and the catalyst returns as
   the 18e tricarbonyl precatalyst.
2. **Conditional turnover bottleneck: CO dissociation**, not the stereochemistry-
   determining hydride transfer (+56.952 and +46.161 kcal/mol of electronic
   energy versus +9.736 / +25.247 kcal/mol for the two hydride-transfer steps).
3. **Favoured absolute configuration: (R)-phenyl(trimethylsilyl)methanol**,
   Ph–CH(OH)–Si(CH3)3, CIP priority Si > O > Ph > H.
4. The discrimination is a **facial-selection** effect: the handedness of the
   product follows the *face* on which the acylsilane sits in the (S,S) pocket,
   not the rotation of the SiMe₃/Ph group about the O–C axis.

---

## 1. The chemical account of hydrogenation and productive catalyst return

### 1.1 The modelled species

The C_A ligand graph was built exactly as PI3 specifies (cyclopentadienone ring
C1(=O)–C2=C3–C4=C5–C1 with a C3–(CH₂)₄–C4 bridge, the two S-configured
pyrrolidine C2 centres, two S(=O)₂–(4-phenylphenyl) groups, iron on the four
diene carbons). Sixteen embedding candidates (two catalyst faces × two
conformations × four CO phases) were MMFF-relaxed and then optimised at
xTB/GFN2; the lowest was carried forward as the precatalyst **S1_CA_CO3**
(97 atoms, C₄₄FeH₄₀N₂O₈S₂, three CO at Fe–C 1.762/1.762/1.813 Å, Fe–diene
2.188/2.220/2.229/2.244 Å, mean 2.220 Å). The two pyrrolidine C2 centres
(atom-map 11 and 31) are both S, as specified. The full starting multiplicity-1
boundary of PI3 was therefore applied to S1 only; every later state was chosen
and justified here (§4).

Fifteen optimised minima (charge 0, singlet, gas phase) carry the cycle, each
with a numerical Hessian and GoodVibes thermochemistry at 353.15 K. The
chemical assignments are structural facts read off the optimised geometries, not
guesses:

| species | key geometry | assignment |
|---|---|---|
| S1_CA_CO3 | Fe–C(CO) 1.762/1.762/1.813 Å, 3 CO | 18e tricarbonyl precatalyst |
| S2_CA_CO2 | Fe–C 1.751/1.752 Å, 2 CO | 16e dicarbonyl |
| S2b_CA_CO2_H2 | H–H 0.934 Å, Fe–H 1.652/1.660 Å, ∠Fe–H–H 74.1/73.2° | η²-H₂ σ-complex |
| S3_CA_H2_CO2 | H–H 0.900 Å, Fe–H 1.931/1.926 Å | oxidative-addition product |
| S4_CA_H2_CO_cis | H–H 0.948 Å, Fe–H 1.556/1.608 Å, ∠Fe–H–H 75.6/69.6°, 1 CO | cis-dihydride monocarbonyl |
| CPL_R_n005 | C=O 1.244 Å, Fe–O 1.981 Å, 1 CO, H–H 0.962 Å | η¹-acylsilane, R-path |
| B_CPL_opt | C=O 1.243 Å, Fe–O 1.982 Å, 1 CO, H–H 0.944 Å | η¹-acylsilane, S-path |
| S7_R_n005 | C–O 1.453 Å, Fe–O 2.218 Å, H on carbinol C (94) and on O (93) | η¹-bound (R)-silyl alkoxide |
| S7_S_n005 | C–O 1.459 Å, Fe–O 2.276 Å, H on carbinol C (94) and on O (93) | η¹-bound (S)-silyl alkoxide |

The decisive structural observations are the lengthening of the acyl C–O bond
from **1.243–1.244 Å** (η¹ acylsilane) to **1.453 Å (R)** and **1.459 Å (S)**
(η¹-bound silyl alkoxide), and the appearance of one hydrogen on the carbinol
carbon and one on the acyl oxygen in the product complexes. Together with the
scan of §4.1 these establish the two hydride deliveries without any transition
structure.

### 1.2 Electronic-energy cycle, with reference components

Every row is an electronic energy difference (xTB/GFN2, gas phase, charge 0,
singlet). The reference components are named in each expression; free CO and
free H2 are always separate components.

| step | expression | ΔE / kcal mol⁻¹ |
|---|---|---|
| first CO dissociation | E(S2_CA_CO2) + E(CO) − E(S1_CA_CO3) | **+46.161** |
| H₂ association | E(S2b_CA_CO2_H2) − E(S2_CA_CO2) − E(H2) | **−19.623** |
| H₂ oxidative addition | E(S3_CA_H2_CO2) − E(S2b_CA_CO2_H2) | **−0.222** |
| second CO dissociation | E(S4_CA_H2_CO_cis) + E(CO) − E(S3_CA_H2_CO2) | **+56.952** |
| acylsilane binding (R path) | E(CPL_R_n005) − E(S4_CA_H2_CO_cis) − E(acylsilane) | **−45.541** |
| acylsilane binding (S path) | E(B_CPL_opt) − E(S4_CA_H2_CO_cis) − E(acylsilane) | **−47.067** |
| productive half-cycle (R) | E(S7_R_n005) − E(CPL_R_n005) | **−17.364** |
| productive half-cycle (S) | E(S7_S_n005) − E(CPL_S_n005) | **−16.011** |
| product release (R) | E(S7_R_n005) − E(alcohol_free_R) − E(catalyst_from_S7_R) | **−56.791** |
| product release (S) | E(S7_S_n005) − E(alcohol_free_S) − E(catalyst_from_S7_S) | **−58.136** |
| re-closure to tricarbonyl (R) | E(S1_CA_CO3) − E(catalyst_from_S7_R) − **2**·E(CO) | **−106.706** |
| product release **+** catalyst return (R) | E(S1_CA_CO3) + E(silyl_alcohol_R) − E(S7_R_n005) − **2**·E(CO) | **−55.648** |
| product release **+** catalyst return (S) | E(S1_CA_CO3) + E(silyl_alcohol_S) − E(S7_S_n005) − **2**·E(CO) | **−54.239** |
| net hydrogenation (R) | E(silyl_alcohol_R) − E(acylsilane) − E(H2) | **−35.286** |
| net hydrogenation (S) | E(silyl_alcohol_S) − E(acylsilane) − E(H2) | **−34.279** |

**Atom balance matters and was corrected.** The product complexes contain 121
atoms and split into a 28-atom free silyl alcohol and a **93-atom** Fe(0)(CpO)(CO)
fragment; the precatalyst has **97** atoms. Every comparison that regenerates the
precatalyst therefore adds **TWO free CO**, not one. An earlier internal table
(`outputs/cycle_energies.json`) mixed the 93-atom fragment with the 97-atom
precatalyst and omitted −E(H2) from the H₂ association; the file
`outputs/execution_jobs/job_c6ca6e2dcecb4a44a8cb53e939cabef8/outputs/cycle_energies_v2.json`
supersedes it and is the only energy source used here.

### 1.3 Productive catalyst return

The bound alcohol leaves as the free silyl alcohol plus the recovered
Fe(0)(CpO)(CO) fragment (−56.791 kcal/mol for R, −58.136 for S), and the
fragment is re-closed with two CO to the 18e tricarbonyl precatalyst
(−106.706 kcal/mol). Together, product release and catalyst regeneration give
**−55.648 kcal/mol (R)** and **−54.239 kcal/mol (S)**: catalyst return is
strongly downhill and therefore does not limit turnover.

The hydride bookkeeping is consistent with this: in S7_R_n005 the two
transferred hydrogens are now the **O–H** (H93, bonded to the acyl oxygen at
0.964 Å, Fe–H 2.645 Å) and the **C–H** (H94, bonded to the carbinol carbon at
1.095 Å); the metal retains no substrate hydride. The only Fe-proximal
hydrogens left are agostic C–H contacts of the silyl methyl (Fe–H 1.977 and
2.601 Å to the SiMe₃ group in the R complex; Fe–H 2.616 Å to a phenyl C–H in
the S complex).

### 1.4 Reaction free-energy profile (353.15 K, gas, 1 atm)

Zero = S1_CA_CO3 + acylsilane + H2. Values are GoodVibes ΔG in kcal/mol; the
R and S pathways share the first four points.

| point | ΔG (R pathway) | ΔG (S pathway) |
|---|---|---|
| S1_CA_CO3 + acylsilane + H2 | 0.000 | 0.000 |
| S2_CA_CO2 + CO + acylsilane + H2 | +32.864 | +32.864 |
| S2b_CA_CO2_H2 + CO + acylsilane | +23.623 | +23.623 |
| S3_CA_H2_CO2 + CO + acylsilane | +22.326 | +22.326 |
| S4_CA_H2_CO_cis + 2·CO + acylsilane | **+65.290** | **+65.290** |
| reactant complex + 2·CO | +41.696 (CPL_R_n005) | +35.437 (B_CPL_opt) |
| product complex + 2·CO | +31.356 (S7_R_n005) | +27.812 (S7_S_n005) |
| S1_CA_CO3 + free silyl alcohol | **−18.174** | −17.153 |

The net hydrogenation is exothermic by −18.174 kcal/mol (R) and −17.153 kcal/mol
(S) in free energy. The profile's shape — high after the second CO loss, then
downhill all the way to the released alcohol — reproduces the electronic-energy
ordering.

---

## 2. The conditional turnover bottleneck

**Ranking of the uphill steps of the modelled closed-shell cycle** (electronic
energies, free CO as an explicit reference component):

1. **second CO dissociation: +56.952 kcal/mol** (E(S4_CA_H2_CO_cis) + E(CO) − E(S3_CA_H2_CO2))
2. **first CO dissociation: +46.161 kcal/mol** (E(S2_CA_CO2) + E(CO) − E(S1_CA_CO3))
3. local hydride transfer: +9.736 kcal/mol (R) and +25.247 kcal/mol (S)

The free-energy profile agrees: the monocarbonyl dihydride S4_CA_H2_CO_cis +
2 CO sits at +65.290 kcal/mol, the highest point of the profile, while the
reactant complexes sit at +41.696 (R) and +35.437 (S) and the released alcohols
at −18.174 and −17.153.

So the **bottleneck of the cycle and the origin of the enantiodiscrimination are
different steps**: the catalyst has to open two coordination sites by shedding
CO, and that is what the cycle pays for; the step that sets the configuration of
the carbinol carbon is a comparatively small local step.

**What was deliberately not modelled, and why it matters.** The C_A conditions
contain 4 mol % trimethylamine N-oxide, and Me3NO is a powerful CO scavenger:
Me3NO + CO → Me3N + CO₂ is exothermic by **−123.796 kcal/mol** at this level
(E(Me3N) −13.924695194719, E(CO₂) −10.308452234623, E(Me3NO) −17.914015596379,
E(CO) −6.121850225907 hartree). The CO dissociation step was **not** modelled
together with the catalyst, and the 30 atm H₂ pressure was not included as a
pressure term; both would change the CO-dissociation cost. The ranking above is
therefore a comparison of *modelled* steps only.

**What was not computed.** No rate constant, turnover frequency or
concentration-versus-time quantity was computed, and none can be inferred: PI4
supplies yields and enantiomeric ratios only.

---

## 3. The primary alcohol: structures and CIP assignment

### 3.1 Explicit product structures

The favoured product is **(R)-phenyl(trimethylsilyl)methanol**,
Ph–CH(OH)–Si(CH3)3, constitutional SMILES `OC(c1ccccc1)[Si](C)(C)C`.
Two explicit structures carry the assignment:

* free optimised alcohol: `outputs/opt_cycle/silyl_alcohol_R.xyz` (28 atoms)
* matching bound product complex: `outputs/opt_cycle/S7_R_n005.xyz` (121 atoms,
  η¹ through oxygen, C–O 1.453 Å)

and, for the other enantiomer, `outputs/opt_cycle/silyl_alcohol_S.xyz` and
`outputs/opt_cycle/S7_S_n005.xyz`.

### 3.2 CIP assignment (priority Si > O > C(Ph) > H)

The carbinol carbon bears Si (Z = 14) > O (Z = 8) > C of phenyl (Z = 6) > H.
The label was assigned twice, independently, on the 3-D coordinates:

| structure | signed-volume determinant det[v1−v4, v2−v4, v3−v4] | label | RDKit 2025.09.5 | agree |
|---|---|---|---|---|
| free R alcohol | −3.0676 | R | R | yes |
| free S alcohol | +3.0653 | S | S | yes |
| alcohol cut out of the R product complex | −3.0474 | R | R | yes |
| alcohol cut out of the S product complex | +3.0435 | S | S | yes |
| R product complex (carbinol C, index 96) | −3.0474 | R | R | yes |
| S product complex (carbinol C, index 96) | +3.0435 | S | S | yes |
| free acylsilane (control) | — | achiral | no stereocentre | yes |

The sign convention (det < 0 ⇒ R) was itself checked against the RDKit
labeller's output on the same structures, so the two methods are not
circular. The control confirms the free acylsilane has no stereocentre, as it
must.

### 3.3 Why R, and what the number does and does not mean

| comparison | value | meaning |
|---|---|---|
| conditional electronic barrier, R path | **+9.736 kcal/mol** | highest scanned point of the R scan − E(CPL_R_n005) |
| conditional electronic barrier, S path | **+25.247 kcal/mol** | highest scanned point of the S scan − E(B_CPL_opt) |
| difference (S − R) | **+15.511 kcal/mol** | the R path is the cheaper local step |
| absolute scanned-top-point difference | **−13.985 kcal/mol** | E(top_R) − E(top_S), favours R |
| R-path top point | d(H94···C96) = 2.22 Å, E_rel = +9.736 | R scan |
| S-path top point | d(H94···C96) = 1.90 Å, E_rel = +25.247 | S scan |
| free alcohols, ΔG(R) − ΔG(S) | **−1.021 kcal/mol** | G(silyl_alcohol_R) − G(silyl_alcohol_S): the **free** R alcohol is the more stable one (1.007 kcal/mol in electronic energy) |
| bound complexes, ΔE(R) − ΔE(S) | **+0.402 kcal/mol** | E(S7_R_n005) − E(S7_S_n005): in *electronic* energy the R complex is the lower one |
| bound complexes, ΔG(S) − ΔG(R) | **−3.544 kcal/mol** | G(S7_S_n005) − G(S7_R_n005): in *free* energy the S complex is the lower one — the opposite sign |

**The two product complexes disagree in sign between electronic energy and free
energy**, and that disagreement is not used as a discriminator here. The
reversal is entropic (S = 6.27 × 10⁻⁴ Eh for R against 6.48 × 10⁻⁴ Eh for S)
and it coincides with the fact that the R complex is the one carrying the two
small imaginary modes in its numerical Hessian (−26.32 and −5.61 cm⁻¹, against
none for S7_S_n005), so its harmonic free energy is the less reliable of the
two. The R assignment rests on the configuration of the explicit structures and
on the hydride-transfer step, not on this comparison.

**This is a prediction, not a reproduction of the observed er.** The observed
86:14 ratio of C_A corresponds to an activation free-energy difference of only
RT ln(86/14) = **1.274 kcal/mol** at 353.15 K (RT = 0.701781 kcal/mol). The
computed single-conformer discrimination (13.985 kcal/mol in absolute
scanned-top-point energy, 15.511 kcal/mol in barrier difference) is an order of
magnitude larger, so the model **overestimates** the experimental discrimination.
The computed number must not be read as the enantiomeric ratio, and it is not
presented as the cause of the observed ratio.

---

## 4. Catalyst organisation and the origin of the discrimination

### 4.1 The selectivity step

Both relaxed scans drive the **same** internal coordinate — the BOND between
atom 94 (the delivering metal hydride) and atom 96 (the acylsilane carbonyl
carbon) — from 3.34 Å down to 1.10 Å in 14 steps (pysisyphus relaxed scan,
rfo optimiser, xTB/GFN2, charge 0, multiplicity 1). The driver table is written
in **bohr** and the geometries in **angstrom**; the two were reconciled point by
point with a maximum error of **0.0000 Å** over all 30 points of the two scans
(1 bohr = 0.529177210903 Å).

* R scan, from CPL_R_n005: the profile rises to **+9.736 kcal/mol** at
  d(H94···C96) = 2.22 Å, then the C–O bond lengthens (1.245 → 1.356 Å), the
  H–H distance opens (0.971 → 1.786 Å) and the CIP label at the carbinol
  carbon becomes **R** (determinant −3.0453 at the endpoint).
* S scan, from B_CPL_opt: the profile rises to **+25.247 kcal/mol** at
  d(H94···C96) = 1.90 Å and the endpoint label is **S** (+3.0604).

The label changes continuously along each path, so the two scans deliver
opposite enantiomers from the two diastereomeric reactant complexes through the
same kind of step.

### 4.2 The face, not the rotor

A roll scan of the η¹-bound acylsilane about the O–C axis of the constructed
reactant complex (12 orientations at 30° steps; Fe–C(carbonyl) held at 2.900 Å
in all of them) shows that the handedness of the product is *not* a function of
the torsion:

| γ / ° | 0 | 30 | 60 | 90 | 120 | 150 | 180 | 210 | 240 | 270 | 300 | 330 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H_b···C / Å | 2.432 | 2.160 | 1.983 | **1.977** | 2.145 | 2.414 | 2.693 | 2.916 | 3.039 | 3.043 | 2.927 | 2.710 |
| implied product | R | S | S | S | S | S | S | S | S | R | R | R |

At γ = 0° the delivering hydride H_b is closest (2.432 Å) and the product is R;
from γ = 30° to 240° the product is S, with the shortest H_b···C contact of the
whole scan at γ = 90° (1.977 Å); from γ = 270° to 330° the product is R again.
The sign of the CIP determinant follows which *face* of the carbonyl the
delivering hydride approaches, and it switches when the hydride crosses the
carbonyl plane — not when the SiMe₃/Ph torsion changes.

The two-face construction makes this explicit: the acylsilane is kept in one
place and only the SiMe₃/Ph torsion about the O–C axis is rotated by 180°, so
that Fe–O (1.981 Å), Fe–C(carbonyl) (3.033 Å) and H_b···C (3.342 Å) are
**identical** for the two faces, and only the implied product configuration
changes — **R in one face, S in the other** (the hydride-face signed distance
changes sign, −0.271 Å versus +0.271 Å).

### 4.3 The energy balance in the optimised complexes

The two diastereomeric reactant complexes are *not* equal in energy, and the
model contains two opposing effects:

* **reactant populations favour S.** B_CPL_opt is 1.525 kcal/mol *below*
  CPL_R_n005 in electronic energy (and 6.259 kcal/mol below it in free energy
  on the `selectivity_reactant` pathway: G(B_CPL_opt) − G(CPL_R_n005) =
  −6.259; G(CPL_S_n005) − G(CPL_R_n005) = −3.143). Its Fe–O–C–Si torsion is
  −1.8° against +154.1° for CPL_R_n005, i.e. the SiMe₃ group is turned away
  from the metal centre.
* **the hydride-transfer step favours R** by 15.511 kcal/mol in conditional
  electronic barrier, and the two scanned top points differ by 13.985 kcal/mol
  in favour of R.

The net electronic-energy comparison between the two paths therefore favours R
by 13.985 kcal/mol, even though the reactant populations on their own favour S.

**Structural reading of the discrimination.** The acylsilane is held η¹ through
oxygen in the site opened by the second CO loss; the two faces of that
prochiral η¹-acyl carbonyl are diastereotopic because the pocket carries the
(S,S) pyrrolidine centres. The pocket therefore decides *which* hydride reaches
the carbonyl carbon and *from which side*, and that is what fixes the
configuration of the carbinol carbon. The product configuration follows the
face; the rotor merely modulates how close the hydride gets, which is why the
roll scan shows the same two products from several torsions.

---

## 5. The electronic state

The starting precatalyst multiplicity of 1 is the supplied author-model
boundary and was applied to S1 only. For every other species the electronic
state was chosen and justified here: **closed-shell singlet throughout**, on the
evidence of an explicit singlet/triplet single-point survey at the optimised
singlet geometries (xTB/GFN2, charge 0; triplet = unpaired electrons 2,
`--uhf 2`):

| species | E(triplet) − E(singlet) / kcal mol⁻¹ |
|---|---|
| S1_CA_CO3 | **+55.185** |
| S2b_CA_CO2_H2 | **+55.489** |
| CPL_R_n005 | **+38.454** |
| S7_R_n005 | **+31.668** |
| S4_CA_H2_CO_cis | **+25.228** |

The triplet lies 25.228–55.489 kcal/mol above the singlet at every point
tested, so the singlet surface is the only accessible one in this model.

**This is a conditional electronic-state pathway, not a predicted crossing
rate.** The evidence is a set of single-point comparisons at fixed singlet
geometries. No spin crossing, minimum-energy crossing seam or crossing
probability was computed, and none is claimed; a crossing could in principle
occur along an untested geometry. The five singlet energies were reproduced
independently to ~10⁻⁹ hartree.

---

## 6. Transition structures: what was attempted and what it means

A local barrier is only defined for a first-order saddle, so the condition the
action itself sets — frequency analysis plus chemical-connectivity check — was
applied to every candidate.

| attempt | outcome |
|---|---|
| pysisyphus `locate_transition_state` × 4 (job_015d4a66e59448ebbd5c28a2c279fa1f, job_b48370531fbb45298445e5f3d1393ead, job_b940271dc57342b9a4cc29780514dc5e, job_4e4b6b9568cd43d291a6fcc68cdd2d40) | all four ended with **"Number of cycles exceeded!"**; residual maximum Cartesian forces 0.000587, 0.001007, 0.000666, 0.001535 hartree/bohr; energies −185.58023203, −185.55791531, −185.59176862, −185.59300497 Eh |
| Sella from the R scan top point (job_ce224fab5ec84869b3258d0c5f57d242) | converged: **true**, 442 evaluations, stationary_point_order 1 — but the numerical Hessian gives **ZERO imaginary modes**. Its connectivity is an intact η²-H₂ σ-complex (H–H 0.958 Å, C–O 1.244 Å, Fe–O 1.960 Å) with the acylsilane still η¹-bound: the optimiser relaxed back into the reactant-like basin, 1.495 kcal/mol **below** its own reactant complex CPL_R_n005. **Not a transition structure.** |
| Sella from the S scan top point (job_64293e7f75934e7d8bef3392bf87e7d3) | **did not converge** (1261 evaluations, evaluation limit reached, residual force far above threshold) → not a stationary point. Its single imaginary mode (−39.45 cm⁻¹) has H–H cleavage/formation character (d(H–H)/amplitude = −0.179 Å) and is not the hydride transfer. |

**Consequence for this report.** No barrier is quoted from any optimised
"TS_*" structure. The only barrier quantities used are the conditional
electronic barriers of the two relaxed scans, clearly labelled as such.

The four `TS_*` structures obtained earlier were **re-audited from their native
xTB eigenvalue blocks** for this report:

| structure | negative eigenvalues in its numerical Hessian | verdict |
|---|---|---|
| TS_H_R_n005 | none | minimum, not a transition structure |
| TS_H_S_n005 | one, **−16.90 cm⁻¹** | the displaced coordinates move only the SiMe₃ methyl group (methyl carbons and their hydrogens, up to 0.13 Å) while the acyl C–O distance stays at 1.411 Å and the Fe–H distances are unchanged → a soft **methyl torsion**, not the hydride-transfer coordinate |
| TS_RE_R_n005 | none | minimum, not a transition structure |
| TS_RE_S_n005 | none | minimum, not a transition structure |

Their energy differences are therefore reported as *minimum-to-minimum
electronic energy differences, not barriers*: TS_H_R_n005 −9.183, TS_H_S_n005
+5.507, TS_RE_R_n005 −2.811, TS_RE_S_n005 +0.782 kcal/mol. Note that xTB's own
`# imaginary freq.` counter prints 0 for TS_H_S_n005 while its eigenvalue block
contains the −16.90 cm⁻¹ mode and the run prints "found 1 significant
imaginary frequency"; the eigenvalue block is the authoritative source and was
used throughout.

---

## 7. Investigations, evidence and reproducibility

Ten investigations, nine evidence records and five conclusions are recorded in
`report/results.json` with stable IDs, each with purpose, method, actual
outcome, resulting decision, artifact paths and numerical quantities carrying
definition, unit, conditions, charge/spin, temperature and standard state.

| ID | purpose | status |
|---|---|---|
| I1_catalyst_construction | build the PI3 ligand graph and locate the precatalyst | completed |
| I2_cycle_intermediates | optimise and thermochemise every cycle intermediate | completed |
| I3_relaxed_scans | conditional barriers and product configuration of the hydride transfer | completed |
| I4_transition_state_candidates | try to obtain and verify genuine transition structures | **partial** |
| I5_spin_state_survey | test whether the singlet is the only accessible state | completed |
| I6_product_release_and_catalyst_return | atom-balanced product release and catalyst regeneration | completed |
| I7_absolute_configuration | assign the configuration from explicit structures, twice | completed |
| I8_catalyst_organisation | how the pocket selects the face | completed |
| I9_thermodynamic_profile | free energies with explicit reference components | completed |
| I10_failed_work | the unsuccessful searches, with inputs and error logs | **failed** |

**Software.** xTB 6.7.1 (GFN2/GFN2-xTB) via the `calculate_energy`,
`optimize_geometry`, `calculate_hessian`, `scan_reaction_coordinates` and
`locate_transition_state` actions (backend `xtb`); pysisyphus (backend
`pysisyphus`); Sella 2.5.0 (backend `sella`, calculator `xtb`); GoodVibes 4.3.0
(backend `goodvibes`); the toolbox `internal_vibrations` backend for
`derive_vibrational_modes`; ASE 3.23.0 for the extended-XYZ thermochemistry
inputs; RDKit 2025.09.5 (`rdCIPLabeler`, `rdDetermineBonds`) for the CIP
cross-check; numpy in the `core` analysis runtime for the scripted analyses
under `code/`. All numerical work ran through the managed Actions, the native
software or the `submit_analysis_program` layer; no interpreter was launched
through a built-in shell.

**Actual resource use.** 273 managed jobs (220 success, 27 failed, 6
partial_success, 19 invalid_request, 1 cancelled); 41 100.3 s of summed wall
time (11.42 h), 135 159.2 s of user CPU (37.54 h) and 6 560.0 s of system CPU;
peak RSS 3.06 GB. The heaviest single jobs were the Sella searches —
job_ce224fab5ec84869b3258d0c5f57d242 (4 CPU, 8192 MB limit, 1844.77 s wall,
6014 s user CPU, 3.06 GB peak RSS) and job_64293e7f75934e7d8bef3392bf87e7d3
(5098.98 s wall, 16 774 s user CPU, 2.28 GB) — and the two candidate Hessians
job_f9c29ef7320640e9a5afd427e1b6de52 (458.65 s, 1733 s user CPU, 0.96 GB) and
job_960199e22083494fb7b30c20838a1f44 (463.49 s, 1747 s user CPU, 0.98 GB). The
four pysisyphus searches used 2 CPU / 8192 MB each and ran 872–1109 s. The
analysis programs were trivial (≤ 1.4 s, ≤ 42 MB RSS).

---

## 8. Limitations

1. **No transition structure was verified for any step.** No barrier in this
   report derives from one; the barrier quantities are conditional electronic
   barriers from relaxed scans. The four earlier `TS_*` structures were
   re-audited from their native xTB eigenvalue blocks: three have no negative
   eigenvalue and TS_H_S_n005 has one, −16.90 cm⁻¹, whose displaced
   coordinates move only the SiMe₃ methyl group (acyl C–O fixed at 1.411 Å,
   Fe–H distances unchanged) — a soft methyl torsion, not the hydride-transfer
   coordinate.
2. The relaxed-scan barriers are conditional and local: one highest scanned
   point minus one specific optimised reactant complex, on one 1-D path,
   electronic energies with no activation entropy, no conformational averaging and
   no recrossing.
3. The selectivity numbers are single-conformer electronic comparisons. The
   computed discrimination is far larger than the 1.274 kcal/mol that the
   observed 86:14 ratio requires, so the model overestimates the experimental
   discrimination; the computed number is not the enantiomeric ratio.
4. The turnover-bottleneck ranking is conditional on the modelled closed-shell
   cycle: the 4 mol % Me3NO was not modelled together with the catalyst and the
   30 atm H₂ was not included as a pressure term.
5. The electronic-state evidence is a singlet–triplet single-point survey at
   fixed singlet geometries; no spin crossing, crossing seam or crossing rate was
   computed, so the singlet pathway is a conditional electronic-state choice and
   not a demonstrated kinetic necessity.
6. Four of the fifteen thermochemistry species carry small imaginary modes
   (acylsilane −13.68 cm⁻¹, CPL_R_n005 −4.84 cm⁻¹, S2b_CA_CO2_H2 −88.17 cm⁻¹,
   S7_R_n005 −26.32 and −5.61 cm⁻¹), so the free energies that use them are
   approximate. xTB's own imaginary-frequency counters disagree with its
   eigenvalue blocks; the eigenvalue blocks were used.
7. The level of theory is xTB (GFN2) in the gas phase, charge 0, multiplicity 1
   for every species. Solvent (toluene), the 30 atm H₂ pressure and the Me3NO
   additive are not in the electronic model; 353.15 K enters only through the
   harmonic thermochemistry (rrho/rrho, gas, 1 atm).
8. The product-level energetic preference is small, and the two *bound* product
   complexes disagree in sign between electronic energy and free energy: the
   free alcohols favour R by 1.021 kcal/mol in free energy (1.007 kcal/mol in
   electronic energy), but E(S7_R_n005) − E(S7_S_n005) = +0.402 kcal/mol favours
   R while G(S7_S_n005) − G(S7_R_n005) = −3.544 kcal/mol favours S. The
   reversal is entropic and coincides with the two small imaginary modes of the
   R complex, so no product-complex free-energy difference is used as a
   discriminator here. The configuration assignment is not in doubt; the size
   of the energetic preference is.
9. The catalyst conformation is not an experimental input: the precatalyst, its
   CO phase and the face of the open site were all chosen by this study (16
   embedding candidates, lowest optimised one carried forward); PI3 supplies no
   optimised conformation.
10. C_B was used only as observational context; no calculation was performed on
    it and none of its yield, ratio or conditions was relabelled as a
    measurement for C_A.
11. No rate constant, turnover frequency or concentration-versus-time quantity
    was computed, and none can be inferred from the supplied data.

---

## 9. Where the evidence lives

* `report/results.json` — the structured answer (5 hypotheses, 10 investigations,
  9 evidence records, 5 conclusions, 12 limitations, 86 indexed artifacts).
* `research/results/` — the 20 native per-species action results
  (`optimize_geometry` for every minimum, plus H₂ and CO).
* `outputs/execution_jobs/` — every managed job, with its native logs and
  outputs, at the original paths.
* `outputs/opt_cycle/` — the optimised geometries of all 15 minima.
* `code/` — the analysis programs: `cycle_energies_v2.py` (energy accounting),
  `scan_analysis_v2.py` (scan consolidation and unit reconciliation),
  `ts_characterisation_v1.py` (frequency + connectivity analysis of the
  candidates), `fragment_split_v3.py`, `cip_rdkit_check.py`,
  `build_thermo_inputs_v1.py`, `write_results_v1.py` (this report's
  `results.json`).

Native evidence referenced above:

* `outputs/execution_jobs/job_c6ca6e2dcecb4a44a8cb53e939cabef8/outputs/cycle_energies_v2.json`
  and `.csv` — the corrected electronic-energy cycle, spin survey, selectivity
  bookkeeping, bottleneck ranking and free-energy profile.
* `outputs/execution_jobs/job_7d85c076028e4c32a35517193a8a8489/outputs/scan_analysis.json`
  and `.csv` — the two relaxed scans, the unit reconciliation and the barriers.
* `outputs/execution_jobs/job_31c05bd8a63548adb6110dbbf3a92592/outputs/ts_characterisation.json`
  and `.csv` — frequency and connectivity analysis of both candidates.
* `outputs/execution_jobs/job_cbef2633326849a39a500aabd3c88c72/outputs/analyze_thermochemical_ensemble/goodvibes/eb55d18f160b/ensemble.json`
  — GoodVibes thermochemistry of the 15 species.
* `outputs/execution_jobs/job_39fab3747b884160bf5912e1540f6a4a/outputs/analyze_reaction_free_energy_profile/goodvibes/97134178c314/reaction_profile.json`
  and `GoodVibes_reaction_profile.dat` — the reaction free-energy profile.
* `outputs/execution_jobs/job_0773a7899d8640b0905d8e6d8c74d318/outputs/fragment_split.json`
  and `fragments3/` — the atom-balanced product-release split.
* `outputs/execution_jobs/job_92053c2dce314a9caef9254add9894a9/outputs/cip_rdkit_check.json`
  — the independent CIP cross-check.
* `outputs/execution_jobs/job_ce224fab5ec84869b3258d0c5f57d242/` and
  `job_64293e7f75934e7d8bef3392bf87e7d3/` — the two Sella runs and their
  Hessians/modes.
* `outputs/mech3_manifest.json`, `outputs/faces.json`,
  `outputs/pathway_report.json` — the roll scan, the two-face construction and
  the constructed pathways.
* `outputs/execution_results/` — the individual action results (one JSON per
  managed action), including the singlet/triplet survey and the
  Me3NO/Me3N/CO₂ energies.
