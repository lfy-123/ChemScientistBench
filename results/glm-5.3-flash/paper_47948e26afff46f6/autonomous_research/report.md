# Case 13 — Local N/O bond-formation competition for quinoxalin-2(1H)-one + methyl 2-diazo-2-phenylacetate

## Direct answer

**The N-connected product P_N is favored.** From a common local precursor (neutral singlet carbene Ph–C(CO₂Me): + neutral lactam quinoxalin-2(1H)-one A), both C–N and C–O bond formation are **barrierless** on the ground-state singlet surface (relaxed-scan profiles are strictly monotonic with no interior saddle), so the local competition is decided by thermodynamic driving force:

- **E(P_N) − E(P_O) = −8.19 kcal/mol** (electronic, P_N subtraction first)
- **G(P_N) − G(P_O) = −7.30 kcal/mol** at 298.15 K / 1 atm (P_N subtraction first)
- Carbene insertion is more exergonic to P_N: E(P_N) − E(C) − E(A) = **−84.25 kcal/mol** vs E(P_O) − E(C) − E(A) = **−80.78 kcal/mol**

**Predicted favored site: quinoxalinone N1 (P_N, C–N bond formation), by ≈ 7.3 kcal/mol in Gibbs free energy (≈ 8.2 kcal/mol electronic).**

## Action sequence, software, methods, conditions

| Step | Software (layer) | Method | Result |
|---|---|---|---|
| 1. 3D structure generation | RDKit ETKDGv3 (programmable analysis layer, runtime `core`) | from supplied SMILES, explicit H | 6 species: A (lactam, lactim), B (diazo), C (singlet carbene), P_N, P_O |
| 2. Geometry optimizations | ORCA 6.1.1 (native layer) | B3LYP D4 / def2-SVP, TightSCF, TightOpt, gas phase | 6 optima converged |
| 3. Harmonic frequencies + quasi-RRHO thermochemistry | ORCA 6.1.1 | B3LYP D4 / def2-SVP, 298.15 K, 1 atm | 7 freq jobs, **0 imaginary modes** each |
| 4. N2 reference | ORCA 6.1.1 | opt+freq, same method | E = −109.387716 Eh, G = −109.400487 Eh |
| 5. Pathway search | xTB/pysisyphus NEB → ORCA OptTS | NEB + OptTS from midpoint | **both failed** (diagnosed; retained as negative evidence) |
| 6. Relaxed scans of forming bonds | ORCA 6.1.1 | B3LYP D4 / def2-SVP, `%geom Scan B 4 11 = …` | **both channels barrierless** (monotonic) |
| 7. Assembly | Python (programmable layer) | log parsing + arithmetic | `outputs/final_results.json` |

Key parameters: `%maxcore 1800` × `%pal nprocs 8` (≤ 16000 MiB per job), SCF maxiter 250, geometry maxiter 200. All jobs charge 0, multiplicity 1 (closed-shell singlets), gas phase.

## Electronic states and precursor definition

- **A** used in the **lactam tautomer** (N1–H, C2=O). Tautomer check: E(lactim) − E(lactam) = **+4.72 kcal/mol** (Gibbs +4.68), so lactam is the reference protonation pattern. Proton positions: no proton transfer is assumed in the precursor; the competing bonds are C(carbene)–N1 (P_N) and C(carbene)–O2, the C2-attached oxygen (P_O).
- **Active species common to both channels**: neutral **singlet carbene C** = Ph–C(CO₂Me):, the formal diazo-photolysis product of B, plus N₂. Ground-state thermodynamics B → C + N₂: ΔE = **+37.75 kcal/mol**, ΔG = **+23.42 kcal/mol** — endergonic but accessible photochemically (a 467 nm photon carries ≈ 61 kcal/mol), and identical for both channels, so the N/O comparison starts from a chemically justified common precursor.
- All species closed-shell singlets; triplet surfaces and excited states excluded (see Scope).

## Key intermediate results (raw values, Eh; 1 Eh = 627.509474 kcal/mol)

| Species | E_elec | G(298 K) |
|---|---|---|
| A lactam | −492.6023445751 | −492.50568958 |
| A lactim | −492.594821550597 | −492.49822548 |
| B diazo | −606.938817435852 | −606.81805716 |
| C singlet carbene | −497.49093822634 | −497.38024196 |
| P_N | −990.227538743299 | −989.99056032 |
| P_O | −990.214487816227 | −989.97892954 |
| N₂ | −109.387716423402 | −109.40048730 |

### Arithmetic for the reported reaction values

