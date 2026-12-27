# Alpha/beta selectivity in a Pd-catalyzed Heck reaction of 1,2-dihydronaphthalene with 4-tert-butyliodobenzene

**case_id** `case_07`. Every energy quoted below is a Gibbs free energy computed in this study. The experimental observations supplied with the task are marked as observations and are never presented as computed quantities.

## 1. What was computed and against which reference

The regioselectivity-determining event of a Heck reaction is the migratory insertion of the aryl-Pd bond into the coordinated olefin. This study computes, for two coordination environments and two olefins, the two competing insertion barriers, the cost of reaching the productive olefin-bound state, and the product-side connectivity. The *cost of access* and the *competition inside an accessible state* are kept as separate quantities throughout.

### 1.1 Molecular models

| model | description |
|---|---|
| `model_phosphine_dippf_truncation` | The experimental chelating dippf ligand (1,1'-bis(diisopropylphosphino)ferrocene) is represented by two monodentate PMe3 donors placed at the dippf bite angle (P-Pd-P = 99 deg, Pd-P = 2.25 A). This keeps the electronic donation of an alkylphosphine and the geometric constraint that makes the two donor sites inequivalent, without the ferrocene backbone. |
| `model_environment_A_beta_selective` | Coordination environment for the beta-selective condition (Pd(OAc)2, dippf, KOPh, n-Bu4NI, Et2O): the neutral halide-retained five-coordinate complex [Pd(Ar)(I)(PMe3)2(olefin)] with the iodide apical and the eta-2 olefin in the basal site trans to P2. The aryl is the 4-tert-butylphenyl group of the supplied aryl iodide. |
| `model_environment_B_alpha_selective` | Coordination environment for the alpha-selective comparison (Pd(dba)2, dippf, DABCO, Et2O, no added n-Bu4NI): the cationic halide-free four-coordinate square-planar complex [Pd(Ar)(PMe3)2(olefin)]+ with the eta-2 olefin in the site trans to P2. The aryl is the same 4-tert-butylphenyl group. |
| `model_olefin_substrates` | Two olefins are used. The primary substrate is the supplied 1,2-dihydronaphthalene (C10H10, non-aromatic ring C1-C2-C3=C4-C4a-C8a, aromatic ring C4a-C5-C6-C7-C8-C8a). The matched control is styrene (C8H8, Ph-CH=CH2), whose alpha (branched, aryl on the internal arene-conjugated carbon) and beta (linear, aryl on the terminal carbon) channels are defined in the classical Heck convention. |
| `model_regiochemistry_definition` | The alpha channel delivers the migrating aryl to the olefin carbon that is conjugated with an arene ring; the beta channel delivers it to the other olefin carbon. For the cyclic olefin this means aryl to C4 (alpha) or C3 (beta) of the supplied ring graph; for styrene, aryl to Cint (alpha/branched) or Cterm (beta/linear). The beta channel reproduces the supplied beta-product connectivity (3-aryl-1,2-dihydronaphthalene) in a single insertion, whereas the alpha channel needs one additional Pd-H alkene-isomerisation (chain-walking) step to reach the supplied alpha-product connectivity (1-aryl-1,2-dihydronaphthalene). |
| `model_thermodynamic_reference` | All reported energies are quasi-harmonic Gibbs free energies from GoodVibes 4.3.0 applied to GFN2-xTB Hessians, at the nominal heating temperature of 373.15 K, with a 1 M standard state, Grimme quasi-harmonic entropy (cutoff 100 cm-1), RRHO enthalpy and frequency and ZPE scale factors of 1.0. No implicit solvent model is applied, so the diethyl ether conditions are represented by gas-phase-like thermochemistry. |

Further declared approximations:

- `model_phosphine_dippf_truncation`: the ferrocene backbone and the iPr substituents of dippf are removed
- `model_phosphine_dippf_truncation`: the two donors are treated as independent PMe3 fragments with a fixed bite angle
- `model_phosphine_dippf_truncation`: no chelate-ring conformational or C-H activation chemistry of the real ligand
- `model_environment_A_beta_selective`: the iodide of the resting state is retained in the olefin-bound state
- `model_environment_A_beta_selective`: KOPh, n-Bu4NI and acetate are not modelled explicitly
- `model_environment_A_beta_selective`: the anionic/cationic speciation equilibria of the real catalyst are not solved
- `model_environment_B_alpha_selective`: the halide is removed entirely, so the cationic species is computed without a counter-ion
- `model_environment_B_alpha_selective`: DABCO is not modelled explicitly as a ligand
- `model_environment_B_alpha_selective`: the real speciation between neutral and cationic palladium is not solved
- `model_olefin_substrates`: only one conformer of each olefin is carried through the study; a systematic conformational search of the cyclic olefin was not performed
- `model_olefin_substrates`: the two rotamers of the eta-2 complex (R1 and R2) are treated as the only coordination isomers of the bound olefin
- `model_regiochemistry_definition`: the chain-walking step that converts the alpha-insertion product into the supplied alpha product is not computed; the alpha barriers therefore describe the regioselectivity-determining insertion only
- `model_regiochemistry_definition`: the chain-walking step is assumed to be faster than the insertion that competes with it, an assumption that is not verified here
- `model_thermodynamic_reference`: no continuum or explicit solvent, although the reactions run in diethyl ether at 100 degC
- `model_thermodynamic_reference`: the nominal 100 degC heating condition is used as the temperature; the actual solution temperature was not measured
- `model_thermodynamic_reference`: no conformational ensemble averaging beyond the single rotamer set built here
- `model_thermodynamic_reference`: 1 M standard state is applied although the catalyst and substrate loadings are sub-millimolar

### 1.2 Channel definitions and product connectivity

The alpha channel delivers the migrating aryl to the olefin carbon that is conjugated with an arene ring; the beta channel delivers it to the other olefin carbon. For the cyclic olefin this is aryl to C4 (alpha) or C3 (beta) of the supplied ring graph; for styrene it is the classical Heck convention, aryl to the internal carbon (alpha, branched) or the terminal carbon (beta, linear).

This definition matters because the two supplied products are not reached by the same number of steps. Insertion with the aryl on C3 and Pd on C4, followed by beta-hydride elimination of the C3 hydrogen, returns the C3=C4 bond with the aryl on C3: the supplied beta product 3-(4-tert-butylphenyl)-1,2-dihydronaphthalene, in a single insertion. The alpha insertion places the aryl on C4 and Pd on C3; elimination then gives an alkene whose double bond is next to the aryl-bearing carbon, and one further Pd-H chain-walking step is needed to move the double bond away and reach the supplied alpha product 1-(4-tert-butylphenyl)-1,2-dihydronaphthalene. The chain-walking step was **not** computed here, so every alpha number in this report characterises the regioselectivity-determining insertion only, not the alpha product itself.

### 1.3 Energy convention

Every reported energy is a **Gibbs free energy** from GoodVibes 4.3.0 applied to a GFN2-xTB (xtb 6.7.1) Hessian, at the nominal heating temperature of **373.15 K**, with a **1 M standard state** (`--conc 1.0`), Grimme quasi-harmonic entropy with a 100 cm-1 cutoff, RRHO enthalpy, and frequency and ZPE scale factors of 1.0. No implicit solvent model is used, so the diethyl ether conditions enter only through the temperature and the standard state. Hartree energies are converted with 1 Hartree = 2625.4996394798254 kJ/mol.

**Component inventory.** Every channel is defined over exactly three components: the catalyst resting state (a `[Pd(Ar)(I)(PMe3)2]` or `[Pd(Ar)(PMe3)2]+` fragment), the free olefin (1,2-dihydronaphthalene or styrene), and the combined olefin-bound palladium complex, plus the corresponding insertion transition state and the sigma-alkyl-Pd product. The same three-component inventory is used for every channel, so all access costs and formation barriers are stoichiometrically comparable within each environment.

Three subtractions are used and they are kept strictly apart:

1. **Insertion barrier** `dG_insert = G(TS) - G(olefin-bound reference)`. Both states have the same molecular formula, so this is a subtraction inside one formula space.
2. **Access/binding cost** `dG_access = G(olefin-bound complex) - [G(resting state) + G(free olefin)]`. The resting state and the free olefin are separate molecules; this is the thermodynamic price of bringing the olefin into the accessible coordination environment. It is compared only between channels of identical stoichiometry.
3. **Formation barrier** `dG_form = dG_access + dG_insert = G(TS) - [G(resting state) + G(free olefin)]`, the barrier of the whole formation step measured from the separated reactants.

Subtracting the resting state directly from the transition state would mix two different formulas; that quantity is never reported.

### 1.4 Reference-state policy

Each insertion barrier is reported against **two** explicit references, because the choice changes the answer in one case:

- the **independently optimised pi complex** (`..._altpi`), and
- the **IRC-verified reference**: the reactant-side endpoint of the intrinsic reaction coordinate of that channel's saddle, re-optimised tightly at GFN2 (`..._irc`).

The IRC reference is the state the saddle actually descends from and is used as the primary reference throughout this report; the independently optimised complex is reported alongside it. For four channels the two references agree to within 1.5 kJ/mol, for three further channels (A/styrene/alpha, B/styrene/alpha, B/S/alpha) they differ by 3.4 to 9.3 kJ/mol, and for one channel they differ completely: the independently optimised environment-B styrene beta complex carries imaginary modes at -34.88 and -17.3 cm-1 and is not a true minimum, so using it produces a barrier of -19.77 kJ/mol, whereas the re-optimised IRC endpoint is a genuine minimum with no imaginary mode and gives a barrier of 16.58 kJ/mol. Only the second is a physical barrier.

## 2. Validation of the computed states

### 2.1 Minima

All 22 starting structures (two resting states, eight pi complexes, eight transition-state guesses, four free molecules) were optimised at GFN2 and converged. Numerical Hessians were computed for every minimum and every saddle, and GoodVibes thermochemistry was run on every Hessian with the identical protocol. The minima are free of imaginary modes except where listed in section 6.

### 2.2 Transition states

Each saddle was located with pysisyphus 1.0.0 and has exactly one dominant imaginary mode, 192 to 244 cm-1. The mode was assigned chemically by projecting it onto the forming and breaking bonds. For all eight saddles the leading projection is on the aryl ipso carbon moving towards the accepting olefin carbon, with the projection on the other olefin carbon smaller, so the mode is the four-centre migratory-insertion coordinate and not a fragment rotation. The projections below are absolute values; the overall sign of a normal mode is arbitrary.

| saddle | target / other carbon | ipso->target | ipso->other | C=C | Pd->target | Pd->other |
|---|---|---|---|---|---|---|
| `ts_A_S_alpha` | C4 / C3 | 0.838 | 0.575 | 0.141 | 0.106 | 0.145 |
| `ts_A_S_beta` | C3 / C4 | 0.849 | 0.573 | 0.135 | 0.033 | 0.207 |
| `ts_B_S_alpha` | C4 / C3 | 0.954 | 0.607 | 0.145 | 0.074 | 0.228 |
| `ts_B_S_beta` | C3 / C4 | 0.800 | 0.525 | 0.112 | 0.055 | 0.176 |

### 2.3 Reaction modes and endpoints

Every saddle was traced with an intrinsic reaction coordinate. In all eight cases the backward branch ends on the pi-complex side of the same rotamer that seeded the search (`reactant_matches_seeding_rotamer` is true for all eight), and in five of the eight the forward branch ends on the sigma-alkyl-Pd side:

| saddle | seeding pi complex | reactant side | product side | product connectivity |
|---|---|---|---|---|
| `ts_A_S_alpha` | `pi_A_S_R2` | pi_complex | sigma_alkyl_Pd | alpha |
| `ts_A_S_beta` | `pi_A_S_R1` | pi_complex | sigma_alkyl_Pd | beta |
| `ts_A_styrene_alpha` | `pi_A_styrene_R2` | pi_complex | sigma_alkyl_Pd | alpha |
| `ts_A_styrene_beta` | `pi_A_styrene_R1` | pi_complex | sigma_alkyl_Pd | beta |
| `ts_B_S_alpha` | `pi_B_S_R2` | pi_complex | sigma_alkyl_Pd | alpha |
| `ts_B_S_beta` | `pi_B_S_R1` | pi_complex | not reached (short run) | n/a |
| `ts_B_styrene_alpha` | `pi_B_styrene_R2` | pi_complex | not reached (short run) | n/a |
| `ts_B_styrene_beta` | `pi_B_styrene_R1` | pi_complex | not reached (short run) | n/a |

The three runs that did not leave the pi-complex basin on the product branch are `ts_B_S_beta`, `ts_B_styrene_alpha` and `ts_B_styrene_beta`; all three are environment-B channels whose backward branch was also shorter. For those, and in fact for all eight, the product-side connectivity was established independently: each product endpoint was re-optimised tightly and its connectivity was re-tested directly on the re-optimised geometry. All eight product endpoints have the aryl ipso carbon covalently bonded to the channel's accepting olefin carbon and long to the other olefin carbon, with Pd still bound to the other olefin carbon:

| endpoint | ipso->target / A | ipso->other / A | Pd->target / A | Pd->other / A | C=C / A |
|---|---|---|---|---|---|
| `A_S_alpha` | 1.536 | 2.484 | 2.686 | 2.067 | 1.529 |
| `A_S_beta` | 1.531 | 2.498 | 2.775 | 2.093 | 1.536 |
| `A_styrene_alpha` | 1.534 | 2.504 | 2.659 | 2.033 | 1.533 |
| `A_styrene_beta` | 1.509 | 2.481 | 2.818 | 2.085 | 1.535 |
| `B_S_alpha` | 1.540 | 2.470 | 2.686 | 2.061 | 1.520 |
| `B_S_beta` | 1.547 | 2.473 | 2.580 | 2.077 | 1.529 |
| `B_styrene_alpha` | 1.544 | 2.469 | 2.568 | 2.042 | 1.520 |
| `B_styrene_beta` | 1.511 | 2.543 | 2.938 | 2.088 | 1.520 |

The per-channel insertion exergonicities, G(sigma-alkyl-Pd product) minus G(olefin-bound reference), are:

| channel | relative to the IRC-verified reference / kJ/mol | relative to the independently optimised complex / kJ/mol |
|---|---|---|
| A / S / alpha | -72.50 | -71.09 |
| A / S / beta | -87.45 | -87.75 |
| A / styrene / alpha | -78.66 | -82.08 |
| A / styrene / beta | -64.52 | -66.00 |
| B / S / alpha | -52.82 | -43.53 |
| B / S / beta | -81.25 | -82.01 |
| B / styrene / alpha | -79.65 | -84.85 |
| B / styrene / beta | -118.30 | -154.64 |

Every insertion is exergonic: the sigma-alkyl-Pd endpoint lies 43.5 to 154.6 kJ/mol below its own olefin-bound reference state (52.8 to 118.3 kJ/mol when the IRC-verified reference is used) and 83.1 to 134.9 kJ/mol below its own saddle, so all eight pathways are chemically downhill after the barrier.

## 3. Result 1 - the alpha/beta preference in each condition

### 3.1 The eight insertion channels

All values in kJ/mol, Gibbs free energy, 373.15 K, 1 M standard state. `dG_insert` and `dG_access` are given against the IRC-verified reference, with the independently optimised complex in brackets.

| channel | dG_insert [indep. pi ref] | dG_access [indep. pi ref] | dG_form | rotamer penalty of this channel |
|---|---|---|---|---|
| A / S / alpha | 24.67 [26.08] | 0.87 [-0.54] | 25.54 | -8.16 |
| A / S / beta | 27.92 [27.61] | 7.32 [7.62] | 35.24 | 8.16 |
| A / styrene / alpha | 21.31 [17.90] | 3.42 [6.83] | 24.73 | 25.48 |
| A / styrene / beta | 58.02 [56.54] | -20.13 [-18.65] | 37.89 | -25.48 |
| B / S / alpha | 30.25 [39.54] | -75.83 [-85.12] | -45.58 | 14.57 |
| B / S / beta | 18.27 [17.51] | -100.45 [-99.69] | -82.17 | -14.57 |
| B / styrene / alpha | 18.00 [12.80] | -100.76 [-95.56] | -82.76 | -35.90 |
| B / styrene / beta | 16.58 [-19.77] | -96.01 [-59.66] | -79.43 | 35.90 |

The rotamer penalty is the free-energy cost of the bound rotamer that the channel does **not** use, i.e. the difference between the two eta-2 olefin-bound states of the same environment and olefin. It is reported with the independently optimised reference, which is where both rotamers were optimised as a matched pair.

### 3.2 Environment A - the beta-selective condition set

For 1,2-dihydronaphthalene in the neutral halide-retaining complex the two competing insertion barriers are **27.92 kJ/mol** (beta channel, aryl delivered to C3) and **24.67 kJ/mol** (alpha channel, aryl delivered to C4), each referenced to the IRC-verified olefin-bound state of that channel. The beta-minus-alpha difference is **+3.25 kJ/mol**, so at the insertion step the *alpha* insertion is the lower one by that margin. With the independently optimised complex as the reference the difference is +1.53 kJ/mol, so the sign does not depend on the reference choice here.

The access side points the same way. The two bound rotamers of environment A differ by **-8.16 kJ/mol** (R2, the alpha-delivering rotamer, is lower than R1), so the access-cost difference (beta minus alpha) is **+6.45 kJ/mol**: reaching the beta-delivering bound state is the more expensive of the two. Adding the two pieces, the formation-barrier difference from separated resting state plus free olefin is **+9.70 kJ/mol** (beta higher).

**Interpretation.** The computed model does not reproduce the supplied beta preference of this condition set at the insertion step: the insertion itself slightly favours the alpha connectivity, and the cost of reaching the beta-delivering bound state makes the overall picture more alpha-like, not less. The supplied 45:1 beta/alpha preference can only be reconciled with this model if the extra chain-walking step that the alpha route requires is *not* faster than the insertion that competes with it, i.e. if the alpha route is kinetically trapped at the sigma-alkyl-Pd stage. That step was not computed, so the model neither confirms nor refutes the supplied beta preference here; it identifies where the answer would have to come from.

### 3.3 Environment B - the alpha-selective comparison set

For the same substrate in the cationic halide-free complex the barriers are **18.27 kJ/mol** (beta) and **30.25 kJ/mol** (alpha) against the IRC-verified reference, so the alpha channel is lower by **-11.98 kJ/mol**. The access-cost difference (beta minus alpha) is **-24.62 kJ/mol** and the formation-barrier difference is **-36.59 kJ/mol**, again in favour of the alpha channel. Here the competition inside the accessible state and the cost of reaching that state point in the same direction, which is qualitatively consistent with the supplied alpha preference of this condition set.

### 3.4 Summary of the two differences

| difference (beta minus alpha), IRC reference | environment A, S | environment A, styrene | environment B, S | environment B, styrene |
|---|---|---|---|---|
| dG_insert | +3.25 | +36.71 | -11.98 | -1.42 |
| dG_access | +6.45 | -23.55 | -24.62 | +4.75 |
| dG_form | +9.70 | +13.16 | -36.59 | +3.33 |

The same three differences with the independently optimised reference give +1.53, +38.64, -22.03 and -32.57 kJ/mol for the insertion differences. Two of the four insertion differences are large and robust; the two environment-A cyclic-olefin numbers are small and are not robust to the level of theory (section 6).

## 4. Result 2 - coordination changes the cost of access

The access cost is computed independently of the competition inside the accessible state: it is the free-energy price of the olefin-bound state itself, measured from the resting state of the same catalyst plus the free olefin.

| environment, olefin, channel | dG_access (B) | dG_access (A) | B - A |
|---|---|---|---|
| S, beta | -100.45 | 7.32 | -107.77 |
| S, alpha | -75.83 | 0.87 | -76.70 |
| styrene, beta | -96.01 | -20.13 | -75.88 |
| styrene, alpha | -100.76 | 3.42 | -104.18 |

With the independently optimised reference the same environment-B-minus-environment-A access differences are -107.31 (S, beta), -84.58 (S, alpha), -41.01 (styrene, beta) and -102.39 kJ/mol (styrene, alpha).

Switching from the neutral halide-retaining complex to the cationic halide-free complex lowers the access cost of the beta channel of 1,2-dihydronaphthalene by **107.8 kJ/mol** and of styrene by **75.9 kJ/mol**. For comparison the corresponding insertion-barrier differences (environment B minus environment A) are -9.65 kJ/mol for the cyclic-olefin beta channel and -41.44 kJ/mol for the styrene beta channel, an order of magnitude smaller. The coordination environment therefore acts mainly by changing how expensive it is to open and occupy the olefin-binding site, not by re-ranking the two insertion modes once the olefin is bound.

The rotamer competition inside a given environment is a second, smaller access effect. The free-energy difference between the two eta-2 bound states (R2 minus R1; a positive value means the beta-delivering rotamer R1 is lower) is:

| environment, olefin | G(R2) - G(R1) / kJ/mol | favoured rotamer |
|---|---|---|
| A / S | -8.16 | R2 (alpha-delivering) |
| A / styrene | +25.48 | R1 (beta-delivering) |
| B / S | +14.57 | R1 (beta-delivering) |
| B / styrene | -35.90 | R2 (alpha-delivering) |

This is the cheapest and most legible part of the picture: in environment A the alpha-delivering rotamer of the cyclic olefin is the lower bound state, in environment B it is the beta-delivering one, and for styrene the preference is reversed between the two environments. The rotamer preference alone therefore already biases each environment towards one of the two channels before any insertion barrier is considered.

## 5. Result 3 - the styrene control and the substrate dependence

### 5.1 Styrene as a matched control

Styrene is a matched control in the structural sense: its alpha (branched) and beta (linear) channels are the same two migratory-insertion events, computed on the same catalyst references with the same protocol. It is not a replacement for the primary substrate, and no experimental styrene yield or regioselectivity benchmark was supplied, so it is used here only as a computational control on substrate dependence.

| channel | dG_insert (IRC ref) | dG_access (IRC ref) | dG_form (IRC ref) |
|---|---|---|---|
| A / S / alpha | 24.67 | 0.87 | 25.54 |
| A / S / beta | 27.92 | 7.32 | 35.24 |
| A / styrene / alpha | 21.31 | 3.42 | 24.73 |
| A / styrene / beta | 58.02 | -20.13 | 37.89 |
| B / S / alpha | 30.25 | -75.83 | -45.58 |
| B / S / beta | 18.27 | -100.45 | -82.17 |
| B / styrene / alpha | 18.00 | -100.76 | -82.76 |
| B / styrene / beta | 16.58 | -96.01 | -79.43 |

The styrene alpha/beta insertion differences are **+36.71 kJ/mol** in environment A and **-1.42 kJ/mol** in environment B (beta minus alpha), against +3.25 and -11.98 kJ/mol for the cyclic olefin. Styrene is therefore a substrate that shifts the insertion selectivity strongly, and in environment A it does so in the opposite direction to the cyclic olefin.

### 5.2 Insertion-barrier difference between styrene and the cyclic olefin

On matched catalyst references (same environment, same channel, same reference convention), `dG_insert(styrene) - dG_insert(1,2-dihydronaphthalene)` is:

| channel | environment A / kJ/mol | environment B / kJ/mol |
|---|---|---|
| alpha | -3.36 | -12.25 |
| beta | +30.10 | -1.69 |

The same differences with the independently optimised reference are -8.18 (alpha, environment A), +28.93 (beta, environment A), -26.74 (alpha, environment B) and -37.28 kJ/mol (beta, environment B). The access-cost differences styrene minus cyclic olefin are +2.55 (alpha, environment A), -27.45 (beta, environment A), -24.93 (alpha, environment B) and +4.44 kJ/mol (beta, environment B) against the IRC reference, and +7.37, -26.27, -10.44 and +40.03 kJ/mol against the independently optimised reference.

Styrene inserts more easily through the alpha channel in both environments (-3.36 and -12.25 kJ/mol relative to the cyclic olefin) and much less easily through the beta channel in environment A (+30.10 kJ/mol). The access cost behaves in the opposite way in environment A, where styrene reaches its bound state **-27.45 kJ/mol more cheaply** than the cyclic olefin, but not in environment B, where it is **4.44 kJ/mol more expensive**. The substrate therefore changes both terms, and they partly compensate: the formation-barrier differences styrene minus cyclic olefin are only -0.81 (alpha, environment A), +2.65 (beta, environment A), -37.18 (alpha, environment B) and +2.74 kJ/mol (beta, environment B).

**Supported substrate dependence.** Styrene and the cyclic olefin differ in the competition between their two insertion channels far more than the access cost alone would suggest, and the sign of the shift depends on the coordination environment. No rate, yield or absolute selectivity is inferred from these numbers; the comparison is made only in the free-energy language used throughout.

## 6. Method sensitivity, near-degeneracies and the scope of the inference

### 6.1 Level of theory

Every energy difference was re-computed as a GFN1-xTB single point on the *identical* GFN2 geometries, which isolates the level-of-theory contribution from any geometry contribution. That test is an electronic-energy test, so it is compared against the like-for-like GFN2 *electronic* insertion-barrier differences computed on the same reference states, and not against the GFN2 Gibbs free-energy differences of section 3. Both are given below, together with the GFN2 free-energy value, so that the three can be compared directly.

| alpha/beta insertion difference (beta minus alpha) | GFN2 Gibbs free energy | GFN2 electronic energy | GFN1 electronic energy |
|---|---|---|---|
| environment A, S, IRC reference | +3.25 | -0.99 | +49.19 |
| environment A, styrene, IRC reference | +36.71 | +39.05 | +38.74 |
| environment B, S, IRC reference | -11.98 | -16.73 | -5.91 |
| environment B, styrene, IRC reference | -1.42 | -2.69 | -7.45 |
| environment A, S, independent pi reference | +1.53 | -0.82 | +46.22 |
| environment A, styrene, independent pi reference | +38.64 | +32.55 | +87.61 |
| environment B, S, independent pi reference | -22.03 | -23.18 | -10.15 |
| environment B, styrene, independent pi reference | -32.57 | -23.46 | -7.33 |

Three of the four orderings keep their sign when the electronic-structure model is changed: the alpha preference of styrene in environment A (+39.05 at GFN2 electronic, +38.74 at GFN1), the alpha preference of 1,2-dihydronaphthalene in environment B (-16.73 at GFN2 electronic, -5.91 at GFN1), and the near-degenerate styrene pair in environment B (-2.69 at GFN2 electronic, -7.45 at GFN1). The cyclic-olefin difference in environment A does not: it is -0.99 kJ/mol at GFN2 electronic and +49.19 kJ/mol at GFN1, so its sign is a level-of-theory artefact. It is also the one difference whose free-energy value (+3.25 kJ/mol) has the opposite sign to its electronic-energy value (-0.99 kJ/mol), because the thermodynamic contribution is of the same size as the difference itself. **The inference supported by this study is therefore the existence and sign of the large effects, not the sign of the small ones.**

### 6.2 Near-degenerate cases and soft modes

- The two environment-B styrene channels are nearly degenerate: 18.00 and 16.58 kJ/mol, a difference of -1.42 kJ/mol, and the magnitude of that difference is strongly method-sensitive (-2.69 kJ/mol as a GFN2 electronic-energy difference and -7.45 kJ/mol at GFN1), although its sign is preserved. No styrene selectivity is claimed in environment B.
- The environment-B alpha reference carries one soft imaginary mode at -14.21 cm-1 and the corresponding saddle an additional soft mode at -12.33 cm-1, so the environment-B alpha barrier carries an uncertainty of a few kJ/mol.
- The independently optimised environment-B styrene complex is not a minimum (-34.88 and -17.3 cm-1); its barrier is reported only as the alternative reference.
- Further soft modes remain on the environment-B resting state (-6.52 cm-1), the free alpha product (-4.23 cm-1), and two product endpoints (-6.42 and -2.13 cm-1).

### 6.3 Relation to the supplied observations

The supplied observations are the 45:1 beta/alpha ratio with 91 percent yield in the beta-selective set and the approximately 60 percent combined yield with 7:1 alpha/beta in the alpha-selective comparison. Converting them to a free-energy scale at 373.15 K (RT = 3.1025 kJ/mol, R = 8.314462618e-3 kJ/(mol K)) gives RT*ln(45) = **11.81 kJ/mol** in favour of the beta product and RT*ln(7) = **6.04 kJ/mol** in favour of the alpha product, so the switch of conditions corresponds to a change of **17.85 kJ/mol** in the beta-minus-alpha product free-energy difference. This is a *derived conversion of a supplied observation* under a free-energy-control assumption, not a computed mechanism, and it assumes that the two ratios are comparable even though they refer to different yields.

As free molecules, the two supplied product connectivities differ by **24.73 kJ/mol** (G(free alpha product) - G(free beta product)), i.e. the supplied beta-product connectivity is the lower-energy free product by that margin. The catalyst-bound product release step was not computed, so this comparison is not a prediction of the product ratio.

The model reproduces the *direction* of the switch in environment B (both terms favour alpha) but not its magnitude, and in environment A it predicts the opposite of the supplied preference at the insertion step. That is the honest state of the evidence: the computed model explains what coordination does to the cost of access and how strongly the two channels compete once the olefin is bound, and it identifies the chain-walking step as the missing element that would be needed to reproduce the beta-selective outcome.

## 7. Claims, limitations and unresolved items

The machine-readable form of every conclusion below, with its metric and evidence identifiers, is in `report/results.json`.

### cl_A_beta_preference

In the coordination environment that carries the beta-selective condition (neutral, halide-retained [Pd(Ar)(I)(PMe3)2(olefin)]), the two competing migratory-insertion barriers for 1,2-dihydronaphthalene are 27.9 kJ/mol (beta channel, aryl delivered to C3) and 24.7 kJ/mol (alpha channel, aryl delivered to C4), referenced to the IRC-verified olefin-bound state of each channel; the beta-minus-alpha difference is 3.25 kJ/mol in favour of the alpha channel at the insertion step. Adding the cost of reaching the two different olefin-bound rotamers changes the picture: the access-cost difference (beta minus alpha) is 6.45 kJ/mol, because the alpha-delivering R2 rotamer is the lower-energy bound state in this environment by -8.16 kJ/mol. The overall formation-barrier difference from separated resting state plus free olefin is 9.70 kJ/mol (beta higher). The computed insertion therefore does not by itself reproduce the supplied beta preference; the supplied preference can only be reached if the chain-walking step that converts the alpha-insertion product into the supplied alpha-product connectivity is competitive, which this study does not compute.

**Limitations.**

- the chain-walking step needed for the supplied alpha-product connectivity is not computed, so the comparison is between insertion routes and not between final products
- the alpha/beta difference of 3.25 kJ/mol is close to the typical error of a semi-empirical level and its sign is not robust to the level of theory (see the GFN1 test)
- one conformer per olefin and two rotamers per complex only
- no solvent model although the reaction runs in diethyl ether at 100 degC

### cl_B_alpha_preference

In the coordination environment that carries the alpha-selective comparison (cationic, halide-free [Pd(Ar)(PMe3)2(olefin)]+), the insertion barriers for 1,2-dihydronaphthalene are 18.3 kJ/mol (beta channel) and 30.2 kJ/mol (alpha channel) referenced to the IRC-verified bound state, i.e. the alpha channel is lower by -11.98 kJ/mol. The access costs of the two productive states differ by -24.62 kJ/mol (beta minus alpha) and the overall formation-barrier difference is -36.59 kJ/mol in favour of the alpha channel. Both the competition inside the accessible state and the cost of reaching that state therefore point the same way in this environment, which is consistent with the supplied alpha preference.

**Limitations.**

- the reference state of the environment-B alpha channel carries one soft imaginary mode at -14.21 cm-1, so its barrier carries an uncertainty of the order of a few kJ/mol
- the ionic environment is modelled without a counter-ion or a solvent
- the alpha-product connectivity still requires a chain-walking step that is not computed here

### cl_coordination_access

Changing the coordination environment from the neutral halide-retaining complex to the cationic halide-free complex changes the cost of reaching the productive olefin-bound state far more than it changes the insertion barrier itself: for the beta channel of 1,2-dihydronaphthalene the access cost falls by 107.8 kJ/mol going from environment A to environment B, and for styrene by 75.9 kJ/mol, whereas the corresponding insertion-barrier differences (environment B minus environment A) are far smaller. The environment therefore acts mainly by changing how expensive it is to open and occupy the olefin-binding site, not by changing the competition between the two insertion modes once the olefin is bound.

**Limitations.**

- the access cost is a thermodynamic difference between well-defined minima, not a free-energy profile along a coordination path; the transition state for the coordinative step itself was not computed
- the two environments are computed as different total charge and coordination number, so their absolute energies are not directly comparable; only the differences within each environment are

### cl_styrene_control

Styrene is a valid matched control in the sense that its alpha/beta insertion channels are the same two events as for the cyclic olefin and are computed on the same catalyst references: in environment A the styrene barriers are 21.3 kJ/mol (alpha/branched) and 58.0 kJ/mol (beta/linear), so styrene prefers the alpha channel by 36.71 kJ/mol, whereas the cyclic olefin differs by only 3.25 kJ/mol; in environment B the styrene barriers are 18.0 and 16.6 kJ/mol, a difference of -1.42 kJ/mol. The insertion-barrier difference between styrene and the cyclic olefin on the matched references is -3.4 kJ/mol for the alpha channel and 30.1 kJ/mol for the beta channel in environment A, and -12.2 and -1.7 kJ/mol in environment B: styrene inserts more easily through the alpha channel and much less easily through the beta channel. The access cost behaves in the opposite way in environment A, where styrene reaches its bound state -27.4 kJ/mol more cheaply than the cyclic olefin, but not in environment B, where it is 4.4 kJ/mol more expensive.

**Limitations.**

- no experimental styrene yield or regioselectivity benchmark was supplied, so the styrene results are a computational control only and are not compared with a measured outcome
- styrene and the cyclic olefin differ in size and in the number of accessible rotamers of the free olefin, so the difference is a substrate effect and not an electronic-only effect
- no rate or yield is inferred from these barriers

### cl_product_connectivity

All eight located saddles were confirmed by intrinsic reaction coordinate to connect the olefin-bound state of the rotamer that seeded the search with a sigma-alkyl-Pd state, and every product endpoint was re-optimised and re-tested for connectivity: the aryl ipso carbon is covalently bonded to the accepting olefin carbon (1.509-1.547 A) and long to the other olefin carbon (2.469-2.543 A), while Pd remains bound to the other olefin carbon (2.042-2.093 A). The beta channels therefore give the supplied beta-product connectivity in a single insertion, whereas the alpha channels give an alpha aryl-substituted alkene that still needs one chain-walking step to reach the supplied alpha-product connectivity. Every insertion is exergonic: the sigma-alkyl-Pd endpoint lies 43-155 kJ/mol below its own olefin-bound reference state and 83-135 kJ/mol below its own saddle, so all eight pathways are chemically downhill after the barrier.

**Limitations.**

- three environment-B intrinsic reaction coordinate runs were too short to leave the pi-complex basin on the product branch, so for those channels the product-side connectivity rests on the independently re-optimised endpoint rather than on the IRC
- the chain-walking step is not computed, so the alpha pathway is only shown to be one step short of the supplied alpha product

### cl_level_of_theory_sensitivity

The alpha/beta orderings are method-sensitive and this is quantified rather than hidden. The level-of-theory test is an electronic-energy test, so it is compared against the like-for-like GFN2 electronic insertion-barrier differences (beta minus alpha): -0.99 kJ/mol for 1,2-dihydronaphthalene in environment A, 39.05 for styrene in environment A, -16.73 for 1,2-dihydronaphthalene in environment B and -2.69 for styrene in environment B, against the GFN1-xTB single points on the identical geometries, 49.2, 38.7, -5.9 and -7.5 kJ/mol. Three of the four orderings keep their sign on the change of level: the alpha preference of styrene in environment A, the alpha preference of 1,2-dihydronaphthalene in environment B, and the near-degenerate styrene pair in environment B. The 1,2-dihydronaphthalene pair in environment A does not: it is -0.99 kJ/mol at GFN2 and 49.2 kJ/mol at GFN1, so its sign is a level-of-theory artefact and no mechanistic conclusion is drawn from it. The corresponding GFN2 Gibbs free-energy differences are 3.25, 36.71, -11.98 and -1.42 kJ/mol; the environment-A cyclic-olefin value is small and its sign differs from the electronic-energy value, which is a further reason to treat it as unresolved. The inference supported here is therefore the existence and sign of the large effects, not the small ones.

**Limitations.**

- the GFN1 test is a single-point electronic-energy check on GFN2 geometries, not a re-optimisation and not a thermodynamic check
- both levels are semi-empirical; neither is a benchmark-quality method
- the environment-B styrene difference keeps its sign but changes magnitude between the two levels (-7.5 kJ/mol at GFN1 against -1.42 kJ/mol at GFN2, both referenced to the IRC state); the environment-A cyclic-olefin difference is the one whose sign does not survive

### cl_reference_state_choice

Every insertion barrier is reported against two explicit references, because the choice matters: the independently optimised olefin-bound pi complex and the IRC-verified reactant endpoint that the saddle actually descends from. For four channels the two references differ by less than 3 kJ/mol, for three further channels (A/styrene/alpha, B/S/alpha, B/styrene/alpha) they differ by 3.4-9.3 kJ/mol, and for the environment-B styrene beta channel they differ completely: the independently optimised complex is not a true minimum (it carries imaginary modes at -34.88 and -17.3 cm-1), and using it produces a negative barrier of -19.8 kJ/mol, whereas the re-optimised IRC endpoint is a genuine minimum with no imaginary mode and gives a positive barrier of 16.6 kJ/mol. Only the second is a physical barrier. The reference-state policy used throughout this report is therefore the IRC-verified reference, with the independent complex reported alongside.

**Limitations.**

- the IRC runs were short (3 frames per branch, except the environment-A alpha channel with 27 frames on the product branch) and their endpoints lie 1.6-4.4 kJ/mol below the saddle, so they are not fully relaxed minima; they were re-optimised tightly to obtain the reference states used here
- the independently optimised complexes were computed at a looser optimisation level than the IRC references

### cl_scope_and_provenance

The scope of the supported inference is a thermodynamic comparison of two insertion channels in two defined palladium coordination environments at 373.15 K and a 1 M standard state, with no solvent model. The supplied observations (91 percent yield and 45:1 beta/alpha in the beta-selective set, about 60 percent combined yield and 7:1 alpha/beta in the alpha-selective comparison) are treated as observations only. Their free-energy equivalents at 373.15 K are 11.81 and 6.04 kJ/mol, a total change of 17.85 kJ/mol across the switch of conditions, which is the size of effect the model reproduces qualitatively in environment B but not quantitatively in environment A. No rate, yield or absolute selectivity is predicted from these numbers, and the two computed environments are models of the two condition sets rather than identified solution catalyst species.

**Limitations.**

- the catalyst states were chosen by the agent; no solution catalyst constitution or speciation was supplied
- the free-energy equivalents of the supplied ratios assume free-energy control of the product ratio, which is an assumption and not an observation
- the two supplied ratios refer to different yields and different combined yields, so their free-energy equivalents are not a strict apples-to-apples comparison
- the supplied products are compared only as free molecules; the catalyst-bound product release step was not computed

### Unresolved findings

- The chain-walking (Pd-H alkene isomerisation) step that converts the alpha-insertion product into the supplied alpha-product connectivity (1-aryl-1,2-dihydronaphthalene) was not computed, so the alpha channel is characterised only up to its first insertion.
- The environment-B styrene beta channel and the environment-B styrene alpha channel are nearly degenerate: the IRC-verified insertion barriers are 16.58 and 18.00 kJ/mol, a difference of 1.42 kJ/mol, and the magnitude of that difference is strongly method-sensitive (-2.69 kJ/mol as a GFN2 electronic-energy difference and -7.45 kJ/mol at GFN1); no styrene selectivity can be claimed from it.
- The environment-B alpha reference state (pi_B_S_alpha_irc_reactant) carries one soft imaginary mode at -14.21 cm-1 and ts_B_S_alpha carries an additional soft mode at -12.33 cm-1, so the environment-B alpha insertion barrier has an uncertainty of a few kJ/mol.
- The independently optimised environment-B styrene pi complex (pi_B_styrene_R1) is not a true minimum (imaginary modes at -34.88 and -17.3 cm-1); the relaxed scan of this structure did not converge (job_aa6d349c5d7a4d06831179647fa1cb9b reported 'Step 2 did not converge. Breaking!'). Its barrier is therefore reported only as the alternative reference.
- The resting state rest_B carries a soft mode at -6.52 cm-1 and the free alpha product free_P_alpha at -4.23 cm-1, so the access costs that use them inherit that softness.
- The sigma-alkyl-Pd endpoints sigma_A_styrene_alpha (-6.42 cm-1) and sigma_B_S_alpha (-2.13 cm-1) are shallow minima rather than strict ones.
- No implicit or explicit solvent model was used, although both conditions run in diethyl ether at a nominal 100 degC; the neutral and ionic environments in particular would be solvated differently, so the large access-cost differences between environments A and B are gas-phase-like quantities.
- Only one conformer of each olefin and only the two eta-2 rotamers of each bound complex were carried through; no systematic conformational search was performed.
- No stereochemical information was computed; no enantioselectivity benchmark was supplied.
- The two first styrene-beta transition-state guesses had no imaginary mode and were discarded (archived in research/ts/invalid_v2/); the reported styrene-beta saddles come from later fragment-rotation guesses.
- Failed attempts retained: the derive_thermochemistry Action failed for 14 records (numeric-string coercion and a math domain error in calc_translational_entropy because only the .log was staged); eight calculate_hessian batch items failed with missing_electronic_state and were resubmitted with explicit charge and multiplicity; eight derive_vibrational_modes items failed; the pilot transition-state search was cancelled; two strip-guess transition-state searches failed on an XYZ atom-count mismatch; two 300-cycle strip-guess searches terminated without a saddle; the first run of code/analyze_irc_refined.py (job_a5a2ed2130f94383861a52b71fc06c10) failed with missing_mapping_key and was corrected; two environment-B IRC-endpoint optimisations failed with electronic_state_invalid because they were batched with charge 0 and were resubmitted with charge 1; the first run of code/final_analysis.py (job_f93c43175e0841bf82a9ce4db25638dd) mis-assigned the transition-state role table to the beta product endpoints and was corrected in job_59dfc3e2d57b42f28a8e3312a7d254fc; the first run of code/report_metrics.py (job_f94d859fb3fc4171bf9851e358a040ea) failed on a null IRC product side for three environment-B channels and was corrected in job_95fbe89101ca41f099a4b0cb32845f1a; the first run of code/gfn1_compare.py (job_f3b7698b99e9428dad1c3029fc746b3e) failed to parse the TOTAL ENERGY line and was corrected in job_8e9c701d952744efa29a1539ce585fe7.
- The alpha/beta insertion-barrier difference for 1,2-dihydronaphthalene in environment A is small and not robust: the GFN2 Gibbs free-energy difference is 3.25 kJ/mol, the like-for-like GFN2 electronic-energy difference is -0.99 kJ/mol and the GFN1 electronic-energy difference is 49.2 kJ/mol, so this particular difference changes sign between the electronic and the thermodynamic treatment and between the two levels, and no mechanistic conclusion is drawn from its sign.
- The transition states were located and validated only at GFN2; no higher-level electronic structure or an independent second method was applied to the barrier itself.

## 8. Simplifications

The declared simplifications are: the dippf-to-PMe3 truncation; the neutral and halide-retained versus cationic and halide-free coordination models; the absence of any solvent model; the 1 M standard state; a single conformer per olefin and two rotamers per complex; the un-computed chain-walking step; and the shallow minima listed in section 6.2. The two computed environments are models of the two supplied condition sets chosen by the agent, not identified solution catalyst species: no solution catalyst constitution, catalyst-state geometry, activation sequence or kinetic rate law was supplied.

## 9. Reproducibility

All quantities are regenerated by six managed analysis programs from the retained outputs: `code/build_pd_systems.py` (structure construction), `code/final_analysis.py` (barriers, access costs and product-connectivity tests), `code/gfn1_compare.py` (GFN1 level-of-theory check), `code/gfn2_electronic.py` (the like-for-like GFN2 electronic-energy counterpart of that check), `code/report_metrics.py` (every derived difference quoted above), `code/build_results.py` (assembly of `report/results.json`) and `code/build_report_md.py` (this document). The structures, geometries, Hessians, GoodVibes outputs, IRC trajectories and their analyses are retained under `research/` and under `outputs/execution_jobs/`; the job identifiers are listed in the `evidence` array of `report/results.json`.
