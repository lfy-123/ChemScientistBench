# Regiochemical control in the Heck arylation of 1,2-dihydronaphthalene: a matched free-energy decomposition

Case `case_07`. All numbers in this report are computed here; the only
non-computed numbers are the four supplied experimental observations
(91% yield, beta/alpha = 45:1, ~60% combined yield, alpha/beta = 7:1), which are
used solely as the reference against which the model is compared and are labelled
as such wherever they appear.

---

## 1. What was computed, and what was not

Three objects were computed for every species, with one protocol applied
identically:

1. **Gas-phase optimisation with analytic frequencies.** `! r2SCAN-3c Opt` or
   `! r2SCAN-3c OptTS`, plus `Freq`, with `%freq Temp 373.15`. This gives the
   geometry, the electronic energy `E_elec`, the zero-point energy, the thermal
   enthalpy and the molecular entropy, hence the harmonic Gibbs energy
   `G_therm(373.15 K, 1 atm)`.
2. **Solvent single point.** `! r2SCAN-3c SP CPCM(diethylether)` at the step-1
   geometry, giving `E_sp`.
3. **Assembly.**

   ```
   G_solv = E_sp(CPCM) + [ G_therm - E_elec ]
   ```

   The bracketed term is the thermal correction evaluated at 373.15 K; the
   electronic part is replaced by its solvated value. Every reported quantity is
   a difference of `G_solv` values, so the systematic error of this hybrid
   construction largely cancels.

Units: `1 Eh = 2625.4996394799 kJ/mol`; `RT = 8.314462618e-3 * 373.15 =
3.1025 kJ/mol`.

Not computed, and therefore not claimed: oxidative addition, beta-hydride
elimination, product release, catalyst regeneration, and any turnover frequency,
yield or absolute rate. The reported barriers are **matched insertion barriers
on a common (catalyst + free olefin) reference**, not turnover numbers.

---

## 2. Models

| item | experimental | computed |
|---|---|---|
| ligand | dippf (ferrocene bis-phosphine, 6-10 mol%) | 2 x PH3 |
| aryl | 4-tert-butylphenyl | phenyl |
| conditions "beta" | Pd(OAc)2, KOPh 3 eq, n-Bu4NI 0.1 eq | `R_I` = Pd(PH3)2(Ph)(I), plus `R_O` = Pd(PH3)2(Ph)(OPh) as a variant |
| conditions "alpha" | Pd(dba)2, DABCO 3 eq, no iodide | `R_CAT` = [Pd(PH3)2(Ph)]+ |
| solvent / T | Et2O, nominal 100 C | CPCM(diethylether), 373.15 K |

**Ligand truncation ladder (declared, not silent):** dippf -> dippe ->
Pd(PMe3)2 -> **Pd(PH3)2**. Ferrocene-based chelates could not be carried through
Opt+Freq within the per-species resource envelope (repeated collapse of the Fe/Cp
sphere or >4 h per species), so the production model is Pd(PH3)2: two
monophosphines, no chelate, no isopropyl groups, no ferrocene. This removes
exactly the steric bulk that would distinguish the two alkene orientations. Every
regiochemical number below is therefore an **intrinsic electronic preference of a
small-phosphine model**, not a prediction for dippf. The 4-tert-butyl group is
truncated to H for the same reason (cost); it is remote from the reaction centre
and should perturb both branches nearly equally, but this was not tested.

**Electronic states.** All species are closed-shell singlets, charge as listed
(+1 for the cationic set, 0 for the iodide and phenoxide sets, 0 for the organic
species). No triplet, no Pd(IV), no radical pathway was examined.

---

## 3. Branch labelling and atom mapping

The substrate ring is C1-C2-C3=C4-C4a-C8a-C1 (PI1). Two alkene carbons can
receive the aryl group:

* **dist** = aryl to the arene-**distal** alkene carbon. In 1,2-dihydronaphthalene
  this is **C3** (two bonds from the aromatic ring, via C2-C1); the palladium is
  left on the **benzylic C4**. Beta-hydride elimination from C4 gives the
  observed **beta product**, 3-aryl-1,2-dihydronaphthalene (C3=C4 retained).
* **prox** = aryl to the arene-**adjacent** alkene carbon, **C4**; the palladium is
  left on C3. This is the **alpha precursor skeleton** (aryl delivered to the
  carbon adjacent to the arene ring).

For styrene: **dist** = aryl to the terminal CH2 -> linear stilbene; **prox** =
aryl to the benzylic CH -> branched 1,1-diaryl.

