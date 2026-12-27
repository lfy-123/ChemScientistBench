# WG-1 (monocation, E-styryl) — separated absorption/emission bands and environment-sensitive optics: structural/electronic account

## Direct answer

In the 1,2-ethanediol (SMD) solution model, the visible absorption band of WG-1
(C56H50N3+, charge +1, singlet) is carried by a **single bright intramolecular
charge-transfer (ICT) π→π\* excitation, S0→S1**: a natural-transition-orbital
(NTO) pair with 93 % weight that moves density from the diphenylamino (dpa)
donor arm toward the indolium–vinylene–styryl acceptor. Vertical S1 energy:
**3.0236 eV (410.0 nm), oscillator strength f = 2.071**. After the molecule
relaxes on S1, vertical emission returns to S0 at **2.3867 eV (519.5 nm),
f = 2.128** — the *same* 202→203 ICT transition (NTO weight 0.944), now with a
contracted hole–electron separation (5.09 Å vs 7.46 Å at the S0 geometry).

The resulting **Stokes separation is 0.637 eV (5138 cm⁻¹; 410.0→519.5 nm,
109.4 nm)**, and it decomposes cleanly:

| component | value | origin |
|---|---|---|
| geometry relaxation (same vacuum Hamiltonian) | 0.4258 eV | bond-length-alternation (BLA) inversion along N1=C2–Ca=Cb–Cipso and vinylene planarization (23.9°→8.2°) in S1 |
| SMD solvent response at the S0 geometry | 0.2389 eV | blue-shift of vertical absorption upon solvation (S1 less stabilized than S0 at fixed geometry) |
| SMD solvent response at the S1 geometry | −0.0278 eV | small residual relaxation stabilization at the excited minimum |

(The absorption- and emission-side reorganization energies relative to the
adiabatic gap are 0.3466 eV and 0.2904 eV, summing exactly to 0.637 eV.)

The isolated-molecule model keeps the *same physical bright ICT state* —
vertical S1 at **2.7577 eV (449.6 nm), f = 2.206** — but 0.266 eV lower and
spatially much more extended (hole–electron separation 13.32 Å vs 7.46 Å),
because in vacuum the unscreened charge-transfer excitation is stabilized by
its own field. Environment comparison is therefore by physical character and
strength (all four reference calculations put the bright ICT in the 1.6–3.1 eV
range with f ≈ 1–2.2), **not by root number**: with a global functional
(B3LYP) at the isolated geometry, the bright ICT becomes root 2 (558.0 nm,
f = 1.50) behind a weak root 1 (1077.8 nm, f = 0.25), while in SMD it returns
to root 1 (578.1 nm, f = 1.06) — a direct demonstration that root indices are
not state identities.

Electronically, excitation makes the chromophore substantially more polar:
S1 dipole **19.51 D vs S0 14.03 D** in the EG model, which is why a polar
H-bonding environment (the SMD 1,2-ethanediol model, and experimentally
glycerol) differentially stabilizes the relaxed ICT emissive state. The
experimental glycerol observation (abs 582 nm, fl 710 nm; Stokes ≈ 0.31 eV)
and the ethanol/petroleum-ether 1:9 enhancement of the 650/710 nm bands are
retained as **distinct contextual observations**: the present single-conformer
continuum-model reproduction captures the *direction and physical origin* of
the separation and its environmental sensitivity, but cannot adjudicate the
paper's proposed environmental-response mechanism (microviscosity/aggregation)
— that would require explicit-solvent, twisted-state, or aggregate models that
were deliberately out of scope.

---

## System and scope

- Species: WG-1 monocation, isomeric SMILES
  `CC[N+]1=C(/C=C/c2ccc(N(c3ccc(C)cc3)c3ccc(C)cc3)cc2)C(C)(C)c2c3ccc(-c4ccc(N(c5ccccc5)c5ccccc5)cc4)cc3ccc21`
  (E styryl configuration), C56H50N3+, charge +1, multiplicity 1 (singlet),
  109 atoms. Strict charge/spin declared in every `method_spec`.
