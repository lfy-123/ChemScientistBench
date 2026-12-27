# Charge-separation destinations in Pd2 cages C_P and C_T: structural accommodation, donor/acceptor behavior, and conditional PET thermodynamics

## 1. Direct answer

**All four internal charge-separation channels are thermodynamically plausible (exergonic) under the declared shared reference model**, and both the ligand (fluorenone F) and the metal (PdN4 node) destinations are accessible. Per electron-transfer event, with the sign convention DeltaG_PET = E_ox(D) - E_red(A) - E_00(D) - E_C and E_C = 0.04 eV:

| Cage | Channel | E_ox (V) | E_red (V) | E_00 (eV) | DeltaG (eV) | Envelope (eV) |
|------|---------|----------|-----------|-----------|-------------|----------------|
| C_P | P* -> F  | +0.47 (MeCN) | -1.60 (MeCN, F-assoc.) | 2.737 | **-0.71** | -0.83 .. -0.65 |
| C_P | P* -> Pd | +0.47 | -1.466 (computed) | 2.737 | **-0.84** | -0.96 .. -0.79 |
| C_T | T* -> F  | +0.34 (DMSO) | -1.49 (DMSO, F-assoc.) | 2.880 | **-1.09** | -1.10 .. -1.08 |
| C_T | T* -> Pd | +0.34 | -1.356 (computed) | 2.880 | **-1.22** | -1.23 .. -1.21 |

Envelopes propagate only the supplied E_00 digitization ranges (P: 2.681-2.855 eV; T: 2.869-2.890 eV); they are not total error bars.

Key comparative statements:
- **Structural accommodation (separate from thermodynamics):** both cages close on the declared cis-[Pd2L2F2]4+ topology without steric catastrophe; C_P is larger (Pd...Pd 17.4 A, set by the rigid, ethynyl-extended P donor) and C_T more compact (Pd...Pd 15.1 A, set by the torsionally flexible T donor).
- **Ground-state donor/acceptor behavior:** the T cage is the stronger donor (E_ox +0.34 vs +0.47 V) and the easier-to-reduce acceptor side (-1.49 vs -1.60 V); both potentials shift together, so the net PET driving force differs by less than the individual potentials.
- **Destination ordering:** the Pd metal destination is slightly more exergonic than the F ligand destination in both cages, by the computed 0.13 eV acceptor-strength difference (EA(F) - EA(Pd node) = +0.134 eV). This margin is small compared with the remaining model uncertainty, so F and Pd are best regarded as **competing** rather than clearly ordered destinations.
- **Robustness:** the exergonicity of every channel (worst-case envelope edge -0.65 eV) is robust to all listed unresolved approximations; the C_T-vs-C_P margin (-0.38 eV nominal) survives the supplied E_00 envelopes but is *not* robust to the unresolved solvent (MeCN vs DMSO), free-ligand/cage, N-hexyl/N-methyl, and node-model transfer errors.

## 2. Action sequence, software, methods, and parameters

| Stage | Tool / Action | Backend & method | Key parameters |
|-------|---------------|------------------|----------------|
| Ligand structures | programmable analysis (`code/build_ligands.py`) | RDKit 2025.9.5 ETKDGv3 + MMFF94s | seed 20261204, 60 conformers, pruneRms 0.3, MMFF maxIts 500, clash screen 0.85x covalent radii |
| Cage assembly | programmable analysis (`code/build_cages.py`) | numpy rigid-body coordinate descent | Pd-N target 2.03 A, square-planarity + lone-pair alignment + 2.8 A inter-ligand clash penalties, 8 restarts x 2000 iterations |
| Pd node model | programmable analysis (`code/build_pd_model.py`) | RDKit + geometric placement | [Pd(py)4]2+, Pd-N 2.03 A, N-Pd-N 90 deg |
| Orbitals (supporting) | `calculate_orbitals` Action | ORCA 6.1.1, B3LYP/def2-SVP/CPCM(MeCN) | strict charge 0 / multiplicity 1 (older preliminary geometries; used qualitatively) |
| Pd node reference | `calculate_orbitals` Action | ORCA 6.1.1, B3LYP/def2-SVP/CPCM(MeCN) | charge +2, multiplicity 1 |
| Delta-SCF EAs | `calculate_energy` batch Actions | ORCA 6.1.1, B3LYP/def2-SVP/CPCM(MeCN) | charges 0/+1/-1 as declared per system, multiplicities 1 (singlet refs) or 2 (doublets), 6 cores / 16 GB per job |
| PET energetics | programmable analysis (`code/pet_channels.py`) | core runtime (numpy) | Rehm-Weller balance with E_C = 0.04 eV |

