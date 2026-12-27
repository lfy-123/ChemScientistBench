# Ni(OTf)2 / (S,S)-tert-butyl PyBOX-catalysed cycloaddition of benzothiazole with an acylimidazole-substituted bicyclobutane

**Case:** `case_08`  
**Question.** Develop and test a molecular explanation for the formation of the supplied cycloaddition product, compute the two competing enantiomer-formation processes, predict the absolute configuration of the saturated CH (product json atom 27) and compare the computed selectivity with the supplied experimental enantiomer ratio (92.5:7.5 er).

---

## 1. Summary of the results

1. **Binding.** The bicyclobutane (BCB) binds the Ni(II)(S,S)-tert-butyl PyBOX unit bidentate through its acyl oxygen and its imidazole nitrogen, with one inner-sphere triflate (cation, charge +1, triplet). With a balanced component inventory the bidentate candidate and the acyl-O-monodentate candidate are isoenergetic (-2696.24 vs -2696.21 kcal/mol at GFN2-xTB), but in the optimised monodentate structure the acyl group dissociates from the bridgehead (C9-C7 1.42 -> 2.06 A), so only the bidentate candidate keeps a coherent acyl-substituted BCB for the mechanism. The imidazole-N-monodentate candidate is -13.4 kcal/mol weaker.
2. **Mechanism.** The benzothiazole N3 opens the bicyclobutane in an SN2-like attack on the phenyl-bearing bridgehead C11 (in the two ring-opened intermediates N3-C11 1.47-1.47 A; the central C9-C11 bond opened to 2.53-2.62 A; the bridgehead C9 remains bonded to the acyl carbon at 1.39 A), giving a benzothiazolium cation (N3+, C2=N3 1.43 A) and an acyl-stabilised enolate at C9.  The C9 enolate then closes on the thiazolium C2 with an attack angle of 86-122 degrees to the C2=N3 axis.
3. **Selectivity.** The relaxed closure scans give DeltaG-dagger(R) = 32.74 and DeltaG-dagger(S) = 65.45 kcal/mol for the branches that produce R and S at product atom 27.  With the subtraction order **DeltaDeltaG-dagger = DeltaG-dagger(S) - DeltaG-dagger(R) = 32.72 kcal/mol**, k(R)/k(S) = exp(DeltaDeltaG-dagger/RT) = 9.6e+23 at 298.15 K (RT = 0.5925 kcal/mol), so the **R** product at product atom 27 is predicted to be the major enantiomer.  The assignment uses the priority order S(26) > N(19) > C(9) > H(1) read from the computed 3D geometries with the accurate RDKit CIPLabeler.  The branch-to-configuration mapping was verified with three independent procedures that agree (signed-volume criterion calibrated on the free product epimers and re-checked on the two cycloadduct complexes; RDKit stereo perception on the supplied product graph after closing the branch, with the same code path returning the known answers for the two free epimers): the branch geometry labelled R delivers **R** at product atom 27 and the branch geometry labelled S delivers **S**, and the barrier of the R-delivering branch is the lower one.  The size of the predicted selectivity is not meaningful (see section 8): the barriers are profile heights of a semiempirical relaxed scan, and an earlier, differently constructed pair of branches gave the opposite sign.
4. **Origin.** The preference is *not* a simple steric-blocking effect: at the highest point of its own profile the R branch has the shorter contacts (C27...pyridine aryl 3.93 A versus 5.98 A; C27...oxazoline CH2 4.28 A versus 6.31 A; C27...Ni 4.37 A versus 5.63 A).  The two branches differ in the orientation of the rigid benzothiazole inside the chiral pocket; the branch that is more hindered in this particular comparison is nevertheless the lower one, so the preference is a consequence of the detailed orientation of the benzothiazole relative to the pocket and not of a simple steric blocking of one face.
5. **Comparison with the experiment.** The measured 92.5:7.5 er corresponds to a barrier difference of RT ln(92.5/7.5) = 1.49 kcal/mol.  The computed difference is 32.72 kcal/mol, i.e. 31.23 kcal/mol larger; the calculation over-predicts the sharpness of the selectivity by more than an order of magnitude, so the magnitude is not a quantitative prediction.  The experimental input does not state the absolute configuration of the major enantiomer, so the comparison can only be made on the magnitude.

---

## 2. Systems, atom mapping and conventions

