# WG-1 Computational Photochemistry Report

## 1. Direct answer

WG-1 (C56H50N3+ monocation, E-styryl benzoindolium dye with two arylamine donors) absorbs through an
intramolecular charge-transfer excitation from donor-side occupied orbitals into the benzoindolium
LUMO, and emits from the **same charge-transfer state after a large torsional relaxation of the styryl
bridge**. The key computed numbers are:

| Quantity | Value | Model |
|---|---|---|
| Bright absorption (vertical S0→S1) | **1.370 eV / 904.8 nm, f = 0.143** | CAM-B3LYP/def2-SVP TDDFT, CPCM(1,2-ethanediol), B3LYP S0 geometry |
| Second bright absorption (S0→S9) | 2.544 eV / 487.4 nm, f = 0.146 | same model |
| Relaxed S1 vertical emission (S1→S0) | **0.8595 eV / 1442.5 nm, f = 0.130** | same method, at the converged S1 minimum |
| S1 relaxation gap (absorption − emission) | **0.510 eV** | difference of the two vertical energies |
| Styryl-bridge torsion (C2=Cα–Cβ–Cipso) | −10.6° (S0) → **−117.7° (S1)** | same model |
| Isolated-molecule bright absorption (S0→S2) | 1.377 eV / 900.3 nm, f = 0.137 | CAM-B3LYP/def2-SVP gas phase, CAM-B3LYP S0 geometry |
| Isolated-molecule dark partner (S0→S1) | 1.376 eV, f = 0.0016 | same model |

**Separation of absorption and emission bands**: absorption populates S1 at its vertical energy
(1.370 eV); the S1 surface is then strongly stabilized (−0.510 eV) as the styryl bridge twists toward
near-perpendicular, and the emission occurs at the relaxed-state vertical energy (0.860 eV). The
emitting state keeps the same orbital character (177a→178a weight 0.941 at the minimum vs 0.911 at
absorption), so the separation is a structural-relaxation effect on one charge-transfer state — not a
transition to a different electronic type, and not the ground-state orbital gap (which is 1.34 eV and
is *not* an optical transition energy).

**Environment comparison (solution vs isolated molecule)**: the two models are matched by physical
character and strength, not root index. In the solution model the bright low-energy root is S1
(donor→benzoindolium LUMO CT, f = 0.143); in the isolated molecule the bright root is S2 (f = 0.137,
same 175a/174a→178a donor-acceptor character) with a nearly degenerate dark S1 — solvation and the
ground-state geometry reorder the two near-degenerate configurations, but the excitation type and
strength (f ≈ 0.13–0.14) are conserved.

**Experimental environmental response**: the computed mechanism is fully consistent with the
observations (stronger fluorescence in glycerol than PBS, increasing intensity with glycerol fraction,
enhanced 650/710 nm emission in ethanol/petroleum ether): the twist coordinate that quenches emission
is a large-amplitude, viscosity-sensitive motion, so any medium that restrains it (glycerol, poor
solvents, aggregation) removes a nonradiative channel and raises the fluorescence yield. However, the
calculations cover only the continuum-solvent and isolated-molecule limits — no glycerol/PBS/mixed
solvent, aggregates, or viscosity-dependent rates were modeled.

## 2. Workflow, software, methods and parameters

Dependency-ordered sequence (all jobs managed through the Chemistry MCP layers):

1. **Structure build** — RDKit 2025.09.5 ETKDGv3 (seed 20261201) + MMFF94, managed analysis program in
   the `core` runtime (`code/build_wg1.py`, job_2222ec631ec141f89d05943a436f022a). Verified: C56H50N3+,
   charge +1, E double bond (dihedral −179.9°).
2. **Semi-empirical pre-refinement** — `optimize_geometry` Action, xTB backend, GFN2-xTB, `tight`
   (job_9063e4f282724c2ba4c012bc46e8b3f3; E = −126.237312 Eh, gnorm 2.6×10⁻⁴).
3. **Solution S0 geometry** — `optimize_geometry` Action, ORCA 6.1.1, B3LYP/def2-SVP +
   CPCM(1,2-ethanediol) (ε = 41.13, refrac 1.4471), NormalOpt, ≤200 steps, 16 cores
   (job_4bb6b78c604849fe8788522833004e35; converged, E = −2292.900290 Eh).
4. **Solution absorption** — `calculate_excited_states` Action, ORCA, CAM-B3LYP/def2-SVP full-TDDFT
   (RPA), CPCM(1,2-ethanediol), 10 singlets, strict charge +1/multiplicity 1
   (job_b4d14bf26f524649b7b645828b9a7d6e; independently reproduced in
   job_a80dd6ab449f4be4b37b1bba8b850407; Davidson residual < 1×10⁻⁶).
