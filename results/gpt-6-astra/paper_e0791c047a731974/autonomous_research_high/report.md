**Cy2 has the strongest computed molecular basis for sensitization: selenium participates appreciably in both the hole and electron of its low-lying excited states. A smaller S1–T2 gap does not explain its larger observed triplet yield—Cy2 actually has the largest such separation in the matched calculations.** Its relaxed triplet also lies above rubrene in every tested electronic model. IR780 and Cy1 are close to or below rubrene, with conclusions sensitive to the energy convention. These results support an electronic explanation and conditional energy compatibility, not calculated ISC or energy-transfer rates.

The supplied 7%, 9% and 23% triplet-yield summaries for IR780, Cy1 and Cy2 are experimental context, not values fitted or reproduced by the calculations. The molecules differ in framework as well as heavy-element identity. All calculations use the complete supplied molecules without counterions and continuum chloroform; they do not simulate the full argon-saturated mixture containing 10 μM sensitizer and 1.5 mM rubrene.

The primary state diagram below uses PBE0-D4/def2-SVP minima and spin-adapted TDA with nonequilibrium LR-CPCM chloroform. Every vertical energy is relative to electronic S0 at that molecule's **same S0 minimum**, with S0 defined as 0 eV. T1 and T2 are the first and second triplet roots, not the first and second states in a combined singlet/triplet listing. The separately relaxed gap is a different quantity: `E(T1,Q_T1) − E(S0,Q_S0)` with equilibrium CPCM for both states.

| Molecule | Vertical S1 (eV) | Vertical T1 (eV) | Vertical T2 (eV) | Electronic adiabatic T1 (eV) | Separate ΔZPE (eV) | Electronic + ZPE (eV) |
|---|---:|---:|---:|---:|---:|---:|
| IR780 | 2.138067 | 1.020745 | 2.262207 | 0.970963 | −0.039709 | 0.931254 |
| Cy1 | 2.084597 | 1.010606 | 2.219805 | 0.959664 | −0.045152 | 0.914513 |
| Cy2 | 2.109069 | 1.130258 | 2.293905 | 1.074088 | −0.038261 | 1.035827 |
| Rubrene | 2.413412 | 1.246581 | 2.529064 | 0.975641 | −0.061202 | 0.914438 |

![Computed state energies](../outputs/execution_jobs/job_b8f28098a4f348e9b084914bae241804/outputs/figures/state_energies.png)

The sensitizer S1 roots are bright: oscillator strengths are 3.207, 3.291 and 3.855, respectively. Triplet oscillator strengths are zero in these spin-free electric-dipole calculations. Full-vector NTO analysis gives leading-pair weights of 0.963/0.962/0.966 for S1, about 0.992 for T1, and 0.920/0.934/0.910 for T2. The populations concentrate on the conjugated chromophores, consistent with predominantly valence π-type excitations; these data do not establish a pure orbital label or an El-Sayed-rule rate. T1 is spatially distinguishable from T2. At the S0 geometry, cosine similarity of unrestricted triplet atomic spin populations with TDA hole-plus-electron populations is 0.979/0.979/0.988 for T1 versus 0.898/0.887/0.888 for T2. At the relaxed triplet geometries, the corresponding T1 similarities remain 0.973/0.975/0.985. Together with low spin contamination, this supports correspondence of the optimized triplet to the lowest triplet branch; population similarity is not a wavefunction-overlap proof.

The values are calculated vertical excitations, **not experimental absorption maxima**, and have not been calibrated to an absorption band or the 830 nm pump. Full TDDFT gives S1 energies of 1.918214, 1.880702 and 1.943116 eV, demonstrating significant response-model dependence. The observed emission near 557 nm under 830 nm excitation cannot validate these individual state energies or uniquely establish a sensitization pathway.

The electronic explanation was tested across all three sensitizers. Primary `T2 − S1` separations are 0.124140 eV (IR780), 0.135208 eV (Cy1), and 0.184836 eV (Cy2). T2 is much closer to S1 than T1 in each molecule, but Cy2 has the **largest** separation, also under PBE0/TZVP, B3LYP/TZVP, scalar ZORA and full TDDFT. Thus S1–T2 proximity is a shared possible ingredient, not an explanation of the yield ranking. Moreover, T2 lies above S1 at these geometries: a downhill S1→T2 transition is not established. Vibronic access or geometry-dependent crossings remain hypotheses. The S1–T1 separations, 1.117322/1.073991/0.978811 eV, decrease toward Cy2 and are qualitatively consistent with the observed ordering, but energy gaps alone supply neither couplings nor competition with other decay channels.