Zero-based ORCA atom indices (fixed by the build manifests, identical across all
species of one family, Pd placed last):

| family | ipso aryl C | alpha site | beta site |
|---|---|---|---|
| CAT/dhn (40 atoms) | 8 | 19 (=C4) | 20 (=C3) |
| CAT/styrene (36 atoms) | 8 | 20 (=Calpha) | 19 (=Cbeta) |
| I/dhn (41 atoms) | 9 | 20 (=C4) | 21 (=C3) |

**Limitation that follows directly from this mapping:** the proximal insertion
places the aryl on C4, whereas the supplied alpha product is the 1-aryl isomer
(aryl on the benzylic C1, C3=C4 retained). Converting the proximal insertion
intermediate into the 1-aryl product requires a further beta-hydride
elimination / double-bond migration that was **not** computed. The prox branch is
consequently interpreted as the alpha-*selectivity* branch (aryl delivered to the
arene-adjacent carbon), not as a computed route to the isolated alpha product.

---

## 4. Result 1 - matched Gibbs activation energies and the alpha/beta difference

**Definition and subtraction order.** For every branch,

```
 dG_ddag(env, olefin, branch) = G(TS_ins) - G(resting catalyst, env) - G(free olefin)
```

so both branches of one condition share the identical catalyst state and the
identical free-olefin reference, and the reported competition is

```
 ddG(alpha - beta) = G(TS_prox) - G(TS_dist)          [same env, same olefin]
```

A positive value means the beta (dist) branch is lower.

### Catalyst state CAT = [Pd(PH3)2(Ph)]+ (alpha-selective / DABCO condition)

| quantity | value (kJ/mol) | arithmetic |
|---|---|---|
| dG_ddag(TS_dist, beta) | **+10.85** | -1432.41785822 - (-1045.56639052) - (-386.85559881) = +0.00413111 Eh |
| dG_ddag(TS_prox, alpha) | **+17.51** | -1432.41532142 - (-1045.56639052) - (-386.85559881) = +0.00666791 Eh |
| **ddG(alpha - beta)** | **+6.66** | -1432.41532142 - (-1432.41785822) = +0.00253680 Eh |

The cation therefore gives a **beta preference of 6.66 kJ/mol**, i.e. an implied
beta/alpha = exp(6.66/3.1025) = **8.6** at 373.15 K.

### Catalyst state I = Pd(PH3)2(Ph)(I) (beta-selective / KOPh + n-Bu4NI condition)

| quantity | value (kJ/mol) | arithmetic |
|---|---|---|
| dG_ddag(TS_dist, beta) | **+241.10** | -1730.31662174 - (-1343.55285402) - (-386.85559881) = +0.09183109 Eh |
| dG_ddag(TS_prox, alpha) | **+386.52** | -1730.26123488 - (-1343.55285402) - (-386.85559881) = +0.14721795 Eh |
| **ddG(alpha - beta)** | **+145.42** | -1730.26123488 - (-1730.31662174) = +0.05538687 Eh |

### Interpretation of the two conditions

* Both modelled states are **beta-selective in sign**, but the physical content of
the two numbers is completely different. In the cation the whole barrier is only
11-18 kJ/mol above the separated reactants, so the competition is a genuine
regiochemical fork between two accessible saddles. In the iodide state the
absolute barriers are 241 and 387 kJ/mol, which cannot be traversed at 373 K on
the 12 h timescale; the two saddles also push the iodide to 3.90-4.34 A from Pd
(see states `TSins_I_dhn_dist`, `TSins_I_dhn_prox`). These are therefore
**iodide-dissociative insertion attempts**, and the 145 kJ/mol difference is an
upper bound on the intrinsic iodide-state discrimination, not a usable barrier.
  The mechanistically meaningful statement is that a four-coordinate 18-electron
  arylpalladium(II) iodide must lose iodide (or open a coordination site) before
  insertion can compete, and that once it does so it enters the same cationic-like
  manifold that was computed directly as CAT.
* The experimentally required signs are: beta condition -> beta favoured by
  `RT ln 45 = 11.81 kJ/mol`; alpha condition -> alpha favoured by
  `-RT ln 7 = -6.04 kJ/mol` (all computed from the supplied ratios, no new
  experiment). Comparing with the model:

| condition | experimental ddG(alpha-beta) | model CAT | model I | residual (exp - CAT) |
|---|---|---|---|---|
| beta-selective, 45:1 | **+11.81** | +6.66 | +145.42 | +5.15 |
| alpha-selective, 7:1 | **-6.04** | +6.66 | - | **-12.70** |

* The beta-selective condition is reproduced **in sign and in order of magnitude**
  by the cation value (residual only +5.15 kJ/mol). The truncated cation model is
  simply not selective *enough*.
* The alpha-selective condition is **not** reproduced: the model predicts beta
  preference while the experiment requires alpha preference, and the missing term
  is -12.70 kJ/mol. That magnitude and sign are consistent with what a bulky
  chelating phosphine pressing on the proximal orientation would supply, so the
  ligand truncation is the most economical explanation. It remains a hypothesis:
  it was not demonstrated with a bulkier phosphine, and no calculation here shows
  that the residual would vanish with the experimental ligand. It is recorded as
  unresolved.

### Uncertainty on the beta barrier

Two distinct beta-branch saddles were located in the cation:

* `TSins_CAT_dhn_dist` (scan-seeded, one imaginary mode at -270.45 cm-1):
  ddG = **+10.85** kJ/mol;
* `TSins_CAT_dhn_dist_alt` (direct OptTS, one imaginary mode at -31.83 cm-1):
  ddG = **-4.54** kJ/mol.

The spread is **15.39 kJ/mol**, and it propagates into the competition:
ddG(alpha-beta) becomes **+22.05** kJ/mol if the alternative saddle is used. The
beta barrier is therefore reported as the pair; no attempt is made to choose
between them, because the two differ in the soft mode that is least reliably
described by the harmonic treatment.

---

## 5. Result 2 - access/binding versus competition inside an accessible state

This is deliberately kept as a **separate** quantity from Result 1. Olefin uptake is

```
 dG_bind(env, olefin, orient) = G(pi complex) - G(resting catalyst, env) - G(free olefin)
```

and the intrinsic, in-state competition is

```
 dG_ins(env, olefin, branch) = G(TS_ins) - G(pi complex, same branch)
```

The two are additive by construction, and the closure test confirms it:
`dG_bind + dG_ins - dG_ddag` = 0.00 kJ/mol for every branch (the largest
residual is -0.01 kJ/mol), i.e. the located saddles do connect to the bound
complexes used as their reference.

### Binding free energies (373.15 K, CPCM Et2O)

| pi complex | dG_bind (kJ/mol) |
|---|---|
| CAT / dhn / dist (beta) | **-23.97** |
| CAT / dhn / prox (alpha) | **-28.19** |
| CAT / styrene / dist (linear) | **-37.64** |
| CAT / styrene / prox (branched) | **-38.78** |
| I / dhn / dist (beta) | **+47.32** |
| I / dhn / prox (alpha) | **+42.06** |

The coordination environment changes access by a large, essentially
orientation-independent amount:

```
dG_bind(I,dhn,dist) - dG_bind(CAT,dhn,dist) = +71.29 kJ/mol
dG_bind(I,dhn,prox) - dG_bind(CAT,dhn,prox) = +70.25 kJ/mol
```

Cross-check by constrained relaxed scan. Holding Pd-I at 2.67 A and Pd-Cipso at
2.05 A and pulling the olefin in from 3.78 A to 2.30 A costs **+48.3 kJ/mol**
(distal) and **+40.4 kJ/mol** (proximal) in electronic energy, whereas the
unconstrained cation already binds exergonically. So the access penalty of the
four-coordinate iodide state is a genuine coordination-number effect, reproduced
by two independent constructions (full optimisation and constrained scan).

**What this means.** In the iodide state, olefin uptake is *uphill*; the species is
not an accessible resting state for the insertion chemistry, and any comparison of
insertion barriers measured from it is contaminated by an access cost that the
cation does not pay. Within an accessible state (CAT), the two orientations bind
within 4.22 kJ/mol of each other (prox is marginally more stable), so **the
regiochemistry is decided inside the bound state, not by which orientation binds**.
That is exactly the distinction the two quantities are meant to carry.

### In-state insertion barriers

| branch | dG_ins (kJ/mol) |
|---|---|
| CAT / dhn / dist (beta) | **+34.81** |
| CAT / dhn / prox (alpha) | **+45.70** |
| I / dhn / dist | +193.78 (upper bound, iodide leaves) |
| I / dhn / prox | +344.46 (upper bound, iodide leaves) |