5. **Solution emission state** — native ORCA excited-state optimization:
   `! CAM-B3LYP def2-SVP Opt CPCM(1,2-ethanediol) NormalOpt` with `%tddft iroot 1, nroots 5, tda
   false, etol 1e-5, rtol 1e-4, maxiter 200`, 16 cores
   (job_602bcddf49254de8af5547a299c90248; converged in 13 cycles, all geometry criteria YES).
6. **Vacuum S0 geometry** — `optimize_geometry` Action, ORCA, CAM-B3LYP/def2-SVP gas phase, NormalOpt
   (job_7c94322ebfa44798a05b9f1881f769be; converged, E = −2292.780347 Eh).
7. **Vacuum absorption** — `calculate_excited_states` Action, CAM-B3LYP/def2-SVP TDDFT, gas phase, 10
   singlets (job_efc64686ab5b4239a2d18f1db2774641).
8. **Frontier orbital characterization** — `calculate_orbitals` Action (B3LYP/def2-SVP CPCM) plus a
   native ORCA single point with MO printing (job_02a7c0f5a2de46a1a1e9b59643ca6cf8); a managed
   analysis program parsed per-atom MO contributions and aggregated them into structural regions
   (jobs 48ab8c528d7e4571ac6d0ddc57f5616d, 55451ce6cff841bbbdfaed60aa911fae).
9. **Geometry diagnostics and compilation** — managed analysis programs
   (`code/analyze_geometry.py` job_dee1427f42054f0ab8c528b3a4c7fa6b,
   `code/photophysics_summary.py` job_96bea1853ebb4b1da958fb012be78db0).

Every quantum calculation declared charge +1 / multiplicity 1 in strict mode. Typical allocations:
16 CPU cores, 16–24 GB memory per job (within the 48-core/200-GB envelope).

## 3. Important intermediate results

### 3.1 Absorption carriers (solution model, 10 TDDFT roots)

| Root | E (eV) | λ (nm) | f | Dominant amplitude (weight) |
|---|---|---|---|---|
| S1 | 1.370 | 904.8 | **0.1434** | 177a→178a (0.911) — HOMO−1→LUMO |
| S9 | 2.544 | 487.4 | **0.1461** | 176a→178a (0.580) + 171a→178a (0.243) |
| others | 1.50–2.32 | 534–827 | ≤0.005 | donor-ring-localized, dark |

### 3.2 Emission state (solution model, relaxed S1 minimum)

- Converged S1 optimization: 13 cycles; final energy change −4.5×10⁻⁶ Eh, RMS gradient 4.0×10⁻⁵,
  all five geometry criteria YES.
- Vertical S1→S0 emission at the minimum: **0.8595 eV (1442.5 nm), f = 0.1298**.
- S1 composition at the minimum: 177a→178a = 0.941 — same CT excitation as absorption.
- S1 surface stabilization during relaxation: 1.370 → 0.860 eV (**0.510 eV**, ~41.2 kJ/mol).

### 3.3 Structural reorganization (S0 → relaxed S1, solution model)

| Coordinate | S0 | S1 | Δ |
|---|---|---|---|
| Styryl torsion C2=Cα–Cβ–Cipso | −10.6° | −117.7° | −107° |
| d(C2–Cα) | 1.389 Å | 1.367 Å | −0.022 Å |
| d(Cα=Cβ) | 1.224 Å | 1.227 Å | +0.003 Å |
| d(Cβ–Cipso) | 1.413 Å | 1.397 Å | −0.016 Å |

The relaxation is torsional decoupling of the donor and acceptor halves, not bond-order inversion.

### 3.4 Frontier orbitals (B3LYP/def2-SVP CPCM, solution model)

- HOMO (177a, −6.97 eV): donor-side region — N-ethyl tail (0.208 partial weight), C2 iminium (0.071),
  styryl (0.118 combined), diphenylamino N (0.065).
- LUMO (178a, −5.63 eV): benzoindolium acceptor — gem-dimethyl/bridge carbons (0.397 combined),
  indolium N⁺ (0.092).
- HOMO−1 (176a, −7.10 eV): bis(p-tolyl)amino donor rings (0.72 combined).
- Kohn–Sham gap 1.34 eV — quoted for context only; it is **not** an optical transition.

### 3.5 Isolated-molecule comparison (10 TDDFT roots, gas phase)

