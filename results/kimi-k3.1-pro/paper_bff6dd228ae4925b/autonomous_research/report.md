# Charge-separation destinations in cis-[Pd₂(P)₂(F)₂]⁴⁺ and cis-[Pd₂(T)₂(F)₂]⁴⁺

## 1. Direct answer

**The fluorenone ligand F is the only energetically plausible internal charge-separation destination in both intact cages within the declared reference model.** After excitation of the donor, transfer to F is exergonic by **0.707 eV per event for P\*→F in C_P** and **1.090 eV per event for T\*→F in C_T** at the nominal inputs. The corresponding Pd-associated channels are strongly uphill, **+2.678 and +2.337 eV per event**, respectively. Both F-channel signs remain negative throughout the supplied optical sensitivity envelopes; both Pd-channel signs remain positive. The F-over-Pd preference within each cage is **3.385 eV (C_P)** and **3.427 eV (C_T)** and is algebraically independent of the optical crossing energy and Coulomb stabilization.

The nominal driving tendency for T\*→F exceeds that for P\*→F by **0.383 eV**. This cross-cage comparison is **conditional**, because it transfers free-ligand optical data into the cages and combines a DMSO data pair for C_T with an acetonitrile pair for C_P. It is not a measured absolute solution-free-energy ordering.

![Four-channel charge-separation energies](images/pet_channels.png)

### Physical model and units

For every channel I used the specified balance, with reduction and oxidation potentials on the same Fc/Fc⁺ scale:

\[
\Delta G_{\mathrm{PET,model}}(D^*\to A)
=e[E_{\mathrm{ox}}(D)-E_{\mathrm{red}}(A)]-E_{00}(D)-E_C .
\]

Numerically, in **eV per electron-transfer event**,

\[
\Delta G=E_{\mathrm{ox}}-E_{\mathrm{red}}-E_{00}-E_C .
\]

`E_C = +0.04 eV` is the supplied approximately 10 Å acetonitrile convention and is subtracted as a stabilization of the charge-separated pair. Negative ΔG denotes exergonic charge separation. A dielectric continuum check gives `14.3996/(36.6 × 10 Å) = 0.03934 eV`, consistent with that convention.

| Channel | Eox (V vs Fc/Fc⁺) | Ered(A) (V vs Fc/Fc⁺) | E00 (eV) | Arithmetic at EC=0.04 eV | ΔG (eV/event) | Optical-envelope ΔG (eV/event) |
|---|---:|---:|---:|---|---:|---:|
| P\*→F, C_P | +0.47, MeCN | −1.60, MeCN | 2.737 | 0.47−(−1.60)−2.737−0.04 | **−0.707** | **−0.825 to −0.651** |
| P\*→Pd, C_P | +0.47 | −4.985, computed effective reference | 2.737 | 0.47−(−4.985)−2.737−0.04 | **+2.678** | **+2.560 to +2.734** |
| T\*→F, C_T | +0.34, DMSO | −1.49, DMSO | 2.880 | 0.34−(−1.49)−2.880−0.04 | **−1.090** | **−1.100 to −1.079** |
| T\*→Pd, C_T | +0.34 | −4.917, computed effective reference | 2.880 | 0.34−(−4.917)−2.880−0.04 | **+2.337** | **+2.327 to +2.348** |

The F-channel optical windows are based on P `E00 = 2.681–2.855 eV` and T `E00 = 2.869–2.890 eV`. These are digitization/normalization scenarios, **not confidence intervals or total error bars**.

## 2. Molecular identities, structures and computational protocol

The ligand identities follow `data/system.json`:

- **P:** N-methyl phenothiazine bearing two pyridin-3-yl groups through ethynyl spacers (48 atoms including H). Its extended, rod-like bridge differs from T.
- **T:** a triarylamine donor joined directly by C–C bonds to two gem-dimethyl fluorene/pyridyl arms (90 atoms including H).
- **F:** 2,7-bis(pyridin-3-yl)fluorenone, retaining the C=O group (40 atoms including H).

![Ligand P](images/ligand_P.png)
![Ligand T](images/ligand_T.png)
![Ligand F](images/ligand_F.png)

Each assembled cation has two PdN₄ sites, four neutral ditopic bridges, donor/donor/F/F angular slots at 0°, 90°, 180° and 270°, and therefore the required adjacent/cis donor-donor and F-F sites. C_P has 178 atoms and C_T 262. There are no explicit counterions or crystal solvent molecules.

The action sequence was:

1. **Construction:** RDKit 2025.09.5 ETKDGv3, seed 20261204, 24 candidate embeddings per ligand, MMFF94 preoptimization with a soft 12.0–13.5 Å terminal-N restraint, and deterministic cage assembly (`code/build_cages.py`; `job_95fc3a9505854edca93f4bd6efea0423`).
2. **Geometry optimization:** xTB 6.7.1 GFN2, tight optimization, explicit **+4 singlet** cages and **neutral singlet** ligands. Correct-cage results are `job_cd627fbeecbd45b98b1d77863c997c78` (C_P) and `job_c7174143aaaf4953a1c247a9bf6b768b` (C_T); free-ligand jobs are `job_a46c428f952c4cbaa098a0ebde203d9b`, `job_6283a8f092d4444eb3483d8a999fd5a9`, and `job_5fef3a48886e430aa3b3f6bbb91685a3`.
3. **Ground-state DFT:** ORCA 6.1.1 PBE0/def2-SVP, RIJCOSX, TightSCF, CPCM(acetonitrile), **+4 singlet** single points on the GFN2 geometries (`job_746312b06db743b7ae14f837256007fe`, `job_81273ce6e6ac44f2908d0628a541fd83`). Free neutral ligands were treated identically.
4. **Reduced-state DFT:** vertical **+3 doublet** UKS calculations at the same geometry, with fresh and ground-MO-seeded SCF controls (`job_a1618d67310f43689bcf18333be2a01f`, `job_176c8eb534b6480ea0677db1930a896d`; `job_f12cff3b2e6d4bdfb5a6a6754d8c3468`, `job_a89bec34655c49d09581a7a6c8d3a1a9`). A targeted C_T test additionally swapped the alpha HOMO and F-localized LUMO+1 in the initial guess (`job_6645067ad99949c9ac97dd13c5962a20`); it converged to the same metal-spin-rich solution, so no distinct lower F-localized +3 solution was found.
5. **Local Pd model:** pyridyl-terminated PdN₄ fragments extracted from the actual cage geometries, followed by GFN2 optimization and vertical PBE0 **+2 singlet/+1 doublet** calculations (`job_e93a694dfbae419d8747686771cd8da5`, `job_ac28482f628f4684abf1bdb0326e41ec`, `job_1d5cef77496f4ac6af121620502d9519`).
6. **Fragment orbital analysis:** `orca_2json` exports of MO coefficients, basis shells and overlap matrices, followed by Mulliken gross-fragment weights `w_g = Σμ∈g cμ(Sc)μ / Σμ cμ(Sc)μ` (`job_e8bb7fcd6cfb4e539d5773deed8aa632`, `job_9626ee861f1a4712999a2c711455f16c`).
7. **Thermodynamic and sensitivity analysis:** the final four-channel arithmetic and isolated optical/Coulomb scenarios are in `job_c6165c8ad60d40df9ca690a56c6d678a`; structural metrics are in `job_7c1e39a997774a07988801a2715b8f03` and `job_864610d7a9264069bdff38c36412e6e3`.

All reported DFT runs reached normal termination; the reduced-state calculations used `SlowConv`, `LShift`, and `MaxIter 500`. These are fixed-geometry, zero-temperature electronic-energy and orbital analyses. No vibrational frequencies, entropic contributions, standard-state corrections, or finite-temperature thermochemical corrections were computed. Consequently, “ΔG” below always denotes the **specified reference-model free-energy balance**, not a fully calculated solution-phase free energy.

An early optimization batch mistakenly assigned neutral charge to the cage coordinates. Its C_P result was not used, and the C_T item was cancelled. The reported structures come only from the explicitly +4 runs. Invalid ORCA keywords (`NoFinalGrid`, an auxiliary-basis entry, and `ShiftUp`), RDKit API mistakes, and an unsuitable idealized Pd(pyridine)₄ start were corrected without using their failed outputs. `job_52ca9bddb8cf42f9932161e1fa594b2e` is cancelled and has no result; it is not scientific evidence.

## 3. Structural accommodation is not thermodynamic feasibility

Both GFN2-optimized +4 cages retain the intact cis-Pd₂L₄ connectivity and near-square-planar PdN₄ coordination:

| Metric | C_P | C_T |
|---|---:|---:|
| Pd–Pd (Å) | 13.7715 | 13.1969 |
| Pd–N range (Å) | 1.9955–2.0415 | 2.0076–2.1388 |
| cis N–Pd–N range (°) | 88.05–92.08 | 84.77–95.19 |
| trans N–Pd–N range (°) | 177.25–179.63 | 171.66–176.19 |
| N₄-plane RMSD, two nodes (Å) | 0.0274, 0.0114 | 0.0062, 0.0226 |
| donor terminal N–N spans (Å) | 14.8009, 14.8041 | 13.9650, 13.8836 |
| F terminal N–N spans (Å) | 12.6954, 12.7007 | 12.4973, 12.4806 |
| donor–F fragment-centroid distance (Å) | 6.9935 | 7.5513 |

Free GFN2 terminal N–N spans are **18.6041 Å (P), 12.8185 Å (T), and 12.6251 Å (F)**. P therefore contracts/bends by about 3.8 Å to bridge the two sites while retaining exceptionally regular coordination nodes. T changes its terminal span only moderately, but the bulky triarylamine/gem-dimethyl framework is accompanied by greater local node distortion in C_T, especially at Pd1. F stays near its free span in both cages.

Thus **both scaffolds structurally accommodate the defined cage**, but through different deformation modes. This says nothing by itself about PET signs or rates; accommodation and thermodynamic feasibility are separate findings.

## 4. Ground-state donor/acceptor behavior and chemical origin

### 4.1 Free-ligand comparisons

PBE0/def2-SVP/CPCM(acetonitrile) frontier values at the GFN2 geometries are:

| Ligand | HOMO (eV) | LUMO (eV) | KS gap (eV) |
|---|---:|---:|---:|
| P | −5.5115 | −1.8169 | 3.6946 |
| T | −5.1871 | −1.2317 | 3.9554 |
| F | −6.5380 | −2.6561 | 3.8819 |

T has the highest occupied orbital and is the stronger ground-state electron donor; F has the deepest acceptor orbital. Chemically, the triarylamine N/aryl donor framework and direct aryl conjugation in T favor hole formation, while the phenothiazine S/N core in P is also donor-active but less so in this orbital comparison. F acceptance is associated with the carbonyl-conjugated fluorenone π* manifold.

Vertical radical calculations support those assignments: P⁺ has 1.000 of its Mulliken spin on the donor core and 0.224 on S; T⁺ has 1.000 on the triarylamine framework (0.048 on the central N); F⁻ has 1.000 on fluorenone and 0.240 on carbonyl O. These populations identify localization, not a unique formal oxidation-state partition.

### 4.2 Intact-cage frontier states

| Cage / state | Energy (eV) | Donor weight | Pd weight | F weight |
|---|---:|---:|---:|---:|
| C_P HOMO | −5.7967 | P 0.99952 | 0.00028 | 0.00020 |
| C_P LUMO | −3.0566 | P 0.00209 | 0.00262 | **0.99529** |
| C_P LUMO+1 | −2.9897 | P 0.00106 | 0.00074 | **0.99820** |
| C_T HOMO | −5.3051 | T 0.999989 | 0.000008 | 0.000002 |
| C_T LUMO | −3.3973 | T 0.19671 | **0.44822** | **0.35507** |
| C_T LUMO+1 | −3.1360 | T 0.00898 | 0.01833 | **0.97269** |

The C_T donor HOMO lies **0.4916 eV above** the C_P donor HOMO, in the same direction as the supplied oxidation-potential change (+0.47 to +0.34 V). Both cage HOMOs are overwhelmingly donor-ligand centered. Both cages contain low-lying, strongly F-localized virtual states. However, the nominal C_T LUMO is mixed Pd/T/F and lies below the first strongly F-localized virtual. A metal-associated acceptor is therefore **not electronically absent**, especially in C_T; its energetic plausibility must be evaluated separately rather than inferred from a simple LUMO label.

## 5. Electron-localization and metal-reference cross-checks

Vertical one-electron addition to C_P gives a +3 doublet with **F spin 0.99729, Pd spin 0.00171, and P spin 0.00100**. The independently seeded SCF gives the same localization and an energy within 0.00015 eV of the fresh calculation. Its vertical electron attachment energy is 3.3070 eV.

The C_T +3 doublet instead has **Pd spin 0.59999, F spin 0.24457, and T spin 0.15543**, reproduced by the independent ground-MO-seeded control; its vertical attachment energy is 3.8211 eV. A further F-seeded occupation test, swapping alpha MO539 with the 97.3%-F LUMO+1 MO541, converged to the same state within **2.0×10⁻⁵ eV**, with Pd/F/T spins 0.59999/0.24458/0.15543. Thus even an explicitly F-targeted guess did not stabilize a separate F-localized +3 minimum at this level. This supports accessibility of the metal-spin-rich solution, but it is not proof of a clean, relaxed Pd(I) acceptor state or a substitute for the Fc-referenced balance.

