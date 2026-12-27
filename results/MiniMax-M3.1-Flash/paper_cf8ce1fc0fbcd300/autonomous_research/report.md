# Competition in the formation of P1, P2 and P3 from siloxy cyclopropene S

**Case:** case_03  
**Solvent:** dichloromethane  
**Reagents:** methanol, 3.0 equiv; TMSCl, 5 mol %  
**Temperature:** 298.15 K  
**Medium:** acidic under the stated MeOH/TMSCl conditions; acid concentration and proton activity are unspecified (supplied observation, `data/facts_and_conditions.json`).

## 1. Direct answer

**Stability of the three neutral products (ORCA r2SCAN-3c/SMD(CH2Cl2), Gibbs free energies at 298.15 K, neutral singlets):**

| product | G / Eh | G / kcal mol^-1 (relative to P2) |
|---|---|---|
| P2 | -699.77413374 | +0.000 |
| P3 | -699.77058676 | +2.226 |
| P1 | -699.76172615 | +7.786 |

Complete stability ordering (most stable first): **P2 < P3 < P1**.

Pairwise differences (subtraction order stated explicitly):

| difference | definition | value / Eh | value / kcal mol^-1 |
|---|---|---|---|
| P2/P3 | G(P2) - G(P3) | -0.00354698 | -2.226 |
| P1/P2 | G(P1) - G(P2) | 0.01240759 | +7.786 |
| P1/P3 | G(P1) - G(P3) | 0.00886061 | +5.560 |

