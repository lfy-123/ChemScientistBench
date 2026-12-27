# WG-1: structural and electronic origin of separated absorption/emission bands and environment-sensitive optical behavior

## 1. Question and answer

**Question.** What structural and electronic account explains WG-1's separated absorption and emission bands and its environment-sensitive optical behavior? Which molecular states and relaxation relationships connect the observations to the specified solution (1,2-ethanediol) and isolated-molecule models?

**Answer (short).** WG-1 is an elongated polymethine (cyanine-like) monocation with two amino donors. Its 582 nm absorption band is carried by two bright, strongly allowed donor→acceptor charge-transfer singlet transitions, S1 (HOMO→LUMO, computed 635 nm, f = 0.82) and S2 (HOMO-1→LUMO, computed 529 nm, f = 1.53), whose strength-weighted blend (~562–566 nm) matches the experimental maximum. Fluorescence is emitted from the **relaxed minimum of the same S1 charge-transfer state**: on S1 relaxation the bond-length alternation of the polymethine chain collapses (0.062 → 0.019 Å in the 1,2-ethanediol model) while the bridge stays planar — bond equalization toward a cyanine-like delocalized state, **not** a twisted charge-transfer pathway. The computed Stokes shift, 3432 cm⁻¹, reproduces the experimental 582 → 710 nm separation (3097 cm⁻¹) to ~11%. Because the optical states are strongly charge-transfer, their energy and brightness are dielectric-dependent: in the polar solution model S1 stays bright (f ≈ 1.4) at 1.53 eV, whereas in the isolated-molecule model the relaxed S1 collapses toward a dark, almost fully charge-separated state (f ≈ 0) and brightness moves to S2. This explains the direction of the environment sensitivity (strong emission in polar, rigid media) while the continuum-solvent model sets the limit of quantitative interpretation.

All numbers below are from calculations actually performed in this run (ORCA 6.1.1 / CREST / RDKit + NumPy analysis); every claim links to workspace artifacts (Section 7 and `report/results.json`).

## 2. Models and scope

- **Chromophore:** WG-1 monocation, C56H50N3+, 109 atoms, E-styryl configuration retained from `data/inputs/system.json` (iodide counterion not included, per task).
- **Fragments used for analysis:** acceptor benzoindolium (N-ethyl, gem-dimethyl), vinyl bridge (Cv1=Cv2), core-side diphenylamino donor, styryl-side bis(4-methylphenyl)amino donor.
- **Model environments:** (i) 1,2-ethanediol solution = LR-CPCM, ε = 37.7, n = 1.4318; (ii) isolated molecule (vacuum). These are distinguished from the *experimental* media (glycerol 10 µM: absorption 582 nm, fluorescence 710 nm; weaker emission in PBS; enhanced 650/710 nm bands in ethanol/petroleum-ether 1:9), which are used only as external reference points.
- **Not done (per task scope):** vacuum emission as a required deliverable (a vacuum S1 relaxation was run only as a qualitative sensitivity check), twisted-state pathway search, viscosity-dependent rates, aggregation dynamics, biological performance.

## 3. Methods

1. **Structure build** (`code/wg1_prep.py`): RDKit ETKDGv3 (seed 20261210) + MMFF94s from the supplied isomeric SMILES; fragment mapping with disjointness assertions.
2. **Conformers** (`code/wg1_split_conformers.py`): CREST/GFN2-xTB search (29 conformers); B3LYP-D3BJ/def2-SVP single points on the six lowest (six individual jobs after a combined job failed, see 6.3).
3. **S0 geometries**: B3LYP-D3BJ/def2-SVP RIJCOSX TightSCF Opt, with LR-CPCM(ε=37.7) for solution and without solvation for the isolated molecule. Explicit `%basis AuxJ/AuxJK "def2/JK"` is required by this ORCA install.
4. **Absorption**: TD-DFT/TDA (NRoots 12, natural transition orbitals) at the S0 geometries in both models; def2-TZVP single-point check in solution; CAM-B3LYP and wB97X-D4 screens.
5. **Emission**: S1 geometry optimization (TDA, NRoots 5, IRoot 1, FOLLOWIROOT) with **LibXC(B3LYP)** = B3LYP5 — ORCA's native B3LYP lacks the third functional derivative needed for TDDFT gradients. Emission is evaluated as the **S1→S0 vertical energy at the converged S1 geometry** (final TDDFT block of the optimization log) — deliberately *not* the absorption transition energy and *not* a ground-state orbital gap.
6. **Analysis** (`code/wg1_geom_metrics.py`, `code/wg1_analyze_tddft.py`, `code/wg1_mo_localize.py`): bond-length alternation (BLA) across N1=C2–Cv1=Cv2–Cipso, bridge dihedrals, donor propeller twists; state compositions; Loewdin fragment localization of frontier orbitals from `orca_2json` exports.

