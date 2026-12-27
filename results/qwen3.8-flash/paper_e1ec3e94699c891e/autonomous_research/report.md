# Molecular account of luminescence and light-induced ROS behavior of YBL-OH, YBL and YOL

## Direct answer

All three supplied bromide salts share one molecular design: an (E)-vinylene-linked
donor–π–acceptor cation — diphenylamino (DPA) donor, phenylene–thiophene π-bridge,
and a positively charged N-heterocycle acceptor (quinolinium in YBL/YBL-OH, pyridinium
in YOL). At one matched computational protocol (r2SCAN-3c S0 geometries; CAM-B3LYP/def2-SVP
TD-DFT with CPCM), the same three computed facts connect the two observed behaviors:

1. **Long-wavelength fluorescence.** The lowest bright singlet in every dye is a single
   dominant donor→acceptor intramolecular charge-transfer (ICT) excitation — the leading
   natural-transition-orbitals (NTO) pair carries 95.8–96.8 % of the transition in all
   five models (YBL vs YBL-OH: 0.9583 vs 0.9578, ORCA 0.9663 vs 0.9662), with the
   hole–electron centroid separation D_he = 5.28–5.37 Å: the hole sits on DPA + bridge
   (~0.64 electron), the electron on the charged acceptor (0.33–0.36) plus π-bridge.
   Vertical S1 absorption in water CPCM: YBL core 2.240 eV (553.5 nm, f = 2.01),
   YOL core 2.424 eV (511.5 nm, f = 1.98); full cations 2.250/2.277/2.443 eV.
   Fluorescence-region energetics from relaxed-S1 geometries: vertical emission
   YBL 1.913 eV (648 nm), YOL 2.081 eV (596 nm), both bright (f ≈ 2.27), with computed
   Stokes shifts of 0.327/0.343 eV.
2. **Aggregation/viscosity-sensitive emission.** The same ICT state *demands planarity*:
   the thiophene–phenylene torsion collapses from 12.3° (YBL S0) to 0.3° (S1) and
   11.3°→0.5° (YOL), the 19-heavy-atom π-skeleton RMS deviation from planarity drops
   0.106→0.011 Å (YBL) / 0.073→0.006 Å (YOL), and the central vinyl C=C elongates
   1.379→1.403 Å (quinoidal bond-length-alternation inversion). Torsional motion is
   therefore the S1 relaxation coordinate; restricting it (stacks, viscous/poor-solvent
   media as the ethanol fraction rises) closes that non-radiative gate and enhances
   fluorescence. A model anti-parallel π-stack adds the complementary aggregate physics:
   the lowest dimer exciton is dark (f ≈ 0.05–0.06, red-shifted) and the monomer-strength
   oscillator is pushed to a blue-shifted bright state (+0.119 eV YBL, +0.147 eV YOL) —
   H-type excitonic ordering.
3. **Light-induced ROS behavior.** In all five models the computed T1 lies 0.08–0.19 eV
   *above* the O2 X³Σg⁻→¹Δg level (≈0.98 eV): T1 = 1.062 (YBL core), 1.078 (YBL full),
   1.100 (YBL-OH full), 1.140 (YOL core), 1.167 (YOL full) eV. Each dye therefore has a
   thermodynamic *propensity* for type-II (triplet-energy-transfer) ¹O₂ sensitization,
   consistent with all three giving a light-dependent DCFH signal. The triplet excitation
   is spatially distinct from S1 — D_he(T1) = 2.32–2.47 Å, roughly half the singlet CT
   distance — so T1 is the more locally π-stacked state suited to collisional energy
   transfer. **This remains an energetic statement only**: no ISC rate, spin–orbit
   coupling, or ROS quantum yield was computed, so observed DCFH differences among dyes
   must NOT be read as established differences in molecular rate constants.

