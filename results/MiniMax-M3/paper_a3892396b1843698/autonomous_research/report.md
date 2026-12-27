# Which intramolecular thermal rearrangement of 3a is kinetically favoured, and why?

**System:** dibutadienylcyclopropane **3a**, neutral C11H14, complete atom-mapped graph
(`data/systems.json`, map_ids 1-25, supplied stereocentres C1 = *S* and C2 = *R*).
**Question:** which intramolecular thermal rearrangement is kinetically favoured for this
cyclopropane-bridged polyene within a finite local investigation, and what molecular mechanism
explains that preference?

---

## 1. Direct answer

**The kinetically favoured rearrangement is a vinylcyclopropane (VCP) ring opening to a
cyclopentene.** Of the two VCP branches, the one for which this investigation obtained a
complete, internally consistent DFT-level mechanism is the **C1-C3 cleavage channel (P5b)**:
the cyclopropane bond C1-C3 is broken while C10-C3 is formed, giving the five-membered ring
1-2-3-8-10 whose endocyclic double bond is C1=C8 - i.e. a **cyclopentene with the double bond
in the 1,3-position relative to the newly formed C3-C10 bond** (CIP 2:*S* / 10:*R*, formula
C11H14).

All forward activation demands below are measured on **one common reference** - the lowest
reactant conformer **conf01**, optimised at B3LYP/DEF2-SVP to
**E = -426.901267954368 Eh** - so they are directly comparable. Electronic energies, Gibbs free
energies and activation demands are kept strictly separate throughout.

### Key numbers (B3LYP/DEF2-SVP, ORCA 6.1.1, charge 0, multiplicity 1, reference conf01)

| Channel | Bond reorganization | Forward demand (relaxed scan) | Located saddle | Path evidence |
|---|---|---|---|---|
| **VCP P5b** | break C1-C3, form C10-C3 | **+72.7239 kcal/mol** (interior max) | **+59.5727 kcal/mol**, 1 imag. mode -296.01 cm⁻¹ | **native ORCA IRC: 60 fwd + 54 bwd steps** |
| VCP P5 | break C1-C2, form C10-C2 | **+82.6668 kcal/mol** (interior max) | +37.8566 kcal/mol, 1 imag. mode -107.92 cm⁻¹ (floppy) | none - IRC does not descend |
| Cope P7 | form C10-C13 + ring opening | **≥ +114.6909 kcal/mol** (lower bound) | not located | none |
| H-migration PH | break C1-H4, H4 → C16 | **≥ +111.7016 kcal/mol** (lower bound) | not located | none |
| *control* | stretch C1-C2 only, no new bond | **≥ +32.6083 kcal/mol** (lower bound) | - | - |

### Arithmetic actually used

All conversions use **1 Hartree = 627.509474063 kcal/mol** and
**ΔE = E(point) − E(conf01) = E(point) + 426.901267954368 Eh**:

```
P5b saddle   : (-426.806332790740 + 426.901267954368) Eh x 627.509474063
             =   0.094935163628 Eh x 627.509474063 =  +59.5727 kcal/mol
P5  saddle   : (-426.840939634690 + 426.901267954368) Eh x 627.509474063
             =   0.060328319678 Eh x 627.509474063 =  +37.8566 kcal/mol
P5b product  : (-426.917094269943 + 426.901267954368) Eh x 627.509474063 =  -9.9312 kcal/mol
P5  product  : (-426.918388163927 + 426.901267954368) Eh x 627.509474063 = -10.7431 kcal/mol
P5b  triplet : (-426.801808132782 + 426.806332790740) Eh x 627.509474063 =   +2.8393 kcal/mol
P5   triplet : (-426.861679520663 + 426.840939634690) Eh x 627.509474063 =  -13.0145 kcal/mol
```

