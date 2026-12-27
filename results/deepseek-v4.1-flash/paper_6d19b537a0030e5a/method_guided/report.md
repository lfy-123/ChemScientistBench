# Hydrogenation of phenyl(trimethylsilyl)methanone by the cyclopentadienone–iron catalyst C_A

Computational study of the C_A / H2 / Ph–C(=O)–SiMe3 system in toluene at 353.15 K.
All numbers below come from managed ORCA jobs (see `outputs/execution_jobs/`) and from
managed analysis programs (see `outputs/analysis/`). Energies are quoted with their
reference, unit and standard state in section 3 and in the tables.

---

## 1. Answer in brief

1. **Chemistry.** Me3NO strips one CO from the 18-electron tricarbonyl precatalyst
   **P** (C43H38FeN2O8S2, singlet) as CO2, leaving the 16-electron, two-CO fragment
   **Q** (C42H38FeN2O7S2). H2 adds across the metal and the cyclopentadienone oxygen —
   a metal–ligand cooperative cleavage giving **R_OH**, Fe(H)(CO)2 with a
   cyclopentadienone C–OH — and this step is thermoneutral
   (ΔG(353 K) = **−1.6 kcal/mol**). The acylsilane then binds O-down/C-down over the
   open face; the Fe–H and the Cp–OH deliver hydride to the carbonyl carbon and proton
   to the carbonyl oxygen through a single saddle, giving the iron alkoxide plus the
   free silyl alcohol. Product release regenerates **Q** and closes the cycle
   (dissociative release, **−18.8 / −17.6 kcal/mol** for the two faces).
   The calculated reaction free energy of the net hydrogenation,
   Ph–C(=O)–SiMe3 + H2 → Ph–CH(OH)–SiMe3, is **−7.9 kcal/mol** at 353.15 K.
2. **Turnover.** The highest computed point on the productive free-energy span is the
   hydride/proton-transfer saddle, **+18.5 kcal/mol** (face giving the R alcohol) and
   **+16.3 kcal/mol** (face giving the S alcohol), both measured from the resting state
   *cooperatively activated catalyst + free substrate*. Substrate binding is
   **endergonic by 12–14 kcal/mol**, and the barrier *above the bound complex* is small
   (2.5–6.1 kcal/mol). Turnover is therefore controlled by the substrate-admission
   pre-equilibrium into the sterically closed pocket together with the delivery step,
   not by Me3NO activation (−125 kcal/mol, no maximum found along the O···C coordinate)
   and not by product release (downhill). H2 activation is thermoneutral, so it is not
   rate-limiting *provided* its barrier stays below ~18 kcal/mol; that barrier was not
   located (see limitations), so this part of the statement is conditional.
3. **Product and configuration.** The product is Ph–CH(OH)–Si(CH3)3. CIP priorities at
   the carbinol carbon are Si > O > C(ipso) > H. The favoured enantiomer is
   **(S)-phenyl(trimethylsilyl)methanol**, `O[C@H](c1ccccc1)[Si](C)(C)C`
   (equivalently `C[Si](C)(C)[C@H](O)c1ccccc1`).
   Predicted ΔΔG‡(S−R) = **−2.18 kcal/mol** → predicted er ≈ **96:4**, to be compared
   with the reported 86:14 (which corresponds to 1.27 kcal/mol). The input data do not
   state which enantiomer is the major one in the 86:14 measurement, so the *sign* of
   the prediction cannot be checked against the observation; only its magnitude can.
4. **Why the faces differ.** The two sulfonyl-4-biphenyl arms close the open face into
   a pocket. The SiMe3 group and the phenyl ring occupy different pockets, and the
   catalyst arms relax differently for the two poses: the rigid (vertical) mirror of
   the R saddle costs +6.9 kcal/mol, but after relaxation the S saddle lies 2.2 kcal/mol
   *below* the R saddle. The discrimination therefore comes from the response of the
   two aryl arms to the SiMe3/phenyl occupancy, not from a static clash — which is also
   why the computed preference is small (a few kcal/mol) rather than absolute.

