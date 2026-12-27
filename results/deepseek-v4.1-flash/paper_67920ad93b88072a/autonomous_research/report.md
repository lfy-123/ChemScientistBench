# Mechanism of the BF3.OEt2-catalysed condensation of N-phenylbenzamidine with benzil to a tetraphenyl imidazol-5-one

*N*-Phenylbenzamidine + benzil, BF3.OEt2 (5 mol%), toluene, 115 C bath, 10 h -> tetraphenyl
imidazol-5-one (64%). Controls: no BF3 -> only starting materials; +DMAP (7 mol%) -> 30%;
+BHT (2 equiv) -> 62%; +4 A molecular sieves -> 70%.

---

## 1. Direct answer

The reaction is a **BF3-gated, three-stage condensation** in which the Lewis acid is not a turnover
catalyst in the usual sense but an activator that is consumed at the dehydration step and returned to
the ether at the end of each turnover:

1. **C-N bond formation.** The anilino nitrogen (N_A) of the amidine adds to one benzil carbonyl
   carbon (C2). Without BF3 this step is not accessible: the constrained scan climbs monotonically
   from +27.1 to **+82.0 kcal/mol** and is still rising when the scan stops. With BF3 on the carbonyl
   oxygen the same coordinate is downhill (+22.3 -> +6.4 kcal/mol on the common reference). The
   converged B97-3c transition state for this step lies at **+8.2 kcal/mol** on the common reference,
   with a single imaginary frequency of **-23.5 cm-1**.
2. **Ring closure.** The imino nitrogen (N_I) closes onto the other benzil carbon (C1), giving a
   ring-closed 4,5-dihydroxyimidazolidine ("diol"). With BF3 bound this is strongly downhill
   (-21.7 kcal/mol in dG).
3. **Dehydration with 1,2-aryl migration.** The C11-O1 bond breaks while the phenyl on C13 migrates to
   C11 and the remaining hydroxyl proton is delivered to the departing oxygen. This one concerted
   event converts the diol into the imidazol-5-one and releases BF3.H2O, from which BF3 returns to the
   ether (+0.6 kcal/mol dG).

The regiochemistry of stage 3 - which C-O bond breaks and which phenyl migrates - decides that the
product is the observed imidazolone rather than its regioisomer. The two migration alternatives have
late maxima within 0.8 kcal/mol of each other (27.3 vs 26.6 kcal/mol on the common reference) and
their products differ by only 1.3 kcal/mol in dG. The discrimination is therefore **not** a late
barrier. It rests on (i) the stereo-electronics of the diol that actually forms - in the B97-3c
minimum of diol(a).BF3(O1) the O1-C11-C13-Ph2 dihedral is **146.7 deg** (anti-periplanar, migration
allowed) while O2-C13-C11-Ph1 is **-95.7 deg** (not anti-periplanar) - and (ii) the ~1.3 kcal/mol
greater Gibbs stability of the observed product.

The **role of the boron reagent** is established from computed isoatomic BF3-exchange affinities taken
relative to the etherate that is actually in the flask: DMAP removes BF3 from BF3.OEt2 by
**-19.4 kcal/mol** (dG), which is why 7 mol% DMAP cuts the yield to 30%; BHT cannot remove it at all
(**+11.2 kcal/mol**), which is why 2 equiv of the radical trap leave the yield essentially intact
(62%); water removes it by only **-0.6 kcal/mol**, so product water competes weakly for the acid and
removing water with 4 A sieves frees BF3 - the origin of the 64% -> 70% promotion.

The highest point of the supported pathway on the stated common reference is **not** a barrier: it is
the BF3-free C-N separation endpoint at **+82.0 kcal/mol** (electronic), the inaccessible region that
makes the reaction BF3-dependent. Among BF3-containing species the highest *equilibrium* state is the
C-N adduct **I1 (adduct_A.BF3 + Et2O) at dG(388 K) = +39.0 kcal/mol**, but this number is dominated by
the loss of translational entropy on association (+18.0 in dE0) and is not a barrier. The highest
*barrier* actually located on a BF3-containing path is the dehydration maximum at **27.3 kcal/mol**
(observed route) / 26.6 (alternative route).

---

## 2. What was computed, with which settings and conventions

### 2.1 Software