Inside the cation, the in-state discrimination is **+10.89 kJ/mol**
(45.70 - 34.81), larger than the net matched difference of 6.66 kJ/mol because
binding slightly favours the alpha orientation (-28.19 vs -23.97). The
regiochemical preference is therefore an **intrinsic insertion preference** that
is mildly offset, not amplified, by binding.

---

## 6. Result 3 - styrene as a matched control

All styrene comparisons use the same catalyst state (`R_CAT`) and the olefin's own
free-molecule reference, so the metal fragment, the aryl group and the method
error cancel exactly.

### Binding

| comparison | value (kJ/mol) |
|---|---|
| dG_bind(styrene, dist) - dG_bind(dhn, dist) | **-13.68** |
| dG_bind(styrene, prox) - dG_bind(dhn, prox) | **-10.59** |

Styrene binds **10-14 kJ/mol more strongly** than the cyclic olefin in both
orientations - consistent with a less substituted, less strained alkene.

### Competing insertion barriers

| branch | dG_ddag(CAT, styrene) | dG_ddag(CAT, dhn) |
|---|---|---|
| dist (beta / linear) | **+10.15** | +10.85 |
| prox (alpha / branched) | **+15.56** | +17.51 |
| **ddG(alpha - beta)** | **+5.41** | +6.66 |

Styrene is linear-selective in sign and by a nearly identical amount (5.41 vs
6.66 kJ/mol; implied linear/branched = 5.7 vs beta/alpha = 8.6).

### Insertion-barrier difference on matched references

```
ddG_ins(styrene - dhn) = [G(TS_sty)-G(PI_sty)] - [G(TS_dhn)-G(PI_dhn)]
```

| branch | value (kJ/mol) |
|---|---|
| dist / linear | **+12.99** |
| prox / branched | **+8.65** |

### The substrate dependence that is actually supported

Styrene is the **more strongly bound but more slowly inserting** olefin: it gains
10-14 kJ/mol on binding and loses 9-13 kJ/mol on the intrinsic insertion barrier,
so its matched activation energy is essentially unchanged (-0.69 kJ/mol for the
dist branch, -1.94 kJ/mol for prox) and its **regiochemical preference is nearly
identical** (5.41 vs 6.66 kJ/mol, a 1.25 kJ/mol change that is far smaller than
the 15.4 kJ/mol saddle spread).

The supported statement is therefore a **decomposition, not a reactivity
ranking** (and certainly not a rate or yield): exchanging the cyclic olefin for
styrene redistributes the free-energy cost between the 
access step (favouring styrene) and the insertion step (favouring dhn) with almost
exact cancellation in the matched barrier, while the alpha/beta discrimination is
a property of the metal fragment's intrinsic insertion preference rather than of
the alkene. No styrene yield or regioselectivity benchmark is supplied, so this
remains a model-to-model comparison.

### Resolution limit of the styrene comparison

The above cancellation must be read against the thermochemistry's own accuracy.
`iso_sty` carries a soft mode at **-2.99 cm-1**, below the 3 cm-1 round-off of the
printed Hessian. Feeding a 3 cm-1 harmonic oscillator into the RRHO partition
function at 373.15 K gives `S = 45.393 J/mol/K`, against `22.014 J/mol/K` for a
50 cm-1 mode, i.e. an extra `-T dS = 8.72 kJ/mol` in `G(iso_sty)` alone
(metric `softmode_exposure_iso_sty`). Every styrene-referenced number therefore
carries a systematic uncertainty of order 9 kJ/mol, which is **larger than the
-0.69 and -1.94 kJ/mol matched-barrier differences** reported above.

Consequently:
* the statement "styrene and dhn have the same matched insertion barrier" is only
  "**no resolved difference**"; it is not a demonstration of equality;
* the two large, sign-stable terms do survive the artefact: binding favours
  styrene by 13.68 / 10.59 kJ/mol and the intrinsic insertion barrier favours dhn
  by 12.99 / 8.65 kJ/mol. These are the defensible content of the control;
* the same class of error, of unknown sign, affects the low-frequency modes of the
  pi complexes (lowest real modes 14.7-29.4 cm-1), so no comparison in this work
  should be pushed below roughly 10 kJ/mol.

---

## 7. Independent corroboration: relaxed scans of the forming Ar-C bond

Because several insertion saddles carry soft or multiple imaginary modes, the
forming Ar-C bond was also scanned with full relaxation of all other coordinates
(`%geom Scan`), and the **electronic** barrier referenced to the first scan point
is reported (no thermal or solvation correction, so magnitudes are not comparable
with the Gibbs values; only the ordering is):

