WG-1’s separated absorption and fluorescence bands are consistent with excitation of its conjugated donor–indolium system followed by substantial structural and electronic relaxation before emission. The calculations establish this relationship in an ethanediol continuum, but **do not uniquely assign the experimental emitting state or reproduce its wavelengths quantitatively**. The two tested functionals disagree strongly about the relative energy of the two donor channels. Neither the calculated dielectric response nor the existence of flexible bonds establishes viscosity restriction, aggregation-induced emission, or a twisted-state mechanism.

The primary full TD-CAM-B3LYP/def2-SVP model gives a dominant vertical solution absorption of **2.671460 eV (464.1 nm, oscillator strength 2.10285)** and a bright relaxed S1–S0 gap of **2.057091 eV (602.7 nm, oscillator-strength magnitude 2.10392)**. Their separation is **0.614369 eV (4955 cm⁻¹)**. These are calculated electronic transitions. The supplied **582/710 nm glycerol** bands correspond to a smaller separation, **0.38406 eV (3098 cm⁻¹)**, and concern a different solvent. Similar wavelength separations alone would not establish agreement because wavelength is nonlinear in energy.

**Models and calculation sequence.** The supplied E isomeric graph was retained as C56H50N3+, charge +1, multiplicity 1, with 109 explicit atoms and 406 electrons. Iodide was excluded as requested. RDKit 2025.09.5 generated 16 ETKDGv3 conformers (seed 61031), all converged under MMFF94s with a 2000-iteration limit. The lowest screened seed was reused for independent vacuum and ethanediol S0 optimization; this is a starting-conformer screen, not a thermodynamic ensemble. The [identity and atom map](../outputs/execution_jobs/job_7273644e5dd24e4d9c15ac7828e59879/outputs/wg1_identity.json) and [screened structures](../outputs/execution_jobs/job_7273644e5dd24e4d9c15ac7828e59879/outputs/wg1_screen.sdf) preserve the graph and ordering.

ORCA 6.1.1 supplied all quantum calculations through managed native jobs. Primary settings were CAM-B3LYP/def2-SVP, RIJCOSX/def2-J, DEFGRID2, TightSCF, and TightOpt. Full singlet TDDFT was used explicitly (`TDA false`), normally with ten spectral roots and five roots during S1 optimization. `FollowIRoot true` tracked the solution S1; all recorded tracking updates retained root 1. Ethanediol was approximated by custom CPCM with static dielectric 37.7 and refractive index 1.4318, nominal ambient constants. No explicit solvent, solvent viscosity, ion pairing, or aggregate was included. Non-equilibrium LR-CPCM (`CPCMEQ false`) was used for absorption and equilibrium LR-CPCM (`true`) for excited-state optimization and the relaxed emission estimate. Electronic optimizations have no thermal ensemble; ORCA’s S0 thermochemical output used 298.15 K, but no thermal or zero-point correction enters the reported gaps.

After the independent S0 calculations, their geometries unlocked absorption and native natural-transition-orbital (NTO) calculations. S1 relaxation then unlocked independent final-state spectra, relaxed-density analysis and the four-point energy cycle. Cross-environment single points at fixed S0 geometry separated direct dielectric and geometry effects. Validation included both S0 analytic Hessians, a larger def2-TZVP solution absorption calculation, B3LYP spectra and solution relaxation, and an excited-state curvature investigation. All numerical parsing, NTO population analysis, arithmetic and plotting ran as managed analysis programs under `code/`; shell operations only handled files and text. The complete source-log mapping is in [summary_config_final.json](../code/summary_config_final.json), with parsed values in the [final summary](../outputs/execution_jobs/job_37c9f9d21e894c4ab044dc518afc4cac/outputs/summary.json).

**Absorption states and environment comparison.** The first two CAM-B3LYP states account for the principal low-energy vacuum response. The solution response is dominated by S1; higher transitions are listed in the complete [transition table](../outputs/execution_jobs/job_28dcc75cb8ba4b86b47e503352a02ec2/outputs/transitions.csv).