The cage-derived PdN₄ fragment provides a further caution: its reduced +1 doublet has **Pd spin 0.01045 and pyridyl spin 0.98955**. Its vertical attachment energy, 8.2163 eV, would give an illustrative absolute-scale value `−4.8975 − 8.2163 = −13.1138 V vs Fc/Fc⁺`. That raw absolute value is not physically transferable to the intact cage and was **not used** for the reported PET channels. The useful result is that this nominally “metal reduction” model is ligand-spin dominated.

These calculations diagnose electronic localization. They do not by themselves assign formal Pd oxidation states or validate an experimental Pd(II)/Pd(I) reduction potential.

## 6. Computed Pd-associated reduction reference

To distinguish metal-associated acceptance from the measured F reduction without importing an unrelated absolute energy scale, I scanned the first 80 virtual orbitals of each intact +4 cage in the same PBE0/def2-SVP/CPCM calculation:

| Cage | F reference | First majority-Pd virtual | Computed offset | Effective Pd reduction reference |
|---|---|---|---:|---:|
| C_P | MO406, −3.056642 eV, F weight 0.9953 | MO438, +0.328506 eV, Pd weight 0.8678 | +3.385147 eV | **−4.985147 V vs Fc/Fc⁺** |
| C_T | MO541, −3.135975 eV, F weight 0.9727 | MO578, +0.290645 eV, Pd weight 0.7723 | +3.426620 eV | **−4.916620 V vs Fc/Fc⁺** |

The definition is

\[
E_{\mathrm{red}}^{\mathrm{Pd,eff}}
=E_{\mathrm{red}}^{\mathrm{F,exp}}
-\left(E_{\mathrm{Pd\,virtual}}-E_{\mathrm{F\,virtual}}\right).
\]

The experimental F value anchors the common scale; the orbital difference supplies a same-cage, same-method estimate of the additional energetic cost of metal-associated acceptance. This is a **model-derived effective reference**, not a measured Pd(II)/Pd(I) potential. Orbital energies are not exact redox free energies, so the individual Pd-channel values are approximate; nevertheless, a correction greater than 2.3 V would be needed merely to reach thermoneutrality.

For reference, the acceptor potentials required for thermoneutrality at the nominal E00 and EC are **−2.307 V (C_P)** and **−2.580 V (C_T)**. The measured F values are 0.707 and 1.090 V more positive, respectively, whereas the computed Pd references are 2.678 and 2.337 V too negative.

## 7. Sensitivity and robustness

### 7.1 Independent optical scenarios

The supplied envelopes do not change any destination resolution. P\*→F remains at least 0.651 eV exergonic; T\*→F remains at least 1.079 eV exergonic. Both Pd channels remain more than 2.3 eV uphill. The nominal cross-cage F-channel difference remains within approximately 0.365–0.409 eV under the independently supplied optical windows, but this does **not** remove solvent or cage-transfer uncertainty.

### 7.2 Isolated Coulomb scenarios

| EC (eV) | C_P F | C_P Pd | C_T F | C_T Pd |
|---:|---:|---:|---:|---:|
| 0.00 | −0.667 | +2.718 | −1.050 | +2.377 |
| 0.04 | −0.707 | +2.678 | −1.090 | +2.337 |
| 0.08 | −0.747 | +2.638 | −1.130 | +2.297 |
| 0.14 | −0.807 | +2.578 | −1.190 | +2.237 |

All entries are eV/event. Geometry-derived dielectric estimates at donor–F centroid separations are 0.0563 eV (C_P) and 0.0521 eV (C_T); mean atom–atom estimates are 0.0358 and 0.0332 eV. The 0–0.14 eV cases are alternative conventions, not a fitted correction, and are not combined with the optical windows into a total uncertainty.

### 7.3 What is robust, and what is not

**Robust within the explicitly varied inputs:**

- F is an exergonic destination in both cages.
- Pd-associated acceptance is strongly endergonic in both cages.
- F is preferred over Pd within each cage. Since the same Eox, E00 and EC enter both channels, `ΔG(Pd)−ΔG(F)` is simply +3.385 eV in C_P and +3.427 eV in C_T.

**Conditional or unresolved:**

- Exact numerical solution free energies.
- The 0.383 eV nominal cross-cage difference, because of DMSO/acetonitrile mismatch and transfer of free-ligand E00 to intact cages.
- Transfer of the N-hexyl P optical and CV data to the defined N-methyl computational ligand.
- A quantitative experimental Pd(II)/Pd(I) reduction potential.
- Rates, couplings, branching, recombination and assembly kinetics.