- Environments modeled: (i) **1,2-ethanediol (SMD) solution model**;
  (ii) **isolated molecule (vacuum)**. Experimental glycerol and
  ethanol/petroleum-ether observations are context only.
- Required outcomes (all addressed below): excitation identity for absorption;
  emission from relaxed S1 in the solution model; Stokes separation;
  environment comparison by physical character; structural/electronic changes;
  limits of the environmental-response interpretation.
- Not pursued per scope: vacuum fluorescence pathway, twisted-state (TICT)
  pathway, viscosity–rate models, aggregates, biology. No missing evidence was
  papered over with labels such as "TICT".

## Action / calculation sequence (all through managed jobs)

Route followed: `computational_route.md` (S0 and S1 relaxations in the EG
model; absorption/emission at the corresponding geometries; orbital/transition
spatial character; separate isolated-molecule S0 + low absorption states;
physical-state tracking rather than root numbers).

| # | step | tool / backend | job_id | key result |
|---|---|---|---|---|
| 1 | 3D embedding | execute_action `generate_3d_structure` / **rdkit** (ETKDG, seed 20261206) | job_6beb0281a49b4e43bdcdafc81d15f28c | art_5f362061… (initial structure + molblock) |
| 2 | pre-optimization | execute_action `optimize_geometry` / **xtb** (GFN2) | job_a8bdeb445ba845388426c4b39902d2b7 | E = −153.86675 Eh |
| 3 | S0 opt, SMD EG | execute_action `optimize_geometry` / **orca** (wB97X, D4, def2-SVP) | job_2f55d7d349444c5ba0b78d5e9780adc9 | E = −2326.015735 Eh → outputs/wg1_s0_eg.xyz |
| 4 | S0 opt, isolated | execute_action `optimize_geometry` / **orca** | job_5ef4e857794e471b90b9bf8895e0e254 | E = −2325.947849 Eh → outputs/wg1_s0_vac.xyz |
| 5 | vertical absorption, EG | submit_native_job (ORCA 6.1.1; `deck_abs_eg.inp`) | job_9415e7a5fc29404c98f9722882569e8b | S1 410.0 nm f=2.071; NTOs |
| 6 | vertical absorption, isolated | submit_native_job (`deck_abs_vac.inp`) | job_8705d7422a7e4e93ac65dd123cea7084 | S1 449.6 nm f=2.206 |
| 7 | isolated Hamiltonian at EG geometry | submit_native_job (`deck_abs_vac_at_s0eg.inp`) | job_a2a748b0f7b54e7d8dc7316b7e92f537 | 2.7847 eV (solvent-response split) |
| 8 | **S1 geometry optimization, EG** | submit_native_job (`deck_s1opt_eg.inp`; TD-DFT IRoot 1, FOLLOWIROOT) | job_ea3ca54748604788b31b9e75b5bab6d3 | converged, root stayed 1 → outputs/wg1_s1_eg.xyz |
| 9 | vertical emission, EG | submit_native_job (`deck_em_eg.inp`) | job_84ca65e98abc4311ae2ac6ef2e68dd5e | S1→S0 519.5 nm f=2.128 |
| 10 | vacuum Hamiltonian at S1 geom | submit_native_job (`deck_em_vac_at_s1.inp`) | job_42422b972322483abc1dec4c24f854d6 | 525.6 nm (structure-only baseline) |
| 11 | B3LYP absorption EG / isolated | submit_native_job (`deck_abs_eg_b3lyp.inp`, `deck_abs_vac_b3lyp.inp`) | job_8aaafd882eab4016a7dd729c8c955b62 / job_01e0f1546322451dad9449da54271da6 | root-ordering demonstration |
| 12 | B3LYP S1 opt EG (LibXC) + self-consistent emission | submit_native_job (`deck_s1opt_eg_b3lyp_libxc.inp`, `deck_em_eg_b3lyp_at_b3s1.inp`) | job_e436608600c048438f2c6c2dea8e4796 / job_1074f75bb86e4a4593e2db8469404942 | converged; 766.7 nm f=1.24 |
| 13 | MO/basis/overlap exports | submit_native_job (**orca_2json**, `mo_export_S.json.conf`) | (two export jobs feeding step 14) | s0eg.json / s0vac.json |
| 14 | state spatial-character analysis | submit_analysis_program (`wg1_state_analysis2.py`, runtime core) | job_62a40862974547ba964fcd1b822f1443 | NTO fragment profiles, hole–electron separations |
| 15 | geometry analysis | submit_analysis_program (`wg1_geom_analysis.py`, runtime core) | job_285b0c880b104893840bfded74e20617 | bond/torsion/RMSD tables |
| 16 | consolidated energetics (final, v4) | submit_analysis_program (`wg1_energetics.py`, runtime core) | job_5c3488b4782e49d9878fa1216ea93314 | Stokes decomposition, adiabatic gap |

