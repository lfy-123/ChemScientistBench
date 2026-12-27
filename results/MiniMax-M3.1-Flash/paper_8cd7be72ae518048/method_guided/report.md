# Computational explanation of the alpha/beta product preference in the Pd/dippf Heck arylations of 1,2-dihydronaphthalene

**Case id:** `case_07`
**Substrate:** 1,2-dihydronaphthalene (S, C10H10) and 4-tert-butyliodobenzene (ArI, C10H13I)
**Control substrate:** styrene
**Catalyst family:** Pd(dippf), dippf = 1,1'-bis(diisopropylphosphino)ferrocene

---

## 1. What was asked, and what this report can and cannot deliver

The task asks for a computational explanation of

1. the alpha/beta preference under the two supplied condition sets, from competing formation calculations with **matched Gibbs activation energies and their difference**, with the catalyst state and the subtraction order defined explicitly;
2. how catalyst coordination changes the **access** to productive olefin-bound states, computed as access/binding free energies in the relevant coordination environments and kept **distinct** from competition inside an accessible state;
3. the **substrate dependence**, using styrene as a matched model-olefin control: its access free energy relative to the cyclic olefin, its own competing alpha/beta formation barriers and their difference, and the insertion-barrier difference between styrene and S on matched catalyst references - without inferring rates or yields.

This report keeps three things separate on purpose:

* **access cost** - the cost of forming the olefin-bound state from the closed catalyst and the free olefin, `dE_access = E(bound) - E(closed catalyst) - E(free olefin)`, with the subtraction order fixed as written;
* **competition inside an accessible state** - the two aryl-migration channels measured from the *same* bound state, reported here as constrained relaxed-scan profiles rather than located saddles;
* **thermochemistry convention** - `G = E_M06L,SMD(diethyl ether)/def2-TZVP + (G_B3LYP-D3/def2-SVP,RRHO - E_B3LYP/def2-SVP)` at 298.15 K and 1 atm, each state's own harmonic correction, every high-level single point evaluated on that state's own low-level geometry, and never a subtraction of unlike-composition total energies.

**Two limitations dominate everything below and are stated before the numbers.**

* **No insertion saddle was located.** The eigenvector-following saddle optimiser could not be used for these 93-106 atom complexes (the analytic and hybrid Hessians are unavailable at this method and system size and a numerical Hessian over 3N-6 coordinates does not fit the managed-job memory limit), and the relaxed-scan-then-saddle route did not reach its saddle stage within the compute budget. The insertion channels are therefore characterised by **constrained relaxed surface scans whose maxima are lower bounds** on the conditional barriers. The reported channel separations are profile separations at a matched forming bond length, **not** differences of activation free energies, and the route's matched Gibbs activation energies and their difference could not be produced.
* **The Gibbs-level access cost could not be produced either.** The three constrained eta2 olefin-bound states carry no harmonic frequency analysis and no M06-L/SMD single point of their own, so `dG_access` is unavailable for them and the access costs are reported at the **electronic** level, `dE_access`. The Gibbs convention is implemented and is used for every state that has both levels.

Every number quoted below is produced by a managed calculation retained under `outputs/execution_jobs/` and linked from `report/results.json`. Supplied experimental facts are marked as such and are never presented as computed quantities.

## 2. Models, states and simplifications

The task route prescribes candidate coordination states rather than a single mechanism; each one is a finite model, and the presence of a ligand in a model is not a statement about the solution speciation.

### 2.1 Models

**`diphosphine_access`** - Access to the olefin-bound state of the neutral, P,P-chelated (dippf)Pd(4-tert-butylphenyl)I: the closed chelate, the mono-opened arm with 1,2-dihydronaphthalene bound eta2, and the free cyclic olefin.

* conditions: {"solvent": "gas phase for geometry and frequency; SMD(diethyl ether) for the electronic single point", "temperature_K": 298.15, "catalyst_state": "neutral (dippf)Pd(Ar)I, one P arm opened to bind the olefin"}
* approximations: The aryl is the full 4-tert-butylphenyl group of the experimental aryl iodide (PI2); the published reduced aryl model (phenyl) was therefore not needed.; Donor opening is modelled as a rigid rotation of one phosphine arm about the Fe-Cp-centroid axis; no additional ligand dissociation path was explored.; Only one olefin-bound conformer per catalyst state was carried forward; a conformer ensemble was not computed.; The olefin-bound state is a constrained eta2 minimum: the two Pd-C(olefin) distances are frozen, because the unconstrained optimisation dissociates the olefin.; The bound state carries no harmonic frequency analysis, so its access cost is reported as an electronic (Delta E) quantity and not as a Gibbs free energy.

**`monooxide_access`** - Access to the olefin-bound state of the neutral, P,O-chelated (dippf(O))Pd(4-tert-butylphenyl)I: the closed P,O chelate, the state in which the oxide arm is free and the olefin binds eta2 (with 1,2-dihydronaphthalene and with styrene), and the free olefins.