| Model and geometry | Local root | Energy / eV | Wavelength / nm | Oscillator strength |
|---|---:|---:|---:|---:|
| CAM-B3LYP, vacuum S0 | 1 | 2.422873 | 511.7 | 1.48687 |
| CAM-B3LYP, vacuum S0 | 2 | 2.764261 | 448.5 | 0.65704 |
| CAM-B3LYP, ethanediol S0 | 1 | 2.671460 | 464.1 | 2.10285 |
| CAM-B3LYP, ethanediol S0 | 2 | 3.492289 | 355.0 | 0.15060 |
| B3LYP, vacuum CAM S0 geometry | 1 | 1.122732 | 1104.3 | 0.25270 |
| B3LYP, vacuum CAM S0 geometry | 2 | 2.215272 | 559.7 | 1.48368 |
| B3LYP, own ethanediol S0 geometry | 1 | 1.945294 | 637.4 | 0.86360 |
| B3LYP, own ethanediol S0 geometry | 2 | 2.257902 | 549.1 | 1.05660 |

Native sources: [CAM vacuum](../outputs/execution_jobs/job_18ce00cf41c044cc84c783de9f5bbbf5/stdout.log), [CAM solution](../outputs/execution_jobs/job_3beb0ec73bf245df89e7107ba3c4cc1b/stdout.log), [B3LYP vacuum](../outputs/execution_jobs/job_af6e5f557fc941d2a8ef1887497d0d59/stdout.log), and [B3LYP solution](../outputs/execution_jobs/job_30dc08da74ef484bb11e540a4e7533ed/stdout.log).

The physical distinction is revealed by the NTOs, not their root numbers. Four fragments were defined in the original zero-based mapping: styryl donor (heavy atoms 6–26), vinyl bridge (4–5), donor attached to the fused ring (35–53), and the remaining indolium core, with attached hydrogens assigned to each. Principal NTO coefficients were exported by `orca_2json`; populations were calculated as squared coefficients after symmetric AO orthogonalization, using the exported overlap matrix. All analyzed orbitals passed normalization and atom-order checks. These are leading-pair population fractions, not literal numbers of transferred electrons or a complete transition-density decomposition. Native NTO files, export JSON and per-state analysis are mapped in [nto_manifest.json](../code/nto_manifest.json).

| State | Hole on styryl donor | Hole on fused-ring donor | Electron on vinyl + indolium core |
|---|---:|---:|---:|
| CAM vacuum S1 | 0.230 | 0.455 | 0.730 |
| CAM vacuum S2 | 0.386 | 0.449 | 0.700 |
| CAM solution S1 | 0.594 | 0.023 | 0.719 |
| CAM solution S2 | 0.152 | 0.462 | 0.747 |
| CAM relaxed solution S1 | 0.556 | 0.020 | 0.654 |
| B3LYP vacuum S1 | 0.008 | 0.926 | 0.694 |
| B3LYP vacuum S2 | 0.523 | 0.103 | 0.693 |
| B3LYP solution S1, own S0 geometry | 0.111 | 0.692 | 0.711 |
| B3LYP solution S2, own S0 geometry | 0.593 | 0.218 | 0.700 |
| B3LYP relaxed solution S1 | 0.223 | 0.504 | 0.685 |

Thus the bright CAM solution state is mainly a styryl-donor/conjugated-core excitation with appreciable spatial overlap and partial intramolecular charge redistribution. Vacuum mixes this channel with the second donor arm. B3LYP places a more spatially separated excitation from the fused-ring donor much lower, and the styryl-rich excitation is its second root. B3LYP’s very low vacuum S1 should not be identified with a bright solution absorption solely because both are called S1. Nor should CAM solution S1 be equated with B3LYP solution S1. The shared donor/core architecture is supported; the precise energetic ordering is method dependent.

At the vacuum S0 geometry, adding the ethanediol field changes CAM’s first-root energy from 2.422873 to 2.623799 eV. Relaxing S0 in that field then changes it to 2.671460 eV: **+0.200926 eV field effect and +0.047661 eV geometry effect** along this comparison. Conversely, vacuum spectroscopy at the solution geometry gives first roots 2.419565 and 2.712586 eV. These controls show that direct dielectric response dominates the first-root shift. Because state mixing changes, this arithmetic is an eigenvalue comparison, not a claim of exact one-to-one diabatic state conservation. [Fixed-geometry solution](../outputs/execution_jobs/job_cba56df2b205481abc3d9ebd1474d0ff/stdout.log) and [fixed-geometry vacuum](../outputs/execution_jobs/job_b33b67204a754d0fabc9c3db8c6efbd2/stdout.log) supply the controls.

