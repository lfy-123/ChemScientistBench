# case_11 — Ligand effects in Mn-catalysed transfer hydrogenation of acetophenone (NN control vs Me/tBu NNS)

All values are Gibbs energies in kcal/mol at 298.15 K: r2SCAN-3c / CPCM(2-propanol), ORCA 6.1.1, quasi-RRHO entropies (Grimme, w0 = 100 cm⁻¹). Raw metrics use a 1 atm ideal-gas standard state. Metrics ending in `_corr` use 1 M solutes and neat 2-propanol (13.08 M). For a step that consumes one iPrOH and loses one species, the correction is −RT ln 24.47 − RT ln 13.08 = −3.42 kcal/mol. Full data: `report/results.json` (56 states, 80 metrics, 5 claims, 177 evidence records).

## 1. Direct answer

- **Mechanism and active states.** In every case, catalysis runs through a neutral amido complex [Mn(L)(CO)3] and the hydride [MnH(HL)(CO)3]. Hydride and proton transfer together, outer-sphere, through Mn–H/N–H cooperation. The active NNS species keep three CO ligands with the thioether dangling or weakly bound (κ²-NNS/CO3). The S-bound κ³/CO2 transition states, after balancing CO, lie +14.7 (Me) and +11.6 (tBu) kcal/mol higher for isopropanol oxidation, and +10.6 (tBu, face A) higher for reduction.
- **Formation and stabilisation.** All precursors are activated exergonically by tBuO⁻:
  - NN control, from its neutral bromide: −22.3
  - Me: −16.7
  - tBu: −17.7

  The NN control has to lose inner-sphere Br⁻ (+18.2). Its five-coordinate cation has no S donor to stabilise it (−40.5 from that cation onward), whereas the NNS cations are thioether-stabilised. The S arm is hemilabile in the amido complex (κ²−κ³: Me +0.65, tBu −0.24). Alcohol binding (amido + iPrOH → N–H alkoxide), corrected: NN −2.2, Me −0.6, tBu +2.0. The tBu arm destabilises the alkoxide.
- **Resting states (corrected):**
  - NN: N–H alkoxide
  - Me: κ³ amido, essentially degenerate with the alkoxide
  - tBu: κ² amido + iPrOH
- **Harder half-reaction.** Isopropanol oxidation is harder for all three catalysts, by 0.8–1.0 kcal/mol (reduction minus oxidation, faster face: NN −0.80, Me −0.82, tBu −1.04).
- **Effective cycle demand:**
  - NN: 8.96
  - Me: 8.68
  - tBu: 9.96

  NNS − NN: Me −0.28, tBu +1.00.
- **Link to the supplied observations.** All three catalysts are readily accessible and active, consistent with the supplied observation PI5 that all of them catalyse the reaction. The tBu catalyst is predicted slower than the NN control, consistent with the NN control's slightly better performance. Me and NN are equal within the method's accuracy: the computed 0.28 kcal/mol difference is too small to resolve, so the calculation does not reproduce a Me < NN ordering. The NNS penalty is mainly thermodynamic, through resting-state and alcohol-binding stabilisation, not intrinsic: barriers measured from the alkoxide are NN 8.96, Me 8.66, tBu 7.94.
- **Stereochemistry** (κ²/CO3 hydride, modelled configuration). Face B, which gives R-1-phenylethanol, is favoured:

  | Catalyst | ΔΔG‡(B−A), kcal/mol | ee | k(B)/k(A) |
  |---|---|---|---|
  | NN | −1.68 | 89% R | 17 |
  | Me | −3.27 | 99% R | 249 |
  | tBu | −1.01 | 69% R | 5.5 |

  The mirror-image catalyst configuration favours S by the same amounts. The ligands are achiral and no enrichment is supplied (PI1), so the catalyst is a racemic ensemble and the predicted macroscopic ee is ≈ 0 for all three.

## 2. Methods and sequence

1. **Initial structures.** Built from the supplied SMILES and coordination constraints (`code/build_complexes.py`, `code/build_smallmol.py`), then pre-optimised with GFN2-xTB.
2. **Minima.** Optimised with ORCA r2SCAN-3c CPCM(2-propanol) (opt1/opt2), followed by frequencies (freq1). Candidate species:
   - precursors and cations
   - κ²/κ³ amido complexes, and κ³ dicarbonyl (A2mer) amido complexes
   - N–H alkoxides (κ²/CO3 and κ³/CO2)
   - hydrides (κ²/CO3 and κ³/CO2 fac-S)
   - small molecules
3. **Transition states.**
   - GFN2-xTB relaxed concerted scans (`code/xscan_peaks.py`, `outputs/xscan2.tgz`).
   - ORCA OptTS with a hybrid Hessian (ts4/ts6/ts7, `code/make_ts6.py`).
   - Standalone frequency checks (ts5, `code/orca/ts5/*`).

   Two searches converged fully. The other ten validated TSs reached the iteration limit while still on the saddle: max gradient 4×10⁻⁴–2×10⁻³, energy drift < 0.1 kcal/mol over the last 20 cycles. Each of the 12 validated TSs has exactly one imaginary mode, the concerted C···H(Mn)/O···H(N) transfer.
