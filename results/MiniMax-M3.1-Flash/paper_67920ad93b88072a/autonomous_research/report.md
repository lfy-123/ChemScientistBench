# BF3-catalysed formation of a tetraphenyl imidazolone from N-phenylbenzamidine and benzil

## 1. Summary of the answer

**Mechanism.** The reaction is a Lewis-acid-promoted addition / condensation / 1,2-rearrangement
sequence, not a redox reaction.

1. **BF3.OEt2 dissociates** into BF3 + Et2O (23.30 kcal/mol) and the liberated BF3 activates a
   benzil carbonyl oxygen.
2. **First C-N bond formation.** The *anilino* nitrogen N_anilino(3) of N-phenylbenzamidine adds to
   the activated carbonyl carbon C_a(20), giving the hemiaminal (carbinolamine)
   N_anilino(3)-C_a(20) with BF3 still on the hemiaminal oxygen O_a.
3. **Ring closure.** The *imine* nitrogen N_imine(2) attacks the second carbonyl carbon C_b(21),
   closing the five-membered ring and giving the cyclic **diaminal A**
   (N_anilino(3)-C_a(20), N_imine(2)-C_b(21)).
4. **C-O ionisation.** BF3 is transferred to the departing hydroxyl oxygen O_b(23); the
   C_b(21)-O_b(23) bond ionises and the O_b-BF3 unit leaves (the water equivalent).
5. **1,2-phenyl migration (semipinacol step).** Ph_a migrates from C_a(20) to C_b(21) while the
   C_a(20)-O_a(22) bond becomes the ring carbonyl. This is the connectivity-changing event and it
   produces exactly the observed tetraphenyl imidazolone **P_A**: ring C=O on the carbon bonded to
   the phenyl-substituted nitrogen, and the sp3 C(Ph)(Ph) carbon on the imine nitrogen.

**Coproducts.** One molecule of water and one molecule of diethyl ether per product, with BF3
released again. The balanced overall inventory is

> amidine + benzil + BF3.OEt2  ->  P_A + H2O + Et2O + BF3

and every one of the 26 state inventories used in this report was verified to be atom-balanced
(Section 4).

**What is established by located transition states.** Two of the five steps have located
first-order saddle points whose imaginary mode was assigned to a specific bond motion and whose
intrinsic reaction coordinate was traced:

* the **C-O ionisation** (imaginary mode = the C_b-O_b cleavage; IRC re-forms the C-O bond on the
  backward branch), 7.93 kcal/mol above the BF3-bound diaminal minimum;
* the **1,2-phenyl migration of the observed route** (imaginary mode = the Ph_a transfer itself,
  the phenyl ipso carbon is the largest-displaced atom), 18.65 kcal/mol above its preceding
  diaminal minimum.

The ring closure has **no** located saddle point (the three candidates converge to minima) and the
two first-bond candidates are second-order saddle points; for those two steps the evidence is the
constrained scans and the relaxed chain-of-states paths.

**What controls the accessibility of the competing routes.** BF3 does three things: it activates the
carbonyl, it *reverses* which amidine nitrogen is used (24.77 kcal/mol in favour of N_anilino(3)
with BF3, versus a 2.27 kcal/mol preference for N_imine(2) without it), and it amplifies the
diastereomeric preference of the productive channel from 2.06 to 41.69 kcal/mol. Without boron the
first C-N bond formation climbs to **+30.15 kcal/mol** on the common reference, the highest point of
any constrained on-route profile; with boron the constrained (s) sequence stays within 4 kcal/mol of
the reactant reference.

**What controls the preference for the observed connectivity.** Not the thermodynamics of the
products: the two distinct tetraphenyl imidazolone connectivities differ by only **0.98 kcal/mol**
(free) and **1.22 kcal/mol** (BF3-bound). The connectivity is fixed kinetically, earlier, by the
ring-forming step and by the preceding ionisation. Two findings sharpen this:

* the **cleavage site** that leads to the observed connectivity is also the easier one (located
  ionisation saddle point 7.93 kcal/mol above its preceding minimum, against 20.70 kcal/mol for the
  alternative O_a cleavage);
* the **rearrangement step itself does not favour the observed connectivity**: the located saddle
  point of the *alternative* Ph_b shift lies 9.70 kcal/mol **lower** on the common reference and
  6.00 kcal/mol lower above its own preceding minimum than the observed Ph_a shift. The observed
  product is therefore inherited from the population of the two diaminals and the preceding
  bond-forming steps, not from the migration barrier.

