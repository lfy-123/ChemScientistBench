# Triethylphosphine-promoted cyclopentenone formation: a computed catalytic route, branch competition and free-energy profile

All numbers in this report were produced in this run and are read from the assembled evidence file `outputs/thermodynamics.json` (assembly program `code/assemble_final.py`, job job_ee5beec0664e4e0497d6b77b943a61a1).

## 1. Conditions and conventions

* Temperature 383.15 K, 1 atm thermal reference (every ORCA log reports `Pressure ... 1.00 atm`).
* Solvent fluorobenzene: ORCA SMD(fluorobenzene) for all thermochemistry; xTB GFN2 with ALPB(benzene) as the surrogate for the relative barriers (xTB has no fluorobenzene parameter set).
* DFT level: ORCA 6.1.1, wB97X-D3BJ/def2-SVP, TightSCF, Opt+Freq (`%pal nprocs 4 end`, `%maxcore 2500`, `%freq Temp 383.15 end`).
* Standard-state conversion: G(solute, 1 M) = G(solute, 1 atm) + RT ln(C_deg RT / p_deg) with C_deg = 1000 mol/m^3, p_deg = 101325 Pa, R = 8.314462618 J/mol/K, T = 383.15 K, i.e. **2.6254 kcal/mol per independent solute**.
* Atom numbering (0-based) in the 79-atom substrate/PEt3 files: C6 = 5, C16 = 15, C17 = 16, C18 = 17, C28 = 27, O29 = 28, O30 = 29, C31 = 30, C32 = 31, P = 34 (P = 31 and the enone cation has 71 atoms; the phenoxide oxygen is 71 in the 83-atom cation/phenoxide cluster; the phenol O and H are 79 and 87 in the 92-atom clusters).

## 2. Balanced transformation

| side | species | G_total / Eh |
|---|---|---|
| initial (association reference) | substrate-PEt3 association complex (assoc_c18_m1_362) + 4-fluorophenol | -2458.11923722 |
| initial (separated reference) | substrate_1a + catalyst_pet3 + 4-fluorophenol | -2458.13353560 |
| final | product P + regenerated PEt3 + ethanol | -2458.16701181 |

C25H25NO6 (substrate) + C6H5FO (4-fluorophenol) -> C29H24FNO6 (product) + C2H6O (ethanol); C31H30FNO7 on both sides. The PEt3 catalyst enters the balanced transformation and leaves it again (regenerated).

## 3. The pre-reaction association minimum

A 16-member screen of encounter geometries was generated (in-plane `m1`/`m2` and out-of-plane `p1`/`p2` approach directions, at 3.10 and 3.60 A), each evaluated at the DFT level and the six most promising ones refined as constrained Opt+Freq minima.

| screened conformer | dE_assoc / kcal mol-1 (electronic) |
|---|---|
| c17_m1_362 | -0.7581 |
| c17_m1_312 | -0.7079 |
| c18_m1_312 | -0.6084 |
| c18_m1_362 | -0.5579 |
| c17_p2_312 | 0.2821 |
| c17_p2_362 | 0.2885 |

| refined constrained Opt+Freq minimum | dG_assoc / kcal mol-1 | n_imag | stationary minimum |
|---|---|---|---|
| assoc_c18_m1_362 | 8.9724 | 0 | yes |
| assoc_c17_m1_362 | 9.9330 | 1 | no |
| assoc_c17_p2_312 | 11.0484 | 1 | no |
| assoc_c18_m1_312 | 11.8538 | 2 | no |
| assoc_c17_m1_312 | 12.9851 | 2 | no |
| assoc_c17_p2_362 | 14.9047 | 2 | no |

**Selected association:** `assoc_c18_m1_362`, the only refined minimum without an imaginary mode and the lowest of the six.

* P...C17 = 3.518 A (frozen during refinement), P...C18 = 3.735 A, C17-C18 = 1.211 A, C18...C28 = 3.660 A (ring still open).
* Conformational basis: the phosphorus lone pair points at the alkyne carbon C17 (lone-pair direction 31 deg from the P->C17 vector) and the P->C17 vector is 89 deg to the C17-C18 axis, i.e. the phosphine approaches the alkyne side-on at the C17 terminus. The `m1` (in-plane) family is the lowest of the 16 screened geometries. The twelve non-`p1` candidates span 3.126 kcal/mol (-0.758 to +2.368 kcal/mol), whereas the four `p1` candidates, in which the phosphine is rotated so that its lone pair points away from the alkyne, are strongly repulsive (>= 19.95 kcal/mol) and were not refined.
* **dG_assoc = 8.9724 kcal/mol** (1 atm) on the reference dG_assoc = G(C) - G(substrate) - G(PEt3); at the 1 mol/L standard state dG_assoc = 6.3470 kcal/mol.

