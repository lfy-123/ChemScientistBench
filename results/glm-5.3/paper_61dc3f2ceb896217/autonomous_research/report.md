# WG-1 (benzoindolium styryl dye, monocation): separated absorption and emission bands and environment-sensitive optical behavior

## Direct answer to the task

WG-1's optical response is carried by **two overlapping donor-to-acceptor charge-transfer (CT) singlet excitations**: the lowest, dominated by HOMO→LUMO (hole on the diarylamine donor termini, electron on the indolium–polymethine acceptor), and a second ~0.3 eV higher dominated by HOMO−1→LUMO. Both are strongly allowed (f = 0.9–1.5). The absorption–emission separation is **not** a different electronic state and **not** a twisted state: the relaxed S1 retains the same CT character and the planar chain geometry, and the separation (computed Stokes shift **0.320 eV = 2583 cm⁻¹** in C-PCM 1,2-ethanediol: absorption 643 nm → emission 771 nm) arises mainly from **polymethine-bridge bond equalization in S1** (a cyanine-like relaxation with S0 reorganization energy 0.192 eV) plus electronic/solvent polarization. The environment sensitivity follows from the strong CT character: a polar continuum (1,2-ethanediol, ε ≈ 41) destabilizes the HOMO (−6.46 → −5.12 eV) far more than the LUMO (−5.20 → −2.92 eV), opens the HOMO–LUMO gap (1.26 → 2.19 eV), contracts the electron–hole separation (RMSeh 14.1 → 12.2 Å), and transfers oscillator strength to the lowest CT root. A state's *root number* is therefore not a universal identity: gas-phase "S1" (1.094 eV, 1133 nm, f = 0.318) and solution "S1" (1.928 eV, 643 nm, f = 0.917) are the *same physical HOMO→LUMO CT excitation* with completely different energies and strengths. The experimental viscosity/mixed-solvent effects are only qualitatively connected: they require medium friction, specific H-bonding, and possible aggregation, which the fixed-geometry continuum models do not contain, and are reported as unresolved.

Key numbers (B3LYP(-D3BJ)/def2-SVP, charge +1, multiplicity 1, 0 K):

| Quantity | Gas (isolated) | C-PCM 1,2-ethanediol | SMD 1,2-ethanediol |
|---|---|---|---|
| S0 minimum energy (Eh) | −2325.299938 | −2325.363946 | −2325.359879 |
| S0 dipole (D) | 5.83 | 6.77 | 6.66 |
| HOMO→LUMO vertical S1 | 1.094 eV / 1133 nm, f = 0.318 | 1.928 eV / 643 nm, f = 0.917 | 1.988 eV / 624 nm, f = 1.121 |
| HOMO−1→LUMO vertical S2 | 2.122 eV / 584 nm, f = 1.475 | 2.240 eV / 554 nm, f = 1.010 | 2.263 eV / 548 nm, f = 0.786 |
| HOMO–LUMO gap (eV) | 1.258 | 2.192 | 2.266 |
| RMSeh (S1) | 14.13 Å | 12.19 Å | — |

Emission (solution model, C-PCM 1,2-ethanediol): relaxed S1 emits at **1.608 eV (771 nm), f = 1.079**; Stokes shift 0.320 eV (2583 cm⁻¹); S0 reorganization energy at the S1 geometry 0.192 eV (1553 cm⁻¹). The experimental separation in glycerol (582 → 710 nm, ~0.31 eV) is closely matched in magnitude, while absolute wavelengths carry the usual B3LYP red-shift for CT states and the solvent identity differs (ethanediol model vs glycerol experiment).

Structural relaxation (S0 → S1, C-PCM 1,2-ethanediol): N3=C4 1.341 → 1.388 Å; C5=C6 1.378 → 1.401 Å; C4–C5 1.413 → 1.393 Å; torsions stay 179–180° (no twisting). The chain equalizes toward a cyanine-like structure.

Charge-transfer character (TheoDORE fragment populations, S1): hole 0.594 (C-PCM) / 0.758 (gas) on the styryl-phenyl bis(p-tolyl)amino donor; electron 0.890 (C-PCM) / 0.883 (gas) on the indolium–styryl acceptor; the emitting state at the S1 minimum retains hole 0.594 / electron 0.887.

## Action sequence, software, methods, and parameters

