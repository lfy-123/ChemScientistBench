The intact anion has **distinct same-handed and opposite-handed ligand arrangements, with nearly degenerate sampled gas-phase free energies and a modest environment-dependent preference—not a robust prediction of exclusive or strongly predominant population**. Exact mirror partners remain equivalent in the achiral molecular models. At 298 K, accounting for the validated rotational symmetry, the best sampled opposite-handed minimum is 0.52 kJ/mol above the same-handed minimum with B97-3c quasi-RRHO thermochemistry. Substitution of r2SCAN-3c energies gives −0.09 kJ/mol in gas and +2.15 kJ/mol with illustrative SMD dichloromethane. The corresponding common symmetry-one gaps are +2.24, +1.62 and +3.86 kJ/mol. These small differences cannot establish an absolute solution population.

The experimental salt contains same-handed anions, but its centrosymmetric C 2/c crystal contains both mirror forms equally. Intramolecular same-handedness therefore does not imply enantiopurity. The counterion and lattice are distinct from the isolated-anion thermodynamic model.

**Candidate definitions and recovery of the experimental structure**

Inputs are `data/inputs/system.json`, `data/inputs/crystal_structures/index.json` and `data/inputs/crystal_structures/structure_03.cif`. All eight supplied space-group operations were applied to the fractional coordinates; duplicate special-position sites were removed and periodic covalent/coordination connectivity used to unwrap full components. The asymmetric unit was never treated as a complete dimer. The mapping of every atom to its CIF label and symmetry operation is retained in `outputs/execution_jobs/job_0f26d2b8edc74fde82de76ca74feb375/outputs/crystal_identity.json`; expanded component and environment evidence is in `outputs/execution_jobs/job_0752cbf30df54ccf8d2fe7ed08615f29/outputs/crystal_environment.json`.

The unit cell contains four complete C72H56Cl5P4Ru2 anions. Each ligand is the unsubstituted C36H28P2 BIPHEP, not BINAP or a substituted ligand. Each Ru has two phosphorus donors, one terminal chloride and three shared chlorides. The target is charge −1 with two formal Ru(II) centers; low-spin closed-shell singlet electronic structure was assumed.

Signed C1–C2–C7–C8 backbone torsions in the crystal are (+72.781°, +72.781°) for two anions and (−72.781°, −72.781°) for two others. The twofold operation generates the second ligand with the same sign; inversion generates the opposite molecular enantiomer. These signs define the coordinate convention, not absolute R/S assignments.

A complete ligand was reflected through its P–Ru–P plane to reverse its axial handedness while fixing its two phosphorus anchors. The whole-anion spatial inversion supplies the other same-handed enantiomer. Thus ++/−− and +−/−+ arrangements are included as relative-handedness classes and mirror constructions. Same/opposite axial handedness is not a full classification of metal-core and phenyl conformational stereochemistry. In particular, opposite ligand signs do not by themselves prove that the entire anion is meso.

**Dependency-ordered calculation sequence**

1. **Screening:** construct crystal-derived same-handed, its exact spatial inverse, and reflected opposite-handed starts; optimize in gas with xTB 6.7.1, GFN2-xTB, charge −1, UHF 0, tight optimization, SCC accuracy 0.2, maximum 500 SCC iterations, electronic smearing 298 K and eight threads. Add two deterministic phenyl-rotation seeds in each class (seed 2918; ±40° rotations around P–C attachments), excluding the pilot starts from this second stage. Seven xTB optimizations were executed.
2. **Refinement:** reuse the crystal-derived same/opposite endpoints and the lowest screened alternative in each class for four independent ORCA 6.1.1 B97-3c Opt Freq jobs. B97-3c uses its prescribed modified triple-zeta def2-mTZVP basis, Ru def2 ECP, D3(BJ)/ATM dispersion and short-range correction. TightSCF, TightOpt, DefGrid3, SCF MaxIter 300, geometry MaxIter 250, PAL16 and maxcore 3000 MiB were specified. Native deck: `code/b97_optfreq.inp`.
3. **Validation:** check normal termination, SCF/optimization convergence, final Hessians, charge/spin, complete atom order, relative torsions, original organic bonds and all Ru–P/Ru–Cl attachments. Test a known crystal-derived C2 permutation explicitly. Perform r2SCAN-3c single points with its prescribed def2-mTZVPP/D4/gCP model on the B97 geometries, in gas and with SMD dichloromethane. The competitive alternative was included after its frequency job completed. Also calculate an exactly inverted same-handed geometry as a parity control. No r2SCAN geometry optimization is implied.
4. **Final analysis:** use managed NumPy programs to parse complete logs/Hessians, calculate conditional Boltzmann ratios, assess frequency-entropy and symmetry sensitivity, and examine contact/core geometry. Compare neutral frozen BIPHEP fragments as a deformation diagnostic. No counterion quantum calculation was performed.