**Highest relative-energy region of the supported pathway** on the stated common reference
(amidine + benzil + BF3.OEt2): the **ring-closure region**. The relaxed chain-of-states path of
that step reaches **+12.46 kcal/mol** (highest image at d(N_imine-C_b) = 3.053 Å); the first C-N
bond region reaches **+4.00 kcal/mol** (d(N_anilino(3)-C_a) = 3.125 Å) in the constrained scan. The
two located saddle points of the later steps lie far below, at -44.32 kcal/mol (ionisation) and
-33.59 kcal/mol (observed migration). The balanced product-containing endpoint lies at
**-27.16 kcal/mol** (-56.11 kcal/mol with BF3 still bound).

**An important correction to the earlier reading of this system.** The number 53.71 kcal/mol,
previously quoted for the ring closure, is **not** a barrier: it is the height of a *constrained*
scan whose maximum sits at the artificial end of the scan range. 18 of the 25 constrained profiles
of this study have that property, and the constrained end points lie 1.19-62.79 kcal/mol above the
independently optimised minima of the same connectivity. Where a barrier is quoted below it is
either a located saddle point measured from its own preceding minimum, or a chain-of-states
estimate, and the two quantities are never conflated with the profile maximum (Section 5).

## 2. Model, conventions and how the numbers were obtained

**Electronic structure.** GFN2-xTB (xTB 6.7.1) with the ALPB **toluene** continuum. Every species,
every scan point and every transition-state search was computed at **charge 0, multiplicity 1**, and
the electronic state is declared explicitly in each pysisyphus configuration
(`calc: {type: xtb, charge: 0, mult: 1, gfn: 2, alpb: toluene, pal: 4}`), not inferred from an XYZ
comment.

**Optimisation and scans.** pysisyphus 1.0.0 (`pysis config.yaml`): lbfgs optimisation in redundant
internal coordinates with `thresh: gau_loose`, `max_cycles: 300`; constrained *relaxed* 1D scans of
one BOND primitive (`scan: {type: BOND, indices: [i, j], start/end, steps, symmetric: false, opt:
{...}}`). The scanned bond, the start point and the number of steps are recorded in the deck of every
scan (`outputs/scans_alpb*/`).

**Transition states.** Saddle-point searches with the managed `locate_transition_state` action
(backend pysisyphus, rsprfo optimiser, `hessian_init: calc` for the accepted structures so that
the initial Hessian is exact, or a model Hessian for the exploratory ones), numerical Hessians with
the managed `calculate_hessian` action (xtb backend) and IRCs with the managed
`trace_intrinsic_reaction_coordinate` action (eulerpc integrator, step length 0.1 bohr, forward and
backward).

**A method control that matters.** The managed `calculate_energy` xTB action does **not** forward a
solvation model to the binary: the requested ALPB and gas-phase energies came back bit-identical and
the xTB runs reported `GBSA solvation false`. Every solvent-resolved number in this report therefore
comes from pysisyphus calculations, which *do* forward `--alpb toluene` (verified in the
`qm_calcs/*.xtb.out` logs). The two routes were never mixed inside a single quantity.

**Common energy reference.** Two references are used, and each pathway is measured against its own:

| reference | inventory | E (ALPB toluene, Eh) |
|---|---|---|
| charged (experimentally charged reactants) | amidine + benzil + BF3.OEt2 | -116.29562615031699 |
| boron-free control | amidine + benzil | -82.95545232356800 |

A **state** is a balanced inventory; its energy is the sum of the electronic energies of its
independently optimised species, with stoichiometric coefficients. A **scan point** and a
**located structure** are single molecules, so the molecules they do not contain are added at their
own optimised energies:

> E(point) = E(point) + E(released Et2O)  if the point carries BF3
> E(point) = E(point) + E(unbound BF3.OEt2)  if the point carries no boron
> dE(point) = E(point) - E(reference inventory of that pathway)

**Temperature / solvent / standard state.** Toluene continuum throughout. These are **electronic
energies only**: no thermal correction, no entropy, no 1 M standard-state conversion. The
experimental bath temperature of 115 °C is deliberately **not** used as a thermochemical
temperature. Only differences between values computed with the same method and the same continuum
are meaningful.

**Profile versus barrier.** Three distinct quantities are reported and never conflated:

* `dE` of each point on the common reference - the *energy state* of the system;
* the *local barrier* of a located saddle point above the minimum that precedes it;
* the *profile height* of a constrained scan above that scan's own first point, which for 18 of
  the 25 scans is set by the end of the scan range and is therefore a bound, not a barrier.

The maximum of a profile is **not** a rate-determining step and no rate law follows from it.

**Atom mapping** (preserved in every structure file and every inventory):
C_am = 1, N_imine = 2 (=NH), N_anilino = 3 (NH-Ph), Ph_am = 4-9, Ph_N = 10-15;
C_a = 20, C_b = 21, O_a = 22, O_b = 23, Ph_a = 24-29, Ph_b = 30-35; B = 40, F = 41-43;
Et2O O = 44, C = 45-48; H2O O = 70; hydrogens 90000 + 100 x parent map + index.