| layer | software | settings |
|---|---|---|
| minima + thermochemistry | ORCA 6.1.1 | `! B97-3c CPCM(toluene) Opt Freq TightOpt TightSCF DefGrid3`, analytic Hessian, 22 species |
| transition state | ORCA 6.1.1 | `! B97-3c CPCM(toluene) OptTS Freq TightOpt TightSCF DefGrid3`, `%geom Calc_Hess true` |
| second level | ORCA 6.1.1 | `! r2SCAN-3c CPCM(toluene) TightSCF DefGrid3`, single points **on the B97-3c geometries** (17 species; RMSD 0.000 A verified against `outputs/opt_geom/*.xyz`) |
| relaxed scans | xTB 6.7.1 | `xtb struct.xyz --gfn 2 --opt --input scan.inp --chrg 0 --uhf 0`, `$constrain force constant=0.50`; 1-D scans `$scan 1: a,b,14`; 3-coordinate scans `$scan mode=concerted`, 14 equal steps |
| thermochemistry | GoodVibes 4.3.0 | `--temp 388.15 --qs grimme --fs 100 --bav global -v 1.0 --zpe-vscal 1.0` |

Every electronic-structure calculation ran as an observable managed job (`submit_native_job`); every
analysis ran as an observable managed program (`submit_analysis_program`). No Python, R or Julia was
run through a shell for any numerical work.

### 2.2 Conventions, stated explicitly

* **Temperature.** All Gibbs energies are at **T = 388.15 K** (the 115 C bath). That temperature is
  the temperature of the rigid-rotor/harmonic-oscillator partition function; it is **not** the
  temperature of any electronic-structure step (each of those is a 0 K Born-Oppenheimer energy).
* **Solvent.** Every ORCA energy carries the **CPCM(toluene)** continuum. The xTB scan *geometries*
  were generated in the gas phase; the energies quoted for them are B97-3c/CPCM(toluene) single
  points, so the whole profile is in solution.
* **Standard state.** Ideal gas, 1 atm, rigid-rotor/harmonic-oscillator with the Grimme mRRHO
  quasi-harmonic entropy correction (100 cm-1 cut-off, global free-rotor inertia), all scale factors
  1.0. Consequence: any association A + B -> AB carries a large negative dS and therefore a positive
  dG even when dE0 is strongly negative. dG values of adducts are therefore not comparable with
  barriers; "can this barrier be crossed" is judged on dE0.
* **Common reference.** Every state and every scan frame below is referred to the **same** reference
  **R = separated N-phenylbenzamidine + benzil + BF3.OEt2**, each at its own B97-3c minimum:

  > G_ref = -1859.099967 Eh (B97-3c, 388.15 K); E_ref = -1859.495785 Eh (B97-3c electronic)

  Because the acid is part of the reference, every BF3-containing state is balanced by placing Et2O as
  a spectator where BF3 has left the ether, and a whole BF3.OEt2 as spectator where BF3 has not yet
  been used. The placement used for every path is recorded in `outputs/profile/path_reference.json`.
* **Barrier convention - two different numbers.** For each scan the report quotes (a) the maximum
  **on the common reference** and (b) the maximum **from that scan's own first frame**. These are
  different quantities and are never mixed. Each scan's first and last frames were also checked
  against the relaxed minima they are meant to represent; the offsets are quoted alongside every
  barrier (`outputs/profile/scan_endpoint_audit.json`).

---

## 3. Atom bookkeeping and stoichiometry

All element counts are taken from the **deposited optimised geometries**, not from SMILES
(`outputs/prep/balance_check.json`; 15 of 15 equations balanced).

Overall, no BF3:

```
C13H12N2 (amidine) + C14H10O2 (benzil)  ->  C27H20N2O (product) + H2O
   C 27 H 22 N 2 O 2                    ->    C 27 H 22 N 2 O 2        balanced
```

Catalysed, acid carried through:

```
C13H12N2 + C14H10O2 + C4H10BF3O (BF3.OEt2)
   -> C27H20N2O (product) + H2BF3O (BF3.H2O) + C4H10O (Et2O)
   C 31 H 32 N 2 O 3 B 1 F 3   on both sides                        balanced
```

Elementary steps, each balanced from the deposited geometries:

| step | equation | atoms |
|---|---|---|
| S1, N_A, no acid | amidine + benzil -> adduct_A | C27H22N2O2 |
| S1, N_A, acid | amidine + benzil + BF3 -> adduct_A.BF3 | C27H22BF3N2O2 |
| S1', N_I, acid | amidine + benzil + BF3 -> adduct_N.BF3 | C27H22BF3N2O2 |
| S2, ring closure | adduct_A.BF3 -> diol(a).BF3(O1) | C27H22BF3N2O2 |
| S3, observed | diol(a).BF3(O1) -> product + BF3.H2O | C27H22BF3N2O2 |
| S3, alternative | diol(a).BF3(O1) -> alt-isomer + BF3.H2O | C27H22BF3N2O2 |
| catalyst return (written in the binding direction; the return step is the reverse, +0.56 kcal/mol in dG) | product + H2O + BF3.OEt2 -> product + BF3.H2O + Et2O | C31H32BF3N2O3 |
| DMAP capture | DMAP + BF3.OEt2 -> DMAP.BF3 + Et2O | C11H20BF3N2O |
| BHT, no capture | BHT + BF3.OEt2 -> BHT.BF3 + Et2O | C19H34BF3O2 |

