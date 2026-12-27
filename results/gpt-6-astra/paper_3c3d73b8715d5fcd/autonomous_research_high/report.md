The calculated network supports proximal oxidative coupling of the alkene and allene as the shared entry to P1 cycloisomerization and cis-P2 intramolecular [2+2] formation. P1 then requires transfer of a hydrogen from C3 to C6 through a Rh hydride; P2 requires C2–C6 reductive coupling with no hydrogen transfer. **Allowing CO loss from the hydride gives the lowest sampled P1 route.** Its maximum saddle level is **29.44 kcal/mol above M2low**, versus **31.08 kcal/mol for cis-P2** at r2SCAN-3c: P1−P2 = **−1.64 kcal/mol**. Hybrid single-point corrections give a shared-entry maximum of **31.46 kcal/mol for both paths**, and nearly equal post-coupling requirements. The calculations support both connectivities and a CO-dependent competition, but not a robust product ratio or an experimental turnover barrier.

All Cn labels here mean **substrate S atom_id n**, not an assumed literature chemical numbering. S heavy rows 1–10 in the XYZ files correspond to C1,C2,C3,O4,C5,C6,C7,C8,C9,C10. Product-local IDs 1–10 map to S IDs **9,8,10,7,1,2,3,4,5,6**. Thus P2 junction atoms local 6 and 10 are S C2 and C6. Rh is XYZ row25, Cl row26, and carbonyl C/O rows27/28 and29/30. Hydrogen row15 is the transferred H in the connected P1 pathways. The separately constructed lower P1 complexes use the equivalent donor H14; those geometries are not represented as exact IRC endpoints. The target cis identity is supplied evidence, not a prediction of cis/trans selectivity.

The reaction model uses neutral singlet RhCl(CO)n (n=1,2), the explicit C9H14O substrate, and independently modeled neutral singlet [Rh(CO)2Cl]2 with two bridging chlorides and four terminal carbon-bound CO ligands. No oxidation-state assignment changes the specified total charge/spin. Formal oxidative coupling is described as Rh(I)→Rh(III), followed by reductive elimination. All calculations retain Cl. No CO insertion/carbonylation products enter the network.

Organic structures were embedded with RDKit ETKDGv3, MMFF conformer screening, and DFT refinement. Multiple metal coordination/conformer guesses, relaxed bond scans and NEB paths supplied candidate minima and saddles. The selected structures were optimized with ORCA6.1.1 **r2SCAN-3c/TightSCF/SMD(1,4-dioxane)**. Its basis is def2-mTZVPP with def2-mTZVPP/J, D4/gCP and Rh def2-ECP replacing28 core electrons. Final Hessians and chemical mode analysis distinguish minima from one-mode saddles. IRC convergence and step caps are recorded separately; capped endpoints were optimized and checked rather than silently called converged IRCs. Hybrid sensitivity uses **PBE0-D4/def2-TZVP, def2/J, RIJCOSX, DEFGRID3**, same solvent, on r2SCAN geometries. Its composite Gibbs energy is E(PBE0)+G(r2SCAN)−E(r2SCAN); it is not a hybrid geometry/frequency calculation.

Unless explicitly labeled electronic, numerical energies below are Gibbs energies at **298.15K**, with ORCA quasi-RRHO entropy interpolation at100 cm⁻¹ and a separate1 cm⁻¹ frequency-exclusion cutoff. ORCA1atm molecular thermochemistry was converted to1M by +RT ln(RTC°/p°)=+1.894328 kcal/mol **per component**. Dissolved free CO has μCO=G°CO(1M)+RT ln(0.0085)=G°CO(1M)−2.824784 kcal/mol. The r2SCAN value is −113.304317405382 Eh. The hybrid comparison uses its own calculated CO energy.

For a species X containing one substrate, one Rh, one Cl and nCO, define **Ginventory(X)=G°1M(X)+(2−n)μCO**. This conserves S+RhCl+2CO. A dicarbonyl is one component; a monocarbonyl comparison includes one free CO component. The CO-loss saddle still contains both CO molecules in one supermolecule: one remains bound and the other is departing. Its molecular1M correction is applied once; the separated H1+CO endpoint receives two component corrections and the free-CO activity. No free-CO activity correction is added a second time to the saddle.

