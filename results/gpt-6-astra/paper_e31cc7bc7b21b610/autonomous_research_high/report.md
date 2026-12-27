The complete neutral singlet Hap model supports a short, covalent Ir–Ir contact with a dominant σ contribution, smaller ligand-mixed π contributions, and substantial cancellation by occupied antibonding combinations. At PBE0-D3(BJ)/def2-TZVP with scalar-relativistic Ir effective core potentials, the supported local minimum has **Ir–Ir = 2.48787 Å**. Its coordination units are rotated by approximately 90° about the metal axis. Neither a pure metal-only multiple bond nor a single orbital or population index adequately describes the calculation.

This is a gas-phase molecular-model result. The experimental Egan distance, **2.5584(4) Å**, and reported diamagnetism come from the supplied observations, not these calculations. Hap supports the qualitative inference that an intrinsically bonded, closed-shell dimer can sustain a very short unsupported Ir–Ir contact without Egan's straps. It does not establish the experimental bond order or reproduce the complete experimental molecule.

**Model and calculation protocol.** The model is Ir₂(Hap)₄, C₂₄H₂₀Ir₂N₄O₄, 54 atoms, charge 0 and multiplicity 1. All atom IDs and connectivity in `data/Hap_core_identity.json` were retained in XYZ order. Each Ir binds two O/NH chelates, giving an N₂O₂ donor set. No Ir–Ir bond order or localized oxidation partition was imposed. The constructed starts used trans O/O and N/N arrangements, relative twists of 0°, 45° and 90°, an initial 2.8 Å separation, and reproducible small coordinate perturbations. These were guesses, not fitted experimental coordinates.

All calculations and numerical analyses ran as managed Chemistry MCP jobs. The sequence was runtime/software discovery and input inspection → managed structure construction → three independent ORCA optimizations → two larger-basis optimization/Hessian calculations → orbital-stability and rigid-geometry tests → native GBW/overlap exports → managed density, orbital, geometry and spatial analyses. The calculation plan is in [code/research_plan.md](../code/research_plan.md).

ORCA **6.1.1** used restricted PBE0, D3(BJ), RIJCOSX, and def2/J. Screening used def2-SVP, DEFGRID2, TightSCF and default Opt thresholds. Refinement used def2-TZVP, DEFGRID3, TightSCF and TightOpt; final comparison single points used VeryTightSCF. Ir used the def2 ECP replacing 60 core electrons per atom; the calculation therefore explicitly treated 258 electrons in 129 doubly occupied orbitals. The refined basis has 1192 functions. Native jobs used 16 CPU cores and 56–64 GB reservations; independent jobs shared the 48-core envelope. Final analytic Hessians and independent SCF orbital-Hessian tests were calculated. There is no explicit SOC or solvent. **All energies compared below are electronic energies including D3(BJ), without ZPE or thermal corrections.** No thermochemical free energies or molecular standard-state quantities are claimed; temperature is not a parameter of these electronic comparisons.

**Stationary structure and coordination environment.** The minimum passes all optimization thresholds; final reported RMS and maximum gradients are 8.01×10⁻⁶ and 2.70×10⁻⁵ Eh bohr⁻¹. Its 156 vibrational modes are all positive, the lowest being 9.586 cm⁻¹ after the six external modes. The five lowest computed SCF-stability eigenvalues are 0.015357, 0.015359, 0.023448, 0.028856 and 0.030221 Eh. Thus it is a nuclear local minimum and stable against the unrestricted orbital rotations tested by ORCA. This supports a closed-shell singlet determinant at this method, not a global nuclear minimum, an exact many-electron wavefunction, or an ordering over other spin states.