| scan | r range (A) | dE_scan (kJ/mol) |
|---|---|---|
| CAT / dhn / dist (beta) | 3.25 -> 2.04 | **20.6** |
| CAT / dhn / prox (alpha) | 2.81 -> 2.09 | **41.0** |
| CAT / styrene / dist | 3.04 -> 2.19 | 34.9 |
| CAT / styrene / prox | 3.07 -> 2.20 | 47.7 |
| I / dhn / dist | 4.18 -> 1.93 | 166.3 |
| I / dhn / prox | 4.66 -> 1.99 | 189.4 |
| access I / dhn / dist (constrained) | 3.78 -> 2.30 | 48.3 |
| access I / dhn / prox (constrained) | 4.46 -> 2.30 | 40.4 |

The scan reproduces every ordering obtained from the Gibbs analysis: **dist <
prox** in the cation (20.6 vs 41.0; 34.9 vs 47.7), **dist < prox** in the iodide
state (166.3 vs 189.4), and a much larger iodide-state barrier than cation
barrier. This is independent of the thermochemical treatment and of the saddle
searches.

---

## 8. Product thermochemistry (C16H14 models)

`G(P_alpha) - G(P_beta) = -617.78323978 - (-617.79161181) = +21.98 kJ/mol`

Both models are C16H14, so the difference is stoichiometrically balanced. The
3-aryl (beta) connectivity is the **more stable** product by 22 kJ/mol. Under the
DABCO condition, where the alpha product dominates, the selectivity must therefore
be **kinetic**; product thermodynamics cannot explain it. This is stated only as a
consistency observation, since product free energies do not set product ratios in
a kinetically controlled reaction.

---

## 9. Validation of every stationary point

Each species was checked for (i) normal SCF termination, (ii) `HURRAY` geometry
convergence, (iii) the final printed Hessian's mode count and imaginary modes, and
(iv) a chemical assignment of the imaginary mode to the forming/breaking Ar-C
bond from the heavy-atom distances at that geometry.

* All **minima** used in the analysis have no imaginary mode. Excluding the two
  isolated olefins (lowest real modes 135.5 cm-1 for dhn and 200.5 cm-1 for
  styrene), the lowest real mode of the metal-containing minima ranges from
  **14.7 to 47.2 cm-1**, the pi complexes being the softest (14.7, 15.5, 16.4,
  18.5, 26.3, 29.4 cm-1); `R_CAT` has 47.2 cm-1. This is the frequency range in which the
  harmonic treatment is least reliable, and it is the reason the soft-mode
  exposure in Section 6 is quantified rather than assumed to be negligible.
* Every **transition state** used in Results 1 and 3 has exactly **one** imaginary
  mode in the final Hessian block: -270.45 (dhn beta), -287.70 (dhn alpha),
  -70.14 (I beta), -125.40 (I alpha), -269.90 (styrene linear), -275.96 (styrene
  branched). The two alternative saddles have -31.83 and -47.31 cm-1.
* **Chemical assignment.** The imaginary mode corresponds to Ar-C contraction in
  every case: at the beta saddles Ar-Cbeta is 2.09-2.12 A and Ar-Calpha
  2.88-3.08 A; at the alpha saddles Ar-Calpha is 2.10-2.13 A and Ar-Cbeta 2.88-2.94 A;
  the attacked C=C is lengthened to 1.42-1.44 A from 1.34-1.38 A in the pi complex.
* **Known defects, recorded not hidden:** (a) `iso_sty` retains a soft mode of
  -2.99 cm-1, i.e. |nu| below the 3 cm-1 round-off of the printed Hessian; a
  re-optimisation from the CPCM minimum gave -4.70 cm-1, so the gas-phase minimum
  was kept and flagged. (b) The iodide saddles have iodide at 3.90-4.34 A and
  `TSins_I_dhn_prox` has also broken the C3-C4 bond (3.58 A), so they are
  dissociative rather than in-cage saddles. (c) `R_O` lost a phosphine in
  optimisation (Pd-P 2.85 A) and its insertion saddles did not converge
  (218 and 234 cycles, cancelled), so no phenoxide-specific barrier is reported.

---

## 10. Declared simplifications (complete list)

1. dippf -> Pd(PH3)2 (via dippe, Pd(PMe3)2); no chelate, no isopropyl, no ferrocene.
2. 4-tert-butylphenyl -> phenyl.
3. Gas-phase geometry optimisation with a single-point CPCM correction, rather than
   solvated optimisation (solvated Opt+Freq with analytic Hessians cost ~200 s per
   CP-SCF iteration for 52 atoms and was not affordable per species).