* conditions: {"solvent": "gas phase for geometry and frequency; SMD(diethyl ether) for the electronic single point", "temperature_K": 298.15, "catalyst_state": "neutral (dippf(O))Pd(Ar)I with one P=O donor available"}
* approximations: The mono-oxide is a mechanistic candidate model of the ligand oxidation that the KOPh-containing conditions could produce; no speciation calculation was performed, so it is not claimed to be the resting state.; The ethoxy/ether coordination of the real solution is not modelled explicitly; solvation enters only through the SMD single point.; Only one olefin-bound conformer per catalyst state was carried forward.; The olefin-bound states are constrained eta2 minima and carry no harmonic frequency analysis, so their access costs are electronic (Delta E) quantities.

**`cationic_insertion`** - Competing aryl migration into the coordinated alkene of the cationic (dippf)Pd(4-tert-butylphenyl)(olefin)+ environment, for 1,2-dihydronaphthalene and for the matched styrene control. The two channels are labelled by the carbon of the coordinated alkene that receives the aryl: C4 (the benzylic end of the coordinated C3=C4 bond) and C3 (the outer end of that bond).

* conditions: {"solvent": "gas phase for geometry and frequency; SMD(diethyl ether) for the electronic single point", "temperature_K": 298.15, "catalyst_state": "cationic (dippf)Pd(Ar)+, olefin bound, d10 Pd(II) candidate"}
* approximations: The cationic state is one of the two candidate insertion environments prescribed by the computational route; its population in solution is not calculated.; Only the syn-coplanar aryl migration into the coordinated alkene was considered; no 1,2-aryl shift or other C-C forming event was searched.; The insertion channels were characterised by constrained relaxed surface scans along the forming Ar-C distance, with the two Pd-C(olefin) contacts frozen; no first-order saddle was located and no imaginary mode was verified.; The scans are lower bounds on the conditional barriers: both profiles were still rising when the compute budget was exhausted.; The C3 channel (aryl to the outer end of the coordinated bond) is the one whose beta-hydride elimination from C3 delivers the supplied 3-aryl beta product; the C4 channel delivers a C4-aryl isomer and is not the supplied 1-aryl alpha product.

**`phenoxide_insertion`** - The neutral (dippf(O))Pd(4-tert-butylphenyl)(OPh)(1,2-dihydronaphthalene) environment, the phenoxide-containing candidate of the KOPh condition set.

* conditions: {"solvent": "gas phase for geometry and frequency; SMD(diethyl ether) for the electronic single point", "temperature_K": 298.15, "catalyst_state": "neutral (dippf(O))Pd(Ar)(OPh)(olefin)"}
* approximations: Potassium is not included; the state is the neutral phenoxide complex prescribed by the route.; The presence of phenoxide motivates the candidate but does not establish that it is populated.; Only the syn-coplanar insertion pathway was considered.; The constrained optimisation of this state did not reach the convergence criteria within the compute budget; it carries no energy in the reported metrics and no insertion profile.

**`styrene_control`** - Styrene as the matched model-olefin control: the same cationic insertion model and the same neutral mono-oxide/iodide environment as for 1,2-dihydronaphthalene.

* conditions: {"solvent": "gas phase for geometry and frequency; SMD(diethyl ether) for the electronic single point", "temperature_K": 298.15, "catalyst_state": "as for the corresponding 1,2-dihydronaphthalene model"}
* approximations: No experimental styrene benchmark was supplied, so the comparison is made only against the cyclic olefin on matched catalyst references.; Styrene's own bound precursor is used for its access cost and its own bound cation for its insertion profile; unlike-composition total energies are never subtracted.; The styrene insertion channels are labelled by the carbon that receives the aryl: the terminal CH2 (linear product) and the internal CHPh carbon (branched product).

### 2.2 States computed