1. **3D structure generation** — RDKit 2025.09.5 ETKDG embedding (typed Action `generate_3d_structure`, seed 777, 50 attempts; the first attempt with seed 20261204 failed with RDKit code −1). Result: 109 atoms (C56H50N3), charge +1, E-styryl planar chain, quaternary indolium N.
2. **S0 geometry optimizations** — ORCA 6.1.1, B3LYP-D3BJ/def2-SVP, TightOpt, charge +1, multiplicity 1: (a) gas phase (typed Action `optimize_geometry`, batch), (b) C-PCM(1,2-ethanediol), (c) SMD(1,2-ethanediol) (typed Actions, 8–16 cores). A second independent gas-phase replica from the unrelaxed embedded structure converged to the same minimum. All runs terminated normally with "THE OPTIMIZATION HAS CONVERGED".
3. **Vertical absorption (TDDFT)** — ORCA TDDFT (full RPA) B3LYP/def2-SVP, 5 singlet roots, at each S0 minimum (typed Action `calculate_excited_states`): gas, C-PCM(eg), SMD(eg).
4. **Relaxed S1 (emission state)** — native ORCA input deck via `submit_native_job`: `%tddft nroots 5 iroot 1` with **LibXC(B3LYP/G)**/def2-SVP/C-PCM(1,2-ethanediol) TightOpt. The LibXC variant was required because ORCA's native B3LYP lacks the third functional derivative needed for TDDFT gradients (first two attempts failed with "Third functional derivative of a B88 exchange-containing functional requested… use the LibXC version"). Converged after 17 cycles, normal termination.
5. **Emission energy and reorganization energy** — native B3LYP TDDFT single point at the S1 minimum (emission = E(S1)−E(S0) at that geometry = 1.608 eV) and B3LYP-D3BJ/CPCM S0 single point at the same geometry (reorganization energy 0.192 eV).
6. **Electron–hole / CT analysis** — TheoDORE 2.5.0 `analyze_tden` (via `theodore_compat`) on the ORCA `.cis` + Molden MO files for the gas S0, C-PCM S0, and S1-minimum TDDFT jobs; fragment hole/electron populations, RMSeh, MAeh, Eb. (Two earlier TheoDORE attempts failed on input keywords (`state_num`, `ctnum_mulliken`) and on parsing the multi-cycle S1-optimization output; both were fixed.)
7. **Managed analysis programs** (`submit_analysis_program`, runtime `core`): `wg1_summary_analysis.py` (state table + JSON summary), `wg1_geom_relax_analysis.py` (S0/S1 geometry relaxation), `wg1_ct_analysis.py` (TheoDORE CT metrics consolidation).

All calculations are at 0 K (no thermal sampling); the solvent models are equilibrium continuum models with the ORCA table values for 1,2-ethanediol (dielectric data at 293.15 K).

## Important intermediate results

- Gas-phase TDDFT (job_4b0f54…): STATE 1 = 1.094 eV (HOMO→LUMO 99.6%), STATE 2 = 2.122 eV (HOMO−1→LUMO 92%), with the "Small HOMO/LUMO gap (0.007 Eh)" warning confirming the near-degeneracy of the frontier orbitals in vacuum.
- C-PCM(eg) TDDFT (job_6f857…): STATE 1 = 1.928 eV (HOMO→LUMO 98%), STATE 2 = 2.240 eV (HOMO−1→LUMO 97%). SMD(eg) (job_01a49…): STATE 1 = 1.988 eV, STATE 2 = 2.263 eV — the two continuum models agree within ~0.06 eV, supporting the robustness of the solvent-shift conclusion.
- S1 optimization (job_e7368…): converged, final S1 geometry planar; subsequent native-B3LYP TDDFT at that geometry (job_986b680…) gives S1 = 1.608 eV, f = 1.079, and E(S0) = −2325.084583 Eh; the S0-D3BJ single point (job_85d0e6…) gives −2325.356873 Eh.
- TheoDORE summaries (`tden_summ.txt`): gas S1 RMSeh 14.13 Å / Eb 1.40 eV; C-PCM S1 RMSeh 12.19 Å / Eb 2.18 eV; S1-minimum RMSeh 12.41 Å / Eb 2.00 eV.
- Mulliken charges (SMD S0): indolium N3 −0.168, anilino N11 −0.180, N41 −0.200 — the formal +1 charge is delocalized over the amine/indolium framework, consistent with the CT description.

## Paths to relevant output files