**Reverse barriers are reported separately and are never confused with forward demands.**
For the P5b branch the reverse barrier from the located saddle down to the optimised product is
(-426.806332790740 + 426.917094269943) Eh × 627.509474063 = **+69.5039 kcal/mol**, and for P5
(-426.840939634690 + 426.918388163927) Eh × 627.509474063 = **+48.5997 kcal/mol**. These are
heights above the *product* minima and are **not** activation energies of the forward reaction.

---

## 2. Action sequence, software and method

| Stage | What was done | Software / backend | Key parameters |
|---|---|---|---|
| 1 | Enumerate the conformational space of 3a; measure the arm organisation | CREST 3.x + **xtb 6.7.1** (GFN2-xTB) | iMTD-GC, 15 conformers, charge 0, mult 1 |
| 2 | Optimise the lowest conformer → **conf01**, the common GFN2 reference | xtb 6.7.1 | GFN2-xTB tight opt, E = -30.564106549318 Eh |
| 3 | Re-optimise conf01 → **common DFT reference** | **ORCA 6.1.1** | `! B3LYP DEF2-SVP TightSCF Opt`, charge 0, mult 1, E = -426.901267954368 Eh |
| 4 | Survey all channels at the semiempirical level (scans, Sella searches, Hessians, IRCs, NEB, Wiberg orders, thermochemistry) | xtb 6.7.1, Sella 2.5.0, GoodVibes 4.3.0, pysisyphus 1.0.0 | GFN2-xTB; RRHO thermo at **298.15 K, gas phase, 1 atm**, scale 1.0, symmetry on |
| 5 | Measure the DFT-level forward demand of **every** channel on the same conf01 geometry | ORCA 6.1.1 | `%geom Scan B i j = start, end, nsteps`; 5 scans (P5, P5b, P7, PH, C1-C2 stretch) |
| 6 | Locate DFT first-order saddles for both VCP channels | Sella 2.5.0 + ORCA 6.1.1 | order-1 search, B3LYP/DEF2-SVP, seeded from the GFN2-xTB Sella candidates |
| 7 | Confirm each saddle with a Hessian and characterise its imaginary mode | ORCA 6.1.1 | `Freq`; mass-weighted bond derivative ∂d/∂q = (q_b − q_a)·û(a→b) |
| 8 | Probe the electronic state at each saddle | ORCA 6.1.1 | unrestricted triplet SP, mult 3, ⟨S²⟩ read from the output |
| 9 | Trace the intrinsic reaction coordinate | ORCA 6.1.1 | native `%irc`, MaxIter 60 (P5b) and 120 (tightened P5) |
| 10 | Establish connected products, formula and stereochemistry | RDKit (runtime `core`) | distance-derived bonds (radii + 0.45 Å; C–C < 1.42 Å ⇒ double), 3D CIP assignment |
| 11 | Independent chain-of-states search | ORCA 6.1.1 | `! NEB-TS`, 10 images, conf01 → optimised cyclopentene |

**Investigation order and why.** The single reference (conf01) was fixed *before* any channel
was measured, so that no channel could be allowed a privately more favourable reactant. The
semiempirical survey was run first for breadth (it is cheap enough to cover all four channels
plus the control), and the DFT level was then applied to the surviving candidates so that the
reported barriers rest on one consistent method and one consistent reference.

---

## 3. Candidate reactant arrangements, competing bond changes, and the actual connected products

### 3.1 Reactant arrangements

The CREST ensemble gives **15 GFN2-xTB conformers**, all with the same *cis* arm disposition
(t(C8-C1-C2-C11) within 1.1° of 0). The lowest one, **conf01**, has

* t(C10-C8-C1-C2) = **+136.86°**, t(C13-C11-C2-C1) = **−136.88°** - the arms are *splayed*,
* s(C8) = s(C11) = 1.178 Å (the two substituent arms are symmetric),
* C1-C2 = 1.5338 Å, **C10···C13 = 5.2111 Å**, **C10···C2 = 3.7548 Å**, C10···C3 = 3.7801 Å.

### 3.2 Competing bond changes and the products they give

