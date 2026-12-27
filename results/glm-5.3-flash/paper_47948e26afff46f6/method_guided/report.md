# Case 13 — Local N/O bond-formation competition in the quinoxalin-2(1H)-one + methyl 2-diazo-2-phenylacetate blue-light system

## Direct answer

**The N-connected candidate (P_N connectivity, N1–C bond between the quinoxalinone lactam N and the aryl-ester carbon) is favored by the local bond-formation competition.** On the common neutral triplet radical-pair precursor defined below:

- ΔG‡_N (G_TS,N − G_precursor) = **+6.19 kcal/mol**
- ΔG‡_O (G_TS,O − G_precursor) = **+30.64 kcal/mol**
- **ΔΔG‡ = ΔG‡_O − ΔG‡_N = +24.45 kcal/mol** (declared subtraction order; positive = N-favored)

Relaxed-scan electronic profiles on the same triplet surface agree: the N-channel path peaks at +18.0 kcal/mol (at d(N1–C) = 2.0 Å) and falls to +0.1 kcal/mol by 1.5 Å, while the O-channel path peaks at +30.1 kcal/mol (at d(O–C) = 1.8 Å) and is still +16.2 kcal/mol at 1.4 Å. The closed-shell N-connected product minimum is also 9.64 kcal/mol lower in Gibbs energy than the O-connected product minimum (−51.77 vs −42.13 kcal/mol relative to the precursor; qualitative support only, see scope).

This is a **local, conditional prediction**: it does not by itself establish whole-reaction selectivity, populations or yield, and no experimental outcome was supplied or inferred.

## Common local precursor (model assumption, declared)

Following the authorized route plan, the local precursor is the **neutral triplet radical pair** produced conceptually by (i) loss of N₂ from methyl 2-diazo-2-phenylacetate and (ii) transfer of the quinoxalinone N1–H hydrogen to the diazo-derived carbon:

- **Fragment 1**: quinoxalin-2(1H)-one minus N1–H → radical localized at the lactam N1 (JSON atom id **A:11**).
- **Fragment 2**: Ph–Ċ(H)–C(=O)OMe → carbon radical at the ester α-carbon (JSON atom id **B:5**), carrying the transferred H. The diazo N atoms (B:6, B:7) are removed.
- Composition: 36 atoms (C17H14N2O3 skeleton without the new bond), **charge 0, multiplicity 3**.

Upstream photogeneration is **not** computed; the radical pair is the explicitly declared starting point of the local comparison. Atom mapping (JSON ids ↔ combined-xyz indices) is retained in `outputs/geom/pair_mapping.json`; key indices: N1 = 10, carbonyl O (A:1) = 0, radical C (B:5) = 20.

## Computational protocol

All quantum chemistry was run through managed ORCA 6.1.1 native jobs (`submit_native_job` / `wait_execution_jobs`); structure generation and all numerical analysis ran as managed analysis programs (`submit_analysis_program`, runtime `core`).

| Stage | Calculation | Key settings |
|---|---|---|
| Model building | RDKit ETKDG, 160 initial frames (4 CH conformers × 19 approach directions × 2 distances) | `code/build_radical_pair.py` → `outputs/geom/radical_pair_initial_frames.xyz` |
| Precursor optimization | UB3LYP-D3BJ/def2-SVP Opt, triplet, gas | frame 0; E = −990.137093711278 Eh; ⟨S²⟩ = 2.057 (ideal 2.000) |
| Channel scans | Relaxed N1–C scan 2.8→1.5 Å (LooseOpt) and O–C scan 2.8→1.4 Å, triplet | `outputs/geom/N_scan_profile.allxyz`, `outputs/geom/O_scan_profile.allxyz` |
| TS search | B3LYP-D3BJ/def2-SVP **OptTS + Freq** from each scan maximum, triplet | TS_N (d = 1.465 Å), TS_O (d = 1.782 Å) |
| Products | Singlet Opt of both connectivities from collapsed TS geometries | P_N (N1–C = 1.460 Å), P_O (O–C = 1.427 Å) |
| Thermochemistry | Matched-level **Freq** (B3LYP-D3BJ/def2-SVP, gas, 298.15 K, 1 atm) at all five geometries | all zero imaginary modes except the two TSs (exactly one each) |

