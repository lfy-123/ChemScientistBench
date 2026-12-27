# Triplet-to-S1 electronic connections in Ph-mP, Na-mP, An-mP and Py-mP

## Direct answer

At a common, neutral closed-shell S0 geometry for each complete molecule, a triplet can be electronically connected to S1 either through a **same-configuration/same-character singlet–triplet pair** or through a **higher triplet whose transition density resembles S1**. Energy proximity alone is insufficient: Ph-mP has a triplet only 0.013 eV below S1 at B3LYP, but that triplet has almost no S1-like transition density.

The detailed assignment is **functional dependent**, especially for the extended aromatics. At the primary B3LYP/def2-SVP level:

- **Ph-mP:** T1 is the strongest same-character counterpart of S1 (transition-density overlap magnitude 0.857). Near-degenerate T4 is framework-local/mixed and has only 0.098 overlap, so it is not assigned as an S1 mediator on energetic grounds alone.
- **Na-mP:** T1 is the strongest S1-related triplet (overlap 0.767), although it is mixed rather than a pure fragment excitation. T6 is an additional CT-related, higher-energy candidate (0.290 eV above S1; overlap 0.381).
- **An-mP:** T1 is anthracene-local, whereas S1 is predominantly framework-to-anthracene charge transfer. T3 is both nearly resonant with S1 (0.042 eV above S1) and the best character match (overlap 0.796). This is a specific B3LYP result, not a robust near-resonance prediction.
- **Py-mP:** T1 is pyrene-local. T2 is the best B3LYP S1-related triplet (overlap 0.582; 0.377 eV below S1), while the nearly resonant T3 is more framework-local and has smaller overlap (0.429).

The range-separated wB97X-D3 check, performed at exactly the same B3LYP geometries, **does not preserve the An T3 and Py T2/T3 detailed account**. Instead, wB97X-D3 places the lowest singlet and T1 in the same predominantly aromatic-local excitation family for An and Py (S1–T1 overlaps 0.904 and 0.782). It also makes the Ph and Na S1 states much more framework-local and less mixed than B3LYP. Consequently, the robust conclusion is the substitution-driven **reordering of local versus framework/CT excitations**, not a universal triplet root number or a small energy denominator.

Across both functionals, anthracene and pyrene substitution produces a low-lying, strongly appended-aromatic-local T1 (about 2.0–2.5 eV), while Ph and Na have higher T1 energies (about 2.75–3.08 eV). The corresponding S1–T1 gaps are positive and substantial (0.705–1.668 eV across all four molecules and both functionals). This study supports possible electronic connections; it does **not** calculate RISC/ISC rates, spin–orbit coupling, kinetic dominance, excited-state trajectories, device efficiency, or quantum yield.

## Models and definitions

All four supplied identity graphs were used without removing hydrogens or atoms. The isolated-molecule reference in every calculation was **charge 0, multiplicity 1 (closed-shell S0)**. Singlet and triplet excitation energies are **vertical response energies at each molecule’s own optimized S0 geometry**, not relaxed excited-state energies and not solution or solid-state measurements.

The four graph-defined, disjoint fragments are the phenanthrimidazole framework (F), linker phenylene (L), methylphenyl (M), and appended aromatic group (A: phenyl, naphthalene, anthracene, or pyrene). The atom lists and complete-coverage checks are in `outputs/execution_jobs/job_b75ac30c9fe843bc9937030fb57f5749/outputs/fragment_definitions.json`.

For normalized canonical-MO response vector \(X\), with occupied/virtual orbitals \(C_{\rm occ},C_{\rm virt}\) and AO overlap \(S\), the Löwdin transition-density matrix was calculated as

\[
D_L=S^{1/2}C_{\rm occ}XC_{\rm virt}^{T}S^{1/2},\qquad
\Omega_{AB}=\frac{\sum_{\mu\in A}\sum_{\nu\in B}(D_L)_{\mu\nu}^2}{\sum_{\mu\nu}(D_L)_{\mu\nu}^2}.
\]

