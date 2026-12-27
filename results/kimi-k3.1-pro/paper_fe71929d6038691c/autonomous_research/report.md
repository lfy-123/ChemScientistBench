# Relative BIPHEP handedness in [{RuCl(BIPHEP)}2(μ-Cl)3]−

## Direct answer

The two relative-handedness classes are **not calculated to be thermodynamically equivalent** at 298.15 K. For the intact anion modeled as a closed-shell singlet in a THF continuum, the **like-handed arrangement (RR/SS) is preferred** over the unlike arrangement (RS/SR).

The principal comparison uses converged r2SCAN-3c/CPCM(THF) geometries and full frequency calculations at those geometries:

- ΔE(unlike−like) = **+2.26499 kcal mol−1**.
- ΔH_qh(unlike−like) = **+2.48047 kcal mol−1**.
- ΔS_qh(unlike−like) = **+1.63373 cal mol−1 K−1**, so TΔS = +0.48710 kcal mol−1.
- **ΔG_qh(unlike−like) = +1.99338 kcal mol−1 at 298.15 K.**

Here and below, “unlike−like” is the sign convention: a positive value favors like. These are molecular free-energy differences for two local stationary-point representatives, not crystal packing energies or a claim that every possible conformer has been sampled.

Using RT = 0.59248495 kcal mol−1,

    K = p_unlike / p_like = exp[−ΔG/(RT)] = 0.03458.

Normalizing one representative of each class gives **96.66% like and 3.34% unlike**. GoodVibes symmetry corrections are enabled; its C2/C1 distinction for the two r2SCAN-3c geometries is already included in these molecular G_qh values. The percentages are a two-minimum model estimate, not an absolute solution population. They do not imply that RR is more abundant than SS: RR and SS are enantiomers and remain equally populated in an achiral environment.

## Model and conventions

- Target: intact C72H56Cl5P4Ru2−, 139 atoms, charge −1, two Ru(II) centers, multiplicity 1.
- Each Ru has one chelating unsubstituted BIPHEP ligand, one terminal chloride, and shares three bridging chlorides with the other Ru. This preserves the face-sharing bioctahedral Ru2Cl5 core.
- “Like” denotes RR or SS; “unlike” denotes RS or SR. Signed biphenyl dihedrals provide an internally consistent relative-handedness descriptor; they are not independent absolute-CIP assignments.
- Primary electronic environment: isolated anion in **CPCM(THF)**. Screening: GFN2-xTB in vacuum. Additional electronic checks: PBEh-3c/CPCM(THF) and explicit native GFN2/ALPB(THF) single points.
- Thermochemistry: **298.15 K, 1 mol L−1 standard state**, unscaled frequencies, GoodVibes 4.3.0 Grimme quasi-harmonic entropy with a 100 cm−1 cutoff, Head–Gordon quasi-harmonic enthalpy with a 100 cm−1 cutoff, per-conformer free-rotor treatment, symmetry correction enabled, and imaginary-frequency retention policy. No imaginary modes occurred.
- Diethylammonium and crystal solvent were not included in the quantum model. GoodVibes warns that enthalpy and entropy cannot be rigorously separated when implicit-solvation energies are used; the reported quasi-harmonic values should therefore be treated as model estimates.

## Crystal recovery and candidate construction

The C2/c CIF contains eight listed symmetry operations, including inversion, with Z = 4 and a measurement temperature of 183.1 K. A managed pymatgen analysis expanded all operations and propagated periodic-image shifts when recovering connected components. It found four complete 139-atom C72H56Cl5P4Ru2 anions and four complete 17-atom C4H12N cations in the expanded cell, consistent with Z = 4. One anion was exported without altering experimental coordinates.

The recovered anion has Ru···Ru = 3.31953 Å. Both ligand dihedrals are +72.781°, so the selected representative is like-handed. The centrosymmetric crystal necessarily also contains its inversion-related enantiomer. Thus, the structure reports **relative handedness within each anion**, not an enantiopure bulk sample. Although the formula line lists four ether molecules, the supplied atom-site coordinates contain no oxygen atoms; no solvent coordinates were invented.

The unlike candidate was made by reflecting one entire BIPHEP ligand through a plane containing its two P atoms and the mean of the four-carbon biphenyl path. Both P anchors remained fixed, all Ru and Cl coordinates were unchanged exactly, and the maximum Ru–P change on reflection was 0 Å. The resulting initial dihedrals were −72.781° and +72.781°, versus +72.781° and +72.781° for like. Both candidates retained exactly the required formula, charge, atom count, and connectivity.

## Optimization and stationary-point verification