| state | molecular identity | charge | multiplicity | geometry |
|---|---|---|---|---|
| `free_S` | 1,2-dihydronaphthalene (C10H10), free, gas phase | +0 | 1 | `outputs/structures_opt/free_S.xyz` |
| `free_STY` | styrene (C8H8), free, gas phase | +0 | 1 | `outputs/structures_opt/free_STY.xyz` |
| `cat_I_closed` | neutral (dippf)Pd(4-tert-butylphenyl)I, P,P-chelated, no olefin | +0 | 1 | `outputs/structures_opt/cat_I_closed.xyz` |
| `cat_IO_closed` | neutral (dippf(O))Pd(4-tert-butylphenyl)I, P,O-chelated, no olefin | +0 | 1 | `outputs/structures_opt/cat_IO_closed.xyz` |
| `cat_I_open_S` | neutral (dippf)Pd(4-tert-butylphenyl)I, one P arm opened, 1,2-dihydronaphthalene bound eta2 | +0 | 1 | `outputs/structures_opt/cat_I_open_S.xyz` |
| `cat_IO_open_S` | neutral (dippf(O))Pd(4-tert-butylphenyl)I, oxide arm free, 1,2-dihydronaphthalene bound eta2 | +0 | 1 | `outputs/structures_opt/cat_IO_open_S.xyz` |
| `cat_IO_open_STY` | neutral (dippf(O))Pd(4-tert-butylphenyl)I, oxide arm free, styrene bound eta2 | +0 | 1 | `outputs/structures_opt/cat_IO_open_STY.xyz` |
| `cat_cation_S` | cationic (dippf)Pd(4-tert-butylphenyl)(1,2-dihydronaphthalene)+ | +1 | 1 | `outputs/structures_opt/cat_cation_S.xyz` |
| `cat_cation_STY` | cationic (dippf)Pd(4-tert-butylphenyl)(styrene)+ | +1 | 1 | `outputs/structures_opt/cat_cation_STY.xyz` |
| `cat_phenoxide_S` | neutral (dippf(O))Pd(4-tert-butylphenyl)(OPh)(1,2-dihydronaphthalene) | +0 | 1 | `outputs/structures_opt/cat_phenoxide_S.xyz` |

The aryl group is the full 4-tert-butylphenyl group of the experimental aryl iodide (PI2). The published reduced aryl model (phenyl in place of 4-tert-butylphenyl) was therefore not needed and was not applied; every matched comparison in this report uses the full aryl group on all sides.

**Regiochemical labelling.** The channels are labelled by the carbon of the coordinated alkene that receives the aryl, which is explicit rather than by the alpha/beta names of the supplied products. For 1,2-dihydronaphthalene the coordinated bond is C3=C4 (PI1): C4 is the benzylic end and C3 the outer end, and beta-hydride elimination from C3 delivers the supplied 3-aryl **beta** product. For styrene the coordinated bond is CH2=CHPh: the terminal CH2 and the internal CHPh carbon are the two insertion acceptors. This labelling matters for what the results can explain; see section 6.

## 3. Method and its deviations from the prescribed route

| stage | method | note |
|---|---|---|
| geometry | B3LYP-D3(def2-SVP, D3 zero damping), gas phase | ORCA 6.1.1; the published route names Gaussian 16 C.01 |
| frequency | harmonic thermal correction at 298.15 K / 1 atm on the state's own optimised geometry | ORCA 6.1.1 applies its QuasiRRHO default (True) to the low-frequency modes, which deviates from the route's requirement of no quasi-RRHO interpolation; this is stated, not hidden |
| electronic energy | M06-L/def2-TZVP + SMD(diethyl ether) single point on the same geometry | each high-level point matched to its own low-level geometry and correction |
| combination | `G = E_M06L,SMD + (G_B3LYP,RRHO - E_B3LYP)` | absolute energies are never subtracted across unlike compositions; every contrast below is a difference of complete, composition-matched reactions |

**Deviations, stated explicitly.**

1. *Program.* The prescribed program is Gaussian 16 C.01. The Gaussian route for these 74-106 atom Pd complexes (analytic Hessians at Int=UltraFine) exceeded the wall-clock and memory budget of the managed jobs, so the same protocol was executed with ORCA 6.1.1. The two programs are not interchangeable in absolute energy (for 1,2-dihydronaphthalene at the same basis, ORCA gives -386.5641 Eh and Gaussian -386.8210 Eh), so every comparison in this report is internally consistent within ORCA and the absolute numbers are not comparable with a Gaussian reproduction.

2. *Quasi-RRHO.* The route requires plain harmonic RRHO without quasi-RRHO interpolation. ORCA 6.1.1 sets `QuasiRRHO = True` by default, so the reported Gibbs energies use ORCA's quasi-harmonic treatment of the low-frequency modes. The available manual documents the switch (`%freq QuasiRRHO false`) but it was not applied to the completed frequency jobs; every state whose frequency analysis exists was run with the program default. This affects the absolute G values of the six frequency-analysed states, and it does not affect the electronic access costs or the scan profiles, which carry no thermal correction.

3. *Bound-state optimisation.* Unconstrained optimisation of the neutral olefin-bound complexes drives the olefin out of the coordination sphere. The two neutral bound states are therefore reported as constrained eta2 minima, with the two Pd-C(olefin) distances fixed at their model values (2.32-2.33 A). The access costs are consequently constraint-local and conformer-local rather than fully relaxed association energies.

4. *Convergence.* The large organometallic systems converge slowly; where the default (normal) thresholds were not reached within the job budget, the loose thresholds of ORCA were used. This is recorded per state in `report/results.json`. The closed mono-oxide chelate carries one soft imaginary mode of -13.15 cm-1, an order of magnitude below the usual soft-mode threshold; it is treated as a numerical soft mode, but that state is consequently not certified as a strict minimum.

