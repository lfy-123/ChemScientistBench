# Molecular account of luminescence and light-induced ROS-related behavior of YBL-OH, YBL, and YOL

## Direct answer

YBL-OH, YBL, and YOL are variants of one **donor–π–acceptor chromophore**, not three electronically unrelated dyes. A neutral diphenylamino donor is connected through a phenyl–thiophene–(E)-vinyl conjugated pathway to a cationic aromatic acceptor. The shared framework gives a low-energy, strongly allowed excitation with donor-weighted occupied-orbital character and acceptor/linker-weighted virtual-orbital character.

At the matched vertical PBE0-D3BJ/def2-SVP TDA level in CPCM(DMSO), the S1 energies are **2.128533 eV (582.5 nm), 1.948713 eV (636.2 nm), and 1.957119 eV (633.5 nm)** for YOL, YBL, and YBL-OH, respectively. The corresponding oscillator strengths are **1.979212, 2.030863, and 2.020728**. These are vertical state energies, not measured emission maxima or fluorescence efficiencies.

Two molecular comparisons explain the main similarities and differences:

1. **Acceptor extension matters.** Replacing YOL's pyridinium with the fused quinolinium of YBL lowers S1 by **0.179820 eV in DMSO** and **0.177167 eV in ethanol**, and lowers T1 by **0.134 eV**. The acceptor-ring LUMO population increases from **0.406674** in YOL to **0.485424** in YBL. The state-energy and spatial evidence therefore agree: the larger acceptor produces a red shift and greater acceptor participation.
2. **The terminal hydroxyl is not a large intrinsic chromophore perturbation in this model.** YBL minus YBL-OH is only **−0.008406 eV for S1 in DMSO**, **−0.008112 eV in ethanol**, and **−0.013 eV for T1**. Their NTO occupations and orbital distributions are also nearly identical. Tail-dependent aggregation, solubility, ion pairing, or nonradiative dynamics remain possible, but a large isolated-chromophore OH effect is unsupported.

The calculated vertical T1 energies are **1.397, 1.263, and 1.276 eV**, and S1−T1 separations are **0.732, 0.686, and 0.681 eV** for YOL, YBL, and YBL-OH. Low-lying triplets make triplet-related photochemistry **energetically plausible if triplets are populated**. They do **not** establish an ISC rate, triplet yield, singlet-oxygen or total-ROS yield, oxygen-reaction mechanism, or molecular photochemical rate constant. Likewise, a DCFH response difference alone is not such a rate constant.

The small static solvent shifts do not establish the mechanism of the supplied fluorescence enhancement. For YOL, S1 changes by only **+0.001724 eV from DMSO to ethanol** and **+0.028033 eV from DMSO to water**. Monomer continuum calculations cannot distinguish aggregation, conformational restriction, viscosity, local solvation, or altered nonradiative decay; therefore the aggregation-sensitive emission mechanism remains unresolved.

## 1. Structures and physical-state correspondence

The supplied identities were implemented as explicit-H structures and checked in a managed RDKit job. All are singly charged organic cations with singlet ground-state references; Br− was excluded from the isolated-cation calculations.

| Species | Formula | Atoms including H | Main acceptor | Ring-N tail |
|---|---|---:|---|---|
| YOL | C38H41N2S+ | 82 | pyridinium | N-(CH2)8-CH3 |
| YBL | C42H43N2S+ | 88 | quinolinium | N-(CH2)8-CH3 |
| YBL-OH | C41H41N2OS+ | 86 | quinolinium | N-(CH2)8-OH |

Each has 15 RDKit rotatable bonds. One ETKDGv3 conformer (seed 20261204) was MMFF94-optimized and then optimized with GFN2-xTB. This is a **single-conformer study**, not a conformational ensemble or a global-minimum search.

The converged GFN2-xTB energies are −111.002610561827, −120.602385305021, and −121.493609262683 hartree for YOL, YBL, and YBL-OH. Because the stoichiometries differ, these absolute energies are provenance values and are not used as relative stabilities.