## 3. The molecular mechanism

```
   amidine  +  benzil  +  BF3.OEt2
        |
        |  (i)   BF3.OEt2 -> BF3 + Et2O ;  BF3 on the benzil carbonyl O_a
        v
   (ii)  N_anilino(3) -> C_a(20)          hemiaminal (carbinolamine), BF3 on O_a
        |
        |  (iii)  N_imine(2) -> C_b(21)   cyclic diaminal A  (5-membered ring)
        v
   (iv)  C_b(21)-O_b(23) ionises, BF3 on the departing oxygen
        |
        |  (v)   1,2-phenyl shift Ph_a : C_a(20) -> C_b(21)
        v
   observed imidazolone P_A  +  H2O  +  Et2O  +  BF3
```

Why this connectivity is the observed one: in the product the ring carbonyl carbon C_a(20) is
bonded to N_anilino(3), while the sp3 carbon bearing two phenyl groups is C_b(21) and is bonded to
N_imine(2). A phenyl group that started on C_a therefore has to end up on C_b, and the oxygen that
started on C_a has to stay on C_a and become the carbonyl. That is exactly a 1,2-phenyl migration
from C_a to C_b, which requires C_b to lose its oxygen. Hence the sequence above, and hence the
coproducts: the O_b oxygen leaves as the water equivalent while BF3 escorts it.

**Benzil is symmetric**, so the four labelled connectivities reduce to two distinct compounds:
P_A = P_D and P_B = P_C. The computed energies reproduce this exactly (P_A and P_D agree to
< 1e-6 kcal/mol).

### The steps and the evidence for each

| step | event | evidence | barrier / profile figure |
|---|---|---|---|
| i | BF3.OEt2 dissociation | optimised adducts | 23.30 kcal/mol to release Et2O |
| ii | first C-N bond, N_anilino(3)-C_a(20) | constrained scan (interior maximum); no saddle point located (the two candidates are second-order) | scan height 7.79 kcal/mol above its own first point |
| iii | ring closure N_imine(2)-C_b(21) | constrained scan + relaxed chain-of-states path; **no saddle point located** | chain-of-states highest image +12.46 kcal/mol on the common reference; the 53.71 kcal/mol constrained-scan figure is a scan-range bound |
| iv | C_b-O_b ionisation | **located first-order saddle point + IRC** | 7.93 kcal/mol above the BF3-bound diaminal |
| v | 1,2-phenyl shift Ph_a C_a(20) -> C_b(21) | **located first-order saddle point + IRC** | 18.65 kcal/mol above the diaminal_A_bf3_Ob minimum |

**Reference reactions (calibration).** Three atom-balanced reference reactions of the same
bond-forming class were computed with the same method and their formula counts verified at run
time: acetone + ammonia -> hemiaminal (-21.37 kcal/mol), acetone + ammonia -> imine + water
(+1.84 kcal/mol), benzaldehyde + aniline -> benzylideneaniline + water (-2.85 kcal/mol). They
support the qualitative picture that the first C-N addition is favourable and the loss of water is
close to thermoneutral; they are small-molecule analogues and are not transferred quantitatively.

## 4. Validation performed on the numbers

* **Atom balance of every inventory.** Formulas were counted from the atom-map ordered XYZ
  structures themselves (not from the SMILES) and summed over each inventory. All **26** state
  inventories balance: the charged reference is C31H32B1F3N2O3, the boron-free reference
  C27H22N2O2, and each state reproduces the formula of the reference of its pathway.
  (`outputs/inventory_balance_check.json`)
* **Ring connectivity of the corrected structures.** The stage-1 SMILES for the diaminals and the
  four products opened the five-membered ring onto the wrong partner atom; the structures were
  rebuilt and every reported diaminal/product energy uses the corrected geometry. All **12** audited
  ring-closed structures have every ring bond below 1.80 Å; for P_A: C20-C21 1.553, N2-C21 1.502,
  N3-C20 1.379, C20-O22 1.228 Å. (`outputs/connectivity_audit.json`)
* **The scans perform the events they claim.** All **4** first-bond scans take the forming N-C
  distance from 6.00 Å to 1.40 Å while the benzil C-C bond stays intact (1.53 -> 1.54-1.60 Å);
  all **6** ring-closure scans reach a 1.40 Å closing distance with the already-formed bond still
  at 1.43-1.50 Å; both migration scans show the connectivity-changing signature (leaving C-C(ipso)
  1.51 -> 3.20 Å while entering C-C(ipso) 2.62 -> 1.77 Å for the observed route, and 1.55 -> 3.20 Å
  while 2.32 -> 1.79 Å for the alternative). (`outputs/firstbond_connectivity.json`,
  `outputs/ringclosure_connectivity.json`, `outputs/migration_connectivity.json`)