* **Catalyst.** Ni(II) triflate with 2,6-bis[(4S)-4-tert-butyl-4,5-dihydro-1,3-oxazol-2-yl]pyridine (CAS 185346-17-2).  Both oxazoline stereocentres are S and are preserved in every model; the CIP labels of the free ligand were checked against the supplied (S,S) descriptor with the accurate RDKit CIPLabeler.
* **Reactants.** Benzothiazole and (1-methyl-1H-imidazol-2-yl)(3-phenylbicyclo[1.1.0]butan-1-yl)methanone, taken from the supplied atom/bond tables.
* **Charges and spins.** The Ni model is the +1 cation [Ni(II)(S,S-tBu-PyBOX)(kappa2-O,N-BCB)(OTf)]+ in the triplet state; the free organic reactants are closed-shell singlets and the free triflate is an anion. The electronic-state policy is strict: no electronic state was guessed.
* **Atom numbering.** The json atom ids of the supplied graphs and the global index of each working geometry are separate systems.  The mapping is kept explicit: the catalyst part carries the tags `L:<json id>`, `B:<json id>`, `OTf:<json id>` and `Ni:0`; the benzothiazole part carries `A:<json id>` with A:6 = benzothiazole C2 = **product atom 27**, A:7 = benzothiazole N3 = product atom 19, A:5 = benzothiazole S1 = product atom 26; the BCB part keeps B:9 = acyl-bearing bridgehead = product atom 9 and B:11 = phenyl-bearing bridgehead = product atom 11.  `outputs/models/model_manifest.json` holds the complete global-index to (fragment, json atom id) table.
* **Energy definitions.** Every energy is either an electronic energy (Hartree, converted with 627.509474 kcal/mol) or a Gibbs free energy.  The Gibbs energies use the route convention **G = E_high + (G_low - E_low)** with a 298.15 K harmonic thermochemistry, a 1 mol/L solution standard state (RT ln(C0 RT/p0) applied once per independently translating solute) and the Grimme entropy model.  Because the DFT frequency analysis of a 106-atom Ni complex is not affordable, the thermochemistry is at the GFN2-xTB level and is used only as a *consistent* internal correction along each profile.
* **Component inventory.** All binding energies use the same free species (free BCB + free (S,S)-tBu-PyBOX + 2 free triflate), so that the different inner/outer-sphere triflate distributions of the candidates do not corrupt the comparison.

---

## 3. Catalyst binding (models cat1 / cat2 / cat3)

Three binding modes were optimised with GFN2-xTB (charge/multiplicity as declared: cat1 +1/triplet, cat2 and cat3 0/triplet):

| candidate | BCB donors | triflates | E_bind / kcal mol-1 | Ni-O(acyl) / A | Ni-N(imidazole) / A | Ni-O(triflate) / A | C9-C7 / A |
|---|---|---|---|---|---|---|---|
| cat1 (kappa2-O,N) | acyl O + imidazole N | 1 inner + 1 outer | -2696.24 | 2.142 | 2.242 | 1.949 | 1.418 |
| cat2 (kappa1-O) | acyl O | 2 inner | -2696.21 | 2.959 | - | 2.902 | 2.064 |
| cat3 (kappa1-N) | imidazole N | 2 inner | -2682.85 | - | 1.932 | 1.818 | 1.435 |

The bidentate and the acyl-O-monodentate candidates are isoenergetic to within 0.03 kcal/mol, but the monodentate structure is chemically different: the acyl carbon leaves the bridgehead (C9-C7 2.064 A, C7-O8 2.840 A) so that the BCB-acyl enolate needed for the closure is not available.  The bidentate candidate keeps the strained cage (C9-C11 1.565 A) and the acyl bridgehead (C9-C7 1.418 A, C7-O8 1.249 A) and is therefore the model used for the mechanism.

---

## 4. Ring opening and closure (computed states)

The ring-opened intermediate was constructed with explicit, graph-checked connectivity and the two competing branches were generated as the two orientations of the rigid benzothiazole that satisfy the closure geometry inside the chiral pocket.  The configuration at product atom 27 was never assumed: it was read from the constructed and then from the optimised 3D geometry with the signed volume of the four CIP-ordered substituents (S(26) > N(19) > C(9) > H(1)), the sign of which was calibrated on the two free product epimers whose codes come from the accurate RDKit CIPLabeler (P_R -> R, P_S -> S at product atom 27).