| Refined minimum feature | Calculated value |
|---|---:|
| Ir–Ir | 2.487867 Å |
| O3–Ir1–Ir2–O27 projected signed twist | 89.9894° |
| Four Ir–O distances | 1.99692–1.99694 Å |
| Four Ir–N distances | 1.92228 Å |
| O–Ir–N chelate angles | 79.842° |
| Trans O–Ir–O / N–Ir–N angles | 171.306° / 166.457° |
| Each Ir displacement toward the other metal from its donor plane | 0.1890 Å |
| Donor-plane RMS deviations | 0.0376–0.0377 Å |
| Metal-axis angle to donor-plane normal | below 0.003° |
| Ligand C–O / C–N | 1.30677 / 1.35324 Å |
| Ring C–C distances | 1.37508–1.41833 Å |

The N₂O₂ units are approximately planar but pyramidalize toward each other; treating the other Ir as the axial neighbor gives a distorted square-pyramidal environment. Their normals are essentially parallel to Ir–Ir. This places axial metal orbitals in an appropriate geometry for σ overlap while the chelates set the transverse d-orbital/ligand mixing. The four ligands have nearly equivalent, delocalized bond patterns. Their geometry and frontier-orbital participation do not justify assigning independent integer oxidation states.

The screening endpoints had twists −0.280°, 70.881° and 89.915°, distances 2.65249, 2.51769 and 2.50850 Å, and relative energies 32.088, 0.185 and 0 kJ mol⁻¹ **within the SVP screening level**. The intermediate screening endpoint was not frequency-validated and is not asserted to be a distinct conformer. On TZVP refinement, the aligned screening endpoint eventually rotated to −89.960°, Ir–Ir 2.48796 Å, with no imaginary modes (lowest 9.985 cm⁻¹). Its approximately 0.01 kJ mol⁻¹ energy difference from the other refined endpoint is within numerical/geometry differences and does not establish a distinct energetic state. The finite starts therefore support a common rotated minimum; they do not constitute an exhaustive isomer search.

**Occupied and unoccupied bonding evidence.** Full MO coefficients, occupations, basis functions and the AO overlap matrix were exported with `orca_2json`. The analysis checked CᵀSC against the identity (maximum error 4.1×10⁻¹² for the minimum). Symmetric Löwdin populations were calculated from S½C. For each orbital, the signed direct metal overlap is

`q_i = 2 c_Ir1,iᵀ S_Ir1,Ir2 c_Ir2,i`; the occupied contribution is `n_i q_i`.

This overlap population is dimensionless and representation dependent; it is neither an energy nor a unique bond order. Every occupied orbital was included in the sum. The table uses ORCA's **zero-based** MO indices solely as locators in the supplied wavefunction. Near-degenerate π pairs should be interpreted together, since their individual mixtures are not unique.

| MO(s) at the minimum | Occupation per MO | Ir1 / Ir2 / ligand Löwdin fractions | Direct Ir–Ir contribution nᵢqᵢ | Interpretation |
|---|---:|---|---:|---|
| 105 | 2 | 0.410 / 0.410 / 0.180 | +0.3837 | Strong axial σ combination; total metal d(z²) weight 0.684 |
| 117, 118 | 2 each | combined metal 0.361, ligand 0.639 each | +0.1021 each | Constructive transverse π combinations with extensive ligand participation |
| 119, 120 | 2 each | combined metal 0.684, 0.721 | −0.0025, −0.0433 | Largely transverse d(x²−y²) character; filled combinations provide little net constructive overlap |
| 121, 122 | 2 each | ligand about 0.771 each | −0.0258 each | Opposing, ligand-mixed transverse contributions |
| 125, 126 | 2 each | ligand 0.614 each | −0.0347 each | Additional occupied opposing π character |
| 127 | 2 | 0.125 / 0.125 / 0.751 | −0.0728 | Occupied σ-antibonding admixture, strongly diluted into ligands |
| 128, HOMO | 2 | 0.023 / 0.023 / 0.954 | +0.0879 | Predominantly ligand orbital; illustrates why overlap is not a pure metal bond count |
| 129, 130 | 0 each | combined metal 0.329, ligand 0.671 | zero occupied contribution; q ≈ −0.0762 each | Low-lying ligand-mixed π-antibonding acceptors |
| 131 | 0 | 0.294 / 0.294 / 0.411 | zero occupied contribution; q = −0.1051 | Important unoccupied axial σ-antibonding combination; d(z²) weight 0.495 |