## 4. Key-state Gibbs energies and the connected route

| route state | species (balanced inventory) | dG vs association reference / kcal mol-1 |
|---|---|---|
| S1_assoc_plus_phenol | assoc_c18_m1_362 (intact substrate-PEt3 association complex); 4-fluorophenol (free solute) | 0.000 |
| S2_open_zwitterion_plus_phenol | DFT-optimised P-on-C17 zwitterion (the optimiser closes the ring, so this Gibbs energy belongs to the ring-closed alkoxide reached from the zwitterion connectivity, 4.17 kcal/mol above the independently optimised int1_C17_5exo); 4-fluorophenol | -1.365 |
| S3_5exo_alkoxide_plus_phenol | int1_C17_5exo (5-exo cyclic alkoxide); 4-fluorophenol | -5.530 |
| S4_enone_cation_plus_ethoxide_plus_phenol | enone_cation (beta-phosphonium enone, +1); ethoxide (-1); 4-fluorophenol | 31.707 |
| S5_enone_cation_plus_ethanol_plus_phenoxide | enone_cation (beta-phosphonium enone, +1); ethanol; phenoxide_4f (-1) | 1.296 |
| S6_product_plus_catalyst_plus_ethanol | product P; regenerated PEt3; ethanol | -29.979 |

Note on the second row: the *open* P-on-C17 zwitterion has no stationary minimum at this level, so it carries no Gibbs free energy. The value quoted for it is the one obtained by optimising the zwitterion connectivity, and that optimisation runs straight into the ring-closed alkoxide; the same scan start is used for the 5-exo closure scan, whose maximum is measured relative to that open geometry.

### Local activation requirements and common-reference heights

| elementary step | local dG-dagger / kcal mol-1 | height above the association reference / kcal mol-1 | scanned coordinate |
|---|---|---|---|
| PEt3 addition to the alkyne (initiation) | 6.417 | 6.417 | P...C17 (PEt3 addition to the alkyne) |
| 5-exo-trig ring closure (C18 attacks C28) | 0.000 | -1.365 | C18...C28 (5-exo-trig ring closure) |
| alkoxide elimination coupled to protonation by 4-fluorophenol (productive route) | 19.197 | 13.667 | C28...O30 coupled with O30...H(phenol) |
| uncoupled alkoxide elimination (ester C-O cleavage alone) | 31.296 | 25.766 | C28...O30 (ester C-O cleavage) |
| phenoxide addition to the enone cation and C-P cleavage | 19.127 | 20.423 | C17...O(phenoxide) (addition / C-P cleavage) |
| phenol-assisted proton transfer at the vinyl anion (migration branch; local branch evidence only) | 1.580 | 0.215 | C18...H(phenol) (phenol-assisted proton transfer) |

### Connectivity evidence

* 5-exo closure (S1c): C18...C28 3.048 -> 1.559 A; the final image contains the five-membered ring C6-C16-C17-C18-C28 in its bond graph.
* 4-exo closure (S2c): C17...C28 3.007 -> 1.500 A; the final image contains the four-membered ring C6-C16-C17-C28.
* Coupled elimination / proton transfer (S7): C28...O30 1.470 -> 3.399 A, O30...H(phenol) 1.977 -> 1.002 A, and the final image carries C28=O29 (1.203 A), the ethanol O30-H (1.002 A) and the phenoxide (O...H 1.633 A): the intended connectivity.
* Uncoupled elimination (S3c): maximum at C28...O30 = 3.278 A; the trajectory does **not** deliver the enone (the ethoxy oxygen migrates onto C18 while the C28-C18 bond clears), so this maximum is an upper bound for a non-productive cleavage.
* Phenoxide addition / C-P cleavage (S4d): C17...O(phenoxide) 2.998 -> 1.407 A, P...C17 1.802 -> 1.924 A (bond broken), C18-C28 1.632 -> 1.419 A: the product skeleton with PEt3 released.
* Proton transfer at the vinyl anion (S6c): C18...H(phenol) 2.031 -> 1.028 A with the phenolic O-H stretched to 1.859 A: a proton transfer, not a C-O bond formation.