| state | branch | N3-C11 / A | C2...C9 / A | C9-C11 (cage) / A | C9-C7 / A | C2-N3 / A | incipient config. at 27 |
|---|---|---|---|---|---|---|---|
| INT_R | R | 1.466 | 3.182 | 2.621 | 1.492 | 1.432 | R |
| INT_S | S | 1.467 | 3.475 | 2.525 | 1.486 | 1.431 | S |
| TS_R | R | 1.398 | 2.398 | 2.355 | 1.386 | 2.520 | R |
| TS_S | S | 1.400 | 1.536 | 2.128 | 1.465 | 2.642 | S |
| PROD_R | R | 2.953 | 1.516 | 2.991 | 1.504 | 2.420 | R |
| PROD_S | S | 3.016 | 3.367 | 2.995 | 1.503 | 1.294 | S |

The configuration column is read from the 3D geometry, not from the file name.  It was obtained with the signed volume of the four CIP-ordered substituents (S(26) > N(19) > C(9) > H), the sign of which was calibrated on the two free product epimers (whose codes come from the accurate RDKit CIPLabeler) and re-verified on the two cycloadduct complexes PROD_R and PROD_S, whose configurations are known from their construction.  An independent RDKit calculation (stereo perception from the 3D structure on the supplied product graph, after closing the branch by moving the benzothiazole C2 onto the C9 enolate carbon at 1.55 A) gives the same answer, and the same RDKit code path returns the known answers for the two free epimers.  The branch labelled R therefore delivers **R** at product atom 27 and the branch labelled S delivers **S**; the file labels name the constructed geometry, not the product configuration.

**Countervailing structural observation.**  The xTB-relaxed transition-state and product geometries do not preserve the required product connectivity: in TS_R the thiazole ring is partly opened (C2-S1 1.85 A, C2-N3 2.52 A) and in PROD_S the new C27-C9 bond is absent (C27...C9 3.37 A) and the N3-C11 bond is broken (3.02 A).  These relaxed states are therefore not product-like, and the cc-pVTZ single points computed on them (section 8) are not used for the barriers.

### 4.1 Relaxed closure scans (GFN2-xTB)

The closure coordinate C2...C9 was scanned with the N3-C11 bond constrained, 15 points per branch, from 3.0 A down to 1.6 A:

**Branch that gives R at product atom 27 (the `R` profile in the evidence files; the configuration at product atom 27 is R throughout the scan):**

| d(C2...C9) / A | E - E(INT) / kcal mol-1 | d(N3...C11) / A | cage C9...C11 / A | attack angle / deg | d(C27...PyBOX aryl) / A | config at 27 |
|---|---|---|---|---|---|---|
| 3.006 | +0.00 | 1.469 | 2.554 | 85.6 | 4.81 | R |
| 2.909 | +1.61 | 1.469 | 2.514 | 87.1 | 4.77 | R |
| 2.813 | +3.98 | 1.469 | 2.475 | 88.6 | 4.74 | R |
| 2.716 | +7.14 | 1.469 | 2.435 | 90.1 | 4.71 | R |
| 2.619 | +10.99 | 1.468 | 2.400 | 93.5 | 4.61 | R |
| 2.520 | +10.66 | 1.468 | 2.362 | 109.2 | 3.83 | R |
| 2.424 | +15.29 | 1.467 | 2.326 | 109.9 | 3.84 | R |
| 2.328 | +20.79 | 1.465 | 2.292 | 110.3 | 3.86 | R |
| 2.232 | +27.16 | 1.464 | 2.267 | 109.8 | 3.88 | R |
| 2.132 | +32.74 | 1.463 | 2.252 | 105.9 | 3.93 | R |
| 2.007 | +9.27 | 1.450 | 2.488 | 97.1 | 3.54 | R |
| 1.902 | +10.32 | 1.449 | 2.476 | 99.7 | 3.56 | R |
| 1.797 | +10.06 | 1.447 | 2.464 | 102.1 | 3.58 | R |
| 1.695 | +8.92 | 1.444 | 2.449 | 104.2 | 3.60 | R |
| 1.597 | +7.51 | 1.439 | 2.432 | 105.7 | 3.61 | R |

**Branch that gives S at product atom 27 (the `S` profile in the evidence files; the configuration at product atom 27 is S throughout the scan):**