Here \(\Omega_{AB}\) is a normalized, dimensionless contribution with hole on fragment \(A\) and electron on fragment \(B\). Row sums give hole contributions \(h_A\) and column sums give electron contributions \(e_A\); every matrix sums to one. NTO weights are squared singular values of \(X\), and the reported NTO participation ratio is \(1/\sum_n\lambda_n^4\) for singular values \(\lambda_n\). A state-character overlap is the signed Frobenius inner product \(\sum_{\mu\nu}(D_L^i)_{\mu\nu}(D_L^j)_{\mu\nu}\); tables report its absolute value. It is a character descriptor, **not** a spin–orbit matrix element, rate, or yield.

## Action sequence, software and numerical settings

1. **Structure preparation:** managed RDKit job `job_4abc664e78e94e9590c186a33c71f137`; ETKDGv3 embedding (seed 20261203) followed by MMFF94 relaxation, preserving atom-map order and explicit H. Atom/H counts were verified as Ph 60/24, Na 66/26, An 72/28 and Py 74/28.
2. **Screening:** four independent GFN2-xTB optimizations in batch `batch_8e4589db13954b15bf4f9bee22dbbd6c`; all converged.
3. **Common S0 references:** ORCA 6.1.1 B3LYP/def2-SVP/D3BJ optimizations, maximum 100 steps with Normal convergence, batch `batch_569c58bbdca944c3b812167c9bc426d0`. All four converged. Final energies (hartree) were Ph −1417.892901926026, Na −1571.346913041021, An −1724.796269918057 and Py −1800.951349313665. The optimized coordinates were used unchanged for both response methods. No frequency calculation was performed.
4. **Primary response:** ORCA 6.1.1 B3LYP/def2-SVP/D3BJ, TDA, TightSCF, RIJCOSX; six singlets and six triplets in separate decks on the same S0 reference. Settings: `NRoots 6`, `MaxDim 8`, `MaxIter 100`, `ETol 1e-7`, `RTol 1e-6`; singlet oscillator strengths are electric-dipole/length values. The triplet response stores six singlet vectors followed by six triplet vectors; analysis explicitly selected vectors with triplet multiplicity. ORCA printed orbital labels map directly to zero-based MO indices. All eight jobs terminated normally with converged SCF.
5. **Primary state tracking:** `code/analyze_response_vectors.py`, TheoDORE 2.5.0 native restricted-ORCA CIS reader, NumPy 2.4.6, managed job `job_d2b902c0a54448f89145fec873de25a9`. For every root, printed configuration amplitudes were checked against binary CIS amplitudes within \(2\times10^{-8}\), vector normalization within \(10^{-6}\), and MO orthonormality within \(10^{-6}\). Full configurations, NTO weights, all normalized \(4\times4\) Omega matrices and pairwise overlaps are in `outputs/execution_jobs/job_d2b902c0a54448f89145fec873de25a9/outputs/excited_state_analysis.json`.
6. **Functional sensitivity:** eight ORCA 6.1.1 wB97X-D3/def2-SVP TDA jobs used the same B3LYP geometries, basis, six roots per manifold and numerical convergence settings (without NTO file generation). All terminated normally with converged SCF. Reference MOs/AO overlaps were exported separately from the wB97X GBW files, not reused from B3LYP. `code/analyze_wb97x_spatial.py` repeated the same vector/configuration/normalization checks in managed job `job_630fe65755304e5e841d0bbdfe46fd9b`.

Important native job IDs are listed below; full inputs and outputs are preserved in their `outputs/execution_jobs/<job_id>/` directories.

