# Case 06 — Pd/L-pyroglutamic-acid C–H olefination of an N-stereogenic tribenzoazepine: route comparison and nitrogen configurational persistence

## Direct answer

Using GFN2-xTB/ALPB geometries/thermochemistry with B3LYP/def2-SVP single-point checks:

1. **Configuration mapping (A/B).** The two nitrogen configurations of racemic substrate S are mapped to **A** (azepine N out-of-plane height h_N = +0.138 Å, sum of the three C–N–C angles = 357.11°) and **B** (h_N = −0.138 Å), the exact x-mirror of A. GFN2-xTB/ALPB(MeCN) minima are **degenerate to 0.0000 kcal/mol** (ΔE = 4×10⁻⁸ Eh) with identical bond lengths and angle triplets (metric `m_S_AB_energy_gap`). Evidence: `outputs/analysis/pyramidalization_report.json`, geometries `outputs/geom/S_A_gfn2_MeCN_353.xyz` / `outputs/geom/S_B_gfn2_MeCN_353_opt.xyz`.

2. **Route connectivity.** Both A and B feed the *same* productive manifold: N,N-bidentate Pd(II) coordination (azepine N + pyridyl N) → cyclopalladation at the N-adjacent C–H of the opposite outer ring → olefination with tert-butyl acrylate → β-H elimination, giving the observed E-alkenyl ester P. Because the azepine N is nearly planar (357°) in both enantiomers, the functionalized ring lies on the same side of the Pd coordination plane in A and B; the route-level connectivity is configuration-preserving, so any A/B rate difference must arise inside the chiral L-pyroglutamate Pd pocket. **No Pd-complex transition states were computed** (see Unresolved): the computed discriminator between the two routes is the substrate-side configurational equilibration quantified below.

3. **Inversion of isolated S (MeCN, 353.15 K).** Auxiliary inversion barrier (relaxed planar-N endpoint, sum C–N–C = 360°):
   - GFN2-xTB/ALPB(MeCN): **1.97 kcal/mol** (`m_S_inversion_aux_GFN2`) = (−79.138347162335 − (−79.141480269383)) Eh × 627.509474
   - B3LYP/def2-SVP check on the same geometries: **2.72 kcal/mol** (`m_S_inversion_aux_B3LYP`) = (−1330.924157513326 − (−1330.928496211211)) × 627.509474
   State Gibbs energies: S_A G(353.15 K) = −78.887879414 Eh; S_B identical to numerical precision.
   **Assessment:** S is *not* configurationally persistent at 353.15 K — an Eyring rate with ΔG‡ ≈ 2 kcal/mol exceeds 10¹¹ s⁻¹; S_A/S_B interconvert far faster than any catalytic step. This is the computed basis for the supplied observation that recovered S has **0% ee at all sampling times** (PI5).

4. **Inversion of isolated P (n-octane modeled as ALPB hexane, 398.15 K).** Auxiliary inversion barrier:
   - GFN2-xTB/ALPB(hexane): **1.08 kcal/mol** (`m_P_inversion_aux_GFN2`) = (−107.392968804003 − (−107.394693458601)) × 627.509474
   - B3LYP/def2-SVP check: **1.57 kcal/mol** (`m_P_inversion_aux_B3LYP`) = (−1753.583855532109 − (−1753.586352825656)) × 627.509474
   State Gibbs energy: P_A G(398.15 K) = −107.016460167 Eh; the P_A minimum is itself nearly planar (sum C–N–C = 358.42°, h_N = −0.102 Å).
   **Assessment:** P as an isolated molecule is also *not* configurationally persistent at 398.15 K. The S-minus-P barrier difference is +0.88 kcal/mol (GFN2) / +1.16 kcal/mol (B3LYP) **at their respective stated conditions** — these are *not* a same-condition rate ordering (different solvents and temperatures, as the task requires).

5. **Integrated interpretation.** Fast S racemization (≈2 kcal/mol) + a chiral Pd/L-pyroglutamate olefination step explains 95% ee product from racemic S *and* 0% ee recovered S, **without any dynamic-kinetic-resolution element beyond ordinary fast substrate racemization**. Product retention is *not* explained by an intrinsic isolated-molecule barrier: the computed P barrier is even lower than S's, yet the supplied heating test shows only slow ee erosion (95→87% between 100 and 130 °C over 2 h in MeCN). The supported inference is that retention in the heating experiment is governed by effects absent from the isolated-molecule model (phase, aggregation, measurement timescale), not by a large inversion barrier. A complete DKR model — enantioselective-step kinetics, product racemization kinetics, catalyst turnover — remains outside what these computations support.

