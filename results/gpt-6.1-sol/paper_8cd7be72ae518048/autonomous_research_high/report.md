# Pd-catalyzed Heck reaction: computed coordination, insertion and product-path evidence

The calculations establish substantial coordination-access costs and catalyst-dependent substrate/insertion effects, but they do **not** provide a validated explanation of the observed beta/alpha product inversion. The supplied observations are beta/alpha 45:1 with Pd(OAc)2/dippf/KOPh/TBAI and alpha/beta 7:1 with Pd(dba)2/dippf/DABCO. They were used as outcomes to test, not as fitting targets or catalyst definitions. A matched final-product barrier pair for either experimental condition remains unresolved.

## Molecular identities, numbering and models

Ar always denotes 4-tert-butylphenyl. Full-dippf models retain Fe and both eta5-Cp rings; their computed Fe-C distances are approximately 1.99–2.05 A in the validated bound complexes. All reported Pd(II)-aryl models are explicitly singlets, neutral for iodide/phenoxide and +1 for cationic states. These are independently proposed post-oxidative-addition hypotheses. They are not structures supplied as active catalysts.

Chemical C1,C2,C3,C4,C4a,C5,C6,C7,C8,C8a correspond to S JSON atom IDs 4,3,2,1,10,9,8,7,6,5, respectively. Styrene JSON1 is terminal beta and JSON2 benzylic alpha. ORCA indices are zero based and are stored separately in each construction/validation .map.json. In the full cation transfer models Pd=61, Ar ipso=69 and original olefin=85/86.

The supplied beta product has Ar at S JSON2 with JSON1=JSON2. An alpha-oriented insertion initially places Ar at JSON1; reaching the supplied alpha product requires migration to JSON3=JSON4 (equivalent product numbering by ring reflection). An insertion label therefore is not a final-product assignment.

## Methods and validation

Native ORCA 6.1.1 calculations used B97-3c, TightSCF, SMD diethyl ether, native dispersion/basis/ECP definitions, explicit charge and multiplicity, and unconstrained final stationary-point searches. Constrained optimizations served only as seeds. Thermochemistry uses 373.15 K, 1 atm native quasi-RRHO with 100 cm^-1 reference frequency, followed by +2.537235 kcal/mol per molecular component to convert to 1 M. Electronic solution energies, enthalpies and Gibbs energies are distinct in the retained analyses. All barriers/tables below are Gibbs energies unless expressly stated. 1 Eh=627.509474 kcal/mol. The temperature is the nominal heating condition, not an experimentally measured solution temperature.

Phenoxide elimination soft-mode repairs used VeryTightSCF, DefGrid3 and VeryTightOpt. PBE0-D4/def2-TZVP RIJCOSX/def2-J single points on B97-3c geometries test electronic-method sensitivity; composite G=E(PBE0-D4)+G(B97-3c)-E(B97-3c), not a second independently optimized free-energy surface. Native inputs and logs preserve all numerical settings.

A valid minimum requires a converged optimization and zero negative vibrational frequencies; a valid saddle requires one chemically assigned negative mode and pathway connectivity. Frequency-only output flags are paired with their original optimization logs. The eight reduced iodide/bisPH3 insertion saddles have one relevant mode (about -220 to -287 cm^-1) and bidirectional IRC evidence. Some shallow reactant IRCs stop near the saddle; independently optimized, frequency-validated common bound minima provide the thermodynamic references. The full cyclic alpha saddle has one negative mode and a bidirectional IRC; full styrene alpha repairs retain an extra torsional negative mode and are excluded. Failed/nonconverged/cancelled attempts are retained and excluded from quantitative barriers.

## Coordination and access costs

Access is evaluated with balanced inventories, separately from competition within an olefin-bound state. For example, ion access is N_I(kappa2)+S -> C(S)+I-, with G[C(S)]+G[I-]-G[N_I]-G[S]. Chelate opening is G[N_I(kappa1)]-G[N_I(kappa2)], with identical atoms. Donor displacement is C(D)+olefin -> C(olefin)+D. These equilibrium free energies are not access transition-state barriers.

| Full-dippf quantity | Delta G / kcal mol^-1 |
| --- | ---: |
| Iodide chelate opening | 23.530 |
| Separated iodide ionization | 29.578 |
| S alpha binding to bare cation | 3.764 |
| S beta binding to bare cation | 4.910 |
| Styrene binding to bare cation | 3.870 |
| Styrene minus S(alpha) binding | 0.107 |
| Iodide state to cation-S(alpha)+I- | 33.342 |
| Iodide state to cation-styrene+I- | 33.449 |
| DABCO binding to bare cation | -0.771 |
| DABCO displacement by S | 4.535 |
| DABCO displacement by styrene | 4.642 |
| Ether displacement by styrene | -3.989 |