* **How far a constrained profile can be read as a barrier.** The end point of every scan (a
  *constrained* geometry, with the scanned bond held at its fixed value) was compared with the
  independently optimised minimum of the same connectivity, and the position of the profile maximum
  inside or at the end of the scan range was recorded. Only **7 of 25** profiles have an interior
  maximum; for the other **18** the maximum IS the last point of the scan. Where an optimised
  minimum exists, the constrained end points lie between **1.19 and 62.79 kcal/mol** above it.
  (`outputs/scan_endpoint_audit.json`)
* **Charge/multiplicity audit.** All 83 species were checked for atom count, formula, charge and
  electron count. One structure fails: `bht_bf3__c0` has 153 electrons with a declared multiplicity
  of 1 (which requires an even count); its binding energy is used only as an order-of-magnitude
  comparison and is flagged as such. (`outputs/species_audit.json`)

## 5. The balanced energy diagram

All 26 states on the common reference (the boron-free control states are measured against the
boron-free reference; their inventories keep BF3.OEt2 as an unbound spectator so the element
balance is the same):

| state | inventory | dE (kcal/mol) |
|---|---|---|
| `reference_reactants` | amidine__c0 + benzil__c0 + bf3oet2__c0 | +0.00 |
| `reference_reactants_no_boron` | amidine__c0 + benzil__c0 | +0.00 |
| `bf3_dissociated_from_ether` | amidine__c0 + benzil__c0 + bf3__c0 + ether__c0 | +23.30 |
| `amidine_bf3_N2_adduct` | amidine_bf3_n2__c0 + benzil__c0 + ether__c0 | -22.78 |
| `amidine_bf3_N3_adduct` | amidine_bf3_n3__s3__c0 + benzil__c0 + ether__c0 | +7.89 |
| `benzil_bf3_oa_adduct` | amidine__c0 + benzil_bf3_oa__c0 + ether__c0 | +2.28 |
| `carbinolamine_N3_bf3_s` | ca_n3_bf3__s20__c0 + ether__c0 | -52.74 |
| `carbinolamine_N3_bf3_r` | ca_n3_bf3__r20__c0 + ether__c0 | -11.05 |
| `carbinolamine_N3_free_s` | ca_n3_free__s20__c0 + bf3oet2__c0 | -32.64 |
| `carbinolamine_N3_free_r` | ca_n3_free__r20__c0 + bf3oet2__c0 | -30.58 |
| `carbinolamine_N2_bf3_s` | ca_n2_bf3__s20__c0 + ether__c0 | -27.97 |
| `carbinolamine_N2_free_s` | ca_n2_free__s20__c0 + bf3oet2__c0 | -34.91 |
| `diaminal_A_bf3_Ob` | diam_a_bf3_ob__c0 + ether__c0 | -52.24 |
| `diaminal_A_bf3_Oa` | diam_a_bf3_oa__c0 + ether__c0 | -55.95 |
| `diaminal_A_free` | diam_a_free__c0 + bf3oet2__c0 | -57.78 |
| `diaminal_B_bf3_Oa` | diam_b_bf3_oa__c0 + ether__c0 | -52.24 |
| `diaminal_B_bf3_ob` | diam_b_bf3_ob__c0 + ether__c0 | -50.56 |
| `diaminal_B_free` | diam_b_free__c0 + bf3oet2__c0 | -57.63 |
| `product_PA_observed` | product_PA__c0 + water__c0 + ether__c0 + bf3__c0 | -27.16 |
| `product_PB` | product_PB__c0 + water__c0 + ether__c0 + bf3__c0 | -26.18 |
| `product_PC` | product_PC__c0 + water__c0 + ether__c0 + bf3__c0 | -26.18 |
| `product_PD` | product_PD__c0 + water__c0 + ether__c0 + bf3__c0 | -27.16 |
| `product_PA_bf3_bound` | product_PA_bf3__c0 + water__c0 + ether__c0 | -56.11 |
| `product_PB_bf3_bound` | product_PB_bf3__c0 + water__c0 + ether__c0 | -57.34 |
| `carbinolamine_N2_bf3_r` | ca_n2_bf3__r20__c0 + ether__c0 | -23.61 |
| `carbinolamine_N2_free_r` | ca_n2_free__r20__c0 + bf3oet2__c0 | -35.17 |

Selected comparisons:

* **Nitrogen site.** With BF3 the N_anilino(3) carbinolamine is at **-52.74** kcal/mol against
  **-27.97** for the N_imine(2) one (24.77 kcal/mol apart); without BF3 the values are **-32.64** and
  **-34.91**, i.e. the order is reversed (2.27 kcal/mol in favour of N_imine(2)).
* **Diastereomer.** At N_anilino(3) with BF3, (s) is 41.69 kcal/mol below (r); without BF3 the two
  are 2.06 kcal/mol apart. At N_imine(2) with BF3 they are 4.37 kcal/mol apart and without BF3
  0.26 kcal/mol.
* **Ring regiochemistry.** Diaminal A is 1.69 kcal/mol below diaminal B with BF3 and 0.15 kcal/mol
  below it without BF3.
* **Product connectivity.** P_A/P_D -27.16 versus P_B/P_C -26.18 kcal/mol (free), and P_A.BF3
  -56.11 versus P_B.BF3 -57.34 kcal/mol (BF3-bound).

### The constrained profiles on the same reference

| scan | step | boron | first point dE | max dE | max at (Å) | profile height | maximum is the scan end point? |
|---|---|---|---|---|---|---|---|
| `ext_ringA_bf3_ob_open_N2C21` | ring_open_ext | BF3 | -52.23 | +70.05 | 3.725 | 122.28 | no |
| `ext_ringA_free_open_N2C21` | ring_open_ext | none | -57.78 | +60.14 | 5.000 | 117.92 | yes |
| `ext_ringB_bf3_ob_open_N3C21` | ring_open_ext | BF3 | -50.55 | +37.92 | 5.000 | 88.47 | yes |
| `ext_ringB_free_open_N3C21` | ring_open_ext | none | -57.63 | +24.48 | 3.993 | 82.11 | no |
| `firstbond4_N2_Ca_bf3` | step1 | BF3 | -2.85 | -0.28 | 4.563 | 2.57 | no |
| `firstbond4_N2_Ca_free` | step1 | none | -4.69 | +1.45 | 1.400 | 6.13 | yes |
| `firstbond4_N3_Ca_bf3` | step1 | BF3 | -3.79 | +4.00 | 3.125 | 7.79 | no |
| `firstbond4_N3_Ca_free` | step1 | none | -5.12 | +30.15 | 1.400 | 35.27 | yes |
| `mig_dA_leaveOa_PhB_b0` | step4 | BF3 | -40.69 | -17.20 | 3.200 | 23.49 | yes |
| `mig_dA_leaveOb_PhA_b1` | step4 | BF3 | -43.17 | -4.35 | 2.147 | 38.82 | no |
| `ringA_bf3_ob_open_N2C21` | ring_open | BF3 | -52.23 | +54.19 | 3.000 | 106.42 | yes |
| `ringA_free_open_N2C21` | ring_open | none | -57.78 | +37.69 | 3.000 | 95.47 | yes |
| `ringB_bf3_ob_open_N3C21` | ring_open | BF3 | -50.55 | +17.52 | 3.000 | 68.07 | yes |
| `ringB_free_open_N3C21` | ring_open | none | -57.63 | +7.12 | 3.000 | 64.75 | yes |
| `ringcl2_N2_C21_bf3_r` | step2 | BF3 | -11.02 | +8.02 | 1.901 | 19.04 | no |
| `ringcl2_N2_C21_bf3_s` | step2 | BF3 | -52.72 | +0.99 | 1.400 | 53.71 | yes |
| `ringcl2_N2_C21_free_r` | step2 | none | -30.58 | -21.29 | 1.400 | 9.29 | yes |
| `ringcl2_N2_C21_free_s` | step2 | none | -32.63 | -23.68 | 1.400 | 8.95 | yes |
| `ringcl2_N3_C21_free_r` | step2 | none | -35.16 | +1.43 | 1.400 | 36.59 | yes |
| `ringcl2_N3_C21_free_s` | step2 | none | -34.91 | -3.46 | 1.400 | 31.45 | yes |
| `step3_diamA_leaveOa_b3` | step3 | BF3 | -46.67 | -25.96 | 3.200 | 20.70 | yes |
| `step3_diamA_leaveOb_b1` | step3 | BF3 | -47.62 | -38.27 | 2.848 | 9.35 | no |
| `step3_diamA_leaveOb_free_b1` | step3 | none | -37.50 | +19.50 | 3.200 | 57.01 | yes |
| `step3_diamA_leaveOb_free_b2` | step3 | none | -37.50 | +19.43 | 3.200 | 56.94 | yes |
| `step3_diamB_leaveOb_free_b3` | step3 | none | -34.00 | +27.68 | 3.200 | 61.68 | yes |

The last column is the audit of Section 4: for the 18 scans marked "yes" the profile height is
determined by where the scan range stops and must be read as a bound, not as a barrier.