The spatial result is more discriminating. The following percentages are summed over all atoms of the indicated element, using complete normalized TDA vectors and symmetric Löwdin populations. Hole and electron percentages each use their own total population of 100%.

| Molecule / element | S1 hole / electron (%) | T1 hole / electron (%) | T2 hole / electron (%) |
|---|---:|---:|---:|
| IR780 / Cl | 0.218 / 2.050 | 0.153 / 2.237 | 4.411 / 2.085 |
| Cy1 / I | 5.393 / 0.903 | 1.197 / 0.515 | 7.521 / 0.601 |
| Cy2 / Se | 16.418 / 10.547 | 12.240 / 10.246 | 17.102 / 10.335 |

![Hole and electron populations on mapped geometries](../outputs/execution_jobs/job_b8f28098a4f348e9b084914bae241804/outputs/figures/state_populations.png)

Cy1 contains two iodine atoms, but their contribution to the electron side of all three states is below 1% at the primary level. Selenium atoms 34 and 35 are part of Cy2's terminal conjugated heterocycles and participate in both sides of the excitations; Cy1 iodines 59 and 60 are peripheral substituents. IR780 is dominated by its C/N chromophore, with little chlorine contribution to S1/T1. This distinguishes **having a heavy atom** from **placing excited-state electronic amplitude on it**. Greater relevant-state amplitude on Se is consistent with more effective internal heavy-atom spin mixing in Cy2. It does not mean an elemental Se atom intrinsically has stronger SOC than iodine, nor does a population percentage equal an SOC matrix element.

This participation contrast survives the explicit all-electron scalar-relativistic test. For ZORA/TZVP, Cy2 Se hole/electron fractions are 15.441/11.057% (S1), 11.422/10.406% (T1), and 16.088/10.671% (T2); Cy1 iodine fractions are 5.011/1.072%, 1.230/0.570%, and 7.027/0.678%. IR780 chlorine remains small in S1/T1. The interpretation therefore does not rest only on counting I/Se atoms or on the primary Se approximation. The framework differences, uncomputed SOC and vibronic couplings, and uncomputed competing decay channels prevent a unique causal attribution or a quantitative prediction of 7%, 9% and 23%. In particular, the supplied summaries lack covariance needed to assign statistical significance to the 7%-versus-9% difference.

For transfer energetics define the signed margin

`M_D = [E_D(T1,Q_T1) − E_D(S0,Q_S0)] − [E_R(T1,Q_T1) − E_R(S0,Q_S0)]`.

For `D(T1) + rubrene(S0) → D(S0) + rubrene(T1)`, the separated-molecule electronic reaction energy is `ΔE_transfer = −M_D`. Thus positive margin means electronically downhill transfer under that definition. Primary arithmetic is 0.970963 − 0.975641 = −0.004678 eV for IR780; 0.959664 − 0.975641 = −0.015977 eV for Cy1; and 1.074088 − 0.975641 = +0.098447 eV for Cy2. Corresponding reaction energies are +0.004678, +0.015977 and −0.098447 eV. These are energy differences between molecular endpoints, not encounter-pair energies, activation barriers or solution free energies.

Matched donor **and acceptor** component energies are essential to assessing these margins. All entries below use the same primary S0/T1 geometries and equilibrium CPCM; only the first row has minima optimized at that exact electronic method. Remaining rows are paired single-point composite sensitivities, with no zero-point or thermal terms.