Thus a low conditional insertion barrier does not imply a highly populated productive state. Opening a chelate or separating iodide can dominate the cost of entering the chosen reactive composition. Conversely, a DABCO-bound cation has a modest donor-displacement cost. Contact ion pairing, real iodide activities and donor concentrations can change these numbers; separated ions in low-dielectric ether are a deliberately limited reference. The +0.107 kcal/mol styrene-minus-S result is near-degenerate and does not support a robust full-ligand binding preference.

## Matched insertion competition and styrene control

For each row, alpha and beta saddle energies share the same precursor, substrate and inventory. DeltaDeltaG is G_TS(alpha)-G_TS(beta), so a positive value favors beta insertion. The common-bound barriers include any reorientation from the declared common minimum.

| Reduced catalyst / substrate | alpha bound barrier | beta bound barrier | alpha-minus-beta |
| --- | ---: | ---: | ---: |
| PdArI(PH3), cyclic S | 11.815 | 15.089 | -3.274 |
| PdArI(PH3), styrene | 13.804 | 11.717 | 2.086 |
| [PdAr(PH3)2]+, cyclic S | 11.046 | 9.714 | 1.332 |
| [PdAr(PH3)2]+, styrene | 12.429 | 11.207 | 1.222 |

| Styrene minus cyclic S, same separated catalyst reference | DeltaDeltaG / kcal mol^-1 |
| --- | ---: |
| Neutral iodide beta insertion | -8.594 |
| Neutral iodide alpha insertion | -3.233 |
| Cation beta insertion | -0.068 |
| Cation alpha insertion | -0.178 |
| Neutral styrene binding minus S binding | -5.222 |
| Cation styrene binding minus S binding | -1.561 |

The neutral reduced catalyst shows a substantial substrate effect, while cationic separated-reference insertion barriers differ little between styrene and S. Binding and conditional barriers compensate differently: stronger binding can deepen the resting well without lowering a barrier measured from that well. The full ligand changes this binding comparison to near-degeneracy, demonstrating why reduced models cannot establish exact experimental reactivity. No rates or yields are derived from these numbers.

PBE0-D4 composite alpha-minus-beta insertion differences remain negative for neutral cyclic S and positive for cationic cyclic S and both styrene models. These agreements test the qualitative reduced-model ordering, but do not repair missing ligand, ion-pair or product-path effects. A submerged saddle versus separated species is not evidence for a barrierless reaction from a bound state.

## Product connectivity and post-insertion pathways

In the cation bisPH3 alpha route, the first elimination gives JSON2=JSON3 and Pd-H. Directed hydride reinsertion puts H on JSON2 and Pd on JSON3; its IRC reaches C-H1.20 A/Pd-C2.09 A. The migrated alkyl is a strict minimum. The second elimination removes JSON4-H39; its -475 cm^-1 mode and IRC reach Pd-H1.56 A and JSON3=JSON4 ~1.39 A. The optimized product-side minimum has no negative modes and JSON1-2=1.533, JSON2-3=1.505, JSON3-4=1.378 A, matching the supplied alpha-product alkene location.

| Cation bisPH3 alpha-path quantity | Gibbs barrier / kcal mol^-1 |
| --- | ---: |
| Insertion from common S-bound minimum | 11.046 |
| First elimination relative to common S-bound minimum | 4.927 |
| Directed reinsertion from first hydride-olefin minimum | 1.750 |
| Second elimination from migrated alkyl | 8.699 |
| Second elimination relative to common S-bound minimum | 5.542 |
| Full-dippf alpha insertion from full alpha-bound S | 16.015 |

The reduced alpha route is therefore chemically supported, and insertion remains the highest computed point relative to its common bound olefin. This is a pathway statement, not an explanation of alpha selectivity over every competing product route.

For neutral iodide plus external phenoxide, a fine-grid beta-elimination saddle has exactly one -651 cm^-1 C-H/O-H transfer mode. Its IRC connects an alkyl-like side (C-H1.173 A) to a protonated-base/product-like side (O-H0.977 A, JSON1-2 1.408 A). The optimized endpoint has zero negative modes, O-H0.970 A, JSON1-2 1.410 A and the remaining ring bonds near1.52 A, matching beta-product connectivity. Its Gibbs energy and the saddle must be compared with a balanced precursor+S+phenoxide inventory or a validated adduct; the adduct search reached its iteration limit and is excluded; balanced-reference arithmetic is given below.

## Evidence, arithmetic and limits

All source analyses are complete managed jobs. The structured file includes each stoichiometric term and source energy. As an explicit arithmetic example, full styrene binding is [-3631.914475688123 - (-3322.512575558123) - (-309.408068028123)] Eh x627.509474 = +3.870415 kcal/mol. DABCO displacement by S is G(C-S)+G(DABCO)-G(C-DABCO)-G(S)=+4.534747 kcal/mol.

The submitted [results.json](results.json) links each numerical metric to native evidence. The [research plan](../code/research_plan.md) records model choices and excluded searches. Native geometries, Hessians, frequency modes and IRC trajectories remain in their original outputs/execution_jobs/job_* directories. The following complete analysis files are the main numerical audit trail:

- [base](../outputs/execution_jobs/job_e5da3cc1d2074661a838b9de10529301/outputs/coordination_metrics_initial.json)
- [exchange](../outputs/execution_jobs/job_9a463c35feb6400caf5efaba66044f70/outputs/coordination_exchange_metrics.json)
- [opening](../outputs/execution_jobs/job_2aab66f651e5469999c88d36463dd2d7/outputs/phenoxide_opening_metrics.json)
- [fullSbeta](../outputs/execution_jobs/job_acb3d8ff0257437f9877920643e05fcf/outputs/full_initial_Sbeta_binding_metrics.json)
- [fullSalpha](../outputs/execution_jobs/job_941ad4ddb417464bb9612b519f17da1e/outputs/full_cation_two_orientation_binding.json)
- [fullsty](../outputs/execution_jobs/job_1d6caecb87eb4c2c876878c9ec734523/outputs/full_styrene_binding_metrics.json)
- [DABCO](../outputs/execution_jobs/job_ce977199d13840b48da534f08674f705/outputs/full_DABCO_access_metrics.json)
- [small](../outputs/execution_jobs/job_d5c00d514316493aa0c58f506ddd6f92/outputs/complete_small_insertion_energetics.json)
- [Nbinding](../outputs/execution_jobs/job_bd65b4ac586b4270920893e53f36fffc/outputs/matched_neutral_binding.json)
- [Cbinding](../outputs/execution_jobs/job_e09f25ec297f42abb90fe80917b406d2/outputs/cation_binding_metrics.json)
- [Cpath](../outputs/execution_jobs/job_b9b62c6e55e74d76bc72d3f277f65ca6/outputs/cation_alpha_product_path_metrics.json)
- [method](../outputs/execution_jobs/job_3e5206e5ae0a4f44ad8d624ca1db853e/outputs/complete_method_sensitivity.json)
- [free](../outputs/execution_jobs/job_7926d45679af42138e670e10e8d28515/outputs/free_thermo.json)

The computation has not established a unique active catalyst under either condition. The observations alone cannot identify a neutral, cationic or phenoxide species, and the reduced insertion orderings disagree with a naive condition assignment. Condition-specific final-product barrier differences, a complete catalyst activation/regeneration cycle and an adequately sampled full-ligand ensemble remain unresolved. No exact experimental rate, yield or barrierless assignment is claimed.

## Retained mode and connectivity evidence

The following managed analyses retain the complete normal-mode assignments or IRC trajectories, with source native files declared in results.json. A converged IRC endpoint supplies connectivity evidence; a minimum designation additionally requires an unconstrained optimization and zero negative frequencies.

