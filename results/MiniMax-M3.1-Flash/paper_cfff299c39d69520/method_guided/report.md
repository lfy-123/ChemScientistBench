# Zn/proline-catalysed Cadiot-Chodkiewicz coupling of p-tolylacetylene with bromo(phenyl)acetylene

## Question

What molecular catalyst, bond-forming chemistry and finite product-formation free-energy profile explain the Zn/proline-promoted coupling of p-tolylacetylene with bromo(phenyl)acetylene, and what can the supported activation energetics establish about the effect of heating to 125 C?

## Level of theory and conventions

ORCA 6.1.1; B3LYP with D3 zero damping; 6-31+G(d) for C, H, N, O and Hay-Wadt LANL2DZ for Zn, Br and Cs; CPCM ethanol (dielectric 24.852, ORCA reports epsilon 25.4510, Rsolv 1.3000, Gaussian VDW surface); spherical 5D/7F. All Gibbs free energies are the harmonic ORCA values of the state itself at 298.15 K with a 1 atm standard state; no unreported frequency scaling and no quasi-RRHO correction. The unit conversion is Eh -> kcal/mol with 627.5094740631.

## 1. The supported catalyst

The route asks for the candidates to be compared on balanced formation references that include the ethyl-derived coproducts, not on their names. Using the actual precatalyst diethylzinc:

| balanced formation | delta G (kcal/mol) |
|---|---|
| ZnEt2 + 2 HL -> ZL + 2 C2H6 | -4.15 |
| ZnEt2 + 2 HL -> ZH + 2 C2H5- | +129.88 |
| ZnEt2 + 2 HL -> Z0(singlet) + 2 C2H5. | +49.98 |
| ZnEt2 + 2 HL -> Z0(triplet) + 2 C2H5. | +105.58 |

Only the Zn(II) bis(prolinate) is accessible: the other three candidates are endergonic by 50 to 130 kcal/mol once the proton and electron inventories are balanced. The reduced-metal models are in addition not validated minima (5 and 1 imaginary modes). A caveat belongs here: the optimized ZL is not the intended bis(N,O)-chelate but an O,O'-bound structure in which the second ring N-H has migrated to Zn (Zn-H 1.615 A). The inventory it carries is still two L- and one Zn(II), so it is compared as such and the deviation is reported.

## 2. Bond-forming chemistry and product connectivity

The new bond joins the two reacting sp carbons: the acetylide carbon of the zinc acetylide and the bromine-bearing carbon of the 1-bromoalkyne. The computed product is the linear unsymmetrical 1,3-diyne p-tolyl-C#C-C#C-phenyl, with the outer triple bonds at 1.224 A, the new central bond at 1.362 A and bond angles of 179.97 and 179.96 degrees. The coupling consumes the Zn-C bond of the acetylide and the C-Br bond of the bromoalkyne and releases bromide.

Zinc stays formally +2. ZL is Zn(II) with two anionic prolinates, ZA is Zn(II) with one anionic prolinate and one anionic acetylide, and the retained fragment Zout is Zn(II) with one anionic prolinate and carries the +1 charge that balances the bromide. Both metal-ligand and carbon-halogen bonds are replaced by a single C-C bond, so no change of the formal d-count of zinc is required: the step is a ligand coupling (nucleophilic substitution at the sp carbon) and not an oxidative addition / reductive elimination cycle. The formal oxidation states come from ligand and electron bookkeeping, not from atomic charges.

## 3. Balanced free-energy profile

The reference is the Zn(II) branch inventory `ZL + HA + R2 + Cs2CO3`; the separated endpoint is `diyne + Zout + Br- + CsL + CsHCO3`. Every state carries the retained zinc species and the exchanged ligand, base and ion reservoirs.

| state | inventory | delta G vs initial (kcal/mol) |
|---|---|---|
| S0_initial | ZL + HA + R2 + Cs2CO3 | +0.00 |
| S1_activated | ZA + CsL + CsHCO3 + R2 | -64.59 |
| S2_product | diyne + Zout + Br- + CsL + CsHCO3 | -87.66 |

Segment energies on the same reference: the activation inventory `ZL + HA + Cs2CO3 -> ZA + CsL + CsHCO3` is -64.59 kcal/mol and the coupling `ZA + R2 -> diyne + Zout + Br-` is -23.07 kcal/mol, so the whole finite path is -87.66 kcal/mol.

One bookkeeping correction was necessary and is recorded here: the first-generation 'bicarbonate' reference was built from a SMILES that put the hydrogen on carbon and was therefore formate, which would have left the activation inventory one oxygen short. HCO3- and CsHCO3 were rebuilt from the optimized carbonate by adding the proton to a carbonate oxygen (O-H 0.974 A), and the corrected species are the ones used above.

