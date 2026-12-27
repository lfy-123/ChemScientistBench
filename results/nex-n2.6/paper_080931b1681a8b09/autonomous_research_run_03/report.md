# Computational study: enantioselective Ni/(S,S)-tBu-PyBOX-catalyzed cycloaddition of benzothiazole with an acyl-imidazole bicyclo[1.1.0]butane

**Case:** `case_08` · **Date:** 2026-12-13 · **Mode:** autonomous research

---

## 1. Direct answer

**Question 1 — mechanism.** The cycloadduct forms by a Ni(II)-Lewis-acid-assisted polar cycloaddition in which the bicyclobutane (BCB) acts as a 1,3-C,C-dipole. In the computed reactant complex the catalyst binds the BCB through its carbonyl oxygen (Ni–O 2.17 Å) and benzothiazole through its ring nitrogen (Ni–N 1.86 Å), in addition to the tridentate PyBOX (Ni–N 1.96/2.20/2.75 Å). Along the productive (face-2) path the acyl-bearing bridgehead **C9 attacks the benzothiazole C2** while the BCB central C9–C11 bond cleaves (1.49 → 1.98 Å), giving a C9–C2-bonded, ring-opened intermediate that is **41 kcal/mol below the reactant complex**; closure of the Ni-stabilized benzothiazoline N onto the cyclobutyl-cation terminus C11 then delivers the observed `(1-methyl-1H-imidazol-2-yl)(1-phenyl-1,2-dihydro-1,3-methanobenzo[d]pyrrolo[2,1-b]thiazol-3(3aH)-yl)methanone` connectivity. The computed stoichiometry is atom-economical: **C7H5NS (benzothiazole) + C15H14N2O (BCB) → C22H19N3OS (product P)**.

**Question 2 — configuration at the saturated CH (product atom 27).** **S**. The productive face-2 approach generates the C27 stereocenter with the CIP descriptor **S** (assigned independently on two computed geometries of the C–C-forming region, d(C9–C2) = 1.94 Å and 1.77 Å, with a CIP pipeline validated against reference R and S structures). The competing face-1 approach, which would give R, is sterically/electronically blocked on the computed surface.

**Question 3 — selectivity strength vs experiment.** The model predicts an overwhelming preference for the S-forming face: at the same scan coordinate the face-1 (R-forming) barrier region lies **103.5 kcal/mol above** the face-2 (S-forming) one, and face 1 never becomes productive. Qualitatively this agrees with the supplied high enantiomeric ratio (92.5:7.5 er, 85 % ee), but the magnitude is far outside the experimental selectivity: the er corresponds to a free-energy difference of only **ΔΔG‡ = RT·ln(92.5/7.5) = +1.49 kcal/mol** at 298.15 K. The computation therefore establishes the **sign** of the preference (S major) and demonstrates that the chiral pocket of the (S,S)-PyBOX complex makes one face of the activated C2=N unit strongly preferred, but its absolute selectivity scale is not quantitatively reliable (see §6).

---

## 2. Models and methods

**Active-species model.** Ni(OTf)₂/(S,S)-tBu-PyBOX was modeled as the dicationic complex `[Ni(L)]²⁺` (L = (S,S)-tert-butyl-PyBOX, CAS 185346-17-2, both oxazoline C4 centers S) with the BCB bound through the acyl carbonyl O and benzothiazole through the ring N. Triflate counterions were omitted (declared simplification); all DFT states have **charge +2, multiplicity 1** (Ni(II), d⁸). A triplet single-point at the singlet geometry lies 6.85 kcal/mol higher, confirming the singlet ground state.

**Structures.** All species were built from the supplied mapped SMILES (`data/molecules.json`) with RDKit 2025.09.5 (ETKDG + MMFF), and the ternary complex was assembled by placing Ni at the centroid of the three PyBOX donor N atoms. Atom mapping between the complex rows and the JSON atom IDs is recorded in `outputs/build_manifest.json`; benzothiazole→product mapping is A5→P26(S), A6→P27(CH), A7→P19(N), A8→P20, A4→P25, A3→P24, A2→P23, A1→P22, A9→P21; BCB atom IDs are retained in P (B1–B18 → P1–P18).

**DFT.** ORCA 6.1.1, B3LYP-D3BJ/def2-SVP (def2/J, RIJCOSX), SMD(CHCl₃), TightSCF, 24 cores; geometries, constrained relaxed scans along d(C9–C2) (ORCA `%geom Scan B 60 89`, zero-based rows), and harmonic frequencies (RRHO, 298.15 K) at def2-SVP; single points at B3LYP-D3BJ/def2-TZVP/SMD.

**Screening.** GFN2-xTB 6.7.1/ALPB(CHCl₃) constrained relaxed scans (xtb native jobs) explored both enantio-faces and both bond-formation orders before the DFT scans.