| Electronic model | IR780 gap | Cy1 gap | Cy2 gap | Rubrene gap | IR780 margin | Cy1 margin | Cy2 margin |
|---|---:|---:|---:|---:|---:|---:|---:|
| PBE0-D4/SVP | 0.970963 | 0.959664 | 1.074088 | 0.975641 | −0.004678 | −0.015977 | +0.098447 |
| PBE0-D4/TZVP | 0.975854 | 0.959023 | 1.085523 | 0.981087 | −0.005234 | −0.022064 | +0.104436 |
| B3LYP-D4/TZVP | 0.986608 | 0.969621 | 1.083032 | 1.023852 | −0.037244 | −0.054231 | +0.059180 |
| PBE0-D4/ZORA-TZVP | 0.977390 | 0.960296 | 1.088511 | 0.981534 | −0.004143 | −0.021237 | +0.106977 |
| wB97X-D3/TZVP | 0.933920 | 0.911419 | 1.102610 | 1.062588 | −0.128669 | −0.151169 | +0.040021 |

All table entries are eV. Relative to primary PBE0, range-separated exchange raises rubrene's gap while lowering IR780/Cy1 gaps; these errors cannot be assumed to cancel. Cy2 and rubrene both rise, but by different amounts, reducing the positive margin to 0.040021 eV. Basis and scalar-relativistic refinements alone make much smaller changes than the functional comparison.

Energy convention also matters. Adding the independently calculated primary harmonic ZPE differences gives margins +0.016816 eV (IR780), +0.000074 eV (Cy1), and +0.121388 eV (Cy2). These are approximate 0–0 comparisons, **not revised electronic gaps**. The Cy1 value is effectively degenerate, not meaningful evidence for a positive physical driving force. The limited second-conformer S0 shifts are −0.006236/ +0.002928/ −0.001731/ −0.000410 eV for IR780/Cy1/Cy2/rubrene; even the IR780 conformational scale is comparable to its primary margin. These local-conformer checks are not a total conformational error bound.

Vertical triplet energies must not be silently substituted for adiabatic gaps. Primary TDA donor-minus-rubrene vertical margins are −0.225836/−0.235975/−0.116323 eV; full TDDFT instead gives +0.102176/+0.091417/+0.252393 eV. Rubrene T1 changes from 1.246581 eV (TDA) to 0.772057 eV (full TDDFT), a much stronger response sensitivity than for the donors. Independent vertical ΔSCF triplets are 1.006145/0.996162/1.124243/1.253841 eV; relaxation lowers them by 0.035181/0.036497/0.050155/0.278200 eV. Rubrene's larger relaxation explains why an adiabatic comparison can differ greatly from a vertical one. The RPA–TDA spread concerns a different observable and is **not** an error bar for the relaxed gap, but it is direct evidence against assuming donor/acceptor model errors cancel.

The donor-specific inference is therefore:

- **IR780:** no resolved downhill electronic margin. The primary −4.68 meV is close to degeneracy, a different convention gives +16.82 meV, and electronic model variants extend to −128.67 meV. Compatibility is conditional; these calculations neither prove efficient transfer nor rule out thermally/vibronically assisted transfer in solution.
- **Cy1:** no resolved downhill margin. Primary electronic −15.98 meV becomes essentially zero with harmonic ZPE, while the range-separated comparison is −151.17 meV. Calling this unambiguously exoergic would be unsupported.
- **Cy2:** the strongest match: positive electronic margin in all five paired models (+40.02 to +106.98 meV), positive primary ZPE margin, and consistently the largest margin of the donors. Its sign is robust **within this tested electronic-model set**, but the smallest 40 meV excess is not protected by a calibrated total donor–acceptor error bound. Physical compatibility is consequently well supported but still conditional, not an unconditional proof of solution exoergicity.

The computed sensitivity interval is not a total error bound. Shared approximate exchange/correlation, single-reference descriptions, fixed geometries in refinements, continuum solvation and omitted explicit interactions can shift donor and rubrene differently beyond the sampled interval. Concentration excess and argon saturation affect encounters and oxygen quenching, but are not supplied by the molecular energy model. Energy compatibility establishes an endpoint thermodynamic prerequisite under a stated convention; it does not establish Dexter coupling, encounter probability, transfer rate, the full upconversion mechanism or efficiency.

All primary optimizations converged with no negative internal vibrational modes. Lowest internal modes (S0/T1, cm⁻¹) are 9.14/9.07 for IR780, 9.33/9.15 for Cy1, 10.57/10.88 for Cy2, and 22.10/20.29 for rubrene. Relaxed triplet ⟨S²⟩ values are 2.011760, 2.011608, 2.008112 and 2.037898; range-separated triplets remain near 2 (rubrene 2.065719). Complete atom counts are 83, 77, 62 and 70. Final stereochemistry, charge, multiplicity, atom order and single-point parent geometries passed explicit checks. These establish local stationary structures and usable spin states, not exact correlated eigenstates or global conformational minima.

