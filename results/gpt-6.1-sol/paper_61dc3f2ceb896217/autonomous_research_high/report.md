WG-1’s calculated band separation is supported by excitation of a conjugated donor–styryl/indolium chromophore followed by bond reorganization, increased local conjugation, and solvent polarization relaxation before emission. A second, more spatially separated arylamine-to-chromophore excitation participates in the low-energy manifold. Its ordering and mixing depend strongly on environment and functional, so “S1” is not a transferable physical identity. The calculations establish an internally consistent monomer relaxation account; they do not quantitatively reproduce the supplied glycerol spectrum or determine why fluorescence intensity increases with glycerol fraction.

The primary CAM-B3LYP/6-31G(d), IEFPCM 1,2-ethanediol model gives a corrected vertical absorption energy of **2.7145 eV (456.75 nm)** and corrected relaxed emission of **2.2287 eV (556.32 nm)**: a **0.4858 eV**, **3919 cm⁻¹**, or **99.57 nm** separation. A self-consistent, state-specific PCM emission calculation at the same relaxed geometry gives **2.3867 eV (519.49 nm)**, showing a 0.1580 eV solvent-treatment sensitivity. These are vertical electronic energies, not simulated vibronic band maxima. The supplied glycerol values, 582 and 710 nm, correspond to 0.3841 eV and 3098 cm⁻¹ separation. Agreement in the existence and scale of a separation does not establish agreement in absolute wavelengths or solvent conditions.

The molecular model is the supplied E monocation, C56H50N3+, charge +1, singlet, with 109 atoms and 406 electrons. Iodide was excluded as specified. RDKit ETKDGv3 generated 15 retained conformers from 16 requested embeddings, using seed 61523 and 0.5 Å pruning. MMFF94s relaxation selected conformer 14 as the common starting structure. This is a starting-conformer screen, not a solution conformational free-energy ensemble. Atom numbering throughout follows the supplied SMILES with subsequently added hydrogens. The styryl branch is heavy atoms 5–27; the other arylamine branch is 36–54; the remaining atoms form the fused indolium/alkyl core. Hydrogens follow their bonded heavy atoms.

Gaussian 16 C.01 native managed jobs independently optimized S0 in vacuum and IEFPCM 1,2-ethanediol, first with CAM-B3LYP and then with B3LYP as a functional sensitivity check. All calculations retained charge +1 and multiplicity 1. The continuum output confirms ε = 40.245 and ε∞ = 2.050051. Ground-state CAM optimizations used tight criteria; excited-state optimizations and the B3LYP sensitivity optimizations used Gaussian’s standard geometry criteria. SCF was tight with XQC available, and integration was UltraFine except for the final CAM vacuum Cartesian optimization and its Hessian, which used SuperFineGrid and SCF convergence 10⁻⁹. No empirical dispersion correction was added. Harmonic checks used 298.15 K for thermochemical output; optical conclusions use electronic energies, with no thermal population model or ZPE correction.

Ten singlet roots were calculated at each S0 geometry. The two lowest LR-TDDFT transitions summarize the relevant visible/near-infrared response:

| Functional | Environment | Root | Energy (eV) | Wavelength (nm) | Oscillator strength |
|---|---|---:|---:|---:|---:|
| CAM-B3LYP | Vacuum | 1 | 2.4225 | 511.80 | 1.4256 |
| CAM-B3LYP | Vacuum | 2 | 2.7533 | 450.30 | 0.6962 |
| CAM-B3LYP | Ethanediol | 1 | 2.6561 | 466.79 | 2.0851 |
| CAM-B3LYP | Ethanediol | 2 | 3.4638 | 357.95 | 0.1062 |
| B3LYP | Vacuum | 1 | 1.0534 | 1176.94 | 0.2914 |
| B3LYP | Vacuum | 2 | 2.1177 | 585.46 | 1.4469 |
| B3LYP | Ethanediol | 1 | 1.8686 | 663.50 | 0.6572 |
| B3LYP | Ethanediol | 2 | 2.2223 | 557.91 | 1.2305 |

The CAM solution absorption response is dominated by the first bright transition, not by every low root equally. B3LYP instead places a substantial remote-donor charge-transfer state below the stronger styryl excitation. Its strongest visible transition is root 2. Neither a HOMO–LUMO orbital gap nor any row in this absorption table is a relaxed fluorescence prediction.

Natural transition orbitals (NTOs) were generated natively from the saved transition densities. Symmetric Löwdin populations give a common spatial comparison. The quoted centroid separations use atom-centered populations; they are basis-dependent diagnostics, not real-space D_CT measurements. Raw NTO eigenvalues in the evidence are not normalized probabilities.