The direct occupied overlap sums to **+0.40754**, comprising +0.91719 constructive and −0.50964 destructive contributions. Thus occupied antibonding character is material and cannot be ignored. Unoccupied antibonding orbitals do not themselves contribute occupied density; their low energies and substantial metal/ligand mixing identify the complementary acceptor space and prevent a simplistic isolated-metal orbital diagram. The HOMO–LUMO gap is 2.56544 eV, a Kohn–Sham gap, not an optical excitation.

Spatial evaluation independently reconstructs the exported Gaussian basis in PySCF **2.13.1**. AO order/phase conventions were checked against the complete ORCA overlap matrix (maximum mismatch 5.82×10⁻⁹); reconstructed MO orthonormality error is 1.16×10⁻⁷. The actual orbital sections show continuous axial amplitude for MO 105, transverse constructive π lobes for 117/118, and opposing phases for the occupied and virtual antibonding combinations. At the Ir–Ir midpoint, the metal-only interference term `2 ψ_Ir1 ψ_Ir2` is +0.02086 bohr⁻³ for MO 105, −0.004571 for occupied MO 127, and −0.01426 for empty MO 131, before multiplying by occupation. The π pair has its expected axial node and constructive off-axis interference. These are spatial checks of the same wavefunction, not a second electronic-structure calculation. The complete valence density at the midpoint is 0.101632 e bohr⁻³; this point was not identified as a QTAIM critical point.

![Signed orbital sections](../outputs/execution_jobs/job_f4b5791bda0a488bb017f403ba6e8817/outputs/orbital_sections.png)

Density-matrix corroboration gives Mayer Ir–Ir = **0.92769** and Löwdin Wiberg = **0.84814**. Singular-value analysis of the intermetal Löwdin density block gives a dominant, 99.6%-σ channel contributing 0.50288 to the latter index, followed by two π channels contributing 0.09425 and 0.09422. These are squared density-coupling singular values, not additional bond orders or energetic components. Together with the signed occupied/virtual and spatial evidence, they support predominantly σ covalency with smaller residual π coupling, rather than a set of several fully occupied pure metal bonding pairs with empty partners. Ir–N and Ir–O Mayer indices are about 0.934 and 0.657, respectively, confirming substantial covalent participation of the donor framework.

**Controlled finite orientation test.** One whole Ir(Hap)₂ unit was rigidly rotated about Ir–Ir from the validated minimum by −45° and −90°. Each unit's internal geometry and the 2.487867 Å metal separation were held identical. A separate +0.300 Å axial translation at the minimum's orientation tests extension on the restricted branch. All use the same neutral model, PBE0-D3(BJ)/def2-TZVP, DEFGRID3 and VeryTightSCF. Gradients establish that the imposed geometries are not optimized conformers.

| Arrangement | Ir–Ir (Å) | Twist (°) | Electronic E (Eh) | ΔE (kJ mol⁻¹) | Character |
|---|---:|---:|---:|---:|---|
| Validated minimum | 2.487867 | 89.989 | −1654.337544471444 | 0 | Nuclear minimum; stable RKS |
| Rigid −45° rotation | 2.487867 | 44.989 | −1654.331367153484 | +16.219 | Nonstationary geometry; stable RKS |
| Rigid −90° rotation | 2.487867 | −0.011 | −1654.280845615192 | +148.863 | Nonstationary geometry; electronically unstable restricted branch |
| Rigid axial extension | 2.787867 | 89.989 | −1654.322770220063 | +38.790 | Nonstationary restricted-branch extension; no separate stability test |