---

## 2. Species, atom order and species labels

All complexes use one fixed atom ordering so that geometries can be compared directly:

| index | atom |
|---|---|
| 0 | O of the cyclopentadienone C=O (becomes C–OH) |
| 1 | C of the cyclopentadienone C=O |
| 2, 23, 27, 28 | the four diene carbons bound to Fe |
| 8, 34 | the two sulfonyl S atoms |
| 87 | Fe |
| 88/89, 90/91, 92/93 | the three CO ligands of **P**, C/O pairs |
| 92, 93 | in every H-containing species (Q, R_OH, RC, TS, products) these two indices are **H on Fe** and **H on the Cp–O** instead (the third CO is gone) |
| 94 | carbonyl O of the acylsilane |
| 95 | carbonyl C of the acylsilane (the carbinol C after transfer) |
| 96 | C(ipso) of the phenyl |
| 102 | Si |

Names used throughout (file names in parentheses):

* **P** — precatalyst, C43H38FeN2O8S2, singlet (`outputs/prep/P.xyz`, xTB-optimised).
  A B3LYP-D3BJ/def2-SVP/SMD(toluene) optimisation of the same input is kept as
  `outputs/dft/precat_opt_b3lyp_def2svp_smdtol.xyz` for comparison.
* **Q** — Fe(CO)2(cyclopentadienone), C42H38FeN2O7S2, singlet, 16 e (`outputs/prep/Q.xyz`,
  92 atoms; this is the geometry used for every Q energy below).
* **R_OH** — Fe(H)(CO)2 with the cyclopentadienone C–OH, C42H40FeN2O7S2, singlet
  (`outputs/spgeom/R_OHx.xyz`); Fe–H92 1.44 Å, O0–H93 0.98 Å, Fe···O(Cp) 3.46 Å,
  Fe···S(34) 5.29 Å (the sulfonyl oxygen no longer coordinates).
* **R_HH** — the alternative H2-addition isomer, two hydrides on Fe with the Cp C=O
  intact (`outputs/spgeom/R_HH.xyz`); the xTB minimum keeps H···H = 1.75 Å, i.e. it is
  a stretched η²-H2 rather than a clean cis-dihydride.
* **RC_A / RC_B** — encounter complexes R_OH·acylsilane on the two faces
  (`outputs/spgeom/RCrelA.xyz`, `RCrelB.xyz`).
* **TS_A** — hydride/proton-transfer saddle, face giving the **R** alcohol
  (`outputs/spgeom/TSA2.xyz`); one imaginary mode.
* **TS_Bm** — the matched saddle on the opposite face, giving the **S** alcohol
  (`outputs/spgeom/TSB_matched.xyz`); one imaginary mode.
* **PC(S) = PC_A**, **PC(R) = PC_B** — product complexes as originally docked
  (`outputs/spgeom/PC_A.xyz`, `PC_B.xyz`).
* **prodR / prodS** — product complexes obtained by relaxing TS_A and TS_Bm downhill
  along their imaginary modes (`outputs/spgeom/prodR_final.xyz`, `prodS_final.xyz`).

> The docking file suffixes `_A`/`_B` are **not** face labels. Assignment was made from
> the computed stereochemistry (section 6): the `_B` product complex contains the
> **R** alcohol and the `_A` complex the **S** alcohol.

---

## 3. Methods, references and standard states

**Energy model.** Geometries, frequencies and relaxed scans: GFN2-xTB (ORCA 6.1.1).
Single-point energies: r2SCAN-3c with SMD(toluene) and TightSCF. Composite free energies:

```
G_i(1 M, 353.15 K) = E_i(r2SCAN-3c, SMD(toluene))
                   + [G_i(GFN2-xTB, gas, 353.15 K) − E_i(GFN2-xTB, gas)]
                   + RT ln(C0 R T / p0)
```

with `C0 = 1 mol/L`, `p0 = 1 atm`, `RT ln(C0RT/p0) = +0.003765 Eh` per species
(**0.0038 Eh**; it cancels in every isomolecular comparison and is retained only so that
absolute values are on a stated 1 M basis). Charge 0 throughout; multiplicity 1 unless
stated. All frequency calculations were run at `%freq Temp 353.15`.

Caveat on the electronic term: the r2SCAN-3c single points include the ORCA SMD cavity
dispersion–solvation term, whose size scales with the solute cavity. It is applied
identically to all species, but it partly cancels only between species of similar size.

**Reference states.** Two are used and are never mixed:

* *Cycle reference* for activation and H2 uptake: separated species (P + Me3NO, Q + H2, …).
* *Span reference* for the delivery step and for ΔΔG‡:
  `R_OH + free acylsilane`, G = 0. This is the resting state under 30 atm H2.

**Table 1 — composite free energies** (Eh; 353.15 K; 1 M; charge 0, singlet).
Full precision, including the raw xTB and r2SCAN-3c components, is in
`outputs/analysis/energy_table.csv` and `outputs/analysis/thermochem.json`.

| species | E(r2SCAN-3c/SMD) | G−E (xTB, 353 K) | G(1 M, 353 K) |
|---|---|---|---|
| P | −4432.164134 | +0.604222 | −4431.556147 |
| Q | −4319.070494 | +0.599377 | −4318.467351 |
| R_OH | −4320.261817 | +0.617221 | −4319.640831 |
| R_HH | −4320.181564 | +0.614811 | −4319.562988 |
| η²-H2 adduct (QH2) | −4320.190567 | +0.608454 | −4319.578348 |
| Me3NO | −249.564633 | +0.085901 | −249.474967 |
| Me3N | −174.409948 | +0.083728 | −174.322455 |
| CO2 | −188.431724 | −0.013368 | −188.441327 |
| H2 | −1.168938 | −0.005818 | −1.170991 |
| substrate S | −754.119319 | +0.155655 | −753.959899 |
| alcohol product | −755.325675 | +0.178376 | −755.143534 |
| P·Me3NO (contact, 3.3 Å) | −4681.568205 | +0.715536 | −4680.848903 |
| RC_A (face R) | −5074.389979 | +0.805298 | −5073.580917 |
| RC_B (face S) | −5074.389600 | +0.807068 | −5073.578767 |
| TS_A (face R saddle) | −5074.382061 | +0.807056 | −5073.571240 |
| TS_Bm (face S saddle) | −5074.385645 | +0.807174 | −5073.574706 |
| prodR | −5074.392445 | +0.807749 | −5073.580931 |
| prodS | −5074.394608 | +0.808067 | −5073.582776 |
| PC_A = PC(S) | −5074.383254 | +0.812651 | −5073.566838 |
| PC_B = PC(R) | −5074.374692 | +0.812557 | −5073.558370 |

---

## 4. The catalytic cycle and its energetics

### 4.1 Me3NO activation (CO removal)

`P + Me3NO → Q + Me3N + CO2`

* ΔG(353 K) = **−125.5 kcal/mol**; ΔE(r2SCAN-3c/SMD) = **−115.1 kcal/mol**.
  The reaction is balanced atom-for-atom (C46H47FeN3O9S2 on both sides).
* The 16-electron fragment Q has only two CO ligands and two vacant sites, both
  internally solvated: one sulfonyl oxygen of the S34 sulfonyl caps the open face
  (Fe···O36 = 2.22 Å, versus 3.31 Å in P) and the Cp C=O oxygen tilts toward Fe
  (Fe···O0 = 3.45 Å). Q is therefore a *cis*-unsaturated 16-electron species stabilised
  by a ligand-derived donor, not by solvent.