| Model/state | Hole on styryl branch | Hole on other arylamine branch | Electron: styryl / core | Centroid separation (Å) |
|---|---:|---:|---:|---:|
| CAM vacuum S1 | 27.9% | 47.6% | 51.4% / 47.1% | 6.29 |
| CAM vacuum S2 | 47.1% | 43.5% | 57.5% / 41.9% | 4.67 |
| CAM solution S1 | 74.3% | 2.4% | 55.8% / 43.7% | 1.57 |
| CAM solution S2 | 16.8% | 49.5% | 42.0% / 53.1% | 6.20 |
| CAM solution relaxed S1 | 69.1% | 2.2% | 62.2% / 37.3% | 0.90 |
| B3LYP solution S1 | 8.5% | 77.0% | 53.6% / 45.0% | 11.01 |
| B3LYP solution S2 | 69.5% | 15.7% | 55.4% / 43.7% | 1.22 |

The remote-donor character recognizable in CAM vacuum S1 occurs mainly in solution S2. The solution S1 is substantially more local to the styryl–indolium unit; the vacuum states mix both donor branches. Consequently the comparison concerns a reorganized two-state manifold, with intensity concentrated into the local solution state, rather than a rigid one-to-one root assignment. B3LYP retains a much more strongly separated charge-transfer S1 in both environments. The ordering of that competing state is not robust across functionals.

Fixed-geometry CAM calculations separate solvent and structural effects. Applying ethanediol PCM to the vacuum S0 geometry raises the lowest transition by 0.1932 eV; changing to the solution geometry adds 0.0404 eV, giving the total 0.2336 eV blue shift. At the solution geometry, removing PCM lowers the transition by 0.2328 eV. Thus the continuum electronic response dominates this computed shift. This is compatible with differential stabilization of the charged ground state and the redistributed excited density; it does not imply that increased polarity must universally red-shift this cation.

Solution S1 optimizations began at their corresponding S0 geometries and retained the lowest singlet throughout. Along the recorded LR optimization trajectories, the smallest S2–S1 separation was 0.8856 eV for CAM and 0.2792 eV for B3LYP. These optimizations supply downhill structural relaxation relationships, not nonadiabatic transfer rates. In B3LYP, relaxation after population of the stronger root-2 absorption could feed the lower charge-transfer state, but internal conversion was not calculated and that route is conditional on its uncertain state ordering.

CAM S1 relaxation lowers the equilibrium LR excited-state energy by 0.2579 eV and leaves a 0.2034 eV ground-state strain at the excited geometry. Its core-to-vinyl torsion changes from −22.55° to −8.00°, while the E double-bond torsion remains near trans (−178.76° to 177.90°). The nominal styryl double bond lengthens from 1.3636 to 1.4032 Å; the adjacent core–vinyl bond shortens from 1.4205 to 1.3859 Å. Bond-length alternation, defined as [(r4–5 + r6–7)/2] − r5–6, falls from 0.06487 to −0.00263 Å. These changes support bond equalization and stronger local conjugation in the relaxed state. The whole molecule remains nonplanar. The emitting-state NTO remains concentrated on the styryl–indolium unit, with smaller charge separation; these results do not establish a twisted emitting state.

Every final S0 structure and both relaxed solution S1 structures has 321 harmonic modes with no imaginary frequencies. The lowest frequencies (cm⁻¹) are CAM solution S0 5.5684, CAM vacuum S0 6.0998, CAM solution S1 5.7560, B3LYP solution S0 6.4340, B3LYP vacuum S0 5.9871, and B3LYP solution S1 6.0148. These are soft local minima, not proof of global conformational minima. Distance checks preserve the supplied graph and E configuration at both relaxed solution endpoints, with no unexpected covalent contacts.

Emission was calculated using Gaussian’s documented solution fluorescence cycle: equilibrium LR S1 geometry optimization; corrected-linear-response state-specific equilibrium S1 energy with the inertial solvent polarization saved; then S0 at the same geometry with that inertial polarization frozen and the fast solvent response allowed. The energy difference is the vertical fluorescence energy:

E_emit = [E_S1,equilibrium(q1) − E_S0,nonequilibrium(q1; S1 inertial polarization)] × 27.211386245988 eV/Eh.