The common zero is M2low, a low dicarbonyl rhodacycle found by following oxidative coupling. It is a **restricted-network resting candidate**, not an experimentally measured solution resting state. It lies17.04314 kcal/mol below G(S)+½G(dimer); R2 lies19.78641 above M2low and2.74327 above that precursor reference. The half-dimer is a stoichiometric per-Rh thermodynamic reference, not a fractional physical molecule. Therefore a level ΔG above M2low converts to ΔG−19.78641 above R2 and ΔG−17.04314 above S+½dimer. These conversions must not be confused with local barriers from a connected minimum.

In oxidative coupling, C1–C7 forms while C1=C2 and C6=C7 become single bonds, leaving Rh–C2 and Rh–C6 and retaining C7=C8. The initial chelate R2 reaches M2low over OC2. M2low then rearranges through CONF2 to the branch rhodacycle M2. The latter is8.15428 kcal/mol higher, so using M2 as the sole zero would understate the resting-reference requirement for P2 closure by that amount.

| Transformation/saddle | CO in complex | Local reactant | Local ΔG‡ (kcal/mol) | Saddle relative M2low |
|---|---:|---|---:|---:|
| Proximal coupling OC2 | 2 | R2 | 9.65 | 29.44 |
| Conformer change CONF2 | 2 | M2low | 12.29 | 12.29 |
| cis-P2 C–C closure CC2 | 2 | M2 | 22.92 | 31.08 |
| Agostic rearrangement AG2_TS | 2 | M2 | 9.64 | 17.80 |
| β-H elimination BH2 | 2 | AG2 | 3.42 | 10.49 |
| C–H closure CH2 | 2 | H2 | 22.86 | 31.75 |
| Hydride CO loss | 2 total, 1 departing | H2 | 15.20 | 24.10 |
| C–H closure CH1 | 1 (+free CO) | H1 | 12.16 | 27.96 |
| Monocarbonyl conformer CONF1 | 1 (+free CO) | M1 | 18.94 | 31.21 |
| β-H elimination BH1 | 1 (+free CO) | BH1_R | 6.82 | 24.58 |

The connected mono-CO P1 sequence is M1→BH1_R→H1→P1_path, with conformational change, β-H elimination, and C–H reductive elimination. C3–H15 breaks, C2=C3 forms and Rh–H15 appears; Rh–H15 subsequently transfers to C6. The final organic graph is P1, with C1–C7 closure, C2=C3 and exocyclic C7=C8. The all-dicarbonyl alternative is M2→AG2→H2→P1C2_path. AG2 formation is a coordination rearrangement with intact C–H, not β-H elimination; BH2 is the actual cleavage saddle. Opposite-mode endpoint calculations support H2→H1+CO: the bound side relaxes to H2 and the separated hydride to H1, with H15 retained. This connects the dicarbonyl β-H pathway to monocarbonyl C–H closure and avoids the high mono-CO rhodacycle conformational requirement. The loose hydride/CO encounter structure has a residual imaginary mode and is not counted as a minimum.

The P2 sequence M2→CC2→P2C2 forms C2–C6, releases both Rh–C bonds and retains all substrate C–H bonds. Together with C1–C7 already formed, this closes the fused cyclobutane. Accurate RDKit CIP assignment and mapped junction-H geometry checks establish the supplied cis identity, with S,S or its allowed R,R mirror at the two junctions. No trans-P2 ranking is implied.

The initial alternatives were computed as actual one-mode saddles with reaction-mode/endpoint evidence. Their connected local reactants have different coordination, so direct comparison of the local barriers alone is misleading. A common R2/S+RhCl+2CO inventory gives the following comparison.