## 8. Limitations

1. Cage CV values and free-donor optical crossings are independent physical inputs, not computed cage charge-separated-state energies. Their combination is an approximation.
2. C_T potentials and optical data are in DMSO whereas the requested cage environment and DFT calculations use acetonitrile/CPCM(acetonitrile). No solvent correction was invented.
3. P optical data and C_P electrochemistry concern the N-hexyl analogue; the computed P is N-methyl.
4. The Pd reference is a differential virtual-orbital model anchored to F, not an independently measured solution redox potential. Hybrid-DFT/Koopmans-type error affects the individual Pd values.
5. Absolute DFT attachment energies of the highly charged species and isolated PdN₄ fragment are not directly comparable with CV values; only localization and same-calculation differential offsets were used for the main balance.
6. One optimized conformer per species was studied. There is no conformational ensemble, explicit counterion distribution, crystal solvent, or assembly equilibrium.
7. GFN2 geometries and small-basis PBE0 single points provide trends and reference offsets, not benchmark-quality thermochemistry. No charge-separated-state geometry relaxation or full solution free energy was calculated.
8. Mulliken orbital weights and spin populations are basis-/partition-dependent diagnostics, not unique oxidation-state assignments.
9. No excited-state optimization, electronic coupling, Marcus reorganization energy, new spectrum, rate, branching fraction, recombination lifetime, or cage-assembly kinetic calculation was performed.

## 9. Reproducibility, artifacts and actual resource use

Machine-readable records, linked investigation/evidence/conclusion IDs, and the complete artifact index are in `report/results.json`. Native inputs, coordinates, logs, MO exports and analysis programs remain at their original `code/` and `outputs/execution_jobs/<job_id>/` paths. The main numerical artifacts are:

- `outputs/execution_jobs/job_c6165c8ad60d40df9ca690a56c6d678a/outputs/final_thermo_analysis.json`
- `outputs/execution_jobs/job_c6165c8ad60d40df9ca690a56c6d678a/outputs/final_pet_channels.csv`
- `outputs/execution_jobs/job_e8bb7fcd6cfb4e539d5773deed8aa632/outputs/electronic_evidence/fragment_frontier_weights.json`
- `outputs/execution_jobs/job_9626ee861f1a4712999a2c711455f16c/outputs/electronic_evidence/virtual_state_scan.json`
- `outputs/execution_jobs/job_a0fb50231cc24fec98f8009bbb36dcc7/outputs/radical_reference_summary.json`
- `outputs/execution_jobs/job_7c1e39a997774a07988801a2715b8f03/outputs/structural_metrics.json`
- `outputs/execution_jobs/job_864610d7a9264069bdff38c36412e6e3/outputs/in_cage_ligand_spans.json`

Resource accounting was repaired by explicitly staging the persisted job status records as analysis inputs. `job_1d2d7520ab0e4ecf9d32a495b191b511` aggregated **67 prior computation jobs**: 46 succeeded, 19 failed during model/input development, and 2 were cancelled. These comprise 26 native ORCA jobs, 11 predefined xTB actions and 30 programmable analyses. The totals include discarded superseded attempts, not only successful evidence:

- user CPU: **323,751.88 s = 89.931 core-hours**;
- user + system CPU: **333,733.55 s = 92.704 core-hours**;
- sum of individual wall times: **22,052.75 s = 6.126 h** (not elapsed project time);
- longest successful job: the targeted C_T +3 F-seeded control, 6204.60 s on 16 cores.

The full per-job accounting is `outputs/execution_jobs/job_1d2d7520ab0e4ecf9d32a495b191b511/outputs/final_resource_accounting_v2.json`. A prior attempt (`job_eed7457a2e824569b4381018a0f6d769`) incorrectly saw zero jobs because undeclared status files were unavailable inside its isolated directory; its zero aggregate is discarded. An immediately subsequent incomplete declaration (`job_b6f90d1b9015438db0a3d4069b38c078`) failed and is included in the 67-record aggregate above. The aggregate also includes the initial malformed C_T orbital-swap attempt, whose corrected control is scientific evidence.

**Bottom line:** both cages are structurally viable coordination frameworks; their low-energy donor-hole states reside on P or T and their plausible low-energy electron destination is the fluorenone ligand. The metal-associated channels are not thermodynamically competitive under the computed F-anchored reference model. This is a conditional thermodynamic destination analysis, not a prediction of transfer kinetics or branching.