Identity evidence:

- `data/inputs/system.json`
- `outputs/execution_jobs/job_823850198e1f415f8cdce402dfae05f6/outputs/identity_check.json`
- `code/build_dyes.py`

Optimized coordinates:

- `outputs/execution_jobs/job_313ae2fad54e47549d2c33db6dcec39a/outputs/optimize_geometry/xtb/6b135d6ee901/xtbopt.xyz`
- `outputs/execution_jobs/job_501aca6d228344518d650a2d74990338/outputs/optimize_geometry/xtb/2de8d79bf6d2/xtbopt.xyz`
- `outputs/execution_jobs/job_0a6c17c171ee4bba975055d6f6c05fcf/outputs/optimize_geometry/xtb/a574cb3f9c78/xtbopt.xyz`

## 2. Action sequence and computational settings

1. **Identity and initial structures:** managed RDKit 2025.9.5 analysis, ETKDGv3 seed 20261204, MMFF94, one conformer per cation.
2. **Geometry screening:** `optimize_geometry` on the `xtb` backend, GFN2, charge +1, zero unpaired electrons, normal optimization; 8 CPU cores and 8192 MiB requested per structure.
3. **Singlet excitations:** `calculate_excited_states` on the `orca` backend, PBE0-D3BJ/def2-SVP, CPCM(DMSO), TDA, six roots, ETol=RTol=1e−6, charge +1, multiplicity 1.
4. **Matched singlet/triplet/NTO calculations:** native ORCA 6.1.1 decks with the same geometries and model, `nroots 6`, `tda true`, `triplets true`, `DoNTO true`, `NTOStates 1,2,3`, `NTOThresh 1e-4`, and `IROOT 1`; 16 CPU cores and 32768 MiB requested per native job.
5. **Spatial analysis:** managed `orca_2json` exports of MO coefficients, basis shells, and AO overlap matrices. A managed NumPy 2.4.6/RDKit analysis used spherical-harmonic shell sizes s,p,d,f,g = 1,3,5,7,9 and the signed partition `q_i = c_i(Sc)_i/(c^TSc)`. Explicit hydrogens were assigned to their heavy atoms and ring membership defined the fragments.
6. **Sensitivity:** all three dyes in CPCM(ethanol); YOL additionally in CPCM(water), gas phase, and with ωB97X-D3/def2-SVP CPCM(DMSO). YOL was also optimized with PBE0-D3BJ/def2-SVP CPCM(DMSO), Normal convergence and at most 200 steps, followed by TDA at that geometry.
7. **Consolidation:** managed parsing of native logs and Action results. The final summary is `outputs/execution_jobs/job_29dee2fae3f34f0dba31ff2aceb36962/outputs/photophysics_summary.json`; its compact table is `outputs/execution_jobs/job_29dee2fae3f34f0dba31ff2aceb36962/outputs/photophysics_table.csv`.

All principal comparisons use the same geometry type, basis, functional, charge, multiplicity, and solvent within each pair. The sensitivity entries deliberately change one specified model condition and are not mixed into the matched comparisons. Electronic-structure calculations contain no finite-temperature sampling or thermal ensemble. The supplied experimental observations do not specify temperature.

Native decks and logs:

- YOL: `code/yol_native_tddft.inp`; `outputs/execution_jobs/job_080fae0b81b64167be6322744db0f7f9/stdout.log`
- YBL: `code/ybl_native_tddft.inp`; `outputs/execution_jobs/job_43a56cad16724c7ab8fcfb24e40a0e7d/stdout.log`
- YBL-OH: `code/ybloh_native_tddft.inp`; `outputs/execution_jobs/job_48745870ec274f87ae9052baf46aa73c/stdout.log`

## 3. Singlet excitation and spatial electronic evidence

### 3.1 Matched vertical states