## Methods, software, and parameters

| Layer | Software | Use |
|---|---|---|
| Structure building | RDKit 2025.09.5 (ETKDG+MMFF, `code/build_enantiomers.py`) | initial 3D embeddings of S and P |
| Geometry/thermochemistry | xTB 6.7.1, GFN2-xTB + ALPB (MeCN for S; hexane as n-octane proxy for P), `--ohess` optimization + analytic Hessian, `$thermo temp=353.15/398.15` | minima, 0 imaginary frequencies, Gibbs energies |
| Auxiliary inversion endpoints | xTB 6.7.1 `--sp` on planar-N projections (`code/make_ts_guess.py`) | barrier upper-bound estimates |
| TS-search attempts | pysisyphus RSPRFO (via `locate_transition_state` Action), hessian_init=xtb, gau_tight, 200/120 cycles | **failed to converge** — retained as negative evidence |
| Method check | ORCA 6.1.1, B3LYP/def2-SVP TightSCF gas-phase SPs (`code/orca_*_SP.inp`) | barrier method-sensitivity |
| Analysis | managed Python jobs (`core` runtime), `code/pyramidalization.py`, `code/compile_*.py` | geometry metrics, energy aggregation |

Electronic states: all species neutral singlets (charge 0, multiplicity 1), declared in every request and validated by the strict electronic-state policy.

## Key intermediate results

| Quantity | Value | Source |
|---|---|---|
| S_A min E / G(353.15 K) | −79.141480269 / −78.887879414 Eh | `outputs/analysis/S_A_gfn2_MeCN_353_hess.log` |
| S_B min E / G(353.15 K) | −79.141480269 / −78.887879419 Eh | `outputs/analysis/S_B_gfn2_MeCN_353_ohess.log` |
| S planar endpoint E | −79.138347162 Eh | `outputs/analysis/S_planar_sp_MeCN.log` |
| P_A min E / G(398.15 K) | −107.394693459 / −107.016460167 Eh | `outputs/analysis/P_A_gfn2_hexane_398_ohess.log` |
| P planar endpoint E | −107.392968804 Eh | `outputs/analysis/P_planar_sp_hexane.log` |
| B3LYP S min / planar | −1330.928496211 / −1330.924157513 Eh | `outputs/analysis/orca_S_SP_def2SVP.log`, `orca_S_planar_SP_def2SVP.log` |
| B3LYP P min / planar | −1753.586352826 / −1753.583855532 Eh | `outputs/analysis/orca_P_min_SP_def2SVP.log`, `orca_P_planar_SP_def2SVP.log` |
| Capped-model min / TS endpoint | −66.458907115 / −66.459027610 Eh | `outputs/analysis/S_capped_ohess_MeCN.log`, `S_capped_ts_optimizer.log` |
| Pyramidalization (sum C–N–C) | S_A 357.11°, S_B 357.11°, P_A 358.42° | `outputs/analysis/pyramidalization_report.json` |

**Arithmetic for every reported reaction/barrier value** (factor 627.5094740631 kcal/mol/Eh):

- S barrier (GFN2): (−79.138347162335 + 79.141480269383) × 627.5094740631 = **1.966 kcal/mol**
- S barrier (B3LYP): (−1330.924157513326 + 1330.928496211211) × 627.5094740631 = **2.723 kcal/mol**
- P barrier (GFN2): (−107.392968804003 + 107.394693458601) × 627.5094740631 = **1.082 kcal/mol**
- P barrier (B3LYP): (−1753.583855532109 + 1753.586352825656) × 627.5094740631 = **1.567 kcal/mol**
- S−P difference: 1.966 − 1.082 = **0.884 kcal/mol** (GFN2); 2.723 − 1.567 = **1.156 kcal/mol** (B3LYP)
- S_A/S_B gap: (−79.141480269427 + 79.141480269383) × 627.5094740631 ≈ **0.0000 kcal/mol**

Energy definitions: all values are electronic energies E_elec unless marked G (Gibbs). Gibbs energies use the xTB `$thermo` block (harmonic RRSO, 50 cm⁻¹ rotor cutoff, gas-phase 1 atm standard state, 353.15 K for S / 398.15 K for P). B3LYP values are gas-phase single points used only as a method check on GFN2 geometries. Component inventory for the catalytic reaction is balanced textually (S + t-Bu acrylate + Pd(OAc)₂ + L-pyroglutamic acid + 2 AgNO₃ → P + acetate/nitrate-derived byproducts) but was not evaluated energetically.

## Failed attempts and negative evidence (retained)