| Initial mechanism | CO | Local ΔG‡ | Saddle above R2 | Saddle minus proximal OC2 |
|---|---:|---:|---:|---:|
| Proximal oxidative coupling OC2 | 2 | 9.65 | 9.65 | 0.00 |
| Proximal oxidative coupling OC1 | 1 (+CO) | 20.52 | 22.89 | 13.23 |
| Distal C1–C8 coupling D1 | 1 (+CO) | 32.94 | 49.12 | 39.46 |
| Distal C1–C8 coupling D2 | 2 | 52.76 | 55.27 | 45.62 |
| Direct allylic C3–H15 activation | 1 (+CO) | 20.05 | 43.95 | 34.30 |

All values are kcal/mol at the stated conditions. Direct allylic activation reaches an allyl–Rh hydride with the allene unbound. Its exact optimized IRC reactant is alkene-bound and lies43.68669 above M2low. This replaces the lower scan-start conformer as the local reference; the earlier31.73 kcal/mol provisional local value is superseded by20.05. Distal D2 starts from an allene-bound complex with its alkene unbound,22.29285 above M2low. The comparison supports the sampled proximal chelation/coupling mechanism. It does not prove that every possible coordination or spin alternative is excluded. PBE0 corrections preserve the large initial ordering: OC1, D1 and direct allylic saddles are11.58,44.77 and30.55 kcal/mol above OC2, respectively.

Ligand changes are chemically consequential. R2→R1+CO costs2.37 kcal/mol and M2→M1+CO costs4.11 at the specified CO activity, but those reaction free energies are not dissociation barriers. Relaxed Rh–CO electronic profiles have finite maxima and coordination changes: R2 reaches+16.64 and M2+13.30 kcal/mol relative to their scan starts. The hydride scan reaches+16.67 at5Å, and its local maximum refines to the soft one-mode CO-loss saddle. These constrained electronic profiles are not Gibbs activation profiles and do not support a barrierless assignment.

For free products, stoichiometry is S→P1 or S→P2, with no net CO or hydrogen reagent. Using the computed1M energies, ΔG(P1)=[−426.278942175466−(−426.232287185466)]×627.509474=−29.27645 kcal/mol; ΔG(P2)=[−426.277327655466−(−426.232287185466)]×627.509474=−28.26332 kcal/mol. Product-bound complexes and substrate exchange provide a thermodynamic catalytic closure: P2C2+S→P2+R2 and P1_path+S+CO→P1+R2. Their reaction energies must be distinguished from exchange activation barriers. In particular, independently optimized P1 complexes can be deep sinks; favorable exchange thermochemistry does not establish rapid turnover.

Quantitative yields, full solution speciation, explicit-solvent exchange dynamics and carbonylation products are outside the supported inference. The modeled singlet mononuclear conformers are finite samples. Hybrid sensitivity is not a calibrated error interval. A local saddle, a maximum along a selected path, a resting-reference requirement and an experimentally observed rate-limiting step are distinct quantities. No experimental rate-limiting step or product ratio is assigned from this model alone.

The preferred sampled P1 sequence is therefore R2→OC2→M2low→CONF2→M2→AG2_TS→AG2→BH2→H2→COloss_H2_TS→H1+CO→CH1+CO→P1_path+CO. The cis-P2 route is R2→OC2→M2low→CONF2→M2→CC2→P2C2. All names resolve to structures, native inputs, outputs, Hessians and validation in [results.json](results.json); the [state table](state_table.md) links individual native logs. The complete common-inventory energies are in [the managed thermochemistry table](../outputs/execution_jobs/job_b3f5b350277b48e48310b77d5d4c16f4/outputs/states.csv).

| Selected path | Highest r2SCAN saddle | Above M2low | Above R2 | Above S+½dimer |
|---|---|---:|---:|---:|
| P1, CO lost from hydride | OC2 | 29.44 | 9.65 | 12.40 |
| P2, two CO retained | CC2 | 31.08 | 11.29 | 14.03 |
| P1, two CO retained throughout | CH2 | 31.75 | 11.96 | 14.71 |
| P1, CO lost at rhodacycle | CONF1 | 31.21 | 11.42 | 14.16 |
| P1, initial monocarbonyl coupling | OC1 | 42.67 | 22.89 | 25.63 |
| P2, initial monocarbonyl coupling/closure | CC1 | 49.75 | 29.97 | 32.71 |