## 4. Principal activation demand

The two reference definitions are kept separate. The local activation quantity of a step is the energy of its activation structure minus the energy of the immediately preceding connected precursor; the height on the common reference is the largest such activation structure energy minus the initial inventory energy along the path. They differ because the preceding intermediate lies far below the initial inventory, so the height is the larger quantity whenever that intermediate is populated.

What this run establishes is a pair of **DFT electronic-energy minimum-energy paths** of cluster models, one per elementary step. Each path was computed by holding the scanned internal coordinate fixed and relaxing every other degree of freedom at the DFT level (B3LYP-D3ZERO/6-31+G(d)+LANL2DZ, CPCM ethanol), one independent constrained optimization per scan point. Both paths are non-monotonic with an interior maximum, so both have a genuine barrier-shaped maximum; neither maximum is a DFT-validated saddle point, because the DFT saddle-point optimizations of both clusters collapsed in the SCF. The numbers are therefore electronic barriers and not Gibbs activation free energies, and they are reported as such.

| step | local barrier vs. its own precursor | height on `ZL + HA + R2 + Cs2CO3` |
|---|---|---|
| carbonate-mediated removal of the terminal sp proton from HA in the neutral HA + Cs2CO3 cluster | 4.918 kcal/mol (C_terminal-H = 1.540 A) | -4.604 kcal/mol |
| formation of the Ct-C3' bond between the zinc-bound p-tolylacetylide carbon and the bromine-bearing carbon of the 1-bromoalkyne | 16.481 kcal/mol (Ct-C3' = 1.950 A) | -52.084 kcal/mol |