**Relaxation and emission.** Both functionals converge a bright solution S1 endpoint with small gradients and the retained E configuration. CAM S1 has RMS/max gradient 2.47×10⁻⁶/2.08×10⁻⁵ atomic units; B3LYP has 5.05×10⁻⁶/2.54×10⁻⁵. The primary CAM endpoint was followed continuously from its bright S1 at the solution S0 geometry. Native [CAM optimization](../outputs/execution_jobs/job_960c297376f7459d98e4f4314b7e4eda/stdout.log) and [independent final spectrum](../outputs/execution_jobs/job_ab41e4388f5d446a97d7f8040edafdc4/stdout.log) establish the state and gap. Although ORCA labels the transition table “absorption,” evaluating the S1–S0 gap and transition moment at the relaxed S1 geometry supplies the reciprocal downward transition used here; the S0-geometry absorption was not relabeled fluorescence.

| Structural quantity | CAM solution S0 | CAM solution S1 |
|---|---:|---:|
| Indolium N2–C3 / Å | 1.32284 | 1.37395 |
| Core–vinyl C3–C4 / Å | 1.42425 | 1.38867 |
| Vinyl C4–C5 / Å | 1.36498 | 1.40736 |
| Vinyl–phenyl C5–C6 / Å | 1.44083 | 1.41609 |
| Bridge bond-length alternation / Å | 0.06756 | −0.00498 |
| Core–vinyl dihedral / degrees | 19.84 | 5.83 |
| E-double-bond dihedral magnitude / degrees | 178.90 | 177.15 |

The bridge alternation is `[r(3,4)+r(5,6)]/2 − r(4,5)`. It nearly vanishes on relaxation. This and the flatter core–vinyl connection support bond-order redistribution through the chromophore. It is not global molecular planarization: arylamine propeller angles remain, and some donor torsions increase. Relaxed TD-density Mulliken charges, compared with S0 density **at the same S1 geometry**, show +0.18090 e on the styryl donor, −0.10505 e on the bridge and −0.09363 e on the core in CAM-B3LYP; the fused donor changes only +0.01778 e. Positive means electron depletion. B3LYP instead depletes the fused donor by +0.43430 e, consistent with its different state character. Population magnitudes are partition dependent.

Let Q0 and Q1 denote the solution S0 and S1 geometries. Within the equilibrium LR-CPCM convention,

`λe = E1(Q0) − E1(Q1)` and `λg = E0(Q1) − E0(Q0)`.

The equilibrium vertical-gap difference equals `λe + λg`. Adding the difference between non-equilibrium and equilibrium LR gaps at Q0 yields the reported absorption–relaxed-emission separation. For CAM-B3LYP:

`2.671460 − 2.057091 = 0.134437 + 0.266376 + 0.213556 = 0.614369 eV`.

The 0.134437 eV term is explicitly a **model solvent-response convention difference**, not a measured solvent relaxation energy or a rate. The electronic adiabatic equilibrium gap is 2.270648 eV; it is neither the vertical emission nor a ZPE-corrected 0–0 transition. The [managed energy-cycle analysis](../outputs/execution_jobs/job_28dcc75cb8ba4b86b47e503352a02ec2/outputs/derived_account.json) distinguishes ORCA’s ground SCF energy from the final TD excited-state total energy and checks the arithmetic closure.

![Calculated electronic energy cycles](../outputs/execution_jobs/job_28dcc75cb8ba4b86b47e503352a02ec2/outputs/relaxation.png)

An additional non-equilibrium LR calculation at Q1 gives 2.217552 eV (559.1 nm), versus the equilibrium relaxed gap 2.057091 eV. This is a convention-sensitivity check, not a second emitting species. The equilibrium LR treatment is an approximate relaxed-fluorescence model; it does not implement a state-specific, frozen slow solvent polarization during photon emission. Neither result is a vibronic band maximum.

The independently relaxed B3LYP model gives **1.482008 eV (836.6 nm, f=1.40369)**. Relative to its S1 absorption at 1.945294 eV, its separation is **0.463286 eV**, decomposed into 0.050778 eV solvent-convention difference, 0.213876 eV excited-state relaxation and 0.198632 eV ground-state reorganization. Its stronger second absorption at 2.257902 eV can also populate the excited manifold, but no S2→S1 transfer rate or trajectory was computed. Its 1.810 eV S2 gap at Q1 is not evidence for a second fluorescence band. [B3LYP optimization](../outputs/execution_jobs/job_d59abaaad03249d492e76b859016f5dc/stdout.log) and [final spectrum](../outputs/execution_jobs/job_51e8f2d1ba6c42acb86ee2ed0b50d0b4/stdout.log) document the sensitivity result.