All scientific code ran through `submit_analysis_program` in the explicitly selected core runtime with declared inputs/outputs and JobContext. All quantum chemistry used `submit_native_job`, not shell-launched computation. No predefined numerical Action was executed; the native interface was selected to retain the combined optimization/frequency input and complete native thermochemistry evidence. Independent native jobs were submitted before event-based waiting.

**Screening result and why the comparison was expanded**

The initial xTB pair favored the same-handed form by 4.062 kJ/mol in electronic energy. Phenyl reorientation found an opposite-handed conformer 4.273 kJ/mol below the best screened same-handed conformer. Therefore the screening ranking was not accepted as a thermodynamic answer. Four DFT refinements were needed to test that conformational sensitivity. Full screen: `outputs/execution_jobs/job_254825f1797547e08a436422274aef2a/outputs/screen_ensemble.json`; construction and analysis programs: `code/build_candidates.py`, `code/analyze_screen.py` and `code/screen_ensemble.py`.

**Validated DFT minima and free energies**

All four DFT calculations terminated normally and converged. Every endpoint contains 139 atoms with the expected composition, two intact C36H28P2 ligands, all 154 original bond connections, eight Ru–Cl links (three bridges and two terminal chlorides) and four Ru–P links. No original bond exceeds the explicitly stated audit cutoffs. Each Hessian contains 417 modes, with six external modes projected to zero and 411 positive internal vibrations; none has an imaginary internal mode. The lowest internal frequencies range from 11.81 to 14.61 cm⁻¹. This establishes local minima within the selected singlet model, not a global search or an interconversion path.

| State / native job | Relative handedness | Electronic energy / Eh | ORCA 298 K G / Eh | Relative G / kJ mol⁻¹ |
|---|---|---:|---:|---:|
| homo / job_6045c7791dba414e89ed5d5e44d2be08 | same | −6632.833121086613 | −6631.87912808 | 0.000 |
| homo_phenyl1 / job_cb922a8d2fe544a8bc331038836c43cb | same | −6632.830548295685 | −6631.87631012 | 7.399 |
| hetero / job_f14c69dafa91416e9adf5fc719a80c90 | opposite | −6632.827607893266 | −6631.87319848 | 15.568 |
| hetero_phenyl1 / job_d1c05f5bdaa242c09d408f569d9c213a | opposite | −6632.832674414493 | −6631.87827562 | 2.238 |

Thermodynamic convention: ideal-gas standard pressure 1 atm, 298.00 K; unscaled frequencies; ORCA's Grimme quasi-RRHO entropy with reference frequency 100 cm⁻¹, its printed vibrational cutoff 1 cm⁻¹, and reported rotational symmetry number one. No solvent/counterion/lattice is present in these optimization/frequency calculations. Translational standard-state corrections common to a one-anion-to-one-anion isomerization cancel.

The isomerization comparison is A_same⁻ ⇌ A_opposite⁻, with no atoms or charge exchanged. For the best pair:
`ΔG = [−6631.87827562 − (−6631.87912808)] Eh × 2625.499639 kJ mol⁻¹ Eh⁻¹ = +2.238 kJ/mol`.
The analogous electronic difference is +1.173 kJ/mol. Both must be distinguished from the +15.568 kJ/mol gap for the less favorable opposite-handed conformer.

Full thermochemistry and identities: `outputs/execution_jobs/job_4eb9444b3565403dbd1b0414af9c3e9c/outputs/dft_final_thermo.json` and `outputs/execution_jobs/job_166f5e4b646d4ea4ab201e1c12ce41e1/outputs/final_identity_audit.json`. For each native job named in the table, input, final geometry, Hessian, log, request and collection receipt are under `outputs/execution_jobs/<job_id>/` as `input.inp`, `input.xyz`, `input.hess`, `stdout.log`, `request.json` and `collection.json`.

**Equilibrium implications and uncertainty**

The exact equilibrium relation for a specified finite set is
`Z_class = Σ_i (g_i/σ_i) exp[−G_i(σ=1)/(RT)]`,
with class ratios given by partition-function ratios. Here g counts independently established enantiomer/conformer basins, while σ is proper rotational symmetry. A relabeling or simple exchange of identical ligand sites is not automatically another physical state. Enantiomer and conformational multiplicities must not be counted twice.

For equal effective weights and the lowest pair with σ=1, `p_opposite/p_same = exp(−ΔG/RT)`, where RT = 2.47771 kJ/mol at 298 K.

| Energy/thermal model | Best-pair ΔG, σ=1 / kJ mol⁻¹ | Conditional same fraction, σ=1 | ΔG with σ_same=2, σ_opposite=1 / kJ mol⁻¹ | Conditional same fraction with that symmetry |
|---|---:|---:|---:|---:|
| B97-3c QRRHO | 2.238 | 0.712 | 0.521 | 0.552 |
| r2SCAN-3c gas energies + B97 thermal correction | 1.624 | 0.658 | −0.094 | 0.491 |
| r2SCAN-3c SMD(DCM) energies + B97 thermal correction | 3.864 | 0.826 | 2.146 | 0.704 |