- [PH3I_S_beta_TS: mode](../outputs/execution_jobs/job_d88efb1b28804a86b7a9f1f9e322d558/outputs/PH3I_S_beta_TS_validation.json)
- [PH3I_S_alpha_TS: mode](../outputs/execution_jobs/job_5e3005bf51974ce5b5ddd055624a82a9/outputs/PH3I_S_alpha_TS_validation.json)
- [PH3I_styrene_beta_TS: mode](../outputs/execution_jobs/job_aff6bb50067a402e92bf1a8d024d1539/outputs/PH3I_styrene_beta_TS_validation.json)
- [PH3I_styrene_alpha_TS: mode](../outputs/execution_jobs/job_4cf1148465a54068b50a2e0fa44ab301/outputs/PH3I_styrene_alpha_TS_validation.json)
- [PH3pair_S_alpha_TS: mode](../outputs/execution_jobs/job_6343d10d7fed4926ad7d24c0c1370c2b/outputs/PH3pair_S_alpha_TS_validation.json)
- [PH3pair_S_beta_TS: mode](../outputs/execution_jobs/job_0b6040b217e44174893629054c7e7c57/outputs/PH3pair_S_beta_TS_validation.json)
- [PH3pair_styrene_beta_TS: mode](../outputs/execution_jobs/job_0db38454b60949fd8e410392ed0b4db1/outputs/PH3pair_styrene_beta_TS_validation.json)
- [PH3pair_styrene_alpha_TS: mode](../outputs/execution_jobs/job_26200d7bf8b64d378a4cd20420642ff2/outputs/PH3pair_styrene_alpha_TS_validation.json)
- [PH3I_S_beta_TS: IRC](../outputs/execution_jobs/job_f3a0f1e71b9c426e981827b650b66b57/outputs/PH3I_S_beta_IRC_connectivity.json)
- [PH3I_S_alpha_TS: IRC](../outputs/execution_jobs/job_6906876f3b9544429b8d8127ac26e885/outputs/PH3I_S_alpha_IRC_connectivity.json)
- [PH3I_styrene_beta_TS: IRC](../outputs/execution_jobs/job_e35ba9fddcc34c259baff263a0b4c18f/outputs/PH3I_styrene_beta_IRC_connectivity.json)
- [PH3I_styrene_alpha_TS: IRC](../outputs/execution_jobs/job_c2986857c8db4f94a07872307b3ba1d3/outputs/PH3I_styrene_alpha_IRC_connectivity.json)
- [PH3pair_S_alpha_TS: IRC](../outputs/execution_jobs/job_b5d52a733835445295a554a62be3a64c/outputs/PH3pair_S_alpha_IRC_connectivity.json)
- [PH3pair_S_beta_TS: IRC](../outputs/execution_jobs/job_b8bf94c187e8446cafc3b733f59c7820/outputs/PH3pair_S_beta_IRC_connectivity.json)
- [PH3pair_styrene_beta_TS: IRC](../outputs/execution_jobs/job_768525e5b4914328b11122d74dc64d68/outputs/PH3pair_styrene_beta_IRC_connectivity.json)
- [PH3pair_styrene_alpha_TS: IRC](../outputs/execution_jobs/job_11554077286046ba81668e431bba48f9/outputs/PH3pair_styrene_alpha_IRC_connectivity.json)
- [C_alpha_first_elimination_TS: mode](../outputs/execution_jobs/job_dc71b44ef99d405f8e808b604577ae04/outputs/alpha_betaH1_TS_validation.json)
- [C_alpha_first_elimination_TS: IRC](../outputs/execution_jobs/job_a96d4166c5b2436ca7e97d797040384e/outputs/alpha_betaH1_IRC_connectivity.json)
- [C_alpha_directed_migration_TS: mode](../outputs/execution_jobs/job_caa6599684ff4fd394335c78ee310509/outputs/directed_alpha_minus_TS_validation.json)
- [C_alpha_directed_migration_TS: IRC](../outputs/execution_jobs/job_c2b7f5503cc74d5e8e97c20832390eb6/outputs/directed_alpha_minus_IRC_connectivity.json)
- [C_alpha_second_elimination_TS: mode](../outputs/execution_jobs/job_ce6bc8f85f614fa4a1fcf8b12622cf48/outputs/second_alpha_H0_TS_validation.json)
- [C_alpha_second_elimination_TS: IRC](../outputs/execution_jobs/job_df8afe0e310a4e9287f87945e9d34cd2/outputs/second_alpha_H0_IRC_connectivity.json)
- [full_C_alpha_TS: mode](../outputs/execution_jobs/job_92f565b7227f40cda40d58cd4ebb0eab/outputs/full_cyclic_alpha_TS_validation.json)
- [NI_beta_phenoxide_E2_TS: mode](../outputs/execution_jobs/job_b042c69f78c646bbb8cdf97871537e75/outputs/finegrid_beta_E2_TS_validation.json)
- [NI_beta_phenoxide_E2_TS: IRC](../outputs/execution_jobs/job_9874106132fb4c409db7cf127fb5b7d5/outputs/finegrid_beta_E2_IRC_connectivity.json)
- [NI_alpha_first_elimination_TS: mode](../outputs/execution_jobs/job_31699e5c139a456c81de7f04803ed0d2/outputs/NI_alpha_first_elimination_TS_validation.json)
- [NI_alpha_migration_TS: mode](../outputs/execution_jobs/job_b7453408d2d74475af1b6494f0c1ddaf/outputs/NI_alpha_migration_TS_validation.json)

## Additional neutral product-path results

The matched neutral PdArI(PH3) pathway now has three converged post-insertion saddles with one assigned imaginary mode each: first elimination −500.91 cm−1, directed reinsertion −483.00 cm−1 and second elimination −494.96 cm−1. The first IRC connects C–H1.181 Å/Pd–C2.065 Å on the alkyl side to Pd–H1.550 Å/C=C1.383 Å on the hydride side. The migrated alkyl has zero negative frequencies. The second-elimination local Gibbs barrier is 8.700 kcal/mol, and its saddle lies 3.180 kcal/mol above the common neutral olefin-bound reference; the first elimination is +2.870 kcal/mol and migration −2.166 kcal/mol on that reference.

For the β route with external phenoxide, the validated elimination saddle is −3.867 kcal/mol relative to the same common neutral olefin-bound minimum plus free phenoxide. This balanced comparison includes the extra base; it does not establish barrierless elimination from its own alkyl/base adduct. That adduct optimization reached 120 cycles without convergence and supplies no Gibbs minimum.

Within these reduced neutral routes, insertion remains the highest computed saddle: α11.815 and β15.089 kcal/mol from the common bound reference, α−β=−3.274 kcal/mol. This ordering disagrees with the observed β45:1 under KOPh/TBAI conditions, so the calculation rejects a simple assignment of the reduced neutral model as a sufficient explanation. Additional IRC checks and competing full-ligand states remain essential.