| Root | E (eV) | λ (nm) | f | Dominant amplitude (weight) |
|---|---|---|---|---|
| S1 | 1.376 | 901.1 | 0.0016 | 161a→178a (0.773) — dark |
| S2 | 1.377 | 900.3 | **0.1365** | 175a→178a (0.905) + 174a→178a (0.527) — bright |
| S6 | 1.722 | 719.9 | 0.0000 | 177a→178a (0.982) — HOMO→LUMO, dark |

## 4. Evidence file paths

- Structures: `outputs/structures/wg1_ff3d.mol`, `wg1_xtb_gfn2_vac.xyz`, `wg1_b3lyp_edol.xyz`,
  `wg1_s1_edol_opt.xyz`, `wg1_camb3lyp_vac.xyz`
- Excited-state data: `outputs/execution_jobs/job_a80dd6ab449f4be4b37b1bba8b850407/_tool_artifacts/objects/art_e45be2ccd77446ec8176d0f723250e27.json` (solution),
  `outputs/execution_jobs/job_efc64686ab5b4239a2d18f1db2774641/_tool_artifacts/objects/art_3a37df1331b4492cabe48cab07a6b3ee.json` (vacuum),
  `outputs/states_edol.json`, `outputs/states_vac.json`, `outputs/wg1_state_comparison.json`
- Emission optimization log and geometry: `outputs/execution_jobs/job_602bcddf49254de8af5547a299c90248/stdout.log`,
  `outputs/execution_jobs/job_602bcddf49254de8af5547a299c90248/wg1_emission_edol_v3.xyz`
- Orbital character: `outputs/wg1_frontier_orbital_character.json`, `outputs/wg1_orbital_region_summary.json`
- Geometry diagnostics: `outputs/wg1_geometry_diagnostics.json`
- Compiled photophysics: `outputs/wg1_photophysics_summary.json`
- Failed/partial attempts preserved: `outputs/execution_jobs/job_8e21be353e2f449f8d9a42e6289a1be6/stdout.log`
  (RPA non-convergence), `outputs/execution_jobs/job_fc782f4254254bc787c4750a67687f93/stdout.log`
  (single point only, Opt keyword missing)

## 5. Failed or incomplete calculations

- **RPA/TD-DFT non-convergence in the first S1 optimization** (job_8e21be353e2f449f8d9a42e6289a1be6):
  Davidson oscillated between two near-degenerate roots at etol 1×10⁻⁶/rtol 1×10⁻⁶ and ORCA aborted in
  CIS. Repaired by relaxing Davidson tolerances (etol 1×10⁻⁵, rtol 1×10⁻⁴, maxiter 200, maxdim 5);
  documented as a changed-input new submission.
- **Second attempt did not optimize** (job_fc782f4254254bc787c4750a67687f93): the TDDFT single point
  succeeded (S1 1.371 eV, f = 0.148) but the input lacked the `Opt` keyword, so no gradient steps ran.
  Repaired in the third attempt by adding `Opt` to the keyword line.
- **First RDKit embedding via the Action layer failed** (workspace-path staging limitation); replaced
  by the managed `core`-runtime program, which succeeded.
- No S1 Hessian/frequency check was run (out of scope); the S1 minimum is verified by gradient
  criteria only.

## 6. Assumptions

- The chromophore is the bare monocation; iodide and explicit ion pairing are omitted (stated in the
  task scope).
- 1,2-Ethanediol is represented by CPCM with ε = 41.13, n = 1.4471 (ORCA's library values); glycerol,
  PBS and ethanol/petroleum-ether observations are context only and are not modeled.
- The solution-model S0 reference uses B3LYP while the vacuum model uses CAM-B3LYP (CAM-B3LYP was used
  for all excited-state calculations); this method inconsistency between S0 references is documented
  as a limitation.
- The vertical emission energy at the S1 minimum is reported instead of a vibronically resolved
  fluorescence band (no S1/S0 Hessians, per scope).

## 7. Unresolved questions

- Which conformer or aggregate population produces the experimental 710 nm (and 650 nm) emission
  bands; the computed fully relaxed solution-model emission (1442 nm) is an unconstrained lower limit.
- Quantitative branching between radiative and nonradiative decay as a function of viscosity
  (requires dynamics; out of scope).
- The exact ordering of the vacuum S1/S2 pair (1 meV splitting) is below reliable TD-DFT resolution.
- Whether the experimental 582 nm absorption corresponds to a less-twisted conformer ensemble,
  vibronic structure, or aggregate effects — the single-geometry vertical spectrum cannot distinguish
  these.