* The contact complex P·Me3NO at 3.3 Å is a shallow minimum
  (+6.8 kcal/mol at the xTB free-energy level — the r2SCAN-3c/SMD single-point
  value of +114 kcal/mol is unusable here because the cavity term does not cancel
  between 94-, 108- and 17-atom species).
* A relaxed scan of the Me3NO oxygen toward the attacked CO carbon
  (3.20 → 1.85 Å, 14 points; all 14 steps converged) descends monotonically by
  6.7 kcal/mol (xTB,
  `outputs/energies/xtb_P_Me3NO.log` region; scan job `job_0ebf550f`). No maximum was
  found, so **no activation barrier is claimed**; the scan only shows that the step is
  strongly downhill. The attempted true saddle collapsed (an imaginary mode of
  −17806 cm−1 in which the Me3NO oxygen simply swings on its own N), so it is reported
  as a failed attempt, not as evidence.

### 4.2 H2 activation

| reaction | ΔG(353 K), kcal/mol, composite | ΔG(xTB only) | ΔE(xTB only) |
|---|---|---|---|
| Q + H2 → R_OH (cooperative, Fe–H / Cp–OH) | **−1.6** | +2.3 | −12.5 |
| Q + H2 → R_HH (oxidative addition) | **+47.3** | +5.7 | −7.6 |
| R_HH − R_OH | **+48.8** | +3.4 | +4.9 |
| η²-H2 adduct, Q + H2 → QH2 | +37.6 | +11.0 | +1.6 |

The two levels agree that the **metal–ligand cooperative** product R_OH is preferred, and
both put H2 uptake within a few kcal/mol of thermoneutral at the xTB level. They disagree
completely on R_HH: xTB places it 3–6 kcal above R_OH, the r2SCAN-3c single point places
it 49 kcal above. The r2SCAN-3c value is taken at an xTB geometry in which H···H is still
1.75 Å (a stretched η²-H2, not a clean cis-dihydride), i.e. an unrelaxed point on a steep
coordinate, so the *magnitude* of the R_HH penalty is unreliable. What both levels do
support is the qualitative statement that H2 must cleave **across Fe and the Cp–O**, not
by simple oxidative addition onto the metal. **No H2-cleavage saddle was obtained** (see
limitations); the table therefore gives thermodynamic access to R_OH, not a barrier.

**Electronic states.** Triplet states were computed at xTB only (separate `Opt` jobs with
multiplicity 3, same atom count and connectivity, each started from the corresponding
singlet geometry):

| pair | ΔE(xTB), kcal/mol | job | geometry check |
|---|---|---|---|
| Q(triplet) − Q(singlet) | **+26.2** | job_c005d9de | Fe···O(Cp) 3.56 Å (open) |
| R_HH(triplet) − R_HH(singlet) | **+20.5** | job_11bd34e9 | Fe–H 2.11 / 2.77 Å (H2 stretched) |
| R_OH-geometry triplet − R_OH(singlet) | **+26.9** | job_ce765422 | Fe–H 1.51, O–H 0.96 Å |

(An unrelaxed triplet single point on the pre-optimisation R_OH guess gave +35.3 kcal/mol;
the optimised value is the one quoted.) Every stationary point used in the cycle is
therefore treated as a closed-shell singlet (RHF reference, no spin contamination
reported). **No spin-crossing pathway is invoked and no crossing rate is predicted**;
the triplets were computed only to check that they are not low-lying. Triplet states of
this Fe(II)-like 16-electron fragment can be stabilised by DFT exchange that xTB does
not capture, so this conclusion is conditional on xTB-level spin energetics.

### 4.3 Delivery and product release

Reference: R_OH + free acylsilane = 0.