Supporting managed analyses: [neutral path arithmetic](../outputs/execution_jobs/job_b583a6a769d9449fa620cdedc765b8b1/outputs/final_neutral_path_metrics.json), [balanced phenoxide arithmetic](../outputs/execution_jobs/job_5c544853a23e4d4e9e5cb8c4b4205043/outputs/neutral_product_preliminary_metrics.json), [first-elimination IRC](../outputs/execution_jobs/job_7697998030014367b227bf9ec597a70f/outputs/NI_first_IRC_connectivity.json), [second-saddle mode](../outputs/execution_jobs/job_e0494f907b9240c497490a9ff707ffb3/outputs/NI_alpha_second_elimination_TS_validation.json), and [migrated minimum](../outputs/execution_jobs/job_ad8bff02bc4a428bb76301a0016034c0/outputs/NI_migrated_min_thermo.json).

## Retained mode and connectivity evidence

The following managed analyses retain the complete normal-mode assignments or IRC trajectories, with source native files declared in results.json. A converged IRC endpoint supplies connectivity evidence; a minimum designation additionally requires an unconstrained optimization and zero negative frequencies.

- [PH3I_S_beta_TS: mode](../outputs/execution_jobs/job_d88efb1b28804a86b7a9f1f9e322d558/outputs/PH3I_S_beta_TS_validation.json)
- [PH3I_S_alpha_TS: mode](../outputs/execution_jobs/job_5e3005bf51974ce5b5ddd055624a82a9/outputs/PH3I_S_alpha_TS_validation.json)
- [PH3I_styrene_beta_TS: mode](../outputs/execution_jobs/job_aff6bb50067a402e92bf1a8d024d1539/outputs/PH3I_styrene_beta_TS_validation.json)
- [PH3I_styrene_alpha_TS: mode](../outputs/execution_jobs/job_4cf1148465a54068b50a2e0fa44ab301/outputs/PH3I_styrene_alpha_TS_validation.json)
- [PH3pair_S_alpha_TS: mode](../outputs/execution_jobs/job_6343d10d7fed4926ad7d24c0c1370c2b/outputs/PH3pair_S_alpha_TS_validation.json)
- [PH3pair_S_beta_TS: mode](../outputs/execution_jobs/job_0b6040b217e44174893629054c7e7c57/outputs/PH3pair_S_beta_TS_validation.json)
- [PH3pair_styrene_beta_TS: mode](../outputs/execution_jobs/job_0db38454b60949fd8e410392ed0b4db1/outputs/PH3pair_styrene_beta_TS_validation.json)
- [PH3pair_styrene_alpha_TS: mode](../outputs/execution_jobs/job_26200d7bf8b64d378a4cd20420642ff2/outputs/PH3pair_styrene_alpha_TS_validation.json)
- [PH3I_S_beta_TS: IRC](../outputs/execution_jobs/job_f3a0f1e71b9c426e981827b650b66b57/outputs/PH3I_S_beta_IRC_connectivity.json)
- [PH3I_S_alpha_TS: IRC](../outputs/execution_jobs/job_6906876f3b9544429b8d8127ac26e885/outputs/PH3I_S_alpha_IRC_connectivity.json)
- [PH3I_styrene_beta_TS: IRC](../outputs/execution_jobs/job_e35ba9fddcc34c259baff263a0b4c18f/outputs/PH3I_styrene_beta_IRC_connectivity.json)
- [PH3I_styrene_alpha_TS: IRC](../outputs/execution_jobs/job_c2986857c8db4f94a07872307b3ba1d3/outputs/PH3I_styrene_alpha_IRC_connectivity.json)
- [PH3pair_S_alpha_TS: IRC](../outputs/execution_jobs/job_b5d52a733835445295a554a62be3a64c/outputs/PH3pair_S_alpha_IRC_connectivity.json)
- [PH3pair_S_beta_TS: IRC](../outputs/execution_jobs/job_b8bf94c187e8446cafc3b733f59c7820/outputs/PH3pair_S_beta_IRC_connectivity.json)
- [PH3pair_styrene_beta_TS: IRC](../outputs/execution_jobs/job_768525e5b4914328b11122d74dc64d68/outputs/PH3pair_styrene_beta_IRC_connectivity.json)
- [PH3pair_styrene_alpha_TS: IRC](../outputs/execution_jobs/job_11554077286046ba81668e431bba48f9/outputs/PH3pair_styrene_alpha_IRC_connectivity.json)
- [C_alpha_first_elimination_TS: mode](../outputs/execution_jobs/job_dc71b44ef99d405f8e808b604577ae04/outputs/alpha_betaH1_TS_validation.json)
- [C_alpha_first_elimination_TS: IRC](../outputs/execution_jobs/job_a96d4166c5b2436ca7e97d797040384e/outputs/alpha_betaH1_IRC_connectivity.json)
- [C_alpha_directed_migration_TS: mode](../outputs/execution_jobs/job_caa6599684ff4fd394335c78ee310509/outputs/directed_alpha_minus_TS_validation.json)
- [C_alpha_directed_migration_TS: IRC](../outputs/execution_jobs/job_c2b7f5503cc74d5e8e97c20832390eb6/outputs/directed_alpha_minus_IRC_connectivity.json)
- [C_alpha_second_elimination_TS: mode](../outputs/execution_jobs/job_ce6bc8f85f614fa4a1fcf8b12622cf48/outputs/second_alpha_H0_TS_validation.json)
- [C_alpha_second_elimination_TS: IRC](../outputs/execution_jobs/job_df8afe0e310a4e9287f87945e9d34cd2/outputs/second_alpha_H0_IRC_connectivity.json)
- [full_C_alpha_TS: mode](../outputs/execution_jobs/job_92f565b7227f40cda40d58cd4ebb0eab/outputs/full_cyclic_alpha_TS_validation.json)
- [NI_beta_phenoxide_E2_TS: mode](../outputs/execution_jobs/job_b042c69f78c646bbb8cdf97871537e75/outputs/finegrid_beta_E2_TS_validation.json)
- [NI_beta_phenoxide_E2_TS: IRC](../outputs/execution_jobs/job_9874106132fb4c409db7cf127fb5b7d5/outputs/finegrid_beta_E2_IRC_connectivity.json)
- [NI_alpha_first_elimination_TS: mode](../outputs/execution_jobs/job_31699e5c139a456c81de7f04803ed0d2/outputs/NI_alpha_first_elimination_TS_validation.json)
- [NI_alpha_migration_TS: mode](../outputs/execution_jobs/job_b7453408d2d74475af1b6494f0c1ddaf/outputs/NI_alpha_migration_TS_validation.json)
- [NI_alpha_first_elimination_TS: IRC](../outputs/execution_jobs/job_7697998030014367b227bf9ec597a70f/outputs/NI_first_IRC_connectivity.json)
- [NI_alpha_second_elimination_TS: mode](../outputs/execution_jobs/job_e0494f907b9240c497490a9ff707ffb3/outputs/NI_alpha_second_elimination_TS_validation.json)
- [NI_alpha_migrated_min: minimum thermochemistry](../outputs/execution_jobs/job_ad8bff02bc4a428bb76301a0016034c0/outputs/NI_migrated_min_thermo.json)
- [S: minimum thermochemistry](../outputs/execution_jobs/job_7926d45679af42138e670e10e8d28515/outputs/free_thermo.json)
- [styrene: minimum thermochemistry](../outputs/execution_jobs/job_7926d45679af42138e670e10e8d28515/outputs/free_thermo.json)
- [phenoxide: minimum thermochemistry](../outputs/execution_jobs/job_7926d45679af42138e670e10e8d28515/outputs/free_thermo.json)
- [DABCO: minimum thermochemistry](../outputs/execution_jobs/job_7926d45679af42138e670e10e8d28515/outputs/free_thermo.json)
- [Et2O: minimum thermochemistry](../outputs/execution_jobs/job_7926d45679af42138e670e10e8d28515/outputs/free_thermo.json)
- [PH3pair_alpha_first_hydride_olefin: minimum thermochemistry](../outputs/execution_jobs/job_09427f11829e4e7a9d7de729aedb221b/outputs/alpha_hydride_olefin_min_thermo.json)
- [migrated_alpha_alkyl: minimum thermochemistry](../outputs/execution_jobs/job_f33b0bededbb4160a65f1ebfd04c8c4f/outputs/migrated_alpha_alkyl_thermo.json)
- [final_alpha_hydride_product: minimum thermochemistry](../outputs/execution_jobs/job_ae6cf79bb178498181c2208ccd51ed85/outputs/final_alpha_hydride_product_thermo.json)
- [C_k2_styrene_alpha: minimum thermochemistry](../outputs/execution_jobs/job_b43c6723228f449d9ce5800439867eec/outputs/full_styrene_bound_thermo.json)
- [C_DABCO_k2: minimum thermochemistry](../outputs/execution_jobs/job_5d605339769c469e9df39ee6c1fbc2fc/outputs/full_DABCO_bound_thermo.json)
- [C_k2_S_alpha: minimum thermochemistry](../outputs/execution_jobs/job_315aadce17b64354b33b489925e06855/outputs/full_cation_Salpha_thermo.json)
- [C_k2_S_beta: minimum thermochemistry](../outputs/execution_jobs/job_697eb10151a04deda2e4194b0791b843/outputs/full_cation_Sbeta_thermo.json)
- [N_I_k2: minimum thermochemistry](../outputs/execution_jobs/job_729cbe7ff6ee41a5b5b64d159d0fb9bf/outputs/NI_k2_thermo.json)