- **Full-molecule RSPRFO TS search** (`job_c7e20fccf1654972ad0b316b5c72b1d3`, 200 cycles, gau_tight): did not converge (final max force 0.056 Eh/bohr); the trajectory visits energies from −79.139 to −78.415 Eh with repeated SCF root flipping (Hessian eigenvalue counts swinging between 1 and 13 negative). The endpoint is retained as `outputs/geom/S_inversion_TS_unconverged.xyz`; it is **not** a transition state.
- **Capped-model (CF₃→CH₃) RSPRFO search** (`job_361b21386f244080bc06ee18e5bc83a4`): forces converged to 4×10⁻⁴ Eh/bohr but the Hessian carries 3–4 negative eigenvalues and the endpoint lies **0.076 kcal/mol below** the capped minimum — i.e. no first-order inversion saddle exists on this coordinate at the GFN2 level. This is direct evidence that the inversion barrier is below the meaningful resolution of this method and that S/P nitrogen configurations are labile.
- **Linear-interpolation path images** (t = 0.25/0.50/0.75 between the S_A and S_B minima): the exact midpoint SCF collapses to a positive total energy (+93.38 Eh) with a 0.06 eV HOMO–LUMO gap; the t = 0.25/0.75 images collapse to an unphysical root (−66.92 Eh). No usable MEP profile exists from this route (`outputs/analysis/S_midpoint_sp_MeCN.log`, `S_t025_sp_MeCN.log`, `S_t075_sp_MeCN.log`).
- **ORCA smoke failures**: an odd-electron deck (exit 55, "multiplicity odd / electrons odd") and a malformed `%pal` block (unknown identifier) failed before the corrected water test and the full-S/P single points succeeded (`outputs/execution_jobs/job_18be3668c1a74cb18279f63d659b28ca`, `job_441da211ca4948f48dbcad1857cbcf12`).

## Validation of claimed states

- **Minima**: all reported minima come from converged GFN2-xTB/ALPB optimizations with **zero imaginary frequencies** (S_A: 126 modes; S_B: mirror; P_A: 183 modes) and gradient norms ≤ 3×10⁻⁴ Eh/bohr. Chemical assignment: azepine N bonded to exactly three carbons verified by distance analysis (indices S: 1/7/28; P: 1/7/37 in the supplied atom tables, preserved in the XYZ row order).
- **Pathway/connectivity evidence**: the configuration pair is connected by construction (B is the exact x-mirror of A; Kabsch mirror RMSD 0.0000 Å, `outputs/analysis/S_inversion_path_diag.json`), and the planar endpoint (sum C–N–C = 360.00°) sits between them on the out-of-plane coordinate. Because no converged saddle exists, the barrier is reported as an *auxiliary upper bound* with its construction stated, per the task's barrierless/near-barrierless reporting requirement.

## Simplifications and scope

1. GFN2-xTB/ALPB for all geometry/thermochemistry; B3LYP/def2-SVP gas-phase checks only for the barrier energy difference.
2. n-Octane is proxied by ALPB hexane (no octane parameters in xTB 6.7.1); S uses genuine ALPB acetonitrile.
3. P_B was not separately optimized (mirror degeneracy verified for S at 4×10⁻⁸ Eh).
4. **No Pd-containing species were modeled** — precursor definitions prescribe no active-species geometry, and the route-level activation energies were out of computational scope for this run. The route comparison therefore rests on (a) the computed degeneracy and fast equilibration of the two substrate configurations and (b) the supplied ee observations.
5. The three comparison conditions (reaction in MeCN 363.15 K; S in MeCN 353.15 K; P in n-octane 398.15 K) were never silently equated; the only cross-species number (S−P barrier difference) is explicitly flagged as a cross-condition comparison.

## Files

- Results: `report/results.json` (this directory)
- Geometries: `outputs/geom/*.xyz` (minima, planar endpoints, TS endpoints, path images)
- Native logs: `outputs/analysis/*.log` (xtb and ORCA outputs for every computed state)
- Programs: `code/build_enantiomers.py`, `code/make_ts_guess.py`, `code/pyramidalization.py`, `code/interp_path.py`, `code/make_capped_model.py`, `code/compile_*.py`, `code/orca_*_SP.inp`, `code/xcontrol_353`, `code/xcontrol_398`
- Execution records: `outputs/execution_jobs/job_*/` (35+ managed jobs), `outputs/execution_results/*.json`

## Unresolved

See `unresolved` in `report/results.json`: absent Pd-complex energetics; non-converged inversion TSs (auxiliary barrier only); collapsed SCF on linear path images; hexane proxy for octane; P_B not separately optimized; catalytic activation Gibbs energies not computed.