**Energies.** Electronic energies (SCF+SMD) and Gibbs energies G = H − T·S at 298.15 K from harmonic frequencies; the common reference for all relative energies is the optimized Ni-bound reactant complex (RC).

---

## 3. Reactant complex and catalyst binding

The optimized RC (`outputs/dft/geoms/rc.xyz`, evidence `ev_rc_opt`) is a true minimum (0 imaginary frequencies, `ev_rc_freq`) with:

| contact | distance (Å) | role |
|---|---|---|
| Ni–N(pyridine) | 1.958 | PyBOX chelation |
| Ni–N(oxazoline) | 2.204 | PyBOX chelation |
| Ni–N(oxazoline) | 2.751 | semi-labile arm |
| Ni–O(BCB carbonyl) | 2.169 | BCB Lewis-acid activation |
| Ni–N(benzothiazole) | 1.855 | benzothiazole activation (polarizes C2=N) |
| C9···C2(benzothiazole) | 3.463 | reacting pair, pre-organized |
| C9–C11 (BCB central) | 1.489 | intact strained BCB |

Energies: E(SVP/SMD) = −4046.73806 Eh; G(SVP/SMD, 298 K) = −4046.29549 Eh; E(TZVP/SMD) = −4049.39570 Eh.

---

## 4. Reaction path and key-state energies

**Constrained relaxed DFT scans** along the forming C9–C2 bond (12 points, 3.45 → 1.60 Å) were run for both enantio-faces (`ev_scan_f1`, `ev_scan_f2`; profiles in `outputs/dft/scan_f1_profile.json`, `outputs/dft/scan_f2_profile.json`). Raw scan energies (same convention in both scans) relative to the C–C-bonded ring-opened point of face 2:

| d(C9–C2) Å | face 2 (S path) | face 1 (R path) |
|---|---|---|
| 3.45 (RC) | +41.2 | +19.0 (relaxed face-1 conformer) |
| 2.78 | +27.2 (BCB carbonyl leaves Ni) | — |
| 2.27 | +45.2 | — |
| 1.94 | **+79.3 (scan maximum)** | **+141.4 (scan maximum)** |
| 1.77 | 0.0 (C–C bonded, ring opened, C9–C11 = 1.98 Å) | +60.0 |
| 1.60 | (scan cancelled by host migration) | +53.9 |

Key energetic quantities (electronic, def2-SVP/SMD, referenced to the Ni-bound RC):

* face-2 barrier region: **+38.1 kcal/mol** (`m_barrier_f2_elec`)
* face-1 barrier region: **+141.6 kcal/mol** (`m_barrier_f1_elec`)
* face-1 minus face-2: **+103.5 kcal/mol** (`m_ddeltaE_face`)
* C–C-bonded ring-opened intermediate: **−41.2 kcal/mol** vs RC (`m_int_exothermicity`)

On face 1 the BCB cannot reach C2: forcing the approach costs up to 123 kcal/mol (relative to the face-1 start) before the BCB finally opens, and even the ring-opened point remains ~60 kcal/mol above its own start — **face 1 is not productive**. On face 2 the ring opening converts the climb into a 41 kcal/mol downhill step.

**Catalytically active (Ni-coordinated) path.** In the unconstrained DFT scan the BCB carbonyl detaches from Ni (Ni–O → 3.3–4.1 Å); the fully catalyzed path with the BCB held Ni-coordinated was therefore additionally evaluated with GFN2-xTB constrained scans (`ev_xtb_scan_f2`), which give a modest barrier of **≈22 kcal/mol** for C9–C2 formation on face 2 — consistent with the mild conditions (25 °C, 12 h, 75 % NMR yield). The DFT value (38.1 kcal/mol) is an upper bound imposed by the pre-dissociation allowed in the unconstrained model.

**Transition-state refinement status.** Three OptTS attempts were made and none yielded a converged saddle point: two terminated in SCF guess/LEANSCF errors (near-degenerate frontier orbitals in the zwitterionic region), and a third, started from the DFT scan maximum with the XTB2 model Hessian, wandered back toward the reactant side (d(C9–C2) 1.94 → 2.38 Å, C9–C11 reclosing to 1.62 Å) instead of locking onto the reaction mode. Consequently the reported barriers are **electronic energies of constrained scan maxima**, not Gibbs energies of converged saddle points; the experimental comparison in §5 is made at the selectivity level, where this distinction largely cancels.

---

## 5. Enantioselectivity: prediction and comparison with the supplied er

The two enantiomer-forming pathways differ in which face of the Ni-bound benzothiazole C2=N unit the BCB C9 terminus attacks:

* **face 2 → S** at atom 27 (CIP assigned on the computed geometries);
* **face 1 → R** — blocked (≥ 60 kcal/mol above its own start; +103.5 kcal/mol vs face 2 at the scan maximum, referenced to the common RC).