| Quantity | YOL | YBL | YBL-OH |
|---|---:|---:|---:|
| S1, CPCM(DMSO), eV | 2.128533 | 1.948713 | 1.957119 |
| Equivalent wavelength, nm | 582.5 | 636.2 | 633.5 |
| Oscillator strength | 1.979212 | 2.030863 | 2.020728 |
| S1, CPCM(ethanol), eV | 2.130257 | 1.953090 | 1.961202 |
| Ethanol oscillator strength | 1.959915 | 2.014880 | 2.004950 |
| Native T1, CPCM(DMSO), eV | 1.397 | 1.263 | 1.276 |
| Native S1−T1, eV | 0.732 | 0.686 | 0.681 |
| Native T2, eV | 2.333 | 2.136 | 2.156 |
| Native S1−T2, eV | −0.204 | −0.187 | −0.199 |
| Leading S1 NTO occupation | 0.982913 | 0.981814 | 0.981919 |

The native S1 values printed to three decimals are 2.129, 1.949, and 1.957 eV; the listed native gaps use those printed values. The higher-precision Action values are used for the singlet comparisons. Negative S1−T2 means T2 lies above S1 in this vertical model. T2 proximity is not an ISC-rate calculation.

Primary Action results:

- `outputs/execution_results/0980d805951de0aac70d326c0ebb115beb2f5198dabe089f828537d87ec6bc03.json`
- `outputs/execution_results/b1225e35da74836e3c106a9f244f0a9ace5c859fc0bd8fdd162a896ae66dff55.json`
- `outputs/execution_results/b2ef5db84204e377ee371d21465d09bc70badfe89cb8e2d60edc4ebe1873828c.json`

### 3.2 Orbital distributions are corroboration, not a substitute for state energies

| Ground-state quantity | YOL | YBL | YBL-OH |
|---|---:|---:|---:|
| HOMO–LUMO gap, eV | 2.408200 | 2.208316 | 2.219147 |
| Acceptor-ring LUMO population | 0.406674 | 0.485424 | 0.493627 |
| Outer N-phenyl HOMO population | 0.402465 | 0.394786 | 0.398053 |
| Donor-N HOMO population | 0.171291 | 0.170221 | 0.170006 |
| Thiophene LUMO population | 0.253866 | 0.219692 | 0.216379 |
| Vinyl LUMO population | 0.212006 | 0.181777 | 0.179912 |

The HOMO is concentrated on the donor and its phenyl rings, while the LUMO has large acceptor, thiophene, and vinyl contributions. Together with leading NTO occupations near 0.982, this supports a shared, relatively compact one-pair excitation motif with donor-to-acceptor spatial displacement. The larger quinolinium acceptor-ring LUMO population in YBL/YBL-OH supplies the spatial counterpart to their lower S1 energies.

These are **signed ground-state Mulliken-style MO partitions**, not direct excited-state hole/electron fractions. Fragment-resolved NTO densities were not calculated. The HOMO–LUMO gaps corroborate the acceptor trend but are not used in place of the TDA excitation energies.

Evidence:

- `code/mo_export.json.conf`
- `code/analyze_orbitals.py`
- `outputs/execution_jobs/job_4c23b271d5384c39b2dc1915a4947bf1/outputs/orbital_spatial_summary.json`

## 4. What changes—and what does not

### Pyridinium versus quinolinium

The YBL−YOL S1 difference is −0.179820 eV in DMSO and −0.177167 eV in ethanol. T1 decreases by 0.134 eV, the HOMO–LUMO gap decreases by 0.199884 eV, and the acceptor-ring LUMO population increases by 0.078750. This consistency across state energies and orbital space is the main calculated structure–property relationship.

### Nonyl versus 8-hydroxyoctyl

YBL−YBL-OH is −0.008406 eV for S1 in DMSO, −0.008112 eV in ethanol, and −0.013 eV for T1. The leading S1 NTO occupations differ by only about 0.000104. These calculations therefore do not support assigning an observed photophysical distinction primarily to a large intrinsic electronic effect of the terminal OH. They do not exclude an environmental effect of OH on solubility, aggregation, local polarity, hydrogen bonding, or nonradiative dynamics.