Bond perception on the optimised geometries (validated: the optimised reactant reproduces the
supplied 3a graph **exactly** - 25 bonds, none broken or formed, formula C11H14, ring 1-2-3,
CIP 1:*S*/2:*R*) gives:

| Species | Bond broken vs 3a | Bond formed vs 3a | Double bonds | Ring | CIP | Formula |
|---|---|---|---|---|---|---|
| reactant conf01 | – | – | 11-13, 14-16, 18-20, 8-10 | 1-2-3 | 1:*S*, 2:*R* | C11H14 |
| **P5** | **1-2** | **2-10** (1.5729 Å) | 1-8, 11-13, 14-16, 18-20 | 1-2-3-8-10 | 2:*S*, 10:*R* | C11H14 |
| **P5b** | **1-3** | **3-10** (1.5562 Å) | 1-8, 11-13, 14-16, 18-20 | 1-2-3-8-10 | 2:*S*, 10:*R* | C11H14 |

Both products are therefore **different chemical species** from 3a (one bond broken, one formed,
the three-membered ring replaced by a five-membered ring), with the **complete atom inventory
preserved (C11H14)** and the **supplied starting stereochemistry carried into the product**
(the CIP label at C2 changes from *R* to *S* only because the priority order changes when C1-C2
is broken - the spatial arrangement itself is preserved, and the atom mapping is unchanged).

### 3.3 The competing channels as hypotheses

1. **VCP-P5** - the classic divinylcyclopropane-type walk: C10 attacks C2 while C1-C2 breaks.
2. **VCP-P5b** - the mirror walk: C10 attacks C3 while C1-C3 breaks.
3. **Cope-P7** - the two diene arms close onto each other (C10···C13) with a cyclopropane bond
   opening, giving a cyclohepta-1,4-diene.
4. **PH** - a [1,5]-hydrogen migration (C1-H4 breaks, H4 migrates to C16).

---

## 4. Which mechanism has the lower forward activation demand?

### 4.1 The DFT-level scan demands (all on conf01)

```
P5   d(C10-C2):  3.7500 -> 1.9000 A, 13 points, max  +82.6668 kcal/mol at d = 2.0542 A
P5b  d(C10-C3):  3.7800 -> 1.9000 A, 13 points, max  +72.7239 kcal/mol at d = 2.0567 A
P7   d(C10-C13): 5.2000 -> 1.3000 A, 15 points, max >=+114.6909 kcal/mol at d = 1.3000 A (still rising)
PH   d(C1-H4):   1.0954 ->  3.0000 A, 13 points, max >=+111.7016 kcal/mol at d = 3.0000 A (still rising)
control d(C1-C2): 1.5475 -> 2.6000 A, 12 points, max >= +32.6083 kcal/mol at d = 2.6000 A (still rising)
```

Because the P7, PH and control profiles are **still rising at their last point**, their numbers
are **lower bounds** on the true relaxed demand; because the P5 and P5b maxima are **interior**
points, their numbers are **upper bounds** on the relaxed barrier. The ordering
`P5b (72.72) < P5 (82.67) << PH (≥ 111.70) < P7 (≥ 114.69)` is therefore decisive *against* the
Cope and hydrogen-migration channels - their lower bounds are already far above both VCP
demands - but it does not by itself settle P5 against P5b.

### 4.2 The located saddles

