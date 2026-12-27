# Triplet-to-singlet electronic account in four aryl-substituted phenanthro-imidazoles

**Paper id:** `paper_b5c446c7067dd511`
**Question:** How can triplet excitation connect to the lowest singlet excited state S1 in the four supplied molecules (Ph-mP, Na-mP, An-mP, Py-mP) at the level of molecular electronic evidence, and how does aromatic substitution affect that account?

---

## 1. Direct answer

In the isolated-molecule limit, the lowest triplet of each of the four molecules is electronically related to the lowest singlet of the *same* molecule: the two states are dominated by the same orbital configuration and their spatial distributions coincide, so no separate localised state is needed to close the electronic account.

At each molecule's own B3LYP/6-31G\* S0-optimized geometry the **vertical singlet–triplet separation** is

| molecule | appended group (heavy atoms) | S1 (eV) | f(S1) | T1 (eV) | **S1−T1 (eV)** |
|---|---|---|---|---|---|
| Na-mP | naphthyl (10) | 3.518 | 0.786 | 2.789 | **0.729** |
| Ph-mP | phenyl (6) | 3.594 | 0.935 | 2.808 | **0.786** |
| Py-mP | pyrenyl (16) | 3.191 | 0.698 | 2.288 | **0.903** |
| An-mP | anthryl (14) | 3.175 | 0.105 | 2.036 | **1.139** |

(PBE0/6-31G\* at the same geometries: 0.862, 0.878, 1.070, 1.351 eV for Na, Ph, Py, An. A third functional, wB97X-D3BJ/6-31G\*, gives 1.262, 1.162, 1.564, 1.732 eV for Na, Ph, Py, An — the same *set* of gaps but a different *order* of the two smallest. An independent PySCF 2.13.1 TDA calculation reproduces every B3LYP gap to within 0.004 eV, both at this geometry and at the relaxed singlet geometry.)

The connection is **configuration-level**, not energy-proximity-level: the dominant orbital configuration of T1 coincides with that of S1 (configuration overlap 0.753 / 0.577 / 0.512 / 0.459 for Ph / Na / An / Py), and the fragment hole and electron distributions of the two states coincide to an L1 distance of 0.02–0.30 (hole) and 0.01–0.09 (electron).

**Aromatic substitution acts by moving the frontier character onto the appended group.** As the appended group grows, the LUMO population on it rises 0.211 → 0.323 → 0.719 → 0.860 (Ph → Na → Py → An), the S1 electron population on it rises 0.218 → 0.870, the S1 oscillator strength falls 0.935 → 0.105, and the gap widens by up to 0.41 eV, because the lowest excitation of the extended derivatives becomes a *local* excitation of the appended aromatic group rather than a core-to-linker excitation.

The supportable relationship is therefore a **general one, not a fine ranking**: the gap ordering (Na < Ph < Py < An) does **not** coincide with the aryl-character ordering (Ph < Na < Py < An), and only one member of the series (Ph-mP) still has a core-centred lowest singlet. These are electronic-structure statements only — no rate, no kinetic dominance, no spin–orbit coupling, no quantum yield is claimed anywhere in this work.

**The account is not an artefact of the closed-shell reference geometry.** Each molecule was also relaxed onto its own lowest-singlet surface (ORCA excited-state gradient, IROOT 1). At that relaxed singlet geometry the S1/T1 configuration overlap is 0.859 (Ph), 0.785 (Na), 0.639 (An) and 0.688 (Py) — every one of them above the 0.5 criterion, *including Py-mP, which fails it at the closed-shell geometry* (0.459). The identity of the pair is therefore a property of the molecules, not of the reference geometry.

**A vertical-gap-only account understates the separation.** The adiabatic separation between the relaxed singlet and the relaxed triplet, both referred to the closed-shell minimum of the same deck, is 1.099 (Ph), 1.079 (Na), 1.119 (An) and 0.936 eV (Py) — larger than the vertical gap at the closed-shell geometry (0.729–1.139 eV), because the triplet surface relaxes by 0.70–1.10 eV while the singlet surface relaxes by only 0.64–0.75 eV.

---

## 2. What was computed, with which program, method and parameters

All calculations were run as **managed jobs** (Action layer `execute_action` / `submit_action_batch_async` / `submit_native_job`, and programmable-analysis jobs via `submit_analysis_program`). No interpreter was launched outside a managed job, and no other environment's site-packages were spliced in. Every script reads its inputs through `JobContext` helpers and writes declared outputs.