## 5. Aggregation-sensitive emission: evidence and boundary

The supplied observation is increasing fluorescence as ethanol rises from 0 to 99 volume percent in DMSO/ethanol. The calculations establish strong low-energy singlet transitions and small matched solvent-energy shifts, but not the intensity mechanism.

For YOL at fixed geometry:

| Model condition | S1, eV | S1 wavelength, nm | Oscillator strength |
|---|---:|---:|---:|
| Gas phase | 1.930321 | 642.3 | 1.769633 |
| CPCM(ethanol) | 2.130257 | 582.0 | 1.959915 |
| CPCM(DMSO) | 2.128533 | 582.5 | 1.979212 |
| CPCM(water) | 2.156566 | 574.9 | 1.962484 |
| ωB97X-D3, CPCM(DMSO) | 2.681589 | 462.4 | 2.296317 |
| PBE0 at DFT-optimized geometry, CPCM(DMSO) | 2.215075 | 559.7 | 1.441020 |

The DMSO→ethanol shift is +0.001724 eV, and DMSO→water is +0.028033 eV. A static dielectric change alone therefore does not explain a large emission-intensity turn-on. In contrast, changing functional shifts YOL S1 by +0.553056 eV, and changing the xTB geometry to the DFT-optimized geometry shifts it by +0.086542 eV. The 0.751268 eV spread across all tested YOL conditions mixes model changes and is not a statistical confidence interval.

No aggregate, conformational ensemble, explicit-solvent, viscosity, excited-state-relaxation, or nonradiative-rate calculation was performed. It would therefore be unsupported to label the mechanism proven AIE, restriction of intramolecular motion, or any other specific kinetic explanation.

Sensitivity evidence:

- `outputs/execution_results/d4594722fc8ffae171f8dd81f1b070b705d40a32a848b5a92cb30b6348bee1b5.json`
- `outputs/execution_results/df095c6b0544bef92d2b6ef3dcaaa07ab8b1f8bc913a3bd2cef44d0d52259c90.json`
- `outputs/execution_results/fb63d3b9ffd1c7942610231116c31480ada505adeb756c73cdbc696dd3d09abb.json`
- `outputs/execution_results/4e6ef0b6fec088dd0e4f573986fa9031bfe4b27fe78252b82e68f1cbb9909222.json`
- `outputs/execution_results/0ab413bfb2a2ddbbe55538f8f22bd664ec58f4aa78cdf5034e341d08f7466be1.json`
- `outputs/execution_results/342c617fd05d40e45427c6afc93b79abf2b4ee4cff603aff82a2e846f03bdc1c.json`
- `outputs/execution_results/4fe565c2572aa82a693b2b77d881bfe37f6561a7e58db82f5dcd35b3854ce315.json`
- `outputs/execution_jobs/job_342294b9efd84e0b8d6a5e11cc4f6cd5/outputs/optimize_geometry/orca/16a5a00af981/job.out`

## 6. ROS-related behavior: energetic propensity is not kinetics

The supplied experiment reports a light-dependent total-ROS-indicator increase at **470 nm**, **50 mW cm−2**, dye **5 μM**, and DCFH **10 μM in PBS**. The calculations show that all three cations have low vertical T1 energies and sub-eV vertical S1−T1 separations. This supplies a common energetic framework for discussing triplet-related photochemistry.

It does not establish:

- that ISC is fast or that its efficiency differs between dyes;
- that T1 relaxes to a particular geometry or reacts with oxygen;
- that singlet oxygen, superoxide, peroxide, or another specific ROS is formed;
- a ROS quantum yield, DCFH conversion yield, or molecular rate constant;
- that a DCFH intensity difference ranks intrinsic ISC or ROS-generation rates.

Those distinctions require spin–orbit/kinetic calculations, oxygen pathways, and/or calibrated photophysical experiments. They were outside the performed work. No ROS yield or molecular rate constant is reported here.