These are conditional pair illustrations, **not measured or absolute solution fractions**. The explicit C2 exchange fits the lowest same-handed geometry to 0.00157 Å heavy-atom RMSD (0.00211 Å including H). A complete core-anchor isometry test validates proper symmetry number two for that conformer and one for each of the other three, despite ORCA reporting C1 for all. It tests every possible Ru-pair ordering, image of a chosen bridge chloride and determinant, then checks element/graph-preserving assignments at 0.02 Å maximum displacement. No improper symmetry is found in any of the four molecular conformers: the opposite-handed candidates are chiral whole conformations, rather than meso molecules at these minima. Each has an equal-energy mirror partner; this common factor of two cancels between matched conformer classes. The rotational correction increases the lowest same-handed G by RT ln 2 = 1.71742 kJ/mol, so the symmetry-aware columns are the preferred finite-model comparisons. Additional g_opposite/g_same = 0.5, 1 and 2 values in the equilibrium output are sensitivity scenarios for uncounted basins, not alternative established enantiomer counts. Complete symmetry evidence: `outputs/execution_jobs/job_3bdad1c0d77c457a96b3622f43820e8b/outputs/anchor_symmetry.json`, generated by `code/anchor_symmetry.py`.

The limited B97 four-conformer partition sum gives opposite/same ratios 0.388 with all σ=1 and 0.740 with σ=2 for the lowest same-handed form and σ=1 for the other sampled minima, before any additional enantiomer multiplicity. This is not an exhaustive conformer ensemble. An independent harmonic entropy treatment gives best-pair gaps of 3.046 kJ/mol; imposing 50 and 100 cm⁻¹ entropy floors gives 2.805 and 2.151 kJ/mol. Thus low-mode treatment is material on this scale.

The SMD calculation is an explicitly chosen dielectric/cavity sensitivity check on gas geometries. Dichloromethane is illustrative; it is not a supplied experimental solution condition. Frequencies and geometries were not recalculated in solvent. Electronic-state uncertainty, missing conformers and method error remain. The result supports a weak molecular tendency under common conventions and substantial accessibility of both classes, not robust diastereoselectivity. It also does not establish literal equality: different diastereomeric classes have no symmetry requirement to be degenerate.

The exact spatial inverse of the same-handed DFT geometry differs by −0.000469 kJ/mol at r2SCAN-3c, consistent with integration noise. Earlier independently optimized xTB mirror starts differed by 0.026 kJ/mol because their optimized conformations/numerics were not identical. Exact parity equivalence in these achiral models is the relevant statement; neither result predicts an enantiomeric excess.

Equilibrium arithmetic, all single-point energies and scenarios: `outputs/execution_jobs/job_59b7518f25324dbe9dc0dee71a795695/outputs/equilibrium.json`. Explicit C2 test: `outputs/execution_jobs/job_6549eed39a804e85bc8b829d729c8e76/outputs/explicit_C2_final.json`. A separate RDKit enumeration reached its 100000-automorphism cap and missed the known C2 exchange; its RMSD and symmetry counts are inconclusive and are preserved at `outputs/execution_jobs/job_ec74993f2a8b4036bbd7029fb2b0baac/outputs/molecular_symmetry.json`. The later complete core-anchor test supersedes that enumeration for rigid molecular symmetry.

**Molecular explanation: compensation rather than one favored contact**

Contact analysis used actual final geometries and retained the complete atom mapping. Interligand CH–aryl candidates were filtered using H–centroid ≤3.3 Å, C–H–centroid ≥120°, lateral offset ≤1.7 Å and H–plane height ≥1.7 Å. All candidates below 4 Å are retained in the output so the filter can be reassessed. Parallel aryl stacking was separately screened by plane angle <30°, height between 3 and 4.2 Å and lateral displacement <2.5 Å.

Both best minima have two CH–aryl contacts under this definition. The same-handed H–centroid distances are 3.237/3.241 Å with C–H–centroid angles 144.82/144.64°. The competitive opposite-handed form has 2.805/2.974 Å and 127.48/134.60°. Neither shows a parallel stack by the stated filter. Shortest interligand H···H approaches are 2.311 Å in the same-handed form and 2.177 Å in the opposite-handed form. These geometries are consistent with different phenyl accommodation and competing close contacts. Distances alone neither prove a repulsive energy nor quantify a CH–π attraction.