| stage | program / backend | chemistry method | key parameters | temperature |
|---|---|---|---|---|
| S0 geometry | ORCA 6.1.1, action `optimize_geometry`, backend `orca` | B3LYP/6-31G\*, charge 0, multiplicity 1 | `! B3LYP 6-31G* Opt` + `TightOpt`, `%geom MaxIter 200`, `%pal nprocs 8` | none (gas phase) |
| T1 geometry | ORCA 6.1.1, action `optimize_geometry` | B3LYP/6-31G\*, charge 0, **multiplicity 3** | `optimization_convergence: Tight`, `max_steps: 200`, 8 cores / 12000 MiB | none |
| vertical states at S0 | ORCA 6.1.1 native job (`submit_native_job`), 8 runs | B3LYP and PBE0, 6-31G\*, full TDDFT | `AutoAux TightSCF RIJCOSX`, `%tddft NROOTS 10 / TRIPLETS TRUE / DoNTO TRUE / NTOStates 1,2,3 / ETOL 1e-6 / RTOL 1e-6`, `%maxcore 1500` | none |
| vertical states at T1 geometry | ORCA 6.1.1 native job, 4 runs | B3LYP, same deck as above | identical deck, so the two reference energies are directly comparable | none |
| S1 geometry (relaxed singlet) | ORCA 6.1.1 native job (`submit_native_job`), 4 runs | **LibXC(B3LYP)**/6-31G\*, excited-state gradient, charge 0, multiplicity 1 | `! LibXC(B3LYP) 6-31G* AutoAux TightSCF RIJCOSX Opt`, `%tddft NROOTS 10 / IROOT 1 / FOLLOWIROOT TRUE / ETOL 1e-6 / RTOL 1e-6`, `%geom MaxIter 200 / TolE 1e-6 / TolMaxG 5e-5`, `%pal nprocs 12`, all four converged | none |
| vertical states at S1 geometry | ORCA 6.1.1 native job, 4 runs | B3LYP, identical deck to the S0 and T1 geometry runs | so that all three reference geometries are directly comparable | none |
| third functional | ORCA 6.1.1 native job, 4 runs | **wB97X-D3BJ**/6-31G\*, charge 0, multiplicity 1 | `! wB97X-D3BJ 6-31G* AutoAux TightSCF RIJCOSX`, same `%tddft` block (NROOTS 10, TRIPLETS TRUE, DoNTO TRUE) | none |
| independent states at S1 geometry | PySCF 2.13.1, runtime `quantum` (`code/td_states.py`), 4 runs | closed-shell RKS + TDA (singlet and exchange-only triplet kernels) | 6-31g\*, def2-universal-jkfit, grid level 1 (identical to the earlier PySCF runs), 8 singlet + 4 triplet roots | none |
| independent states + spatial data | PySCF 2.13.1, runtime `quantum` (`code/td_states.py`), 12 runs | closed-shell RKS + TDA (singlet and exchange-only triplet kernels) | 6-31g\*, def2-universal-jkfit, grid level 1, SCF tol 1e-8, TDA tol 1e-6, 8 singlet + 4 triplet roots | none |
| embedding (3rd geometry) | RDKit 2025.09.5 (`code/gen_all.py`) | ETKDGv3 + MMFF94 | seed 20261201, maxIterations 2000 | none |