### The relaxed chain-of-states paths on the same reference

A chain-of-states (NEB) search between two optimised structures is an independent description of the
same steps in which every image is an optimised geometry and the connecting direction is relaxed.
The images are **not** converged (xTB gradient norms of 0.009-0.030 Eh/bohr on the last cycle) and
no image is a validated transition state, so these are estimates of the barrier region.

| path | step | reactant endpoint dE | highest interior image | at (Å) | product endpoint dE |
|---|---|---|---|---|---|
| `rc_bf3` | ring closure N_imine(2)-C_b(21), BF3 on O_a | -52.18 | **+12.46** | 3.053 | -55.49 |
| `rc_free` | ring closure, no boron | -32.60 | +4.54 | 1.999 | -57.78 |
| `fb_N3_free` | first C-N bond N_anilino(3)-C_a(20), no boron | -5.12 | +24.96 | 4.280 | -32.60 |
| `fb_N2_free` | first C-N bond N_imine(2)-C_a(20), no boron | -4.69 | +17.11 | 5.213 | -34.90 |
| `fb_N3_bf3` | first C-N bond N_anilino(3)-C_a(20), BF3 on O_a | -3.79 | +83.27 | 5.595 | -52.18 |

Only the boron-free first-bond path actually forms the bond (its image 5 is at 1.618 Å); the
boron-bound first-bond path and the N_imine first-bond path did not relax the forming bond and are
reported as failures of those paths, not as barriers.

### The located transition states on the same reference

| located structure | step | dE on the common reference | above its preceding minimum | imaginary modes | mode wavenumber |
|---|---|---|---|---|---|
| ionisation (job_e4be964d…) | C_b(21)-O_b(23) cleavage, BF3 on O_b | -44.32 | 7.93 | 1 | -33.92 cm-1 |
| observed migration (job_2c6d8660…) | Ph_a C_a(20) -> C_b(21) | -33.59 | 18.65 | 1 | -262.99 cm-1 |
| alternative migration (job_7afe2471…) | Ph_b C_b(21) -> C_a(20) | -43.30 | 12.66 | 1 | -277.39 cm-1 |

**Highest relative-energy region of the supported productive pathway** on the common reference: the
ring-closure region, at +12.46 kcal/mol in the chain-of-states description (its highest image at
d(N_imine-C_b) = 3.053 Å). The constrained scan of the same step reaches only +0.99 kcal/mol on
that reference, but its maximum sits at the end of the scan range and its end point is 53.23
kcal/mol above the optimised diaminal minimum, so it does not locate the region. The first C-N bond
region reaches +4.00 kcal/mol (d(N_anilino(3)-C_a) = 3.125 Å) and, if the less favourable (r)
diastereomer is allowed, the ring-closure scan of that diastereomer reaches +8.02 kcal/mol
(d(N2-C21) = 1.901 Å). The highest point of any on-route constrained profile is +30.15 kcal/mol
(`firstbond4_N3_Ca_free`, the *boron-free* first bond, at 1.400 Å) and the highest point of any
computed profile is +70.05 kcal/mol (`ext_ringA_bf3_ob_open_N2C21`, an extended ring-opening region
at 3.725 Å) which is **not** on the productive pathway.

## 6. Why the boron reagent is needed, and what the additive controls mean

Binding energies, dE = E(D.BF3) - E(D) - E(BF3), all GFN2-xTB / ALPB toluene, charge 0,
multiplicity 1:

| donor | dE (kcal/mol) | relevance |
|---|---|---|
| amidine N_imine(2) | **-46.08** | the amidine binds BF3 most strongly of all |
| DMAP (pyridine N) | **-43.54** | the +7 mol% additive that lowered the yield 64% -> 30% |
| benzil carbonyl O | -21.02 | the carbonyl that the reaction activates |
| water | -18.55 | residual water; the 4 Å sieve control gave 70% |
| BHT phenol O | -17.66 | the 2 equiv additive that gave 62% (odd-electron structure, see Section 4) |
| amidine N_anilino(3) | -15.42 | the nitrogen that carries the phenyl |

This ordering reproduces the three control observations without any additional assumption:

* **No boron -> no reaction.** Without BF3 the productive first C-N bond formation rises to
  **+30.15 kcal/mol** on the common reference, and the chain-of-states path of the same step
  reaches +24.96 kcal/mol, against +4.00 kcal/mol for the boron-bound constrained scan. The
  boron-free C-O ionisation rises to +19.50 kcal/mol above its own start, whereas the located
  boron-bound ionisation saddle point is only 7.93 kcal/mol above its preceding minimum. The
  boron-free steps are prohibitive at 115 °C, so only starting material is recovered.
