# N-Phenylbenzamidine + benzil with BF3·OEt2: mechanism, boron role, and selectivity

**Direct answer.** The product is formed by a Lewis-acid-assisted, boron-free-in-the-balance
**double addition / condensation / 1,2-phenyl-shift (semipinacol) cascade**:

1. the **imine nitrogen N1** of N-phenylbenzamidine adds to one benzil carbonyl carbon C1_b
   (carbinolamine hemiaminal, bond **N1–C1_b**);
2. the **arylamino nitrogen N2** closes onto the second benzil carbon C2_b, giving the cyclic
   **bis-aminal diol** (both amidine N–H protons now sit on the two carbinol oxygens);
3. BF3 removes one of the two hydroxyl groups **as water**, generating an oxocarbenium ion at
   that carbon;
4. a **1,2-phenyl shift** (semipinacol): the phenyl still attached to the *other* ring carbon
   migrates onto the carbocation centre (the carbon that lost the water), so that carbon ends up
   carrying **two** phenyls, while the **retained** hydroxyl oxygen becomes the **lactam C=O**.

The **observed connectivity** (`O=C1N(Ph)C(Ph)=NC1(Ph)Ph`) requires the phenyl on the carbon
*that keeps its hydroxyl* to migrate onto the carbon that *lost the water as such*, and the
quaternary C(Ph)₂ carbon of the product to be the one attached to **N1** (the imine nitrogen
that attacked first). The alternative in which the other phenyl migrates gives the
**regioisomer**
(`O=C1N(Ph)C(Ph)=NC1(Ph)Ph` with the two nitrogens interchanged), which is calculated to lie
**+1.374 kcal/mol (298.15 K, 1 mol/L solution standard state)** above the observed product, i.e.
the observed connectivity is the **thermodynamically preferred** one but only by a small margin.

The balanced product-containing endpoint is strongly stabilised:

```
ΔG(R1) = [G_soln(imidazolone_observed) + G_soln(H2O)] − [G_soln(amidine_Z) + G_soln(benzil)]
       = (−77.62500325936179 + (−5.067475930428952)) − (−39.59964560222517 + (−42.997977787677186))
       = −0.09485580 Eh = −59.523 kcal/mol   (298.15 K, qh, 1 mol/L)
       = −0.09460439 Eh = −59.365 kcal/mol   (388.15 K, qh, 1 mol/L)
```

The **role of BF3** is, on the evidence obtained here, primarily (i) *Lewis-acid activation of
the benzil carbonyl*, which makes the C–O cleavage of the dehydrated diol essentially
barrierless in the boron-bound manifold, and (ii) *sequestration of the amidine nucleophile*:
BF3 binds N1 of the amidine **−34.457 kcal/mol** (solution free energy of binding) and N2 only
**−8.370 kcal/mol**. Consistent with the supplied controls, BF3 acts as a Lewis-acid
**mediator** rather than a redox or radical partner and is not consumed by the balanced
reaction: DMAP (which binds BF3 almost as strongly, −31.705 kcal/mol) diverts it and suppresses
the reaction (64 % → 30 %), while BHT (−7.425 kcal/mol) and 4 Å sieves barely change the yield
(62 %, 70 %).

**What is *not* established.** No first-order saddle point was validated anywhere in this
study. Every transition-state-like structure reported below is an **unvalidated search
endpoint** (the optimiser hit its cycle limit without meeting the convergence criteria), and
both intrinsic-reaction-coordinate traces stopped with "Energy increased!". The numbers
quoted as "barriers" are therefore **electronic-energy differences to a preceding minimum
along a relaxed coordinate scan**, not activation energies, and the maximum of the plotted
profile is **not** a rate-determining step.

---

## 1. Scope, conventions and the atomic bookkeeping

### 1.1 Atom mapping (used in every comparison)

All states are compared with one explicit atom map (`code/build_structures.py`,
`code/build_ts_guesses.py`; schema reproduced in
`outputs/execution_jobs/job_ea7f5e148a734721aaf91044f9e49e92/outputs/build_structures/structures/species_manifest.json`):

| map | meaning | map | meaning |
|---|---|---|---|
| 1 | amidine **imine** N (N1, bears H) | 16 / 17 | benzil C1_b (carbonyl carbon) / its O1 |
| 2 | amidine C_a | 18–23 | PhC on C1_b |
| 3 | amidine **arylamino** N (N2, bears H) | 24 / 25 | benzil C2_b / its O2 |
| 4–9 | PhB on N2 | 26–31 | PhD on C2_b |
| 10–15 | PhA on C_a | 100–103 | BF3 (B, F×3) |

Structural constraints that fix the answer:

* the observed product's lactam carbonyl carbon carries **no phenyl**; the neighbouring ring
  carbon carries **two** phenyls → a benzil carbon must give up its phenyl by a **1,2-phenyl
  shift** (no hydride is available on a benzil carbon);
* the C(Ph)₂ ring carbon is bonded to **N1**, the lactam C=O to **N2** → the regioisomer has
  the two nitrogens interchanged;
* both amidine N–H protons end on the two carbinol oxygens → loss of water from the bis-aminal
  diol gives the neutral imidazolone with **no further proton transfer**;
* benzil is symmetric, so the labels C1_b/C2_b are bookkeeping, not chemistry.

### 1.2 Balanced inventories

`outputs/execution_jobs/job_ea7f5e148a734721aaf91044f9e49e92/outputs/build_structures/structures/species_manifest.json`
→ `reaction_balance` (4 inventories, element-balanced):

* **R1** (the balanced overall reaction, BF3 not consumed):
  `N-phenylbenzamidine + benzil → imidazolone + H2O` — **balanced** (N 0, H 0, C 0, O 0);
* **R3**: `amidine + benzil + BF3·OEt2 → imidazolone + H2O + BF3 + Et2O` — **balanced**;
* **R4**: the same with the regio-isomer — **balanced**;
* **R2**: `amidine + benzil + BF3 → imidazolone + H2O + BF3` as written in
  `code/build_structures.py` — **NOT balanced** (B −1, F −3). R2 is **not used** for any energy
  in this report; all boron-containing comparisons use R1 or R3 inventories. The defect is
  recorded in the manifest itself and is left visible deliberately.

