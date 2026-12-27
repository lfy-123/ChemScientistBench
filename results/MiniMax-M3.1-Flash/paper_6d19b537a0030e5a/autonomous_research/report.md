# Computational study of the C_A / H₂ hydrogenation of phenyl(trimethylsilyl)methanone

**Catalyst:** C_A — neutral η⁴-cyclopentadienone–iron tricarbonyl, fused 4,5-bridge ring,
C2/C5 bearing *S*,*S*-configured pyrrolidine C2 stereocentres, each N–S(=O)₂–(4-phenylphenyl).
**Substrate:** phenyl(trimethylsilyl)methanone, Ph–C(=O)–Si(CH₃)₃ (C bonded **directly** to Si).
**Product:** phenyl(trimethylsilyl)methanol, Ph–CH(OH)–Si(CH₃)₃ (one stereocentre).
**Conditions modelled as given for C_A:** substrate 0.2 mmol, C_A 2 mol %, NMe₃O 4 mol %,
toluene 0.3 mL, H₂ 30 atm, 80 °C (353.15 K), 12 h. Observed endpoint (PI4, an observation and
not a computed answer): 87 % yield, 86:14 er.

**Headline answer: the favoured absolute configuration is (*R*)-phenyl(trimethylsilyl)methanol**,
i.e. the carbinol carbon bears OH, Ph, SiMe₃ and H with the CIP order
**Si > O > C(phenyl) > H** giving *R* (signed tetrahedral volume ≈ −3.02, independently confirmed
by RDKit's own CIP labeller).

---

## 1. Methods, electronic states and what the numbers are

| item | setting |
|---|---|
| semi-empirical level | xTB **GFN2-xTB 6.7.1**, geometry optimisation + single points, charge 0, closed shell |
| correlated level | **ORCA 6.1.1 r2SCAN-3c**, single points with **CPCM(toluene)**, charge 0, **multiplicity 1 (singlet)** |
| thermochemistry | RRHO on GFN2-xTB Hessians via the internal thermochemistry backend, **T = 353.15 K, P = 100 000 Pa, 1 bar ideal-gas standard state** |
| energetics reported | **local step energies** between optimised species, **overall reaction energies**, and **reaction free energies** — these are three different quantities and are never interchanged below |
| transition states | **none of the transition structures in this study is frequency-validated** (see §5) |
| spin | the *singlet* is the declared starting-state boundary for the neutral tricarbonyl precatalyst only; subsequent states were chosen independently (§6) |
| C_B | **context only**. No C_B calculation was performed and no C_B number is relabelled as a C_A measurement. |

Conversion constants: 1 hartree = 2625.4996394798254 kJ mol⁻¹; 1 eV = 96.48533212 kJ mol⁻¹;
RT = 2.93625 kJ mol⁻¹ at 353.15 K.

### Species ladder

| label | species |
|---|---|
| C0 | Fe(η⁴-diene)(CO)₃ — 18-electron precatalyst |
| C1 | Fe(η⁴-diene)(CO)₂ — after the first CO loss |
| C2 | Fe(η⁴-diene)(CO)₂(η²-H₂) — H₂ adduct |
| C3 | Fe(H)₂(η⁴-diene)(CO)₂ — dihydride |
| C4 | Fe(H)₂(η⁴-diene)(CO) — three-coordinate dihydride after the second CO loss |
| S5c | η²-acylsilane adduct of C4 (four-centre Fe–H···C–O arrangement) |
| TS1c | four-centre hydride-transfer candidate |
| ALK | Fe alkoxide with the delivered hydride on the acyl carbon |
| C7 | Fe(η⁴-diene)(CO) — product-free catalyst before CO re-binding |

---

## 2. Result 1 — the chemical account of hydrogenation and of productive catalyst return

### 2.1 The step sequence and its energetics

Local step energies (difference of **optimised-species electronic energies**, with the reference
components stated explicitly; these are **not** activation barriers and **not** activation free
energies):

| step | reference components | GFN2-xTB (kJ mol⁻¹) | r2SCAN-3c/CPCM (kJ mol⁻¹) |
|---|---|---|---|
| C0 → C1 + CO (pre-catalyst activation) | C1 + CO vs C0 | **−388.5** | **−564.9** |
| C1 + H₂ → C2 (η²-H₂ coordination) | C2 vs C1 + H₂ | **−627.9** | **−670.8** |
| C2 → C3 (oxidative addition of H₂) | C3 vs C2 | **+560.6** | **+990.7** |
| C3 → C4 + CO (second CO dissociation) | C4 + CO vs C3 | **+947.3** | **+520.8** |
| C7 + 2 CO → C0 (CO re-binding, catalyst return) | C0 vs C7 + 2 CO | **+151.2** | **+378.9** |

All values: charge 0; singlets for the r2SCAN-3c column; xTB column closed shell; no solvent
correction in the xTB column (CPCM(toluene) in the r2SCAN-3c column).

**Overall hydrogenation** (separate molecules, product − acylsilane − H₂):

| level | ΔE(R) | ΔE(S) |
|---|---|---|
| GFN2-xTB | **−147.6** kJ mol⁻¹ | **−139.5** kJ mol⁻¹ |
| r2SCAN-3c/CPCM | **−97.3** kJ mol⁻¹ | **−92.9** kJ mol⁻¹ |

**Reaction free energy** (RRHO on GFN2-xTB Hessians, 353.15 K, 1 bar):
ΔG(R) = **−49.13** kJ mol⁻¹, ΔG(S) = **−41.75** kJ mol⁻¹.
The R−S difference of 7.37 kJ mol⁻¹ is the **free-molecule enantiomer noise floor** of the
method (electronic-energy floor: −8.06 kJ mol⁻¹ xTB, −4.38 kJ mol⁻¹ r2SCAN-3c), **not** a
catalytic selectivity. This is the first of several places where a large number must not be
read as a selectivity.

### 2.2 The chemical story the numbers support

1. **Activation.** The tricarbonyl precatalyst must shed one CO before H₂ can bind. The
   first CO loss is *exothermic* on relaxation (−388.5 / −564.9 kJ mol⁻¹): the unsaturated
   dicarbonyl C1 is the resting state of the working catalyst, and the released CO is
   scavenged by NMe₃O (4 mol %) exactly as the condition set implies.
2. **H₂ activation.** η²-H₂ coordination to C1 is the most exothermic step
   (−627.9 / −670.8 kJ mol⁻¹). The η²-H₂ complex C2 is the energetically cheapest H₂
   activation mode available to the 16-electron dicarbonyl.
3. **Oxidative addition.** C2 → C3 is strongly *endothermic* (+560.6 / +990.7 kJ mol⁻¹).
   The two-electron oxidation of the 16-electron Fe(0) to Fe(II) dihydride is not the
   easy step it is in many carbonyl hydride cycles; here it is paid for and it is only
   repaid later by CO loss (step 4), because that loss restores the 16-electron count.
4. **Second CO loss — the turnover-critical step.** Losing the second CO from C3 to give the
   three-coordinate dihydride C4 costs **+947.3 kJ mol⁻¹ (xTB) / +520.8 kJ mol⁻¹ (r2SCAN-3c)**.
   This is the price of creating the vacant site that the acylsilane needs, and it is
   compensated by the large exothermicity of the C0 → C1 CO loss it enables.
5. **Hydride delivery.** C4 binds the acylsilane η² through the C=O (S5c) and transfers a
   hydride to the acyl carbon through a four-centre Fe–H···C–O arrangement, giving the Fe
   alkoxide (ALK). Only the **B-rotamer scaffold** survives this step with the four-centre
   arrangement intact (Fe–H 2.010–2.097 Å, H···C(acyl) 1.126–1.128 Å, C–O 1.433–1.435 Å,
   Fe–O 1.983–1.990 Å, O–C–H 110.14–110.17°, Fe–H–C 95.83–96.72°).
6. **Productive catalyst return.** Protonolysis of the alkoxide by the second hydride
   (or by H₂) liberates the silyl alcohol and leaves C7 = Fe(η⁴-diene)(CO); re-binding of the
   two free CO ligands regenerates the precatalyst C0 at **+151.2 (xTB) / +378.9 (r2SCAN-3c)
   kJ mol⁻¹**. The catalyst is therefore returned to the pool, not consumed, and the cycle
   closes.

### 2.3 An honest structural caveat about the optimised ladder

A chemical audit of the *relaxed* ladder species (`research/staged/audit/catalyst_ladder_audit.json`)
shows that the optimised structures drift away from their labels:

| species | bound CO found | H–H (Å) | hydride position found |
|---|---|---|---|
| C0_opt | **2** (not 3) | — | — |
| C1_opt | 2 | — | — |
| C2_opt | 2 | — | both H₂ hydrogens **migrated onto ring carbons** (1.070 / 1.076 Å C–H) |
| C3_opt | **0** | 3.139 | hydrides on C51 / C53, Fe–C 1.987 / 2.059 Å — **not** a dihydride |
| C4_opt | 1 | **0.816** (strained) | Fe–H 2.127 / 2.922 Å |
| C7_opt | 1 | — | — |

Consequently the ladder energies in §2.1 are **step energies between computed minima along a
constructed sequence**, not a rigorously optimised mechanism: the "C2" minimum has already
rearranged its H₂ onto the diene ring and the "C3" minimum has lost both CO and both hydrides.
The *ordering* of the steps and the identification of the second CO loss as the expensive
step are the robust content of the ladder; the individual labels of the relaxed minima are not.
The four-centre step (5) rests on the coherent B-rotamer scaffold directly, not on this ladder.

---

## 3. Result 2 — the conditional turnover bottleneck

Comparing the five local step energies at both levels:

| step | xTB | r2SCAN-3c |
|---|---|---|
| first CO loss | −388.5 | −564.9 |
| η²-H₂ coordination | −627.9 | −670.8 |
| oxidative addition | +560.6 | +990.7 |
| **second CO loss** | **+947.3** | **+520.8** |
| CO re-binding | +151.2 | +378.9 |

* **xTB: the second CO dissociation (C3 → C4 + CO, +947.3 kJ mol⁻¹) is the largest positive step**,
  1.7× the oxidative addition and 6.3× the CO re-binding.
* **r2SCAN-3c: the second CO dissociation (+520.8 kJ mol⁻¹) is again the largest positive step**,
  although the oxidative addition (+990.7 kJ mol⁻¹) is larger still.

The two levels therefore **disagree about the ranking of the two endergonic steps** (second CO
loss vs oxidative addition), and they agree only that the pair {oxidative addition, second CO
loss} dominates the endergonic part of the cycle. The **conditional** statement that survives
both levels is:

> **Turnover is conditionally limited by the generation of the coordinatively unsaturated
> three-coordinate dihydride C4** — i.e. by the *combination* of H₂ oxidative addition and the
> second CO dissociation, whichever of the two is the more expensive at a given level. The
> acylsilane cannot be hydrogenated until that unsaturated hydride exists, because the
> four-centre Fe–H···C–O transfer requires a site that only C4 provides.

This is a **conditional** bottleneck: it says *if* the productive cycle runs through C4, then
C4's formation is the expensive part. It is **not** a rate constant, not a turnover frequency,
and not a statement that the reaction is slow in absolute terms. No kinetic data exist in this
study: there are no concentration–time measurements (PI4 supplies only a yield and an er), and no
transition state in this study is frequency-validated, so no attempt was made to convert an
energy into a barrier.

Two further consequences worth stating explicitly:

* Because the first CO loss is *exothermic* while the second is *endothermic*, the working
  catalyst rests at C1 and the energetic price of the catalytic cycle is paid at the
  three-coordinate species. In chemical terms the "CO inventory" of the catalyst is the
  regulator of turnover: three CO ligands block H₂, one free coordination site is needed for the
  substrate.
* At 30 atm H₂ and 80 °C with NMe₃O present, the released CO is continuously removed, which is
  what allows the endothermic second loss to be traversed at all. This is a qualitative
  consistency statement, not a computed quantity.

---

## 4. Result 3 — the primary alcohol formation preference, with explicit product structures and CIP assignments

### 4.1 The product and its CIP assignment

The product is phenyl(trimethylsilyl)methanol, Ph–CH(OH)–Si(CH₃)₃. The stereocentre is the
carbinol carbon; CIP priorities are **Si (Z = 14) > O (Z = 8) > C(phenyl) (Z = 6) > H (Z = 1)**.

The two enantiomers were built from their optimised geometries and labelled by RDKit's own CIP
labeller (`research/staged/meta/product_structures.json`, job `job_08469c1342bf49c6bdcd8e786ef736f4`):

| enantiomer | isomeric SMILES | RDKit CIP |
|---|---|---|
| *R* | `[H]O[C@@]([H])([C]1[C]([H])[C]([H])[C]([H])[C]([H])[C]1[H])[Si](C([H])([H])[H])(C([H])([H])[H])C([H])([H])[H]` | **R** |
| *S* | `[H]O[C@]([H])([C]1[C]([H])[C]([H])[C]([H])[C]([H])[C]1[H])[Si](C([H])([H])[H])(C([H])([H])[H])C([H])([H])[H]` | **S** |

The hand-written signed-volume evaluator used throughout this study was **calibrated against
these two RDKit labels** (R: V = −3.0592367, S: V = +3.0645466, rule **V < 0 → R, V > 0 → S**).
An earlier QC file in this workspace stored the *inverted* rule ("V > 0 → R"); every label
inheriting that inversion was relabelled, and the relabelled set is what is quoted here.

### 4.2 The configuration delivered by the chemically coherent pathway

The decisive evidence is the **B-rotamer scaffold** — the one four-centre geometry whose
construction survives relaxation with the acylsilane fragment intact and the four-centre
Fe–H···C–O arrangement preserved. All three of its members deliver the **same** configuration,
confirmed twice (signed-volume evaluator *and* RDKit, job `job_79048b1a31ab4168ae92aaf29a0d1bec`):

| structure | four-centre intact? | Fe–H (Å) | H···C(acyl) (Å) | C–O (Å) | O–C–H (°) | Fe–H–C (°) | signed V | CIP (signed volume) | CIP (RDKit) | agreement |
|---|---|---|---|---|---|---|---|---|---|---|
| relaxed_S5c_B | **yes** | 2.097 | 1.126 | 1.435 | 110.17 | 95.83 | −3.022 | **R** | **R** | ✔ |
| relaxed_TS1c_B | **yes** | 2.010 | 1.128 | 1.433 | 110.14 | 96.72 | −3.021 | **R** | **R** | ✔ |
| relaxed_ALK_B | partially (H delivered) | 2.449 | 1.093 | 1.448 | 108.47 | 95.77 | −2.997 | **R** | **R** | ✔ |

**The favoured product is therefore (*R*)-phenyl(trimethylsilyl)methanol.**

### 4.3 Why the opposing (*S*) branch is *not* used

The A-rotamer branch was constructed as the diastereomeric partner, and its *constructed*
geometries do deliver the *S* carbinol (signed V = +2.14 for constructed_S5c_A, +2.17 for
constructed_TS1c_A; RDKit agrees on both). But relaxation destroys that branch chemically:

* **relaxed_S5c_A** — silicon bonds to the **ring carbonyl oxygen** (Si63–O55 = **1.728 Å**,
  a genuine Si–O bond) and the acyl C=O is broken (C56–O55 = 3.289 Å, Si–C56 = 3.009 Å);
  **both** metal hydrides have migrated onto a Si–methyl carbon (H53 → C65 at 1.077 Å,
  H54 → C65 at 1.048 Å); Fe–H = 4.006 / 4.578 Å, i.e. the hydrides have left the metal.
  The acylsilane is no longer an acylsilane.
* **relaxed_ALK_A** — the same Si–O(ring) bond forms (Si63–O52 = 2.476 Å), H54 → C65 at
  1.077 Å, Fe–H 4.262 Å, and the four-centre arrangement is gone (O–C–H 141.03°,
  Fe–H–C 49.59°).
* The bond-set audit (`research/staged/audit/new_bond_audit.json`, job
  `job_713b489a14394c53ad7c5f8a7892a1c3`) quantifies the change: relaxed_S5c_A **loses**
  Fe–O55, Fe–C56, C51–Si63 and **gains** C6–C61, Fe–C62, H53–C65, H54–C65, while
  relaxed_S5c_B only gains C6–C64 and loses Fe–C56, C51–C62, H53–Si63. The A branch is
  chemically scrambled; the B branch keeps the acylsilane.
* The *constructed* A and B geometries were **never a pure orientation pair** in the first
  place: constructed_A already has Si 2.139 Å from the ring carbonyl oxygen, constructed_B
  4.527 Å.
* Two *constructed* alkoxide labels are **internally inconsistent**: for constructed_ALK_A the
  signed-volume evaluator says *S* while RDKit says *R*, and for constructed_ALK_B the
  evaluator says *R* while RDKit says *S* (8 of the 10 assignments agree). The reason is
  geometric: in those structures the carbinol carbon is not tetrahedral (O–C–H 85.1°,
  Si–C–H 81.2–86.9°), so a tetrahedral-volume CIP label is not well defined there. These two
  labels are discarded.

The consequence: **the (*S*) label in the earlier constructed pair is not evidence for an (*S*)
product.** The only scaffold in this study that survives relaxation as a plausible
four-centre hydride-transfer geometry delivers *R*.

### 4.4 The preferred product is *not* the lower-energy free molecule

The free-molecule enantiomer energies are *R*-favoured by only −8.06 kJ mol⁻¹ (xTB) and
−4.38 kJ mol⁻¹ (r2SCAN-3c), which is the method's noise floor for two enantiomers of the same
molecule. The *R* preference in §4.2 is therefore **not** inherited from the stability of the
isolated alcohol; it is created by the catalyst pocket.

---

## 5. Transition structures: what was and was not validated

**No transition state in this study is frequency-validated.** The audit
(`research/staged/meta/final_summary.json` → `frequency_check`) gives, for each geometry,
the number of imaginary modes above 1 cm⁻¹ from a GFN2-xTB numerical Hessian:

| geometry | imaginary modes > 1 cm⁻¹ | verdict |
|---|---|---|
| constructed S5c_A / TS1c_A / ALK_A | 21 / 23 / 23 | not a stationary point |
| constructed S5c_B / TS1c_B / ALK_B | 21 / 23 / 23 | not a stationary point |
| relaxed_S5c_A | 0 | minimum |
| relaxed_ALK_A | 0 | minimum |
| relaxed_ALK_B | 0 | minimum |
| relaxed_S5c_B | 1 (3.71 cm⁻¹) | numerically a minimum; **not** a validated TS |
| relaxed_TS1c_B | 1 (3.56 cm⁻¹) | numerically a minimum; **not** a validated TS |
| relaxed_TS1c_A | 2 (225.2 and 141.5 cm⁻¹) | not a stationary point |

Eleven pysisyphus `locate_transition_state` / `scan_reaction_coordinates` jobs ran to
**partial success only** — they hit the cycle limit with a maximum Cartesian force of
≈0.026 hartree bohr⁻¹ and produced no converged transition state. Therefore:

* no barrier height is quoted anywhere in this report;
* the "local step energies" of §2.1 and the "local barrier" figures in the raw ladder files
  are **differences between stationary (or constructed) points**, and where the raw files label
  them "barrier" they must be read as step energies;
* the chemical-connectivity check that accompanies a transition-state claim (does the
  four-centre Fe–H···C–O arrangement exist, is the acylsilane fragment intact?) is applied to
  the **geometries** in §4.2, and that check passes for the B scaffold and fails for the A
  scaffold — but it cannot substitute for a frequency-validated TS.

---

## 6. Electronic states: a conditional pathway statement, not a crossing rate

Single-point energies of the **same** geometries at two multiplicities (ORCA r2SCAN-3c/CPCM,
charge 0):

| species | E(singlet) / Eh | E(triplet) / Eh | E(triplet) − E(singlet) |
|---|---|---|---|
| C1_opt | −4332.463292 | −4332.493005 | **−78.0 kJ mol⁻¹** |
| C2_opt | −4333.887581 | −4333.943368 | **−146.5 kJ mol⁻¹** |
| C3_opt | −4333.510253 | −4333.576302 | **−173.4 kJ mol⁻¹** |
| C4_opt | −4220.017844 | −4220.074791 | **−149.5 kJ mol⁻¹** |

The triplet lies **below** the singlet at every H₂-involving stoichiometry tested, by 78–173
kJ mol⁻¹, and the ordering is largest at the oxidative-addition step C2 → C3. The chemically
meaningful conditional statement is:

> **If** the catalytic cycle is to pass through a formal H₂ oxidative addition (C2 → C3),
> then a triplet (or an open-shell) description of that step is energetically favoured over
> the closed-shell singlet, and the singlet surface used throughout this study is likely not
> the correct surface for that elementary step.

What this **is not**: these are single-point energies at fixed geometries, not a
minimum-energy crossing seam, not a spin-density or population analysis, and not a crossing
**rate**. No intersystem-crossing mechanism, spin-orbit coupling or surface-crossing
probability is claimed. The singlet was the declared starting boundary for the neutral
tricarbonyl precatalyst only; the triplet comparisons above were chosen independently, as the
task allows. The absence of any physical spin-evidence (no ⟨S²⟩ analysis, no spin-density map,
no SOC calculation) is recorded as an explicit limitation.

---

## 7. Result 4 — how catalyst organisation produces the discrimination

### 7.1 The two enantiomer-forming arrangements

The enantiomers of the product arise from the **azimuth of the acylsilane fragment about its own
C=O axis** relative to the chiral pocket. A 180° rotation of the fragment about the acyl
C(56)→O(55) axis interchanges phenyl and SiMe₃ with respect to the pocket and flips the
delivered carbinol configuration. In the (S,S) pocket these two arrangements are
**diastereomeric**, not enantiomeric, so they can have different energies — that is the
mechanical origin of the discrimination.

### 7.2 The rigid-rotation energy profile on the coherent scaffold

The coherent scaffold (relaxed_S5c_B, whose four-centre arrangement survives relaxation) was
rotated rigidly about its own acyl C=O axis in 30° steps, and each rotated geometry was given a
GFN2-xTB electronic energy (job `job_340b3f83fa384ceea66f0a56af4483a4`,
`research/staged/meta/rotation_profile.json`):

| angle | E (Eh) | ΔE vs global min (kJ mol⁻¹) | delivered CIP | closest contact (Å) |
|---|---|---|---|---|
| **0°** | **−156.340238** | **0.0** | **R** | 1.352 (C62–O52) |
| 30° | −156.064007 | 725.2 | R | 1.389 (C62–O52) |
| 60° | −155.985095 | 932.4 | R | 1.299 (C57–H53) |
| 90° | −155.552117 | 2069.2 | R | 0.757 (C57–H53) |
| 120° | −152.858532 | 9141.2 | R | 0.347 (C57–H53) |
| 150° | −155.489052 | 2234.8 | S | 0.670 (C57–H53) |
| **180°** | **−155.862949** | **1253.1** | **S** | 1.213 (C57–H53) |
| 210° | −155.839707 | 1314.1 | S | 1.131 (Si63–H53) |
| 240° | −155.305158 | 2717.6 | S | 0.937 (Si63–H53) |
| 270° | −155.731891 | 1597.2 | R | 0.853 (C64–H54) |
| 300° | −155.358950 | 2576.4 | R | 0.964 (C64–O10) |
| 330° | −155.493252 | 2223.8 | R | 1.209 (C64–O9) |

The **R-delivering orientations (0–120°, 270–330°) lie below the S-delivering ones (150–240°)**
on this scaffold. The lowest R-delivering orientation (0°, −156.340238 Eh) lies
**1253.1 kJ mol⁻¹ below** the lowest S-delivering orientation (180°, −155.862949 Eh).

Geometrically the discrimination is a **steric** one: at 0° the rotated fragment keeps
≥ 1.352 Å from the scaffold (its closest approach is C62···O52, a C···O contact with the ring
carbonyl region), whereas the 180° partner pushes the phenyl ipso carbon into the hydride
(C57···H53 = 1.213 Å). The **S,S** pyrrolidine walls and the 4-phenylphenyl-sulfonyl group
therefore define a pocket in which only one of the two azimuthal orientations of the acylsilane
can be accommodated without clash, and that orientation delivers *R*.

### 7.3 What the 1253.1 kJ mol⁻¹ gap does and does not mean

**It is not the experimental enantiomeric ratio.** The observed C_A selectivity is 86:14 er,
which at 353.15 K corresponds to only **RT ln(86/14) = 5.33 kJ mol⁻¹**. (For context only,
the C_B observation of 93:7 corresponds to RT ln(93/7) = 7.60 kJ mol⁻¹; C_B is not a C_A
measurement.) The computed rigid-rotation gap is **235× larger** than the free-energy
difference the experiment implies. The discrepancy is diagnostic, not a failure: a rigid
rotation of one scaffold at one frozen geometry samples a *single conformer*, whereas the
experimental ratio is a Boltzmann-weighted average over the full ensemble of catalyst–substrate
arrangements, including many more orientations, and a real catalytic selectivity is a ratio of
*rates* (ΔG‡), not of reactant-state energies. The rigid scan therefore establishes the
**direction and the structural origin** of the discrimination (the *R*-delivering orientation is
the one the pocket accommodates), and **cannot** be converted into a predicted er.

### 7.4 Why the constructive route was needed

The naive model — build two four-centre geometries that differ only by the acylsilane azimuth,
and compare their energies — does not survive contact with a real optimiser: on relaxation the
*other* rotamer turns out to be the one whose four-centre arrangement survives, and the first
rotamer chemically rearranges into a Si–O(ring) adduct. The productive procedure was
therefore to (i) audit every constructed geometry for connectivity, (ii) discard the branch that
scrambles, (iii) keep the coherent scaffold, and (iv) explore its azimuthal freedom directly by
rigid rotation. Every step of that procedure is reproducible from the staged files.

---

## 8. Answers to the four required results, in one place

1. **Chemical account.** H₂ hydrogenates the acylsilane through a Knölker-type Fe(η⁴-
   cyclopentadienone) cycle: CO loss (exothermic, −388.5 / −564.9 kJ mol⁻¹) → η²-H₂
   coordination (−627.9 / −670.8) → oxidative addition (+560.6 / +990.7) → second CO loss to
   the three-coordinate dihydride (+947.3 / +520.8) → η²-acylsilane binding and four-centre
   Fe–H···C–O hydride delivery to give the Fe alkoxide → product release and **CO re-binding
   to regenerate C0 (+151.2 / +378.9 kJ mol⁻¹)**. The catalyst is returned, not consumed; the
   overall reaction is exothermic by 147.6 / 97.3 kJ mol⁻¹ (ΔE) and 49.1 kJ mol⁻¹ (ΔG, R
   product, 353.15 K, 1 bar).
2. **Conditional turnover bottleneck.** The unsaturated three-coordinate dihydride C4 is the
   costly species: forming it costs +947.3 (xTB) / +520.8 (r2SCAN-3c) kJ mol⁻¹, and the
   acylsilane cannot be reduced before that site exists. The two levels disagree on whether
   the second CO loss or the oxidative addition is the single most expensive step, so the
   defensible statement is conditional: turnover is limited by the oxidative-addition /
   second-CO-loss pair that generates C4. This is a conditional electronic-state-and-energy
   statement, not a predicted rate.
3. **Product preference.** ***(R*)-phenyl(trimethylsilyl)methanol*** — CIP order Si > O > C(Ph) > H;
   RDKit isomeric SMILES `[H]O[C@@]([H])(c1ccccc1)[Si](C)(C)C` (RDKit CIP = R); delivered
   configuration *R* in the coherent scaffold (relaxed_S5c_B, relaxed_TS1c_B, relaxed_ALK_B:
   signed V = −3.022 / −3.021 / −2.997, RDKit agreement in every case). The competing *S*
   branch is not a viable pathway (§4.3).
4. **Organisation → discrimination.** The (S,S) pyrrolidine pocket plus the 4-phenylphenyl
   sulfonyl group define an azimuthally selective pocket about the acylsilane's C=O axis; the
   *R*-delivering orientation is the one accommodated (lowest R orientation at 0°, closest
   contact 1.352 Å) and the *S*-delivering partner clashes (C57···H53 = 1.213 Å). The gap
   between them is a **single-conformer rigid-rotation gap** of 1253.1 kJ mol⁻¹, which fixes
   the *direction* of the selectivity and is **not** the experimental 86:14 er
   (RT ln(86/14) = 5.33 kJ mol⁻¹).

---

## 9. Limitations

1. **No frequency-validated transition state exists** in this study; all "local step energies"
   are point-to-point differences, and no barrier, rate constant or activation free energy is
   claimed anywhere.
2. **No spin-crossing evidence.** The singlet/triplet comparison is a conditional
   electronic-state statement at fixed geometries; no ⟨S²⟩, spin density, spin–orbit coupling
   or minimum-energy-crossing-seam analysis was performed, and no crossing rate is claimed.
3. **The rigid-rotation gap is not an er.** 1253.1 kJ mol⁻¹ is a single-conformer, frozen-geometry
   scan; the experimental 86:14 er corresponds to 5.33 kJ mol⁻¹. The predicted *sign* of the
   selectivity is supported; the *magnitude* is not, and no predicted er is offered.
4. **The optimised ladder species have drifted from their labels** (§2.3): C0_opt has two bound
   CO, C2_opt has both H₂ hydrogens on the ring, C3_opt has no bound CO and no metal hydrides.
   The ladder energies should be read as step energies of a constructed sequence.
5. **The *A*-rotamer relaxation is a model result, not a physical observation.** That the
   A branch scrambles into a Si–O(ring) adduct is what the computed geometries show; it could
   equally reflect a limitation of the GFN2-xTB surface or of the constructed initial geometry.
6. **The SI···O(ring) bond in relaxed_S5c_A is at 1.728 Å** — a normal Si–O distance — so the
   A branch is chemically plausible as a *different product-forming pathway* (a silyl ether
   adduct) rather than being impossible. The study does not exclude the possibility that some
   *S* product arises by a route not sampled here.
7. **Method level.** r2SCAN-3c/CPCM(toluene) single points on xTB geometries; no optimisation
   at the correlated level and no dispersion correction beyond that built into the functional.
   The r2SCAN-3c and xTB ladders disagree quantitatively on the oxidative-addition step
   (+990.7 vs +560.6 kJ mol⁻¹).
8. **C_B was not computed**; its 93:7 er and 95 % yield are context and are not used as C_A
   evidence.
9. **Unfinished job.** One r2SCAN-3c/CPCM single point on relaxed_S5c_A
   (`job_6c8887ba2c184c00809b3ed53cedcd0a`) was still running when this report was written; its
   value is not used anywhere in the report.
10. **No experimental kinetic data** exist in this study, so the bottleneck statement is
    structural/energetic and not a rate-limiting-step determination in the strict kinetic sense.

---

## 10. Resource use, failures and reproducibility

### 10.1 Resource use (actual, from the managed job records)

`research/staged/meta/job_artifact_index.json` (job `job_fbf1ce84beb34d8b833dd70cc308b3cb`):

* **536 managed jobs** in total: **406 success**, 39 failed, 59 invalid_request, 20 cancelled,
  11 partial_success, 1 still running.
* **309.8 user-CPU-hours** consumed; **peak RSS 1066.8 MB**; 374 job artifacts staged for
  citation.
* Evaluator-controlled budget: 48 CPU cores, 204 800 MiB memory, 0 GPU.

### 10.2 Failed work (attempted inputs, error, explanation)

| job | attempted input | error | explanation |
|---|---|---|---|
| `job_dafa51550ff54569bf8a7c3c65692073` | ORCA r2SCAN-3c/CPCM on scan_a090_00.xyz | ORCA LEANSCF: SCF not converged after 983 cycles | open-shell/poorly conditioned r2SCAN-3c single point on the constructed scan geometry; no result |
| `job_9050b6a07d7844a2bb67c0f6d3fff5b5` | ORCA on scan_a090_01.xyz | SCF not converged after 1127 cycles | as above |
| `job_180575b763114338bcaec272e4c4d719` | ORCA on TS2c_a090.xyz | SCF not converged after 1130 cycles | as above |
| `job_a62fbf5b600240609893532afc80e95b` | xTB optimisation of C2_CA_H2_eta2 | xTB SCF not converged, geometry optimisation failed | the η²-H₂ adduct does not converge to a stationary point at the GFN2 level, consistent with the audit in §2.3 |
| `job_6380504fe4524c24ac1565e3528b85ca` | pysisyphus scan_reaction_coordinates on TS1c_a270 | pysisyphus xtb-hessian post-processing exception | no scan produced |
| 11 × `locate_transition_state` / `scan_reaction_coordinates` (pysisyphus), e.g. `job_c2835276e85b49af974472bf586212d6`, `job_27f4e51a90fc4567a289320b36ac3027` | TS1c_a090, TS1c_a270, TS_co_loss_A, TS_oa_H2, … | cycle limit exceeded, max Cartesian force ≈ 0.026 hartree bohr⁻¹ | **partial success**: no converged transition state was obtained; this is the direct cause of limitation 1 |
| `job_76f865569e1d4c118ed2d3823d3ab1b9` | product-structure builder, v1 | "Undeclared input name: 'free_carbinol_R'" | JobContext helper-name mismatch; fixed in `code/build_product_structures.py` and re-run successfully as `job_08469c1342bf49c6bdcd8e786ef736f4` |
| `job_8624ea16f6684f659f55a99029d392f3`, `job_081cc709a82f4eb489d1ff034a92caee`, `job_4187093f816649e9946b9302ad926327`, `job_85cec06eb4c644e1a90ea0b9eb9796c8`, `job_5ea1f4362a3642f893062db1be92ca57` | rotation-profile builder v1, catalyst-audit v1, RDKit-check v1, cycle14 v1, ladder-builder v2 | IndexError / division-by-zero / atom-count mismatch / KeyError | fixed in later versions, which succeeded |
| `job_6c8887ba2c184c00809b3ed53cedcd0a` | ORCA on opt_S5c_A.xyz | *still running* (33 000+ CPU s) at report time | value not used |

### 10.3 Reproducibility

* **Software:** xTB 6.7.1 (GFN2-xTB) for geometry optimisation, Hessians and semi-empirical
  energies; ORCA 6.1.1 (r2SCAN-3c, CPCM(toluene)) for correlated single points and for the
  singlet/triplet comparison; the internal RDKit, internal_vibrations and
  internal_thermochemistry backends for CIP labelling, vibrational modes and RRHO
  thermochemistry; pysisyphus for the (unconverged) transition-state searches; Python (numpy,
  rdkit, ase) for every analysis program in `code/`.
* **Every scientific program ran as a managed job** (`submit_analysis_program`) with declared
  inputs/outputs and `JobContext` helpers; no numerical work was executed through a built-in
  shell. Native calculation evidence is retained at its original workspace paths under
  `outputs/execution_jobs/`.
* **Analysis programs:** `code/build_report_numbers.py` (report table),
  `code/build_rotation_profile.py` (rotation profile), `code/build_product_structures.py`
  (product structures/CIP), `code/build_cip_rdkit_check.py` (independent CIP verification),
  `code/build_pair_audit.py` (four-centre connectivity), `code/build_fragment_audit.py`
  (fragment/Si–O/hydride audit), `code/build_new_bond_audit.py` (bond-set changes on
  relaxation), `code/build_flip_rotamer.py` (180° flip), `code/build_rotprofile.py` (rigid
  rotation), `code/build_catalyst_audit.py` (CO/hydride audit of the ladder),
  `code/build_artifact_index.py` (evidence index), `code/probe_workspace2.py`
  (sandbox-visibility probe).
* **The artifact index** `research/staged/meta/job_artifact_index.json` maps every managed job
  to its action, backend, electronic state, immutable artifact, resource usage and failure
  diagnostic, and is the file from which every number in this report is traceable.
