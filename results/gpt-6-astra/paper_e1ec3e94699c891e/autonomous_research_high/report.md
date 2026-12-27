# Molecular account of YBL-OH, YBL and YOL

The calculations support a shared conjugated, partly charge-transfer chromophore with a bright relaxed singlet state. Extending pyridinium to quinolinium lowers its excitation energy; changing the remote terminal methyl to OH barely changes the intrinsic chromophore at fixed geometry. Flexible molecular coordinates can redistribute excitation character, but the tested torsion does **not** establish a lowest dark TICT quenching state. The triplet manifold provides energetic opportunities relevant to photoactivity, without establishing ISC rates, ROS yields or a dye ranking.

**Species and observed conditions.** The supplied compounds are bromide salts. The modeled organic cations are YBL-OH (C41H41N2OS+, N–(CH2)8–OH), YBL (C42H43N2S+, N–(CH2)8–CH3) and YOL (C38H41N2S+, the same nonyl chain). Their triphenylamine N is neutral; the alkylated quinolinium/pyridinium N carries +1. All retain the E vinyl linkage. Calculations use full +1 closed-shell singlet cations in continuum solvent, with no explicit bromide. The source reports increasing fluorescence with ethanol fraction from 0 to 99 vol% in DMSO/ethanol, and light-dependent total-ROS indicator response for 5 μM dye plus 10 μM DCFH in PBS, under 470 nm, 50 mW cm−2 irradiation. It supplies no numerical emission maxima, fluorescence yields, relative ROS ranking, temperature or exact pH. Those observations were not fitted.

**Optical and triplet energies.** The following are CAM-B3LYP/def2-SVP TDA results. S0-geometry spectra use nonequilibrium LR-CPCM(DMSO); relaxed spectra use equilibrium LR-CPCM at the optimized S1 geometry. Values are electronic excitation energies, not thermal free energies.

| Dye | S1 at S0 / eV | f | T1 / eV | T2 / eV | S1−T1 / eV | S1−T2 / eV | Relaxed S1 / eV (nm) |
|---|---:|---:|---:|---:|---:|---:|---:|
| YBL-OH | 2.486 | 1.969 | 1.627 | 2.607 | 0.858 | -0.121 | 1.949 (636.3) |
| YBL | 2.460 | 2.168 | 1.581 | 2.612 | 0.879 | -0.152 | 1.917 (646.6) |
| YOL | 2.705 | 2.148 | 1.750 | 2.815 | 0.955 | -0.109 | 2.086 (594.5) |

The relaxed states remain bright (f = 2.088, 2.291 and 2.296 in table order). Their 636, 647 and 595 nm wavelength equivalents support long-wavelength molecular emission, but are not calculated experimental maxima: vibronic structure and state-specific fluorescence solvation are absent. With equilibrium response held fixed, changing from the starting S0 geometry to the relaxed S1 geometry lowers the excitation by 0.370, 0.367 and 0.448 eV. Switching the response model at the unchanged S0 geometry lowers it separately by 0.167, 0.176 and 0.172 eV. Thus the full redshift must not be attributed solely to geometry. Ground and excited geometries use different levels, so the structural comparison also includes geometry-method uncertainty.

At the relaxed S1 geometries, S1−T1 is 0.674, 0.688 and 0.768 eV, while S1−T2 is −0.430, −0.472 and −0.452 eV. The near coincidence with T2 at the initial geometry is therefore not maintained after relaxation. All gaps compare states at the **same** geometry and electronic model.

**Spatial evidence and structural differences.** Complete TDA transition vectors give approximately 95% weight to the leading NTO pair for S1. Normalized fragment populations at S0 are:

| Dye | Hole: donor / bridge / acceptor | Electron: donor / bridge / acceptor | Centroid distance / Å |
|---|---|---|---:|
| YBL-OH | 0.418 / 0.451 / 0.125 | 0.131 / 0.441 / 0.418 | 3.36 |
| YBL | 0.408 / 0.456 / 0.129 | 0.120 / 0.442 / 0.428 | 3.51 |
| YOL | 0.448 / 0.458 / 0.089 | 0.151 / 0.499 / 0.339 | 3.45 |