| | P5 | P5b |
|---|---|---|
| Sella/ORCA search | job_5f8acd32 (73 evals) | job_ee0e3820 (64 evals) |
| E(saddle) | -426.8409396346901 Eh | -426.806332790740 Eh |
| ΔE vs conf01 | **+37.8566 kcal/mol** | **+59.5727 kcal/mol** |
| imaginary modes | exactly **1**, -107.92 cm⁻¹ | exactly **1**, -296.01 cm⁻¹ |
| largest mass-weighted bond derivative of that mode | **0.0024 Å/√amu** (on d(C10-C13)) | **0.7582 Å/√amu on d(C1-C3)**; d(C10-C2) = -0.5555, d(C10-C3) = -0.5146 |
| largest atomic displacements | H5 (0.546), C2 (0.451), H12, C18, H19, H22 | C1 (0.658), C3 (0.639), H4 (0.578), H6, H7, C14 |
| key distances | C1-C2 **2.6561 Å** (opened), C10···C2 **3.3420 Å** (not formed) | C1-C3 **2.3430 Å**, C10···C3 **2.8571 Å** (both partially developed) |
| triplet − singlet at the same geometry | **−13.0145 kcal/mol** (⟨S²⟩ 2.092474) | **+2.8393 kcal/mol** (⟨S²⟩ 2.057607) |

The mode analysis is the decisive discriminator. The P5b mode is the ring-opening motion
itself; the P5 mode is a floppy torsion with essentially **no** bond-forming or bond-breaking
character, and at that geometry the **triplet is 13.01 kcal/mol below the singlet**, so that
point cannot be a genuine closed-shell singlet saddle.

### 4.3 The method-dependence that is reported rather than hidden

The two levels of theory disagree about the *order* of the two VCP branches:

| Observable | P5 | P5b | ordering |
|---|---|---|---|
| GFN2-xTB scan forward demand | ≥ +90.9406 | +80.8708 | **P5b lower** |
| B3LYP/DEF2-SVP scan forward demand | +82.6668 | +72.7239 | **P5b lower** |
| GFN2-xTB located saddle | +40.7998 | +62.4163 | **P5 lower** |
| B3LYP/DEF2-SVP located saddle | +37.8566 | +59.5727 | **P5 lower** (but the P5 saddle is compromised) |
| ORCA IRC at DFT level | does not descend | 60 fwd + 54 bwd | **P5b validated** |

Both orderings are reported. The *family* answer (VCP ≫ Cope, H-migration) is stable across
both levels; the *branch* answer is settled only for P5b, because only there is the whole
evidence set self-consistent.

---

## 5. Mechanistic and electronic character: concerted, and predominantly closed-shell

This is derived from **actual path and state evidence**, not from the supplied spin label.

**Path evidence (P5b).** A native ORCA IRC was run from the located P5b saddle
(B3LYP/DEF2-SVP, MaxIter 60, monitored internals d(C1-C2), d(C10-C3), d(C10-C2)):

* **forward: 60 steps**, monotonically descending from the saddle to **−36.2241 kcal/mol**
  below it. Over the integration d(C1-C2) stays intact (1.53 → 1.51 Å) while d(C10-C3)
  contracts 2.80 → 1.82 Å and d(C10-C2) 3.13 → 2.67 Å.
* **backward: 54 steps**, descending **−55.5684 kcal/mol**, with "THE IRC HAS CONVERGED".
* The **endpoints are the species themselves**: `input_IRC_F.xyz` has bond 1-3 broken and bond
  3-10 formed, ring 1-2-3-8-10, CIP 2:*S*/10:*R* (the product); `input_IRC_B.xyz` has no broken
  or formed bond, ring 1-2-3, CIP 1:*S*/2:*R* (the reactant).

There is **no intervening minimum**: one stationary point, one downhill path on each side, and
the endpoints are the reactant and the connected product. That is the definition of a
**concerted** elementary step.

**Electronic character.** At the P5b saddle the unrestricted triplet lies **2.8393 kcal/mol
above** the singlet (⟨S²⟩ = 2.057607), so the closed-shell singlet is the lower surface at
the barrier, and there is no spin crossover to the triplet on the located path.

**Therefore: a concerted, suprafacial, predominantly closed-shell vinylcyclopropane →
cyclopentene ring opening.** The atom-mapped description is: the C1-C3 σ bond of the
cyclopropane breaks, the C10-C3 σ bond forms, and the π system moves from C8=C10 to C1=C8
(the C8-C10 bond lengthens from 1.3492 Å in the reactant to 1.5215 Å in the product, and C1-C8
shortens from 1.4753 Å to 1.3371 Å) - a formal 1,3-shift of the ring carbon C8 across the
newly formed bond.

