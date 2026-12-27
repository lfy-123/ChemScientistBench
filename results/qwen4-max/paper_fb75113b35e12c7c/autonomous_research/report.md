# Thiolate addition to cyclic-enone [3]dendralenes (PI1 / PI2): site selectivity, cyclization accessibility, and second addition

**System.** PI1 (cyclopentenone-bearing) and PI2 (cyclohexenone-bearing) electron-deficient [3]dendralenes react with methanethiolate (MeS⁻) in chloroform at 298.15 K, 1 M standard state. We determine favored addition sites, protonated-product connectivities, simple-vs-cyclic outcomes, second-addition competitiveness, and robustness.

**Method stack.** 3D conformers from the supplied 2D SDF graphs (atom maps and 2Z/4E alkene stereo retained) via RDKit ETKDG → ORCA 6.1.1 r2SCAN-3c/CPCM(chloroform) geometry optimization and frequencies → GoodVibes 4.3.0 quasi-RRHO (Grimme entropy, Head-Gordon enthalpy, 100 cm⁻¹ cutoffs, global inertia, 298.15 K, 1 mol/L, scale 1.0, imaginary modes retained). Sensitivity: wB97X-D3/def2-TZVP/SMD(chloroform) single points on r2SCAN-3c geometries with identical qRRHO corrections. Conversion 1 Eₕ = 627.509474 kcal/mol; RT = 0.5925 kcal/mol. Charges/spins declared explicitly: MeS⁻ and all enolate/adduct anions charge −1, multiplicity 1; neutrals charge 0, multiplicity 1. All reactions are balanced with explicit MeSH/MeS⁻ proton/thiol reservoirs.

All computed tables: `research/gv_thermo_table.json` (29 species), `research/reaction_dG_summary.json` (primary + sensitivity ΔG), `research/ts_gibbs_table.json` (validated TS barriers), `research/sp_wb97xd3_smd_table.json`, `research/kinetics_summary.md`. Equilibrium analysis: `outputs/execution_jobs/job_1549b97b078c4b50b1fc04b77876d588/outputs/thermo_equilibrium.json`; sensitivity: `outputs/execution_jobs/job_e7a9a9e22ceb40a3831525fb1c271be6/outputs/sensitivity_analysis.json`.

---

## 1. PI1 preferred / unresolved monoaddition site and product

**Initial S-addition (R1: PI1 + MeS⁻ → enolate).** The bp (C20) enolate is the most stable anion; alpha (C3) and delta (C4) are less favorable:

| Reaction | Equation | ΔG (kcal/mol) |
|---|---|---|
| R1_PI1_bp_C20 | PI1 + MeS⁻ → PI1_an_bp_C20 | **−3.93** |
| R1_PI1_alpha_C3 | PI1 + MeS⁻ → PI1_an_alpha_C3 | −2.07 |
| R1_PI1_bp_O25 | PI1 + MeS⁻ → PI1_an_bp_O25 | −1.74 |
| R1_PI1_delta_C4 | PI1 + MeS⁻ → PI1_an_delta_C4 | +1.67 |

Arithmetic example: ΔG = [G(PI1_an_bp_C20) − G(PI1) − G(MeS⁻)] × 627.509474 = (−1317.7263224 − (−879.5708741) − (−438.1491869)) × 627.509474 = −0.0062613 × 627.509474 = **−3.93 kcal/mol**.

**Protonation (R2: enolate + MeSH → product + MeS⁻)** and **net simple addition (R3: PI1 + MeSH → product)**:

| Product | R2 ΔG | R3 net ΔG | Neutral rank (rel. delta) |
|---|---|---|---|
| prod_delta | −3.84 | **−2.18** | 0.00 |
| prod_alpha | +1.54 | −0.54 | 1.64 (0.65 sens.) |
| prod_bp | +5.31 | +1.39 | 3.56 |