| species | ΔG (kcal/mol) | ΔG relative to its precursor |
|---|---|---|
| RC_A (face R) | +12.43 | substrate binding +12.43 |
| TS_A (face R) | +18.51 | **+6.07** from RC_A |
| prodR | +12.42 | −6.09 from TS_A |
| RC_B (face S) | +13.78 | substrate binding +13.78 |
| TS_Bm (face S) | +16.33 | **+2.55** from RC_B |
| prodS | +11.27 | −5.06 from TS_Bm |
| Q + alcohol (free) | — | release −18.80 (R) / −17.64 (S) |

The overall hydrogenation `S + H2 → alcohol` is **−7.9 kcal/mol** (353 K, 1 M).

Both saddles are genuine first-order saddles of the transfer coordinate: a single
imaginary frequency, **−230.5 cm−1** (TS_A) and **−217.0 cm−1** (TS_Bm). Their normal
modes are dominated by exactly the three atoms of the transfer: |components| on
H92 / H93 / C95 are 0.640 / 0.464 / 0.437 (TS_A) and 0.569 / 0.482 / 0.466 (TS_Bm), with
nothing else above 0.15 (O94 0.115 / 0.150, a CO carbon ≈ 0.13, Cp-O 0.12–0.14). The forming/breaking
distances at the two saddles are C95–H92 = 1.53 Å, O94–H93 = 1.55 Å (TS_A) and
1.56 / 1.52 Å (TS_Bm), with C95–O94 = 1.27 Å in both — i.e. the C=O bond has begun to
lengthen and both new bonds are half-formed. Connectivity was confirmed by displacing
each saddle along its imaginary mode (±0.6 × the raw mass-weighted vector) and relaxing:
the forward displacement runs to a product complex with C–H = 1.13 Å, O–H = 0.98 Å and
C–O = 1.40 Å, the backward displacement returns to a reactant-like complex with
C–H = 2.44 Å and the proton still on the Cp–O.

The two numbers that must not be added: the *local* barrier (2.5–6.1 kcal/mol) and the
*overall height* (16.3–18.5 kcal/mol). The first is the chemical step above the bound
complex; the second is the quantity that enters a turnover estimate from the resting
state.

**Failed saddle on the second face (recorded).** The direct, unconstrained OptTS on the
face-B guess (TS_B) did *not* converge to the transfer saddle: it gave one imaginary mode
at only −80.1 cm−1 with C95–H92 = 2.16 Å, O94–H93 = 3.85 Å and Fe···O94 = 2.29 Å, i.e. a
low-curvature motion of the whole acylsilane against the metal rather than hydride/proton
transfer, and its composite free energy (+53.6 kcal/mol) is not a chemically meaningful
barrier. That failure is why the face-S saddle was built instead as a *matched*
constrained pair (TS_Bm): both transferring distances were held at the same values on
both faces, so the two saddles are compared like with like. TS_B is excluded from every
number in this report.

---

## 5. What controls turnover

The computed span (all relative to R_OH + free substrate, kcal/mol):

```
R_OH + S (0)  →  RC (12.4 / 13.8)  →  TS (18.5 / 16.3)  →  product complex (12.4 / 11.3)
                                                         →  Q + alcohol (−18.8 / −17.6)
```

* **The substrate-admission step is uphill.** Bringing the acylsilane from solution into
  the pocket costs 12.4 kcal/mol on the R face and 13.8 kcal/mol on the S face even
  though the subsequent chemical step costs only 2.5–6.1 kcal/mol. The encounter
  complex is a shallow, entropy-poor minimum: the open face of Q is flanked by two
  sulfonyl-4-biphenyl arms, and the closest substrate···catalyst heavy-atom contacts in
  RC are 3.09 Å (RC_A: a SiMe3 methyl carbon against a CO oxygen) and 2.94 Å
  (RC_B: a SiMe3 methyl carbon against the cyclopentadienone oxygen), i.e. the pocket
  barely accommodates the substrate. This is the conditional bottleneck: **at 30 atm H2 and
  353 K the rate is limited by how often the acylsilane gets in, plus the small
  delivery barrier.**