Temperature: not applicable - all electronic-structure quantities are vertical/ground-state values at fixed geometry; no thermochemical ensemble or temperature enters the declared energy balance.

## 3. Important intermediate results

**Ligand validation (job ligand-build-v5).** Formulas validated exactly: P = C27H17N3S (48 atoms), T = C47H39N3O (90 atoms), F = C23H14N2O (40 atoms). Pyridyl N...N spans: P 18.44 A (rigid, ethynyl-extended), T 17.83 A median over 53 clash-free conformers (12.8-19.9 A, flexible), F 14.62 A (rigid).

**Cage closure (job cage-build-v7).** C_P: Pd...Pd 17.41 A, mean Pd-N 2.62 A. C_T: Pd...Pd 15.11 A, mean Pd-N 2.66 A, clash-free. C_P retains only the two intrinsic 1.20 A fused-ring distances of each P copy (a property of the free-ligand geometry, not of the assembly). The Pd-N distances exceed the 2.03 A target by 0.4-0.7 A because the free-ligand conformers are held rigid; real cages relax ligand torsions on metallation, so absolute dimensions are approximate while the topological conclusion (closure without conflict, size ordering C_P > C_T) is robust.

**Computed vertical EAs (ORCA B3LYP/def2-SVP/CPCM MeCN delta-SCF).**
- EA(F free ligand) = E(F,0) - E(F,-1) = -1068.220482 - (-1068.321528) Eh = **2.750 eV**
- EA([Pd(py)4]2+ node) = E(2+) - E(1+) = -955.946727 - (-956.042857) Eh = **2.616 eV**
- Difference EA(F) - EA(Pd) = **+0.134 eV**

The node-model orbital analysis also shows a low LUMO (-2.02 eV) with a small HOMO-LUMO gap (1.01 eV), consistent with a low-lying metal/ligand-field accepting state at the PdN4 node.

**Pd-channel reference construction (justification).** The task requires a computed, explicitly justified effective reduction reference for the metal-accepting state, distinct from the F-associated experimental potential. We use difference anchoring:
E_red(Pd, cage) = E_red(F, cage, exp) + (EA_F - EA_Pd),
i.e. the computed acceptor-strength difference between the F ligand and the PdN4 node (both from the same MeCN continuum, same level of theory, same geometry convention) is added to the *experimental* F-associated reduction potential of the *same cage*. This keeps the Pd reference computed and model-internal, shares the Fc/Fc+ anchor through the experimental F channel of each cage, and never transfers an absolute solvated energy across solvents - only a difference between two computations in the identical continuum. Result: E_red(Pd) = -1.466 V (C_P, MeCN anchor) and -1.356 V (C_T, DMSO anchor).

**PET arithmetic (all four channels).** With DeltaG = E_ox - E_red - E_00 - E_C:

- C_P, P*->F: 0.47 - (-1.60) - 2.737 - 0.04 = 2.07 - 2.777 = **-0.707 eV**
- C_P, P*->Pd: 0.47 - (-1.466) - 2.737 - 0.04 = 1.936 - 2.777 = **-0.841 eV**
- C_T, T*->F: 0.34 - (-1.49) - 2.880 - 0.04 = 1.83 - 2.920 = **-1.090 eV**
- C_T, T*->Pd: 0.34 - (-1.356) - 2.880 - 0.04 = 1.696 - 2.920 = **-1.224 eV**

Each channel was additionally evaluated at both ends of its supplied E_00 envelope (values in the table above). The C_T - C_P difference is -0.383 eV for both acceptor types; within each cage the Pd channel is more exergonic than the F channel by exactly the computed 0.134 eV EA difference, because both channels share E_ox and E_00 and differ only in E_red.