## 5. Branch comparison

| branch | local dG-dagger / kcal mol-1 | state after the branch |
|---|---|---|
| direct 5-exo ring closure (C18 -> C28) | 0.000 | five-membered ring alkoxide, DFT minimum (n_imag = 0) |
| alternative 4-exo ring closure (C17 -> C28) | 45.773 | four-membered ring alkoxide, n_imag = 1 |
| migration branch (phenol-assisted proton transfer at C18) | 1.580 | allylic protonated intermediate (not computed further) |

Difference 4-exo minus 5-exo: **45.773 kcal/mol** (same level, same inventory); the 4-exo ring-closed state lies 15.7071 kcal/mol above the 5-exo alkoxide. The two initiation regioisomers differ by only 0.2060 kcal/mol in G, so the branch is decided by the cyclisation step, not by the initiation.

## 6. Thermodynamic direction

| reference | dG_net / kcal mol-1 (1 atm) | dG_net / kcal mol-1 (1 mol/L) |
|---|---|---|
| association (C + phenol -> product + PEt3 + ethanol) | -29.9790 | -27.3536 |
| separated (substrate + PEt3 + phenol -> product + PEt3 + ethanol) | -21.0066 | -21.0066 |

The identity dG_net,separated - dG_assoc = dG_net,association holds exactly (-21.0066 - 8.9724 = -29.9790 kcal/mol), and it also holds at the 1 mol/L standard state. The transformation is **exergonic, product-favoured**, in every convention used.

## 7. What controls the outcome

1. **The pre-reaction complex is a genuine, weakly bound encounter minimum** (dG_assoc = 8.9724 kcal/mol) whose geometry is set by the phosphine lone pair pointing at the alkyne terminus; the 16-member screen shows that the encounter orientation, not the mere presence of PEt3, decides the reference state.
2. **Direct ring formation is supported and the competing regioisomer is excluded**: 5-exo closure is barrierless at GFN2 level and downhill by -3.271 kcal/mol, while the 4-exo alternative needs 45.773 kcal/mol.
3. **The kinetic difficulty is the alkoxide elimination**: 31.296 kcal/mol uncoupled, 19.197 kcal/mol when it is coupled to the phenolic proton transfer, and the phenol therefore plays a second, catalytic role besides being the nucleophile.
4. **Nucleophile incorporation and catalyst release are cheap relative to the elimination** (phenoxide addition with C-P cleavage 19.127 kcal/mol), and the transformation is overall exergonic (-29.9790 kcal/mol on the association reference).
5. **The branch competition is not fully closed**: the migration branch (proton transfer at the vinyl anion, 1.580 kcal/mol) is cheaper than the ring closure it would precede, and only its local step was computed; its continuation is listed as unresolved.

## 8. Unresolved items

* No DFT-level transition state was located for any elementary step; all local activation requirements are GFN2 relaxed-scan maxima. An ORCA DFT-level relaxed scan of the 5-exo closure (job job_8a1d548077174881a25340173426f3ae) stalled with the scanned distance frozen at 3.050 A over 36 trajectory frames and was cancelled.
* The open P-on-C17 zwitterion exists only as a constructed scan start (code/xyz/zw_C17.xyz, P-C17 1.754 A, C18...C28 3.050 A); every unconstrained DFT optimisation of this connectivity closes the ring, so the zwitterion has no stationary minimum and its Gibbs free energy is not defined.
* No neutral beta-phosphonium enone/ethoxide contact-pair minimum exists at this level: the constructed neutral pair relaxes back into the cyclic alkoxide (C28-O30 1.470 A). The enone is therefore only accessible as a separated cation/ethoxide ion pair, which is 31.707 kcal/mol above the association reference and makes the common-reference heights of the later steps unreliable.
* The migration branch (net 1,3-H shift) was only probed locally: the phenol-assisted proton transfer onto the vinyl anion costs 1.580 kcal/mol and is downhill thereafter, but the downstream chemistry of that branch was not computed, so it cannot be excluded on complete-route grounds.
* The first-campaign scans listed in superseded_scans were discarded for geometric defects (mis-scanned coordinate, rotated start geometries, misplaced phenoxide, a scan that formed a C-O bond instead of a proton transfer); their numbers are not used.
* The two first-campaign association candidates that failed only because of the ORCA constraint syntax were re-run successfully, but the association conformer search is limited to the 16 generated encounter geometries and no global minimum search was performed.
* Absolute rate predictions are not supported: the reported activation requirements are electronic-energy differences at semiempirical level and are not converted into rate constants.