* **The two stoichiometric/atmospheric steps are not limiting.** Me3NO activation is
  −125 kcal/mol with no maximum found; H2 uptake is thermoneutral (−1.6 kcal/mol) and
  the η²-H2 adduct is not an accumulation point under 30 atm H2; product release is
  downhill by 18 kcal/mol.
* **Consequence for the observable.** Because 12–14 kcal/mol of the span is a binding
  pre-equilibrium, turnover should respond strongly to substrate concentration/solubility
  and to any change that opens the pocket, and only weakly to H2 pressure — a
  prediction of this model, not a measurement.
* **Conditional caveat.** If the (unlocated) H2-cleavage barrier on Q lies above
  ~18 kcal/mol, H2 activation would take over as the bottleneck. Nothing in the
  computed thermodynamics requires that (Q + H2 → R_OH is −1.6 kcal/mol), but the model
  cannot exclude it.

---

## 6. Product, CIP assignment and the two enantiomers

**Product.** Ph–CH(OH)–Si(CH3)3, C10H16OSi. Carbinol carbon = C95, bearing
Si(CH3)3, OH, H and the phenyl C(ipso). CIP priorities: **Si > O > C(ipso) > H**
(by atomic number along the first sphere: Si 14, O 8, C 6, H 1).

**Assignment pipeline (two independent routes).**

1. *Signed-volume rule*, calibrated inside the same program against RDKit CIP labels of
   explicitly embedded 3D models of both enantiomers:
   `det(Si, O, Cipso, H) > 0 → S` (calibration determinants ±9.75 Å3, opposite signs for
   the two models). Applied to the computed structures:
   PC_A `det = +9.73 → S`; PC_B `det = −9.81 → R`; prodR `−9.85 → R`; prodS `+9.80 → S`.
2. *Independent 3D CIP*: the alcohol fragment (C10H16OSi) is cut out of each computed
   complex, bonds are perceived from the coordinates, and the configuration is assigned
   by RDKit `AssignAtomChiralTagsFromStructure` + `AssignCIPLabels` — no use of the
   determinant rule. Result: **PC_A = S**, **PC_B = R**, **prodR = R**, **prodS = S**,
   identical to route 1, with isomeric SMILES
   `C[Si](C)(C)[C@@H](O)c1ccccc1` (R) and `C[Si](C)(C)[C@H](O)c1ccccc1` (S).

**Stereochemical descriptors of the computed structures.**

| structure | ΔG (kcal/mol, vs R_OH+S) | det(Si,O,Cipso,H) | CIP | C–H | C–O | O–H |
|---|---|---|---|---|---|---|
| TS_A (face R) | +18.51 | −11.14 | R | 1.53 | 1.27 | 1.55 to O94 |
| TS_Bm (face S) | +16.33 | +11.23 | S | 1.56 | 1.27 | 1.52 to O94 |
| prodR | +12.42 | −9.85 | **R** | 1.13 | 1.40 | 0.98 |
| prodS | +11.27 | +9.81 | **S** | 1.14 | 1.39 | 0.98 |

**Predicted absolute configuration of the major product: (S)**,
`O[C@H](c1ccccc1)[Si](C)(C)C`.

**Quantitative preference.** ΔΔG‡(S − R) = G(TS_Bm) − G(TS_A) = **−2.18 kcal/mol**.
At 353.15 K that corresponds to 96:4 (S:R). The reported 86:14 corresponds to
RT ln(86/14) = **1.27 kcal/mol**. Sign check is not possible: PI4 gives the ratio without
naming the major enantiomer. What can be said is that the computed preference has the
right *order of magnitude* for a 86:14 outcome (a 2 kcal/mol single-conformer gap is at
the edge of what this level of theory resolves) and that it is far from absolute.

---