## 4. Results

### 4.1 Ground-state structure: a near-planar polymethine cation

The six lowest CREST conformers are near-degenerate at the DFT level (spread 1.24 kcal/mol; conf_01 lowest at −2327.763460162 Eh), so conformational ambiguity is small. At the S0 minimum the chromophore is a fairly uniform polyene chain: BLA = 0.0624 Å in solution (0.0513 Å isolated), bridge dihedrals within 1° of 180°, donor propeller twists 25.6° (core donor) and 15.2° (styryl donor). Ground-state Loewdin charges place +0.62 e on the benzoindolium acceptor and +0.28 e on the styryl-side donor — the cation is already delocalized over the acceptor and both donor arms in S0.

### 4.2 What carries the absorption

| state (solution model) | λ (def2-SVP) | λ (def2-TZVP) | f (SVP/TZVP) | dominant excitation (weight) |
|---|---|---|---|---|
| S1 | 635.1 nm (1.952 eV) | 628.7 nm | 0.82 / 0.95 | HOMO→LUMO (0.99) |
| S2 | 529.1 nm (2.343 eV) | 529.9 nm | 1.53 / 1.41 | HOMO-1→LUMO (0.95) |

Orbital localization: HOMO = 53.7% core donor + 37.6% acceptor; HOMO-1 = 67.7% styryl donor; LUMO = 43.7% acceptor + 26.6% vinyl + 29.5% styryl donor. **Both bright states move charge from an amino donor through the polymethine bridge onto the acceptor/styryl arm**; they are ICT states, not localized π–π* transitions. The two computed bands straddle the experimental 582 nm maximum; the f-weighted centroid (≈562–566 nm) is within ~3% of it, with the residual difference attributable to vibronic broadening of the broad experimental band. A functional screen confirms the assignment is method-dependent in position but not in character: CAM-B3LYP (494.5 nm) and wB97X-D4 (456.1 nm) push the same ICT states >0.6 eV to the blue, so B3LYP was adopted for all production work.

In the **isolated-molecule** model the same two transitions behave very differently: S1 (HOMO→LUMO) collapses to 1104 nm with f = 0.39, while S2 stays bright at 552 nm (f = 1.86). The gas-phase S1 is the fully charge-shifted state; polar solvation (LR-CPCM) partially restores it and keeps it bright at 635 nm. *(Caveat: B3LYP over-stabilizes gas-phase CT states, so the vacuum numbers are directional, not quantitative.)*

### 4.3 Emission comes from the relaxed S1 minimum — and why absorption and emission are so far apart

The S1 optimization in the solution model converged (LibXC(B3LYP)/def2-SVP, TDA, LR-CPCM ε=37.7). At the relaxed S1 geometry the emitting state is still 96.8% HOMO→LUMO with **f = 1.38**, and its vertical S1→S0 energy is **1.5267 eV = 812.1 nm (12313.6 cm⁻¹)**. Kasha's rule holds here in the mechanistic sense: emission departs from the same electronic state that absorption populates, only geometry-relaxed — no state switch, no twisted CT state.

The Stokes shift is the S1 reorganization energy, and its structural signature is unambiguous:

| metric (solution model) | S0 | S1 (relaxed) |
|---|---|---|
| BLA (Å) | 0.0624 | 0.0187 |
| bridge dihedral N1–C2–Cv1–Cv2 (deg) | 179.0 | 178.9 |
| core-donor mean twist (deg) | 25.6 | 27.3 |
| styryl-donor mean twist (deg) | 15.2 | 23.6 |

Relaxation **equalizes the bond lengths of the polymethine chain** (the excited state is more cyanine-like/quinoid than the ground state) while the framework stays planar. The S1 relaxation energy is 0.425 eV, giving a computed Stokes shift of **3432 cm⁻¹** (15745.8 − 12313.6 cm⁻¹; using the TZVP absorption instead gives 3592 cm⁻¹) versus the experimental **3097 cm⁻¹** (582 → 710 nm) — agreement to ~11%. The planar, bond-equalized relaxation coordinate also rationalizes why emission survives and even strengthens in viscous media: there is no low-lying twisted minimum on this path to drain the state (a twisted-state search was not required and was not performed).

Three distinct energies must not be conflated (and are not): absorption S1 vertical = 1.952 eV; ground-state HOMO–LUMO gap at the S1 geometry = 1.806 eV; relaxed emission = 1.527 eV. The emission energy is the last of these.

### 4.4 Solution vs isolated molecule: character and strength of the optical states