GFN2 normal optimizations converged for both candidates in vacuum. r2SCAN-3c/CPCM(THF) Tight optimizations (maximum 100 steps) then converged for both candidates. Relative handedness survived both refinements:

| Geometry | Ligand dihedral 1 (°) | Ligand dihedral 2 (°) |
|---|---:|---:|
| Experimental like | +72.781 | +72.781 |
| Like GFN2 | +76.714 | +76.704 |
| Unlike GFN2 | −68.429 | +75.570 |
| Like r2SCAN-3c | +70.852 | +70.858 |
| Unlike r2SCAN-3c | −66.046 | +69.720 |

The like r2SCAN-3c core closely resembles experiment: core RMSD = 0.06404 Å and all-mapped-atom RMSD = 0.40456 Å. Four unlike Ru–P distances span 2.26082–2.28352 Å, and its six bridging Ru–Cl distances span 2.43746–2.61343 Å, supporting an intact chelated, triply bridged framework.

Native ORCA frequency jobs gave normal termination and complete 417-mode blocks (six trivial translational/rotational modes plus 411 real vibrational modes) for both r2SCAN-3c structures. Neither has a negative/imaginary frequency. GFN2 Hessian/GoodVibes analyses likewise found 411 real vibrational modes and no imaginary modes for both candidates. These calculations therefore compare local minima rather than unverified optimized coordinates.

## Energy and population evidence

| Level and geometry | Like energy (Eh) | Unlike energy (Eh) | Δ(unlike−like), kcal mol−1 | Quantity |
|---|---:|---:|---:|---|
| GFN2 vacuum optimized | −222.597755128326 | −222.592837634832 | +3.08577 | electronic energy |
| GFN2 GoodVibes | −221.680365452501 | −221.676777013105 | +2.25178 | G_qh, 298.15 K |
| r2SCAN-3c/CPCM(THF) optimized | −6633.560295505265 | −6633.556686006798 | +2.26499 | electronic energy |
| r2SCAN-3c GoodVibes | −6632.605796841873 | −6632.602620191422 | **+1.99338** | G_qh, 298.15 K |
| PBEh-3c/CPCM(THF) at r2SCAN geometries | −6624.017676346106 | −6624.013884391919 | +2.37949 | electronic single points |
| GFN2/ALPB(THF) at GFN2 vacuum geometries | −222.692271325497 | −222.689417814860 | +1.79060 | electronic single points |

The r2SCAN frequency-log energies reproduce the optimization difference: +2.26536 kcal mol−1. All four independent electronic comparisons and both free-energy comparisons favor like; the preference is not an artifact of one energy model. PBEh-3c and ALPB calculations are sensitivity checks only, not separately optimized free-energy surfaces.

## Molecular interpretation

The like arrangement retains a symmetric pair of relatively close inter-BIPHEP pendant-phenyl contacts. At r2SCAN-3c, the two closest centroid separations are 4.42294 and 4.42336 Å, with plane-normal angles of 42.06° and 42.09°, and four non-hydrogen inter-ligand contacts below 3.6 Å. The shortest such contact is C···C = 3.54287 Å. The experimental like anion similarly has an equivalent pair at 4.48691 Å and 50.14°.

The unlike r2SCAN-3c minimum loses that equivalent pair: its two shortest pendant-ring centroid separations are 4.77938 Å (normal angle 84.94°) and 4.98445 Å (17.52°), with only one non-hydrogen inter-ligand contact below 3.6 Å (C···C = 3.57830 Å). Relaxation therefore breaks the symmetric inter-ligand complementarity seen in like and produces a less balanced contact geometry.

This is consistent with **better cooperative phenyl packing/dispersion and lower geometric distortion in like**, helping overcome the slightly favorable unlike entropy. It is structural/mechanistic evidence, **not a separately quantified dispersion or inter-BIPHEP interaction energy**. No interaction-energy decomposition was performed. The shortest overall inter-ligand contact in unlike (H···H = 2.21136 Å) is not a close stacked-phenyl pair and must not be confused with the shortest heavy-atom contact (3.57830 Å).

## Salt, enantiomeric composition, and scope

The calculations address an isolated intact anion in implicit THF at 298.15 K. They do not compute the 183.1 K C2/c lattice, diethylammonium interactions, crystal-solvent effects, or packing free energies. Agreement between the preferred like class and the crystallographically observed anion is supportive, but a single observed crystal geometry is not itself a thermodynamic population measurement.