The omitted tail fractions are about 0.5–1.0%. These are mixed, delocalized partial-CT excitations, not spatially disjoint donor/acceptor states. YOL has the same broad character: it is not a non-CT comparator. Quinolinium accepts more electron population than pyridinium in this partition. The HOMOs are similar (about −6.35 to −6.37 eV), while quinolinium LUMOs are lower (−2.24/−2.27 versus −1.97 eV). These orbital observations support the interpretation, but their 4.08–4.38 eV gaps are not optical excitation energies. T1 is more bridge-centered (hole fractions 0.63, 0.63, 0.68); T2 is mixed and its acceptor hole fraction changes from about 0.29–0.30 in quinolinium to 0.11 in YOL. Comparing “T2” by label alone would overlook this physical difference.

YBL-OH versus YBL differs by only 0.020–0.026 eV in the tested vertical models, including a different optimized rotamer. At an identical YBL chromophore geometry, terminal CH3→OH changes S1 by **−0.000250 eV**, f by −0.001085 and T1 by −0.000120 eV. The terminal OH is a saturated-chain alcohol, not a phenolic or conjugated donor. Its plausible effects on hydrogen bonding, solvation and aggregation remain environmental hypotheses, not calculated assembly or solubility results. YOL−YBL S1 differences are 0.245 eV with CAM-B3LYP and 0.185 eV with B3LYP in DMSO; the aromatic-acceptor comparison is much larger than the fixed-core tail effect.

**Aggregation-sensitive emission: tested and untested explanations.** All three have propeller-like donor phenyl groups and rotatable interfragment bonds. Their ground-state donor–bridge plane offsets are about 11–14°, with donor-phenyl torsions roughly 31–46° away from coplanarity. The relaxed S1 donor–bridge offsets become about 0.7–2.0°, while the donor remains nonplanar. The vinyl bond-length-alternation descriptor, mean of the two adjacent single-bond lengths minus the central C=C length, changes from 0.054–0.063 Å to approximately zero. This is consistent with an extended, relaxed emissive chromophore. It does not distinguish an allegedly uniquely twisted dye from an allegedly planar YOL.

In rigid 90° donor–bridge tests, the lowest singlet remains bright: f = 1.762, 1.897 and 2.009. Its donor hole population falls to about 4–5%, and excitation remains mostly within bridge plus acceptor. A different, nearly pure donor-to-bridge/acceptor CT **S2** has approximately 96% donor hole population and f = 0.000671, 0.000464 and 0.001928. Thus twisting changes state character and order; it does not simply turn the original S1 into a lowest dark state. The rigid S2 total-energy costs relative to the baseline S1 are 1.574, 1.572 and 1.653 eV. These are displaced-state energy costs, not rotational barriers or evidence of a thermally accessible trap. The 45° and 90° structures are not a relaxed continuous path.

A restriction-of-intramolecular-motion explanation for aggregate-enhanced fluorescence is therefore **consistent but not uniquely established**. The calculations demonstrate shared flexibility, planarization on relaxation and electronic sensitivity to rotation; they do not calculate the nonradiative channel suppressed by aggregation. The specific claim that this orthogonal torsion necessarily generates a lowest dark TICT trap is unsupported in the tested model. DMSO→ethanol continuum substitution changes the vertical S1 energies by only about 0.000–0.004 eV and f very little; that fixed-geometry continuum test alone cannot reproduce or explain the supplied fluorescence-intensity increase. Explicit aggregation, solvent-specific interactions, state populations and nonradiative dynamics remain unresolved.

**ROS interpretation.** A 470 nm photon carries 2.638 eV. The calculated bright excitations lie in the relevant visible energy range, with substantial method uncertainty; CAM-B3LYP places the YOL vertical stick slightly above that photon energy, so an actual 470 nm absorption cross section cannot be inferred without band shapes or measured absorption. Lower triplets exist for all three, and T2 is within 0.109–0.152 eV of the initial S1 in CAM-B3LYP/DMSO. This is an energetic opportunity, not a coupling or kinetic result. B3LYP shifts absolute S1 energies downward by about 0.59–0.65 eV and changes the nearest-triplet-gap ordering: YOL has the smallest initial |S1−T2| with CAM-B3LYP but the largest with B3LYP. Relaxation increases those gaps. No robust ISC-rate or ROS-yield ranking follows.