## 7. Failed, incomplete, and superseded work

- All three native ORCA jobs converged their SCF and terminated normally. However, the requested `UPOP` excited-state population analysis failed because ORCA could not read the unrelaxed density matrix. For example, `outputs/execution_jobs/job_080fae0b81b64167be6322744db0f7f9/stderr.log` records failure to read `yol_native_tddft.cispur.singlet.iroot0`. No UPOP population table is claimed. The separately printed excitation energies and NTO occupations remain usable.
- Orbital analysis jobs `job_7cecc68d4eda45568f4f9a79e9e8fd99` and `job_71a0abb5e87e45969cf84ffa4926d651` failed on Cartesian-versus-spherical basis dimensions and explicit-hydrogen indexing, respectively. Their stderr logs are retained. The subsequent v3 job ran but used an incorrect aromatic graph traversal; its output is retained only as superseded provenance. Final populations come exclusively from the corrected ring-based v4 job `job_4c23b271d5384c39b2dc1915a4947bf1`.
- The first xTB batch had incorrectly scoped structure paths. Failed statuses are preserved in `outputs/execution_jobs/job_74274836e7634ef5bb9b3681f9ecc63a/status.json`, `outputs/execution_jobs/job_d4e5a27eb1a5496f873984cd6ead83f6/status.json`, and `outputs/execution_jobs/job_113ff5c6d81c4b2d84612eb38e294eb5/status.json`. The corrected converged structures listed above were used.
- Fragment-resolved NTO densities, relaxed excited states, vibronic spectra, aggregate structures, spin–orbit coupling, ISC/fluorescence/nonradiative rates, oxygen reactions, and ROS yields were not calculated.
- Ground-state dipoles were calculated but are not used for a donor–acceptor ranking: dipoles of net-charged molecules are origin-dependent and add no necessary discriminating evidence.

## 8. Actual resource use

The evaluator budget was **48 logical CPU cores, 204800 MiB memory, and no GPU**. No GPU was used. Final resource queries showed no running or queued jobs.

The run inventory after consolidation contained 38 entities: 36 computation jobs and 2 batches. The earlier complete terminal inventory had 31 successful jobs, 3 failed jobs, and 3 invalid requests; the final successful summary rerun adds one successful computation. These counts include superseded/failed work and are not counts of independent scientific conclusions.

Recorded examples of native wall times and sampled peak host-process-tree RSS are:

| Native job | CPU request | Memory request | Wall time | Peak process-group RSS |
|---|---:|---:|---:|---:|
| YOL singlets/triplets/NTO | 16 cores | 32768 MiB | 1096.60 s | 66072228 KiB |
| YBL singlets/triplets/NTO | 16 cores | 32768 MiB | 1319.16 s | 67332516 KiB |
| YBL-OH singlets/triplets/NTO | 16 cores | 32768 MiB | 1215.20 s | 69300888 KiB |

For YOL, YBL, and YBL-OH, the recorded native user+system CPU times are approximately 13309.08, 15978.63, and 14824.92 s, respectively. Process-group RSS is sampled aggregate usage and is not per-process memory. The final orbital analysis took 3.00 s with 8 cores requested; the final summary took 1.07 s with 4 cores requested. Detailed resource records are in the respective `status.json` files under `outputs/execution_jobs/<job_id>/`.

## 9. Unresolved questions

1. Which aggregate, conformational, or local-environment change controls the observed emission turn-on?
2. What are the relaxed S1/T1 geometries, radiative and nonradiative rates, and ISC efficiencies?
3. Which ROS species and oxygen-reaction pathways operate in PBS, and how does DCFH response map to their yields?
4. Do terminal-OH effects emerge through solubility, ion pairing, hydrogen bonding, aggregation, or local environment rather than through the small intrinsic chromophore shift calculated here?

The structured, linked version of the hypotheses, investigations, evidence, conclusions, and limitations is in `report/results.json`.