## 7. How the catalyst organization produces the discrimination

**Geometry of the two faces.** The prochiral face is defined by the sign of the Si
displacement from the (C=O, Fe) plane. At the R saddle Si sits +1.58 Å from that plane
and the phenyl −1.28 Å; at the S saddle the signs are reversed (−1.64 / +1.26 Å). Both
poses put the C=O oxygen and the carbonyl carbon in essentially the same place
(C95–Fe 2.94 Å, O94–C1 3.04–3.05 Å), so the difference between the two enantiomeric
paths is *which* of the two substituents (SiMe3 or phenyl) occupies which pocket
between the sulfonyl arms.

**Contacts (all heavy atoms, from the computed saddles).**

| | TS_A (→ R) | TS_Bm (→ S) |
|---|---|---|
| SiMe3 closest contact | 2.69 Å (H114···C88, a CO carbon) | 2.70 Å (H114···C90, a CO carbon) |
| SiMe3 pairs < 3.4 Å | 8 | 11 |
| phenyl closest contact | 2.84 Å (H110···C88) | 2.94 Å (H110···C88) |
| phenyl pairs < 3.4 Å | 9 | 2 |

**The decisive test: rigid vs relaxed.** Reflecting only the acylsilane heavy atoms
through the (C=O, Fe) plane of a given complex keeps the catalyst, the C=O orientation
and both donor positions fixed, so source and mirror are the two faces at *identical*
donor–acceptor distances (the acylsilane is achiral). At the R saddle this vertical
mirror costs **+6.9 kcal/mol** (electronic) and introduces a 2.22 Å H···C contact — the
pocket does not accept the mirrored pose rigidly. Yet after full relaxation the S saddle
lies **2.2 kcal/mol below** the R saddle. The discrimination is therefore not a static
steric clash but the *relaxation response* of the two sulfonyl-4-biphenyl arms: the
catalyst can open one pocket at the cost of closing the other, and the S arrangement
happens to be the softer combination. The same conclusion follows from the encounter
complexes, which differ by only 1.3 kcal/mol while their catalyst conformations differ
noticeably (the arms rotate by up to ~3 Å between RC_A and RC_B).

**Consequence.** A pocket that discriminates by arm relaxation rather than by a hard
clash produces a *small* ΔΔG‡ and a substrate-dependent, easily eroded selectivity —
consistent with the modest 86:14 observed for the bulky aryl groups of C_A. It also
predicts that selectivity should be more sensitive to the aryl substituent (which sets
how far each arm can move) than to the substrate's electronic character.

---

## 8. Limitations and failed attempts (stated explicitly)

1. **No H2-cleavage saddle.** The four-centre Fe–H–H–O guess (job_542fadfa) collapsed to
   a structure with **12 significant imaginary frequencies**, the three largest at
   −4471, −4395 and −1197 cm−1, at Fe–H 2.30, O–H 2.35, H–H 2.27 Å — i.e. the whole
   H2/CO region is a ridge, not a single saddle. A relaxed scan of H···H from 0.90 to
   2.40 Å on the η²-adduct was also inconclusive (it drifts into the stretched R_HH
   geometry). H2 activation is therefore characterised thermodynamically only; **no
   barrier and no rate are claimed**.
2. **No Me3NO activation saddle.** The attempted saddle (job_6b0e7fa1) gave 22 imaginary
   frequencies, the two largest at −17806 and −17801 cm−1 on the Me3NO oxygen. Only the
   downhill relaxed scan (14 points, 3.20 → 1.85 Å, monotonic 6.7 kcal/mol decrease) is
   reported.