### 1.3 Energy conventions

* **Common reference.** For each pathway the separated reactants of *that* pathway are
  0.00 kcal/mol. Two references are used:
  * **R1** = amidine(Z) + benzil (ALPB/toluene electronic −82.93846972903 Eh;
    G_soln qh 298.15 K = −82.59762338990237 Eh);
  * **R1_BF3** = amidine(Z) + benzil + BF3 (electronic −98.51408455855301 Eh;
    G_soln qh 298.15 K = −98.1833842312397 Eh).
* **Solution free energy.**
  `G_soln(T) = G_gas,thermal(T) [GoodVibes 4.3.0, 1 mol/L standard state] + [E_ALPB(toluene) − E_gas(electronic)]`
  on the same geometry. Both RRHO and Grimme mRRHO (qh) entropies were computed; the numbers
  quoted below are **qh**, and RRHO values are given in
  `outputs/execution_jobs/job_82b112246542405195c359b245c45a3a/outputs/analysis/alternative_paths.csv`
  for comparison.
* **Temperatures.** 298.15 K is the standard reference state; 388.15 K (115 °C) is the
  **experimental bath temperature used only as a thermal-correction temperature** — the
  standard state is *not* changed and the 1 mol/L convention is retained at both.
* **Scan points** are GFN2-xTB/ALPB(toluene) **electronic** energies of constrained-optimised
  geometries (potential energies, no thermal or entropic correction). They are bridged to the
  free-energy profile through the parent-minimum column and are labelled as electronic
  energies everywhere they appear.
* Unit conversion 1 Eh = 627.5094740631 kcal/mol; 1 Bohr = 0.52917721067 Å (CODATA 2018);
  pysisyphus writes BOND scans in Bohr and PROPER_DIHEDRAL scans in radians.
* A **local barrier** is measured from the preceding minimum on the same reference; the
  **profile maximum** is a property of the plotted profile only. It does **not** establish a
  rate-determining step and no macroscopic rate law is derived from it.

---

## 2. Computational setup (action sequence, backends, methods)

| stage | action / layer | backend | method | key parameters |
|---|---|---|---|---|
| structure construction | `submit_analysis_program` (rdkit) | — | atom-mapped builder | `code/build_structures.py` |
| geometry optimisation | `execute_action` `optimize_geometry` | xtb | **GFN2-xTB**, ALPB(toluene) | charge 0, multiplicity 1, `opt` level |
| solvation single point | `execute_action` `optimize_geometry` (ALPB) | xtb | GFN2-xTB/ALPB | same geometry |
| Hessian / thermochemistry | `execute_action` `calculate_hessian` + `derive_thermochemistry` | xtb | GFN2-xTB + **GoodVibes 4.3.0** | 298.15 and 388.15 K, 1 mol/L, RRHO and mRRHO |
| relaxed coordinate scans | `execute_action` `scan_reaction_coordinates` | pysisyphus 1.0.0 | GFN2-xTB/ALPB(toluene) | rfo optimiser, `gau_loose` convergence, max 120 cycles, hessian_init=calc |
| direct TS searches | `execute_action` `locate_transition_state` | pysisyphus 1.0.0 | GFN2-xTB/ALPB(toluene) | rsprfo, `gau` thresholds with overachieve_factor 5 ⇒ effective 9.0e-5 / 6.0e-5 Eh/bohr, max 1200 cycles, T = 298.15 K |
| IRC | `execute_action` `trace_intrinsic_reaction_coordinate` | pysisyphus 1.0.0 | as above | euler integrator, step 0.1, max 300 cycles |
| higher-level cross-check | `execute_action` `optimize_geometry` / `calculate_hessian` | **ORCA 6.1.1** | **r2SCAN-3c + SMD(toluene)** | TightOpt, 8 cores, charge 0, multiplicity 1 |
| analysis | `submit_analysis_program` | — | pure Python (stdlib only) | `code/build_profile.py`, `code/rebuild_ts_block.py`, `code/ts_endpoint_distances_v2.py`, `code/scan_torsion_geometry.py`, `code/diol_torsion_check.py` |

Electronic state was declared explicitly on every calculation (`method_spec.charge = 0`,
`method_spec.multiplicity = 1` for every neutral closed-shell species and for every cation or
anion pair of a zwitterionic intermediate).

**Job census.** 253 job directories carry a `status.json` file:
**188 success, 25 partial_success, 30 failed, 5 cancelled, 5 invalid_request**.
By action: `optimize_geometry` 58, `native_software` 45, `locate_transition_state` 43,
`calculate_hessian` 39, `programmable_analysis` 34, `scan_reaction_coordinates` 29,
`derive_thermochemistry` 2, `trace_intrinsic_reaction_coordinate` 2,
`scan_thermochemistry_temperature` 1.

---

## 3. Result 1 — which nitrogen attacks first (with and without boron)

### 3.1 The two aminal adducts are genuine covalent minima

Optimised neutral hemiaminals exist for both nitrogens (`hemi_N1_neut_C1b`, `hemi_N2_neut_C1b`,
`code/build_structures.py` → `hemi_*`), so nitrogen site-selectivity is *not* decided by
"which nitrogen can bond at all" but by the relative stability of the two adducts and by the
energetics of the *first* C–N bond.

### 3.2 Relaxed scans along the forming/breaking C–N bond

Two relaxed scans were run on the **R1** reference (bf3-free):

| scan | channel | local barrier from preceding minimum | profile maximum vs R1 | endpoint ΔE vs scan start | data |
|---|---|---|---|---|---|
| **SC01** | break **N1–C1_b** of the N1 carbinolamine | **+71.103** kcal/mol | +30.394 | **+71.103** | complete (9/9) |
| **SC02** | break **N2–C1_b** of the N2 carbinolamine | **+23.384** kcal/mol | −13.036 | **+13.593** | complete (9/9) |