Primary evidence (full ORCA outputs and geometries):
- `outputs/execution_jobs/job_2d70a4ac83494b1180abd2358f458fa6/outputs/optimize_geometry/orca/52b8ad2aa7b6/` — gas S0 optimization (job.out, job.xyz)
- `outputs/execution_jobs/job_7c2c3e87544641309f162a8da1409ef4/outputs/optimize_geometry/orca/1d0424915e47/` — C-PCM(eg) S0 optimization
- `outputs/execution_jobs/job_c1f1faad2860470f9faa48b0b19f9190/outputs/optimize_geometry/orca/78e18b9e94b7/` — SMD(eg) S0 optimization
- `outputs/execution_jobs/job_4b0f54eea87e4d71969d7566a97c06e2/outputs/calculate_excited_states/orca/765131f6c39b/job.out` — gas vertical spectrum
- `outputs/execution_jobs/job_6f857923839240bbb3f1df769f086f84/outputs/calculate_excited_states/orca/c9ebf344c98a/job.out` — C-PCM(eg) vertical spectrum
- `outputs/execution_jobs/job_01a497a1f70a476cad94defd2860291b/outputs/calculate_excited_states/orca/8f9176350aad/job.out` — SMD(eg) vertical spectrum
- `outputs/execution_jobs/job_e7368cd937824093a129aaf3973aa8d7/stdout.log` + `wg1_s1_opt_cpcm_eg.xyz` — S1 optimization
- `outputs/execution_jobs/job_986b680daea143e0af8edd6444bddd3e/stdout.log` — TDDFT at S1 minimum (emission)
- `outputs/execution_jobs/job_85d0e6d11d1e4d9f8419881b32c7bb88/stdout.log` — S0-D3BJ at S1 geometry (reorganization energy)
- `outputs/execution_jobs/job_1969aebfa66c4177b93eb4ae243c739c/tden_summ.txt`, `outputs/execution_jobs/job_c6cdc132b19241a4b5be270b2d7dd055/tden_summ.txt`, `outputs/execution_jobs/job_9bbab919bc014682997b7722ca673e90/tden_summ.txt` — TheoDORE analyses

Consolidated analysis results:
- `outputs/wg1_analysis/wg1_final_summary.json` — all key numbers
- `outputs/wg1_analysis/wg1_states_table.csv` — state-by-state table
- `outputs/wg1_analysis/wg1_geom_relax.json` — S0/S1 structural relaxation
- `outputs/wg1_analysis/wg1_ct_metrics.json` — TheoDORE CT metrics
- `outputs/wg1_analysis/wg1_states_summary.json` — machine-readable summary from the managed analysis

Input decks and analysis programs: `code/wg1_s1_opt_cpcm_eg.inp`, `code/wg1_s1min_tddft.inp`, `code/wg1_s0_sp_at_s1min.inp`, `code/wg1_s0_d3_sp_at_s1min.inp`, `code/wg1_gas_nto.inp`, `code/wg1_cpcm_nto.inp`, `code/wg1_summary_analysis.py`, `code/wg1_geom_relax_analysis.py`, `code/wg1_ct_analysis.py`.

## Established results vs unresolved questions

**Established (computationally supported):**
- The absorption is carried by two bright donor→acceptor CT singlet states in both environments (E1–E3, E6).
- The emission is fluorescence from the relaxed S1 CT state, same character as the absorbing state (E4, E6).
- The absorption–emission separation is dominated by polymethine bond equalization in S1 (0.192 eV reorganization) plus electronic/solvent polarization; the chain does not twist (E4, E5).
- The environment changes state energies, strengths, and ordering through the polar stabilization of the CT state; gas "S1" and solution "S1" are the same physical excitation with very different numbers (E1–E3, E6, E7).
- The computed Stokes shift (0.320 eV) reproduces the magnitude of the experimental separation (~0.31 eV in glycerol).

**Unresolved / not computed:**
- The molecular mechanism of the viscosity-dependent fluorescence intensity and of the enhanced 650/710 nm emission in ethanol/petroleum ether mixtures (medium friction, specific H-bonding, possible aggregation) — implicit-solvent models cannot represent these; no quantitative viscosity-dependent rates were computed (out of scope).
- Vibronic structure and finite-temperature band shapes; absolute wavelengths carry the B3LYP CT red-shift.
- A strictly single-method emission energy: the S1 geometry came from LibXC(B3LYP/G) (required by ORCA's gradient limitation) and the emission energy from native B3LYP at that geometry.
- Conformational sampling of the aryl rotors.

**Failed attempts (preserved for the record):** first RDKit embedding (seed 20261204, code −1); two S1-optimization inputs with native B3LYP/B3LYP-G (ORCA third-derivative error, exit 55) and one LibXC name variant (unrecognized functional name, exit 4); two TheoDORE runs with invalid keywords and one with a multi-cycle output parsing mismatch — all repaired as described above.