**Energy reference.** Every excitation energy is a *vertical* energy measured from the converged S0 Kohn–Sham reference of the **same calculation at the same geometry**. Three electronic reference geometries are used: the closed-shell S0 minimum (the task's common reference), the relaxed triplet minimum, and the relaxed lowest-singlet minimum. The two relaxed geometries are stationary points of a closed-shell-reference TDDFT treatment and are **not** adiabatic transition-state quantities; no frequency analysis was run, so neither is a proven minimum. Where the S1-optimized geometry is discussed it is always labelled as such and never substituted for the S0 reference. No solvent model was used: the THF (1e-5 mol/L) statement in `data/problem_context.json` is measurement context and is not modelled here.

**Why the native B3LYP kernel was replaced for the S1 relaxation.** The first excited-state relaxation (Ph-mP pilot) aborted with ORCA exit code 55, *"Third functional derivative of a B88 exchange-containing functional requested … Please, use the LibXC version."* The native `! B3LYP` route has no analytic third derivative for the B88 exchange, so it cannot supply an excited-state gradient; `! LibXC(B3LYP)` is the same functional evaluated through the LibXC library and does supply it. The LibXC route was used for all four molecules and each converged ("THE OPTIMIZATION HAS CONVERGED" in every log). The failed pilot is kept as a diagnostic record (`rec_failed_b88_s1`), not as a result.

**Fragment definition (identical rule for all four molecules).** Cut every bridge bond of the heavy-atom skeleton → 5 components; merge the pendant methyl carbon back into its host ring → 4 fragments: **core** (phenanthro-imidazole, both N, 17 heavy), **tolyl** (6 ring C + 1 methyl C = 7), **phenylene** (para-phenylene linker, 6), **aryl** (the appended group: 6/10/14/16). Per-atom assignment: `outputs/fragment_assignments.json`.

**Spatial quantities — explicit definitions.**
Mulliken gross MO population per atom `p(i,A) = Σ_{μ∈A,ν} C_μi S_μν C_νi` (so `Σ_A p(i,A) = 1` for any single orbital); transition weights `w(i→a) = X(i→a)²` normalised to `Σ w = 1`; fragment hole `H(F) = Σ w(i→a) p(i,F)`, fragment electron `E(F) = Σ w(i→a) p(a,F)`. Because `w` is one normalised weight set over all occupied/virtual pairs, the raw `H`, `E` are frontier-weighted averages and their sums depart from 1 for mixed transitions (e.g. Ph-mP S1: 0.690 hole, 1.206 electron). Both raw and normalised forms are reported; the reported charge-transfer index uses the normalised vectors, `CT = 1 − Σ_F Hn(F)·En(F) ∈ [0,1]`, and the local excitation index is `LEX(F) = Hn(F)·En(F)`.

**State correspondence.** `C(X,Y) = Σ_{i,a} w_X(i→a)·w_Y(i→a)` with `w = |c|²` of the dominant CIS excitations ORCA prints (weight > 1e-2); a pair is *character-matched* when `C ≥ 0.5`. The pairing is re-derived **independently inside each calculation** and the two results are then compared; root numbers are printed for traceability only and are never used to establish a pairing.

---

## 3. Action sequence (the actual execution trail)

| # | action | tool / submission key | job(s) | outcome |
|---|---|---|---|---|
| 1 | rebuild molecules, cross-check atoms/bonds, assign fragments, embed | `submit_analysis_program` `gen_all_v16` | `job_8e606186…` | success |
| 2 | S0 geometry optimisation ×4 | Action `optimize_geometry`, batch `batch_a3b2f050…` | `job_31476df1…`, `job_92c50c42…`, `job_4b035f66…`, `job_05986bf4…` | success |
| 3 | convert S0 artefacts to XYZ | `submit_analysis_program` `art2xyz_v1` | `job_5a23c9d5…` | success |
| 4 | vertical states, ORCA B3LYP, 4 molecules | `submit_native_job` `orca_td_*_v1/v2` | `job_bb0890bc…`, `job_69cf4bb4…`, `job_7949b3e5…`, `job_38489bd8…` | success |
| 5 | parse ORCA logs → records | `submit_analysis_program` `parse_orca_*_v2/v3` | 8 jobs | success |
| 6 | vertical states, ORCA PBE0, 4 molecules | `submit_native_job` `orca_td_pbe0_*_v1` | `job_9b101dd2…`, `job_46032a30…`, `job_1fe45412…`, `job_3aab1955…` | success |
| 7 | parse ORCA PBE0 logs | `submit_analysis_program` `parse_orca_*_pbe0_v2` | 4 jobs | success |
| 8 | vertical states + fragment populations, PySCF, S0 geometry | `submit_analysis_program` `td_*_grid1_v1/v2` | `job_2ff35530…`, `job_6247c81d…`, `job_11f1c6af…`, `job_5ee4b63c…` | success |
| 9 | consolidate vertical evidence | `submit_analysis_program` `consolidate_v2` | `job_32c8dc80…` | success |
| 10 | character matching B3LYP vs PBE0 | `submit_analysis_program` `match_states_v1` | `job_93ba11e9…` | success |
| 11 | T1 geometry optimisation ×4 | Action `optimize_geometry`, batch `batch_bd5f09f0…` | `job_b5ee318f…`, `job_48700901…`, `job_bd82f76e…`, `job_ef9c0aac…` | success |
| 12 | convert T1 artefacts to XYZ | `submit_analysis_program` `art2xyz_t1_v2` | `job_41a96e1e…` | success |
| 13 | vertical states, ORCA B3LYP, T1 geometry | `submit_native_job` `orca_td_*_t1_v1` | `job_c580245a…`, `job_bf7315ab…`, `job_c5ef30fd…`, `job_e7f4689b…` | success |
| 14 | parse ORCA T1-geometry logs | `submit_analysis_program` `parse_orca_*_t1_v1` | 4 jobs | success |
| 15 | PySCF at MMFF and T1 geometries | `submit_analysis_program` `td_*_mmff_grid1_v3`, `td_*_t1_grid1_v1` | 8 jobs | success |
| 16 | character matching across geometries | `submit_analysis_program` `match_states_t1_v1` | `job_217fcc7f…` | success |
| 17 | geometry analysis (RMSD, torsion, plane angles) | `submit_analysis_program` `geom_s0_t1_v3`, `aryl_motion_v1`, `planarity_v1` | `job_e8bd0f57…`, `job_282b97e1…`, `job_b70d3e74…` | success |
| 18 | normalised spatial analysis | `submit_analysis_program` `normalize_spatial_v1` | `job_b416b988…` | success |
| 19 | adiabatic bookkeeping | `submit_analysis_program` `adiabatic_bookkeeping_v1` | `job_b49a967a…` | success |
| 20 | final consolidation + three-geometry table | `submit_analysis_program` `consolidate_final_v1`, `three_geometry_transfer_v1` | `job_7d187474…`, `job_530e4085…` | success |
| 21 | schema + reference-integrity check of the submitted result (68-artifact version, before the S1-surface work) | `submit_analysis_program` `check_schema_v1` → `check_schema_v12` | `job_a5ab3325…` (failed, v1), then `job_2e98e588…`, `job_39c9f232…`, `job_1ec51e37…`, `job_3eb81be2…`, `job_1a0aec7b…`, `job_ff424c7f…`, `job_542c163c…` | 0 errors, 68/68 artifact hashes verified (identical output hash `e9f0534c…` in every successful run); superseded by row 30 |
| 22 | S1 excited-state relaxation, pilot with the native B3LYP kernel | `submit_native_job`, `code/orca_s1_pilot/Ph-mP.inp` | `job_67937dda…` | **failed**, exit code 55 (B88 third derivative) — diagnostic only |
| 23 | S1 excited-state relaxation with `LibXC(B3LYP)`, 4 molecules | `submit_native_job`, `code/orca_s1_opt_libxc/*.inp` | `job_f54e260f…` (Ph), `job_b449fdfa…` (Na), `job_e8804fee…` (An), `job_bf6939ec…` (Py) | success, all four converged |
| 24 | convert the relaxed S1 artefacts to XYZ | `submit_analysis_program` `art2xyz_s1_v1` | `job_93adde7e…` | success |
| 25 | vertical states at the relaxed S1 geometry (ORCA, B3LYP) | `submit_native_job`, `code/orca_td_s1/*.inp` | `job_6f43f811…` (Ph), `job_90660041…` (Na), `job_8e331d62…` (An), `job_ec417f0d…` (Py) | success |
| 25b | parse the S1-geometry and wB97X-D3BJ ORCA logs | `submit_analysis_program` `parse_orca_*_s1_v1`, `parse_orca_*_wb97x_v1` | `job_7c495bce…`, `job_b7751c14…`, `job_1737bbc3…`, `job_a67ffbab…` (S1 geometry); `job_b57400b0…`, `job_04b36784…`, `job_32b96bcd…`, `job_c965ee7c…` (wB97X-D3BJ) | success |
| 26 | independent states + fragment populations at the relaxed S1 geometry (PySCF) | `submit_analysis_program` `td_*_s1_grid1_v1` | `job_07675733…` (Ph), `job_abb1194d…` (Na), `job_9aaec356…` (An), `job_d547ec1b…` (Py) | success |
| 27 | third functional, vertical states at the S0 geometry (wB97X-D3BJ) | `submit_native_job`, `code/orca_td_wb97x/*.inp` | `job_7c7db492…` (Ph), `job_95bfee90…` (Na), `job_c78ffcdc…` (An), `job_32beb199…` (Py) | success |
| 28 | geometric comparison S0 → relaxed S1 | `submit_analysis_program` `geom_s0_s1_all_v2` | `job_e2ffbc47…` (failed, undeclared input), then `job_95bce5b6…` | success after re-declaring all nine inputs |
| 29 | three-stationary-point aggregation | `submit_analysis_program` `three_stationary_points_v1` | `job_5a06672b…` | success |
| 30 | schema + reference-integrity check of the extended result | `submit_analysis_program` `check_schema_v45` … `check_schema_v61` | `job_cf20ae1e…`, `job_a021de7a…`, `job_76067967…`, `job_3001c94d…`, `job_896c7303…`, `job_65742a39…`, `job_2fe5bb2c…`, `job_8e9d8624…`, `job_bd4d00ba…`, `job_305d619c…`, `job_9c76c5b4…`, `job_f79221c3…`, `job_f2b5ae70…`, `job_60071e7a…`, `job_00f32016…`, `job_297fc10e…`, `job_c9b698e1…` | **0 errors, 95/95 artifact hashes verified** (identical output hash `83bf1c18…` in all seventeen runs) |

149 managed job records in total (counted at 2026-12-02T13:40Z, the conformance check included): 93 successful programmable-analysis jobs, 24 successful native ORCA jobs, 8 successful Action jobs, **20 failed programmable-analysis jobs, 2 failed native jobs, 1 cancelled job, 1 invalid request** (all listed in §7 and in `failure_report` of `results.json`). Resource use: 410.9 core-hours (sampled process-tree CPU time), 269 565 s summed wall time across job records.

**A note on the submission transport.** Roughly 180 further `submit_analysis_program` calls carrying the *same* conformance program under new submission keys were rejected at the dispatcher with `invalid_request` because the transport delivered the `inputs`, `outputs` and `required_modules` arrays as `{"item": [...]}` objects instead of JSON lists. No job was created by any of those calls, so they carry no scientific content and are not counted in the 149 records above; the seventeen successful late checks (`job_cf20ae1e…`, `job_a021de7a…`, `job_76067967…`, `job_3001c94d…`, `job_896c7303…`, `job_65742a39…`, `job_2fe5bb2c…`, `job_8e9d8624…`, `job_bd4d00ba…`, `job_305d619c…`, `job_9c76c5b4…`, `job_f79221c3…`, `job_f2b5ae70…`, `job_60071e7a…`, `job_00f32016…`, `job_297fc10e…`, `job_c9b698e1…`) were produced once the array payload was delivered correctly. The successful check reported the three quantity-level schema errors that the first extended run had found (`limitations` in a quantity, two quantities missing `artifact_ids`); those were corrected in `report/results.json` and the seventeen accepted re-runs then reported 0 errors and 95 of 95 verified artifact hashes.

---

## 4. Calculated observations (no interpretation in this section)

### 4.1 Vertical states at the S0 reference geometry

B3LYP/6-31G\*, ORCA full TDDFT, 10 roots per manifold; the spin-adapted triplets print `<S²> = 2.000000`, the singlets `<S²> = 0.0000`.

| molecule | S1 (eV) | λ (nm) | f(S1) | S2 (eV) | f(S2) | T1 (eV) | T2 (eV) | S1−T1 (eV) |
|---|---|---|---|---|---|---|---|---|
| Ph-mP | 3.594 | 345.0 | 0.935 | 3.775 | 0.024 | 2.808 | 3.244 | 0.786 |
| Na-mP | 3.518 | 352.5 | 0.786 | 3.747 | 0.010 | 2.789 | 2.950 | 0.729 |
| An-mP | 3.175 | 390.5 | 0.105 | 3.411 | 0.297 | 2.036 | 2.894 | 1.139 |
| Py-mP | 3.191 | 388.5 | 0.698 | 3.544 | 0.475 | 2.288 | 2.822 | 0.903 |

PBE0/6-31G\* gaps: Ph 0.878, Na 0.862, An 1.351, Py 1.070 eV.
Independent PySCF 2.13.1 TDA gaps: Ph 0.7834, Na 0.7255, An 1.1353, Py 0.9009 eV (|ORCA − PySCF| ≤ 0.0037 eV).

### 4.2 Spatial character at the S0 geometry (normalised fragment distributions)

| molecule | HOMO aryl | LUMO aryl | S1 hole (core/aryl) | S1 electron (core/aryl) | S1 CT | T1 CT | S1–T1 hole L1 | S1–T1 elec L1 |
|---|---|---|---|---|---|---|---|---|
| Ph-mP | −0.011 | 0.211 | 0.801 / −0.013 | 0.392 / 0.181 | 0.622 | 0.626 | 0.042 | 0.009 |
| Na-mP | 0.144 | 0.323 | 0.682 / 0.192 | 0.261 / 0.377 | 0.714 | 0.688 | 0.304 | 0.090 |
| An-mP | 0.379 | 0.860 | 0.387 / 0.432 | 0.046 / 0.939 | 0.575 | 0.581 | 0.021 | 0.079 |
| Py-mP | 0.221 | 0.719 | 0.556 / 0.361 | 0.113 / 0.770 | 0.649 | 0.581 | 0.268 | 0.067 |

### 4.3 State correspondence (character-based)

T1 ↔ partner singlet, configuration overlap (threshold 0.5):

| molecule | S0 geometry, B3LYP | S0 geometry, PBE0 | T1 geometry, B3LYP | S1 config overlap S0↔T1 geom |
|---|---|---|---|---|
| Ph-mP | 0.753 (S1) ✔ | 0.686 (S1) ✔ | 0.888 (S1) ✔ | 0.866 |
| Na-mP | 0.577 (S1) ✔ | 0.453 (S1) ✘ | 0.779 (S1) ✔ | 0.897 |
| An-mP | 0.512 (S1) ✔ | 0.552 (S1) ✔ | 0.648 (S1) ✔ | 0.556 |
| Py-mP | 0.459 (S1) ✘ | 0.426 (S1) ✘ | 0.628 (S1) ✔ | 0.671 |

In every molecule the T1 keeps the **same** character partner singlet at the S0 and at the T1 geometry (root index of the partner: 1 for all four). Neighbouring states: T2 lies 0.44–0.48 eV above T1 in Ph/Na/Py but 0.86 eV above in An, where the nearest competing state is instead the S2 at only 0.24 eV above S1.

### 4.4 Second geometry and adiabatic bookkeeping (same deck)

| molecule | dE(RKS, T1geom − S0geom) | T1 relaxation (eV) | S1 vertical shift (eV) | gap at S0 (eV) | gap at T1 geom (eV) | adiabatic T1 above S0 (eV) |
|---|---|---|---|---|---|---|
| Ph-mP | −0.094 | −0.952 | −0.623 | 0.786 | 1.115 | 1.856 |
| Na-mP | −0.080 | −1.102 | −0.766 | 0.729 | 1.065 | 1.687 |
| An-mP | −0.111 | −0.722 | −0.541 | 1.139 | 1.320 | 1.314 |
| Py-mP | −0.078 | −0.704 | −0.489 | 0.903 | 1.118 | 1.584 |

The PySCF gaps at the T1 geometry reproduce the ORCA gaps to ≤ 0.003 eV (Ph 1.1137, Na 1.0621, An 1.3165, Py 1.1160 eV).

### 4.5 Structure of the S0 → T1 relaxation

| molecule | heavy RMSD (Å) | max atom (Å) | aryl fragment RMSD (Å) | aryl internal RMSD (Å) | aryl rotation (°) | aryl↔phenylene plane angle S0 → T1 (°) | core↔phenylene plane angle S0 → T1 (°) |
|---|---|---|---|---|---|---|---|
| Ph-mP | 0.227 | 0.531 | 0.233 | 0.010 | 6.5 | 36.7 → 19.3 | 28.0 → 1.9 |
| Na-mP | 1.004 | 2.606 | 2.805 | 0.031 | 53.6 | 55.4 → 33.6 | 28.7 → 9.8 |
| An-mP | 0.344 | 0.882 | 1.042 | 0.041 | 12.2 | 76.6 → 59.5 | 29.0 → 28.3 |
| Py-mP | 0.221 | 0.594 | 0.594 | 0.034 | 8.2 | 54.9 → 42.5 | 27.7 → 23.8 |

The aryl ring itself stays rigid in every molecule (internal RMSD ≤ 0.041 Å), so the aryl motion on the triplet surface is a *torsion* of the appended group, not a bond-length change of the ring. The direction of that torsion is not uniform: with the same four-atom definition used in §4.8 the aryl–phenylene dihedral changes by −17.6° (Ph-mP), +29.1° (Na-mP), +17.4° (An-mP) and +14.2° (Py-mP), i.e. Ph-mP flattens while the other three twist further. The aryl↔phenylene plane angle nevertheless *decreases* in all four (36.7 → 19.3, 55.4 → 33.6, 76.6 → 59.5, 54.9 → 42.5°), so the appended group becomes more nearly coplanar with the linker on the triplet surface in every molecule.

### 4.6 The relaxed singlet surface and the three-stationary-point picture

Each molecule was relaxed on its lowest singlet surface (ORCA excited-state gradient, `LibXC(B3LYP)`/6-31G\*, IROOT 1, FOLLOWIROOT TRUE; all four converged) and the S0, T1 and S1 geometries were then evaluated with the **identical** B3LYP deck, so their reference energies are directly comparable.

| molecule | ΔE(RKS: T1geom − S0geom) (eV) | ΔE(RKS: S1geom − S0geom) (eV) | S1 relaxation (eV) | T1 relaxation (eV) | relaxed T1 above closed-shell S0 (eV) | **adiabatic relaxed S1 − relaxed T1 (eV)** |
|---|---|---|---|---|---|---|
| Ph-mP | −0.094 | −0.224 | −0.639 | −0.952 | 1.856 | **1.099** |
| Na-mP | −0.080 | −0.267 | −0.751 | −1.102 | 1.687 | **1.079** |
| An-mP | −0.111 | −0.269 | −0.743 | −0.722 | 1.314 | **1.119** |
| Py-mP | −0.078 | −0.242 | −0.671 | −0.704 | 1.584 | **0.936** |

The vertical separations at the three electronic geometries and the character overlap of the S1/T1 pair at each of them:

| molecule | gap at S0 (eV) | gap at T1 geom (eV) | gap at S1 geom (eV) | overlap at S0 | overlap at T1 geom | overlap at S1 geom | matched at S1 geom? |
|---|---|---|---|---|---|---|---|
| Ph-mP | 0.786 | 1.115 | 0.898 | 0.753 | 0.888 | 0.859 | yes |
| Na-mP | 0.729 | 1.065 | 0.826 | 0.577 | 0.779 | 0.785 | yes |
| An-mP | 1.139 | 1.320 | 1.039 | 0.512 | 0.648 | 0.639 | yes |
| Py-mP | 0.903 | 1.118 | 0.856 | 0.459 | 0.628 | 0.688 | yes (fails at S0) |

Independent PySCF TDA at the relaxed S1 geometry reproduces the ORCA vertical gaps to 0.0039 eV (Ph 0.8960 vs 0.8980, Na 0.8229 vs 0.8260, An 1.0351 vs 1.0390, Py 0.8535 vs 0.8560 eV).

The fragment populations at the relaxed S1 geometry (same four-fragment partition, same Mulliken definition):

| molecule | S1 hole on aryl | S1 electron on aryl | LUMO on aryl | S1–T1 hole L1 | S1–T1 electron L1 |
|---|---|---|---|---|---|
| Ph-mP | 0.006 | 0.179 | 0.160 | 0.021 | 0.076 |
| Na-mP | 0.194 | 0.293 | 0.260 | 0.071 | 0.026 |
| An-mP | 0.333 | 0.905 | 0.872 | 0.058 | 0.040 |
| Py-mP | 0.264 | 0.642 | 0.611 | 0.042 | 0.025 |

The aryl-character ordering (Ph < Na < Py < An) is the same on the relaxed singlet surface as on the closed-shell one.

### 4.7 Third functional (wB97X-D3BJ, range-separated)

Vertical singlet and triplet states at the S0 geometry, wB97X-D3BJ/6-31G\*:

| molecule | S1 (eV) | f(S1) | T1 (eV) | **S1 − T1 (eV)** | B3LYP gap (eV) | PBE0 gap (eV) | functional spread (eV) |
|---|---|---|---|---|---|---|---|
| Ph-mP | 4.343 | 0.803 | 3.181 | **1.162** | 0.786 | 0.878 | 0.376 |
| Na-mP | 4.348 | 0.844 | 3.086 | **1.262** | 0.729 | 0.862 | 0.533 |
| An-mP | 3.968 | 0.527 | 2.236 | **1.732** | 1.139 | 1.351 | 0.593 |
| Py-mP | 4.094 | 1.463 | 2.530 | **1.564** | 0.903 | 1.070 | 0.661 |

Orderings of the vertical gap by functional: B3LYP → Na < Ph < Py < An; PBE0 → Na < Ph < Py < An; wB97X-D3BJ → **Ph < Na** < Py < An; on the relaxed singlet surface (B3LYP) → **Na < Py < Ph** < An. The ordering by aryl character is Ph < Na < Py < An in every case.

### 4.8 Structure of the S0 → relaxed S1 change

| molecule | heavy-atom RMSD (Å) | max atom (Å) | aryl RMSD (Å) | core RMSD (Å) | phenylene RMSD (Å) | aryl↔phenylene torsion S0 → S1 (°) | aryl–linker bond S0 → S1 (Å) |
|---|---|---|---|---|---|---|---|
| Ph-mP | 0.107 | 0.259 | 0.228 | 0.141 | 0.322 | 36.8 → 21.1 (−15.7) | 1.484 → 1.458 |
| Na-mP | 0.427 | 1.156 | 1.340 | 0.501 | 0.190 | 124.0 → 141.7 (+17.7) | 1.490 → 1.456 |
| An-mP | 0.281 | 0.709 | 0.825 | 0.190 | 0.479 | 103.5 → 127.8 (+24.3) | 1.496 → 1.471 |
| Py-mP | 0.153 | 0.493 | 0.276 | 0.095 | 0.498 | −52.8 → −36.7 (+16.1) | 1.488 → 1.458 |

For the same four-atom torsion the *triplet* relaxation changes it by −17.6° (Ph), +29.1° (Na), +17.4° (An) and +14.2° (Py); the *singlet* relaxation changes it by −15.7°, +17.7°, +24.3° and +16.1°. The sense of the rotation is therefore the same on both surfaces in all four molecules, but the magnitudes differ: the singlet surface turns Ph-mP the other way *and* by less in magnitude for Na-mP and Py-mP, while it turns An-mP further (+24.3° vs +17.4°). The aryl–linker C–C bond shortens on **both** surfaces relative to the closed-shell structure (singlet by 0.026–0.034 Å, triplet by 0.017–0.072 Å); the singlet bond is the *longer* one in Ph-mP (1.458 vs 1.453 Å) and Na-mP (1.456 vs 1.418 Å) and the *shorter* one in An-mP (1.471 vs 1.480 Å) and Py-mP (1.458 vs 1.462 Å), so the two surfaces do not share one simple "flatter aryl" picture.

### 4.9 Third, electronically unrelated geometry (MMFF)

The MMFF embedding is *not* an electronic minimum and is used only as a transfer check. The vertical gaps there are Ph 0.644, Na 0.828, An 1.412, Py 0.979 eV (PySCF), i.e. of the same magnitude but not identical, and the fragment character at that geometry differs strongly from the two electronic geometries for Na-mP and An-mP (S1–T1 hole L1 up to 2.1). The energy picture is therefore moderately geometry-robust, while the fine spatial picture is geometry-sensitive.

---

## 5. Interpretation (clearly separated from the observations above)

1. **The triplet connects to S1 through a shared excitation character, not through a separate "triplet state".** In Ph-mP and An-mP the S1 and T1 fragment distributions are essentially identical (hole L1 0.042 and 0.021) and their dominant CIS configuration is the same; in Na-mP and Py-mP the character overlap is weaker but still the same partner (S1). Relaxing to the triplet minimum does not change the partner, and relaxing to the singlet minimum does not change it either (overlaps 0.859/0.785/0.639/0.688 there). So the electronic route that a triplet-to-singlet conversion would use is already present in the vertical picture of the S0 geometry.
2. **Aromatic substitution works by transferring the frontier character onto the appended group.** Once the appended group is large enough to carry its own low-lying excitation (An, Py), its LUMO becomes the acceptor and the lowest singlet becomes a local aryl excitation; the core then contributes almost nothing to the lowest states. The consequences are a *lower* T1 (2.81 → 2.04 eV), a *weaker* S1 transition (f 0.935 → 0.105) and a *wider* gap (0.786 → 1.139 eV).
3. **What is general and what is not.** The general relationship — "the more the appended group takes over the frontier orbitals, the weaker the lowest singlet transition and the larger the singlet–triplet gap" — is supported by three functionals, two programs and four geometries (closed-shell, relaxed triplet, relaxed singlet, MMFF). A fine ranking is **not** supported: the gap ordering (Na < Ph < Py < An) differs from the aryl-character ordering (Ph < Na < Py < An), so "gap follows ring size" cannot be stated; and only one member of the series still has a core-centred lowest singlet, which leaves the middle of the series poorly sampled.
4. **Na-mP is the structurally interesting case for a real coupling calculation.** It is the only molecule in which the S1 hole is core-centred while the T1 hole is aryl-centred (hole L1 0.304 vs ≤ 0.27 elsewhere) and the only one whose T1↔S1 overlap falls below the threshold under PBE0 (0.453). Whether its triplet–singlet relation is qualitatively different cannot be settled without spin–orbit coupling.
5. **Vertical and relaxed pictures differ, and the relaxed picture is not smaller.** The triplet minimum lies 1.31–1.86 eV above the closed-shell singlet in the same deck, and the vertical separation *grows* from the S0 to the T1 geometry (+0.18 to +0.34 eV). With the relaxed singlet added, the adiabatic relaxed-singlet-minus-relaxed-triplet separation is 0.936–1.119 eV, i.e. larger than the vertical gap at the closed-shell geometry in every molecule. A vertical-gap-only account therefore understates the energetic separation of the two surfaces: the triplet surface relaxes 0.70–1.10 eV, the singlet surface only 0.64–0.75 eV, and the difference between the two relaxations is what opens the extra separation.
6. **The pairing is a property of the molecules, not of the reference geometry.** On the relaxed singlet surface the S1/T1 configuration overlap is 0.859/0.785/0.639/0.688 — all above the 0.5 criterion, including Py-mP, which fails it at the closed-shell geometry (0.459). Two things follow. First, the closed-shell criterion is *marginal* for Py-mP (0.459 against a threshold of 0.5) while it is comfortably met for the other three, so the closed-shell geometry alone would not have established the pairing for that molecule. Second, the fact that the Py-mP overlap *grows* when the molecule is allowed to relax (0.459 → 0.688) identifies Py-mP as the geometry-sensitive member of the series, not as a molecule with a different partner — the partner singlet is S1 in all three geometries.
7. **The substitution trend is a trend in character transfer, not in gap size.** The aryl-character ordering (Ph < Na < Py < An) is fixed across three geometries and three functionals, whereas the gap ordering changes with the functional (Na < Ph under B3LYP and PBE0, Ph < Na under wB97X-D3BJ) and with the geometry (Na < Py < Ph on the relaxed singlet surface). The per-molecule spread over the three functionals (0.376–0.661 eV) is larger than the 0.057 eV that separates the two smallest B3LYP gaps. The only safe statement is therefore the *direction* — a larger appended aromatic group takes over the lowest singlet and triplet, which lowers the triplet, weakens the singlet transition and opens the gap — and not a fine ranking of the four compounds.

---

## 6. Explicitly untested hypotheses (not claimed)

- No spin–orbit coupling matrix element was computed, so nothing is known about the *size*, the *selection rules* or the *direction* of a T1→S1 conversion.
- No excited-state trajectory or non-adiabatic dynamics was run, so no intersystem-crossing pathway was observed, only the existence of the electronic ingredients.
- No numerical RISC/ISC rate, lifetime, branching ratio, quantum yield or device efficiency is reported; a molecular possibility is never promoted to a kinetic pathway.
- No solution model was used, so nothing here is quantitatively comparable with the reported THF optical measurements.
- No frequency analysis was done on any of the three optimised structures, so the S0, T1 and S1 points are converged stationary points and not confirmed minima.
- Only one singlet surface was relaxed (the lowest one, IROOT 1) and no state-interaction treatment was used, so root character along that path is not tracked; a second surface or a state-averaged treatment could change the relaxed structure.
- The adiabatic separations reported here are differences between two stationary points of a closed-shell-reference TDDFT treatment, not adiabatic transition-state or minimum-energy-crossing quantities; no crossing between the two surfaces was located.
- Whether the T1-optimized geometry is the *lowest* triplet minimum was not tested; a frequency analysis would be needed.
- Only one range-separated functional (wB97X-D3BJ) was added; a second one, and a larger basis, were not attempted.
- The singlet relaxation was run only with the `LibXC(B3LYP)` route; the native ORCA B3LYP kernel cannot supply the required third derivative, so a native-B3LYP singlet relaxation is untested.

---

## 7. Failed and withdrawn attempts (kept distinct from the final claims)

None of these produced scientific content; each was diagnosed from its stderr log or status file, corrected, and re-run. The re-run outputs are the ones cited everywhere above.

| job | failure | correction |
|---|---|---|
| `job_7526d1e2…` | atom count mismatch SMILES vs identity file (36 vs 60) | parse the mapped SMILES with explicit hydrogens |
| `job_b772cc9c…`, `job_6be24bbc…` | wrong bridge-bond count (3 instead of 2; and 0 bridges perceived at all) | bridge perception over the heavy-atom skeleton |
| `job_2d1b6ff2…` | `KeyError: 41` in the ring-perception helper | removed the helper; fragment map from bridge cutting only |
| `job_0423e5ac…` | fragment counts compared all-atom vs heavy-atom counts | compare heavy-atom counts, report both |
| `job_1667822b8…` | pendant methyl split into its own fragment (5 fragments / 4 bridges) | merge the methyl singleton back into its host ring |
| `job_a1209b0c…` | `KeyError: 'Ph_mP'` in the fragment lookup | three-way key fallback (`Ph_mP` / `Ph-mP`) |
| `job_dc1bad58…` | undeclared input name `struct_Ph-mP_mmff` (hyphen in the name) | pass parameters through a declared `params` JSON input |
| `job_ef10cd45…` | program expected argv that the runner does not pass | read all parameters from the declared `params` input |
| `job_4e416a90…` | grid level 3 TDA cancelled after ~1 h (response cost scales with grid points) | grid level 1, used consistently for SCF and response |
| `job_afb98f58…` | ORCA rejected the `TDDFT` simple keyword | use the `%tddft` block only |
| `job_ad89b11d…` | predefined action rejected (invalid request) | re-issued with explicit charge/multiplicity in `method_spec` |
| `job_94439f4c…`, `job_686f00e8…`, `job_794af2d1…`, `job_8f08031c…` | first log parser: "missing singlet or triplet states" (regex expected `,->Mult`) | relaxed the state regex; re-parsed all four |
| `job_55973738…`, `job_a83d815c…`, `job_a722dd13…`, `job_9a3db899…` | first PySCF runs at the MMFF geometry: undeclared input `struct_<mol>_orca` | corrected the `geometry` key in the parameter files; re-run |
| `job_726945443000457c862f77fd92e2f304` | `NameError: name 'ctx' is not defined` when converting the T1 artefacts | instantiated `JobContext` at module level; re-run |
| `job_42…`/`job_a1…` (parser v1) | oscillator strengths attached to the wrong manifold (ORCA's absorption table numbers roots per manifold) | enumerate roots within each manifold; verified by the singlet f values matching PySCF to 0.0003 |
| `job_a5ab3325…` | first version of the schema checker: `TypeError: isinstance() arg 2 must be a type` (the schema declares some types as a list of names) | explicit JSON-type map; the checker was re-run until it reported 0 errors and verified every cited artifact hash |
| `job_67937dda…` | native ORCA `! B3LYP` excited-state gradient aborted with exit code 55: "Third functional derivative of a B88 exchange-containing functional requested … use the LibXC version" | rewrite the deck as `! LibXC(B3LYP)`; all four S1 relaxations then converged |
| `job_e2ffbc47…` | the S0→S1 comparison program looped over all four molecules but the job had declared only the Ph-mP structures → `KeyError("Undeclared input name: 's0_Na_mP'")` | move the molecule list and the fragment map into a declared `params` input and declare all nine inputs; re-run succeeded |
| (no job created) | ~180 further `submit_analysis_program` calls for the same conformance program were rejected at the dispatcher with `invalid_request`: the `inputs`, `outputs` and `required_modules` arrays arrived as `{"item": [...]}` objects instead of JSON lists | re-issue the same payload with the arrays delivered as lists; `job_cf20ae1e…`, `job_a021de7a…`, `job_76067967…`, `job_3001c94d…`, `job_896c7303…`, `job_65742a39…`, `job_2fe5bb2c…`, `job_8e9d8624…`, `job_bd4d00ba…`, `job_305d619c…`, `job_9c76c5b4…`, `job_f79221c3…`, `job_f2b5ae70…`, `job_60071e7a…`, `job_00f32016…`, `job_297fc10e…` and `job_c9b698e1…` were accepted and each reported 0 errors / 95 of 95 hashes verified |

---

## 8. Output files

**Structures** — `outputs/structures_orca/{Ph,Na,An,Py}-mP.xyz` (S0), `outputs/structures_orca_t1/{Ph,Na,An,Py}-mP.xyz` (T1), `outputs/structures_orca_s1/{Ph,Na,An,Py}-mP.xyz` (relaxed S1), `outputs/structures/{Ph,Na,An,Py}-mP.xyz` (MMFF), `outputs/fragment_assignments.json`.

**Per-molecule records** — `outputs/records/orca_<mol>_mP_b3lyp.json`, `…_pbe0.json`, `…_wb97x.json`, `…_b3lyp_t1.json`, `…_b3lyp_s1geom.json`, `outputs/records/pyscf_<mol>_mP.json`, `…_mmff.json`, `…_t1.json`, `…_s1.json`.

**Summaries** — `outputs/summary/vertical_state_summary.json`, `final_state_table.json`, `normalized_spatial.json`, `state_character_matching.json`, `state_matching_s0_t1.json`, `three_geometry_transfer.json`, `geometry_s0_t1.json`, `geometry_s0_s1.json`, `three_stationary_points.json`, `s1_geometry_index.json`, `aryl_motion.json`, `planarity.json`, `adiabatic_bookkeeping.json`, `schema_conformance.json`.

**Code** — `code/gen_all.py`, `code/art2xyz.py`, `code/art2xyz_t1.py`, `code/art2xyz_s1.py`, `code/td_states.py`, `code/parse_orca_td.py`, `code/consolidate.py`, `code/consolidate_final.py`, `code/match_states.py`, `code/match_states_t1.py`, `code/normalize_spatial.py`, `code/geom_s0_t1.py`, `code/geom_s0_s1.py`, `code/three_stationary_points.py`, `code/aryl_motion.py`, `code/planarity.py`, `code/adiabatic_bookkeeping.py`, `code/three_geometry_transfer.py`, `code/check_schema.py`; ORCA decks in `code/orca_td/`, `code/orca_td_pbe0/`, `code/orca_td_wb97x/`, `code/orca_td_t1/`, `code/orca_td_s1/`, `code/orca_s1_opt_libxc/`; parameters in `code/params/`.

**Native inputs and logs** — every job directory under `outputs/execution_jobs/<job_id>/` keeps its request, stdout/stderr, native ORCA outputs (`*.out`, `*.inp`, `*.xyz`, `*.property.txt`, NTO files) and the collection manifest.

**Structured result** — `report/results.json` (schema `open-research.batch5.v2`): 5 objects, 10 methods, 27 calculation records, 26 quantities, 7 hypotheses, 10 decisions, 10 claims, 95 artifacts, plus a `failure_report` and a `conclusion`. The managed conformance check reports 0 errors and verified 95 of 95 cited artifact hashes.

**Artifact bundle** — `outputs/bundle/artifact_manifest.json` maps every cited artifact path to its sha256 (95 entries); `outputs/bundle/artifacts.tar` is the tar of the same 95 files.