**Validation and limits.** Both CAM S0 analytic Hessians have six zero modes and 321 positive modes, with lowest vibrations 5.72 cm⁻¹ in vacuum and 4.28 cm⁻¹ in solution. All mapped bonds remain in chemically reasonable distance windows and all five optimized geometries retain E styryl geometry. Increasing the CAM absorption basis to def2-TZVP changes the bright solution transition to 2.646696 eV, only −0.024764 eV relative to def2-SVP. This does not explain the much larger functional dependence. B3LYP’s known vulnerability for spatially separated charge-transfer excitations motivates caution; it does not independently prove CAM-B3LYP quantitatively correct.

The full one-sided numerical CAM S1 Hessian (0.005-bohr increment, VeryTightSCF, DEFGRID2) returned five low imaginary modes: −60.96, −49.64, −21.26, −19.20 and −9.16 cm⁻¹. Therefore normal termination alone did not establish a minimum. Independent central gradient calculations with DEFGRID3 tested all five directions. At maximum atomic displacement 0.04 Å, every directional curvature was positive, and the combined orthonormalized subspace had minimum curvature 5.67×10⁻⁵ Eh/bohr². A smaller-displacement check is documented below. These tests support numerical error in the one-sided soft-mode curvatures, but are not a replacement full high-accuracy Hessian. The primary emitting structure is a tightly converged, locally supported relaxed-state model; complete all-mode minimum certification remains qualified. B3LYP’s endpoint has converged gradients but no Hessian. The [original S1 Hessian](../outputs/execution_jobs/job_24288875b81146d08f24811fdf6ea488/s1_cam_numfreq.hess) and [central-gradient analysis](../outputs/execution_jobs/job_6785ba2b84ea47d5a9a91874d6a251b2/outputs/central_curvature.json) preserve both findings.

There were recoverable failures. The first vacuum Hessian exceeded its 80000 MB reservation; lowering process count/MaxCore recovered the calculation. The original queued solution Hessian was canceled and replaced with the revised allocation. Native B3LYP excited gradients failed before SCF because ORCA lacked a B88 third derivative; the documented LibXC(B3LYP), using the same VWN5 B3LYP definition, recovered them. Two managed analysis attempts stopped on output punctuation or a Hessian comment line and were corrected. No failed output was treated as a result. Paths and failure records are included in `results.json`.

Resource requests stayed within 48 logical cores and 204800 MiB, with no GPU. S0 optimizations used 24 cores each concurrently; observed wall times were 10925 s (vacuum) and 12039 s (solution). CAM S1 optimization used 24 cores and took 61781 s; B3LYP S1 used 12 cores and took 38805 s. The full numerical S1 Hessian used 36 cores in groups of four and took 108811 s. Directional validation used independent eight-core jobs, six at a time when capacity allowed. Native inputs declare the process counts and MaxCore; job collections and recorded resource usage remain inspectable alongside the logs.

The intensity observations remain mechanistically unresolved. A continuum changes electrostatic polarization and transition mixing, but contains no viscosity coordinate, friction or molecular aggregation. Flexible aryl groups and soft modes are compatible with environmental modulation of nonradiative relaxation; their presence does not demonstrate that mechanism. Increased glycerol fraction also changes polarity, solvation and possibly association, and the ethanol/petroleum-ether mixture can change aggregation and local environment. No calculation here assigns its 650/710 nm enhancements to distinct aggregates or states. Explicit hydrogen bonding, counterion effects, conformer populations, nonradiative pathways and rates would be needed to discriminate these explanations. Biological performance is outside the investigation.

The smaller-displacement central check (maximum atomic displacement **0.01 Å**) also gives a positive-definite five-mode subspace, with minimum curvature **1.73×10⁻⁵ Eh/bohr²** and positive curvature along each individual direction. The signs agree at both displacements, while the magnitudes remain step sensitive; no precise soft-mode frequencies are claimed from these directional tests. See the [smaller-step result](../outputs/execution_jobs/job_33a54816578349d9af841bbdb402d6c7/outputs/central_curvature.json) and the [native-job index](../code/curvature_small_jobs.json).