Units are kcal/mol. The CO-loss-at-rhodacycle row is a maximum of computed intramolecular saddles with an unvalidated exchange barrier; it is not asserted as a fully kinetically validated lower path. The hydride-loss branch has its own computed saddle and endpoint evidence. The distinction between **including initial entry** and **starting after coupling** matters: after M2low has formed, the P1 and P2 requirements are27.96 and31.08, respectively, P1−P2=−3.12. β-H elimination itself is relatively easy (BH2 local3.42), so assigning it the largest activation requirement would be incorrect. At r2SCAN, C–H closure limits the post-coupling P1 route; C–C closure limits P2. The highest shared initial saddle OC2 is only9.65 above its local substrate chelate but29.44 above the lower rhodacycle reference. Its latter value is a reference conversion, not a forward barrier for a reaction starting from M2low.

| Hybrid sensitivity, kcal/mol | P1 hydride-CO-loss route | cis-P2 route | P1−P2 |
|---|---:|---:|---:|
| Maximum including shared initial coupling, above M2low | 31.46 | 31.46 | 0.00 |
| Post-coupling maximum, above M2low | 23.77 | 24.09 | −0.32 |
| Maximum including entry, above R2 | 10.65 | 10.65 | 0.00 |

The hybrid post-coupling P1 maximum is COloss_H2_TS (23.77), just above CH1 (23.40); CC2 is24.09. The CO-loss local requirements are15.20/14.94 for r2SCAN/hybrid, while H2→H1+CO reaction free energies are6.91/5.48. The all-dicarbonyl P1 alternative has a post-coupling CH2 level31.75/30.79, versus CC2 at31.08/24.09: its branch difference changes from+0.68 to+6.70 with the method. This is why omitting the computed hydride ligand-loss alternative would change the mechanistic inference. These values and subtraction orders are retained in [the hydride-route comparison](../outputs/execution_jobs/job_dd15b3fa0fde4f069802b86a09f87ae0/outputs/comparison.json), [the other path comparisons](../outputs/execution_jobs/job_b3f5b350277b48e48310b77d5d4c16f4/outputs/comparisons.json), and [hybrid thermochemistry](../outputs/execution_jobs/job_dd15b3fa0fde4f069802b86a09f87ae0/outputs/thermo.json).

Primary endpoint selection is kept fixed when pairing r2SCAN thermal corrections with hybrid single points. Independent reoptimization provides a reproducibility check: the actual CH2 IRC reactant gives a local22.80 kcal/mol rather than22.86, and the relaxed IRC product gives a reaction−16.97 rather than−16.36. The CO-loss fragment H1 differs by−0.23 kcal/mol from the primary H1 free energy. The latter difference is comparable with the hybrid post-coupling separation0.32, reinforcing the near-degeneracy limitation; it does not change the common saddle energies. These independently calculated differences are included as explicit metrics rather than silently mixing different geometries into the primary comparison.

| Saddle/path | Imaginary frequency, cm⁻¹ | Chemical/connection evidence |
|---|---:|---|
| OC2 | −305.50 | C1–C7 formation; one IRC direction converged, other capped; optimized R2/M2low endpoints |
| CONF2 | −94.60 | M2low↔M2; one direction capped, both endpoints optimized and mapped |
| CC2 | −334.23 | C2–C6 closure; both IRC directions converged; cis-P2 assignment |
| BH1 / BH2 | −678.17 / −436.66 | C3–H15 cleavage; both IRC directions converged for each |
| CH1 | −651.05 | C6–H15 mode; both IRC directions converged and minima optimized |
| CH2 | −803.37 | C6–H15 mode; both IRC directions capped; H2 and P1 endpoints optimized, soft mode removed |
| CONF1 | −360.74 | Rhodacycle conformational connection; capped IRC, optimized matching endpoints |
| D1 / D2 | −233.86 / −418.19 | Distal C1–C8 mode; D1 both IRC directions converged, D2 capped; endpoints optimized |
| Allylic activation | −650.26 | C3–H15 mode; one IRC direction capped; alkene-bound reactant and hydride minima optimized |
| Hydride CO loss | −45.89 | Dominant Rh25–C29 separation; opposite displacements, H2 bound-side minimum and H1 separated fragment |