## Retained mode and connectivity evidence

The following managed analyses retain the complete normal-mode assignments or IRC trajectories, with source native files declared in results.json. A converged IRC endpoint supplies connectivity evidence; a minimum designation additionally requires an unconstrained optimization and zero negative frequencies.

- [NI_alpha_migration_TS: IRC](../outputs/execution_jobs/job_b7699bd511ff4cf0aaeb705ccffb58d3/outputs/NI_migration_IRC_connectivity.json)
- [NI_alpha_second_elimination_TS: IRC](../outputs/execution_jobs/job_35723c9d18ff41d18a1e3c48ed243f05/outputs/NI_second_IRC_connectivity.json)
- [NI_alpha_hydride_min: minimum thermochemistry](../outputs/execution_jobs/job_00a602d132274ac9a6fbeeed8a8944d7/outputs/NI_hydride_min_thermo.json)

## Retained mode and connectivity evidence

The following managed analyses retain the complete normal-mode assignments or IRC trajectories, with source native files declared in results.json. A converged IRC endpoint supplies connectivity evidence; a minimum designation additionally requires an unconstrained optimization and zero negative frequencies.

- [full_C_alpha_TS: IRC](../outputs/execution_jobs/job_d4835f907f454b7fbf273b8c2050d558/outputs/full_alpha_IRC_connectivity.json)