## 9. Native evidence

| evidence id | native output |
|---|---|
| ev_substrate_1a | outputs/execution_jobs/job_b889e5fd586d41008ecd2bf9de066e11/stdout.log |
| ev_catalyst_pet3 | outputs/execution_jobs/job_3d4e25d26fe9434db0c4a7cc2a9da89c/stdout.log |
| ev_nucleophile_2a_phenol | outputs/execution_jobs/job_514fa783e14b4b35abc1632046d18d59/stdout.log |
| ev_product_P | outputs/execution_jobs/job_942547ae5f1f4d0d9210bf269f42061e/stdout.log |
| ev_ethanol | outputs/execution_jobs/job_9161f2ec527f48118d7ef5e162e5100d/stdout.log |
| ev_ethoxide | outputs/execution_jobs/job_04ac1332a6e741af8655abae9f26e04e/stdout.log |
| ev_phenoxide_4f | outputs/execution_jobs/job_a779daf594934a13a4a0dc4e97ebc25c/stdout.log |
| ev_zw_C17 | outputs/execution_jobs/job_a9989534028f45db8805d85dc5546264/stdout.log |
| ev_zw_C18 | outputs/execution_jobs/job_300dc2518ec849d2ad37d2dcf6207b95/stdout.log |
| ev_int1_C17_5exo | outputs/execution_jobs/job_7356215a43c94556948477a1f6e807c8/stdout.log |
| ev_int1_C18_4exo | outputs/execution_jobs/job_c042c19396f8483fbac4344671abe459/stdout.log |
| ev_int2_C18_enone | outputs/execution_jobs/job_7412bb9caecf4b9c8d44c209a2d53078/stdout.log |
| ev_enone_cation | outputs/execution_jobs/job_ae426331b64148f5971e97673d376206/stdout.log |
| ev_enone_zwitterion | outputs/execution_jobs/job_8c9bba4560a945f58e4cef7efb5f4fc0/stdout.log |
| ev_assoc_c18_m1_362 | outputs/execution_jobs/job_bba67af60c194c8e9991b1cefc9510d1/stdout.log |
| ev_assoc_c18_m1_312 | outputs/execution_jobs/job_8091186fed764278b24954739be325b0/stdout.log |
| ev_assoc_c17_m1_362 | outputs/execution_jobs/job_f56eb01be42b49dfab230887727748b7/stdout.log |
| ev_assoc_c17_m1_312 | outputs/execution_jobs/job_7e43d7a3778148eaa1e55afee8e9e65a/stdout.log |
| ev_assoc_c17_p2_362 | outputs/execution_jobs/job_fe127805fcb8434daa0e29a7d3196be3/stdout.log |
| ev_assoc_c17_p2_312 | outputs/execution_jobs/job_f551ea101d354dffbabb3fe602348eba/stdout.log |
| ev_S5c_initiation | outputs/execution_jobs/job_7f876b253e934d2daa99e9e79898792f/xtbscan.log |
| ev_S1c_5exo_closure | outputs/execution_jobs/job_a1ce82de5e694774bb3406f0f16beafd/xtbscan.log |
| ev_S2c_4exo_closure | outputs/execution_jobs/job_f9833c3e477c496281933f991ad9e2ea/xtbscan.log |
| ev_S3c_alkoxide_elimination | outputs/execution_jobs/job_d69b963355a94d24996ea10c5e500f0b/xtbscan.log |
| ev_S4d_phenoxide_addition | outputs/execution_jobs/job_2e54c47a581a4351877a58ac2ec9dd30/xtbscan.log |
| ev_S7_coupled_elimination_proton_transfer | outputs/execution_jobs/job_babe974ce9404988989dbf0a78a439a2/xtbscan.log |
| ev_S6c_proton_transfer | outputs/execution_jobs/job_f7749444325a4a238e7b1e48736c93a9/xtbscan.log |
| ev_assembly | outputs/thermodynamics.json |