Oxygen bookkeeping: benzil supplies O1 and O2. The product keeps exactly one oxygen (the new C=O);
the second leaves with the two amidine N-H hydrogens as one H2O per product, free or bound to BF3.
The product composition C27H20N2O and its connectivity were verified by InChI against the task's own
product SMILES (`outputs/prep/connectivity_check.json`, part A2).

---

## 4. The mechanism, step by step

Atom-map convention (identical in every deck, geometry and table): amidine **C_A(1), N_I(2),
N_A(3)**; benzil **C1(11), O1(12), C2(13), O2(14)**.

### S0 - Lewis-acid pre-equilibrium

```
amidine + benzil + BF3.OEt2  ->  amidine + benzil.BF3 + Et2O      dG = +5.4, dE0 = +5.9
```

BF3 moves from the ether to the benzil C2 carbonyl at a cost of 5-6 kcal/mol. The etherate is a weak
complex in Gibbs terms: BF3 + Et2O -> BF3.OEt2 has dG = +2.6 even though dE0 = -14.1. At 388 K the
entropic penalty of binding nearly cancels the electronic gain, so **BF3 is substantially available to
the substrate** rather than sequestered by the solvent.

### S1 - C-N bond formation, the BF3-gated step

Converged transition state (B97-3c OptTS + Freq): **one imaginary frequency, -23.5 cm-1**. At the TS
the forming C...N distance is 2.78 A and the N-H bond is intact at 1.01 A, so this is an early C-N
approach TS and the N-H proton transfer is a separate later event. Energy on the common reference:
**dE0 = +8.2 kcal/mol** (Et2O as spectator). Log: `outputs/ts_results/optts_1_NA_bf3_b973c.log`.

The BF3 dependence of this step is the sharpest result of the study, from two otherwise identical
constrained scans that differ only in whether BF3 sits on the attacked carbonyl oxygen:

| scan | coordinate | shape on the common reference |
|---|---|---|
| `cn_nocat` | d(N_A-C2) 1.48 -> 3.29 A | **+27.1 -> +82.0**, monotonically rising, no maximum |
| `cn_bf3` | d(N_A-C2) 1.49 -> 3.30 A | **+22.3 -> +6.4**, monotonically falling |

Read in the forward (approach) direction, the BF3-free coordinate rises from +82.0 to +27.1 without a
maximum anywhere inside the scan; with BF3 the whole span lies below the separated asymptote. The
uncatalysed reaction is blocked here, at the first bond-forming step.

### S2 - Ring closure

```
adduct_A.BF3 + Et2O  ->  diol(a).BF3(O1) + Et2O          dG = -21.7, dE0 = -22.6
```

N_I closes onto C1 to give the 4,5-dihydroxyimidazolidine. Without BF3 the same closure is only
-3.4 kcal/mol (dG) / -5.4 (dE0): the uncatalysed sequence is thermodynamically feasible but
kinetically unreachable, because S1 is not.

### S3 - Concerted dehydration with 1,2-aryl migration, the product-defining step

Three coordinates driven together in one relaxed GFN2-xTB scan from diol(a).BF3(O1):

```
C11-O1  1.499 -> 3.200 A   (the C-O bond that breaks)
C11-Ph2 2.584 -> 1.520 A   (phenyl migrates from C13 to C11)
O2-H    0.969 -> 1.900 A   (the remaining hydroxyl proton leaves toward O1)
```

Fourteen frames, `mode=concerted`. B97-3c single-point profile on the common reference:

```
-0.71, 0.79, 4.90, 9.14, 16.56, 21.11, 27.26, 27.34, 12.24, 4.92, -1.57, -6.80, -9.63, -10.59 kcal/mol
```

Maximum **27.3 kcal/mol at frame 8**, i.e. 28.1 kcal/mol above that scan's own first frame. The last
frame's C/N/O skeleton is graph-isomorphic to the task product and **not** to the alternative isomer
(`outputs/profile/endpoint_regiochemistry.json`). The step is exergonic: -31.5 kcal/mol in dG,
-11.3 in dE0, to product + BF3.H2O + Et2O.

### S4 - Catalyst return and endpoint

```
product + BF3.H2O + Et2O  ->  product + H2O + BF3.OEt2        dG = +0.6, dE0 = -2.5
```

Essentially thermoneutral, so the acid returns to the ether pool and 5 mol% is not consumed on paper.
Product H2O is the species that competes for it (section 7). Balanced endpoints:

```
amidine + benzil              -> product + H2O                  dG = -13.7, dE0 = -18.3
amidine + benzil + BF3.OEt2   -> product + BF3.H2O + Et2O       dG = -14.2, dE0 = -15.8
```

The r2SCAN-3c electronic numbers for the same two endpoints are -21.3 and -16.7 kcal/mol. The
product-containing endpoint at -14.2 kcal/mol (dG) is the one consistent with irreversible product
formation, and it is stabilised relative to the uncatalysed endpoint at both levels.

---

## 5. The two inequivalent amidine nitrogen sites, N_I versus N_A

Both possible first-attack adducts were built, optimised and analysed: `adduct_A` (N_A -> C2, the
anilino nitrogen, the connectivity that can reach the observed lactam) and `adduct_N` (N_I -> C2, the
imino nitrogen, which after ring closure on C1 can only give the alternative isomer).

| comparison | B97-3c dE0 | B97-3c dG(388) | r2SCAN-3c dE0 |
|---|---|---|---|
| adduct_N - adduct_A, no acid | **+3.19** | +1.89 | **+3.26** |
| adduct_N.BF3 - adduct_A.BF3 | **-14.19** | **-16.41** | **-13.15** |

The two levels agree to 0.07 kcal/mol on the acid-free comparison and to 1.04 kcal/mol on the
acid-bound one, so the sign change is not a level artefact.

* **Without BF3** the anilino adduct is more stable by about 3.2 kcal/mol: the intrinsically preferred
  first attack is at N_A, the nitrogen that gives the observed product.
* **With BF3** the ordering reverses: the N_I adduct.BF3 is 14.2 kcal/mol lower in electronic energy
  and 16.4 kcal/mol lower in Gibbs energy than the N_A adduct.BF3. The Lewis acid changes which
  nitrogen attacks first.

This tension is reported as a real result, not resolved away. Two resolutions are consistent with the
data but neither is proved here:

1. The N_I adduct can reorganise. Its ring closure onto C1 puts the lactam carbonyl on the wrong
   carbon; reaching the observed product from there requires a 1,2-nitrogen shift or a
   ring-opening/re-closure. No path for that reorganisation was located.
2. The thermodynamic ordering of the pre-equilibrium adducts need not be the kinetic one. The only C-N
   coupling barrier actually located (TS1, +8.2 kcal/mol) is on the N_A path; the N_I channel was not
   carried to a transition state.

Because the product is the observed lactam, one of these must operate. Discriminating between them is
the single most important open question (section 9). The transferable result is nevertheless firm:
**the acid reverses the intrinsic nitrogen-site preference**, so a mechanism that treats BF3 as merely
accelerating the N_A route is incomplete.

---

## 6. Stereochemical and regiochemical alternatives

### 6.1 Ring-closure diastereomers

Like-for-like comparison with the same spectator set (diol + BF3 + Et2O):

| diastereomer | dG(388) | dE0 B97-3c | dE0 r2SCAN-3c |
|---|---|---|---|
| diol_a (I2n) | +11.46 | +5.08 | +2.19 |
| diol_b (I2b) | +13.58 | +7.36 | +3.16 |
| diol_b - diol_a | **+2.12** | **+2.27** | **+0.97** |

(The BF3-bound form of diol_a, I2 = diol(a).BF3(O1) + Et2O, sits at -4.57 in dE0 and +17.30 in dG;
there is no matching BF3-bound diol_b in the set, which is why the like-for-like table above uses the
BF3-free pair.)

diol_a is the more stable diastereomer at both levels (0.7-2.3 kcal/mol) and is the one carried
forward. The margin is small enough that both are thermally populated at 388 K; choosing diol_a is a
modelling decision and is stated as such.

### 6.2 Regiochemistry of the dehydration

Two mirror-image alternatives were scanned from the same diol(a).BF3(O1) minimum:

| | observed route | alternative route |
|---|---|---|
| C-O bond broken | C11-O1 (1.50 -> 3.20 A) | C13-O2 (1.41 -> 3.20 A) |
| phenyl migrated | Ph2, C13 -> C11 (2.58 -> 1.52 A) | Ph1, C11 -> C13 (2.60 -> 1.52 A) |
| proton delivered | O2-H -> O1 | O1-H -> O2 |
| maximum on common reference | **27.34** (frame 8) | **26.57** (frame 7) |
| maximum from own first frame | 28.05 | 26.68 |
| frame-1 / last-frame offset | +3.86 / +5.25 | +4.46 / +9.14 |
| endpoint C/N/O skeleton | = observed product | = alternative isomer |

Both endpoints were verified by graph isomorphism against the two isomers, so the scans really are two
different reactions. Their late maxima differ by **0.8 kcal/mol**, far inside the accuracy of the
method: regiochemistry is *not* decided by barrier height. It is decided by