| Molecule | B3LYP S / T jobs | wB97X-D3 S / T jobs |
|---|---|---|
| Ph | `job_1c53fb5c789d4e5d98518c6a888d4eee` / `job_80c5d9a8ca0540c8981f64b868440b45` | `job_04713a89632a4b06812d4423960124bc` / `job_d6cddd55540d42f3882df454c2b75f93` |
| Na | `job_1e4930fb6055431da9e1dda80b6583d8` / `job_bfc52acc8ec24096acdd7ea757b0a188` | `job_13074f1b52c44f6198e005b8f9102744` / `job_f5615e574f714a269c26d6e991c53c3d` |
| An | `job_25bdcc8409384c88bbc0fc6e5cb8bbb8` / `job_fb20e704684a4bb7bb2ffb8ca98a9d94` | `job_4018be14bb2646c09c784c55f7658933` / `job_f827e378c9964aa0b802a553f545e18e` |
| Py | `job_09ba337aadc74719924af4466a9c55ac` / `job_2dddee6717d24bfd8420fd5e0d7c3a9c` | `job_c5a67491fbe3418a9c5f44d906ce410c` / `job_120878e8a758487c92ae4fd6097c454a` |

## Vertical response evidence

### B3LYP energies and singlet oscillator strengths

Energies are eV; \(f\) is dimensionless electric-dipole/length oscillator strength.

| Molecule | S1 | S2 | S3 | S4 | S5 | S6 |
|---|---:|---:|---:|---:|---:|---:|
| Ph | 3.529 | 3.678 | 3.858 | 3.884 | 4.056 | 4.236 |
| Na | 3.455 | 3.698 | 3.811 | 3.872 | 3.968 | 4.100 |
| An | 3.096 | 3.364 | 3.605 | 3.695 | 3.766 | 3.826 |
| Py | 3.137 | 3.493 | 3.660 | 3.674 | 3.767 | 3.844 |

| Molecule | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---:|---:|---:|---:|---:|---:|
| Ph | 2.748 | 3.203 | 3.316 | 3.516 | 3.685 | 3.765 |
| Na | 2.750 | 2.920 | 3.259 | 3.334 | 3.557 | 3.745 |
| An | 2.013 | 2.834 | 3.138 | 3.294 | 3.352 | 3.446 |
| Py | 2.266 | 2.760 | 3.182 | 3.311 | 3.352 | 3.413 |

| Molecule | S1 \(f\) | S1−T1 (eV) |
|---|---:|---:|
| Ph | 0.976352 | 0.781 |
| Na | 0.757305 | 0.705 |
| An | 0.166441 | 1.083 |
| Py | 0.765542 | 0.871 |

### Character and triplet-to-S1 assignments

Values below are normalized contributions, rounded to three decimals. \(\Delta E=E(T_n)-E(S1)\). “Overlap” is the absolute signed transition-density Frobenius overlap defined above.

| Molecule / state | \(\Delta E\) (eV) | Overlap | Hole contributions F/L/M/A | Electron contributions F/L/M/A | Leading NTO weight |
|---|---:|---:|---|---|---:|
| Ph S1 | — | — | 0.818/0.132/0.006/0.043 | 0.393/0.372/0.044/0.191 | 0.963 |
| Ph T1 | −0.781 | 0.857 | 0.684/0.249/0.003/0.064 | 0.515/0.360/0.017/0.107 | 0.922 |
| Ph T4 | −0.013 | 0.098 | 0.816/0.084/0.005/0.095 | 0.756/0.124/0.021/0.098 | 0.670 |
| Na S1 | — | — | 0.762/0.156/0.006/0.075 | 0.220/0.267/0.025/0.489 | 0.978 |
| Na T1 | −0.705 | 0.767 | 0.440/0.196/0.003/0.362 | 0.322/0.261/0.012/0.404 | 0.793 |
| Na T2 | −0.535 | 0.192 | 0.385/0.067/0.001/0.547 | 0.338/0.099/0.012/0.551 | 0.541 |
| Na T6 | +0.290 | 0.381 | 0.687/0.200/0.007/0.106 | 0.115/0.207/0.132/0.546 | 0.727 |
| An S1 | — | — | 0.706/0.184/0.004/0.106 | 0.018/0.043/0.001/0.937 | 0.993 |
| An T1 | −1.083 | 0.362 | 0.003/0.026/0.000/0.971 | 0.002/0.021/0.000/0.977 | 0.963 |
| An T3 | +0.042 | 0.796 | 0.819/0.159/0.004/0.018 | 0.192/0.019/0.003/0.785 | 0.933 |
| Py S1 | — | — | 0.677/0.177/0.004/0.142 | 0.086/0.155/0.006/0.753 | 0.987 |
| Py T1 | −0.871 | 0.505 | 0.026/0.056/0.000/0.918 | 0.017/0.061/0.001/0.921 | 0.946 |
| Py T2 | −0.377 | 0.582 | 0.713/0.205/0.002/0.079 | 0.502/0.310/0.015/0.172 | 0.884 |
| Py T3 | +0.045 | 0.429 | 0.809/0.116/0.003/0.073 | 0.630/0.070/0.007/0.293 | 0.707 |