Final frequency blocks, including all negative frequencies rather than only a thresholded count, were audited. Frequency-only jobs are linked to their converged parent optimizations. Failed input/symmetry attempts and residual-soft-mode structures remain in the workspace but are excluded as quantitative minima. [Native provenance audit](../outputs/execution_jobs/job_1a69ac0634db4b738abbc24b850d885d/outputs/audit.json) and [mode/hybrid audit](../outputs/execution_jobs/job_e73a56be6e3b42c79f3c5642ac5b8162/outputs/audit.json) report no unresolved provenance issues for the selected43-state registry. The full [CH2 path audit](../outputs/execution_jobs/job_b884a97facb84bbf8065654306c812c1/outputs/paths.json) retains its141-frame combined path and explicitly records two iteration caps.

The hydride connection checks retain more detail than an endpoint label: [bound-side H2 comparison](../outputs/execution_jobs/job_7f619a3a9e7f4aecaf2fce2e6f01af6d/outputs/comparison.json) gives0.0084Å heavy RMSD; [separated-side H1 comparison](../outputs/execution_jobs/job_7e14174328c3479ab0676274fc0deb09/outputs/comparison.json) gives0.0116Å all-atom RMSD after only a C9 methyl-H permutation, with H15 fixed and displaced by0.0073Å. The [CO-loss mode analysis](../outputs/execution_jobs/job_cb38a9b438124b158b3cfcff343088d9/outputs/validation.json) shows the dominant Rh–CO distance derivative−0.569 along the normalized imaginary mode. [Hydride scan](../outputs/execution_jobs/job_bb71f458dbfb43f0a5eef1ab5d2b8c36/outputs/profiles.json) and [other CO scans](../outputs/execution_jobs/job_fc528a82473e40cba62f2d8a93f58081/outputs/profiles.json) preserve the finite electronic profiles.

The completed [hydride CO-loss IRC](../outputs/execution_jobs/job_31413edb12ce4b899d90b59e7c5518ae/stdout.log) converged in **both directions**, with no step cap. Its [managed path audit](../outputs/execution_jobs/job_2e386d17797141a9b94e023d35762e8a/outputs/paths.json) retains73 combined frames; [endpoint analysis](../outputs/execution_jobs/job_ecc9bf42377b4a13a04bf9a4c56a14d6/outputs/validation.json) gives Rh–CO2.033Å on the bound side and3.723Å on the departing side, while Rh–H stays1.565/1.534Å. This supplements the independently validated H2/H1 endpoint work. The departing IRC endpoint is an encounter geometry, not an assertion of a fully separated minimum. The remaining separation is represented by the computed dissociation profile and independently optimized components; solvent diffusion/recapture and a rigorous variational free-energy treatment of this loose coordinate remain outside the model. Consequently the15.20 kcal/mol value is the local free-energy requirement for the located CO-loss saddle, not a measured CO escape rate.

The thermodynamic regeneration expressions give ΔG(P2C2+S→P2+R2)=−31.61 kcal/mol, ΔG(P1_path+S+CO→P1+R2)=−34.60, and ΔG(P1C2_path+S→P1+R2)=−2.02. Each is calculated as the sum of product-component Gibbs energies minus reactant-component energies, with μCO for the consumed free CO in the monocarbonyl expression. Bare dissociation from the independently constructed P1C2 complex costs38.12 kcal/mol, illustrating why favorable substrate exchange cannot justify an assumption of rapid bare-product release. These expressions close the catalytic **stoichiometry and thermodynamics**; exchange kinetics remain explicitly unresolved.

The [structured results](results.json) contain43 states,301 computed metrics,8 claims and118 evidence records. Both exact required files are nonempty and pass the public submission schema. An independent managed [final reference audit](../outputs/execution_jobs/job_7a167143715e437a9bfd346dee3e1de3/outputs/audit.json) checks native inputs, outputs, geometries and claim/metric links; output-format validity is distinct from the chemical limitations stated above.