The calculated vertical triplet energies exceed the usual approximately 0.98 eV singlet-oxygen excitation scale, but this is only a necessary-energy heuristic: no relaxed T1 energy-transfer thermodynamics, oxygen encounter, electronic coupling or reaction pathway was computed. The DCFH response does not identify singlet oxygen versus other ROS, or distinguish type-I from type-II chemistry. It also depends on absorbed photons, competing fluorescence/internal conversion, aggregation, oxygen accessibility and indicator chemistry. Sulfur in the shared thiophene and bromide counterions do not create a new heavy-atom distinction among the supplied identities; their effects were not quantified. A positive or differing indicator signal cannot by itself establish a distinct molecular rate constant.

![Computed energies, spatial populations and torsional spectra](images/molecular_summary.png)

Figure: left, vertical states at S0 and approximate relaxed-S1 gaps (triangles); middle, complete-vector Lowdin populations; right, oscillator strengths at rigid torsions. The right-panel state labels must be interpreted with their changing spatial character.

**Execution, validation and reproducibility.** The dependency order was graph/formula/E-stereochemistry verification → ETKDG/MMFF screening → three independent S0 optimizations → vertical spectra, method/solvent controls and S1 optimizations → rigid-torsion and fixed-core controls → native orbital exports → complete-vector analysis → synthesis. Pilot structures and spectra were reused. ORCA 6.1.1 used r2SCAN-3c for S0 geometry and CAM-B3LYP/def2-SVP/def2-J RIJCOSX TDA for production spectra and S1 relaxation. Spectra requested eight singlets and eight triplets; S1 optimization used four roots, IRoot 1, FollowIRoot and CPCMEQ true. TightSCF, 300 SCF iterations, 150 Davidson iterations, 250 S0 and 200 S1 geometry steps were the limits. CPCM epsilon values were 47.381 (DMSO), 80.151 (water), 25.451 (ethanol). No finite-temperature averaging was performed. The numerical/state analysis used declared core-runtime programs, NumPy 2.4.6 and RDKit 2025.09.5; all scientific code ran as managed jobs.

All 31 electronic-structure jobs terminated normally; all six optimizations converged. Identity, atom order, charge/spin, E geometry, bond lengths, native amplitudes and unit-normalized complete excitation vectors were checked. AO orthonormality errors were below 1.2×10−12; independent SVD reproduced native leading NTO weights within printed precision. An initially promising NTO-export route was **not scientifically accepted**: virtual occupations summed to about 0.05 rather than 1, and triplet NTO files were not generated. Its audit is retained. Reconstructing transitions from the complete native .cis vectors and verified ground-state MO/overlap exports resolved the required spatial analysis. No failed or nonconverged electronic calculation was used. Frequency-certified minima and quantitative photochemistry remain outside the obtained evidence.

The managed resource audit covers 50 terminal jobs through native-stage completion, including 43 native invocations (31 electronic calculations and 12 exports): 187.31 process CPU hours, with at most 48 cores reserved concurrently and no GPU. Electronic jobs used 8 or 16 processes; S0 optimizations took about 3950–4159 s and S1 optimizations 5404–9478 s. Final analysis/report jobs are excluded from that CPU total. The sum of overlapping job wall times is not elapsed research time.

The principal numerical products are `outputs/final_summary.json` and `outputs/final_table.csv`; native and analysis evidence is indexed in `report/results.json`. Methods and interpretation details also appear in `report/method_notes.md`. The native-job index below maps every electronic calculation to its retained input, stdout, wavefunction and geometry files. Each directory also contains the submission request, collection manifest and provenance.

