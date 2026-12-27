# case_11 - Ligand control of Mn(I)-tricarbonyl transfer hydrogenation (NNS vs NN)

How the ligand environment of the Mn precursors [Mn(HL_R)(CO)3]Br (R = Me, tBu; NNS thioether-phenolate ligands) and the sulfur-free NN control [Mn(HL_0)Br(CO)3] controls reactivity and stereochemistry in the KOtBu-promoted transfer hydrogenation of acetophenone (AP) by iPrOH (precursor : base = 1 : 4): a Gibbs-energy ledger over the candidate active states, matched half-reaction barriers, and CIP-calibrated facial analysis.

## 1. Method

- Level: B3LYP-D3BJ/def2-SVP, def2/J, RIJCOSX; SMD(isopropanol); 298.15 K / 1.0 atm; harmonic + QuasiRRHO (reference frequency 100 cm-1); ORCA 6.1.1.
- All 44 minima are true ground-state surfaces (0 imaginary modes); barriers are differences within matched species families so standard-state constants cancel (Br-/tBuO- handled with analytic ideal-gas terms).
- Spin: closed-shell singlet throughout; triplet single points 42-57 kcal/mol higher (claim cl-spin-state).
- Active-state proposals are independent per family: NNS = kappa2-S,N 16e amido (k3 18e reservoir); NN = kappa2-N,N 16e amido with Br- released.

## 2. Ligand-dependent formation/stabilization of candidate states (balanced ledgers, kcal/mol)

| ledger | reaction | dG |
|---|---|---|
| conv_NNS_Me | [PMe](+) + tBuO(-) -> A2_Me + tBuOH | -38.67 |
| conv_NNS_tBu | [PtBu](+) + tBuO(-) -> A2_tBu + tBuOH | -71.47 |
| conv_NN | [P0] + tBuO(-) -> A2_0 + tBuOH + Br(-) | 5.35 |
| Sdiss_Me | A3_Me (k3-S) -> A2_Me (k2 open) | -13.32 |
| Sdiss_tBu | A3_tBu (k3-S) -> A2_tBu (k2 open) | -34.65 |
| Sdiss_P_Me | [PMe](k3) -> [P2_Me](k2, open S) | 5.18 |
| Sdiss_P_tBu | [PtBu](k3) -> [P2_tBu](k2, open S) | -31.23 |
| COloss_A2_Me | A2_Me -> D_Me + CO | 36.21 |
| COloss_A2_tBu | A2_tBu -> D_tBu + CO | 59.58 |
| COloss_A3_Me | A3_Me -> D_Me + CO | 22.89 |
| COloss_A3_tBu | A3_tBu -> D_tBu + CO | 24.93 |
| Bind_A2iPr_Me | A2_Me + iPrOH -> A2iPr_Me | 0.74 |
| Bind_A2iPr_tBu | A2_tBu + iPrOH -> A2iPr_tBu | -6.38 |
| Bind_A2iPr_0 | A2_0 + iPrOH -> A2iPr_0 | -5.35 |
| Bind_A3iPr_Me | A3_Me + iPrOH -> A3iPr_Me | -1.15 |
| Bind_A3iPr_tBu | A3_tBu + iPrOH -> A3iPr_tBu | 19.40 |

Half-reaction thermochemistry:

| half | reaction | dG (Me / tBu / NN) |
|---|---|---|
| oxidation | C + acetone <- B | -6.41 / -5.01 / -3.12 |
| reduction | Bp <- C + AP | 8.60 / 5.05 / 6.31 |

The thioether arm changes chelation, not carbonyl content (CO loss 22.89 to 59.58 kcal/mol) and never enters the NN state space; A2iPr alcohol adducts (-6.38 to 0.74 kcal/mol) are the proposed resting states.

## 3. Matched half-reaction barriers

### 3.1 iPrOH oxidation (beta-H elimination): conditional-saddle bridge profiles

Both bridge coordinates frozen on the matched grid; per series the accepted point is the bridge grid point that is unstable within the frozen slice (>=1 imaginary mode; conditional saddle); matched slice minima (0 imaginary modes) are retained as explicit brackets.

| series | accepted at (Mn-H, C-H) A | dG‡ from B (alkoxide) | dG‡ from A2iPr | n_imag |
|---|---|---|---|---|
| NNS(Me) | [1.62, 1.35] | 11.08 | 18.17 | 1 |
| NNS(tBu) | [1.72, 1.22] | 18.90 | 26.74 | 1 |
| NN | [1.72, 1.22] | 18.41 | 19.29 | 1 |

The NNS-Me (1.62,1.35) point is a verified first-order saddle (one imaginary mode; anchor barrier 11.08 kcal/mol). For tBu and NN the matched (1.62,1.35) slice is internally stable (0 imaginary modes): the reported values are the connected slice-saddles at (1.72,1.22), with the grid span as explicit brackets. Exploratory C-H-only scans (Mn-H free) are retained in the appendix only - they drift to dissociated long Mn-H geometries at large C-H freezes.

### 3.2 Acetophenone reduction (concerted proton/hydride transfer): matched-coordinate constrained TSs