**Thermochemical convention** (route plan §6): G = E_refined(Opt) + [G_freq(298.15 K) − E_freq], same geometry and level for both terms, ZPE counted once inside the correction. ΔG‡ values are Gibbs energies; the scan maxima quoted alongside are electronic energies on the same reference. Gas-phase standard state (1 atm ideal gas, ORCA default); no SMD solvation correction was applied at the Freq level (declared simplification).

## Results

### 1. Precursor and channel energetics (common reference: optimized triplet radical pair, G = 0)

| State | Mult | E (Eh) | Gcorr (Eh) | G_rel (kcal/mol) | Imag modes |
|---|---|---|---|---|---|
| Precursor (radical pair) | 3 | −990.137094 | +0.226857 | 0.0 | 0 (lowest real 7.1 cm⁻¹) |
| TS_N | 3 | −990.132583 | +0.232201 | **+6.19** | 1 (−40.0 cm⁻¹) |
| TS_O | 3 | −990.088981 | +0.227565 | **+30.64** | 1 (−778.4 cm⁻¹) |
| P_N (singlet) | 1 | −990.229767 | +0.237025 | −51.77 | 0 |
| P_O (singlet) | 1 | −990.212777 | +0.235399 | −42.13 | 0 |

Scan electronic profiles (relative to precursor electronic energy): N-channel +1.4 → +18.0 (d = 2.0 Å) → +0.1 kcal/mol (1.5 Å); O-channel +2.3 → +30.1 (1.8 Å) → +16.2 kcal/mol (1.4 Å).

### 2. Validation evidence

- **Minima**: precursor, P_N, P_O have **zero** imaginary frequencies at matched level/geometry; lowest real frequencies 7.1, 27.9, 20.0 cm⁻¹.
- **TSs**: exactly one imaginary mode each. Mode analysis from the `.hess` files (`outputs/geom/ts_mode_analysis.json`): the TS_N mode (−40.0 cm⁻¹) has its largest amplitudes on the ester fragment and **N1 (index 10, 2.5× the mean amplitude)** — the forming N1–C coordinate; the TS_O mode (−778.4 cm⁻¹) is dominated by **quinoxalinone-ring atoms** (indices 6, 10, 9, 14, 21) — the reorganization toward the O-alkylated enol connectivity.
- **Connectivity**: optimized P_N has N1–C = 1.460 Å matching the supplied P_N graph (bond A:11–B:5); optimized P_O has O–C = 1.427 Å with the enol-ether C2=C–O motif matching the supplied P_O graph (bond A:1–B:5).
- **Spin state**: precursor ⟨S²⟩ = 2.057; Loewdin spin populations: C radical (B:5) 0.877, N1 0.314, carbonyl O 0.466, pyrazine N4 −0.098, sum = 2.0 (`outputs/geom/precursor_spin.json`).

### 3. Electronic origin of the preference

The carbon radical carries most of the spin (0.88). Coupling it to the lactam N1 is possible at an **early** contact — the N-channel saddle sits at 1.47 Å with an almost-flat, nearly barrierless-once-formed profile (imaginary mode only −40 cm⁻¹). Reaching the carbonyl oxygen instead forces a **late, highly reorganizing** approach: the O-channel saddle keeps a long forming bond (1.78 Å) and its −778 cm⁻¹ mode shows the whole quinoxalinone ring shifting toward the O-alkylated (enol) tautomer connectivity. This reorganization, not an attractive contact alone, is what raises the O-channel barrier by ~24 kcal/mol. The spin/contact analysis is interpretive support; the decisive evidence is the barrier comparison itself.

## Failed attempts and methodological deviations (retained)

- **Tight-convergence N-scan** (`job_b5cdbd13a3b9403fa32a5c94593c0b3f`): step 1 (d = 2.8 Å) did not converge within 200 geometry cycles (energy still descending, −0.276 Eh over 200 cycles; flat floppy-pair surface) and the job error-terminated in ORCA PROPERTIES (SHARKINP read failure after MaxIter). **Replaced** by a LooseOpt rerun that converged all 14 steps normally. Evidence retained in `outputs/geom/nscan_step1_profile.json` and the job directory.
- **RDKit model construction**: five earlier script versions (`build_radpair_v1`–`v5` job directories) failed on RDKit kekulization of the N-deprotonated aromatic and on valence handling of the radical carbon; the retained final version builds the QK radical from the embedded closed-shell geometry by H-atom deletion.
- **TS_N surface flatness**: the −40 cm⁻¹ imaginary frequency indicates a shallow saddle; its exact position is method-sensitive (declared), but the 24 kcal/mol gap to the O channel is not.