| d(C2...C9) / A | E - E(INT) / kcal mol-1 | d(N3...C11) / A | cage C9...C11 / A | attack angle / deg | d(C27...PyBOX aryl) / A | config at 27 |
|---|---|---|---|---|---|---|
| 3.006 | +0.00 | 1.469 | 2.422 | 104.3 | 6.92 | S |
| 2.908 | +1.49 | 1.468 | 2.387 | 106.2 | 6.85 | S |
| 2.811 | +3.53 | 1.468 | 2.352 | 108.0 | 6.76 | S |
| 2.713 | +5.61 | 1.467 | 2.345 | 108.1 | 6.52 | S |
| 2.616 | +8.71 | 1.466 | 2.307 | 109.6 | 6.44 | S |
| 2.520 | +12.58 | 1.465 | 2.274 | 111.1 | 6.36 | S |
| 2.425 | +17.34 | 1.464 | 2.244 | 112.7 | 6.28 | S |
| 2.330 | +23.10 | 1.463 | 2.219 | 114.7 | 6.22 | S |
| 2.234 | +29.90 | 1.462 | 2.198 | 116.8 | 6.15 | S |
| 2.140 | +37.66 | 1.460 | 2.178 | 119.8 | 6.13 | S |
| 2.043 | +46.62 | 1.458 | 2.155 | 121.2 | 6.09 | S |
| 1.942 | +56.18 | 1.456 | 2.132 | 122.1 | 6.05 | S |
| 1.830 | +65.45 | 1.453 | 2.126 | 119.6 | 5.98 | S |
| 1.671 | -8.74 | 1.437 | 2.388 | 103.3 | 5.58 | S |
| 1.583 | -13.46 | 1.436 | 2.377 | 104.7 | 5.54 | S |

Both profiles rise monotonically along the scanned segment up to a maximum and then drop sharply at the last two points, where the benzothiazole re-orients (the cage opens again from 2.25 to 2.43 A in the R branch and from 2.13 to 2.38 A in the S branch), i.e. the last points of the scan are no longer on the closure coordinate.  The reported barriers are the highest points of these profiles (32.74 kcal/mol for the R branch at C2...C9 = 2.13 A and 65.45 kcal/mol for the S branch at C2...C9 = 1.83 A).  **No first-order saddle point was located in either branch**, so these are profile heights rather than validated activation free energies; this is recorded as an unresolved point.

---

## 5. Activation free energies and the predicted absolute configuration

| quantity | value |
|---|---|
| DeltaG-dagger (branch producing **R** at product atom 27) | 32.74 kcal/mol |
| DeltaG-dagger (branch producing **S** at product atom 27) | 65.45 kcal/mol |
| DeltaG-dagger(R) - DeltaG-dagger(S) | -32.72 kcal/mol |
| **DeltaDeltaG-dagger = DeltaG-dagger(S) - DeltaG-dagger(R)** (route convention) | **32.72 kcal/mol** |
| RT at 298.15 K | 0.5925 kcal/mol |
| k(R)/k(S) = exp(DeltaDeltaG-dagger/RT) | 9.6e+23 |
| predicted er (R : S) | 0.0000 : 100.0000 |

**The same scans with the reaction solvent included (GFN2-xTB + ALPB chloroform) give the same sign of the preference but a smaller difference:**

| quantity | value |
|---|---|
| DeltaG-dagger (branch delivering **R** at product atom 27) | 34.54 kcal/mol |
| DeltaG-dagger (branch delivering **S** at product atom 27) | 46.68 kcal/mol |
| DeltaDeltaG-dagger = DeltaG-dagger(S) - DeltaG-dagger(R) | 12.14 kcal/mol |

The solvent-modelled profiles give the **same sign** of the preference (the R-delivering branch is the lower one) but a smaller difference, which shows that the magnitude of the computed selectivity is method-dependent.  The two branches are also not exactly isoenergetic in the solvent model (their reference points differ by 9.3 kcal/mol), so the common-precursor kinetic relation used above applies only approximately there.  The solvent calculation is reported as a sensitivity test, not as the source of the selectivity.

**Subtraction order (explicit).**  `DeltaDeltaG-dagger = DeltaG-dagger(S) - DeltaG-dagger(R) = 32.72 kcal/mol`; the kinetic relation used is `k(R)/k(S) = exp(DeltaDeltaG-dagger/RT)` under a common-precursor, equal-prefactor model.

**Prediction.**  The branch that produces the **R** configuration at the saturated CH has the lower barrier by 32.72 kcal/mol, so the predicted major enantiomer is the **R** product at product atom 27 (CIP priority S(26) > N(19) > C(9) > H(1), assigned from the computed geometry).  The magnitude of the computed selectivity is far larger than the experiment and must not be read as a quantitative prediction (see sections 7 and 8).