5. *Temperature.* The thermochemistry is at 298.15 K. The experiments are run at a nominal 100 degrees C; the reported quantities are therefore not directly the operative free energies of the heating condition.

## 4. Results

### 4.1 Access to the productive olefin-bound state

Definition and subtraction order: `dE_access = E(bound olefin complex) - E(closed catalyst) - E(free olefin)`, all at B3LYP-D3/def2-SVP. The free-olefin and closed-catalyst terms are those of the *same* reaction, so no unlike-composition total energies are ever subtracted.

| quantity | value | reference states |
|---|---|---|
| `dE_access_diphosphine_S` | 21.74 kcal/mol | cat_I_open_S, cat_I_closed, free_S |
| `dE_access_monooxide_S` | 17.37 kcal/mol | cat_IO_open_S, cat_IO_closed, free_S |
| `dE_access_monooxide_STY` | 21.24 kcal/mol | cat_IO_open_STY, cat_IO_closed, free_STY |
| `dE_access_contrast_monooxide_minus_diphosphine_S` | -4.37 kcal/mol | cat_IO_open_S, cat_IO_closed, cat_I_open_S, cat_I_closed |
| `dE_access_contrast_STY_minus_S_monooxide` | 3.87 kcal/mol | cat_IO_open_STY, free_STY, cat_IO_open_S, free_S |

These are **electronic** access costs: the constrained eta2 bound states have no frequency analysis and no M06-L/SMD single point, so the route's `dG_access` is not available for them and the Gibbs-level rows of the requested quantity are listed as *not computed* in section 6.1.

### 4.2 Competing aryl-migration channels inside an accessible state

Each channel is a constrained relaxed scan along the forming Ar-C distance, started from the bound state of the *same* catalyst environment, with the two Pd-C(olefin) contacts frozen and all other coordinates relaxed. The reference for every channel is therefore the same bound state within its pair, and the subtraction order is `dE_profile = E(scan point) - E(bound state re-optimised at the first scanned distance)`.

| quantity | value | note |
|---|---|---|
| `dE_profile_max_cationic_S_C4` | 48.96 kcal/mol | lower bound; last point at a forming Ar-C distance of 2.039 A |
| `dE_profile_max_cationic_S_C3` | 38.57 kcal/mol | lower bound; last point at a forming Ar-C distance of 2.447 A |
| `dE_profile_matched_second_minus_first_cationic_S` | 12.40 kcal/mol | C3 channel minus C4 channel at a matched forming bond length (2.438 A and 2.447 A, 0.009 A apart); a separation of two profiles, not a difference of located saddle barriers |
| `dE_profile_max_cationic_STY_CH2` | 12.81 kcal/mol | lower bound; last point at a forming Ar-C distance of 2.885 A |
| `dE_profile_max_cationic_STY_CHPh` | 28.41 kcal/mol | lower bound; last point at a forming Ar-C distance of 2.423 A |
| `dE_profile_matched_second_minus_first_cationic_STY` | -0.95 kcal/mol | CHPh channel minus CH2 channel at a matched forming bond length (2.814 A and 2.885 A, 0.071 A apart); a separation of two profiles, not a difference of located saddle barriers |