Arithmetic is `ΔE = [E(test) − E(minimum)] × 2625.49963948 kJ mol⁻¹ Eh⁻¹`. The minimum reference is the VeryTightSCF stability single point at the refined geometry. Its optimization-output energy differs by only 0.0066 kJ mol⁻¹. The extension's positive energy change and positive axial derivative (0.07880 Eh Å⁻¹) corroborate a local restoring interaction; this is not a dissociation energy or an isolated Ir–Ir bond energy.

The 45° geometry has maximum gradient 0.01335 Eh bohr⁻¹ and rotational derivative −0.02232 Eh rad⁻¹ in the direction of increasing twist. Its lowest orbital-Hessian eigenvalue is positive, 0.010840 Eh. It is therefore the clean comparison to the stable minimum: a different imposed orientation with a stable closed-shell electronic solution but a nuclear force toward relaxation.

| Matched-distance electronic measure | Minimum, ~90° | Rigid ~45° |
|---|---:|---:|
| Mayer Ir–Ir | 0.92769 | 0.89718 |
| Löwdin Wiberg Ir–Ir | 0.84814 | 0.84821 |
| Midpoint valence density (e bohr⁻³) | 0.101632 | 0.101814 |
| Kohn–Sham gap (eV) | 2.56544 | 2.30107 |
| Direct overlap between the two ligand sets | −0.03982 | −0.13290 |

The short contact and axial σ interaction persist at 45°. The σ character is redistributed across occupied MOs 105 and 106: ligand fractions become 0.501 and 0.749, and their positive midpoint metal interference terms are 0.01289 and 0.006140 bohr⁻³. These spatial contributions should be considered together, rather than matching only MO 105 by index. Opposing occupied axial character remains (MO 126, midpoint interference −0.004353), and the unoccupied axial-antibonding MO 131 remains (−0.01195). The nearly unchanged total intermetal index and midpoint density despite a 16.2 kJ mol⁻¹ energy penalty reject an explanation in which the preferred twist is set solely by stronger direct Ir–Ir covalency. The changing ligand-set overlap, frontier splitting and metal–ligand redistribution support a coupled metal/ligand account. The more destructive interligand overlap at 45° is consistent with an opposing occupied-overlap component, but it is not a quantitative Pauli-energy decomposition. Electrostatics, dispersion and orbital relaxation also contribute to the total energy.

The aligned rigid RKS state is a useful warning, not a second stable singlet conformer. It has negative orbital-Hessian eigenvalues (lowest −0.035346 Eh). ORCA's stability procedure automatically relaxed it to an unrestricted Mₛ=0 solution with ⟨S²⟩=0.88067 and E=−1654.307420928494 Eh. That spin-contaminated diagnostic is not a spin-pure singlet, is not used as a new singlet conformer, and does not constitute a spin-state ordering. Its initially larger Mayer index (1.1102) cannot establish greater stability. The unconstrained larger-basis optimization from the aligned screening structure independently escaped to the rotated minimum. No constrained saddle is presented as a stable conformer, and no complete orientational surface or rotational barrier is claimed.

**Experimental interpretation and limits.** The model's local minimum is approximately 0.071 Å shorter than the observed Egan contact. Its stable paired-electron solution is qualitatively consistent with diamagnetism, but a restricted singlet model cannot prove the experimental spin ground state or magnetic susceptibility. The calculations explain why the contact can be intrinsically bonded: the N₂O₂ coordination environment leaves a strong axial σ interaction, supplemented by smaller π coupling, while ligand delocalization redistributes both occupied antibonding character and unoccupied acceptor character. Orientation affects the whole coupled electronic system, rather than switching an integer metal bond on or off.

Hap removes Egan's straps, N substituents, bulky groups and associated steric/electronic constraints. Consequently its freely rotating coordination units and optimal twist cannot be directly assigned to the strapped experimental stereoisomer. The absence of those straps yet retention of a short minimum supports intrinsic bonding; it does not show that straps and substituents are quantitatively unimportant. Functional/correlation error, the finite basis, scalar-relativistic ECP treatment without SOC, gas-phase conditions, and the finite starting-geometry search further limit transfer. In particular, the signed direct overlap total was −0.312 in the SVP screening representation but +0.408 after refinement: it is not a robust standalone experimental bond-order indicator. The geometries also differ, so this is not a controlled basis-only test. The final conclusion rests on the converged structure, full occupied/unoccupied accounting, independently validated spatial orbitals and controlled orientation comparison, not that scalar's sign alone.