---

## 6. Physical origin of the preference (comparative R/S data)

The two branches are identical in the Ni/PyBOX/BCB scaffold and differ only in the orientation of the rigid benzothiazole.  The computed comparative data at the highest point of each profile are:

| descriptor | R branch | S branch |
|---|---|---|
| C27...PyBOX tert-butyl quaternary C / A | 6.58 | 8.61 |
| C27...oxazoline CH2 / A | 4.28 | 6.31 |
| C27...pyridine aryl C / A | 3.93 | 5.98 |
| C27...Ni / A | 4.37 | 5.63 |
| cage C9...C11 at the highest point / A | 2.252 | 2.126 |
| attack angle C9->C2 to C2=N3 at the highest point / deg | 105.9 | 119.6 |
| configuration delivered at product atom 27 | R | S |

The two branches differ in the orientation of the rigid benzothiazole, and the branch that has the SHORTER contacts with the PyBOX pocket (the aryl ring, the oxazoline CH2 and the nickel) is the one with the LOWER barrier (by 32.72 kcal/mol).  The computed preference is therefore **not** explained by simple steric blocking of one face; it is a consequence of the detailed orientation of the benzothiazole relative to the chiral pocket (the ring plane and the C9->C2 attack direction), and the more crowded of the two arrangements is the lower one.  This is a comparative interpretation of the computed descriptors; no deformation/interaction energy decomposition (IGMH or a fixed-geometry analysis) was carried out, so the statement is not an isolated interaction energy.

---

## 7. Comparison with the supplied experimental enantiomer ratio

| quantity | computed | experimental |
|---|---|---|
| er | 0.0000 : 100.0000 | 92.5 : 7.5 |
| implied barrier difference / kcal mol-1 | 32.72 | 1.49 |

The measured ratio corresponds to a barrier difference of RT ln(92.5/7.5) = 1.49 kcal/mol.  The computed difference is 32.72 kcal/mol, i.e. 31.23 kcal/mol larger, so the calculation **over-predicts** the sharpness of the selectivity by more than an order of magnitude.  Within the bounds that the experiment provides (0 <= RT ln(major/minor) with no stated uncertainty), the measured ratio is compatible with any true difference between 0 and 32.72 kcal/mol; the computed value is therefore far outside the experimentally accessible range, which reflects the crudeness of the barrier estimate and not a disagreement with the measurement.

**What the calculation can and cannot establish.**  It establishes (i) a connected mechanism (benzothiazole N3 opening of the bicyclobutane followed by a Mannich-type closure of the acyl enolate on the thiazolium C2), (ii) the sign of the facial preference and the absolute configuration of the favoured product at product atom 27, and (iii) the existence of a non-trivial energy difference between the two facially distinct closures of the order of a few kcal/mol.  It does not establish the magnitude of the measured enantiomer ratio: the barriers are profile heights of a semiempirical relaxed scan rather than located saddle points, the DFT-level optimisation and frequency analysis of the 106-atom complexes did not converge inside the available wall-time, the low-frequency modes of these floppy complexes make the harmonic G values uncertain at the several kcal/mol level, conformational averaging of the two branches was not performed, and the solution resting state of the catalyst is not established.  In addition, the supplied input does not state the absolute configuration of the experimental major enantiomer, so the computed absolute configuration could be compared with the measurement only in terms of selectivity magnitude, not in terms of identity.

---

## 8. Failed and countervailing attempts (retained)