For CAM this is [−2326.78866558 − (−2326.87056738)] Eh = 2.2287 eV. Its matching non-equilibrium CLR absorption is 2.7145 eV. The raw equilibrium LR gap at q1 is 2.0643 eV with f ≈ 2.109; it was not substituted for solution emission. The self-consistent external-iteration PCM cycle gives [−2326.78299843 − (−2326.87070635)] Eh = 2.3867 eV at the same LR geometry. Its NTO identity check retains a predominantly styryl/core hole (64.0% styryl, 5.2% remote arylamine), consistent with the same local emitting branch. This check tests the solvent energy treatment, not a separately optimized state-specific minimum.

The B3LYP sensitivity calculation also finds an S1 local minimum, with a remote-donor hole after relaxation (63.7% on that branch, centroid separation 8.99 Å). Its CLR absorption energies are 1.3663 and 2.2533 eV, but its relaxed CLR emission is only 0.5173 eV (2397 nm). This severe disagreement with the glycerol observation and with CAM is a warning against assigning the experimental emitter from the lower B3LYP root or selecting B3LYP merely because its stronger absorption is near 582 nm. Charge-transfer ordering, functional error, and the approximate solvent response remain substantial uncertainties. The calculations support a relaxation mechanism and environmental reorganization of the states, not an exclusive experimental state assignment.

The experimental intensity trends require additional physics. Glycerol is not 1,2-ethanediol; PBS/glycerol mixtures change viscosity, hydrogen bonding, polarity, and possibly solute association together. A dielectric continuum contains no viscosity and these static calculations provide no competing radiative/nonradiative rates. The aryl rotors and soft modes make restriction of intramolecular motion a plausible hypothesis, but no particular torsional decay mechanism has been established. Likewise the 650/710 nm enhancement in ethanol/petroleum ether cannot be assigned to aggregates, two monomer emissive states, or a specific aggregate mechanism from this isolated-chromophore work. No quantitative viscosity calibration or biological conclusion is inferred.

The execution sequence and revisions are recorded in `report/workflow.md`. An initial solvent-name syntax failure was corrected from “EthyleneGlycol” to the documented “1,2-EthaneDiol.” Two CAM vacuum internal-coordinate optimizations hit step limits; the second developed larger forces. Neither failed endpoint was accepted as converged. Cartesian optimization with a finer grid then converged and its Hessian confirmed a minimum. One analysis-runtime import probe timed out before submission; lookup confirmed no job existed and the unchanged submission was subsequently accepted. There are no remaining required calculations running.

All scientific code ran through managed Chemistry MCP analysis jobs, using explicitly selected `core` or `workflows` runtimes. Native Gaussian jobs used 8, 16, or 24 cores; concurrent reservations never exceeded 48 cores. Main solution CAM S0 and S1 optimizations took 15374 and 26046 s; the B3LYP S1 optimization took 29972 s. The CAM S1 Hessian took 9508 s and the external-iteration solvent cycle 12204 s. Requests ranged up to 81920 MiB; the S1 Hessian’s recorded peak guest memory was 41,902,196 kB. Native stdout, inputs, checkpoint files, request records, and collection manifests remain under their original job directories.

The compact numerical evidence is in:

- `outputs/execution_jobs/job_31077acd95fc4e2282dabe86636a4050/outputs/final_comparison/comparison.json` and `low_energy_states.csv`: absorption states, NTO comparisons, fixed-geometry solvent decomposition, vacuum Hessians, and external-iteration emission arithmetic.
- `outputs/execution_jobs/job_f6a50d569d154a798b9f0333be21b156/outputs/relaxation_and_emission.json` and `optical_cycle.csv`: complete relaxed geometries, bond changes, optimization state histories, solution frequencies, and matched CLR cycles.
- `outputs/execution_jobs/job_2f0e8591d7764f9f9e16e0073154f35f/outputs/ground_state_structures.json`: independent S0 structures and atom-mapped comparisons.
- `outputs/execution_jobs/job_015b6485ac694db199b6e616b1a16237/outputs/screening.json` and `outputs/execution_jobs/job_015b6485ac694db199b6e616b1a16237/outputs/prepared/selected.mol`: identity, conformer ranking, and immutable atom map.
- Native CAM solution S1 optimization: `outputs/execution_jobs/job_dfb14afc34e44e8981dcd1996749b7e6/stdout.log`; CLR emission: `outputs/execution_jobs/job_f977bc5029ad4d8984e32bc033612b09/stdout.log`; self-consistent emission: `outputs/execution_jobs/job_f552e92b603445ecb21cd6065a71c1a7/stdout.log`.

`report/results.json` provides the full relative evidence index and links each conclusion to the corresponding calculation and analysis. Basis-set convergence, explicit hydrogen bonding, counterion effects, a solution conformer ensemble, state-specific geometry optimization, nonadiabatic dynamics, and experimental solvent-mixture kinetics remain outside the established evidence.