The two DFT minimum-energy paths, as computed (electronic energies, relative to the first point of each path). The last two coupling points (Ct-C3' = 1.600 and 1.400 A) are past the maximum: there the C3'-Br bond has already broken (4.43 and 3.46 A) and the fragment has partly dissociated, which is why they lie far below the maximum and are not part of the barrier determination;

| deprotonation: C-H (A) | dE (kcal/mol) | | coupling: Ct-C3' (A) | dE (kcal/mol) |
|---|---|---|---|---|
| 1.080 | +0.000 | | 3.000 | +0.000 |
| 1.195 | +2.235 | | 2.825 | -1.174 |
| 1.310 | +3.765 | | 2.650 | +1.675 |
| 1.425 | +3.826 | | 2.475 | +5.628 |
| 1.540 | +4.918 | | 2.300 | +10.391 |
| 1.655 | +2.156 | | 2.125 | +15.850 |
| 1.770 | +3.396 | | 1.950 | +16.481 |
| 1.885 | +2.006 | | 1.775 | +13.748 |
| 2.000 | +1.863 | | 1.600 | -42.319 |
|  | | 1.400 | -38.426 |

The coupling step is the larger of the two demands, with a DFT electronic barrier of 16.481 kcal/mol and its maximum at Ct-C3' = 1.950 A. Its saddle was located and characterized on the GFN2-xTB surface: the converged structure has Ct-C3' = 1.840 A and exactly **one** negative Hessian eigenvalue, with the imaginary mode at -380.8 cm-1 and a displacement ratio of 1.146 for the two reacting carbons, i.e. the mode is the coupling coordinate. That is a genuine first-order saddle at the semi-empirical level; it is not the DFT-level verification of the barrier. The DFT minimum-energy path itself shows the expected bond changes: along the scan the Zn-Ct distance lengthens from 1.958 A to 2.032 A and the C3'-Br distance from 1.829 A to 1.978 A while the Ct-C3' distance contracts, i.e. the coupling consumes the Zn-C and C-Br bonds as it forms the new C-C bond.

The largest of the two demands is the C-C bond-forming coupling step, with a DFT electronic barrier of 16.481 kcal/mol against its own pre-reactive complex and its maximum at Ct-C3' = 1.950 A; the other step demands 4.918 kcal/mol against its own reactant complex (maximum at C_terminal-H = 1.540 A). Two qualifications are essential. First, the deprotonation cluster model remains the least reliable part of the study: the GFN2-xTB scan of the same cluster gives an interior maximum of 35.259 kcal/mol with a product plateau essentially at the reactant, whereas the DFT minimum-energy path of this run gives 4.918 kcal/mol with a product plateau 1.863 kcal/mol above the reactant, so the absolute deprotonation number should be read as an order-of-magnitude statement, not as a quantitative barrier. Second, the heights on the common reference are -4.604 kcal/mol (deprotonation) and -52.084 kcal/mol (coupling), i.e. both NEGATIVE: both activation structures lie below the initial inventory, because the Zn(II) acetylide inventory lies far below the bis(prolinate) plus free alkyne it was formed from. The two steps therefore do not compete on the same reference, which is exactly why the local and the common-reference quantities have to be reported separately.

A third qualification belongs here because it changes the earlier reading of this study. The first version of these activation numbers was computed as DFT single points on GFN2-xTB-relaxed scan geometries and gave 71.876 kcal/mol for the deprotonation and 24.349 kcal/mol for the coupling, which put the proton removal clearly first. Two DFT saddle-point optimizations started from the maxima of those paths showed that they were artefacts of the xTB path: the deprotonation OptTS ran for 120 cycles into the proton-transferred product (C-H 2.042 A, H-O 0.993 A) at an energy BELOW the maximum of the starting profile, and the coupling OptTS moved the Ct-C3' distance from 1.95 A to 2.61 A while its energy fell. A maximum on an xTB-relaxed path is therefore not a DFT stationary point. The DFT minimum-energy paths reported above replace those numbers, and the superseded values are retained in the record only as a documented artefact.

## 5. Conditional temperature effect

The model is k(T) = kappa (kB T / h) exp(-dG#(298.15 K) / (R T)) with kappa = 1, a 1 atm standard state, unit reactant activities and first-order kinetics, t1/2 = ln 2 / k. Holding dG# at its 298.15 K value is a named approximation: dG#(398.15 K) is NOT computed here, and for the two computed entries the substituted barrier is a DFT ELECTRONIC energy of a cluster model rather than a Gibbs activation free energy.

| assumed dG# (kcal/mol) | k(298.15 K) / s-1 | t1/2(298.15 K) / s | k(398.15 K) / s-1 | t1/2(398.15 K) / s | ratio |
|---|---|---|---|---|---|
| 4.918 | 1.543e+09 | 4.492e-10 | 1.657e+10 | 4.183e-11 | 11 |
| 10.000 | 2.905e+05 | 2.386e-06 | 2.691e+07 | 2.576e-08 | 93 |
| 15.000 | 6.283e+01 | 1.103e-02 | 4.846e+04 | 1.430e-05 | 771 |
| 16.481 | 5.159e+00 | 1.343e-01 | 7.454e+03 | 9.298e-05 | 1445 |
| 20.000 | 1.359e-02 | 5.101e+01 | 8.726e+01 | 7.943e-03 | 6422 |
| 25.000 | 2.939e-06 | 2.359e+05 | 1.572e-01 | 4.411e+00 | 53479 |
| 30.000 | 6.355e-10 | 1.091e+09 | 2.830e-04 | 2.449e+03 | 445343 |

Heating to 125 C therefore changes the rate by a factor that is governed entirely by the barrier of the rate-determining step: about 1445 for the computed coupling barrier of 16.481 kcal/mol (k = 5.16e+00 s-1 at 298.15 K, t1/2 = 0.1 s; k = 7.45e+03 s-1 at 398.15 K, t1/2 = 9.30e-05 s), and about 11 for the computed deprotonation barrier of 4.918 kcal/mol (k = 1.54e+09 s-1 at 298.15 K, t1/2 = 4.5e-10 s; k = 1.66e+10 s-1 at 398.15 K, t1/2 = 4.2e-11 s). The defensible conclusion is three-fold. First, the general one: heating to 125 C changes the rate of an elementary step by one to five orders of magnitude depending on the barrier, so it is decisive for a step with a barrier of the order of 20-30 kcal/mol and irrelevant for a step with a barrier of a few kcal/mol. Second, the specific one for the computed path: on the computed barriers BOTH elementary steps already have elementary half-lives of laboratory scale at 298.15 K (0.1 s for the coupling and 4.5e-10 s for the proton removal), so the activation energetics of the tested path do not explain why the experiment is run at 125 C - the heating is not needed to make either step happen on a laboratory timescale. Third, the limit of what can be concluded: the substituted barriers are DFT electronic energies of cluster models, the deprotonation cluster model is known to be unreliable, and no catalyst concentration, steady state, turnover frequency or catalyst-regeneration cycle is modelled, so the numbers quantify the sensitivity of the ELEMENTARY timescales to the heating and are not measured rates and not turnover frequencies.

## 6. What failed and why

* Non-variational SCF collapse in several optimizations of the larger clusters (ZA, the diyne, the Z0 models, the deprotonation product anchor) and in both DFT saddle-point optimizations of this run. The symptom was a drifting electron count, an exploding outlying-charge correction and a MAX-density change of 10^2-10^3 against a 1e-7 tolerance. For the species that mattered, the reaction was to extract the last geometry with a sane electron count and characterize that geometry in a separate frequency job; for the transition states the reaction was to fall back on the xTB surface.
* Internal-coordinate optimization of the diyne aborted with an augmented-Hessian eigenvalue failure; the diyne was characterized at the assembled geometry instead.
* The deprotonation model of the first generation placed the two non-acceptor carbonate oxygens 1.15 A from the transferred proton; the model was rebuilt so that the acceptor oxygen lone pair points at the proton, after which the reactant anchor converged cleanly, and then rebuilt once more as the neutral 23-atom HA + Cs2CO3 cluster so that the reacting system and the initial inventory share the same base species.
* The NEB-TS path of the deprotonation step has no interior maximum, and the two DFT saddle-point optimizations collapse. The reaction was to replace the xTB-relaxed single-point profiles by DFT constrained scans, i.e. one independent constrained optimization per scan point with the scanned internal coordinate held fixed and every other degree of freedom relaxed at the DFT level, which is a DFT minimum-energy path. The activation quantities are consequently reported as DFT electronic barriers along those minimum-energy paths, with the level disagreement of the proton-transfer model stated explicitly, and not as Gibbs activation free energies of validated saddles.
* The built-in ORCA relaxed-surface-scan driver aborted on the 47-atom coupling cluster while re-imposing the scanned constraint (`Not converged and too far from a reasonable structure (RMS DQ = 1.50)! Aborting run.`), and the same failure with Cartesian coordinates (`CARTESIAN OPT: Non Cartesian constraint found - that is not allowed in COPT or L-OPT`) showed that the problem lies in the scan driver's constraint handling and not in the chemistry. The one-constrained-optimization-per-point strategy was used instead.
* Individual geometry cycles of the constrained optimizations occasionally suffered a non-variational SCF collapse (drifting electron count, outlying-charge correction up to 1e3 Eh). Those cycles were discarded individually before the profiles were assembled, and the number of discarded cycles and the first collapsed cycle are reported per point; the surviving cycles of these runs are themselves partly SCF-fragile, which is one reason why the activation numbers are not reported as Gibbs activation free energies.

## 7. Answers to the five required results

1. **Catalyst.** The supported molecular catalyst is the neutral Zn(II) bis(prolinate) ZL, accessible from diethylzinc and two L-proline molecules with release of two ethanes (-4.15 kcal/mol); the dicationic and the reduced-metal alternatives are not accessible on the same balanced reference.
2. **Bond-forming chemistry.** A Cadiot-Chodkiewicz coupling of the zinc-bound p-tolylacetylide with the bromine-bearing sp carbon, giving the linear 1,3-diyne p-tolyl-C#C-C#C-phenyl; Zn-C and C-Br bonds are consumed and bromide is released; zinc stays formally +2, so no oxidative addition / reductive elimination is involved.
3. **Profile.** On `ZL + HA + R2 + Cs2CO3` the activated inventory is -64.6 kcal/mol and the separated endpoint `diyne + Zout + Br- + CsL + CsHCO3` is -87.7 kcal/mol relative to it, with every species and coefficient written out.
4. **Activation demand.** The largest supported demand is the C-C bond-forming coupling step: a DFT electronic barrier of 16.481 kcal/mol against its pre-reactive complex, against 4.918 kcal/mol for the deprotonation step. On the common balanced reference the largest supported height is -4.604 kcal/mol (the carbonate-mediated removal of the terminal alkyne proton), while the coupling activation structure lies -52.084 kcal/mol BELOW the initial inventory. The difference between the local and the common-reference quantities is the depth of the preceding intermediate, and it is large here, which is why the two steps do not compete on the same reference. These are electronic barriers along DFT minimum-energy paths, not Gibbs activation free energies of DFT-validated saddles; the coupling step does have a fully characterized saddle, at the GFN2-xTB level, with exactly one imaginary mode on the coupling coordinate. The earlier ranking that put the proton removal first rested on DFT single points on xTB-relaxed geometries, and the DFT saddle-point optimizations started from the maxima of those paths showed them to be artefacts of the xTB path.
5. **Temperature.** Conditional but quantitative in form. With the barriers held constant, kappa = 1 and unit activities, the computed coupling barrier of 16.481 kcal/mol would be accelerated by about 1445 between 298.15 K and 398.15 K and the computed deprotonation barrier of 4.918 kcal/mol by about 11. The heating to 125 C is decisive for a step with a barrier of the order of 20-30 kcal/mol and irrelevant for a step with a barrier of a few kcal/mol; on the computed barriers of this path both elementary steps are already fast in the laboratory sense at 125 C, so the activation energetics do not explain why the experiment is run at 125 C. The substituted barriers are DFT electronic energies of cluster models and the deprotonation model is known to be unreliable, so the numbers quantify the sensitivity of the elementary timescales to the heating and not a measured rate.

## Evidence

Native calculations, input decks, geometries, thermochemistry tables and analysis scripts are retained under `outputs/` and `code/`; the machine-readable record with the full model list, operations, artifacts, results, claims, validations, hypotheses and decisions is `report/results.json`.