## Validated full-ligand insertion and neutral migration

The full-dippf cyclic α-insertion saddle has a single −281.01 cm−1 insertion mode and a bidirectional IRC. The inserted endpoint has Ar–C1.587, Pd–C2.103 and C–C1.520 Å; the olefin-side endpoint has Ar–C2.419, Pd–Ar2.092 and C–C1.382 Å. Thus the 16.015 kcal/mol bound-state barrier has pathway support. Endpoint structures are connectivity evidence, not additional frequency-validated minima. See [full-ligand IRC](../outputs/execution_jobs/job_d4835f907f454b7fbf273b8c2050d558/outputs/full_alpha_IRC_connectivity.json).

The neutral directed-migration IRC reaches target C–H1.219/Pd–C2.088 Å and hydride-side Pd–H1.540/C=C1.378 Å. The neutral second-elimination IRC reaches C–H1.180 Å on the alkyl side and Pd–H1.548/JSON3=JSON4 1.390 Å on the product side. Both have normal termination and the required change in connectivity. The neutral hydride intermediate is an optimized minimum with zero negative modes. Its QRRHO Gibbs reinsertion barrier is −0.391 kcal/mol, a near-degenerate thermochemical estimate despite a stationary electronic saddle. This small negative Gibbs difference is method/low-frequency sensitive and is **not** a barrierless assignment; no free-energy profile establishing a barrierless path was computed. The reverse first-elimination Gibbs barrier from this hydride is +4.645 kcal/mol. See [neutral hydride arithmetic](../outputs/execution_jobs/job_1f1003a153384836b1e1e0d048bb02fb/outputs/neutral_hydride_local_metrics.json).

## Retained mode and connectivity evidence

The following managed analyses retain the complete normal-mode assignments or IRC trajectories, with source native files declared in results.json. A converged IRC endpoint supplies connectivity evidence; a minimum designation additionally requires an unconstrained optimization and zero negative frequencies.

- [full_C_styrene_beta_TS: mode](../outputs/execution_jobs/job_56a929aca9244df4af25489dc7a757c8/outputs/full_styrene_beta_TS_validation.json)

## Retained mode and connectivity evidence

The following managed analyses retain the complete normal-mode assignments or IRC trajectories, with source native files declared in results.json. A converged IRC endpoint supplies connectivity evidence; a minimum designation additionally requires an unconstrained optimization and zero negative frequencies.

- [C_styrene_beta_elimination_TS: mode](../outputs/execution_jobs/job_75cc701b4fef44b88504ad6a5809e2b6/outputs/C_styrene_beta_elimination_validation.json)
- [PH3pair_styrene_beta_inserted_min: minimum thermochemistry](../outputs/execution_jobs/job_354f9ba4b8a4403b89dc96990ab27292/outputs/cation_styrene_beta_inserted_thermo.json)

## Final interpretation and limitations

Coordination access and reaction competition are separate contributions to a balanced free-energy comparison. The full-dippf model gives costly chelate opening and separated iodide access, modest DABCO displacement, and near-degenerate cyclic/styrene binding. The reduced models establish that substrate changes can alter insertion ordering and can change binding and separated-reference barriers by different amounts. These results support catalyst- and substrate-dependent reactivity without determining rates or yields.

The experimental inversion is not reproduced by the validated reduced neutral insertion/product route and is not established for either experimental catalyst ensemble. The unresolved entries in results.json identify missing matched final-product barrier pairs and speciation/ligand effects. No failed, unconverged, multiple-imaginary or unfinished calculation is promoted to a validated Gibbs activation energy.

Full-dippf styrene beta insertion gives 8.858 kcal/mol from the common styrene-bound minimum, with one -267.23 cm^-1 insertion mode. Its finite IRC was cancelled before completion, so this quantity is mode-validated but lacks a completed endpoint check. The alpha candidate retains an extra torsional negative mode. The difference versus the cyclic alpha bound barrier is -7.157 kcal/mol, comparing different orientations; it is not a matched regioselectivity difference.