**Assignment.** The favored *isolated simple* monoaddition product is **delta (C4)** (most exergonic net addition, most stable neutral). The **alpha (C3)** product is **near-degenerate** (only 0.65 kcal/mol above delta under wB97X-D3/SMD), so the alpha/delta assignment is **unresolved** at this theory level. The bp (C20) site gives the most stable *anion* but its protonated simple product is endergonic; bp is best regarded as a reactive enolate intermediate (the gateway to cyclization), not the favored isolated simple product. All simple additions are near-barrierless (§2), so the thermodynamic ranking is not overridden by a kinetic trap at the addition step.

## 2. PI1 simple addition vs cyclization: accessibility AND structure

**Simple addition is near-barrierless.** Relaxed constrained ScanTS profiles along the S–C forming bond (3.0→1.7 Å) lie entirely below the separated PI1 + MeS⁻ asymptote, with only shallow submerged bumps (e.g. PI1 delta profile varies by 1.6 kcal/mol; PI1 alpha descends to a constrained min at 1.9 Å, −10.6 kcal, then rises). No interior maximum above the asymptote → barrierless approach.

**Cyclization has high barriers or no accessible route.** From the bp-adduct enolate (the C20-bonded anion), ring closure was probed along the forming C–C/O–C bond:

| Closure | Forming bond | ΔG‡ from bp adduct | Overall from PI1+MeS⁻ | Evidence |
|---|---|---|---|---|
| O_alpha | O14–C1 1.830 Å | **+28.53** | +24.6 | true TS, imag −500.42, proj 0.957, connectivity confirmed |
| C_alpha | C9–C1 2.016 Å | **+36.37** | +32.4 | true TS, imag −407.05, proj 0.443, connectivity confirmed |
| O_gamma | O14–C3 | no accessible interior barrier | — | monotonic rise; constrained min 1.5 Å (+13.8, strained non-bonded) |
| C_gamma | C9–C3 | no accessible interior barrier | — | monotonic rise to +25.1 at 1.8 Å |

Overall barrier arithmetic: ΔG‡(overall) = R1(bp) + ΔG‡(closure) = −3.93 + 28.53 = **+24.6 kcal/mol** (O_alpha).

**Connectivity (IRC substitute).** Imaginary-mode ±0.35 Å displacement + unconstrained optimization confirms each alpha-closure TS links the **C20-bonded bp adduct** (reactant side) to the **closed-ring anion** (product side). For PI1 C_alpha: plus probe → bp adduct (C9–C1 2.506, E −1317.96366 ≈ PI1_an_bp_C20 −1317.96368); minus probe → C_alpha-closed ring (C9–C1 1.551, E −1317.92957, +21.4 kcal vs bp). The anionic closed rings are **endergonic** vs the bp adduct; the favorable *neutral* cyclic-product thermochemistry requires protonation.

**Outcome.** PI1 favors **simple addition** under kinetic control. Although the O_gamma cyclic product is the most stable PI1 cyclic isomer (net +2.78 kcal/mol), it is **not** reached via a low-barrier route. A stable endpoint ≠ an accessible route: the accessibility conclusion rests on TS barriers + connectivity, not endpoint stability.

## 3. Second MeSH addition to PI1 monoadduct: incremental ΔG and competitiveness

| Reaction | Equation | ΔG (kcal/mol) | Sensitivity |
|---|---|---|---|
| R6_bis_delta_alpha | PI1_prod_delta + MeSH → PI1_bis_delta_alpha | **−4.88** | −5.92 |
| R6_bis_delta_bp | PI1_prod_delta + MeSH → PI1_bis_delta_bp | −0.64 | −1.22 |
| R3_PI1_delta (first) | PI1 + MeSH → PI1_prod_delta | −2.18 | −3.88 |