| quantity | 1,2-ethanediol model (ε=37.7) | isolated molecule |
|---|---|---|
| absorption S1 | 635 nm, f = 0.82 (HOMO→LUMO) | 1104 nm, f = 0.39 (HOMO→LUMO) |
| absorption S2 (bright) | 529 nm, f = 1.53 | 552 nm, f = 1.86 |
| S1 geometry: BLA | 0.0187 Å | 0.0026 Å |
| S1-geometry HOMO | 44.6% acceptor + 44.4% core donor | 85.5% core donor |
| relaxed S1 emission | 1.527 eV (812 nm), **f = 1.38** | 0.332 eV (3738 nm), **f ≈ 0.000**; bright state is S2 (2.06 eV, f = 1.78) |

Both models describe the same physics: the low-energy state is a donor→acceptor charge-transfer state whose degree of charge separation — and therefore its energy and oscillator strength — is controlled by the dielectric environment. In the polar model the CT state is stabilized but remains delocalized enough to be strongly emissive (f ≈ 1.4); in the isolated molecule the electron effectively transfers from the core donor onto the styryl arm/acceptor (HOMO 85.5% core donor → LUMO on styryl+vinyl+acceptor), the state drops in energy and goes dark. This is the computational counterpart of the experimental environment sensitivity: polar, rigid surroundings (glycerol, ethanediol) stabilize and preserve the brightness of the ICT state, while weaker or differently organized environments reduce the emission. The isolated-molecule numbers are qualitative (B3LYP gas-phase CT bias; the wB97X-D4 sensitivity run could not be completed, Section 6.2), but the direction — CT over-stabilization and darkening without solvation — is robust within this study.

### 4.5 Connecting back to the experimental observations

- **582 nm absorption (glycerol):** reproduced as the blend of the two bright ICT transitions (§4.2); both models agree the band is ICT in character.
- **710 nm fluorescence and 3097 cm⁻¹ separation (glycerol):** reproduced by relaxed S1 emission from bond equalization (computed 812 nm / 3432 cm⁻¹; the over-estimation of the wavelength is the expected B3LYP CT bias).
- **Stronger emission in glycerol than PBS; enhanced 650/710 nm bands in ethanol/petroleum-ether 1:9:** consistent in direction with a bright, solvent-stabilized ICT emitter, but the continuum model does not contain the physics that differentiates these media quantitatively (§5).

## 5. Limits of interpretation and unresolved questions

1. **Continuum solvation is the main limitation.** LR-CPCM captures only the linear dielectric response. It cannot describe iodide pairing, specific hydrogen bonding, aggregation, or the structural difference between glycerol, PBS and an ethanol/petroleum-ether mixture. The experimental intensity ordering among these media is therefore explained only qualitatively; quantitative reproduction would require explicit solvent/counterion/aggregate models and nonradiative-rate treatment (out of scope here).
2. **B3LYP charge-transfer bias.** The relaxed CT state is systematically over-stabilized (emission computed at 812 nm vs 710 nm experimental; the gas-phase S1 at 0.33 eV should be read as "collapses to a dark CT state", not as a number). A range-separated check of the *relaxed* emission was not possible because ORCA 6.1.1 rejected wB97X-D4 TDDFT gradients (§6.2); this remains an open methodological gap.
3. **Vertical-only photophysics.** No 0–0 energies, vibronic structure, spin–orbit coupling or intersystem crossing were computed; the absorption band shape (and the exact reason the experiment shows one maximum where the model has two bright states) is not resolved beyond the blend argument.
4. **Single-reference description.** TDDFT/TDA was used throughout; strongly correlated states were not considered (none of the evidence suggests they are needed: <S²> = 0, dominant single excitations >0.95).
5. **Viscosity/aggregate effects** (enhanced 650/710 nm bands in the mixed solvent) were not modeled; assigning them would be speculation beyond the present evidence.

## 6. Failed and incomplete calculations (preserved for audit)

1. **AuxJ basis errors:** the first combined conformer-ranking job (`outputs/execution_jobs/job_b2b4328c50d14557ad1624b8cb3851c4/stdout.log`) and five siblings failed with `ERROR: no AuxJ basis set in ORCA_GTOInt!`. Fixed by adding explicit `%basis AuxJ "def2/JK" AuxJK "def2/JK"`; the six individual re-ranking jobs then succeeded.
2. **wB97X-D4 S1 optimization:** rejected at input (`Invalid or unknown value for Exchange in DFT GXC`, `outputs/execution_jobs/job_96ccac38edb04a608a363cac2cb375de/stdout.log`) and a rerun aborted (`job_3d86efa4b1b64437bb0d26356ea8d6f5/stdout.log`). The wB97X-D4 relaxed-emission sensitivity track was therefore abandoned; its absorption screen did complete and is used in §4.2.
3. **Native B3LYP S1 optimizations:** aborted with `Third functional derivative of a B88 exchange-containing functional requested … use the LibXC version` (`job_2b57051f3c8d43ae80c20393a3e4542a`, `job_198b5e6a42404cd78b826ed3a960d43b`). All production S1 optimizations used LibXC(B3LYP) (verified to give identical absorption energies to native B3LYP).
4. Several early analysis-script runs failed on input parsing and were repaired; no scientific numbers were taken from failed runs.