**Which molecular differences matter:** the acceptor π-system. Pyridinium vs fused
quinolinium shifts S1 by +0.184 eV (water), +0.181 eV (ethanol), +0.194 eV (full cations)
— reproduced at matched physical state — shifts T1 by +0.089 eV and emission by +0.168 eV,
and localizes the S1 electron more strongly on the acceptor (0.359 vs 0.337 in the full
cations). **Which proposed distinctions are NOT supported:** the YBL-OH hydroxyl is on
the non-conjugated tail (tail-truncated cores are canonical-SMILES identical); computed
effects are +0.028 eV on S1, +0.022 eV on T1, ≤0.003 on the CT population, 0.0005 on NTO
purity — below meaningful resolution, so YBL-OH vs YBL is not an electronic distinction.
A dye-class label or a single orbital gap also does not support ranking the ROS response.

## Species and conditions studied

Organic cations only (Br⁻ omitted, consistent with a spectral response that tracks the
cation): C41H41N2OS⁺ (YBL-OH), C42H43N2S⁺ (YBL), C38H41N2S⁺ (YOL) — all verified
formula-and-E-stereochemistry matches (RDKit, explicit-H counting; `outputs/structures/identity_report.json`).
Modeling compared the full cations and π-conjugated "core" models (N-tail → methyl) to
isolate chromophore effects, at charge +1 / singlet throughout (strict `method_spec`
charge/multiplicity on every submission). Solvation: CPCM water (physiological-buffer-like)
and CPCM ethanol (titration endpoint-like) — solvent itself moves S1 by only −0.022/−0.025 eV.

## Action sequence actually executed

| # | Stage | Action / layer | Backend / method | Key parameters |
|---|-------|----------------|------------------|----------------|
| 1 | Build/verify structures | `submit_analysis_program` (runtime core) | RDKit ETKDGv3 + MMFF94 | 40 confs, seed 20261201; explicit-H formula + STEREOE check |
| 2 | S0 geometries (×5) | `optimize_geometry` batch (key s0opt-r2SCAN3c-002) | orca / r2SCAN-3c | charge +1, mult 1, Tight, ≤200 steps |
| 3 | Absorption (×7) | `calculate_excited_states` (abs-core-*, abs-full-*, abs-etoh-*) | orca / CAM-B3LYP def2-SVP full TD-DFT | 6 roots, singlet, CPCM water ×5 / ethanol ×2 |
| 4 | S1 relaxation + emission (×2) | `submit_native_job` ORCA 6.1.1 | CAM-B3LYP/def2-SVP TDA iroot=1 Opt | CPCM water; vertical emission read from final step |
| 5 | Triplets (×5) | `submit_native_job` ORCA | CAM-B3LYP/def2-SVP full TD, triplets | nroots 5, CPCM water (`code/orca/trip_*.inp`) |
| 6 | Dimers | analysis program + `optimize_geometry` (xtb) + `calculate_energy` (orca) + `calculate_excited_states` | GFN2-xTB opt; TDA CAM-B3LYP/def2-SVP | anti-parallel offset stacks, charge +2 singlet |
| 7 | Hole–electron CT moments (×5) | `submit_analysis_program` (runtime quantum, keys nto1-*-001) | PySCF 2.13.1 CAM-B3LYP/def2-SVP TDA | analytic int1e_r/int1e_r2 moments, NTO SVD, fragment Mulliken |
| 8 | Consolidation | `submit_analysis_program` (consolidate-002) | reads artifacts only | Stokes, ΔE, ΔS–T, dimer shifts |

## Intermediate results (all values from stored artifacts)

- **S0 energies (r2SCAN-3c, Eh):** −1819.0264 YBL_core, −1665.4125 YOL_core,
  −2133.4321 YBL_full, −2169.3484 YBL-OH_full, −1979.8212 YOL_full.
- **Absorption S1 (eV / nm / f), CPCM water:** 2.2399/553.5/2.007 (YBL core);
  2.4241/511.5/1.980 (YOL core); 2.2495 (YBL); 2.2771 (YBL-OH); 2.4432 (YOL full).
  Ethanol: 2.2183 / 2.3996 eV.