**For the P5 branch the same test fails** (its IRC converges after 8 steps per direction having
moved only 0.31-0.34 kcal/mol, with d(C1-C2) ≈ 2.66 Å and d(C10-C2) ≈ 3.35 Å unchanged; a
tightened retry with TolRMSG 1e-5 / TolMaxG 5e-5 and a smaller initial displacement stalled at
−0.316 kcal/mol after 120 forward iterations, and at the close of the investigation its backward
branch was still sitting on the same monitored distances — d(C1-C2) = 2.66 Å, d(C10-C2) =
3.34 Å, d(C10-C3) = 3.27 Å — so the integration cannot leave the saddle neighbourhood in either
direction). That branch is therefore reported as **unresolved**, not refuted.

---

## 6. How the bridge-connected molecular organisation bears on the reaction

**Quantities.** In conf01 the arms are cis-disposed and splayed
(t(C8-C1-C2-C11) = −0.0006°, t(C10-C8-C1-C2) = +136.86°, t(C13-C11-C2-C1) = −136.88°), which
holds the two diene termini **C10···C13 = 5.2111 Å**. Over the whole 15-member CREST ensemble
the closest approach is **3.3199 Å** (conformer conf14), and the second and third closest are
3.3253 Å (conf06) and 3.3592 Å (conf13) - all of them *cis* conformers, none of them a
"closed" Cope geometry.

**The control scan makes the causal link quantitative.** Stretching the cyclopropane ring bond
alone, with no new bond formed, pushes the termini **apart** rather than together:

```
d(C1-C2)  1.5475 -> 2.6000 A   (cost >= +32.6083 kcal/mol, still rising)
d(C10-C13)  5.3789 -> 6.1351 A   (grows by 0.76 A)
d(C10-C2)   3.8193 -> 4.6949 A   (grows by 0.88 A)
```

So opening the bridge alone does **not** deliver the Cope closure; a Cope transition state would
have to be reached by a *separate* conformational reorganisation of the arms, from a conformer
that costs +5.1172 kcal/mol above conf01 in the ensemble (conf14; the nearest other
conformer, conf06, costs only +2.8046 kcal/mol), and it would have to be paid for
**before** the ring opens.

**The VCP walk needs no such reorganisation.** C10 already lies **3.7548 Å** from C2 and
**3.7801 Å** from C3 - i.e. it is already in the right place - and the electronic handle is the
strain-weakened cyclopropane bond: the GFN2-xTB Wiberg index of C1-C2 in the reactant is
**0.865**, far below the 1.78 of the adjacent C8=C10 double bond, and the bond order of C1-C3
rises to 0.96 while the C1-C2 bond is consumed.

**Quantified conclusion.** The bridge therefore acts as a *conformational gate*: it makes the
cyclopentene channels accessible from the lowest conformer at a forward demand of
72.7-82.7 kcal/mol, while the Cope closure is gated behind a conformational reorganisation
that pushes its demand to ≥ 114.7 kcal/mol - 32 kcal/mol above even the cheapest VCP route.

---

## 7. Thermodynamics (reported separately; not used to decide kinetics)

GoodVibes 4.3.0 RRHO thermochemistry on GFN2-xTB Hessians, **298.15 K, gas phase, 1 atm
standard state, scale factor 1.0, symmetry correction on**; 69 real frequencies, 0 imaginary
modes, multiplicity 1, C1 for every species:

| Species | ΔG vs conf01 |
|---|---|
| P5 (cyclopentene) | **−12.6385 kcal/mol** |
| P5b (cyclopentene) | **−12.1424 kcal/mol** |
| P7 isomer 0 (cycloheptadiene) | −6.8552 kcal/mol |
| PH ([1,5]-H-shift product) | **+3.4539 kcal/mol** |