## What the local comparison establishes — and what it does not

**Established** (computed, on the declared common precursor and a consistent triplet reference): N–C bond formation has a much lower Gibbs barrier than O–C bond formation; the N-connected product is the lower-energy closed-shell minimum.

**Not established / outside computed scope**: photogeneration efficiency of the radical pair; H-transfer and N₂-extrusion energetics; the complete singlet–triplet spin-conversion network and crossing rates (the triplet→singlet product comparison is qualitative support only); precursor conformer populations (160 frames built, one representative fully optimized); diffusion vs cage recombination; and whole-reaction selectivity, populations or yield. No experimental product identity was supplied, and none is claimed.

**Sensitivity/limitations**: all values are B3LYP-D3BJ/def2-SVP gas-phase (no SMD-DCM single points, no larger-basis refinement within budget); the qualitative prediction rests on a ~24 kcal/mol gap, which is robust to these simplifications, but absolute barriers could shift by several kcal/mol in DCM.

## File index

- Final metrics: `outputs/geom/local_metrics.json`
- Geometries: `outputs/geom/radical_pair_optimized_frame0.xyz`, `TS_N.xyz`, `TS_O.xyz`, `P_N_opt.xyz`, `P_O_opt.xyz`
- Scan trajectories: `outputs/geom/N_scan_profile.allxyz`, `outputs/geom/O_scan_profile.allxyz`
- Input decks: `outputs/geom/orca_rp_opt_frame0.inp`, `outputs/geom/decks*/`, `outputs/geom/ts_decks/`, `outputs/geom/product_decks/`, `outputs/geom/freq_decks/`
- Analyses: `outputs/geom/ts_mode_analysis.json`, `outputs/geom/precursor_spin.json`, `outputs/geom/pair_mapping.json`, `outputs/geom/build_summary.json`, `outputs/geom/nscan_step1_profile.json`
- Native job logs: `outputs/execution_jobs/job_e4e6c27c8a37413da4a6e6434e3c332b/` (precursor Opt), `job_4a1c9611355841caae3f483cad339830/` (N scan), `job_3e53f924c617466d8a6fe4f0925f637e/` (O scan), `job_33c338012beb43d991b9ee5c3f5cabb6/` (TS_N), `job_b2aaca0865d442b2b51a27d1db995cd0/` (TS_O), `job_75a5db04385e4cca8fd854d53fdf6a69/` & `job_5a1fed3aba354c918f970eca89e37927/` (products), `job_5ca3a490e2a34b50b4c01c53c4626fcc/`, `job_30a644a988ad48d1a14bf9509722c0d7/`, `job_f6b362e397da43c295420c5e7e0c8852/`, `job_83e19e7fe17a40bc971798cc81691405/`, `job_e3d5aa9e4cb14d0f86dd271583d8ea4e/` (matched Freq)
- Analysis programs: `code/build_radical_pair.py`, `code/make_orca_input.py`, `code/make_orca_decks.py`, `code/make_loose_scans.py`, `code/make_ts_decks.py`, `code/make_product_decks.py`, `code/make_freq_decks.py`, `code/assemble_metrics.py`, `code/analyze_ts_modes.py`, `code/analyze_spin.py`, `code/analyze_nscan.py`

### Reaction-energy arithmetic (as required)

ΔG‡_N = G(TS_N) − G(precursor) = (−990.132583 + 0.232201) − (−990.137094 + 0.226857) = −989.900382 − (−989.910243) = +0.009863 Eh = **+6.19 kcal/mol**
ΔG‡_O = G(TS_O) − G(precursor) = (−990.088981 + 0.227565) − (−989.910243) = +0.048820 Eh = **+30.64 kcal/mol**
ΔΔG‡ = ΔG‡_O − ΔG‡_N = 30.635 − 6.189 = **+24.45 kcal/mol** (N-favored)
G(P_N) − G(P_O) = −51.773 − (−42.132) = **−9.64 kcal/mol** (P_N lower)