- **Vertical emission (eV / nm / f):** YBL 1.9126/648.2/2.272; YOL 2.0811/595.8/2.275.
  Stokes proxies 0.327 / 0.343 eV.
- **Triplets (eV):** 1.0621/1.1400/1.0776/1.0997/1.1666 (order as in S0 list);
  S1−T1 gaps 1.17–1.28 eV.
- **Spatial CT character (PySCF TDA, gas, converged ×5):** S1 leading-NTO weight
  0.9583–0.9621; D_he(S1) 5.28/5.37/5.30/5.28/5.37 Å; σ_hole 9.3–9.7 Å, σ_electron
  8.3–8.5 Å; electron on acceptor 0.328/0.354/0.337/0.340/0.359; D_he(T1) 2.47/2.46/
  2.45/2.32/2.42 Å.
- **State dipoles (Debye):** S0 28.3 (YBL core), 34.5 (YOL core), 20.3/20.4/20.2 (full);
  relaxed-S1 25.0/31.8; on T1 10.3/17.3 — ICT polarization peaks at S1.
- **S1 geometry:** torsion 12.3°→0.3° / 11.3°→0.5°; π-RMS 0.106→0.011 / 0.073→0.006 Å;
  C=C 1.379→1.403 / 1.378→1.402 Å.
- **Dimers (TDA, CPCM water, +2):** YBL dark S1 2.105 eV f=0.060, bright S2 2.359 eV
  f=2.05; YOL dark S1 2.230 eV f=0.053, bright S2 2.571 eV f=3.15.

## Output paths

See `reproducibility.artifact_index` in `report/results.json` for the complete list.
Stable summaries: `outputs/consolidation_summary.json` (all derived deltas),
`outputs/triplet_summary.json`, `outputs/nto_geom_compare.json`,
`outputs/nto_spatial_summary.json` + per-system `outputs/nto_spatial_*.json`
(hole–electron moments), `outputs/nto_occupations.json`,
`outputs/spatial_electronic_summary.json`, `outputs/dipoles_summary.json`;
native logs under `outputs/emission/` and `outputs/execution_jobs/<job_id>/`.

## Honest failures and incomplete threads

- **Resolved thread:** the analytic hole–electron centroid computation. The original
  five-in-one program (job_263da2bd..., grid-level 3) ran ~4.5 h without producing an
  artifact and was cancelled; a first grid-based variant (job_783b00a2...) was cancelled
  after >3.4 h/16 GB. Both were replaced, after operator-authorized continuation, by five
  single-system jobs at grid level 2 (keys nto1-*-001; ORCA-consistent gas-phase TDA),
  all successful — results now in evidence `E_nto_dipole`. The earlier multi-system
  attempts are preserved only as cancelled records; no evidence depends on them.
- **Failed attempts preserved:** first S0-optimization batch rejected (missing required
  `action_settings` optimization_convergence/max_steps → fixed, key -002); first dimer
  ESP batch rejected (referenced paths not yet copied into the workspace); dimer
  calculate_energy batch invalid_request (superseded); native triplet deck rejected
  (unknown %tddft keyword ntossthreshold → removed, keys trip-*-002); first consolidation
  program KeyError (fixed, consolidate-002). Seven cancelled jobs legitimately report
  result_missing; per instructions they were not resubmitted to repair an index.
- **Explicit non-claims:** no ISC/SOC rates, no ¹O₂/ROS quantum yields, no O₂ reaction
  pathways, no bulk heating, no therapeutic performance; no absolute dimer binding energy
  (charge +2 superposition, no thermodynamic cycle); vertical T1 energies only.

## Resource use (recorded)

Per-task budget 48 CPU / 204 800 MiB. Largest single jobs: dimer TD-DFT 16 cores /
32 GB (≈1000 s each); native triplet ORCA 12–16 cores; PySCF spatial jobs 6 cores /
6 GB cap, 6 300–15 250 s each (five run concurrently, peak guest ≤5.9 GB within cap).
Total 78 managed job records at final reporting (73 at continuation + 5 spatial jobs),
all supervised with wait tools, no polling of status files.