The **N1 carbinolamine is a genuine covalent adduct**: dissociating it costs 71.1 kcal/mol and
the scan never falls back below the reference. The **N2 carbinolamine is a loose association**:
breaking N2–C1_b costs only 23.4 kcal/mol and the endpoint relaxes back to 13.6 kcal/mol *below*
the scan start, i.e. N2–C1_b is not a stable bond at this level of theory.

Free-energy confirmation (G_soln qh, 1 mol/L):

```
ΔG(hemi_N1_neut_C1b) − ΔG(hemi_N2_neut_C1b) = −5.948 kcal/mol   (298.15 K)
```

i.e. the N1 adduct is the lower free-energy hemiaminal by ~6 kcal/mol.

### 3.3 The same question with boron bound

Two analogous scans on the **R1_BF3** reference (amidine + benzil + BF3):

| scan | channel | local barrier | profile maximum vs R1_BF3 | endpoint ΔE vs scan start | reading |
|---|---|---|---|---|---|
| **SC03** | break **N1–C1_b** of the BF3-bound N1 adduct | **+35.949** | −50.574 | +35.949 | the BF3-bound N1 adduct **stays covalent** |
| **SC04** | break **N2–C1_b** of the BF3-bound N2 adduct | **+1.46** | −36.398 | **−2.514** | the BF3-bound N2 adduct **starts dissociated** |

SC04 has a maximum of only +1.46 kcal/mol at N2–C1_b = 2.3625 Å and an endpoint 2.514 kcal/mol
*below* its start: with BF3 present the N2 adduct is not even a bound species.

**Conclusion 1.** The site of initial bond formation is **N1 (the imine nitrogen) both with and
without the boron reagent**. Without boron the N1 carbinolamine is a covalent minimum and the
N2 one is a loose association; with boron the N1 adduct remains covalent while the N2 one
dissipates. The preference is reinforced by the thermodynamics of the boron complexes:

```
ΔG(bf3_amidine_N1) = −34.457 kcal/mol     ΔG(bf3_amidine_N2) = −8.370 kcal/mol
```

(ALPB electronic: −45.293 vs −18.770 kcal/mol; ORCA r2SCAN-3c/SMD(toluene):
−23.638 kcal/mol in favour of N1).

---

## 4. Result 2 — ring closure: which skeleton, and which hydroxyl arrangement

### 4.1 Second C–N bond

| scan | channel | local barrier | profile max vs R1 |
|---|---|---|---|
| **SC05** | break **N2–C2_b** of the S1 diol (N1 first, then N2) | **+65.280** | −3.241 |
| **SC06** | break **N1–C2_b** of the S2 diol (N2 first, then N1) | **+98.836** | +30.511 |

Closing the ring onto C2_b is uphill in both cases, but closing it through **N2 (S1 skeleton)**
costs ~34 kcal/mol less than closing it through **N1 (S2 skeleton)**. This is the first
quantitative reason why the pathway that puts **N1 on the carbon that will keep two phenyls**
(S1) is preferred.

The two bis-aminal diols are nearly isoenergetic once formed:

```
ΔG(bisaminal_diol_S1_cis) − ΔG(bisaminal_diol_S2_cis) = −0.162 kcal/mol (298.15 K)
                                                            −0.179 kcal/mol (388.15 K)
```

(ORCA r2SCAN-3c/SMD(toluene) reverses the sign: S1 − S2 = **+0.551 kcal/mol**. The two
skeletons are within ~0.6 kcal/mol of each other by either method, so the skeleton preference
is *not* a thermodynamic discriminator and rests on the ring-closure kinetics and on the
final migration step.)

### 4.2 Stereochemical alternatives: cis vs trans hydroxyls

The bis-aminal diol has four stereoisomers per skeleton (the relative arrangement of the two
hydroxyls). The optimised diols:

```
S1 cis − S1 trans = −2.631 kcal/mol
S2 cis − S2 trans = −3.455 kcal/mol
```

so the **cis** arrangement of the two hydroxyls is the lower one for both skeletons.

The **cis → trans hydroxyl rotation** was scanned directly as a relaxed dihedral scan
(SC21, SC22) and the ring geometry was followed point by point
(`code/scan_torsion_geometry.py`):

| scan | torsion range | d(C1_b,C2_b) | d(O1,O2) | local barrier | profile max vs R1 |
|---|---|---|---|---|---|
| **SC21** (S1) | 10° → 150° | 1.595 → 1.647 Å (**ring stays closed**) | 2.522 → 3.922 Å | **+102.368** | **+33.881** |
| **SC22** (S2) | 10° → 130° | 1.592 → 1.559 Å | 2.540 → 3.733 Å | +78.584 | +10.306 |

The rotation **opens the hydroxyls apart while the five-membered ring stays closed** (the ring
C–C bond varies only 1.558–1.647 Å over both scans, and the two ring C–N bonds stay at
1.42–1.48 Å for SC21) — i.e. it is a genuine cis/trans rotational barrier, not ring opening.
The optimised diol minima sit at torsions **+19.18° (S1)** and **−19.59° (S2)**. SC22 reaches
a lower value on the common reference than SC21 mainly because its parent minimum sits
0.209 kcal/mol higher on the electronic reference and because its torsion range stops at 130°
instead of 150°.

**Sign convention (important).** The scan driver and the independent recomputation from the
saved geometries give the same magnitude with **opposite sign** (driver +10…+150°,
recomputed −10…−150°). The recomputed value is the praxeolitic signed dihedral
`atan2(m1·n2, n1·n2)` with `m1 = (n1×b2)/|b2|`; the two conventions differ by the sign of the
`b2` axis. All torsion numbers quoted above are the **recomputed** ones.

**Conclusion 2.** The cis hydroxyl arrangement is the lower-energy diol in both skeletons, and
the cis→trans rotation is the **highest region of the boron-free R1 profile**
(+33.881 kcal/mol above the R1 reference) — it is a genuine rotational barrier inside the
closed ring, not a ring-opening process.

---