3. **Geometry level.** All 120-atom complexes were optimised with GFN2-xTB; r2SCAN-3c was
   used for single points only. Two DFT optimisations were attempted: a B3LYP-D3BJ/def2-SVP
   Opt of the 94-atom precatalyst P converged (80 cycles,
   `outputs/dft/precat_opt_b3lyp_def2svp_smdtol.xyz`), and an r2SCAN-3c Opt+Freq of the
   94-atom R_OH converged in 6 h 49 min (job_97ef86f7) — but the 120-atom RC_A was still
   running after 45 cycles when it was cancelled (job_cf330648). Comparing the DFT and
   xTB geometries of R_OH: the Fe/CO/Cp–O/H core agrees within 2.40 Å, but the
   sulfonyl-4-biphenyl arms move by up to 5.9 Å (RMS 2.2 Å), so the *arm conformation*
   is not converged at the xTB level. This matters directly for section 7, where the
   face discrimination is attributed to arm relaxation: the 2.2 kcal/mol ΔΔG‡ is smaller
   than the arm-conformation error implied here. Barriers of a few kcal/mol are within
   the geometry error of this protocol.
4. **Cross-check of the energy model.** For R_OH the composite G
   (−4319.6408 Eh) is 32.7 kcal/mol below the full-DFT gas-phase G
   (−4319.5887 Eh). Of that difference, +14.7 kcal/mol is the xTB-vs-DFT thermal
   correction and −47.4 kcal/mol is the SMD solvation plus geometry relaxation. The SMD
   cavity-dispersion term is therefore tens of kcal/mol for these species, which is
   exactly why only *isomolecular* differences are used and why comparisons between
   species of very different size (H2, CO2, Me3N against the complexes) carry extra
   uncertainty.
5. **Some r2SCAN-3c values are at unrelaxed points.** R_HH in particular (H···H 1.75 Å)
   gives +47.3 kcal/mol (free energy) where xTB gives −7.6 kcal/mol electronically and
   +5.7 kcal/mol as free energy; the magnitude is not meaningful.
6. **Method sensitivity of the selectivity.** The two estimates of face discrimination
   disagree in sign (rigid mirror +6.9 for R; relaxed pair −2.2 for S). The prediction of
   (S) rests on the relaxed matched pair only, and ΔΔG‡ = 2.2 kcal/mol is close to the
   accuracy limit of the protocol. It should be read as "S, weakly", not as a quantitative
   96:4 forecast.
7. **Single-conformer gaps.** Each species is one conformer. No Boltzmann averaging over
   catalyst conformers, substrate rotamers or TS conformers was performed; the reported
   ΔΔG‡ is not an experimental er and no quantitative er is claimed.
8. **Solvation model.** r2SCAN-3c/SMD single points include a cavity-dispersion term that
   scales with solute size; for the small species (H2, CO2, Me3N, Me3NO) this term is not
   the same as for the complexes, so the cycle energies involving them carry extra
   uncertainty of a few kcal/mol.
9. **C_A only.** No calculation on C_B, on other substrates, or on solvent-only transfer
   hydrogenation was performed, and C_B's yield/er were not used as C_A data.

---

## 9. Reproducibility

* Software: ORCA 6.1.1 (native jobs via the managed runner); RDKit 2025.09.5,
  NumPy 2.4.6 (managed analysis runtime `core`).
* Geometries/frequencies: `! GFN2-xTB Opt Freq` (or `OptTS Freq` with `Calc_Hess true`
  and `Trust -0.10`) at `%freq Temp 353.15`.
* Single points: `! r2SCAN-3c SMD(toluene) TightSCF` at the xTB geometries.
* Analysis: `code/final_numbers.py` (table, span, ΔΔG‡, contacts), `code/cip_faces.py`
  and `code/cip_from_geometry.py` (two independent CIP routes),
  `code/vertical_faces.py` and `code/mirror_pair.py` (matched-pair mirrors),
  `code/mode_displace.py` (mode displacements for connectivity checks).
* Every number in sections 3–7 can be traced to a log in `outputs/energies/` (copies of
  the ORCA stdout of the corresponding job) and to the JSON files in `outputs/analysis/`.