Earlier failed native attempts (job_daa1f4a8, job_cc0c4e0a: unrecognized
`TDDFT` keyword; job_6c1f43bb etc.) were diagnosed from logs and superseded by
the corrected decks above; no duplicate of a successful calculation was run.

## Methods and parameters

- **Software**: ORCA 6.1.1 (native decks + orca_2json), xTB (GFN2) and RDKit
  through managed Actions; Python analysis in the toolbox "core" runtime
  (numpy, RDKit). All files staged inside managed job directories; no shell
  interpreters used for science.
- **Electronic structure**: wB97X range-separated hybrid + D4 dispersion,
  def2-SVP basis, TightSCF; TD-DFT with `tda false` (full linear response),
  12 roots for absorption / 5 for emission; charge +1, multiplicity 1.
  Solvation: `%cpcm smd true SMDsolvent "1,2-ethanediol"` (the SMD name that
  resolves; "ethylene glycol" is not in the ORCA solvent table).
- **S1 optimization**: `%tddft NRoots 5, IRoot 1, FOLLOWIROOT true` (note the
  documented deviation: this deck omitted `tda false`, so gradients were on
  the TDA surface; the root identity was verified to stay on root 1 throughout
  and the same optimized geometry was re-evaluated with the full-TD
  Hamiltonian for emission).
- **Robustness cross-check**: B3LYP/def2-SVP (same solvent model), requiring
  `! LibXC(B3LYP)` for analytic ES gradients (B88 analytic third derivative is
  unavailable in ORCA 6.1).
- **State characterization**: NTO decomposition from the TD-DFT output; MO
  coefficients + AO overlap exported via orca_2json; Mulliken AO-weight
  fragment decomposition (C·S) of the dominant NTO hole/electron partners over
  RDKit-molblock-defined fragments; hole–electron barycenter separation;
  Kabsch RMSD, torsions and ring-planarity metrics for structures.
- **State tracking policy**: states compared by NTO pair, fragment character,
  oscillator strength and energy across geometries/environments — explicitly
  not by root index.

## Intermediate and final results

### Absorption (vertical, at each environment's own S0 minimum)

| model | S1 | f | S2 | S3 | S4 |
|---|---|---|---|---|---|
| wB97X SMD EG (job_9415e7a5) | **3.0236 eV / 410.0 nm** | 2.071 | 4.009 eV (f 0.355) | 4.287 (0.245) | 4.435 (0.389) |
| wB97X isolated (job_8705d742) | **2.7577 eV / 449.6 nm** | 2.206 | — | — | — |
| B3LYP SMD EG (job_8aaafd88) | 2.1445 eV / 578.1 nm | 1.063 | 2.363 (0.66) | 3.008 (0.066) | — |
| B3LYP isolated (job_01e0f154) | root1 1.1504 eV / 1077.8 nm | 0.253 | **bright ICT at root 2: 2.2218 eV / 558.0 nm** | 1.499 | — |

The S1 NTO of the solution model is one pair, 202a→203a, n = 0.929: hole on the
dpa donor (peri rings 0.24 + dpa phenyl 0.20 + N 0.16) plus indolium 0.13;
electron on indolium 0.45 + vinylene 0.28 + styryl phenyl 0.18. Isolated: same
pair, n = 0.932, hole dpa_peri 0.39 + dpa_ph 0.28 + N_dpa 0.26. The higher
singlets (S2–S4) are weak, mixed ππ\* states and carry little of the band.