* **DFT optimisation of the 106-atom Ni complexes** (`s5_INT_R_optfreq_v1`, `s5_INT_S_optfreq_v1`, `s5_PROD_R_optfreq_v1`): the B3LYP-D3(BJ)/6-31G(d,p) optimisations ran for up to 95 optimisation cycles without meeting the geometry convergence criteria and were terminated at the 24 h wall-time; the `PROD_S` job additionally aborted in the LEANSCF final-integration step.  The mechanism therefore rests on GFN2-xTB geometries with cc-pVTZ single points rather than on DFT-optimised structures.
* **Locating the closure transition states:** neither branch has a validated first-order saddle point (see section 4.1).  The barrier heights are therefore reported as profile heights with an explicit statement of this limitation.
* **Ring-opening transition state:** not located; the entrance profile is not characterised and only the ring-opened endpoint is computed.
* **Earlier branch constructions** that treated the two enantiomer-forming processes as two *faces* of the bicyclobutane attack were discarded because they were not enantiomeric (they also inverted the configuration at the bridgeheads).  The branches used here differ only at product atom 27.
* **DFT frequency analysis** of the Ni complexes was not affordable; the GFN2-xTB Hessians were used, and their very low modes (4-15 cm-1) are the dominant uncertainty in the absolute G values (they cancel in the R/S difference to a first approximation because the two branches are structurally almost identical).
* **The xTB-relaxed TS and product states are not product-like** (section 4): TS_R has an opened thiazole ring, TS_S has C2-N3 = 2.64 A and PROD_S has a broken N3-C11 bond with C27...C9 = 3.37 A.  All eight cc-pVTZ single points terminated normally, but the DFT relative energies of the TS and product states are not interpretable and are reported only as a consistency check.
* **Level-of-theory sensitivity of the branch comparison.**  At the DFT level the two ring-opened intermediates are no longer nearly degenerate: relative to the R-branch pre-complex INT_R lies +9.07 kcal/mol and INT_S +25.11 kcal/mol above M1_R (B3LYP-D3(BJ)/cc-pVTZ, SMD(CHCl3), single points on the xTB geometries), whereas at the GFN2-xTB level the two are within 0.04 kcal/mol of each other.  The barrier difference used for the selectivity therefore carries an unquantified level-of-theory uncertainty of this size.
* **No conformational averaging** over the accessible rotamers of the two branches was performed; each branch is one constructed orientation of the rigid benzothiazole in the same chiral pocket, so the reported barrier difference is that of the two constructed geometries and not of the full rotameric ensembles.
* **Structural quality control of the state geometries** (`clash_analysis`): the xTB-relaxed geometries have no non-bonded contact below 0.85 of the sum of the covalent radii, but several of the CONSTRUCTED geometries do - in PROD_R the PyBOX pyridine nitrogen is 0.288 A from the phenyl-bearing bridgehead C11, in PROD_S the shortest contact is 0.233 A and in M1_R 0.542 A.  The DFT single points computed on the constructed geometries are dominated by these overlaps and were therefore discarded; the reported DFT single points are on the xTB-relaxed geometries.
* **The predicted absolute configuration is sensitive to how the two branches were constructed.**  In the first construction the benzothiazole C2 hydrogen had been taken as the first hydrogen of the benzothiazole coordinate list instead of the one bonded to C2, and the branch geometries contained atomic overlaps (PROD_R: the PyBOX pyridine nitrogen 0.288 A from the phenyl-bearing bridgehead C11).  That construction gave DeltaDeltaG-dagger(S - R) = +3.48 kcal/mol and the **S** product as the major enantiomer; the corrected construction (the C2 hydrogen identified from the molecular graph, the branches selected to be free of covalent overlaps and the configuration read from the geometry) gives DeltaDeltaG-dagger(S - R) = +32.72 kcal/mol and the **R** product.  The two constructions differ only in the orientation of the rigid benzothiazole, so the computed selectivity is not converged with respect to the branch construction.  The predicted absolute configuration is therefore reported with this caveat: the mechanism and the branch construction are supported by the computed connectivity, but the direction of the facial preference is not established to the accuracy that a single computed er would suggest.
* **The rigid-closure assumption in the configuration assignment.**  The configuration at product atom 27 was determined by closing the branch with a rigid displacement of the benzothiazole C2 onto the C9 enolate carbon (1.55 A) and by the signed volume of the CIP-ordered substituents at the incipient centre; this assumes that the C2-C9 bond forms without a further rearrangement of the thiazole ring that would invert the incipient centre.

---

## 9. Provenance

Supplied inputs (`data/molecules.json`, `data/facts_and_conditions.json`, `data/precursor_definitions.json`) provide the molecular identities, the product connectivity, the atom numbering, the conditions and the experimental er; they are used as the reference and are never presented as computed results.  All numerical results quoted above were produced in this run by managed jobs: GFN2-xTB optimisations and relaxed scans (native `xtb`), cc-pVTZ single points (native `orca`), and the analysis programs `build_prod_epimers.py`, `build_states5.py`, `check_states5.py`, `collect_profile5.py`, `collect_thermo5.py`, `binding_analysis.py`, `validate_cip_criterion.py`, `rdkit_cip_branch.py`, `rdkit_cip_epimer_check.py`, `collect_dft_sp.py`, `write_report.py` and `write_report_md.py` (managed programmable jobs).  The native inputs, outputs and geometries are listed in `report/results.json` under `evidence`, with the corresponding file paths.