The same-handed backbone relaxes to approximately +62.52°/+62.52°; core Ru···Ru distances are 3.323 Å versus 3.356 Å in the best opposite-handed form. P–Ru–P bite angles are 93.50°/93.51° versus 93.06°/92.28°. Three Ru–Cl–Ru angles are 85.07°/82.92°/82.91° versus 86.23°/82.94°/84.71°. The change is distributed across ligand and core geometry, not loss of a bridge.

A further electronic diagnostic extracted each neutral singlet BIPHEP **without relaxation** from each best anion geometry. The sum is −4141.212543853386 Eh for the same-handed geometry and −4141.209734028653 Eh for the opposite-handed geometry, a +7.377 kJ/mol difference. This supports a higher internal ligand deformation/conformational energy in the latter geometry. It is a comparative frozen-fragment quantity; there is no optimized free-ligand zero and no counterpoise/core-fragment decomposition. It is not the energy of a particular CH–π interaction or an absolute strain/binding energy.

Conversely, the total B97 dispersion correction is 9.723 kJ/mol more favorable in the best opposite-handed anion. That term includes the whole molecule, rather than only interligand aromatic contacts. Its favorable sign cannot explain a same-handed total-energy preference by itself. The supported interpretation is that close-contact/dispersion gains compensate a less favorable deformation and other electronic/core contributions, leaving a small net difference. No unique steric, electrostatic or aromatic interaction energy is claimed.

Evidence: `outputs/execution_jobs/job_52edc82b80174406b5ec16643869b463/outputs/contacts_final.json`, `outputs/execution_jobs/job_dc4c7e45d5644fde957c83416cc08d8c/outputs/core_geometry_best.json`, `outputs/execution_jobs/job_34c9982de4d841d688185e7a6f71015a/outputs/frozen_ligand_best_comparison.json` and the dispersion diagnostics in `outputs/execution_jobs/job_59b7518f25324dbe9dc0dee71a795695/outputs/equilibrium.json`. The +11.478 kJ/mol frozen-ligand difference mentioned in the preliminary investigation applies to the higher opposite-handed conformer; the final best-pair diagnostic is +7.377 kJ/mol.

**Relationship to the observed salt**

The measured CIF temperature is 183.1 K, not 298 K. The crystal contains a racemic pair of same-handed molecular configurations through inversion symmetry; the structure establishes their presence, not a molecular free-energy ranking. Equal mirror multiplicity in this centrosymmetric phase is distinct from the molecular same/opposite-handed class ratio and from enantiomeric composition of an arbitrary bulk solution or other crystal phase.

The supplied moiety/index assigns one diethylammonium per monoanion. Its resolved N–H sites show terminal chloride contacts: H···Cl3 = 2.418 Å, N···Cl3 = 3.209 Å and N–H···Cl3 = 161.38°. More oblique bridge-Cl approaches are listed as geometry, not promoted to strong hydrogen bonds. The cation is only partly hydrogen-resolved (C4NH2 sites); missing carbon-bound H atoms were not invented. Despite the reported four ether molecules in the formula, no O/ether coordinate components are resolved in the supplied file. These are documented input limits, not missing atoms in the computational anion.

Counterion hydrogen bonding, electrostatics, packing, unresolved solvent and the lower experimental temperature can affect crystal selection. The isolated-anion model is compatible with the observed same-handed form being viable and low in energy, but cannot quantitatively explain lattice selection or infer a solution equilibrium from that crystal. No lattice, ion-pair or counterion quantum energy was calculated.

**Scope, provenance and stopping assessment**

The required stereochemical classes were built and tested; conformer sensitivity materially changed the answer; every DFT endpoint was checked as an intact minimum; conditional equilibrium, molecular contact/deformation evidence and crystal symmetry were evaluated. The supported outcome is a weak and uncertain relative-handedness preference in the finite molecular model, with enantiomer equivalence and a racemic same-handed experimental crystal. A definitive environment-independent predominant population remains unresolved and is not claimed. Interconversion barriers, ligand exchange, catalysis, exhaustive search and quantitative packing are outside scope.

No quantum job failed. The capped graph-symmetry attempt is the principal inconclusive computational branch and is retained. The native request, collection, stdout/stderr and input files remain in their original execution-job directories. `report/results.json` supplies the complete evidence index and links conclusions to investigations. Analysis programs are under `code/`; no evidence is replaced by a supplied observation or an unexecuted plan.

Resources: seven xTB screens used eight threads each and approximately 58–130 s each. The four PAL16 B97 optimization/frequency runs took 42113, 40868, 47916 and 41275 s respectively (native collections retain measured CPU/memory use). Most r2SCAN single points used PAL8 with 30000 MiB reservations; the last two reserved 16 cores/60000 MiB but retained PAL8, so their actual parallelism was eight. Frozen-ligand jobs used PAL4/12000 MiB. Concurrent reservations remained within 48 cores/204800 MiB; no GPU was used. The full per-job resource evidence is in the corresponding collection and request records.