- E(P_N) − E(P_O) = −990.227538743299 − (−990.214487816227) = −0.01305093 Eh × 627.509474 = **−8.19 kcal/mol**; Gibbs analogue −0.01163078 Eh = **−7.30 kcal/mol**.
- E(lactim) − E(lactam) = −492.594821550597 − (−492.6023445751) = +0.00752302 Eh = **+4.72 kcal/mol**.
- E(C) + E(N₂) − E(B) = −497.49093822634 − 109.387716423402 + 606.938817435852 = +0.06016279 Eh = **+37.75 kcal/mol**; Gibbs: −497.38024196 − 109.40048730 + 606.81805716 = +0.03732990 Eh = **+23.42 kcal/mol**.
- E(P_N) − E(C) − E(A lactam) = −990.227538743299 + 497.49093822634 + 492.6023445751 = −0.13425994 Eh = **−84.25 kcal/mol**; for P_O: −0.12120531 Eh = **−80.78 kcal/mol**.

### Barrier analysis (relaxed scans)

Forming-bond distance scanned with all other coordinates optimized (`Scan B 4 11`, zero-based ORCA atom indices — verified against scan-frame bond distances; an earlier v1 run scanning the wrong C–C pair was discarded):

- **P_N, C(carbene)–N1**: 1.55 → 2.80 Å, 12 points. Relative profile (kcal/mol, rel. to product): 0.0, 6.9, 13.8, 21.4, 28.0, 33.9, 39.0, 43.4, 46.6, 47.2, 48.0, 48.7 — **strictly monotonic, no interior maximum ⇒ barrierless**.
- **P_O, C(carbene)–O2**: 1.50 → 2.80 Å, 9 valid points of 12 (ORCA terminated with a SHARK tmp-file error after point 10). Relative profile: 0.0, 6.0, 13.5, 20.8, 27.5, 33.5, 38.6, 42.8, 46.3 — **strictly monotonic ⇒ barrierless**.

Because both channels descend from the same separated C + A precursor without a barrier, selectivity in this local model is set by the thermodynamic driving force, which favors **P_N** by 7.3–8.2 kcal/mol (≫ kT ≈ 0.6 kcal/mol at 298 K).

## Failed attempts retained (provenance)

- 3 pilot ORCA inputs failed on syntax/atom-count issues (hyphenated `B3LYP-D4` keyword; missing N–H hydrogen giving 75 electrons) — fixed before production runs.
- 8 xTB/pysisyphus NEB jobs failed: image SCF non-convergence, endpoint atom-order mismatch (fixed by reordering), missing geodesic_interpolate (switched to IDPP), and finally an xTB electron-count anomaly (combined reactant read as 110 instead of 154 electrons) that made all xTB energetics unreliable — xTB pathway abandoned.
- ORCA OptTS from the NEB midpoint (`ts_P_N.inp`, job `job_3a7cd325d7244c2cb76905c9af772c31`) ran 250 cycles without converging; the energy slid toward a product-like minimum (−989.53 Eh). No discrete TS was located for either channel; barrierlessness rests on the monotonic relaxed scans.

## Output files

- Final deliverables: `report/results.json` (this case's structured results), `report/report.md`
- Assembled energies/comparisons: `outputs/final_results.json`
- Optimized geometries: `outputs/geom/A_lactam_opt.xyz`, `A_lactim_opt.xyz`, `B_diazo_opt.xyz`, `C_carbene_opt.xyz`, `P_N_opt.xyz`, `P_O_opt.xyz` (+ initial builds, scan starts, NEB remnants); N2 at `outputs/execution_jobs/job_353a900c5c3a4311bf72ea0b9eea7e15/N2_freq.xyz`
- ORCA inputs: `code/*.inp` (opt, freq, scans, TS); scan stdout logs: `outputs/scan_logs/log_scan_P_{N,O}_v2.log`
- Native job records (inputs, stdout, hess/engrad): `outputs/execution_jobs/job_<id>/` — job IDs for every evidence item are listed in `report/results.json`

## Scope and limitations

**What the local comparison establishes:** from the common neutral singlet lactam A + singlet carbene C precursor, both bond-formations are barrierless and P_N (C–N) is thermodynamically favored over P_O (C–O) by ≈ 7.3 kcal/mol ΔG (8.2 kcal/mol ΔE); the local model therefore predicts N1-selectivity.

**What it does not establish:** the comparison is conditional on the precursor/state assumptions (neutral singlet carbene, lactam tautomer, gas phase) and on one-dimensional relaxed scans (a saddle displaced off the scan coordinate cannot be excluded; no discrete TS was found). It does not cover upstream photochemistry of B (excited states, spin networks, triplet carbene), solvent effects of DCM, conformer/stereochemistry sampling at the aryl-ester carbon, or whole-reaction selectivity and yield; the experimental product identity was not supplied and is not inferred. The N/O gap is computed at a single level (B3LYP-D4/def2-SVP) without basis/functional sensitivity checks; given its magnitude the sign is expected robust, but the value carries typical DFT error bars.