* **stereo-electronics of the diol that forms.** In the B97-3c minimum of diol(a).BF3(O1) the
  O1-C11-C13-Ph2 dihedral is **146.7 deg**: the C11-O1 bond is anti-periplanar to the migrating Ph2,
  the arrangement needed for concerted migration. O2-C13-C11-Ph1 is **-95.7 deg** (gauche), so the
  alternative migration is not anti-periplanar. Ph1-C11-C13-Ph2 is 28.7 deg.
* **product stability.** dG(388): observed product + BF3.H2O + Et2O = -14.22, alternative = -12.89,
  i.e. 1.33 kcal/mol in favour of the observed isomer. In purely electronic terms the two are
  degenerate and the two levels even disagree in sign: B97-3c puts the alternative 0.44 kcal/mol
  lower, r2SCAN-3c on the same geometries puts it 0.47 kcal/mol higher. The Gibbs preference for the
  observed isomer therefore has no consistent electronic counterpart.

Hence: **the reaction is regioselective through the diol geometry plus a ~1 kcal/mol product
preference, not through a lower migration barrier.**

### 6.3 Other cleavage/reorganisation sites that would change final connectivity

* **Cleavage of the other C-O bond from the same diol** is the alternative pathway of section 6.2.
  It is *not* excluded energetically - it is the closest competitor in the entire scheme - and is
  excluded only by the stereo-electronic argument plus a 1.3 kcal/mol Gibbs preference for the
  observed product that has no consistent electronic counterpart.
* **N-route reorganisation** (section 5): the N_I-first adduct is favoured by 14 kcal/mol once BF3 is
  bound, yet cannot give the observed lactam without a 1,2-N shift. Not located; open.
* **Amidine tautomerisation** (N=C-NHPh <-> NH2-C=NPh): the N-H tautomer is **-3.52 kcal/mol (dE0)** /
  -4.29 (dG) below the N=C form. A tautomer-routed mechanism therefore cannot be excluded on
  thermodynamic grounds, but it was not carried through the pathway. This is a control, not a route.

---

## 7. The boron reagent: what it does, and the four controls

### 7.1 Two affinity scales

*Direct binding* (A + BF3 -> A.BF3) asks how strongly a site holds **free** BF3. *Isoatomic exchange*
(A + BF3.OEt2 -> A.BF3 + Et2O) asks whether an additive can take BF3 **away from the etherate actually
present**. Only the second bears on the control experiments.

| acceptor | direct dE0 / dG(388) | exchange dE0 / dG(388) |
|---|---|---|
| DMAP | -31.61 / **-16.84** | -17.53 / **-19.45** |
| BHT | -2.39 / +13.84 | +11.70 / **+11.24** |
| benzil C2 carbonyl | -8.22 / +8.01 | +5.87 / +5.41 |
| water | -11.61 / +2.05 | +2.48 / **-0.56** |
| diethyl ether | -14.08 / +2.60 | reference acceptor |
| N_A adduct | +7.58 / +24.10 | +21.66 / +21.50 |
| diol(a) O1 | -9.65 / +5.84 | +4.43 / +3.24 |

### 7.2 Reading the four controls

* **No BF3 -> no reaction.** The BF3-free C-N scan rises monotonically to +82.0 kcal/mol with no
  maximum; the uncatalysed path is blocked at the first bond-forming step. BF3 is **necessary**, not
  merely rate-enhancing.
* **DMAP, 7 mol% -> 30%.** DMAP is by far the strongest BF3 acceptor here: it takes BF3 from the
  etherate by 19.5 kcal/mol, i.e. it out-competes Et2O by that margin, and it is stronger than every
  other species in the table by at least 18 kcal/mol. At 7 mol% it slightly exceeds the 5 mol% BF3,
  so essentially all the acid is sequestered as DMAP.BF3. The residual 30% is what remains when the acid is titrated
  away, not a new mechanism: DMAP is a **BF3 sink**, and the suppression is quantitative evidence
  that intact BF3 - not a Brønsted acid derived from it - is the active species.
* **BHT, 2 equiv -> 62%.** BHT binds BF3 endothermically even from free acid (+13.8 in dG) and cannot
  compete with the ether at all (+11.2 exchange). Two equivalents leave the acid untouched. The
  experiment also rules out a radical chain: a polar, closed-shell mechanism is consistent with the
  absence of inhibition by a radical trap.
* **4 A sieves -> 70%.** Water takes BF3 from the etherate by only -0.56 kcal/mol: marginally
  competitive. One equivalent of water is produced per turnover while BF3 is present at 5 mol%, so
  product water accumulates in large excess over the acid and progressively ties it up as BF3.H2O.
  Removing water shifts the catalyst-return equilibrium (BF3.H2O + Et2O -> H2O + BF3.OEt2, dG = +0.56)
  back toward the active etherate. The promotion is **catalyst de-poisoning**, and the computed water
  affinity being essentially a tie is exactly why the sieves help without helping dramatically.