### Emission from the relaxed S1 (solution model)

- S1 optimization: 26 gradient cycles, converged ("THE OPTIMIZATION HAS
  CONVERGED"), FOLLOWIROOT log shows IRoot stayed 1 at every step
  (outputs/analysis/s1opt_state1_trajectory.txt).
- Vertical S1→S0 at the relaxed geometry: **2.386653 eV / 519.5 nm, f = 2.128**,
  same 202→203 ICT NTO, n = 0.944, hole–electron separation contracted to
  5.09 Å.
- Self-consistent B3LYP cycle (same solvent model): absorption 578.1 nm →
  emission 766.7 nm, Stokes 0.5274 eV — the relaxed-S1 emission mechanism is
  functional-robust in kind.
- The vacuum Hamiltonian at the same S1 geometry emits at 525.6 nm
  (f = 2.135), isolating the structure-only contribution.
- Adiabatic S1−S0 gap in the solution model: **2.677 eV** (full-TD total at the
  optimized S1 geometry minus the S0 minimum, both including the SMD term).
  The vertical values bracket it: 3.0236 eV (abs side) and 2.3867 eV (em side),
  with reorganization energies 0.3466 / 0.2904 eV summing to the 0.637 eV
  vertical Stokes shift.

### Structural changes S0(EG) → S1(EG) (job_285b0c88)

- **BLA inversion along the cyanine-like backbone** (Å):
  N1=C2 1.317→1.371; C2–Ca 1.434→1.390; Ca=Cb 1.359→1.417; Cb–Cipso 1.452→1.407 —
  the alternating double/single pattern of the ground state equalizes toward a
  polymethine-like S1 minimum.
- **Vinylene planarization**: N1=C2–Ca=Cb torsion 23.85° → 8.20°.
- **E configuration retained**: C2–Ca=Cb–Cipso 178.3° → −169.6° (still trans).
- Peripheral dpa torsions essentially unchanged (~135–138°); all aromatic rings
  stay planar (planarity RMS ≈ 0.004 Å); end-to-end N1···N(dpa) 12.08→12.06 Å.
- Kabsch RMSD: backbone 0.577 Å (all atoms 0.656 Å) between S0 and S1; the two
  S0 models (EG vs vacuum) differ by only 0.109 Å backbone RMSD, and the
  solvation effect on the *ground* geometry is minor — the environment acts
  mainly on the excited-state energetics.

### Electronic/environmental sensitivity

- Ground-state dipole: 14.03 D (EG) / 14.21 D (isolated); excited-state dipole
  at the relaxed S1: **19.51 D**. The ICT excitation adds ~5.5 D, so a polar,
  H-bond-donating environment stabilizes S1 selectively.
- SMD stabilization of the S0 minimum: 1.8472 eV (0.067886 Eh).
- Solvent response on the vertical gaps: +0.2389 eV at the S0 geometry
  (blue-shifts absorption at this level of theory), −0.0278 eV at the S1
  geometry; the large isolated-molecule hole–electron distance (13.3 Å) shows
  the CT state is far less self-screened in vacuum.

## Answers to the required outcomes

1. **Which physical excitations carry absorption?** One transition: the bright
   ICT π→π\* S0→S1 (single NTO pair dpa-donor→indolium/vinylene acceptor,
   93 % weight, f ≈ 2.07–2.21) in both models. S2–S4 are weak, mixed states.
2. **Emission from relaxed S1 in the solution model?** Established by a
   converged, root-tracked S1(EG) optimization plus vertical S1→S0 evaluation:
   519.5 nm, f = 2.128, same ICT state, adiabatic gap 2.677 eV. This was *not*
   inferred from any absorption transition or ground-state orbital gap.
3. **Stokes separation?** 0.637 eV (5138 cm⁻¹, 109.4 nm), decomposed into
   geometry relaxation 0.426 eV (BLA inversion + planarization) and net solvent
   response ≈ 0.211 eV (0.239 − 0.028). Both sides' reorganization energies
   reconstruct the shift exactly.
4. **Environment comparison by physical character/strength:** the bright ICT
   persists in every calculation (1.62–3.02 eV, f ≈ 1–2.2) but its root number
   moves (B3LYP isolated: root 2; all others: root 1); the solution model
   blue-shifts vertical absorption by 0.266 eV vs the isolated S0 minimum at
   wB97X and contracts the CT distance 13.3→7.5 Å. A global functional further
   shows the absolute-scale dependence (578 nm vs 410 nm) without changing the
   state identity — exactly why range separation matters for CT states.
5. **Structural/electronic changes:** BLA inversion, vinylene planarization,
   backbone RMSD 0.58 Å, E geometry retained, dipole +5.5 D, emission from a
   more contracted, more polar S1 minimum.
6. **Limits of the environmental-response interpretation:** the model is a
   single-conformer dielectric continuum (SMD 1,2-ethanediol) + isolated
   reference; it explains the band separation and its polar-environment
   sensitivity via ICT relaxation/solvation, but the experimental glycerol
   (582→710 nm) and ethanol/petroleum-ether 1:9 (enhanced 650/710 nm)
   observations involve a different, H-bond-rich/high-viscosity environment and
   possibly aggregation; those mechanistic attributions remain outside what
   these calculations can test (no explicit solvent, no twisted-state pathway,
   no rates). The experiment is cited as context, not reproduced numerically.

## Deviations from the route (documented, not hidden)

- The S1 optimization deck used TDA gradients (missing `tda false`); the
  optimized geometry was subsequently evaluated with the full-TD Hamiltonian
  (vertical emission 2.3867 eV) and with TDA at the same geometry (2.3143 eV);
  conclusions use the full-TD values and the root identity was verified.
- B3LYP required `! LibXC(B3LYP)` for analytic S1 gradients in ORCA 6.1
  (B88 analytic third derivative unavailable); results otherwise identical in
  intent.
- Adiabatic gap computed from the ORCA "FINAL SINGLE POINT ENERGY" totals
  (which include the CPCM term and equal E(S0)+ΔE), not from the
  "CIS/TD-DFT TOTAL ENERGY E(tot)" line, which excludes CPCM; verified
  numerically (last FINAL = E(SCF)+DE to 10⁻⁹ Eh). An earlier draft mislabeled
  0.1252 Eh as eV; the corrected value is 3.4068 eV for the E(tot)-based
  difference, which is *not* the physical adiabatic gap for the reason above —
  the physical value is 2.677 eV.

## Evidence index (workspace-relative)

Structures: `outputs/wg1_s0_eg.xyz`, `outputs/wg1_s0_vac.xyz`,
`outputs/wg1_s1_eg.xyz`, `outputs/wg1_s1_eg_b3lyp.xyz`.
ORCA decks: `code/deck_*.inp` (abs/em/opt/SP, both functionals, both
environments), `code/mo_export_S.json.conf`.
Analysis scripts: `code/wg1_state_analysis2.py`, `code/wg1_geom_analysis.py`,
`code/wg1_energetics.py`, `code/wg1_manifest2.json`.
Analysis results: `outputs/analysis/wg1_energetics_v4.json`,
`outputs/analysis/wg1_energetics_table_v4.tsv`,
`outputs/analysis/wg1_states_summary_v2.tsv`,
`outputs/analysis/wg1_states_*.json`,
`outputs/analysis/wg1_geometry_analysis_all.json`,
`outputs/analysis/wg1_geometry_table_all.tsv`,
`outputs/analysis/wg1_fragment_atom_groups.json`,
`outputs/analysis/s1opt_state1_trajectory.txt`.
Raw calculation records: `outputs/execution_jobs/<job_id>/` (request.json,
stdout.log, outputs/, status.json) for every job id in the table above.
Task context: `data/inputs/system.json`, `computational_route.md`.