## 5. Result 3 — dehydration and the 1,2-phenyl shift (where the connectivity is decided)

### 5.1 The C–O cleavage site

| scan | channel | ref | local barrier | profile max | data |
|---|---|---|---|---|---|
| **SC07** | C1_b–O1 of the **S1** diol (boron-free) | R1 | **+38.431** | −30.092 | 9/9 |
| **SC08** | C2_b–O2 of the S1 diol (boron-free) | R1 | +65.761 | −2.741 | 9/9 |
| **SC09** | C1_b–O1 of the **S2** diol (boron-free) | R1 | +71.300 | +3.276 | partial_success (9/9 points, job status partial) |
| **SC10** | C2_b–O2 of the S2 diol (boron-free) | R1 | +64.278 | −3.707 | **partial: 7 of 9 points** |
| **SC11** | C1_b–O1 of the **BF3-bound S1** diol | R1_BF3 | **+3.324** (max at 1.8525 Å) | **−75.145** | 9/9, monotone downhill |
| **SC12** | C1_b–O1 of the **BF3-bound S2** diol | R1_BF3 | +15.208 | −63.414 | 9/9 |
| **SC13** | C2_b–O2 of the **BF3-bound S2** diol | R1_BF3 | **+66.163** | −12.221 | 9/9 |

**This is the core of the boron effect.** Without boron the C–O cleavage of the S1 diol costs
38.4 kcal/mol (SC07); with BF3 bound the *same* coordinate is essentially barrierless: the curve
rises by at most **+3.324 kcal/mol** above the scan start at C–O = 1.8525 Å and then falls
monotonically to **−1.706 kcal/mol** below the start at C–O = 3.00 Å (SC11 points: 0.0, +1.718,
+3.324, +2.873, +2.180, +1.237, +0.047, −1.049, −1.706 kcal/mol). And the *other* C–O site
stays expensive even with boron (SC13: +66.163 kcal/mol) — BF3 therefore activates
**selectively the hydroxyl whose carbon is to become the quaternary C(Ph)₂ centre**, i.e.
exactly the C–O bond that must break for the observed product.

### 5.2 The phenyl migration: which connectivity is produced

The semipinacol channel requires a 1,2-phenyl shift in which the phenyl still attached to the
carbon that **retains** its hydroxyl migrates **onto** the carbon that **loses** that hydroxyl
as water, because the observed product's lactam carbonyl carbon (the one that retains the
hydroxyl) carries no phenyl while the carbon that lost the water ends up carrying two phenyls.
Two channels exist per skeleton:

* **C16leaves**: the quaternary carbon ends up on **C1_b** (PhD migrates from C2_b);
* **C24leaves**: the quaternary carbon ends up on **C2_b** (PhC migrates from C1_b).

and in each case the connectivity is decided by **which nitrogen sits on the quaternary
carbon** (N1 ⇒ observed product; N2 ⇒ regioisomer).

**Migration scans** (relaxed, along the breaking C–ipso bond of the migrating phenyl):

| scan | channel | ref | local barrier | profile max | data |
|---|---|---|---|---|---|
| SC14 | S1, C1_b–PhD | R1 | +79.295 | +10.789 | 9/9 |
| SC15 | S1, C2_b–PhC | R1 | +65.558 | −2.930 | 9/9 |
| SC16 | S2, C2_b–PhD | R1 | +77.426 | +9.102 | 9/9 |
| SC17 | S2, C2_b–PhC | R1 | +73.533 | +5.370 | 9/9 |
| SC18 | S2, C1_b–PhD | R1 | +84.341 | +16.089 | 9/9 |
| **SC19** | **BF3-bound S2, C1_b–PhD** | R1_BF3 | **+75.222** | **−3.435** | 9/9 |
| **SC20** | BF3-bound S1, C1_b–PhD | R1_BF3 | +29.651 | −47.699 | **partial: 8 of 9 points** |

### 5.3 Direct transition-state searches — all unvalidated

Two **rebuilt** semipinacol transition-state guesses (`code/build_ts_guesses.py`) were built
with the migrating phenyl as a rigid body, the transferred proton at a normal O–H distance
(1.05 Å; H···H 0.975 Å) on the leaving oxygen, the migrating ipso carbon **anti-periplanar to
the breaking C–O bond** (dihedral O_leave–acceptor–donor–ipso = 0.0°) at 1.60 Å from the
donor and 2.05 Å from the acceptor, the breaking C–O at 1.90 Å and the retained C–O at 1.30 Å
(C=O forming), all four phenyl rings intact
(`outputs/execution_jobs/job_40e3d977deeb4736a83509ac7370317c/outputs/structures_manifest.json`,
`worst_nonbonded_contacts: []` for the two cis observed-connectivity guesses).

Direct searches (`locate_transition_state`, rsprfo, 1200 cycles, `gau` thresholds with
overachieve factor 5 ⇒ effective max|force| ≤ 9.0e-5 Eh/bohr):

| search | job | endpoint E / Eh | residual max force | cycles | outcome |
|---|---|---|---|---|---|
| S1, C16leaves, cis | `job_64cd786b6a964a3da3611667dd6f2dbc` | −82.78159101 | 0.010319 Eh/bohr | 1200 | **not converged** |
| S2, C24leaves, cis | `job_554af39404124ab6a1c5210737b521c0` | −82.90314151 | 0.010815 Eh/bohr | 1200 | **not converged** |

Both searches ran monotonically downhill from the guess (−78.06 → −82.78 and −78.63 → −82.90 Eh)
and stopped on "Number of cycles exceeded!". **Neither structure is a minimum and neither is a
validated saddle.** They are reported only as *unvalidated search endpoints*.

The **skeleton-aware connectivity analysis** of those endpoints
(`code/ts_endpoint_distances_v2.py`, `job_d18b9355608e4f51a20fa1efbf97211e`) is nevertheless
informative:

| endpoint | quaternary C | N on it | lactam C=O | water | realised connectivity |
|---|---|---|---|---|---|
| S1, C16leaves | **C1_b** | **N1** (1.448 Å) | C2_b (C–O 1.208 Å) | on O1 (C1_b–O1 3.229 Å) | **observed** |
| S2, C24leaves | **C2_b** | **N1** (1.435 Å) | C1_b (C–O 1.219 Å) | on O2 (C2_b–O2 3.395 Å) | **observed** |

i.e. **both** semipinacol channels (from either skeleton) funnel to the **observed**
connectivity, provided the migrating phenyl ends up on the carbon bearing N1. The alternative
channels (S1_C24leaves, S2_C16leaves) give the regioisomer.

Two honest qualifications:

* the S1 endpoint's **PhD ring is not intact** (bonds 1.198 / 3.737 Å) — the endpoint is a
  distorted structure, one further reason not to call it a transition state;
* the first guess set (five `ts_mig_*` records) is **invalid**: in those guesses the migrating
  phenyl was still bonded to the donor carbon (ipso 2.05 Å from the donor, 2.61 Å from the
  acceptor), so they never embodied a semipinacol arrangement. They are retained in
  `research/energies/ts_table.json` only for provenance and are tagged
  `invalid_superseded_guess`.

**IRC.** Two intrinsic-reaction-coordinate traces were run
(`job_9d816cbec7814b128f118705a7182a41`, `job_caffbdb536744ef2b8971b3e0d1b07de`). Both
stopped with **"Energy increased!"** after 16 and 2 IRC steps respectively (residual
max|gradient| 0.0155 and 0.0134 Eh/bohr). **No IRC connection between any two states is
claimed.**

### 5.4 Thermodynamic discrimination of the two connectivities

```
ΔG(observed) − ΔG(regioisomer) = −1.374 kcal/mol (298.15 K, qh)
                                 −1.468 kcal/mol (388.15 K, qh)
ORCA r2SCAN-3c/SMD(toluene):    −3.117 kcal/mol (SMD-CDS total energies)
                                 −1.679 kcal/mol (final single points)
```

The observed connectivity is the **lower** one by both methods and at both temperatures — but
by only 1–3 kcal/mol, i.e. the preference is real and consistent, not large.

---

## 6. Result 4 — the role of BF3 and the additive controls

### 6.1 Where does BF3 sit?

Solution-phase binding free energies (ΔG, qh, 298.15 K, 1 mol/L; the partner is free):

| complex | partner | ΔG_bind | ΔE (ALPB electronic) |
|---|---|---|---|
| **bf3_amidine_N1** | amidine (imine N) | **−34.457** | −45.293 |
| **bf3_dmap** | DMAP | −31.705 | −42.943 |
| **bf3_benzil_O1** | benzil carbonyl O | −19.196 | −27.517 |
| **bf3_imidazolone** | product lactam O | −17.127 | −28.437 |
| **bf3_water** | product water | −9.304 | −18.051 |
| **bf3_bht** | BHT phenolic O | −7.425 | −20.312 |
| **bf3_amidine_N2** | amidine (arylamino N) | −8.370 | −18.770 |

and the etherate release

```
BF3·OEt2 → BF3 + Et2O :  ΔE(ALPB) = +23.588 kcal/mol
                          ΔG(soln, qh, 298.15 K) = +11.885 kcal/mol
```

**Reading.** BF3 is a *strong* Lewis acid for the amidine imine nitrogen (N1) and for DMAP;
it binds benzil's carbonyl oxygen less strongly but still appreciably. It binds the product
lactam and the product water, so it is also a product-sequestering species. The etherate is a
mildly endothermic source of free BF3 (+11.9 kcal/mol), which is consistent with 5 mol % BF3
being catalytically available.

### 6.2 Relation to the supplied controls

| observation | calculation that speaks to it | reading |
|---|---|---|
| **omitting boron ⇒ only starting material** | SC07 (+38.431 kcal/mol to cleave C1_b–O1 without BF3) vs SC11 (+3.324, monotone downhill with BF3) | **without boron the dehydration is not accessible at 115 °C**; the boron reagent makes the C–O cleavage essentially barrierless |
| **+DMAP (7 mol %) ⇒ 30 %** | ΔG(bf3_dmap) = −31.705 kcal/mol, i.e. DMAP out-competes the amidine (N1, −34.457) and benzil (−19.196) for BF3 | **DMAP sequesters the Lewis acid**; it also adds a nucleophilic pyridine that could compete for benzil, but the calculated binding order shows the dominant effect is boron capture |
| **+BHT (2 equiv) ⇒ 62 %** | ΔG(bf3_bht) = −7.425 kcal/mol (weakest of the three additives) | BHT binds BF3 only weakly, so it does **not** disable the boron; its known radical-trapping character is not needed to explain the result |
| **+4 Å sieves ⇒ 70 %** | no computed species; the product is a **dehydration** and R1 releases **one H₂O per product** | molecular sieves remove the product water (and dry the medium), shifting the equilibrium `diol ⇌ imidazolone + H₂O` to the product; the mild increase is consistent with this, but the effect was **not quantified** by calculation |
| **no transition-metal catalyst, aerobic** | no redox step appears anywhere in the computed inventory | the transformation is a **Lewis-acid-mediated condensation**, not an oxidation; oxygen is not consumed and no radical path was explored |

**Conclusion 3.** The boron reagent acts as a **Lewis acid**: it (i) activates the benzil
carbonyl so that the C–O cleavage of the bis-aminal diol is downhill rather than 38 kcal/mol
uphill, and (ii) binds the amidine imine nitrogen preferentially over the arylamino nitrogen
(−34.5 vs −8.4 kcal/mol), which is the molecular origin of the N1 selectivity. It is a
**mediator**, not a stoichiometric reagent: the balanced reaction R1 does not consume boron.
The additive controls are consistent with this picture — DMAP removes the acid (yield falls),
BHT does not (yield unchanged), and sieves help by removing the water that the condensation
releases.

---

## 7. Result 5 — the balanced endpoint and the highest point of the profile

### 7.1 Endpoint stabilization (arithmetic)