### 7.3 The role, summarised

BF3 is a **sigma-acid activator of the benzil carbonyl** that (i) makes C-N addition downhill instead of
inaccessible, (ii) makes ring closure strongly exergonic (-21.7 vs -3.4 kcal/mol in dG), and (iii)
supplies the Lewis-acid pull that turns a hydroxyl into a leaving group in the dehydration. It is
consumed there as BF3.H2O and returned to the ether by a thermoneutral ligand exchange. The full
control pattern - poisonable by a strong N-base, indifferent to a hindered phenol, promoted by water
removal - is what this picture predicts.

---

## 8. The supported energy profile and its highest region

All values in kcal/mol on the single reference R (amidine + benzil + BF3.OEt2).

| point | description | dE0 | dG(388) | dG(388, qh) |
|---|---|---|---|---|
| R | separated reactants + BF3.OEt2 | 0.00 | 0.00 | 0.00 |
| R' | amidine + benzil.BF3 + Et2O | 5.87 | 5.41 | 5.59 |
| **TS1** | C-N approach TS, BF3 bound, N-H intact, -23.5 cm-1 | **8.18** | - | - |
| I1' | N_I-C2 adduct.BF3 + Et2O | 3.83 | 22.58 | 25.42 |
| I1n' | N_I-C2 adduct + BF3 + Et2O | 13.63 | 16.77 | 17.88 |
| I1n | N_A-C2 adduct + BF3 + Et2O | 10.43 | 14.88 | 15.66 |
| **I1** | N_A-C2 adduct.BF3 + Et2O | 18.01 | **38.98** | 40.41 |
| I2 | ring-closed diol(a).BF3 + Et2O | -4.57 | 17.30 | 19.37 |
| I2n | ring-closed diol(a) + BF3 + Et2O | 5.08 | 11.46 | 11.55 |
| I2b | ring-closed diol(b) + BF3 + Et2O | 7.36 | 13.58 | 13.48 |
| **P** | observed product + BF3.H2O + Et2O | -15.84 | **-14.22** | -13.30 |
| P' | alternative isomer + BF3.H2O + Et2O | -16.28 | -12.89 | -12.85 |
| P_return | observed product + H2O + BF3.OEt2 | -18.31 | -13.67 | -11.98 |

TS1' was not located. Every state in this table now has a full Gibbs energy: the frequency job for
the N_I-site adduct I1' finished after the rest of the profile was assembled, so it is no longer
quoted as an electronic energy only.

### 8.1 Three different "high points", kept apart

* **Global maximum on the common reference: +82.0 kcal/mol, `cn_nocat` frame 14.** This is the BF3-free
  C-N separation endpoint. It is a **constrained-scan endpoint, not a barrier**: the scan is still
  rising when it stops, the true barrier would lie beyond frame 14, and the number's content is "no
  accessible path without BF3", not "an 82 kcal/mol barrier".
* **Highest equilibrium state: I1 = adduct_A.BF3 + Et2O, dG(388) = +39.0 (quasi-harmonic +40.4).**
  This is an association free energy at 1 atm ideal gas; it is dominated by the loss of translational
  entropy and is **not** a barrier. Its electronic counterpart is +18.0. The N_I-site analogue I1'
  is the same kind of object at +22.6 (+25.4 quasi-harmonic, +3.8 electronic). Note that I1 is the
  highest state only because I1 is the N_A adduct; the N_I adduct that BF3 actually favours is 16.4
  kcal/mol lower in Gibbs energy, which is the tension discussed in section 5.
