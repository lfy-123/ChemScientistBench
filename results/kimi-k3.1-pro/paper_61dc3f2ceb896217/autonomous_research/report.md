# WG-1: structural and electronic origin of separated optical bands and environment sensitivity

## Direct answer

The calculations support a **bright, long-axis, delocalized donor–styryl–benzoindolium π→π* excitation**, followed by **relaxation on that same emissive-state surface while retaining the E styryl connectivity**. The relaxed state remains strongly dipole-allowed. Absorption and emission therefore need not be assigned to unrelated states: they are separated because absorption is vertical at the ground-state geometry, whereas fluorescence occurs after excited-state bond-order relaxation and after the surrounding slow polarization has adapted to the excited density.

For the isolated and 1,2-ethanediol CPCM models, the lowest singlet is by far the strongest low-energy absorption root:

| Model / geometry and response convention | Transition energy (eV) | Wavelength (nm) | Oscillator strength, length gauge |
|---|---:|---:|---:|
| Isolated, S0 optimum, vertical TDA | 2.876 | 431.1 | 2.463 |
| Ethanediol CPCM, S0 optimum, vertical non-equilibrium TDA | 3.064 | 404.6 | 2.187 |
| Ethanediol CPCM, S0 optimum, vertical full TDDFT check | 2.955 | 419.6 | 2.067 |
| Ethanediol CPCM, S0 optimum, equilibrium-response comparison | 2.933 | 422.7 | 2.035 |
| Ethanediol CPCM, relaxed emitting-state geometry, vertical S1→S0 energy proxy | 2.333 | 531.5 | 2.057 |

The directly calculated non-equilibrium vertical absorption and relaxed vertical emission proxy differ by **0.731 eV (5900 cm⁻¹)**. An internally consistent adiabatic electronic 0–0 proxy is **2.587 eV (479.3 nm)**. The relaxation decomposition is 0.600 eV on S1 from the equilibrium-CPCM vertical point and 0.254 eV ground-state electronic reorganization at the S1 geometry. These are electronic model quantities, **not fitted band maxima**: no vibronic envelope, thermal broadening, zero-point correction or empirical spectral shift was added.

The structural change is a redistribution, not styryl photoisomerization. At the ethanediol S0 optimum, the three consecutive bonds along atoms C3–C4–C5–C6 are 1.4330, 1.3607 and 1.4503 Å; after S1 relaxation they are 1.3909, 1.4143 and 1.4096 Å. Thus the central bond lengthens by 0.0536 Å while its neighbors shorten by 0.0421 and 0.0407 Å, consistent with excited-state bond-order equalization. The heavy-atom RMSD between solution S0 and relaxed S1 is 0.256 Å. The signed C3–C4–C5–C6 dihedral changes by only 8.13° after unwrapping and ends at −175.34°, so E-like planarity is retained. A twisted-state pathway was deliberately not inferred or required.

The experiment in **glycerol** (582 nm absorption, 710 nm fluorescence) has a supplied separation of 2.130–1.746 = **0.384 eV (3097 cm⁻¹)**. Its direction agrees with the calculated relaxed-state separation, but its absolute wavelengths and separation are not quantitatively reproduced by this vertical, single-conformer continuum treatment. Glycerol, PBS/glycerol and ethanol/petroleum ether are also not interchangeable with the calculated ethanediol model.

## Molecular identity and state assignments

RDKit parsed the exact supplied isomeric SMILES as **C56H50N3+**, 59 heavy atoms and 109 atoms with hydrogens, formal charge +1 and an even electron count (356). The non-ring styryl double bond is `STEREOE`; iodide was excluded because the target is the chromophore monocation. All quantum jobs used charge +1 and multiplicity 1. The atom order was inherited without renumbering, so the bond comparisons preserve the supplied graph and atom mapping.

The first excited singlet dominates the visible absorption response in both model environments. The second root is much higher and weaker: gas 3.677 eV/f = 0.082; ethanediol 4.087 eV/f = 0.429. This is physical-state matching by energy, strength and NTO/density character, not an assumption that “root 1” is universally identical under every condition.

Dominant natural-transition-orbital (NTO) occupations are 0.910 (gas) and 0.918 (ethanediol), so one particle–hole pair describes most of each bright excitation. Mulliken overlap populations of the NTOs, normalized over heavy atoms, give:

| Fragment | Gas hole | Gas particle | Ethanediol hole | Ethanediol particle |
|---|---:|---:|---:|---:|
| benzoindolium extended core | 0.290 | 0.383 | 0.215 | 0.361 |
| styryl-phenyl bridge | 0.484 | 0.112 | 0.557 | 0.168 |
| bis(4-methylphenyl)amino donor | 0.209 | 0.197 | 0.225 | 0.351 |
| diphenylamino donor | 0.018 | 0.308 | 0.002 | 0.120 |

Both states are consequently **delocalized π→π* states with a charge-transfer component**, not fully separated donor/acceptor ion-pair states. The exact orbital-contribution values are basis- and population-dependent, but the shared character is clear.

Relaxed-density dipole magnitudes reinforce that assignment. At their S0 geometries, isolated WG-1 changes from 14.489 D (S0) to 15.424 D (bright excited state), only +0.935 D. In ethanediol CPCM it changes from 14.201 D to 23.246 D, +9.045 D. At the relaxed emitting geometry the corresponding values are 19.101 and 23.661 D, +4.560 D. Ground-state/excited-state fragment Mulliken differences in ethanediol are −0.070/+0.093 e for the extended benzoindolium core/bis(methylphenyl)amino donor at the S0 geometry, and −0.028/+0.074 e at the relaxed geometry. These results support enhanced but incomplete donor-to-core polarization in solution.

The CPCM environment changes the bright excitation blueward by 0.188 eV and reduces its oscillator strength by 0.276 relative to the independently optimized isolated geometry. This is a **model-specific net effect**, including geometry relaxation and continuum response, not a universal solvatochromic rule. The two S0 structures have a modest heavy-atom RMSD of 0.163 Å, and the donor torsions change by about 6°. The 0.131 eV difference between non-equilibrium and equilibrium CPCM at fixed S0 geometry also shows why a frozen root number or one dielectric correction cannot describe the whole absorption–emission cycle.

## Experimental environmental response: supported and unresolved parts

The calculations establish an emissive, geometry-relaxed, polar π state whose energy and transition strength respond to electronic environment. They therefore provide a plausible molecular basis for environment-sensitive band positions and intensities. In particular, a viscous/poorly relaxing medium could alter how much excited-state and solvent reorganization is completed before emission, and restrictions on torsional/bond-order relaxation could reduce nonradiative decay.

However, **no quantitative viscosity-dependent rate, quantum yield, emission enhancement factor, or nonradiative mechanism was calculated**. CPCM contains neither a viscosity coordinate nor explicit hydrogen-bonded solvent, ions or aggregates. It cannot determine why fluorescence grows with glycerol fraction, why glycerol exceeds PBS, or why ethanol/petroleum ether (1:9) produces enhanced features at 650 and 710 nm. Those observations remain consistent with restricted relaxation and environment-dependent excited-state populations, but aggregation, specific solvation, counterion effects and multiple conformers/emissive species remain unresolved. The two enhanced features in the mixed solvent must not automatically be assigned to two electronic roots from the present monomer calculation.

## Action sequence and computational settings

1. **Identity/screening:** managed RDKit 2025.09.5 analysis read `data/inputs/system.json`, checked formula/charge/E stereochemistry, generated 12 ETKDGv3 conformers (seed 20261204) and MMFF94-screened them. Three low-energy candidates were independently optimized with GFN2-xTB, tight convergence, charge +1, no unpaired electrons. Their energies were −153.862786, −153.867165 and −153.863552 hartree; the lowest was used as the common DFT starting conformer. This is conformer screening, not exhaustive global sampling.
2. **Refinement:** ORCA 6.1.1 native jobs independently optimized isolated and ethanediol S0 geometries using **ωB97X-D4/def2-SVP**, def2/J, RIJCOSX and TightSCF. Ethanediol was represented by CPCM with ε = 37.7 and nD = 1.4318. Both SCF and geometry convergence were confirmed. Normal thresholds were used; maximum 100 geometry cycles.
3. **Absorption:** six singlet TDA roots were calculated at each S0 optimum, with ETol = 10⁻⁶ hartree, RTol = 10⁻⁵, NTO generation and relaxed-density follow-up. The solution vertical absorption used default non-equilibrium LR-CPCM. Full TDDFT (four roots) and equilibrium-CPCM calculations tested the assignment and response convention.
4. **Emission-relaxation:** the bright solution state was optimized by analytic TDA gradient with `IRoot 1`, `FollowIRoot true`, six roots and equilibrium LR-CPCM. It converged after 14 geometry cycles; root following retained root 1 throughout. The final transition retained f = 2.057. A separate EnGrad/UPOP calculation verified its relaxed density and dipole.
5. **Final analysis:** managed NumPy/RDKit-independent text/geometry analysis parsed actual native outputs, aligned the 59 heavy atoms, computed bond/torsion changes, spectra, energy bookkeeping, and dipoles. `orca_2json` exported the dominant NTO coefficients, basis and AO overlap; managed NumPy analysis integrated their fragment overlap populations.