**Incremental free energy** of the second addition = −4.88 kcal/mol, which is **2.70 kcal/mol MORE exergonic** than the first addition (−4.88 − (−2.18) = −2.70). The bis_delta_alpha adduct is therefore **thermodynamically competitive and favored**. This is a *thermodynamic* statement; it does **not** establish the rate or observed fraction of bis-adduct (no measured distribution supplied; the second-addition TS was not located).

## 4. PI2 relative stability: simple vs cyclic, competing cyclic connectivities

**Net simple addition (R3):** delta −1.29 (only exergonic simple), alpha +3.72, bp +6.42.

**Net cyclization (R4) and neutral isomer ranking:**

| Isomer | R4 net ΔG | Rel. to O_gamma (primary / sens.) |
|---|---|---|
| **cyc_bp_O_gamma** | **−5.16** | 0.00 / 0.00 |
| prod_delta | −1.29 | 3.87 / 2.39 |
| prod_alpha | +3.72 | 8.88 / 8.08 |
| cyc_bp_C_alpha | +6.24 | 11.40 / 9.34 |
| cyc_bp_O_alpha | +9.50 | 14.66 / 11.99 |
| cyc_bp_C_gamma | +19.47 | 24.63 / 21.10 |

**The thermodynamic sink is the six-membered O_gamma cyclic connectivity** (−5.16 kcal/mol), more stable than the best simple product (delta, 3.87 kcal/mol above). Among cyclic connectivities: O_gamma < C_alpha < O_alpha < C_gamma. Ranking robust under wB97X-D3/SMD.

## 5. PI2 accessible connectivities; contrast with PI1

**Accessible = simple addition adducts.** PI2 S-addition profiles are near-barrierless; the delta addition has a true TS with ΔG‡ **+3.09 kcal/mol** at 1 M (ΔE‡ −6.95 submerged; imag −131.97, S35–C14 2.261 Å, proj 0.898; SP ΔE‡ +0.16). Connectivity probes confirm the TS links a loose approach complex (S–C 2.752) to the delta adduct (S–C 1.879). The bp_f2 scan refined a loose submerged approach saddle (S35–C7 2.74, imag −57.29, E −6.75 vs asymptote).

**Cyclic products are NOT kinetically accessible via low-barrier routes:**
- O_alpha closure: real but high barrier ΔG‡ **+21.39** from bp adduct (+18.9 overall); imag −466.65, O15–C1 1.901, proj 0.902; connectivity confirmed.
- C_alpha closure: TS not converged (5 OptTS attempts v20–v24 drifted to H-rotation saddles, including fixed-trust-radius + per-cycle Hessian recalculation). Hessian mode analysis at the scan-max geometry shows the lowest modes are conformational H-rotations and the only strong C9–C1 closure-character mode (proj 0.42) is a high-eigenvalue stretch (+0.111), so the constrained scan max is not a true full-space closure saddle at this conformation. Scan interior max ~**+37 kcal** electronic bound (consistent with PI1 C_alpha analog 36.37).
- O_gamma / C_gamma closures: monotonic rising profiles, **no accessible interior barrier** from sampled bp-adduct conformers (PI2 O_gamma still +89 kcal above bp anion at O–C 1.1 Å).

**Contrast PI1 vs PI2.** Both substrates favor kinetically accessible **simple addition** over cyclization. The difference is thermodynamic: PI2 has a *deeper* cyclic sink (O_gamma −5.16, the global minimum) that remains **kinetically unreachable**, whereas PI1 cyclic products are themselves endergonic (best +2.78). Thus for PI2 the most stable product is not the one formed; for PI1 the favored simple product (delta) is also among the most stable. The accessibility conclusion rests on competing formation-route evidence (TS barriers + connectivity), not endpoint stability alone.

## 6. Robustness: quantitative sensitivity

wB97X-D3/def2-TZVP/SMD(chloroform) single points on r2SCAN-3c geometries + identical qRRHO:

| Quantity | Primary | Sensitivity | Shift |
|---|---|---|---|
| PI1 alpha–delta neutral gap | 1.64 | 0.65 | −0.99 (near-degenerate) |
| PI2 delta above O_gamma | 3.87 | 2.39 | −1.48 |
| R6 bis_delta_alpha | −4.88 | −5.92 | −1.04 |
| TScyc_PI1_O_alpha ΔE‡ | 28.85 | 32.42 | +3.57 |
| TScyc_PI2_O_alpha ΔE‡ | 21.48 | 26.14 | +4.66 |
| TScyc_PI1_C_alpha ΔE‡ | 38.06 | 41.91 | +3.85 |
| TSadd_PI2_delta ΔE‡ | −6.95 | +0.16 | +7.11 (both near-barrierless) |

**All key rankings preserved**; closure barriers shift by only +3.6 to +4.7 kcal/mol but remain high; addition barriers remain near-zero/submerged. Conclusions robust within ~1–5 kcal/mol.

---

## Action sequence / software / parameters

1. **Conformers** (RDKit ETKDG → ORCA r2SCAN-3c/CPCM Opt): 29 species; `research/gv_thermo_table.json`.
2. **Frequencies + thermochemistry** (ORCA OptFreq → GoodVibes qRRHO): GV jobs per species in `research/gv_thermo_table.json`; equilibrium `job_1549b97b078c4b50b1fc04b77876d588`.
3. **Addition TS searches** (ORCA ScanTS FullScan S–C 3.0→1.7; OptTS+Freq TS_Mode): v8 PI2 delta TS `job_c406bac17f9a49a782396942bd451cf0`; v20 scans (master map `research/stageE_jobs.json`).
4. **Cyclization TS searches** (ScanTS C–C/O–C from bp adduct; OptTS variants v13–v23): PI1 O_alpha `job_0ee879683d784d96b17da076fc397389`, PI2 O_alpha `job_8cd16ccd7610496c91596ba2a348551d`, PI1 C_alpha `job_940797c9338c488697a247553c6dfdf7`.
5. **ScanTS thermochemistry splice** (`code/splice_gv_ts_log.py`): ScanTS writes final .hess but no final stdout freq block → native PrintThermoChem reprint + managed splice → GoodVibes. OptTS jobs print final freq block → direct GoodVibes.
6. **Connectivity probes** (`code/ts_displacement_probes.py` + unconstrained Opt): imag-mode ±0.35 Å displacement; `research/stageE_jobs.json` connectivity section.
7. **Sensitivity** (wB97X-D3/def2-TZVP/SMD SP): `job_e7a9a9e22ceb40a3831525fb1c271be6`; TS SP batches in `research/sp_wb97xd3_smd_table.json`.

## Limitations

- No measured product distribution; all selectivity statements are computed predictions, not observed fractions.
- Scan profiles are electronic energies along one coordinate, not exact multidimensional Gibbs barriers; exit-55 endpoint-maximum results bound accessibility from sampled conformers only.
- PI2 C_alpha TS not converged (5 attempts v20–v24); barrier is a ~+37 kcal scan bound supported by the PI1 analog.
- Gamma-closure inaccessibility is a constrained-scan result from sampled bp-adduct conformers.
- Connectivity via imag-mode displacement (IRC substitute), not full IRC.
- Sensitivity via single points (not full re-optimization); qRRHO + implicit solvation introduce ~1–2 kcal/mol absolute uncertainty.
- Second-addition kinetic accessibility (TS) not quantified; only thermodynamic competitiveness established.

## Output paths

- Primary result: `report/results.json` (schema research-submission/v1-20261014).
- This report: `report/report.md`.
- Research tables: `research/gv_thermo_table.json`, `research/reaction_dG_summary.json`, `research/ts_gibbs_table.json`, `research/sp_wb97xd3_smd_table.json`, `research/kinetics_summary.md`, `research/stageE_jobs.json`.
- Native evidence retained at original paths under `outputs/execution_jobs/` (full artifact index in `report/results.json` reproducibility.artifact_index).