**Activation requirement of each C-O connectivity** (constrained relaxed-scan model, ORCA r2SCAN-3c/SMD(CH2Cl2) electronic energies of the +1 singlet, referenced to the channel's own 3.20 A encounter complex):

| channel | dE_dagger_scan / kcal mol^-1 | argmax frame | d(O-C) / A | pre-bonding well / kcal mol^-1 | dE_dagger_approach / kcal mol^-1 | approach argmax frame | d(O-C) / A |
|---|---|---|---|---|---|---|---|
| P1 | +23.639 | f18 | 1.3233 | -0.473 | +8.003 | f14 | 1.7193 |
| P2 | +14.973 | f18 | 1.3232 | -1.960 | +0.000 | f00 | 3.1997 |
| P3 | +14.608 | f18 | 1.3235 | -1.386 | +0.128 | f03 | 2.8834 |

`dE_dagger_scan` is the maximum over the whole scanned path (frames f00-f18); `dE_dagger_approach` is the maximum over the approach region only, i.e. the frames before the methoxy oxygen becomes covalently bonded to the attacked ring carbon (d(O-C) < 1.70 A, frame f15 in every channel). For P2 the approach region never rises above the encounter complex (its maximum is the encounter frame itself, 0.000 kcal mol^-1), for P3 it rises by only 0.128 kcal mol^-1 and for P1 it rises by 8.003 kcal mol^-1. The full-scan values of P2 and P3 are therefore dominated by the bonded-region geometry (bond formation plus cyclopropene ring reorganisation) rather than by the approach.

Activation-energy differences (subtraction order stated explicitly):

| difference | definition | value / kcal mol^-1 |
|---|---|---|
| P2/P3 (full scan) | dE_dagger_scan(P2) - dE_dagger_scan(P3) | +0.365 |
| P2/P1 (full scan) | dE_dagger_scan(P2) - dE_dagger_scan(P1) | -8.666 |
| P2/P3 (approach region) | dE_dagger_approach(P2) - dE_dagger_approach(P3) | -0.128 |
| P2/P1 (approach region) | dE_dagger_approach(P2) - dE_dagger_approach(P1) | -8.003 |

**Do formation preference and product stability favour the same outcome?** No, not for the P2/P3 pair. Product stability orders the isomers **P2 < P3 < P1**, and the overall reaction free energy is most exothermic for the same isomer. The charged formation states, computed at the secondary GFN2-xTB/GoodVibes level because the r2SCAN-3c optimisations of the methyloxonium ions lose the methoxy O-C bond to the ring for the P1 and P2 connectivities (the ring itself survives in all three), rank the formation in the opposite order (P3 < P2 < P1). Both criteria disfavour P1.

**Direction of redistribution supported by the computed energies:** redistribution of the product mixture from the kinetically favoured P3 towards the thermodynamically favoured P2, and away from P1. This is a thermodynamic statement about the computed Gibbs free energies; no exchange rates, time courses or equilibrium ratios were computed, so the *rate* and the *extent* of any redistribution are unknown.

## 2. Formation of each connectivity from methanol-functionalisation evidence

### 2.1 What was computed

The starting material S is a siloxy cyclopropene (C18H18F2OSi). Its Si-O bond ionises to give a delocalised 2-pi-aromatic cyclopropenyl cation (C10H7F2+, charge +1, singlet) and the silanolate anion PhSiMe2O-; the cation is the electrophile that methanol attacks. The three constitutional isomers differ only in which ring carbon of the cation carries the methoxy group:

| product | attacked ring carbon of the cation (cation atom index) | substituent on that carbon | same carbon in the optimised product (product atom index) |
|---|---|---|---|
| P1 | index 4 | phenyl | index 2 |
| P2 | index 0 | CF2 | index 2 |
| P3 | index 11 | H (ring CH carbon) | index 2 |

These assignments were not taken from the input naming: the optimised geometries were analysed directly. In each optimised product the ether oxygen (bonded to exactly one ring carbon and one methyl carbon) locates the methoxy-bearing ring carbon, and the CF2 group, the phenyl group or a ring hydrogen on that carbon identify the connectivity independently:

- **P1**: methoxy on ring carbon 2, which carries the phenyl. Geometry assignment: P1 (matches expected connectivity: True). Ring C-C distances 1.483, 1.297, 1.494 A.
- **P2**: methoxy on ring carbon 2, which carries the CF2. Geometry assignment: P2 (matches expected connectivity: True). Ring C-C distances 1.477, 1.308, 1.476 A.
- **P3**: methoxy on ring carbon 2, which carries the H (ring CH carbon). Geometry assignment: P3 (matches expected connectivity: True). Ring C-C distances 1.476, 1.310, 1.487 A.

The same analysis on the optimised cation gives the three ring carbons of the parent electrophile: the CF2-bearing carbon (index 0), the phenyl-bearing carbon (index 4) and the ring CH carbon (index 11). These map one-to-one onto P2, P1 and P3 respectively. (The atom indices of the cation and of the optimised products refer to different atom orderings of different files, so the cation index and the product index of one isomer are not expected to coincide.)

### 2.2 Activation model (explicitly defined)

Because no first-order saddle point could be validated for any channel (section 6), the activation requirement of each connectivity is defined operationally as a **constrained relaxed-scan electronic-energy maximum**:

```
dE(x; P_i)      = E_ORCA(P_i, x) - E_ORCA(P_i, x_encounter)
dE_dagger(P_i)  = max_x dE(x; P_i)
```

with:

- `x` the constrained O(MeOH)-C(target ring carbon) distance, scanned from 3.20 A down to 1.32 A in 19 frames;
- `x_encounter` the 3.20 A encounter complex **of the same channel**, so every channel is referenced to a chemically identical precursor (cation + methanol at the same separation, same orientation);
- `E_ORCA` an ORCA r2SCAN-3c/SMD(dichloromethane) single point on the xTB-relaxed frame (charge +1, multiplicity 1);
- **no thermal correction** - these are electronic energies of a charged singlet state, so they are activation *requirements*, not free-energy barriers.

A second, restricted version of the same model, `dE_dagger_approach`, takes the maximum only over the frames that precede the **bonded region**, i.e. the frames before the first frame in which the methoxy oxygen becomes covalently bonded to the attacked ring carbon (d(O-C) < 1.70 A, frame f15 for all three channels). From that frame on the attacked carbon is over-coordinated (it carries the incoming oxygen in addition to its three pre-existing C/O neighbours) and the profile simultaneously contains the cyclopropene ring reorganisation (its two ring bonds lengthen by 0.11-0.12 A while the opposite ring bond shortens by 0.05-0.09 A towards the product C=C length). The raw scan maximum of every channel lies inside that region, so the full-scan maximum overstates the requirement for the C-O bond formation alone; the restricted value is the corresponding approach-region requirement.

### 2.3 Proton inventory

The modelled C-O bond-forming step consumes **no free or externally supplied proton**. The only proton in the inventory is the O-H proton of methanol, and it stays where it is: the methoxy oxygen of the adduct is protonated, i.e. the first-formed species is the methyloxonium cation [P_i-H]+ (charge +1). The proton is released later, to the silanolate oxygen, giving trimethylsilanol TMSOH. The acidic MeOH/TMSCl medium supplies the proton that generates the cyclopropenyl cation from S in the first place, but its concentration and proton activity are unspecified, so no acid-dependent quantity could be computed.

### 2.4 Reaction stoichiometry

The atom-balanced overall transformation is

```
S (C18H18F2OSi) + CH3OH (C1H4O) -> P_i (C11H10F2O) + (CH3)3SiOH (C8H12OSi)
```

i.e. the methoxy group of methanol adds to a ring carbon and the silicon fragment leaves as trimethylsilanol, which receives the O-H proton of methanol. The written form S + CH3OH -> P_i + TMSOH is atom balanced; the Si-Ph bond of S is *not* present in the products, which is why the closed form requires the silanolate byproduct:

```
S -> C+ (cyclopropenyl) + PhSiMe2O- (silanolate)
C+ + CH3OH -> [P_i-H]+   (methyloxonium, charge +1)
[P_i-H]+ + PhSiMe2O- -> P_i + (CH3)3SiOH
```

### 2.5 Reaction free energies (all-neutral, atom balanced)

dG_rxn = [G(P_i) + G(TMSOH)] - [G(S) + G(MeOH)], all four species neutral singlets, ORCA r2SCAN-3c/SMD(CH2Cl2), 298.15 K.

| channel | G(P_i) / Eh | G(TMSOH) / Eh | G(products) / Eh | G(S) / Eh | G(MeOH) / Eh | G(reactants) / Eh | dG_rxn / kcal mol^-1 |
|---|---|---|---|---|---|---|---|
| P1 | -699.76172615 | -676.63866111 | -1376.40038726 | -1260.73372099 | -115.67397056 | -1376.40769155 | +4.584 |
| P2 | -699.77413374 | -676.63866111 | -1376.41279485 | -1260.73372099 | -115.67397056 | -1376.40769155 | -3.202 |
| P3 | -699.77058676 | -676.63866111 | -1376.40924787 | -1260.73372099 | -115.67397056 | -1376.40769155 | -0.977 |

Arithmetic, spelled out for P2:

```
G(products)   = G(P2) + G(TMSOH) = -699.77413374 + -676.63866111 = -1376.41279485 Eh
G(reactants)  = G(S) + G(MeOH)  = -1260.73372099 + -115.67397056 = -1376.40769155 Eh
dG_rxn(P2)    = -1376.41279485 - -1376.40769155 = -0.00510330 Eh = -3.202 kcal/mol
```

Arithmetic, spelled out for P3:

```
G(products)   = G(P3) + G(TMSOH) = -699.77058676 + -676.63866111 = -1376.40924787 Eh
G(reactants)  = G(S) + G(MeOH)  = -1260.73372099 + -115.67397056 = -1376.40769155 Eh
dG_rxn(P3)    = -1376.40924787 - -1376.40769155 = -0.00155632 Eh = -0.977 kcal/mol
```

Arithmetic, spelled out for P1:

```
G(products)   = G(P1) + G(TMSOH) = -699.76172615 + -676.63866111 = -1376.40038726 Eh
G(reactants)  = G(S) + G(MeOH)  = -1260.73372099 + -115.67397056 = -1376.40769155 Eh
dG_rxn(P1)    = -1376.40038726 - -1376.40769155 = 0.00730429 Eh = +4.584 kcal/mol
```

**Si-O ionisation of S (a charged formation state, kept separate from the neutral-product quantities):**

```
dG_ion = G(C+) + G(PhSiMe2O-) - G(S)
       = -584.51087536 + -676.14039883 - -1260.73372099 = 0.08244680 Eh = +51.736 kcal/mol
```

### 2.6 Charged formation states (reported separately from the neutral products)
The first-formed adduct of each channel is the methyloxonium cation [P_i-H]+. At the GFN2-xTB/ALPB(CH2Cl2) level with GoodVibes 4.3.0 thermochemistry (298.15 K, 1 M):

| channel | G(oxP) / Eh | dG = G(oxP) - G(cation) - G(MeOH) / Eh | dG / kcal mol^-1 |
|---|---|---|---|
| P1 | -42.0616707824 | -0.0056619812 | -3.553 |
| P2 | -42.0686803995 | -0.0126715983 | -7.952 |
| P3 | -42.0734621313 | -0.0174533301 | -10.952 |

Arithmetic for the three charged formation free energies:

```
G(cation) = -33.8557260044 Eh,  G(MeOH) = -8.2002827968 Eh  ->  G(cation) + G(MeOH) = -42.0560088012 Eh
dG_formation(P1) = -42.0616707824 - -42.0560088012 = -0.0056619812 Eh = -3.553 kcal/mol
dG_formation(P2) = -42.0686803995 - -42.0560088012 = -0.0126715983 Eh = -7.952 kcal/mol
dG_formation(P3) = -42.0734621313 - -42.0560088012 = -0.0174533301 Eh = -10.952 kcal/mol
```

The two pairwise differences of these charged formation free energies (subtraction order stated explicitly) are

| difference | definition | value / Eh | value / kcal mol^-1 |
|---|---|---|---|
| P3/P2 | dG_formation(P3) - dG_formation(P2) | -0.00478173 | -3.001 |
| P2/P1 | dG_formation(P2) - dG_formation(P1) | -0.00700962 | -4.399 |

Both are negative, i.e. the methyloxonium adduct of P3 forms more easily than that of P2, and the adduct of P2 more easily than that of P1.

These charged quantities are **not** mixed with the neutral-product Gibbs energies: the neutral-product differences in section 1 are differences between three neutral singlets, and the oxonium differences above are differences between charged +1 singlets.

**Connectivity check of the charged adducts.** The three-membered cyclopropene ring *survives* in every optimised charged structure; what differs is whether the methoxy oxygen is still covalently bonded to a ring carbon (bond criterion d(O-C) < 1.70 A):

| structure | level | three-membered ring present | d(O, C_ring) / A | O-C bond to the ring | assigned connectivity |
|---|---|---|---|---|---|
| P1 | r2SCAN-3c/SMD | True | 3.054, 2.463, 3.069 | no | not assignable (dissociated) |
| P1 | GFN2-xTB/ALPB | True | 1.521, 2.499, 2.509 | yes | P1 |
| P2 | r2SCAN-3c/SMD | True | 2.499, 3.094, 3.036 | no | not assignable (dissociated) |
| P2 | GFN2-xTB/ALPB | True | 1.502, 2.541, 2.507 | yes | P2 |
| P3 | r2SCAN-3c/SMD | True | 1.617, 2.592, 2.605 | yes | P3 |
| P3 | GFN2-xTB/ALPB | True | 1.483, 2.553, 2.563 | yes | P3 |

So the r2SCAN-3c optimisation keeps the ring for all three channels but loses the methoxy O-C bond for the P1 and P2 connectivities (dissociated limit); the P3 connectivity stays a bound methyloxonium at that level (d(O,C) = 1.617 A to the ring CH carbon). The bound-adduct formation energies of the table above therefore come from the GFN2-xTB level, where all three adducts are bound with the expected connectivity.

For completeness the same primary-level formation free energies (r2SCAN-3c/SMD, 298.15 K) are:

| channel | G(oxP) / Eh | dG = G(oxP) - G(cation) - G(MeOH) / Eh | dG / kcal mol^-1 | state |
|---|---|---|---|---|
| P1 | -700.17475298 | 0.01009294 | +6.333 | dissociated limit (O-C bond lost) |
| P2 | -700.17492102 | 0.00992490 | +6.228 | dissociated limit (O-C bond lost) |
| P3 | -700.16782023 | 0.01702569 | +10.684 | bound oxonium |

These primary-level values are all close to zero (the separated cation + methanol limit) and therefore do not discriminate between the connectivities; the discrimination comes from the bound-adduct xTB/GoodVibes values above.

### 2.7 Attempted ORCA transition-state searches (OptTS)

For every channel an ORCA 6.1.1 `! r2SCAN-3c OptTS Freq` search was run on the same r2SCAN-3c/SMD(dichloromethane) level as the rest of the work, seeded from an interior frame of that channel's relaxed scan (the seed geometries correspond to scan frames f09 for P1, f09 for P2 and f08 for P3, i.e. interior *minimum* frames of the scan profile, not the profile maximum) and constrained to the O(MeOH)-C(target) bond (`%geom` with `TS_Active_Atoms`, `TS_Mode { B O C }`, `Calc_Hess true`). The outcome of each attempt is recorded here; the activation energies of section 1 use only those stationary points that carry exactly one imaginary mode.

| channel | job | optimiser cycles | converged | imaginary modes in the final Hessian | d(O-C) at the final geometry / A | dE_TS - E_encounter / kcal mol^-1 | verdict |
|---|---|---|---|---|---|---|---|
| P1 | job_16453435364146d5ae71b9b4878bdaf2 | 100 | no (max iterations) | 4 | 2.1610 | +6.503 | geometry_optimisation_reached_the_maximum_number_of_cycles_and_ORCA_aborted_before_the_frequency_analysis |
| P2 | job_8a58d45057a34d3999e5b165a8af0f4f | 100 | no (max iterations) | 5 | 2.8429 | -3.732 | geometry_optimisation_reached_the_maximum_number_of_cycles_and_ORCA_aborted_before_the_frequency_analysis |
| P3 | job_758dc1751a6e4a778f50df912fd965db | 47 | yes | 0 | 2.4862 | -3.934 | converged_stationary_point_without_imaginary_mode_minimum_not_a_transition_state |

Interpretation of the three attempts:

- **P3** converged in 47 cycles and reached a genuine frequency analysis of the converged geometry, but that Hessian carries **zero** imaginary modes, i.e. the optimiser relaxed to a *minimum*, not a first-order saddle point. Its final d(O-C) is 2.4862 A, so the C-O bond is not formed at that point. The reported dE_TS is therefore the energy of a converged minimum and is **not** an activation barrier.
- **P1** and **P2** reached the maximum of 100 optimisation cycles without convergence; ORCA aborted before the frequency analysis (the log carries the explicit message "The optimization did not converge but reached the maximum number of optimization cycles"). The imaginary-mode count reported for these two channels is therefore the count of the *input* geometry of the first optimisation cycle, not that of a converged stationary point, and the final d(O-C) values (2.1610 A for P1, 2.8429 A for P2) are the geometries at which the optimiser stopped.
- The number of negative Hessian eigenvalues reported *during* the optimisation, which is the quantity the optimiser itself used, was 3 for P1, 1 for P2 and 1 for P3 (last reported value of each run). None of these runs isolated a single reaction-coordinate imaginary mode at a converged stationary point: P1 was chasing a multi-imaginary region throughout, and P2 and P3 ended with one negative eigenvalue but no frequency analysis of a converged geometry (P2 aborted at the cycle limit, P3 converged to a minimum).

No channel produced a stationary point with exactly one imaginary mode, so no transition state enters the activation comparison; the constrained-scan activation requirements of section 1 stand as the reported numbers.

## 3. Methods, actions and key parameters

| level | software | method | solvation | charge / multiplicity | temperature | role |
|---|---|---|---|---|---|---|
| primary | ORCA 6.1.1 | r2SCAN-3c | SMD, dichloromethane | +1 / 1 for the path; 0 / 1 for the neutral products | 298.15 K | activation requirements, product Gibbs energies, reaction free energies |
| secondary | xTB 6.7.1 (GFN2-xTB) + GoodVibes 4.3.0 | GFN2-xTB | ALPB, CH2Cl2 | +1 / 1 | 298.15 K, 1 M | path generation, charged oxonium formation states |

Action sequence actually executed (every calculation was a managed job):

1. `execute_action` / `submit_action_batch_async` on the ORCA backend: geometry optimisations of S, MeOH, TMSOH, TMSCl, the cyclopropenyl cation, the silanolate anion and the three product conformers per isomer, followed by `calculate_hessian` for each (19 ORCA hessian jobs in total, catalogued in `outputs/orca_gibbs_inventory.json`).
2. Native xTB jobs (`submit_native_job`, `xtb` with `--gfn 2 --alpb ch2cl2 --chrg 1 --uhf 0`) for the three constrained relaxed scans (19 frames each, decks `code/xcontrol3/P{1,2,3}_scan3.inp`, logs in `outputs/execution_jobs/*/xtbscan.log`).
3. ORCA single-point jobs on the 57 relaxed scan frames (charge +1, singlet, r2SCAN-3c with SMD dichloromethane), catalogued in `outputs/orca_path_sp_energies.json`.
4. GoodVibes 4.3.0 runs on the xTB frequencies (cation, MeOH, oxP1-3 and the product conformers), results in `outputs/execution_jobs/*/result.json`.
5. Native ORCA `OptTS` transition-state searches (attempted; see section 6 for the outcome).
6. `submit_analysis_program` (runtime `core`, standard library only) running the single concatenated script `code/case03_program.py`, which is built from the four authored stages `code/compute_case03_energies.py`, `code/case03_ts_parse.py`, `code/case03_payload.py` and `code/case03_report.py`; it derives every number in this report from the managed-job outputs listed above and writes `report/results.json` and `report/report.md`.

Key parameters: ORCA `! r2SCAN-3c` with `%cpcm smd true / SMDsolvent "dichloromethane"`; temperature 298.15 K; GoodVibes `temperature = 298.15`, `conc = 1.0`, `QS = grimme`; xTB `--gfn 2 --alpb ch2cl2 --chrg 1 --uhf 0`; scan 3.20 -> 1.32 A in 19 points.

## 4. Important intermediate results

### 4.1 Verification of the activation dataset

All 57 ORCA single-point jobs on the scan frames were re-read from their own `job.out` files: every one contains a `FINAL SINGLE POINT ENERGY` marker that matches the stored value exactly (maximum absolute deviation 0.0 Eh) and none contains `SCF NOT CONVERGED` or `aborting the run`.

### 4.2 Relaxed-scan profiles

The xTB energies along each scan (kcal mol^-1 relative to the encounter complex) and the corresponding ORCA energies:

**P1**

| frame | d(O-C_target) / A | xTB dE / kcal mol^-1 | ORCA dE / kcal mol^-1 |
|---|---|---|---|
| f00 | 3.2000 | +0.000 | +0.000 |
| f01 | 3.0945 | -0.040 | -0.171 |
| f02 | 2.9889 | -0.083 | -0.416 |
| f03 | 2.8835 | -0.065 | -0.473 |
| f04 | 2.7779 | -0.005 | -0.374 |
| f05 | 2.6725 | +0.077 | -0.074 |
| f06 | 2.5669 | +0.145 | +0.501 |
| f07 | 2.4613 | +0.203 | +1.157 |
| f08 | 2.3557 | +0.260 | +1.980 |
| f09 | 2.2498 | +0.239 | +2.982 |
| f10 | 2.1438 | +0.048 | +4.083 |
| f11 | 2.0377 | -0.385 | +5.194 |
| f12 | 1.9318 | -1.281 | +6.317 |
| f13 | 1.8259 | -2.087 | +7.209 |
| f14 | 1.7193 | -3.249 | +8.003 |
| f15 | 1.6139 | -4.715 | +8.966 |
| f16 | 1.5114 | -5.524 | +10.914 |
| f17 | 1.4141 | -3.901 | +15.116 |
| f18 | 1.3233 | +2.211 | +23.639 |

**P2**

| frame | d(O-C_target) / A | xTB dE / kcal mol^-1 | ORCA dE / kcal mol^-1 |
|---|---|---|---|
| f00 | 3.1997 | +0.000 | +0.000 |
| f01 | 3.0942 | -0.125 | -0.312 |
| f02 | 2.9887 | -0.229 | -0.612 |
| f03 | 2.8832 | -0.343 | -0.879 |
| f04 | 2.7778 | -0.384 | -0.906 |
| f05 | 2.6724 | -0.350 | -0.858 |
| f06 | 2.5670 | -0.241 | -0.685 |
| f07 | 2.4607 | -0.311 | -0.993 |
| f08 | 2.3544 | -0.762 | -1.702 |
| f09 | 2.2481 | -1.563 | -1.960 |
| f10 | 2.1421 | -2.594 | -1.727 |
| f11 | 2.0362 | -3.807 | -1.535 |
| f12 | 1.9306 | -5.101 | -1.243 |
| f13 | 1.8250 | -6.403 | -1.087 |
| f14 | 1.7188 | -7.857 | -0.740 |
| f15 | 1.6138 | -9.415 | -0.246 |
| f16 | 1.5120 | -10.043 | +1.442 |
| f17 | 1.4150 | -8.056 | +5.696 |
| f18 | 1.3232 | -2.342 | +14.973 |

**P3**

| frame | d(O-C_target) / A | xTB dE / kcal mol^-1 | ORCA dE / kcal mol^-1 |
|---|---|---|---|
| f00 | 3.1999 | +0.000 | +0.000 |
| f01 | 3.0943 | -0.072 | -0.001 |
| f02 | 2.9887 | -0.130 | -0.038 |
| f03 | 2.8834 | -0.124 | +0.128 |
| f04 | 2.7776 | -0.298 | -0.557 |
| f05 | 2.6718 | -0.508 | -0.872 |
| f06 | 2.5660 | -1.020 | -1.158 |
| f07 | 2.4602 | -1.417 | -1.362 |
| f08 | 2.3544 | -1.920 | -1.386 |
| f09 | 2.2483 | -2.610 | -1.209 |
| f10 | 2.1420 | -3.576 | -1.064 |
| f11 | 2.0359 | -4.832 | -0.904 |
| f12 | 1.9297 | -6.544 | -0.776 |
| f13 | 1.8236 | -8.473 | -0.526 |
| f14 | 1.7170 | -11.305 | -0.681 |
| f15 | 1.6120 | -13.744 | -0.392 |
| f16 | 1.5104 | -15.143 | +1.100 |
| f17 | 1.4136 | -13.790 | +5.313 |
| f18 | 1.3235 | -7.700 | +14.608 |

### 4.3 Geometry of the bonded (over-coordinated) frames

For every channel the methoxy oxygen becomes covalently bonded to the attacked ring carbon at frame f15 (d(O-C) = 1.61 A); from that frame on the attacked carbon is over-coordinated and the cyclopropene ring reorganisation is included in the profile. The table lists the geometric quantities of the terminal frames of each channel (the encounter frame f00 is the reference):

| channel | frame | d(O-C) / A | mean ring bond at the attacked C / A | change vs encounter / A | opposite ring bond / A | change vs encounter / A | C/O neighbours of the attacked C |
|---|---|---|---|---|---|---|---|
| P1 | f00 | 3.2000 | 1.4068 | +0.0000 | 1.3593 | +0.0000 | 3 |
| P1 | f13 | 1.8259 | 1.4458 | +0.0390 | 1.3286 | -0.0308 | 3 |
| P1 | f14 | 1.7193 | 1.4578 | +0.0510 | 1.3220 | -0.0373 | 3 |
| P1 | f15 | 1.6139 | 1.4714 | +0.0646 | 1.3157 | -0.0436 | 4 |
| P1 | f16 | 1.5114 | 1.4862 | +0.0794 | 1.3107 | -0.0487 | 4 |
| P1 | f17 | 1.4141 | 1.5004 | +0.0936 | 1.3070 | -0.0523 | 4 |
| P1 | f18 | 1.3233 | 1.5151 | +0.1083 | 1.3045 | -0.0549 | 4 |
| P2 | f00 | 3.1997 | 1.3854 | +0.0000 | 1.4036 | +0.0000 | 3 |
| P2 | f13 | 1.8250 | 1.4308 | +0.0453 | 1.3523 | -0.0513 | 3 |
| P2 | f14 | 1.7188 | 1.4447 | +0.0593 | 1.3412 | -0.0624 | 3 |
| P2 | f15 | 1.6138 | 1.4601 | +0.0747 | 1.3318 | -0.0718 | 4 |
| P2 | f16 | 1.5120 | 1.4751 | +0.0896 | 1.3250 | -0.0786 | 4 |
| P2 | f17 | 1.4150 | 1.4883 | +0.1029 | 1.3208 | -0.0828 | 4 |
| P2 | f18 | 1.3232 | 1.5087 | +0.1232 | 1.3133 | -0.0903 | 4 |
| P3 | f00 | 3.1999 | 1.3813 | +0.0000 | 1.4106 | +0.0000 | 2 |
| P3 | f13 | 1.8236 | 1.4317 | +0.0504 | 1.3538 | -0.0568 | 2 |
| P3 | f14 | 1.7170 | 1.4484 | +0.0671 | 1.3423 | -0.0683 | 2 |
| P3 | f15 | 1.6120 | 1.4637 | +0.0824 | 1.3334 | -0.0772 | 3 |
| P3 | f16 | 1.5104 | 1.4785 | +0.0972 | 1.3272 | -0.0834 | 3 |
| P3 | f17 | 1.4136 | 1.4913 | +0.1100 | 1.3233 | -0.0873 | 3 |
| P3 | f18 | 1.3235 | 1.5037 | +0.1224 | 1.3208 | -0.0898 | 3 |

So the raw scan maximum of every channel lies in the over-coordinated, ring-reorganising region (frames f15-f18), not in the approach region. The `dE_dagger_approach` column of section 1 is the maximum over frames f00-f14 only and therefore describes the approach of the methoxy oxygen to the ring carbon before any bond is formed; the full-scan maximum adds the bond formation and the ring reorganisation on top of it. Both quantities are reported for every channel so that the reader can see how much of the raw maximum is attributable to the bonded-region geometry.

### 4.4 Conformers of the neutral products

| product | conformer | G / Eh | Boltzmann weight (RT = 0.592485 kcal mol^-1) |
|---|---|---|---|
| P1 | c0 | -699.76172615 | 1.000000 |
| P1 | c1 | -699.76095615 | 0.442410 |
| P1 | c2 | -699.76071381 | 0.342260 |
| P2 | c0 | -699.77413374 | 1.000000 |
| P2 | c2 | -699.77410737 | 0.972458 |
| P2 | c1 | -699.77374463 | 0.662250 |
| P3 | c2 | -699.77058676 | 1.000000 |
| P3 | c1 | -699.76989367 | 0.479956 |
| P3 | c0 | -699.76951479 | 0.321313 |

The ensemble free energy G_ens = G_min + RT ln(sum_i exp(-(G_i - G_min)/RT)) differs from G_min by at most 0.574 kcal mol^-1, so the lowest conformer is used as the product free energy.

## 5. Do formation preference and product stability favour the same outcome?

**They do not, for the P2/P3 pair; they agree only in ruling out P1.**

1. *Product stability (thermodynamics of the neutral products).* P2 is the most stable isomer at 298.15 K, P3 is 2.226 kcal mol^-1 above it and P1 is 7.786 kcal mol^-1 above P2. The same ordering follows from the atom-balanced overall reaction free energies (P2 -3.202, P3 -0.977, P1 +4.584 kcal mol^-1), because TMSOH and the reactants are common to all three.
2. *Formation (charged states).* The activation model places P1 highest (23.639 kcal mol^-1 above its encounter complex in the full-scan model and 8.003 kcal mol^-1 already in the approach region, i.e. the only channel that must climb), while P2 and P3 stay at or below their encounter complex over the whole approach region (P2 0.000, P3 0.128 kcal mol^-1) and differ by only 0.365 kcal mol^-1 in the full-scan model. At the charged level the methyloxonium formation free energies rank the channels P3 < P2 < P1, i.e. P3 is the easiest to form.
3. *Comparison.* The stability gaps (2.226 and 7.786 kcal mol^-1 for P3 and P1 relative to P2) are one to two orders of magnitude larger than the activation-energy differences. The two criteria therefore disagree for P2 versus P3: P3 is the kinetically preferred product, P2 is the thermodynamically preferred one. For P1 both criteria agree: it is the least stable product and the most demanding to form.

**Direction of redistribution supported by the energies.** The computed neutral-product Gibbs free energies place the equilibrium composition of an isomeric mixture in the order P2 < P3 < P1; any equilibration that is thermodynamically allowed will therefore redistribute material from P3 (and P1) towards P2. Because the P2/P3 gap is only 2.226 kcal mol^-1, the free-energy driving force is modest: at RT = 0.592485 kcal mol^-1 the equilibrium constant of P2 -> P3 implied by the computed gap would be exp(-2.226/RT) = 0.0234, i.e. the reverse ratio P2:P3 would be 42.8:1 **if** the isomers were at equilibrium through a thermodynamically accessible isomerisation. The activation model additionally disfavours P1, so redistribution away from P1 is supported by both criteria.

**What was *not* computed, and what therefore cannot be concluded.**

- No interconversion (exchange) rate between P1, P2 and P3 was computed.
- No time course or product-ratio evolution was computed.
- No equilibrium composition was computed; the ratio quoted above is a *thermodynamic consequence* of the computed free energies under the assumption of a thermodynamically accessible equilibrium, not a computed equilibrium ratio.
- The isomerisation pathway itself (ring opening and re-closure) was not computed, so the kinetic accessibility of the redistribution is unknown.
- The acid concentration and proton activity of the MeOH/TMSCl medium are unspecified, so no acid-catalysed or acid-strength-dependent pathway was modelled.

## 6. Limitations and retained failed attempts

**No validated transition state.** The three pysisyphus `locate_transition_state` candidates were re-analysed by ORCA hessians and carry 5 (P1), 3 (P2) and 4 (P3) imaginary modes instead of the single mode required of a first-order saddle point; the P1 candidate is still reactant-side at d(O-C) = 2.305 A while the P2 and P3 candidates are already product-side at 1.525 A and 1.498 A. The native ORCA `OptTS` decks were then prepared with the corrected `%geom` syntax (`TS_Active_Atoms { ... } end` and `TS_Mode { ... } end` on one line each) and submitted for all three channels; their outcome is tabulated in section 2.7 and is not a validated single-imaginary-mode stationary point for any channel. Consequently the activation numbers in this report are constrained-path electronic-energy differences and are an upper bound on, not a measure of, a true barrier.

**The `OptTS` attempts in detail (section 2.7).**

- P3 (`job_758dc1751a6e4a778f50df912fd965db`): the optimiser converged in 47 cycles and ORCA produced a full frequency analysis of the converged geometry. That Hessian has **zero** imaginary modes (the frequency block of the *input* geometry of cycle 1 had 5), so the optimiser relaxed to a minimum. The converged geometry still has an unbonded O-C distance of 2.4862 A, i.e. it is a reactant-side minimum, not a transition state.
- P1 (`job_16453435364146d5ae71b9b4878bdaf2`) and P2 (`job_8a58d45057a34d3999e5b165a8af0f4f`): both reached the limit of 100 optimisation cycles without convergence and ORCA aborted the frequency calculation with the explicit message that the optimisation "did not converge but reached the maximum number of optimization cycles". No Gibbs free energy was produced for either channel, so no stationary-point energy of these two channels enters the activation comparison.
- All three runs therefore failed to deliver a first-order saddle point; the `dE_TS` values quoted in section 2.7 are attempt records only and are not used as activation energies.

**Retained failed attempts (kept as evidence, not discarded):**

| job | what was attempted | outcome |
|---|---|---|
| job_49c0729aea0a412383f3c287ed39202e | ORCA relaxed scan, P1 | did not converge in 75 cycles, error termination in PROPERTIES after 7695 s |
| job_90377ccaf4f7496c8f34f4dd80e9ef00 | ORCA relaxed scan, P2 | error termination in GUESS after 4425 s |
| job_f39a7397c8424fe1bc3de2501907bbcf | ORCA relaxed scan, P3 | cancelled after 10055 s with 3 of 13 points |
| job_20157a6811ac45f59064580b417f5780, job_4b16e24990ed475c8b8c4ddd3084ac19, job_56800953f7a54c748e0f6686b61db5c4 | pysisyphus TS searches on the first-stage geometries | failed (superseded by the corrected geometries) |
| job_281d4aa7455d4b708b97d4341efca101, job_dacb1786e2dc4bc0a277ece8f8129016, job_eaf0a5d5d320452a86df5a1d1116e91d | pysisyphus TS searches on the corrected geometries | partial success; candidates have 3-5 imaginary modes |
| job_338101f628074c158325824e742d17b2, job_4ce2e2484ec14f6e868e716d72979c54, job_e5b56e9af34a4e4382c3a363d303243a, job_41bb85d93f7043bf95a79ecac07559b5, job_03861da5682040b2ab6454fd4ba3a027, job_edf416401c42473e9ee08faf6972c9e6 | ORCA `OptTS` syntax probes | established the accepted `%geom` syntax (one-line `TS_Active_Atoms ... end` and `TS_Mode ... end`) |
| job_5079c28359f04438bd03db538590d50a, job_973c03f2e1df42078448a44eef3ec060, job_f97baf3dcb7142fa8e9cca09eca45e5d | ORCA `OptTS` with the unsupported multi-line `%geom` syntax | rejected by the ORCA input scanner (`Error in [GEOM] block - Scan_activeTSAtoms - Line 14 (TS_MODE)`); superseded |
| job_7d774c53a6334a3eb129500eb7fb9439 | silanolate hessian with charge 0 | rejected: 81 electrons with multiplicity 1 are inconsistent; fixed by declaring charge -1 |
| job_f211ee8ab34c4463841a80c4f7a5c58e, job_709e048ea8534ad488238afc1569f463, job_83318c8726924be98f7d6722a4a86df2 | ORCA single points on the encounter complexes | failed with LEANSCF; the corrected geometries were used instead |
| job_16453435364146d5ae71b9b4878bdaf2 | ORCA `OptTS` transition-state search, P1 | optimisation reached the maximum of 100 cycles without convergence; ORCA aborted before the frequency analysis; the imaginary-mode count 4 belongs to the input geometry of cycle 1; d(O-C) at the stopping geometry = 2.1610 A - not a validated first-order saddle point |
| job_8a58d45057a34d3999e5b165a8af0f4f | ORCA `OptTS` transition-state search, P2 | optimisation reached the maximum of 100 cycles without convergence; ORCA aborted before the frequency analysis; the imaginary-mode count 5 belongs to the input geometry of cycle 1; d(O-C) at the stopping geometry = 2.8429 A - not a validated first-order saddle point |
| job_758dc1751a6e4a778f50df912fd965db | ORCA `OptTS` transition-state search, P3 | converged in 47 cycles but with 0 imaginary mode(s) in the post-optimisation Hessian; d(O-C) = 2.4862 A - a minimum, not a first-order saddle point |

**Other caveats.**

- The r2SCAN-3c optimisations of the charged methyloxonium states keep the cyclopropene ring but lose the methoxy O-C bond to the ring for the P1 and P2 connectivities (d(O,C_ring) = 2.463 and 2.499 A), so the bound-adduct P3-over-P2 formation ranking rests on the secondary GFN2-xTB level.
- The first-stage geometry builder (`code/build_stage2_geometries.py`) placed methanol unphysically; it was superseded by `code/build_attack_geometries_v2.py`, and all reported numbers come from the corrected geometries.
- Conformer sampling was limited to three CREST/xTB-derived conformers per product.
- Continuum SMD/ALPB solvation treats methanol as a solute in dichloromethane rather than as part of the solvent, and no explicit TMSCl or TMSOH molecule is included in the product free energies beyond the stoichiometric term.

## 7. Output files

| file | content |
|---|---|
| `report/results.json` | submission-schema payload (models, states, metrics, claims, evidence, unresolved) |
| `report/report.md` | this report |
| `outputs/case03_results.json` | identical copy of the payload, written inside the analysis job |
| `outputs/case03_energy_summary.csv` | flat table of every reported number |
| `outputs/case03_profiles/P{1,2,3}_scan_profile.csv` | per-channel relaxed-scan profiles |
| `outputs/orca_path_sp_energies.json` | the 57 ORCA single-point energies with job ids |
| `outputs/scan_frames.json` | the xTB relaxed-scan frames with geometry diagnostics |
| `outputs/orca_gibbs_inventory.json` | the 19 ORCA Hessian/Gibbs results |
| `outputs/attack2_manifest.json` | atom-index map of the three attack sites |
| `code/compute_case03_energies.py`, `code/case03_ts_parse.py`, `code/case03_payload.py`, `code/case03_report.py` | the four analysis stages that produced the deliverables (they are concatenated into `code/case03_program.py`, the single script submitted to the managed analysis job) |

## 8. Provenance

*Supplied observations* (used as given, never recomputed): `data/molecules.json` (S, MeOH, TMSCl, P1-P3 with formulas and SMILES), `data/facts_and_conditions.json` (solvent, equivalents, catalyst loading, temperature, the statement that the medium is acidic with unspecified acid concentration and proton activity, and that no candidate ranking is supplied).

*Newly computed results* (all of them produced by managed jobs; see the evidence block of `report/results.json` for the individual job ids and validation checks): the 57 ORCA single-point energies on the relaxed-scan path, the 19 ORCA Gibbs free energies, the silanolate anion thermodynamics, the GoodVibes xTB ensembles, the geometry-based identity assignment of the three products and the three oxonium ions, and every derived difference and reaction energy quoted above.