Electronic energies are reported without thermal corrections. No explicit temperature was imposed on the Born–Oppenheimer calculations; the optical observations are experimental context rather than thermodynamic simulation targets. Most ORCA jobs used 24 MPI processes, 3000 MB MaxCore per process and an 80,000 MB job limit. The S1 optimization took 21,437 s wall time; gas and solution S0 optimizations took 5,303 and 5,683 s. Vertical TDA jobs took 945 and 1,320 s; the relaxed excited-state characterization took 1,238 s. No GPU was used.

## Evidence and reproducibility

Primary integrated evidence:

- `outputs/execution_jobs/job_d22f431c896a417bbb4f60c36cf3f91b/outputs/wg1_identity_screening.json` — graph, charge, formula and E check.
- `outputs/execution_jobs/job_306a6ef562e745689470cb2542d1055a/input.xyz` and `stdout.log` — isolated S0 optimum and convergence.
- `outputs/execution_jobs/job_b15948e04661400889917d7f316dd573/input.xyz` and `stdout.log` — ethanediol S0 optimum and CPCM settings.
- `outputs/execution_jobs/job_313ce3e8c00747559e034dbfe4360bd0/stdout.log` — isolated vertical states, strengths and NTO occupations.
- `outputs/execution_jobs/job_4cbf54a163d14431bee0bc00d1eb48d3/stdout.log` — ethanediol vertical states and strengths.
- `outputs/execution_jobs/job_1554cef6afbf4ba380d1f2d5fdb0c050/stdout.log` and `input.xyz` — converged bright-state relaxation and final transition.
- `outputs/execution_jobs/job_309130f3596b4fdab7272ac9e7db3617/stdout.log`, `outputs/execution_jobs/job_3334ee1113a640e6b5f5a5b7f698ff56/stdout.log`, `outputs/execution_jobs/job_a1d5f87db63e481cb2804f40a0325400/stdout.log` — relaxed excited-state populations and dipoles.
- `outputs/execution_jobs/job_bbad9e66353f4276b7d4b08b74327ed2/outputs/wg1_nto_character.json` — quantitative NTO fragment character.
- `outputs/execution_jobs/job_953f0948511b4765b52bb4aa47da48a8/stdout.log` and `outputs/execution_jobs/job_f12cf5ec45124635b322f5b92a66cbcc/stdout.log` — full-TDDFT and CPCM response checks.
- `outputs/execution_jobs/job_b735b38987034dc69ce77c90c681091c/outputs/wg1_computational_summary.json` — final integrated numerical evidence and arithmetic.

Native inputs are in `code/wg1_*.inp`; managed analysis programs are `code/prepare_wg1.py`, `code/analyze_nto_character.py` and `code/summarize_wg1.py`. Early failed absorption inputs used an unsupported `KeepDens` token inside `%tddft`; the corrected native inputs moved density retention to the keyword line. The failures are preserved at `outputs/execution_jobs/job_ba570ecabd27450bab638078caa6463f/` and `outputs/execution_jobs/job_48432acce98f426a830364549640c68c/`. Initial NTO-analysis schema assertions also failed and were corrected against the exported JSON; these failures did not supply scientific values.

## Limitations

- A single DFT-refined conformer is used; torsional/conformer ensembles and thermal band shapes were not sampled.
- Excited-state frequencies were not computed, so the converged S1 geometry is an optimization endpoint, not a Hessian-certified minimum.
- The isolated model includes vertical absorption and state character, not a vacuum emission optimization, as allowed by scope.
- Vertical/adiabatic values are model proxies, not experimental maxima; basis-set, functional and continuum errors remain.
- No explicit ethanediol, glycerol, PBS, petroleum ether, iodide, viscosity dynamics, aggregation, intersystem crossing or nonradiative rates were included.
- The mechanism of the mixed-solvent dual enhanced emission and the exact origin of environmental fluorescence enhancement remain unresolved.