4. **Harvest.** `code/harvest_orca.py`, `code/harvest_minima_extra.py` and `code/harvest_ts.py` collect the data. Br⁻ is an atom, so its G − E (−10.16 kcal/mol) was computed analytically: translational 5/2 RT and Sackur–Tetrode entropy.
5. **Metrics.** `code/assemble.py` runs as a managed analysis job (`assemble metrics v8`, job_52a1f77c2972410ca13a8f65812b41c5). Its output is `outputs/final/metrics.json`. Report assembly: `code/build_report.py`, `code/write_results.py`.

All species are closed-shell singlets. Charges match the ORCA inputs, which the build checks: cations +1, alkoxide/bromide anions −1, everything else 0.

## 3. Key intermediate results

**Validated transition states** (G with qRRHO, in Eh; ν‡ in cm⁻¹):

| TS | ν‡ | G |
|---|---|---|
| NN acetone (HNN_0_Ac) | −750.6 | −2123.221725 |
| NN face A / face B | −656.8 / −711.1 | −2314.869875 / −2314.872561 |
| Me κ² acetone | −734.7 | −2560.664668 |
| Me κ² face A / face B | −772.9 / −716.2 | −2752.310318 / −2752.315533 |
| tBu κ² acetone | −892.9 | −2678.487500 |
| tBu κ² face A / face B | −866.7 / −850.6 | −2870.137106 / −2870.138710 |
| Me κ³ acetone | −653.1 | −2447.332796 |
| tBu κ³ acetone | −666.3 | −2565.160513 |
| tBu κ³ face A | −529.7 | −2756.811690 |

**Barriers** (kcal/mol):

| Quantity | NN | Me | tBu |
|---|---|---|---|
| ΔG‡ oxidation from N–H alkoxide | 8.96 | 8.66 | 7.94 |
| ΔG‡ oxidation, eff., from κ² amido + iPrOH (1 atm) | 10.16 | 11.44 | 13.38 |
| ΔG‡ reduction from hydride + PhCOMe, face A (S) | 9.74 | 10.78 | 11.99 |
| ΔG‡ reduction from hydride + PhCOMe, face B (R) | 8.06 | 7.51 | 10.98 |
| ΔG‡ oxidation, corrected resting state | 8.96 | 8.68 | 9.96 |
| ΔG‡ reduction (face B), corrected resting state | 8.16 | 7.86 | 8.92 |
| ΔΔG‡ red − ox (corr) | −0.80 | −0.82 | −1.04 |
| ΔG half-reactions: ox (alkoxide → hydride + acetone) / red (hydride + PhCOMe → amido + PhCH(OH)Me) | +0.10 / −0.77 | +0.34 / −2.58 | −4.08 / −0.82 |

Overall reaction, iPrOH + PhCOMe → acetone + PhCH(OH)Me: ΔG = +0.53.

## 4. Stoichiometry and arithmetic (examples)

- ΔG‡ox(NN) = [G(TS_Ac,NN) − G(alkoxide,NN)] × 627.5095 = (−2123.221725 + 2123.236005) × 627.5095 = **8.96**
- ΔG(global) = G(acetone) + G(PhCH(OH)Me) − G(iPrOH) − G(PhCOMe) = (−193.062194 − 385.885394 + 194.236689 + 384.711750) × 627.5095 = **+0.53**
- ΔΔG‡face(NN) = G(TS B) − G(TS A) = (−2314.872561 + 2314.869875) × 627.5095 = **−1.68**. ee = tanh(ΔΔG‡/2RT) × 100 = **−88.9%**, where the negative sign means R excess.
- κ³ vs κ² (Me, acetone) = G(TS κ³/CO2) + G(CO) − G(TS κ²/CO3) = (−2447.332796 − 113.308530 + 2560.664668) × 627.5095 = **+14.65**
- Corrected effective barrier, Me oxidation = 11.44 (1 atm, from κ² amido + iPrOH) − 3.42 (standard state and neat iPrOH) − (−0.65, κ³ amido resting state) = **8.68**

## 5. Output files

- Metrics and notes: `outputs/final/metrics.json`
- Parsed thermochemistry: `outputs/final/parsed.json`, `outputs/assembly_in/{minimas,tss,small}.json`
- Final geometries: `outputs/geom/final/*.xyz` (56 states). Validated TS geometries are also in `outputs/ts/ts_final/`.
- Native ORCA/xTB inputs and outputs: `code/orca/*/<name>/input.inp`, `outputs/execution_jobs/<job>/stdout.log`. Each state's file is listed in `results.json` → `evidence`.

## 6. Limitations and unresolved

- **Missing κ³/CO2 reduction TSs.** Me face A and tBu face B were not located. Me face B was still unconverged when this report was written. As a result, no κ³ face selectivity is reported, and the κ³ reduction route is assessed only for tBu face A, where it lies 10.6 kcal/mol higher.
- **Inner-sphere β-H elimination** was not completed and is not compared.
- **Approximations not addressed:**
  - single conformers, no IRC
  - one functional
  - implicit solvent, with free tBuO⁻/Br⁻ (no K⁺ ion pairing)

  Face selectivities of 1–3 kcal/mol and activity differences below ~1 kcal/mol are therefore semi-quantitative.
- **Stale metrics.** The 1 atm `dDeltaGdd_reduction_minus_oxidation_*` metrics use the slower face A and are superseded by the `_corr` metrics.