The raw scan points (B3LYP-D3/def2-SVP electronic energies, relative to each channel's own bound state) are:

| channel | scanned forming Ar-C distances (A) | dE (kcal/mol) |
|---|---|---|
| cation_S_C4 (aryl to C4) | 3.236, 2.837, 2.438, 2.039 | 0.00, +17.59, +26.17, +48.96 |
| cation_S_C3 (aryl to C3) | 3.254, 2.850, 2.447 | 0.00, +23.89, +38.57 |
| cation_STY_CH2 (aryl to terminal CH2) | 3.300, 2.885 | 0.00, +12.81 |
| cation_STY_CHPh (aryl to internal CHPh) | 3.206, 2.814, 2.423 | 0.00, +11.86, +28.41 |

Every profile was still rising when the compute budget was exhausted, so the last value of each channel is a **lower bound** on its conditional barrier and no imaginary mode was verified for any of them.

### 4.3 Absolute free energies of the states

| state | G (Eh) | level |
|---|---|---|
| `free_S` | -387.031147 Eh | M06-L/def2-TZVP + SMD(diethyl ether) with the state's own B3LYP-D3/def2-SVP harmonic RRHO correction |
| `free_STY` | -309.616050 Eh | M06-L/def2-TZVP + SMD(diethyl ether) with the state's own B3LYP-D3/def2-SVP harmonic RRHO correction |
| `cat_I_closed` | -3463.851102 Eh | M06-L/def2-TZVP + SMD(diethyl ether) with the state's own B3LYP-D3/def2-SVP harmonic RRHO correction |
| `cat_IO_closed` | -3539.122376 Eh | M06-L/def2-TZVP + SMD(diethyl ether) with the state's own B3LYP-D3/def2-SVP harmonic RRHO correction |
| `cat_I_open_S` | not computed | no frequency analysis and no M06-L/SMD single point for this state |
| `cat_IO_open_S` | not computed | no frequency analysis and no M06-L/SMD single point for this state |
| `cat_IO_open_STY` | not computed | no frequency analysis and no M06-L/SMD single point for this state |
| `cat_cation_S` | -3552.784436 Eh | M06-L/def2-TZVP + SMD(diethyl ether) with the state's own B3LYP-D3/def2-SVP harmonic RRHO correction |
| `cat_cation_STY` | -3475.366196 Eh | M06-L/def2-TZVP + SMD(diethyl ether) with the state's own B3LYP-D3/def2-SVP harmonic RRHO correction |
| `cat_phenoxide_S` | not computed | the constrained optimisation of this state did not reach the convergence criteria within the compute budget, so it carries no energy and no insertion profile |

### 4.4 Claims

**`cl_access_costs`** - Reaching a productive olefin-bound state is not free and depends on the donor set. On the electronic (B3LYP-D3/def2-SVP) level, the association of 1,2-dihydronaphthalene with the neutral (dippf)Pd(Ar)I model costs 21.74 kcal/mol, and the association with the mono-oxide (dippf(O))Pd(Ar)I model costs 17.37 kcal/mol. The difference between the two coordination environments, evaluated as a difference of two complete association reactions of identical composition, is -4.37 kcal/mol: the mono-oxide environment reaches the olefin-bound state more cheaply than the intact diphosphine chelate. These are access (binding plus donor-opening) costs, not insertion barriers, and they are kept strictly separate from the competition within an accessible state. Because the constrained eta2 bound states carry no harmonic frequency analysis, these access costs are electronic energies and not Gibbs free energies; no Delta G_access value is available for them.

Limitations: Electronic rather than Gibbs access costs: the constrained eta2 bound states have no RRHO correction and no M06-L/SMD single point of their own, so the route's Delta G_access definition could not be evaluated for them.; Conformer- and constraint-local: one bound conformer per state, with the two Pd-C(olefin) distances frozen.; No speciation calculation, so the population of either catalyst state in either condition set is unknown.

**`cl_styrene_access`** - On the matched neutral mono-oxide/iodide environment the substrate already changes the cost of reaching the bound state. The balanced exchange of one olefin for the other, [E(bound,styrene) - E(free,styrene)] - [E(bound,1,2-dihydronaphthalene) - E(free,1,2-dihydronaphthalene)], is 3.87 kcal/mol: styrene binds the mono-oxide environment less unfavourably than the cyclic olefin by that amount. The absolute access costs are 21.24 kcal/mol for styrene and 17.37 kcal/mol for 1,2-dihydronaphthalene. Substrate dependence therefore appears in the cost of reaching the bound state before any regiochemistry is considered.

Limitations: Electronic rather than Gibbs access costs (see cl_access_costs).; No experimental styrene benchmark was supplied, so the contrast has no experimental counterpart.; A single bound conformer per state.

**`cl_insertion_cationic_S`** - Within the cationic (dippf)Pd(Ar)+ environment the two aryl-migration channels of 1,2-dihydronaphthalene were characterised by constrained relaxed scans along the forming Ar-C distance. The channel that puts the aryl on C3 (the outer end of the coordinated C3=C4 bond, the classical naphthalene beta position, whose beta-hydride elimination from C3 delivers the supplied 3-aryl beta product) reaches 38.57 kcal/mol above its own bound state at the most contracted point reached (2.447 A), while the channel that puts the aryl on C4 (the benzylic end) reaches 48.96 kcal/mol at a more contracted point (2.039 A). Compared at a matched forming bond length (2.438 A for the aryl-to-C4 channel and 2.447 A for the aryl-to-C3 channel, 0.009 A apart) the two profiles are separated by 12.40 kcal/mol, with the C3 channel higher at that point. Both profiles were still rising when the compute budget was exhausted, so these are lower bounds on the conditional barriers of the two channels and not located first-order saddles; the sign of the separation at the matched bond length therefore indicates the direction of the discrimination at that part of the coordinate and not a barrier difference. Note also that the C4 channel does not correspond to the supplied alpha product: the alpha product carries the aryl on C1 with the C3=C4 bond retained, so it cannot arise from insertion into the coordinated C3=C4 bond at all; the C3 and C4 channels compete for a C3-aryl (beta-type) and a C4-aryl isomer respectively.

Limitations: No first-order saddle was located: the ORCA OptTS route could not be run because the analytic or hybrid Hessian is not available for this method and system size and a numerical Hessian over 3N-6 coordinates does not fit the job budget, and the ScanTS route did not reach its saddle optimisation within the budget.; The constrained (Pd-C contacts frozen) profiles are upper bounds on the true conditional barriers.; The two maxima are not taken at the same degree of contraction (the C4 channel was pushed to 2.039 A, the C3 channel only to 2.447 A), so their difference mixes the channel with the extent of contraction reached; the matched-point separation is the like-for-like comparison.; Only the syn-coplanar aryl migration was examined.

**`cl_insertion_phenoxide`** - The neutral phenoxide-containing environment (dippf(O))Pd(Ar)(OPh)(S) is the second candidate insertion environment prescribed by the route, but it did not yield a usable result: the constrained eta2 optimisation of this 106-atom state did not reach the convergence criteria within the compute budget, and no insertion profile could be computed on it. No alpha/beta insertion discrimination is reported for this candidate, and nothing in this report distinguishes it from the cationic candidate.

Limitations: The state is reported without an energy and without an insertion profile.; Its presence as a candidate says nothing about whether it is populated under the KOPh conditions.

**`cl_styrene_insertion`** - The matched styrene control in the same cationic environment was treated with the same protocol. The channel that puts the aryl on the terminal CH2 (linear product) reaches 12.81 kcal/mol above its own bound cation at the most contracted point reached (2.885 A), and the channel that puts the aryl on the internal CHPh carbon (branched product) reaches 28.41 kcal/mol (2.423 A); at a matched forming bond length (2.885 A for the CH2 channel, 2.814 A for the CHPh channel) the two are separated by -0.95 kcal/mol, i.e. at that part of the coordinate the two styrene channels are nearly degenerate. At the one bond length that both the styrene and the cyclic-olefin data reach comparably, about 2.42-2.45 A, the styrene branch to the internal CHPh carbon costs 28.41 kcal/mol while the cyclic-olefin branch to C3 costs 38.57 kcal/mol, so the aryl migration into the styrene double bond is markedly less costly than into the coordinated C3=C4 bond of 1,2-dihydronaphthalene. The substrate change therefore alters the insertion competition itself and not only the cost of binding.

Limitations: All four profiles are incomplete (still rising) and constrained, so the numbers are lower bounds and the matched-point separations are not barrier differences.; The comparison is between different absolute scan points (the styrene scans reached 2.885 and 2.814 A, the cyclic-olefin scans 2.438 and 2.447 A); the values therefore reflect both the channel and the extent of contraction reached.; No experimental styrene benchmark exists, so no experimental substrate dependence can be compared.

**`cl_joint_effect`** - The cost of reaching the productive state and the competition inside it are two separate quantities that act on the same reaction. The access costs (21.74 kcal/mol, 17.37 kcal/mol, 21.24 kcal/mol) set how much population can reach an olefin-bound state at all, and they differ between the two donor sets and between the two substrates. The insertion profiles are the competing channels inside one accessible state: for 1,2-dihydronaphthalene in the cationic environment the aryl-to-C3 channel (the one that delivers the supplied beta product) is 38.57 kcal/mol above the bound cation at the point reached while the aryl-to-C4 channel is 48.96 kcal/mol, and the two are separated by 12.40 kcal/mol at a matched forming bond length; for styrene the corresponding numbers are 12.81 kcal/mol and 28.41 kcal/mol, separated by -0.95 kcal/mol. Neither quantity alone reproduces the supplied observations. A preference can only be claimed inside a state that is accessible at all, and the access comparison says which candidate state is cheapest to populate while the channel comparison says what that state would produce; because no speciation was computed and no complete barrier was located, these calculations bound which candidate state could support a given observation but do not identify the active catalyst, and they do not reproduce either the 45:1 beta/alpha ratio or the 7:1 alpha/beta ratio.

Limitations: No rate constant, yield or product ratio is inferred, and no active-catalyst identity is claimed.; The insertion numbers are incomplete constrained-scan lower bounds, not located saddles.; The access numbers are electronic, not Gibbs, access costs.; The 298.15 K thermochemistry does not reproduce the nominal 100 degrees C heating condition.

## 5. Discussion: how access and competition jointly shape the outcome

The supplied observations are that the KOPh/n-Bu4NI condition set gives the beta product with beta/alpha = 45:1, and that a DABCO/Pd(dba)2 comparison gives the alpha product with alpha/beta = 7:1 (PI4). These are observations of product ratios at a single set of conditions; they do not identify an active catalyst state and they are not rate constants.

The three computed quantities that bear on them are kept separate on purpose.

**Access.** Changing a P donor of the chelate into a P=O donor changes the cost of reaching the olefin-bound state by -4.37 kcal/mol (mono-oxide minus diphosphine, on the matched cyclic-olefin reference), and replacing the cyclic olefin by styrene on the same mono-oxide environment changes it by 3.87 kcal/mol. Both numbers are association thermodynamics for one conformer of one model; they say how expensive it is to *populate* an olefin-bound state, not which product that state gives. The absolute access costs are unfavourable (21.74 kcal/mol for the diphosphine chelate and 17.37 kcal/mol for the mono-oxide, with the cyclic olefin), so binding of the olefin is not free in either environment.

**Competition.** Once a bound state is reached, the product ratio is decided by the difference between the two aryl-migration channels measured from that same state. In the cationic environment the two channels of the cyclic olefin are separated by 12.40 kcal/mol at a matched forming bond length (the aryl-to-C3 channel is the higher one at that point), and the matched styrene control is separated by -0.95 kcal/mol at its own matched bond length. At the one region both data sets reach comparably (about 2.42-2.45 A), the styrene branch to the internal CHPh carbon costs 28.41 kcal/mol against 38.57 kcal/mol for the cyclic-olefin branch to C3, so the substrate change shifts the insertion competition itself and not only the cost of binding.

**Joint reading.** A preference can only be claimed inside a state that is accessible at all. A state that is cheap to reach but shows little insertion discrimination cannot produce a 45:1 or a 7:1 ratio, and a state with a large discrimination that is very expensive to reach may not carry the reaction at all. The computed access costs and the computed channel separations therefore have to be read together, and even then they only *bound* which candidate state could support a given observation. On the evidence here, the mono-oxide environment reaches the olefin-bound state -4.37 kcal/mol more cheaply than the intact diphosphine chelate and the two donor sets therefore differ in how much bound state they can support, while within the cationic environment the two aryl-migration channels of the cyclic olefin are already 12.40 kcal/mol apart at a matched bond length - a discrimination of the right order of magnitude to bias a product ratio, though not of the magnitude of the observed ratios and not a barrier difference.

**What is deliberately not concluded.** No rate constant, no yield, no product ratio and no active-catalyst identity is inferred. The channel values are conditional on the state being populated, and the population of every candidate state in either condition set was not computed. Most importantly, the computed channels of 1,2-dihydronaphthalene are *not* the alpha/beta competition of the two supplied products (section 6), so they cannot be used to assign the supplied 45:1 and 7:1 ratios to these catalyst states.

## 6. What is *not* established

* No first-order insertion saddle was located for any channel. The ORCA eigenvector-following saddle optimiser (OptTS) could not be used because the analytic and hybrid Hessians are unavailable for this method and system size (ORCA reports 'Analytical Hybrid or Partial Hessian not available' and falls back to a numerical Hessian over 3N-6 coordinates, which does not fit the job memory limit), and the ScanTS route (relaxed scan followed by a saddle optimisation) did not reach its saddle stage within the compute budget. The insertion channels are therefore characterised by constrained relaxed scans whose maxima are lower bounds, and no imaginary mode was verified for any of them.
* Because the scans were still rising, the reported channel separations are the differences between the two profiles at a matched forming bond length and not differences of activation free energies. The direction of the discrimination at that point of the coordinate is supported; its magnitude is not.
* The route's Gibbs-level access cost (Delta G_access) could not be evaluated for any bound state: the three constrained eta2 bound states carry no harmonic frequency analysis and no M06-L/SMD single point of their own, so only electronic-level (Delta E) access costs are reported. The Gibbs convention G = E_M06L,SMD + (G_B3LYP,RRHO - E_B3LYP) is implemented and is used for every state that does have both levels.
* The unconstrained optimisation of the neutral olefin-bound states (dippf)Pd(Ar)I and (dippf(O))Pd(Ar)I drives the olefin out of the coordination sphere; the bound states reported here are constrained eta2 minima, so the access costs are conformer- and constraint-local rather than fully relaxed association energies.
* The neutral phenoxide-containing candidate (dippf(O))Pd(Ar)(OPh)(S) did not converge within the compute budget and carries no energy and no insertion profile, so no insertion discrimination is available for that candidate environment.
* Only one olefin-bound conformer per catalyst state was carried forward; no conformer ensemble, no relative-population analysis and no solution speciation were computed, so the population of any candidate catalyst state in either condition set is unknown.
* The protocol was executed with ORCA 6.1.1 instead of Gaussian 16 C.01, because the Gaussian route (Int=UltraFine with analytic Hessians) exceeded the wall-clock and memory budget of the managed jobs; the two programs are not interchangeable in absolute energy (free_S: ORCA -386.5641 Eh vs Gaussian -386.8210 Eh for the same basis), so all comparisons in this report are internally consistent within ORCA.
* The closed mono-oxide chelate carries one soft imaginary mode of -13.15 cm-1 in its harmonic frequency analysis. It is an order of magnitude below the usual soft-mode threshold and is treated as a numerical soft mode, but the state is consequently not certified as a strict minimum.
* No experimental styrene benchmark was supplied, so the styrene contrasts have no experimental counterpart and cannot be used to validate the substrate-dependence argument.
* The computed insertion channels of 1,2-dihydronaphthalene are the aryl-to-C3 and aryl-to-C4 channels of the coordinated C3=C4 bond. They are not the alpha/beta competition of the two supplied products: the supplied alpha product (1-aryl-1,2-dihydronaphthalene, aryl on C1, C3=C4 retained) cannot arise from insertion into the coordinated C3=C4 bond, because that insertion consumes the very bond the alpha product retains. The alpha product must form from a different coordinated-alkene isomer (or from a different mechanism) that was not modelled, so the calculations characterise the competition between a C3-aryl (beta-type) and a C4-aryl product and cannot by themselves account for the supplied alpha/beta ratio of 7:1.
* The 298.15 K thermochemistry does not reproduce the nominal 100 degrees C heating condition of the experiments, and no product ratio, rate constant or yield is inferred anywhere in this report.

### 6.1 Requested quantities that could not be computed

The following metrics were requested by the route but could not be produced from the completed managed calculations; they are reported as *not computed* everywhere they appear above, and no substitute number was invented for them.

* `G_cat_IO_open_S`
* `G_cat_IO_open_STY`
* `G_cat_I_open_S`
* `dG_access_diphosphine_S`
* `dG_access_monooxide_S`
* `dG_access_monooxide_STY`

## 7. Failed and abandoned attempts

1. **Gaussian 16 route.** Abandoned for the size of these systems: the analytic Hessian of a 74-106 atom Pd complex at Int=UltraFine exceeded the managed-job memory limit and the combined `Opt Freq` jobs were killed. The protocol was therefore executed with ORCA 6.1.1, and the absolute energies are not interchangeable between the two programs.

2. **Redundant-internal-coordinate optimisation.** The default `Opt` thrashed on the large Pd complexes (50-78 cycles with the RMS gradient stuck between 1e-4 and 3e-2). Switching to the Cartesian L-BFGS optimiser (`L-Opt`) fixed it, but `L-Opt` rejects non-Cartesian constraints, so the constrained eta2 bound-state optimisations had to use the redundant-internal `Opt` with loose thresholds.

3. **Separate Hessian jobs.** The analytic Hessian was moved out of the optimisation into its own `Freq` job with a reduced `%maxcore` per core, because the combined jobs exceeded the memory limit. One 8-core attempt reached 34 GB RSS and was cancelled; a 16-core `%maxcore 2000` job (40 GB) succeeded.

4. **Unconstrained olefin binding.** Both neutral bound-state optimisations dissociated the olefin instead of binding it; the constrained eta2 protocol described in section 3 was adopted instead, and the constraint is recorded as an approximation rather than hidden.

5. **Saddle searches (`OptTS` and `ScanTS`).** `OptTS` fell back to a full numerical Hessian (ORCA: 'Analytical Hybrid or Partial Hessian not available! ===> Switching to Numerical Hessian!'), which does not fit the job budget for 93-106 atoms, and `ScanTS` needed hundreds of constrained optimisations per scan step and did not reach its saddle stage. Both were abandoned and replaced by the constrained relaxed scans reported in section 4.2. The six abandoned jobs were cancelled; no result of them is used.

6. **Phenoxide insertion environment.** The constrained optimisation of the neutral (dippf(O))Pd(Ar)(OPh)(S) state did not reach the convergence criteria within the budget; the job was stopped and the state is reported without an energy and without an insertion profile, so the second candidate insertion environment of the KOPh condition set remains untested.

## 8. Reproduction

Every number above comes from a managed job under `outputs/execution_jobs/<job_id>/` and is listed in `report/results.json` together with the evidence entries that point at the native input deck and the native output log of each calculation.

The pipeline is:

1. `code/build_models2.py` - build the catalyst and substrate geometries and the role ledgers (managed analysis job, runtime `core`).
2. ORCA `L-Opt` / constrained `Opt` geometry optimisations (native jobs).
3. ORCA `Freq` jobs on the converged geometries.
4. ORCA M06-L/SMD single points on the same geometries.
5. `code/mkscan3.py` - build the constrained relaxed-scan decks for the four aryl-migration channels.
6. `code/collect_final.py` - parse the logs and assemble the thermochemistry and the reported metrics (`thermochemistry.json`, `metrics.json`, `metrics.csv`).
7. `code/pack_final_geoms.py` - publish the converged geometries to `outputs/structures_opt/` with a manifest recording the producing job, the charge, the multiplicity and the convergence status of each state.
8. `code/write_results.py` and `code/write_report.py` - write `report/results.json` and this file.

No scientific calculation, numerical fitting or data parsing was executed through a built-in shell; every such step is a managed native job or a managed analysis job with a declared runtime, declared inputs and declared outputs.