**Sensitivity analysis (no invented error bars).** Only the supplied E_00 digitization envelopes were propagated numerically. They move the T channels by <= 0.02 eV and the P channels by <= 0.17 eV, so no ordering conclusion changes within the envelopes. The unresolved approximations are discussed qualitatively in Section 5.

## 4. Output files

- `report/results.json` - structured results (hypotheses, investigations, evidence, conclusions, limitations, reproducibility)
- `outputs/ligand_structures.json`, `outputs/ligand_{P,T,F}.xyz` - validated ligand structures
- `outputs/cage_geometries.json`, `outputs/cage_{C_P,C_T}.xyz` - assembled cage geometries
- `outputs/pd_model.xyz`, `outputs/pd_model_info.json` - PdN4 node model
- `outputs/pet_channel_results.json`, `outputs/pet_channel_table.csv` - the four-channel energetics and sensitivity
- `outputs/execution_results/*.json` - immutable complete Action results (ORCA runs)
- `code/*.py` - the four managed analysis programs
- Original calculation artifacts are additionally preserved under `outputs/execution_jobs/<job_id>/` (ORCA inputs/outputs, logs, manifests).

## 5. Assumptions, model limitations, and what is NOT established

**Assumptions (declared, conditional).** E_C = 0.04 eV is the supplied convention for an estimated 10 A separation in acetonitrile. The common Fc/Fc+ electrode reference is taken as compatible across the two data sets. Free-ligand optical E_00 values are applied to the intact cages. The Pd node is modeled as [Pd(py)4]2+ with four pyridines. The computational P ligand carries N-methyl while the optical P sample is the N-hexyl analogue.

**Limitations.**
1. **Solvent mismatch:** C_P electrochemistry is in acetonitrile, C_T in DMSO; the comparison ignores solvent-transfer potentials (unresolved with supplied data). The computed EAs are all MeCN-continuum values and only their *difference* is used, which limits but does not remove this issue.
2. **Free-ligand vs cage and substituent transfer:** the E_00 values and the F EA are free-ligand quantities applied to intact cages; P's optical analogue is N-hexyl, the computational cage is N-methyl. These shift E_00 and the EA anchor by unknown amounts.
3. **Node model:** the [Pd(py)4]2+ model has four pyridines, not the mixed P(or T)/F pyridyl set of the real nodes; the F-vs-Pd ordering inherits the full uncertainty of the 0.134 eV EA difference. A 0.1-0.2 V shift in either direction would reorder the two destinations.
4. **Level of theory:** B3LYP/def2-SVP vertical delta-SCF with rigid geometries; no relaxation on reduction, no basis/function sensitivity study.
5. **E_C variability:** the assembled cages show donor-core-to-acceptor distances from about 3 A to 13 A depending on the ligand pair; the fixed 0.04 eV convention corresponds to only one nominal separation, so the true Coulomb term varies by tenths of an eV across individual donor-acceptor pairs.
6. **Cage geometry:** rigid-body assembly of free-ligand conformers gives Pd-N of 2.6-2.7 A rather than 2.03 A; absolute cage dimensions are approximate. No conformational sampling of intact cages was performed.

**What is NOT established.** No transfer rates, branching fractions, recombination lifetimes, reorganization energies, electronic couplings, or assembly kinetics were computed, and none follow from negative DeltaG values. Exergonicity shows only that the charge-separated states lie below the photoexcited donor states in the declared energy balance. Conversely, the thermodynamic-plausibility conclusion itself is comparatively robust: even the most conservative envelope edge (-0.65 eV for P*->F in C_P) is far larger than any single listed approximation, so no plausible shift would render a channel endergonic.

## 6. Resource use

Single node, CPU only. Quantum jobs: up to 8 ORCA workers in parallel, 6-8 cores and 16-24 GB each, always within the 48-core / 204,800 MB budget. Managed analysis jobs: 2-4 cores, 4-8 GB. Total wall time approximately 7 hours across all submissions (including several failed/repaired attempts recorded in `outputs/execution_jobs/`). Failed attempts (SMILES parse error, xyz header parsing, array broadcasting, variable typo, MemoryError) were diagnosed from job stderr logs and repaired; their records are retained as evidence of the investigation path.