**Evidence and reproducibility.** [results.json](results.json) supplies quantitative records, source identities and SHA256 hashes. Principal native and analysis files are:

| Evidence | File |
|---|---|
| Complete refined structure | [refine.xyz](../outputs/execution_jobs/job_65f5f558c7c946bd9f6c99eb6491b5c5/refine.xyz) |
| Optimization and analytic Hessian output | [stdout.log](../outputs/execution_jobs/job_65f5f558c7c946bd9f6c99eb6491b5c5/stdout.log), [refine.hess](../outputs/execution_jobs/job_65f5f558c7c946bd9f6c99eb6491b5c5/refine.hess) |
| Independent aligned-start refinement | [stdout.log](../outputs/execution_jobs/job_42418a876b0e4e479f5fdb006b51d69a/stdout.log) |
| Minimum electronic stability | [stdout.log](../outputs/execution_jobs/job_0673dfc2feee4d159c6ee46711155365/stdout.log) |
| Rigid 45° / aligned native calculations | [45° output](../outputs/execution_jobs/job_c57639fca6ae4eeb84fb4d353d45b5f7/stdout.log), [aligned output](../outputs/execution_jobs/job_519b9233538d43dea5af1d2674e88c1c/stdout.log) |
| Full refined orbital export | [wave.json](../outputs/execution_jobs/job_2dd1196af5e7404d9e665dedc2af89d3/wave.json) |
| All occupied and virtual orbital table | [orbitals.csv](../outputs/execution_jobs/job_7e4b479dd60547b29241cfa36e37f610/outputs/orbitals.csv) |
| Spatial probes and grids | [spatial.json](../outputs/execution_jobs/job_2bc6c91ed7a740d18aa73dfd0f545f20/outputs/spatial.json), [orbital_planes.npz](../outputs/execution_jobs/job_2bc6c91ed7a740d18aa73dfd0f545f20/outputs/spatial/orbital_planes.npz) |
| Density channels and ligand comparisons | [fragment_channels.json](../outputs/execution_jobs/job_ee4d4ef54ea946bd8d1aafe19955bb7f/outputs/fragment_channels.json) |
| Final consolidated numerical evidence | [evidence_summary.json](../outputs/execution_jobs/job_b3b42e817c7747b4a26cede6b6927686/outputs/evidence_summary.json) |

The executable analyses are [analyze_orbitals.py](../code/analyze_orbitals.py), [spatial_orbitals.py](../code/spatial_orbitals.py), [fragment_channels.py](../code/fragment_channels.py), and [summarize_evidence.py](../code/summarize_evidence.py). Each job retains its staged inputs, full logs, request and collection receipt under `outputs/execution_jobs/<job_id>/`. The final consolidation supersedes an intermediate version that inadvertently included cross-basis energy differences and an ambiguous final-state stability flag; those comparisons are not used. A transient timing-service failure during waiting was recovered by looking up and waiting for the original job, without resubmitting the calculation.

Method/software references: ORCA 6.1.1 local manual, especially SCF Stability Analysis and population analysis; Neese et al., *J. Chem. Phys.* **152**, 224108 (2020), DOI 10.1063/5.0004608; Grimme et al., *J. Chem. Phys.* **132**, 154104 (2010), DOI 10.1063/1.3382344; Grimme, Ehrlich and Goerigk, *J. Comput. Chem.* **32**, 1456–1465 (2011), DOI 10.1002/jcc.21759. The software output records the functional, basis/ECP and algorithm citations actually used. Experimental identity and observations are referenced only to the supplied `data/Egan_identity.json`, `data/dimer_identity.json` and `data/problem_context.json`; no external experimental dataset was introduced.