The configurations corroborate rather than replace the spatial analysis. For example, Ph S1 has weight 0.922625 for \(120a\rightarrow121a\), and Ph T1 has 0.838335 for that same excitation; their leading NTO weights are 0.963 and 0.922. An S1 is dominated by \(146a\rightarrow147a\) (0.800897), while An T3 retains the same configurations in a more mixed vector. Py S1 has 0.920400 for \(152a\rightarrow153a\); Py T2 includes that excitation and \(152a\rightarrow154a\), consistent with its mixed framework/linker character. The complete printed configurations and matrices are supplied in the primary analysis JSON.

### Per-molecule electronic account

**Ph-mP.** S1 is a predominantly framework-hole excitation with electron density distributed between framework and linker. T1 retains this pattern and the same leading configuration, making it the clearest low-triplet electronic counterpart. T4’s energy proximity is misleading: its small overlap and framework-local/mixed character reject the assignment of T4 as S1-like solely because it lies 0.013 eV below S1.

**Na-mP.** Naphthalene increases the appended-group electron contribution in S1 from Ph’s 0.191 to 0.489 at B3LYP. T1 becomes more naphthalene-involving but remains the strongest S1-related triplet; T2 is more naphthalene-local. T6 supplies an additional, higher-energy CT-related possibility, not evidence of a dominant pathway. Range separation substantially remixes S1 toward framework-local character and T1 toward naphthalene-local character, so the B3LYP degree of CT mixing is not robust.

**An-mP.** B3LYP cleanly separates an anthracene-local T1 from a framework-to-anthracene CT S1. The S1-like triplet is T3, not T1, with a favorable B3LYP energy alignment and strong character match. However, wB97X-D3 instead makes S1 anthracene-local (hole/electron appended 0.902/0.914) and strongly T1-like (overlap 0.904), while T1 remains almost entirely anthracene-local (0.978/0.981). The CT mediator mechanism and 0.042 eV near-resonance must therefore be treated as functional-sensitive.

**Py-mP.** At B3LYP, S1 has substantial framework-to-pyrene CT, T1 is pyrene-local, and T2 is the leading character-related higher triplet. T3’s closer energy does not outweigh its poorer character match. wB97X-D3 changes S1 into a largely pyrene-local/mixed state (hole/electron appended 0.633/0.639), making T1 the best match (overlap 0.782). Thus the identity of the electronically relevant triplet depends on the response model even though the low pyrene-local T1 is robust.

## Functional sensitivity and robust substitution trends

| Molecule | B3LYP S1 / \(f\) / T1 / gap (eV) | wB97X-D3 S1 / \(f\) / T1 / gap (eV) | wB97X-D3 best S1-related triplet, overlap |
|---|---|---|---|
| Ph | 3.529 / 0.976 / 2.748 / 0.781 | 4.191 / 0.886 / 3.077 / 1.114 | T1, 0.708 |
| Na | 3.455 / 0.757 / 2.750 / 0.705 | 4.205 / 0.849 / 3.001 / 1.204 | T2, 0.474 (T1: 0.468) |
| An | 3.096 / 0.166 / 2.013 / 1.083 | 3.831 / 0.558 / 2.163 / 1.668 | T1, 0.904 |
| Py | 3.137 / 0.766 / 2.266 / 0.871 | 3.954 / 1.568 / 2.459 / 1.495 | T1, 0.782 |