Primary electronic total energies (Eh) supply an independently auditable reference for the adiabatic arithmetic:

| Molecule | E(S0,Q_S0) | E(T1,Q_T1) |
|---|---:|---:|
| IR780 | −1964.857431304871 | −1964.821749066101 |
| Cy1 | −2480.604855028610 | −2480.569588013661 |
| Cy2 | −6105.686102296076 | −6105.646630288655 |
| Rubrene | −1614.436814710888 | −1614.400960567197 |

The native primary calculations are linked here; each directory also retains `calc.inp`, `calc.xyz`, `calc.hess`, wavefunction files and execution records.

| Molecule | S0 native output | T1 native output | Primary vertical output |
|---|---|---|---|
| IR780 | [S0](../outputs/execution_jobs/job_1658c29aa81f4937be243724b728a470/stdout.log) | [T1](../outputs/execution_jobs/job_0cfd6853b4624886b5036c2e2f0b9ab1/stdout.log) | [TDA](../outputs/execution_jobs/job_f19febfd05cb48dba2c725ce897895af/stdout.log) |
| Cy1 | [S0](../outputs/execution_jobs/job_af4cb1c5157444e3b150945706c75da4/stdout.log) | [T1](../outputs/execution_jobs/job_f14827cec9ee4049b694209607548bec/stdout.log) | [TDA](../outputs/execution_jobs/job_a82bd9492c1b413b95fb61ee012b87d1/stdout.log) |
| Cy2 | [S0](../outputs/execution_jobs/job_564e8897824e4dca84ebea0ab257eac8/stdout.log) | [T1](../outputs/execution_jobs/job_32029116d03546fc8bc2cdfd0ecc7998/stdout.log) | [TDA](../outputs/execution_jobs/job_250dd6ba5e504d5aba0a31caacb612ae/stdout.log) |
| Rubrene | [S0](../outputs/execution_jobs/job_9fdccce352e045dc9aea231c5c6d088d/stdout.log) | [T1](../outputs/execution_jobs/job_bcefdaac38ff4e8ca4dc16e0aafb026f/stdout.log) | [TDA](../outputs/execution_jobs/job_fe189dbe8f4547f8bfe5ca28de7c13a0/stdout.log) |

The [complete numerical summary](../outputs/execution_jobs/job_b8f28098a4f348e9b084914bae241804/outputs/summary.json), [56 validated native records with hashes](../outputs/execution_jobs/job_b8f28098a4f348e9b084914bae241804/outputs/parsed_final.json), [all comparison tables](../outputs/execution_jobs/job_b8f28098a4f348e9b084914bae241804/outputs/tables.md), and [mapped-atom population CSV](../outputs/execution_jobs/job_b8f28098a4f348e9b084914bae241804/outputs/atom_populations.csv) retain full precision and source identities. Spatial evidence is in [Cy2 primary analysis](../outputs/execution_jobs/job_93f24866ffd441a194120d189ac3f7f3/outputs/ci_pilot.json), [four-dataset analysis](../outputs/execution_jobs/job_69e90e927cb2456797b0cbccdf06e369/outputs/ci_batch.json), and [IR780 ZORA analysis](../outputs/execution_jobs/job_a58ec78dd6114baea47e215c0f7eda39/outputs/ci_ir_zora.json). Executable sources are [geometry construction](../code/build_geometries.py), [native parsing](../code/parse_native.py), [complete-vector analysis](../code/analyze_ci.py), [aggregation and plotting](../code/summarize_results.py), and [structured-report compilation](../code/compile_results.py). Managed request files in each analysis job declare the exact staged inputs and outputs. The structured [results.json](results.json) links native inputs, outputs, geometry files and analyses with SHA256 hashes.

The following methodological details specify the model and reproducibility limits.

The complete supplied molecular graphs were used without counterions: IR780 C36H44ClN2+, Cy1 C34H38ClI2N2+, Cy2 C27H29N2O2Se2+, and neutral rubrene C42H28. Singlet calculations have multiplicity 1 and relaxed triplets multiplicity 3. Coordinates retain ascending input atom IDs. Mapped-SMILES stereochemistry was retained during embedding and checked geometrically after relaxation; the atom tables were not treated as removing stereochemical constraints.