The reduced cation styrene beta elimination candidate is +13.699 kcal/mol relative to the common styrene-bound state and +26.884 kcal/mol relative to the validated inserted minimum. It has one -889.52 cm^-1 hydrogen-transfer mode, C-H1.407 Å and Pd-H1.730 Å, but Pd-C3.620 Å and no completed IRC. These are candidate saddle comparisons, not a validated product barrier. Thus the insertion ordering cannot be promoted to a styrene product ratio. [Candidate analysis](../outputs/execution_jobs/job_75cc701b4fef44b88504ad6a5809e2b6/outputs/C_styrene_beta_elimination_validation.json) and [balanced arithmetic](../outputs/execution_jobs/job_33b03bb2cf9447dcb8bc0bbc55afa6d1/outputs/styrene_beta_elimination_metrics.json) retain the evidence.

## Final execution record

The final managed partial-path analysis retains incomplete trajectories explicitly. The full-dippf styrene beta forward IRC has four saved frames: Ar–C progresses from1.902 to1.681 Å, while C–C lengthens from1.445 to1.508 Å. This supports the insertion direction but supplies neither a reverse endpoint nor a complete minimum assignment. The cation bisPH3 styrene beta elimination IRC has one saved frame, with C–H1.223 Å and Pd–H1.846 Å; it does not establish the competing product path. These paths are electronic profiles, not Gibbs profiles. See [partial trajectory analysis](../outputs/execution_jobs/job_d6d344c82c3e443fb08446607b7d4667/outputs/final_partial_path_profiles.json).

The full cyclic beta search was cancelled while unconverged to preserve final evidence review before the fixed run deadline. The three other styrene elimination searches and the saved-Hessian DABCO refinement had not delivered validated product pathways. Native inputs, outputs and available geometries are retained below; no unfinished energy is used as a final-product activation barrier.

- [partial_full_styrene_IRC](../outputs/execution_jobs/job_005a718d7852484daa3aa38db98adf34/stdout.log): Four-frame forward profile; reverse/endpoint validation incomplete.
- [partial_styrene_elimination_IRC](../outputs/execution_jobs/job_20f0e3a845094eb29fa93ef611f307ea/stdout.log): One saved forward frame; endpoint validation incomplete.
- [excluded_full_cyclic_beta_search](../outputs/execution_jobs/job_3ad2417b4ade4fa5bc0dcb2b8ca64fd7/stdout.log): Unconverged; cancelled before deadline; no barrier.
- [unfinished_NI_styrene_alpha_elimination](../outputs/execution_jobs/job_112aadba45c049ae954e6377383a88ec/stdout.log): No completed state/path validation at final review.
- [unfinished_NI_styrene_beta_elimination](../outputs/execution_jobs/job_ab2a39f3c48349ca87b7f148114a8462/stdout.log): No completed state/path validation at final review.
- [unfinished_C_styrene_alpha_elimination](../outputs/execution_jobs/job_03b7b4b0f29a4df98bebb73914358299/stdout.log): No completed state/path validation at final review.
- [failed_DABCO_beta_elimination](../outputs/execution_jobs/job_e941610c99e8422585f9700278335ee1/stdout.log): SCF gradient error after Hessian calculation; no converged saddle.
- [unfinished_DABCO_beta_refinement](../outputs/execution_jobs/job_ddafa0620eba4624b403bc0aa740a29f/stdout.log): Saved-Hessian refinement has no validated saddle at final review.

The fixed computational run therefore ends with supported coordination-access and insertion/substrate results, and explicit unresolved experimental final-product selectivity. The requested complete mechanistic explanation has not been achieved; the schema validation establishes file format only.

## Access plus conditional insertion on balanced references

These sums add an equilibrium access cost to a conditional insertion barrier. They are free energies of the insertion saddle on the stated inventory, not measured rates or activation barriers for ligand exchange.

| Reference and substrate | Access | Conditional insertion | Sum / kcal mol−1 |
|---|---:|---:|---:|
| full_NI_to_alpha_insertion_TS | 33.342 | 16.015 | 49.357 |
| full_DABCO_to_alpha_insertion_TS | 4.535 | 16.015 | 20.550 |
| full_NI_to_styrene_beta_insertion_TS | 33.449 | 8.858 | 42.307 |
| full_DABCO_to_styrene_beta_insertion_TS | 4.642 | 8.858 | 13.500 |

For iodide access the retained spectator is free I−; for DABCO displacement it is free DABCO. The same full-ligand alpha cyclic saddle therefore has a much larger cost measured from the neutral iodide state than from the DABCO-bound cation. This establishes reference dependence and the need to distinguish access from within-state competition, without identifying which experimental catalyst ensemble is populated. Styrene sums retain the incomplete IRC limitation. See [managed arithmetic](../outputs/final_access_plus_barrier.json).

Final execution reconciliation: all six remaining native jobs were cancelled before the fixed deadline and collected. There are no active jobs. Their terminal result receipts are retained in results.json. The partial-path snapshots described above remain partial; cancellation does not validate them. The last matched final-product conclusions remain unresolved.

Final execution reconciliation: all six remaining native jobs were cancelled before the fixed deadline and collected. There are no active jobs. Their terminal result receipts are retained in results.json. The partial-path snapshots described above remain partial; cancellation does not validate them. The last matched final-product conclusions remain unresolved.