Both cyclopentene products are thermodynamically favoured; the hydrogen-migration product is
disfavoured. These are **Gibbs free energies**, not electronic energies, and neither was used
in the kinetic comparison.

---

## 8. What was tried and did **not** work (kept distinct from the answer)

None of the following contributes a number to the supported answer; each is recorded as a
separate failed or interrupted record in `report/results.json`.

* **Four transition-state submissions rejected** (`invalid_request`): the tool bridge coerced
  `{'calculate_energy': {}}` into `{'calculate_energy': ''}`. The submissions were re-issued
  through the raw JSON-RPC helper `code/mcp_call.sh`, which preserves exact JSON types.
* **DFT transition-state searches seeded from the ORCA relaxed-scan grid maxima** (both
  branches) **relaxed back into the reactant basin**: +4.2651 kcal/mol (P5b, one imaginary mode
  76.47 cm⁻¹) and +2.8162 kcal/mol (P5, one imaginary mode 50.08 cm⁻¹), with soft modes that
  carry no ring-opening character. *The grid maxima are non-stationary points, not saddles.*
  Inspecting the two successful searches' request records showed they had been seeded from the
  **GFN2-xTB Sella candidates**, so the seed dependence is documented explicitly.
* **Two native ORCA IRC decks rejected** by ORCA itself (exit 25): `%irc Monitor_Internals`
  permits at most **three** internals and four had been used. Corrected and re-run.
* **Three GFN2-xTB chain-of-states searches** did not converge (highest interior images +93.10,
  +260.79, +269.46 kcal/mol); the PH path search failed with a backend runtime exception.
* **Five pysisyphus transition-state searches** exhausted their cycle budget; **five pysisyphus
  IRC integrations** either converged immediately (8-12 s) or stalled with a Corrector-Euler
  oscillation and non-finite coordinates.
* **Seven managed analysis submissions failed** (two NameErrors from an input dictionary used
  before definition, three valence violations in constructed product SMILES, two non-zero exits
  in the structure-splitting step). Each was diagnosed from its `failure_diagnostic.json` and
  the step re-implemented.
* **One cancelled duplicate scan** (7 s, "Job cancellation was requested", no result).
* **ORCA Hessians at the GFN2-xTB saddles carry six imaginary modes** each (P5: −257.18, −238.79,
  −146.17, −78.41, −55.11, −20.56 cm⁻¹; P5b: −328.66, −236.49, −225.17, −81.30, −69.63, −37.45
  cm⁻¹), so the semiempirical saddle energies were **not** used as barriers.
* **Two ORCA NEB-TS chains were still iterating** when the investigation closed and are
  reported as interrupted, non-converged diagnostics. At the last recorded iteration the P5
  chain (74 iterations) still had max(|F_perp|) = 7.48e-3 Eh/bohr on its interior images
  (tolerance 1e-4) with the highest interior image at +95.2407 kcal/mol above conf01 and a
  last barrier of 0.15178 Eh at image 4; the P5b chain (71 iterations) had max(|F_perp|) =
  2.33e-2 Eh/bohr with the highest interior image at +183.2515 kcal/mol and a last barrier of
  0.29204 Eh at image 6.

---

## 9. Limitations and unresolved points

1. The **P5 (C1-C2) channel is not closed**: it carries the *lowest* located stationary-point
   energy (+37.8566 kcal/mol) but that point is not a validated closed-shell saddle and its IRC
   does not descend. The branch ordering is method-dependent (see §4.3).
2. The **Cope and H-migration channels were excluded on lower bounds only**; no DFT saddle, IRC
   or product minimum was located for them.
3. Level of theory: **B3LYP/DEF2-SVP without dispersion**. Absolute barriers are level-of-theory
   estimates; the Cope barrier is the most dispersion-sensitive.
4. The NEB-TS chains are incomplete, so no independent path evidence exists for P5.
5. The triplet probes are single points at singlet geometries, not located triplet stationary
   points; a lower-lying triplet surface along the P5 path was not searched.