RR and SS remain an enantiomeric pair; RS and SR describe the opposite relative arrangement. The centrosymmetric crystal contains inversion-related enantiomers, and no enantiomeric excess is inferred. Ligand exchange, axial-racemization/interconversion barriers and kinetics, catalytic performance, crystal populations, and absolute solution populations outside the chosen model are outside scope.

## Execution record and limitations

Important successful jobs:

- Crystal recovery: `job_5a34fb1071fb4be09005ec5f5b522c92`.
- Candidate construction: `job_e538aa1c88c6455f8e25fec15545f8cb`.
- GFN2 optimizations: `job_a575df39320d4941a273c1b9308ed0ac` (like), `job_013ee03754aa432fb85793aa0466e4ea` (unlike).
- r2SCAN-3c optimizations: `job_46814ea23021473d98139d15956e83e1` (like), `job_306adf5e353546c4a59788454b313712` (unlike), using 24 CPU cores and 65,536 MiB each; elapsed times 19,831.99 s and 24,958.85 s.
- r2SCAN-3c frequencies: `job_b901e7b964804d0c8f431a7add612354` (like, 43,004.27 s), `job_577f30b7f22e4aac8b87953823236813` (unlike, 44,549.56 s), 24 cores and 65,536 MiB each.
- GoodVibes r2SCAN-3c analyses: `job_9548f38a85f34889a3ae77cef2840418` and `job_dd4b6866d4ef43ddb28728209a8c6c54`.
- PBEh-3c single points: `job_9fcde8db880344538c810914a185fbbf` and `job_9239560bd8b94bc78ec5104d3fe59bda`.
- Explicit ALPB checks: `job_ccf1d74952604a1fa496253bed09e0eb` and `job_24fb1b0308774919a0abba9fe8318991`.
- Corrected atom-class/contact analysis: `job_1f16a8e1b21f49eda2afb578d0f10073`; final auditable arithmetic: `job_665547cb694c46eab14f7b7ccf7a67c6`.

The resource envelope was 48 logical CPU cores, 204,800 MiB memory, and no GPU. GFN2 optimizations used 16 cores and 16,384 MiB each; explicit ALPB single points used 8 cores and 8,192 MiB each; GoodVibes/final analyses used one core.

Earlier crystal-recovery, GoodVibes-input, and interaction-analysis failures remain preserved under their respective `outputs/execution_jobs/` paths and were not used as evidence. An initial nominal GFN2/ALPB Action batch (`batch_ee8530ab365e4a4a89f04d380536da71`) was rejected as solvent evidence because inspection showed no `--alpb thf` in the executed command; explicit native xTB ALPB calculations replaced it. An earlier structural-analysis contact field was rejected because ligand sets accidentally included core atoms. The first completed contact analysis also mislabeled H···H distances as heavy-atom distances; `job_1f16a8e1b21f49eda2afb578d0f10073` explicitly separates all-atom, non-H, and C···C records and supersedes both earlier contact analyses.

The study is not an exhaustive conformational search. Only one minimum of each relative-handedness class was refined at the primary DFT level. No counterion quantum calculation, explicit crystal-solvent model, transition-state search, dynamics, or uncertainty calibration was performed. The modest ∼2 kcal mol−1 preference supports preferential population, not categorical exclusivity.

## Principal evidence paths

- `outputs/execution_jobs/job_5a34fb1071fb4be09005ec5f5b522c92/outputs/crystal_analysis.json`
- `outputs/execution_jobs/job_5a34fb1071fb4be09005ec5f5b522c92/outputs/experimental_anion.xyz`
- `outputs/execution_jobs/job_e538aa1c88c6455f8e25fec15545f8cb/outputs/stereoisomer_validation.json`
- `outputs/like_gfn2_vacuum.xyz`, `outputs/unlike_gfn2_vacuum.xyz`
- `outputs/like_r2scan3c_cpcm_thf.xyz`, `outputs/unlike_r2scan3c_cpcm_thf.xyz`
- `outputs/execution_jobs/job_b901e7b964804d0c8f431a7add612354/stdout.log`
- `outputs/execution_jobs/job_577f30b7f22e4aac8b87953823236813/stdout.log`
- `outputs/execution_results/d220835b4bd58a83fde27fb38b0a4802668d0e28c294909b3e33e82264f4929b.json`
- `outputs/execution_results/04ba87a6fe4c7c297327e6392461769fedb535ffe5cb0707100afaf77e6a15be.json`
- `outputs/execution_jobs/job_1f16a8e1b21f49eda2afb578d0f10073/outputs/interaction_metrics_v2.json`
- `outputs/execution_jobs/job_665547cb694c46eab14f7b7ccf7a67c6/outputs/final_analysis_v2.json`