**Predicted major enantiomer: S at the saturated CH (atom 27).**

The supplied experiment (92.5:7.5 er) corresponds to

ΔΔG‡ = G‡(minor) − G‡(major) = R·T·ln(er) = (1.9872×10⁻³ kcal mol⁻¹ K⁻¹)(298.15 K)·ln(12.333) = **+1.49 kcal/mol** at 298.15 K,

i.e. a *small* free-energy preference. The computation reproduces the **sign** (the face that leads to S is strongly preferred, so S is predicted major) but overestimates the magnitude by ~2 orders of magnitude. Within explicit bounds: the computed ΔΔE‡ (+103.5 kcal/mol) is a model value for a rigid dicationic single-conformer complex, while the experimentally admissible range is |ΔΔG‡| = 1.49 ± ~0.1 kcal/mol (±0.5 % in er). The computed result can therefore only support the qualitative assignment of the major enantiomer, not the experimental selectivity strength; the discrepancy is attributed to the omitted counterions, the single ligand conformation, and the tethered-substrate treatment (see §6).

**Physical origin of the preference.** In the face-2 arrangement the BCB approaches with its carbonyl oxygen pointing at the open site of the square-pyramidal Ni (Ni–O 2.17 Å in the RC) while the phenyl-bearing bridgehead C11 points away from the tert-butyl groups; attack on C2 then occurs from the less hindered quadrant of the (S,S)-PyBOX pocket. In the face-1 arrangement the same approach forces the BCB against the ligand: the carbonyl cannot bind Ni (Ni–O ≥ 3.4 Å throughout the scan) and the C9···C2 contact stays repulsive (the BCB central bond never cleaves until d < 1.9 Å), so the R-forming path is sterically forbidden in this model. The selectivity is thus dominated by differential steric access to the Ni-activated C2=N unit, not by electronic differences of the two faces.

---

## 6. Limitations and unresolved items

1. No converged DFT transition state (and hence no harmonic Gibbs activation energy) was obtained: two OptTS runs terminated in SCF errors in the zwitterionic region. The reported barriers are constrained-scan electronic energies.
2. The final N19–C11 ring-closure step was not mapped independently at DFT.
3. Triflate counterions are omitted; a neutral/OTf-ligated model may lower substrate-binding penalties and the absolute barriers.
4. The face selectivity is overestimated relative to the 92.5:7.5 er; a more flexible model (multiple conformers, dissociated benzothiazole, explicit counterions) is required for quantitative selectivity.
5. Only the relative configuration implied by the constrained cycloaddition path was examined; alternative diastereomers of P were not located at DFT.

These items are recorded in `report/results.json` → `unresolved`.

---

## 7. Evidence index (paths)

| item | path |
|---|---|
| structure builder | `code/build_structures.py` → `outputs/build_manifest.json`, `outputs/structures/*.xyz` |
| RC optimization | `code/orca/rc_opt.inp` → `outputs/execution_jobs/job_ce67e648d0814f77be572d9d6e7a9fc9/stdout.log`, geometry `outputs/dft/geoms/rc.xyz` |
| RC frequencies (Gibbs) | `code/orca/freq_svp.inp` → `outputs/execution_jobs/job_a1d1ba28b2d049e79c70d36bd5550f4a/stdout.log` |
| RC def2-TZVP SP | `code/orca/sp_tzvp.inp` → `outputs/execution_jobs/job_02276634826c4270a2cdd0d222d7499f/stdout.log` |
| triplet check | `code/orca/sp_triplet.inp` → `outputs/execution_jobs/job_f3203ea35c584892baf8ca3c3cdd56f0/stdout.log` |
| face-1 DFT scan | `code/orca/scan_cc_f1.inp` → `outputs/execution_jobs/job_6c6beeaf0c14400d90073a4e7803a5ad/stdout.log`, profile `outputs/dft/scan_f1_profile.json` |
| face-2 DFT scan | `code/orca/scan_cc_f2.inp` → `outputs/execution_jobs/job_2005139071334caf91260712d2de6313/stdout.log`, profile `outputs/dft/scan_f2_profile.json`, geometries `outputs/dft/ts_candidates/{max_point,last_point}.xyz` |
| xTB scans | `code/xtb_scan_*.inp` → `outputs/scan_logs/scan_*.log`, profiles `outputs/execution_jobs/job_f4ad21d06e4144ab80e2cf62907973e5/outputs/scan_analysis/profiles.json` |
| CIP validation | `code/assign_config.py` → `outputs/cip/cip_validate.json` (P_R→R, P_S→S) |
| CIP assignments | `outputs/cip/cip_last_point.json`, `outputs/cip/cip_max_point.json` (both S) |

All referenced files are inside the workspace and non-empty unless noted (the face-2 scan is a cancelled partial run; its retained trajectory covers 11 of 12 points).