The dependency-ordered workflow was: (1) stereospecific conformer screening; (2) independent S0 optimizations for four molecules, followed by independent T1 optimizations and vertical response calculations; (3) Hessian, spin, identity, energy-reference and electronic-state checks; (4) matched basis, functional, relativistic and response sensitivities; (5) complete-vector spatial analysis and numerical aggregation. Pilot geometries and electronic outputs were reused. Calculations ran as managed ORCA 6.1.1 native jobs; all numerical parsing, population analysis, energy comparisons and figures ran as managed Python analysis jobs.

RDKit 2025.09.5 ETKDGv3 used seed 780, up to 24 embeddings and 0.35 Å pruning. It produced 23 IR780, 21 Cy1, 21 Cy2 and two rubrene conformers. MMFF94 screening was available for IR780, Cy1 and rubrene; Cy2 lacked complete force-field parameters, so its ETKDG geometries proceeded directly to DFT. A second starting S0 conformer was independently optimized for each molecule. This is a limited conformer check, not an exhaustive solution ensemble or proof of a global minimum.

Primary minima and analytic Hessians use PBE0-D4/def2-SVP, RIJCOSX, DEFGRID3, TightSCF and TightOpt, with SCF/geometry iteration limits 400/300. S0 is restricted Kohn–Sham; T1 is unrestricted. Equilibrium CPCM chloroform uses dielectric constant 4.8030 and refractive index 1.4459. Iodine uses the scalar-relativistic def2 ECP replacing 28 core electrons per iodine; primary selenium is all-electron nonrelativistic. Each electronic job used six CPU processes and 20,000 MB reservation (MaxCore 2500 MB per process); independent jobs filled the 48-core envelope.

Vertical states use four singlet and four triplet roots of spin-adapted TDA at each primary S0 minimum, with nonequilibrium LR-CPCM (`CPCMEQ false`). Matched sensitivities use full TDDFT/RPA at PBE0/def2-SVP, PBE0-D4/def2-TZVP, B3LYP-D4/def2-TZVP, and scalar ZORA PBE0-D4/ZORA-def2-TZVP with SARC/J. For iodine the latter explicitly replaces the ECP treatment with all-electron SARC-ZORA-TZVP (`DelECP I`). Paired wB97X-D3/def2-TZVP single points test range-separated exchange; this method uses its native D3(0) correction, not D4. Higher-level paired energies are evaluated on primary minima and are **composite sensitivities**, not separately reoptimized adiabatic gaps at those higher methods.

Electronic adiabatic gaps are `E_UKS(T1,Q_T1) − E_RKS(S0,Q_S0)`, including the method's dispersion contribution and the same equilibrium solvent treatment. Harmonic zero-point differences are reported separately. No thermal energy, entropy or finite-temperature free-energy term is included; the native thermochemistry printout at 298.15 K is not used in the electronic results. The Hartree conversion is 27.211386245988 eV/Eh. ORCA's selected-root TD `FINAL SINGLE POINT ENERGY` contains an excitation contribution: the parser subtracts `DE(CIS)` and independently cross-checks against SCF total energy plus dispersion before reusing the S0 reference.

Spatial populations come from every coefficient of the native restricted TDA `.cis` vectors and canonical orbitals/overlap exported by `orca_2json`. Singular-value decomposition gives hole/electron NTO weights; symmetric Löwdin populations are accumulated by atom and element. The binary layout follows the locally installed TheoDORE 2.5.0 ORCA reader. Validation checks vector normalization, multiplicity/root correspondence, canonical orthonormality, all native printed amplitudes and the native S1 NTO eigenvalues. These are quantitative state populations, not SOC matrix elements. Coordinate projections display the actual optimized geometry and mapped atoms.

An initial NTO pilot incorrectly tested unused zero-padded orbital columns for orthonormality and failed; its corrected active-column analysis passed. Native attempts to request triplet NTO exports still produced singlet files, so those files were not labeled T1/T2. The final triplet population evidence uses the independently validated full CI-vector route. Failed and superseded attempts remain in the evidence records.