## 7. Artifact map (workspace-relative)

- **Model/fragments:** `outputs/execution_jobs/job_961f8e118bba479ab7a8d73599e47573/outputs/wg1_prep.json`, `…/wg1_start.xyz`
- **Conformers:** CREST ensemble `outputs/execution_jobs/job_b6d9e53e0ad1457e815d318d93d2bbd7/outputs/generate_conformer_ensemble/crest/05db3fcee1fa/crest_conformers.xyz`; index `outputs/execution_jobs/job_fcd0610f66804e04a3b87d1faf8569aa/outputs/conformer_index.json`; DFT re-ranking logs `job_6753eff8…` (conf_01, lowest), `job_bb60d145…`, `job_67cf3a59…`, `job_9e1103b4…`, `job_2c684cd6…`, `job_5ed9f63a…` (all `stdout.log` under `outputs/execution_jobs/`)
- **S0 optimizations:** logs `outputs/execution_jobs/job_a427777d0c324a85bc3ba9c9889f2dc5/stdout.log` (solution), `job_04958f6768114aaf8625cab2dc3833cf/stdout.log` (vacuum); metrics `job_4dde186a…/outputs/geom_metrics_s0_sol_b3lyp.json`, `job_3e2bc998…/outputs/geom_metrics_s0_vac_b3lyp.json`; geometries `job_f1aa9ee5…/outputs/s0_sol_b3lyp.xyz`, `job_bcb8f573…/outputs/s0_vac_b3lyp.xyz`
- **Absorption:** summaries `outputs/execution_jobs/job_5dfd14eb3aa443efb702c2c866acf6ff/outputs/tddft_abs_sol_b3lyp.json`, `job_9bd0211e6cf04a55ad0fcb1c0cea5bd1/outputs/tddft_abs_vac_b3lyp.json`, `job_99d91adac573439d82fa7e7658d1abb2/outputs/tddft_abs_sol_b3lyp_tzvp.json`, `job_d3da4b8bc9cd49a9a20edcd96f2782a4/outputs/tddft_abs_sol_wb.json`; native logs `job_daa89dd9…`, `job_14e160cd…`, `job_e26b2581…` (stdout.log)
- **Functional screens:** `outputs/execution_jobs/job_247d44f8…/stdout.log` (CAM-B3LYP), `job_62add94b…/stdout.log` (wB97X-D4), `job_871e569c…/stdout.log` (B3LYP)
- **S1 optimizations / emission:** logs `outputs/execution_jobs/job_6c2371ff20ac4093b6f7c7e97c21e261/stdout.log` (solution, converged), `job_04843ace77ea4dcd9d7440362707d545/stdout.log` (vacuum, converged); final-block summaries `job_054022f5…/outputs/s1_tddft_sol_final.json`, `job_18089cfa…/outputs/s1_tddft_vac_final.json`
- **S1 structures:** `outputs/execution_jobs/job_46a63a5d1b5344799ca7d7faad86d644/outputs/s1_geom_sol.json` and `…/s1_sol_b3lyp.xyz`; `job_5b00b536…/outputs/s1_geom_vac.json` and `…/s1_vac_b3lyp.xyz`
- **Orbital localization:** `outputs/execution_jobs/job_63f793b4817e459da2845dd96853ea3b/outputs/mo_loc_abs_sol_b3lyp.json` (S0), `job_b6d7354b…/outputs/s1_mo_loc_sol.json`, `job_7eee540d…/outputs/s1_mo_loc_vac.json` (S1 geometries)
- **Analysis code and ORCA decks:** `code/wg1_*.py`, `code/orca/*.inp`, `code/orca/mo_export.json.conf`
- **Machine-readable result:** `report/results.json`

## 8. Resource use (actual)

~40 successful calculations: 4 geometry optimizations (2 S0 + 2 S1; the S1 runs took ~3 h each on 16 cores), 10 absorption/screen TDDFT single points, 8 conformer single points, 2 CREST/conformer-search runs, 6 `orca_2json` exports, and 12 analysis programs. Peak reservation 16 cores × 48 GiB per native job within the 48-core / 200 GiB task budget; total wall time used ≈ 7.5 h of the 96 h budget. All scientific work ran through the managed native/programmable layers; no unmanaged interpreters were used for scientific results.