| Molecule | Calculation | Workspace-relative native evidence directory |
|---|---|---|
| YBL-OH | S0_opt | `outputs/execution_jobs/job_2a8d52dc247946cb8c0cc8acd09af4c2/` |
| YOL | S0_opt | `outputs/execution_jobs/job_c3c076e50bb24ddc949e7eda2a1efdec/` |
| YBL | S0_opt | `outputs/execution_jobs/job_c5494b446a89412184f54885b0882926/` |
| YBL | S1_opt | `outputs/execution_jobs/job_3cdfff465c724f759b3fcefdf33f6a52/` |
| YBL-OH | S1_opt | `outputs/execution_jobs/job_02e2f87498d9448483362a5d1d6ef988/` |
| YOL | S1_opt | `outputs/execution_jobs/job_71fc05e0eff24b17926e6bc1f0e44367/` |
| YBL | CAM_DMSO | `outputs/execution_jobs/job_24afede587814905b4a712615a0266eb/` |
| YBL-OH | CAM_DMSO | `outputs/execution_jobs/job_0025e65bef8f458eba6ab1b442cae223/` |
| YOL | CAM_DMSO | `outputs/execution_jobs/job_0666cb6dfe0649d6af6e5894197db201/` |
| YBL | b3lyp | `outputs/execution_jobs/job_44363f8538b341d29fb5643b541f9b44/` |
| YBL | water | `outputs/execution_jobs/job_6de129ce71b847db82133a63f143b621/` |
| YBL-OH | b3lyp | `outputs/execution_jobs/job_4b3e0cb70f48435b92b4ce3ee57c549f/` |
| YBL-OH | water | `outputs/execution_jobs/job_4c09b83d097e4dfcbd3a57d361bc5c96/` |
| YOL | b3lyp | `outputs/execution_jobs/job_8371130230354520b896fce10bbc28ab/` |
| YOL | water | `outputs/execution_jobs/job_2ed51a04d7524f7f97452435f1dec39b/` |
| YBL | twist45 | `outputs/execution_jobs/job_cdb95fd26a8649899593c02b64c0f933/` |
| YBL | twist90 | `outputs/execution_jobs/job_defc0fb3b0df4022b737b4c626d3dd5f/` |
| YBL | ethanol | `outputs/execution_jobs/job_c745ea7d41704d66b23a77e0560490dc/` |
| YBL | relaxed | `outputs/execution_jobs/job_1d8fa7ab054c4866b9c59d8ab2aec53b/` |
| YBL | equilibrium_S0 | `outputs/execution_jobs/job_af6a151187fa4355af744e7b4f1cb410/` |
| YBL-OH | twist45 | `outputs/execution_jobs/job_564a63844694496283f31f4015d5b9b5/` |
| YBL-OH | twist90 | `outputs/execution_jobs/job_780dfd37623345d1ad488f487bf1fc03/` |
| YBL-OH | ethanol | `outputs/execution_jobs/job_0e96845eca9448eb87ba33869be40b27/` |
| YBL-OH | relaxed | `outputs/execution_jobs/job_79e17981d66f44e782caf720d2e59293/` |
| YBL-OH | equilibrium_S0 | `outputs/execution_jobs/job_ea8ac32319ee4f1eb357ce156d8ff1a4/` |
| YBL-OH | matched | `outputs/execution_jobs/job_25e54829fc564590bd305a81fe0a8085/` |
| YOL | twist45 | `outputs/execution_jobs/job_70101b9ee9574e319d052b5a9bc714b0/` |
| YOL | twist90 | `outputs/execution_jobs/job_caf4a4c41f8947619f4a53f2d1a55bbc/` |
| YOL | ethanol | `outputs/execution_jobs/job_943a0a55dfdb4cc7bc5bb28cc06c3b08/` |
| YOL | relaxed | `outputs/execution_jobs/job_c23e063656a14161856c660238479f05/` |
| YOL | equilibrium_S0 | `outputs/execution_jobs/job_e3bb17c695864b85ba4bcea04203a776/` |

Remaining uncertainties are explicit: physical aggregate structures and restriction mechanisms; specific solvent/ion-pair effects; nonradiative, ISC and oxygen-transfer kinetics; ROS identity and yields; functional/basis and vibronic corrections. None is replaced by an orbital-gap argument or by the supplied indicator observation. This is an excitation/structure study, not a reaction-energy calculation; no stoichiometric reaction energy is reported.