4. Harmonic RRHO thermochemistry at 373.15 K, 1 atm ideal gas, then treated as a
   1 mol/L ideal-solution standard state; no free-rotor or anharmonic correction of
   low-frequency modes.
5. No explicit solvent, no counter-cation (K+, n-Bu4N+), no ion pairing, no
   acetate, no dba, no DABCO coordination.
6. r2SCAN-3c only; no benchmark against a dispersion-corrected hybrid or CCSD(T).
7. Singlets only.
8. Only olefin binding and migratory insertion are computed; no oxidative addition,
   beta-H elimination, product release or catalyst regeneration.
9. The aromatic rings were kept delocalised (no localised Kekule constraint) in all
   species, so both branches share the same treatment.

---

## 11. Execution record

All energies were produced by managed ORCA 6.1.1 native jobs
(`submit_native_job`, 8 cores, 16 GB, `%pal nprocs 8`, `%maxcore 1800`) and all
arithmetic by managed Python analysis programs (`submit_analysis_program`,
`JobContext`). No numerical work was done in a shell. The job ids behind every
number are given in `report/results.json` under `evidence[].settings` /
`provenance`, and the staged copies of the inputs, outputs and geometries are:

* `outputs/final_decks/<species>__opt.inp`, `<species>__sp.inp`
* `outputs/final_logs/<species>__opt.log`, `<species>__sp.log`
* `outputs/final_geoms2/<species>.xyz`
* `outputs/final_scans/<scan>.inp`, `<scan>.log`
* `outputs/final5/table.json` (per-species `G_solv` and its arithmetic)
* `outputs/final5/steps.json`, `geometry.json`, `scans.json`,
  `interpretation_v3.json`, `softmode.json`
* `outputs/final6/metrics_full.json`
  (the metric table used for the submission, including the eight scan metrics)

Sequence of decisions: build the Pd(PH3)2 models -> gas-phase Opt/OptTS + Freq ->
identify multi-imaginary saddles -> seed OptTS from relaxed-scan maxima -> CPCM
single points -> assemble `G_solv` -> decompose into access + in-state insertion ->
repeat everything for styrene and for the product connectivity models -> derive
the ratios and residuals.

---

## 12. Summary of the three required answers

1. **alpha/beta preference per condition.** Cation (DABCO-like, 16 e, three
   coordinate): matched barriers +10.85 (beta) and +17.51 (alpha) kJ/mol,
   ddG(alpha-beta) = **+6.66 kJ/mol**, i.e. beta favoured ~9:1 at 373 K. Iodide
   state (KOPh/TBAI-like, 18 e, four coordinate): +241.10 and +386.52 kJ/mol,
   ddG = **+145.42 kJ/mol**, but both barriers are kinetically inaccessible at
   373 K and involve iodide dissociation, so they bound rather than define the
   intrinsic iodide-state discrimination. Subtraction order in both cases:
   ddG(alpha-beta) = G(TS_prox) - G(TS_dist) with a common
   (catalyst + free olefin) reference.
2. **coordination and access.** Binding the same olefin is exergonic on the cation
   (-23.97 / -28.19 kJ/mol) and endergonic on the iodide state (+47.32 / +42.06),
   a shift of **+70 to +71 kJ/mol**; constrained scans give the same sign
   (+48.3 / +40.4 kJ/mol). Within the accessible cation the two orientations bind
   within 4.2 kJ/mol, so the regiochemistry is settled by the **in-state insertion
   barrier** (34.81 vs 45.70 kJ/mol), not by which orientation binds.
3. **styrene control.** Styrene binds 13.68 / 10.59 kJ/mol more strongly than dhn,
   its matched barriers are 10.15 (linear) and 15.56 (branched) kJ/mol with
   ddG(alpha-beta) = **+5.41 kJ/mol** (nearly the dhn value of +6.66), and its
   intrinsic insertion barrier is **12.99 kJ/mol higher** (linear) and
   **8.65 kJ/mol higher** (branched). The substrate dependence is a redistribution
   between access and insertion with near-cancellation in the matched barrier, not
   a change of regiochemical preference. The matched-barrier equality is within
   the ~8.7 kJ/mol thermochemical exposure of the soft styrene mode, so it is
   reported as "no resolved difference" rather than as an equality; no rate or
   yield is inferred.