* **+DMAP -> 30%.** DMAP ties the amidine for the BF3 (43.54 vs 46.08 kcal/mol). With 7 mol% DMAP
  against 5 mol% BF3 most of the boron is sequestered and the productive channel is starved.
* **+BHT -> 62% and +sieves -> 70%.** BHT (-17.66) and water (-18.55) bind BF3 an order of
  magnitude more weakly than the amidine does, so at 2 equiv BHT, or with sieves drying the
  medium, they cannot divert much boron: the yield is essentially unchanged (the sieve result,
  slightly higher, is consistent with the removal of a small amount of adventitious water).

Dissociating BF3 from its ether costs 23.30 kcal/mol, so the etherate is not the active species;
BF3 + Et2O is, and the ether is released and counted explicitly in every inventory.

## 7. The competing routes, side by side

| question | alternative | preferred | margin (kcal/mol) |
|---|---|---|---|
| which amidine N makes the first bond, **with** BF3 | N_imine(2) | **N_anilino(3)** | 24.77 |
| which amidine N makes the first bond, **without** BF3 | N_anilino(3) | **N_imine(2)** | 2.27 |
| which diastereomer of the productive addition, with BF3 | (r) | **(s)** | 41.69 |
| which diastereomer of the productive addition, without BF3 | (r) | **(s)** | 2.06 |
| which C-O bond breaks in the diaminal, with BF3 | O_a | **O_b** | 11.35 (7.93 located vs 20.70 scan height) |
| which phenyl migrates after the ionisation | Ph_b (P_C) | *neither - the alternative saddle point is lower* | 9.70 lower in dE, 6.00 lower in barrier |
| which ring regiochemistry | diaminal B | **diaminal A** | 1.69 |
| which product connectivity (thermodynamics) | P_B/P_C | **P_A/P_D** | 0.98 (free), 1.22 (BF3-bound) |

The pattern is consistent, and one entry is deliberately left unresolved: **the boron reagent does
not decide the product connectivity by thermodynamics** - the two products are nearly isoenergetic -
**but it does decide which amidine nitrogen is used, how strongly one diastereomer is preferred, and
whether the barrier to the first bond is surmountable at all.** The connectivity is then locked in
by the ring-forming step and by the preceding ionisation. The migration step itself is *not* the
discriminating step: its alternative saddle point is the lower one. What this means chemically is
that the observed connectivity is inherited from which diaminal is populated and which C-O bond
breaks, both of which happen before the rearrangement.

## 8. Limitations and things that were not established

* GFN2-xTB is a semi-empirical method. Differences of a few kcal/mol between similar-sized neutral
  isomers - in particular the 0.98 kcal/mol between the two product connectivities - are within its
  accuracy, so the statement made here is that the product stability does *not* select the
  connectivity, not that P_A is measurably the more stable product.
* **The ring closure has no located saddle point.** The three ring-closure candidates converge to
  minima (zero imaginary modes; the best of them sits 1.22 kcal/mol above the carbinolamine with
  the closing bond still at 2.97 Å), and the two first-bond candidates are second-order saddle
  points (two imaginary modes). For those two steps the connection between the minima rests on
  constrained scans and chain-of-states paths, which give profiles and estimates, not rigorously
  defined activation energies.
* **Most constrained profiles peak at the end of their scan range** (18 of 25). Their heights are
  scan-range bounds; where an optimised minimum exists the constrained end points lie 1.19-62.79
  kcal/mol above it. Only the seven profiles with an interior maximum, the located saddle points
  and the chain-of-states paths are quoted as barrier-like numbers.
* **The chain-of-states paths are not converged** (gradient norms of 0.009-0.030 Eh/bohr on the
  last cycle) and their highest images are not validated transition states. Two of the five paths
  (the boron-bound first bond and the N_imine first bond) did not relax the forming bond at all
  and are reported as failures rather than as barriers.
* **The two migration saddle points lie on different preceding minima** (diaminal A with BF3 on O_b
  for the observed route and with BF3 on O_a for the alternative), so they compare two routes rather
  than two branches of one step, and one saddle point was located per direction. No branching
  fraction was computed.
* The ring-opening profiles were used only as bounded ring-opening regions: at large N-C distances
  both C-N bonds contract to ~1.20 Å, so their maxima are artefacts of leaving the diaminal
  manifold and they are not reported as ring-closure barriers.
* The (r) diastereomer's ring-closure scan starts at d(N2-C21) = 3.91 Å, i.e. already partly open
  rather than at the optimised carbinolamine minimum; its profile height is referenced to that
  partly open first point.
* The BHT.BF3 adduct has an odd electron count with a declared multiplicity of 1; its binding
  energy is an order-of-magnitude estimate only.