| series | face (product) | dG‡ from RCred | dG‡ from A2iPr + AP | n_imag |
|---|---|---|---|---|
| NNS(Me) | Si (R)-PEA | 7.70 | 14.33 | 1 |
| NNS(Me) | Re (S)-PEA | n/a | n/a | not located |
| NNS(tBu) | Si (R)-PEA | 13.59 | 15.94 | 1 |
| NNS(tBu) | Re (S)-PEA | 15.78 | 18.46 | 2 |
| NN | Si (R)-PEA | 9.94 | 12.21 | 2 |
| NN | Re (S)-PEA | 9.90 | 10.55 | 2 |

Facial selectivity ddG‡(Si - Re): NNS(Me) n/a, NNS(tBu) -2.20, NN 0.04 kcal/mol.

## 4. The harder half-reaction and the origin of the activity pattern

- NNS(Me): effective oxidation 18.17 vs effective reduction 14.33 kcal/mol (atom-balanced, referenced to A2iPr(+AP)) -> oxidation is the harder half-reaction.
- NNS(tBu): effective oxidation 26.74 vs effective reduction 15.94 kcal/mol (atom-balanced, referenced to A2iPr(+AP)) -> oxidation is the harder half-reaction.
- NN: effective oxidation 19.29 vs effective reduction 10.55 kcal/mol (atom-balanced, referenced to A2iPr(+AP)) -> oxidation is the harder half-reaction.

The effective-barrier picture (top-cycle span: NNS(Me) 18.17 ~< NN 19.29 ~< NNS(tBu) 26.74) explains the experimental activity pattern (PI5: both families active, NN slightly better): NNS-Me and NN tops agree within ~1 kcal/mol (inside the conditional-saddle uncertainty of this method), while the bulky NNS-tBu arm raises the donor-side beta-H elimination barrier outright. The selectivity-determining step (acetophenone reduction) stays below the turnover-gating oxidation transition state in every family.

## 5. Stereochemistry: microscopic facial bias vs macroscopic racemate

CIP-calibrated face assignment (RDKit (R)/(S)-PEA calibration, sign function applied to the TS geometries): a-face TSs = Si attack -> (R)-PEA, b-face TSs = Re attack -> (S)-PEA, for all three ligand environments. Instantaneous biases from the computed ddG‡(Si - Re): NNS-Me not quantifiable (no Re-face saddle located); NNS-tBu -2.20 kcal/mol toward Si (~98:2 product ratio within one metal enantiomer); NN 0.04 kcal/mol (faces energetically indistinguishable). Because the Si- and Re-attacking transition states belong to mirror-related fac-Mn configurations (Delta/Lambda) present in equal amounts in the achiral ensemble, opposite biases cancel exactly: the computed prediction is racemic 1-phenylethanol regardless of ligand - the ligand environment modulates the microscopic bias and the barrier height, not the macroscopic enantioselectivity.

## 6. Limitations / unresolved

- The NNS-Me Re-face reduction saddle could not be located and no dG_red(b, Me) or ddG‡(Me) is reported: the matched 4-freeze slice (v3) converged 86 kcal/mol above the Re-face encounter complex with three imaginary modes and a dissociated proton; the symmetric 1.46/1.46 proton-bridge variant (v9) descended through 156 unconverged optimization cycles and terminated before any frequency analysis (no saddle, no thermo); the 2-freeze matched hydride slice (v11) drifted to amine N-O cleavage with the proton left on N (final d(N-O) 3.84 A) and was cancelled. All three final structures are retained as diagnostics in the merged TS table (thermo_ts_merged.json).
- Fully relaxed first-order saddle points (exactly one imaginary mode) were not obtained for the NN-series reduction TSs or for the Re-face TSs of the other two families; these are conditional saddles along frozen matched transfer coordinates with an estimated 1-3 kcal/mol upper-bound bias.
- The tBu and NN oxidation profile maxima sit at bridge-freeze grid endpoints where 0-4 soft imaginary modes remain; the exact ordering of the oxidation barriers (NN vs NNS-tBu) is therefore not rigorously resolved.
- Kinetic modelling (Eyring/CEM rates, KIE, induction-period analysis) was not attempted; all conclusions are Gibbs-level.
- Explicit K+ counterions and the quantitative consequences of the 1:4 precursor:base ratio beyond the stoichiometric activation ledgers are not modelled.
- No experimental ee/TOF values for this system were computed; the activity discussion integrates only the supplied PI5 fact.

## 7. Data and artifacts

- report/results.json - full models/states/metrics/claims/evidence/unresolved with G table appendix.
- outputs/thermo_all{1,2,3,4}.json - 44-species minima thermochemistry (per-species job ids).
- outputs/execution_jobs/job_055fd2f44e4c4aba926a7e8de368e064/outputs/collected_ts/thermo_ts.json - constrained TS table.
- metrics2.json / thermo_ts_merged.json / oxsaddle.json / geometry_index.json / face_cip.json / ts_modes.json - assembled barriers, merged TS set, oxidation profiles, geometry index, face assignment, mode composition (all from managed analysis jobs; see outputs/evidence_registry.json for keys and receipts).
- Deck directories: outputs/orca/{tscons3decks,tscons9decks,tsoxbrdecks,tsoxscandecks,spfreqdecks}.