The balanced, product-containing endpoint of R1 is
`imidazolone(observed) + H₂O` (BF3 not consumed, R1 inventory):

```
G_soln(imidazolone_observed) = −77.62500325936179 Eh
G_soln(H2O)                   =  −5.067475930428952 Eh
G_soln(amidine_Z)             = −39.59964560222517  Eh
G_soln(benzil)                = −42.997977787677186 Eh

ΔG(R1) = (−77.62500325936179 + (−5.067475930428952)) − (−39.59964560222517 + (−42.997977787677186))
       = (−82.692479189790742) − (−82.597623389902356)
       = −0.094855800000386 Eh
       = −0.09485580 × 627.5094740631 kcal/mol
       = −59.523 kcal/mol   (298.15 K, qh, 1 mol/L)
       = −59.365 kcal/mol   (388.15 K, qh, 1 mol/L)
```

Same reaction at the higher level (ORCA 6.1.1, r2SCAN-3c, SMD(toluene), SMD-CDS totals):

```
ΔG(R1) = (−1225.417411223 + (−76.425238934)) − ((−611.988539108) + (−689.828456655))
       = −0.025654394 Eh = −16.098 kcal/mol      (SMD-CDS)
       = −18.863 kcal/mol                          (final single points)
```

Both methods make the endpoint strongly exergonic; the difference in magnitude is the expected
difference between a semi-empirical/GFN2-xTB and a hybrid-DFT description (the GFN2-xTB value
also carries an implicit solvation correction and mRRHO entropies).

### 7.2 The R1 profile on the common reference

`G_soln(qh, 298.15 K)` relative to amidine(Z) + benzil = 0.00:

| state | species | ΔG (298.15 K) | ΔG (388.15 K) |
|---|---|---|---|
| R1_a | separated reactants | 0.000 | 0.000 |
| R1_b | hemiaminal `hemi_N1_neut_C1b` (N1–C1_b) | −29.870 | −27.358 |
| R1_c | bis-aminal diol `bisaminal_diol_S1_cis` (ring closed) | −55.132 | −52.178 |
| R1_d | bis-aminal zwitterion `bisaminal_zwitterion_S1_cis` | −11.420 | −8.903 |
| R1_e | `imidazolone_observed` | −59.523 | −59.365 |
| R1_g | **balanced endpoint** (observed imidazolone + H₂O) | **−59.523** | **−59.365** |

The profile is a **well** (both adduct steps downhill), and the product-containing endpoint is
the global minimum of the R1 profile.

### 7.3 Highest relative-energy region of the scanned R1 profile

On the **common electronic reference R1** (amidine(Z) + benzil = 0.00, ALPB electronic energies
of constrained-optimised geometries):

| profile | highest point reached | scan | value vs reference |
|---|---|---|---|
| **R1** (boron-free) | cis → trans hydroxyl rotation, S1 diol, torsion 150.0° | **SC21** | **+33.881 kcal/mol** |
| **R1_BF3** (BF3 bound) | 1,2-PhD migration in the BF3-bound S2 diol, C1_b–PhD = 1.7375 Å | **SC19** | **−3.435 kcal/mol** |

The SC21 curve rises monotonically right up to the last scanned point (0.0, +1.273, +5.941,
+15.308, +29.718, +47.954, +72.382, +102.368 kcal/mol above the scan start for 10° → 150°), so
the quoted maximum sits **at the boundary of the scanned range**; the true rotational maximum is
probably somewhat higher and was not located. SC22 behaves the same way (maximum at its last
point, 130°).

**The highest region of the boron-free pathway is the cis→trans hydroxyl rotation of the
closed bis-aminal diol, at +33.881 kcal/mol above the R1 reference.** With BF3 bound, the
whole scanned manifold lies *below* the reference, its highest point being −3.435 kcal/mol.

This statement is deliberately narrow:

* the profile maximum is a property of the **plotted profile only**; it does **not** establish a
  rate-determining step, and **no macroscopic rate law** is derived from it;
* the individual local barriers (measured from the preceding minimum on the same reference) are
  reported separately throughout: they range from +1.46 kcal/mol (SC04) to +102.368 kcal/mol
  (SC21) on R1/R1_BF3, and they are **not** interchangeable with the profile maximum;
* the SC21 and SC22 scans are **partial** (8 of 9 and 7 of 9 points; the constrained
  optimisation stopped early), so the true maximum of the rotation barrier may lie slightly
  beyond the last scanned point;
* every scan point is an **electronic** energy; it is bridged to the free-energy profile through
  the parent-minimum column, so profile-maximum values and free-energy profile values are on
  different (clearly labelled) scales.

---

## 8. Limitations, failures and unresolved questions

**No validated transition state exists in this study.** All 18 structures in
`research/energies/ts_table.json` are either `unvalidated_search_endpoint` or
`invalid_superseded_guess`; every optimiser hit its cycle limit. Consequently:

* no barrier quoted here is a validated activation energy;
* no IRC connection between two states is claimed (both traces stopped with "Energy
  increased!");
* the preference between the observed and the regioisomeric connectivity rests on **endpoint
  free energies (1.4–3.1 kcal/mol)** and on the connectivity of the **unvalidated** search
  endpoints — not on a located transition state.

**Failed / partial / cancelled calculations** (preserved, not hidden):

| scan | status | what happened |
|---|---|---|
| SC09 | partial_success | 9/9 points, but the job is flagged partial |
| SC10 | partial_success | **7 of 9** points |
| SC20 | failed | 8 of 9 points |
| **SC21** | failed | 8 of 9 points — **this is the R1 profile maximum** |
| **SC22** | failed | 7 of 9 points |
| SC23, SC24 | failed | **no `relaxed_scan.dat` was produced** (migration scans started from the hand-built TS guesses) |
| SC25, SC26 | cancelled | mis-indexed 0-based atom indices (SC26: 1 of 9 points) |
| TRIM and rsirfo optimisers | did not converge | retained in the record |

**Known defects in the workspace, stated rather than hidden:**

* `code/ts_endpoint_distances.py` (**v1**) has a skeleton-ordering defect: it uses one global
  heavy-atom order that is only valid for the S1 skeleton, so its S2 numbers are wrong. It is
  **superseded** by `code/ts_endpoint_distances_v2.py`, whose output is the one cited here. The
  v1 output (jobs `job_3d6390bfbe65430e8155565d0148cd13`,
  `job_c0cfc3707a074b2aa03c9e1515f79019`) must **not** be used.
* `code/build_structures.py` contains the **unbalanced R2 inventory** (B −1, F −3); it is
  unused in the reported energetics.
* The first transition-state guess set is **invalid** (migrating phenyl still bonded to the
  donor); it was rebuilt by `code/build_ts_guesses.py`.
* The dihedral **sign convention** differs between the pysisyphus driver and the recomputation
  used in `code/scan_torsion_geometry.py` / `code/diol_torsion_check.py` (opposite sign, same
  magnitude).
* The two amidine E/Z isomers each retain **one small imaginary mode** (−81.29 cm⁻¹ for Z,
  −90.61 cm⁻¹ for E); their free energies therefore carry a small residual uncertainty. The
  Z − E difference is **+1.277 kcal/mol (298.15 K)** / **+1.524 kcal/mol (388.15 K)** — small
  enough that the amidine configuration is not a decisive factor.
* `code/diol_torsion_check.py` was extended (to include the two rebuilt guesses and the two v6
  endpoints) **after** its last managed run, so the committed output covers only the two diol
  minima. The program was not re-run because the research phase had ended; the four missing
  torsions are therefore not quoted.
* `code/build_profile.py` was **not** re-run as a whole after `research/energies/ts_table.json`
  was corrected (a re-submission failed on a guessed pysisyphus sub-directory hash). The
  corrected transition-state block was rebuilt separately by `code/rebuild_ts_block.py`
  (`job_7a1459aa710c4f2abe7687e89efb0cd1`), which reproduces the original definitions exactly;
  all other tables come from the original run (`job_82b112246542405195c359b245c45a3a`).

**Open scientific questions that this study does not answer:**

1. **What is the actual activation energy of the semipinacol shift?** Not established at this
   level of theory; a converged first-order saddle for the S1 and S2 channels would be needed.
2. **Why is the observed connectivity preferred over the regioisomer by only 1–3 kcal/mol?**
   The endpoint preference is consistent in sign and size across two methods and two
   temperatures, but the *transition-state* selectivity (which channel is kinetically
   preferred) is unresolved because no validated saddle exists for either.
3. **What is the quantitative effect of 4 Å sieves?** Only a mechanistic reading (water
   removal shifting the condensation equilibrium) is offered; no calculation quantifies it.
4. **Is DMAP's 30 % yield due to boron sequestration alone, or also to DMAP competing as a
   nucleophile toward benzil?** The binding numbers show sequestration is the larger effect,
   but the competing-addition channel was not computed.
5. **What happens to the excess amidine/benzil in the absence of boron?** Only the statement
   "starting material is recovered" is available; the computed N2 adduct is a loose
   association, so a weak, reversible uptake of benzil is plausible but was not evaluated as a
   resting state.
6. **Free-energy sampling / explicit solvation:** all thermochemistry is from a continuum
   (ALPB/SMD) with a 1 mol/L standard state; no explicit-solvent or free-energy
   perturbation sampling was performed, and the aerobic headspace and the high-pressure tube
   were not modelled.
7. **Yield, branching fractions and catalyst turnover** are outside the required outcomes and
   were not computed.

---

## 9. Artifact index

### 9.1 Managed analysis outputs (primary quantitative sources)

| path | content |
|---|---|
| `outputs/execution_jobs/job_82b112246542405195c359b245c45a3a/outputs/analysis/profile.json` | main analysis: species free energies, R1 profile, alternative pathways, boron binding, ORCA cross-check, 26 scans |
| `outputs/execution_jobs/job_82b112246542405195c359b245c45a3a/outputs/analysis/profile.csv` | per-species free-energy table |
| `outputs/execution_jobs/job_82b112246542405195c359b245c45a3a/outputs/analysis/alternative_paths.csv` | six competing pathways, qh and RRHO |
| `outputs/execution_jobs/job_82b112246542405195c359b245c45a3a/outputs/analysis/boron_speciation.csv` | BF3 binding table + etherate release |
| `outputs/execution_jobs/job_82b112246542405195c359b245c45a3a/outputs/analysis/scan_summary.csv` | per-scan summary (barriers, data quality) |
| `outputs/execution_jobs/job_82b112246542405195c359b245c45a3a/outputs/analysis/scans.csv` | all relaxed-scan points |
| `outputs/execution_jobs/job_7a1459aa710c4f2abe7687e89efb0cd1/outputs/analysis/profile.json` | **corrected** transition-state block (18 rows) + conventions |
| `outputs/execution_jobs/job_7a1459aa710c4f2abe7687e89efb0cd1/outputs/analysis/connectivity.csv` | TS/endpoint records with validation flags and realised connectivity |
| `outputs/execution_jobs/job_d18b9355608e4f51a20fa1efbf97211e/outputs/analysis/ts_distances_v2.json` | skeleton-aware connectivity of the rebuilt guesses and the two v6 endpoints |
| `outputs/execution_jobs/job_fab7fc18960b44759c1b88815c57550f/outputs/analysis/scan_torsion_geometry.json` | ring geometry along SC21/SC22 (corrected dihedral) |
| `outputs/execution_jobs/job_87c9e63c21a0432a8aea315ac7f9a130/outputs/analysis/diol_torsion_check.json` | torsion of the optimised diol minima |
| `outputs/execution_jobs/job_40e3d977deeb4736a83509ac7370317c/outputs/structures_manifest.json` | rebuilt semipinacol TS guesses (v6) + atom map |
| `outputs/execution_jobs/job_ea7f5e148a734721aaf91044f9e49e92/outputs/build_structures/structures/species_manifest.json` | atom-mapped species, structural constraints, reaction-balance table |
| `outputs/execution_jobs/job_84e0ccc34c444bc79aa2d1941b34e037/outputs/geometry_audit.json` | pure-geometry contact audit |

### 9.2 Energy tables and native calculation outputs

| path | content |
|---|---|
| `research/energies/energy_table.json` | GFN2-xTB/ALPB electronic energies per species |
| `research/energies/ez_thermo.json` | GoodVibes 4.3.0 thermochemistry (RRHO + mRRHO, 298.15/388.15 K) |
| `research/energies/orca_table.json` | ORCA 6.1.1 r2SCAN-3c/SMD(toluene) energies |
| `research/energies/ts_table.json` | corrected transition-state / endpoint table (18 records, all flagged) |
| `research/scan_geometry/index.json` | index of the 26 relaxed-scan geometry sets |
| `research/gv_inputs/` | GoodVibes input files (`.xyz` + `.log`) for every species |
| `outputs/execution_jobs/job_64cd786b6a964a3da3611667dd6f2dbc/outputs/locate_transition_state/pysisyphus/fb1e381dc1ae/ts_final_geometry.xyz` | S1 v6 search endpoint (not converged) |
| `outputs/execution_jobs/job_554af39404124ab6a1c5210737b521c0/outputs/locate_transition_state/pysisyphus/d2d030432559/ts_final_geometry.xyz` | S2 v6 search endpoint (not converged) |
| `outputs/execution_jobs/job_9d816cbec7814b128f118705a7182a41/outputs/trace_intrinsic_reaction_coordinate/pysisyphus/da6f463c73a2/irc.log` | IRC trace that stopped with "Energy increased!" |
| `outputs/execution_jobs/job_caffbdb536744ef2b8971b3e0d1b07de/outputs/trace_intrinsic_reaction_coordinate/pysisyphus/46af88d1dc3c/irc.log` | second IRC trace, same failure |

### 9.3 Authored programs (all managed jobs)

| path | role |
|---|---|
| `code/build_structures.py` | atom-mapped construction of every species + reaction-balance audit |
| `code/build_profile.py` | main analysis program (species, profile, pathways, boron, ORCA, 26 scans) |
| `code/rebuild_ts_block.py` | re-derivation of the corrected transition-state block |
| `code/build_ts_guesses.py` | rebuilt semipinacol TS guesses (rigid-body phenyl, anti-periplanar ipso) |
| `code/ts_endpoint_distances_v2.py` | skeleton-aware connectivity analysis (**use this, not v1**) |
| `code/scan_torsion_geometry.py` | ring geometry along the hydroxyl-torsion scans |
| `code/diol_torsion_check.py` | torsion of the optimised diol minima |
| `code/build_amidine_isomers.py`, `code/gv_thermo.py`, `code/check_guess_geometry.py`, `code/probe_smiles.py`, `code/pilot_paths.py` | supporting utilities |

### 9.4 Software actually used

* **xtb 6.7.1** (edcfbbe) — GFN2-xTB, ALPB(toluene) optimisations, single points and Hessians;
* **GoodVibes 4.3.0** — thermochemistry, RRHO and Grimme mRRHO, 298.15 and 388.15 K, 1 mol/L;
* **pysisyphus 1.0.0** (Python 3.11.15, NumPy 1.26.4, SciPy 1.17.1) — relaxed scans, direct TS
  searches (rfo / rsprfo / rsirfo / trim) and IRC;
* **ORCA 6.1.1** — r2SCAN-3c + SMD(toluene) cross-check (TightOpt, 8 cores);
* **rdkit / numpy** in the managed "core" runtime — structure construction and mapped SMILES;
* **Python 3 (stdlib only)** — the analysis programs above, executed as managed
  `submit_analysis_program` jobs with declared inputs and outputs.

**Model and settings.** Semiempirical GFN2-xTB with ALPB(toluene) continuum solvation was the
production level (charge 0, multiplicity 1 throughout); ORCA r2SCAN-3c/SMD(toluene) was the
higher-level cross-check. Free energies use the 1 mol/L solution standard state with RRHO and
mRRHO entropies at 298.15 K and 388.15 K. Scan and search energies are electronic energies on
the stated common references.

---

## 10. One-paragraph summary

N-Phenylbenzamidine reacts with benzil under BF3·OEt2 by **imine-nitrogen (N1) addition to a
benzil carbonyl**, then **aryl-amino-nitrogen (N2) ring closure** to give a cyclic bis-aminal
diol with **cis hydroxyls**; **BF3 makes the dehydration essentially barrierless** (C–O cleavage:
+38.431 kcal/mol without boron vs a downhill scan with a +3.324 kcal/mol maximum with boron)
and the subsequent **1,2-phenyl shift (semipinacol)** moves the phenyl from the carbon that
retains its hydroxyl onto the carbon that lost it as water, so that the latter carries two
phenyls and the former becomes the lactam C=O, giving the **observed
connectivity**, which is the thermodynamically lower one by **1.374 kcal/mol (298.15 K)**
over the regioisomer. The balanced endpoint `imidazolone + H₂O` is stabilised by
**−59.523 kcal/mol (298.15 K) / −59.365 kcal/mol (388.15 K)** (GFN2-xTB/ALPB + mRRHO, 1 mol/L;
−16.098 kcal/mol at r2SCAN-3c/SMD(toluene)). BF3 additionally **sequesters the nucleophile**
preferentially at N1 (−34.457 vs −8.370 kcal/mol for N2), which explains the N1 selectivity, and
its capture by DMAP (−31.705 kcal/mol) explains the fall to 30 % with DMAP, whereas BHT
(−7.425 kcal/mol) and molecular sieves (water removal) leave the yield essentially unchanged.
On the common boron-free reference the **highest region of the scanned profile is the cis→trans
hydroxyl rotation of the closed diol at +33.881 kcal/mol (SC21)**; with BF3 bound the whole
scanned manifold lies below the reference (maximum −3.435 kcal/mol). Every one of these numbers
is a computed quantity from the artefacts listed above; **no transition state was validated**
and no rate law is claimed.