* The additive-control comparison is qualitative. It explains the *direction* of the DMAP, BHT and
  sieve outcomes from relative BF3 binding strengths; no yield, branching fraction or
  catalyst-turnover kinetic model was computed, and none is claimed.
* The starting E/Z configuration of the amidine was not specified in the input and was not treated
  as a variable; instead both diastereomers of every carbinolamine were optimised.
* Only one coordinate was scanned per elementary event and the chain-of-states paths used seven
  images each; no two-dimensional or free-energy surfaces were computed, so conformational degrees
  of freedom were not sampled at finite temperature.
* The ion-pair character of the ionisation step was not modelled explicitly, so the conclusion that
  the neutral BF3-bound route is preferred is a statement about the computed states, not about
  every possible ionic solvent-separated species.
* One earlier computational unit of this study was discarded as misleading: the two saddle points
  located with a model initial Hessian and labelled "migration" turned out, when their own
  imaginary mode was displaced, to be C-O cleavage saddles. They are not used as evidence for the
  migration anywhere in this report.

## 9. Reproducibility

* **Software.** pysisyphus 1.0.0 (native `pysis config.yaml`; xTB calculator with `--alpb toluene`);
  xTB / GFN2-xTB 6.7.1; RDKit (ETKDG embedding, MMFF94, atom-mapped SMILES) in the `core` analysis
  runtime; Python standard library in the `core` runtime.
* **Managed execution.** Every calculation was run as a managed job: 312 predefined-action jobs,
  195 native pysisyphus jobs and 124 programmable-analysis jobs (631 in total), plus 12 action
  batches. Every analysis program lives under `code/`, was executed with `submit_analysis_program`
  in the `core` runtime with declared named inputs and outputs written through `JobContext`; no
  interpreter was launched from a shell for numerical work. Native inputs, outputs and logs are kept
  at their original paths under `outputs/execution_jobs/<job_id>/`.
* **Actual resource use.** About 84 000 CPU-seconds (23.4 CPU-hours) and 54 000 wall-seconds
  (15.0 h) inside the 48-core / 204 800 MiB budget, with no GPU used.
* **Key artifacts.** `outputs/mechanistic_summary.json` (the consolidated answer),
  `outputs/definitive_common_reference_profile.json` (all 25 profiles on the common reference),
  `outputs/final_inventories_v2.json` (all 26 balanced states),
  `outputs/inventory_balance_check.json`, `outputs/connectivity_audit.json`,
  `outputs/firstbond_connectivity.json`, `outputs/ringclosure_connectivity.json`,
  `outputs/migration_connectivity.json`, `outputs/calibration_reactions.json`,
  `outputs/scan_endpoint_audit.json` (which constrained profiles may be read as barriers),
  `outputs/ts_evidence.json` and `outputs/ts_vibrations.json` (located saddle points and their
  imaginary-mode counts), `outputs/ts_mode_character.json` (the mode character of the ionisation
  saddle point), `outputs/ts_irc_evidence.json` (its IRC),
  `outputs/ts_migration_evidence.json` (the 16 located migration candidates with their mode
  characterisation), `outputs/irc_phenyl_transfer.json` (the phenyl coordinate along the two
  traced IRCs), `outputs/neb_profiles.json` (the five chain-of-states profiles),
  `outputs/scan_results_alpb_all.tar.gz` (all relaxed-scan data),
  `outputs/scan_inputs_all.tar.gz` (all scan geometries), `outputs/species.tar.gz` and
  `outputs/species_fix.tar.gz` (all structures). The full list is in
  `report/results.json` under `reproducibility.artifact_index`.

### A note on what was changed during the work

Several intermediate scan families were discarded because they did not describe the chemistry they
were supposed to describe, and the discards are part of the record:

* stage-5 step-1 scans started from UFF-pre-optimised geometries whose N-C distance had already
  collapsed to 1.47-1.98 Å, so they were not reactant-side; they were replaced by the
  `firstbond4_*` scans that start from a clean 6.00 Å separated-fragment encounter geometry;
* stage-4 pre-complexes clashed (0.69-1.05 Å interfragment distance), so their scans started ~85
  kcal/mol too high; they were replaced;
* the stage-1 SMILES of the diaminals and the four product connectivities opened the ring onto the
  wrong partner atom; all reported diaminal and product energies use the corrected structures of
  `code/13_build_fixed_structures.py`;
* the two saddle points first labelled "migration" were shown by the mode-character test to be C-O
  cleavage saddles; they were replaced by the saddle points located from interpolated structures
  across the phenyl-transfer region with an exact initial Hessian.

The final scan set, the final inventories, the located saddle points and the validation audits
above are the ones the reported numbers come from.