**Robust within the two models tested:**

- Anthracene and pyrene substitution introduces a low-lying appended-aromatic-local T1; Ph T1 remains framework/linker dominated. Na T1 lies between these behaviors and changes mixing strongly with functional.
- The lowest singlet energies are lower for An/Py than for Ph/Na within each functional. The B3LYP An/Py S1 difference is only 0.041 eV, and wB97X-D3 reverses their order; no confident An-versus-Py fine ordering is claimed.
- Positive S1–T1 gaps and low-lying triplet states provide electronic states that could participate in singlet–triplet interconversion, but character matching must accompany energy alignment.
- State assignments cannot be based on root number alone. The character of S1 and its best-matching triplet can change substantially when exact-exchange treatment changes.

**Not robust:** B3LYP’s precise CT fractions, An’s near-degenerate T3 assignment, Py’s T2-versus-T3 preference, Na’s T1-versus-T2 character ordering, small energy denominators, absolute vertical energies, and any inference about kinetic efficiency. Only six roots per manifold were calculated; higher states outside that window were not excluded.

## Important intermediates and output paths

- Final S0 structures: `outputs/Ph-mP_S0_B3LYP.xyz`, `outputs/Na-mP_S0_B3LYP.xyz`, `outputs/An-mP_S0_B3LYP.xyz`, `outputs/Py-mP_S0_B3LYP.xyz`.
- Disjoint fragment definitions: `outputs/execution_jobs/job_b75ac30c9fe843bc9937030fb57f5749/outputs/fragment_definitions.json`.
- Primary all-state evidence: `outputs/execution_jobs/job_d2b902c0a54448f89145fec873de25a9/outputs/excited_state_analysis.json`.
- wB97X-D3 parsed response: `outputs/execution_jobs/job_c183ebacfa9b4e2eb603930619d8944c/outputs/wb97x_sensitivity.json`.
- wB97X-D3 all-state spatial evidence: `outputs/execution_jobs/job_630fe65755304e5e841d0bbdfe46fd9b/outputs/wb97x_spatial.json`.
- Compact comparison used for this report: `outputs/execution_jobs/job_691eea23334247d09b9b636dea24ead7/outputs/compact_evidence.json`.
- Machine-readable scientific records: `report/results.json`.

## Withdrawn and failed work

No failed or withdrawn calculation is used as scientific evidence. The early hydrogen-deficient RDKit preparation (`job_06b044404d2e4aeba6c98a21851ff490`), overlapping universal fragment assignment (`job_67328af1ab0d4dd9ba1568a331446236`), NTO pseudo-density pairing analysis, and zero-oscillator-strength wB97X parsing output were withdrawn. ORCA triplet-deck `.s1.nto`–`.s6.nto` files were found to describe singlets, so earlier triplet-labeled NTO spatial interpretations were discarded and replaced by direct binary-CIS analysis. A PySCF pilot was cancelled and supplied no results. Other failed attempts were interface/parser/input-deck corrections (including the initial missing `orca.cis` mapping in `job_108a7f2cbc984b3d8076e02f53e75795` and a summary key error in `job_e26caaaf966b4842863837e787114406`); the successful replacements are the jobs cited above.

## Limitations

- Gas-phase, one-conformer, vertical TDA-DFT results at optimized S0 geometries; no solvent, environment, thermal ensemble, excited-state relaxation or trajectory is included.
- The S0 structures were not frequency-verified minima.
- Double-zeta def2-SVP and two functionals do not establish basis-set or methodological convergence. wB97X-D3 was evaluated at B3LYP geometries, so this is a response-functional sensitivity check, not a complete reoptimization study.
- Only six singlet and six triplet roots were analyzed. State mixing and root ordering can change with functional, and the reported small gaps are not reliable resonance predictions.
- Fragment Omega contributions are representation- and partition-dependent descriptors, not observables or universal thresholds for spin conversion.
- Numerical RISC or ISC rates, kinetic dominance, explicit SOC, excited-state trajectories, device efficiencies and experimental quantum-yield prediction are outside scope.