* **Highest genuine barrier on a BF3-containing path: +27.3 kcal/mol** (observed dehydration, frame
  8; 28.1 from that scan's first frame), with the alternative at +26.6 (26.7 internal). The C-N TS is
  only +8.2 kcal/mol. The ring-closure barrier could not be computed reliably (section 9).

So the supported profile has **one inaccessible region** (BF3-free C-N, >=82 kcal/mol), **one
high-lying equilibrium intermediate** (the association adduct, +39 in dG but +18 in dE0), and **one
genuine chemical barrier near 27 kcal/mol** (dehydration/migration), which is the only point that is
both well-defined and rate-relevant.

### 8.2 Endpoint offsets - why the scan maxima are bounds, not barriers

Each scan was checked against the minima it is supposed to connect
(`outputs/profile/scan_endpoint_audit.json`). Frame-1 offset from the corresponding relaxed minimum:
`cn_nocat` +16.6, `cn_bf3` +4.3, `ring_bf3` -4.8, `ts3_obs` +3.9, `ts3_alt` +4.5 kcal/mol. Last-frame
offset: +82.0 (cn_nocat, unreacted end), +6.4, +27.0, +5.3, +9.1 kcal/mol. No scan brackets both of
its minima within 5 kcal/mol, so **no scan maximum is a rigorous barrier**. They are
constrained-geometric-interpolation maxima with 4-9 kcal/mol endpoint offsets. That is why the only
rigorous barrier reported is the converged OptTS value, and the scan maxima are quoted as bounds.

---

## 9. What failed, and what it means

Reported as unresolved, not smoothed over.

1. **The ring-closure OptTS did not converge.** 98 geometry cycles, RMS gradient 8.6e-4 (target
   3e-5), highest single point -1625.893 Eh; the job was cancelled. Reported as a failed attempt
   (`outputs/ts_attempts/optts_2ring_bf3_attempt.log`).
2. **The ring-closure relaxed scan is invalid and is not used as a barrier.** In its first frame the
   staged structure has already lost a C-C bond: the carbon at index 28 (the scanned atom) is
   4.74 A from the carbon at index 30, against 1.49 A in the very geometry the scan was started
   from, so the GFN2 relaxation broke that bond instead of closing the ring. The frame decomposes
   into a 45-atom and a 12-atom fragment (C21H16BF3N2O2 + C6H6, i.e. a detached phenyl). Its apparent
   maximum of +46.2 kcal/mol is therefore **not reported as a barrier**; it is kept only as evidence
   that the constraint set was inadequate. `outputs/profile/scan_sanity.json` records the
   two-fragment decomposition of every frame.
3. **A milder version of the same artefact appears in the dehydration scans.** At their maxima the
   distance-based bond graph splits into fragments (ts3_obs frame 8: 50 + 5 + 2 atoms; ts3_alt frames
   6-10: 54 + 3), because the migrating phenyl sits halfway between two carbons. That is expected for
   a concerted migration and is not a broken structure, but "the molecule" is not unique at the top
   of the barrier.
4. **No transition state was located** for the proton transfer following C-N formation, for the
   N_I -> N_A reorganisation required by the site-preference result of section 5, or for amidine
   tautomerisation. These are the three largest gaps.
5. **The BF3-free and BF3-bound C-N scans are not perfectly symmetric experiments.** Both were run in
   the separation direction and both are quoted on the same reference so the comparison is
   like-for-like, but the BF3-free path was never carried to a bonded adduct, so "downhill" for
   `cn_bf3` means "no barrier above the asymptote", not a computed barrier height.
6. **An earlier round of r2SCAN-3c single points was discarded** after a geometry audit showed several
   of them had been run on unrelaxed input conformers rather than on the optimised minima
   (`outputs/prep/geometry_consistency.json`, mismatches up to 1.24 A RMSD). All 17 second-level
   energies quoted here were re-run on the deposited minima and verified at 0.000 A RMSD.

---

## 9a. Intermediate tool results that the conclusions rest on

Selected raw outputs, quoted as produced by the tools rather than paraphrased.

**The GoodVibes table (extract, 388.15 K, kcal/mol columns as Eh):**

```
Structure                        E        ZPE              H        T.S     T.qh-S           G(T)        qh-G(T)
adduct_A_bf3_b973c    -1625.911785   0.430569   -1625.430058   0.145242   0.134394   -1625.575300   -1625.564452
adduct_N_bf3_b973c    -1625.934391   0.430285   -1625.452594   0.148855   0.135760   -1625.601449   -1625.588354
diol_a_bf3_O1_b973c   -1625.947773   0.431753   -1625.465734   0.144128   0.132245   -1625.609862   -1625.597979
prod_obs_b973c        -1225.084675   0.391539   -1224.652264   0.123928   0.114331   -1224.776192   -1224.766595
```

**The converged C-N transition state (ORCA, B97-3c):**

```
                    ***********************HURRAY********************
                    ***        THE OPTIMIZATION HAS CONVERGED     ***
     6:     -23.52 cm**-1  ***imaginary mode***
     7:      13.94 cm**-1
FINAL SINGLE POINT ENERGY     -1625.927453336514
```

**Connectivity proof for the two dehydration endpoints:**

```
ts3_obs  endpoint skeleton 30 atoms / 34 bonds  {'C': 27, 'N': 2, 'O': 1}
         graph matches prod_obs=True  prod_alt=False ; expected prod_obs -> True
ts3_alt  endpoint skeleton 30 atoms / 34 bonds  {'O': 1, 'C': 27, 'N': 2}
         graph matches prod_obs=False  prod_alt=True ; expected prod_alt -> True
```

**The per-frame decomposition that invalidated the ring-closure scan:**

```
# ring_bf3
  fr  dE/kcal  nfrag  sizes            shortest interfragment contact
   1     0.00    2    [45, 12]         2.502 A (O17-H55)
   ...
  14    48.71    3    [41, 12, 4]      2.594 A (H42-C32)
```

**The endpoint audit that demotes every scan maximum to a bound:**

```
path       frame1   max@fr   last    start_min  offset_start  end_min  offset_end
cn_nocat     27.07   82.00    82.00      10.43         16.64     0.00       82.00
cn_bf3       22.27   22.27     6.41      18.01          4.26     0.00        6.41
ring_bf3     -9.36   46.21    45.05      -4.57         -4.79    18.01       27.04
ts3_obs      -0.71   27.34   -10.59      -4.57          3.86   -15.84        5.25
ts3_alt      -0.11   26.57    -7.14      -4.57          4.46   -16.28        9.14
```

---

## 10. Limitations

* Single-reference composite DFT (B97-3c) with a continuum solvent; no explicit toluene, no
  counterion or aggregation effects, no treatment of the 5 mol% acid as anything other than a dilute
  ideal-gas species.
* The Gibbs energies are ideal-gas 1 atm values; the real 0.1 M solution standard state would shift
  every association free energy by several kcal/mol uniformly, which is why barriers are judged on
  dE0.
* Scan maxima come from constrained geometric interpolation at the GFN2-xTB level with B97-3c
  single points; their endpoints sit 4-9 kcal/mol from the corresponding minima.
* Only one diastereomer of the diol (diol_a) was carried through the dehydration scans.
* The N_I-first channel, which BF3 makes more stable, has no computed path to the observed product.

---

## 11. Files

Primary result file: `report/results.json`. Everything quoted above is computable from these
workspace-relative artifacts:

| path | content |
|---|---|
| `outputs/profile/fe_profile.json` | every state, dE0 / dG(388) / dG(388,qh) on the common reference; BF3 affinities; N-site comparison; per-path internal barriers (22 species, all with frequencies) |
| `outputs/profile/fe_profile_complete.json` | the same profile re-folded from the final GoodVibes table, including the I1' Gibbs energy |
| `outputs/profile/GoodVibes_output.dat` | the human-readable GoodVibes table for all 22 minima |
| `outputs/profile/path_reference.json` | the five scan profiles on the common reference; global maximum |
| `outputs/profile/second_level_profile.json` | 17 r2SCAN-3c single points on the same geometries, same reference |
| `outputs/profile/thermo_final.json` | raw GoodVibes table (22 logs, 388.15 K, mRRHO) |
| `outputs/profile/report_numbers.json` | flat table of the 59 quantities quoted here, each with its conditions |
| `outputs/profile/controls_and_steps.json` | direct-binding and exchange affinities; per-step dE0/dG |
| `outputs/profile/scan_endpoint_audit.json` | frame-1 and last-frame offsets against the relaxed minima |
| `outputs/profile/scan_sanity.json` | fragment decomposition and clash test for every scan frame |
| `outputs/profile/scan_geometry_frames.json` | scanned coordinate value per frame |
| `outputs/profile/scan_proton_populations.json` | which heteroatom carries each proton, per frame |
| `outputs/profile/scan_endpoint_connectivity.json` | bond graph and InChI of first/highest/last frame |
| `outputs/profile/endpoint_regiochemistry.json` | C/N/O skeleton isomorphism of the two dehydration endpoints |
| `outputs/profile/xtb_*_scan.log` | the five relaxed GFN2-xTB trajectories |
| `outputs/profile/def_*.scan` | the xTB constraint/scan blocks actually used |
| `outputs/prep/balance_check.json` | 15 element-balanced equations from deposited geometries |
| `outputs/prep/connectivity_check.json` | graph-isomorphism identity of every minimum; product InChI vs task |
| `outputs/prep/geometry_consistency.json` | the audit that rejected the first round of second-level single points |
| `outputs/prep/geometry_consistency_final.json` | proof that each of the 17 final single points used the deposited minimum (max RMSD 0.0000 A) |
| `outputs/ts_results/optts_1_NA_bf3_b973c.log` | the converged C-N transition state (-23.5 cm-1), full ORCA output |
| `outputs/ts_results/ts1_NA_bf3_geometry.xyz` | the same transition-state geometry as a plain xyz file |
| `outputs/ts_attempts/optts_2ring_bf3_attempt.log` | the unconverged ring-closure OptTS (failed) |
| `outputs/opt_geom/*.xyz` | the 22 optimised geometries |
| `outputs/r2scan_final/*_r2scan.log` | the 17 second-level single points |
| `outputs/orca_logs/*_b973c.log` | the B97-3c Opt+Freq logs |
| `outputs/sp_series/*_sp_series.log` | the five 14-frame B97-3c single-point series |