6. Thermodynamics are semiempirical RRHO values at 298.15 K without quasi-harmonic correction.
7. **Finite scope**: the two conjugated side arms and their cyclopropane linkage in the neutral
   singlet C11H14 molecule. No additional scaffolds, reagents, decomposition networks or
   trajectories; no measured rate or product distribution was available, and none is claimed.
8. The forward P5b IRC terminated on its **iteration cap** (60 steps) rather than on a
   convergence flag; the forward endpoint is product-like but not fully relaxed.

---

## 10. Where the evidence lives

**Managed analysis outputs**

* `outputs/execution_jobs/job_8c34e53d4a5943b794ec457d429ce595/outputs/orca_level_evidence.json`
  - consolidated DFT table (scans, saddles, modes, IRCs, NEB, products, cross-level comparison)
* `.../outputs/orca_scan_profiles.csv`, `.../orca_saddle_summary.csv`, `.../orca_irc_summary.csv`,
  `.../cross_level_comparison.csv`
* `outputs/execution_jobs/job_72e4645a853146a5b83fb596b92478df/outputs/product_connectivity_stereo.json`
  (+ `.csv`) - connectivity, ring systems, formula, CIP stereochemistry
* `outputs/execution_jobs/job_821c82cfcbc84d3ea26356dda618ef95/outputs/channel_comparison.json`
  - the GFN2-xTB survey (scans, saddles, IRCs, NEB, Wiberg orders, bridge organisation, thermo)
* `outputs/execution_jobs/job_fe106059cf8a437a994880b5bf5f405d/outputs/metrics_summary.json`
  - per-conformer geometric metrics of the 15-member CREST ensemble

**Native inputs and key outputs**

* Reactant reference: `outputs/execution_jobs/job_1b472067bbc242668a21bbcb4d111ae2/outputs/optimize_geometry/orca/8984366f7d96/job.out`
* Scan decks: `code/native/orca_scan_P5.inp`, `orca_scan_P5b.inp`, `orca_scan_P7.inp`,
  `orca_scan_PH.inp`, `orca_scan_ring.inp` (stdout under the matching `outputs/execution_jobs/...`)
* Saddles: `outputs/execution_jobs/job_5f8acd32.../transition_state_candidate.xyz` (P5) and
  `outputs/execution_jobs/job_ee0e3820.../transition_state_candidate.xyz` (P5b); Hessians
  `job_3c77e9a5.../job.out` and `job_12134f98.../job.out`; triplet probes `job_05f5826d...`
  and `job_887dc005...`
* IRC: `outputs/execution_jobs/job_1fb771de74db43478674310b5f5b1d2d/stdout.log` plus
  `input_IRC_F.xyz` and `input_IRC_B.xyz`; stalled P5 runs `job_0c962785...` and
  `job_28a4de35...`
* Products: `outputs/execution_jobs/job_f6ac248f.../job.out` (P5) and
  `outputs/execution_jobs/job_12924ff4.../job.out` (P5b)
* NEB traces (non-converged): `outputs/execution_jobs/job_826889270.../input.NEB.log` and
  `outputs/execution_jobs/job_f6508f74.../input.NEB.log`

**Reproducible analysis code**

* `code/orca_level_evidence.py` (job_8c34e53d) - the DFT evidence consolidation
* `code/product_connectivity_stereo.py` (job_72e4645a) - connectivity and stereochemistry
* `code/channel_comparison.py` (job_821c82cf) - the GFN2-xTB survey
* `code/structure_metrics.py` (job_fe106059) - conformer metrics
* `code/mcp_call.sh` - raw JSON-RPC helper used to bypass the tool bridge's JSON-type coercion

**Resource use.** 165 managed job directories: **144** scientific-engine starts (134 success,
12 partial_success, 11 failed, 4 invalid_request, 1 cancelled, 3 still running at the close) and
**21** analysis executions; **38.51 h** wall time and **183.19 core-hours**.
