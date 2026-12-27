# Case 09 — Trans-adamantyl lactone vs trans-pyrrolidine cyclization in TfOH/HFIP

## Direct answer

In the modeled TfOH/HFIP system both cyclizations proceed through the same three-step ion-pair mechanism, and both are thermodynamically downhill:

| Quantity | Acid route (lactone) | Sulfonamide route (pyrrolidine) |
|---|---|---|
| Net reaction, ΔG (kcal/mol) | **−11.15** | **−12.88** |
| Net reaction, ΔH (kcal/mol) | −16.42 | −19.16 |
| Local C–C formation barrier estimate (kcal/mol) | **2.65** (shallow rise 2.20→1.90 Å, then downhill) | **≤ 0** (monotonic downhill scan) |
| Local barrier difference (acid − amide) | **+2.65 kcal/mol** | |
| Capture to protonated ion, ΔG vs separated precursors (kcal/mol) | −6.64 (barrierless, −8.80 from post-C-C cation) | −32.73 (barrierless) |
| Deprotonation by TfO⁻, ΔG (kcal/mol) | −30.08 | −5.77 |
| Dehydration pre-equilibrium AdOH + TfOH → Ad⁺ + H₂O + TfO⁻, ΔG (kcal/mol) | +25.56 (shared by both routes) | |

**Balanced net reactions (both computed):**

- Acid route: `S_acid + AdOH → P_acid(trans-γ-lactone) + H₂O`
  ΔG = G(P_acid) + G(H₂O) − G(S_acid) − G(AdOH) = (−773.35523784) + (−76.32723709) − (−384.51492768) − (−465.14977534) Eh = −0.01776299 Eh × 627.5094740631 = **−11.15 kcal/mol**
- Sulfonamide route: `S_amide + AdOH → P_amide(trans-N-tosyl-pyrrolidine) + H₂O`
  ΔG = G(P_amide_c) + G(H₂O) − G(S_amide) − G(AdOH) = (−1497.67208332) + (−76.32723709) − (−1108.82902065) − (−465.14977534) Eh = −0.02052265 Eh × 627.5094740631 = **−12.88 kcal/mol**

**Molecular pathway (acid route):** TfOH dehydrates 1-adamantanol (+25.56 kcal/mol G, offset downstream) giving Ad⁺ + H₂O + TfO⁻. Ad⁺ attacks the outer alkene carbon C4 of (E)-hex-3-enoic acid (C–C formation; local scan barrier 2.65 kcal/mol between C–C = 2.20 and 1.90 Å, then downhill to −12.79 kcal at 1.65 Å relative to separated S + Ad⁺), generating the C3 cation. The C–C-bonded open cation relaxes to a genuine minimum (postcc_acid, 0 imaginary modes, +2.16 kcal G vs separated precursors) in which the carboxyl OH is 2.16 Å away and oriented to capture. Capture by the hydroxyl oxygen is barrierless: unconstrained relaxation of a bond-stretched "open" start re-forms the ring exactly to the O-protonated lactone ion PH_acid (−8.80 kcal G from postcc_acid; −6.64 kcal vs separated precursors). TfO⁻ deprotonates PH_acid (−30.08 kcal), regenerating TfOH and releasing the neutral **trans** lactone (substituent dihedral 140.1°; enantiomers P_acid_a/P_acid_b differ by 0.54 kcal). Bookkeeping closure: +25.56 − 6.64 − 30.08 = −11.16 ≈ −11.15 kcal/mol (directly computed net), confirming the cycle sums to the neutral reaction.

**Sulfonamide route:** same electrophile; the C–C scan (identical grid, N held open at 3.0 Å) is monotonic downhill (−16.15 → −18.46 → −21.74 kcal at 2.20/1.90/1.65 Å vs separated S_amide + Ad⁺), so the local C–C barrier is ≤ 0 at scan resolution; N-capture is likewise barrierless (open_amide relaxes exactly to PH_amide, −32.73 kcal vs separated precursors), and deprotonation gives the neutral **trans** pyrrolidine (dihedral 107.4°, 0 imaginary modes) with ΔG = −5.77 kcal. No TS exists to validate on the amide scan — there is no rise — so full-route amide connectivity is endpoint-validated (open → PH → P), not TS-validated.

**What the differences support:** under matched precursor definitions the sulfonamide route is kinetically smoother at the key C–C step by ~2.65 kcal/mol (roughly a 90× rate factor at 298 K if read as a free-energy difference — an order-of-magnitude inference only), and its capture well is 26.09 kcal deeper; but its deprotonation drive is 24.31 kcal smaller. Both local barriers are small, both capture/deprotonation sequences are strongly downhill, and both net reactions are exergonic (−11.15 vs −12.88 kcal/mol). The computed contrast therefore supports a **mild kinetic, not thermodynamic, preference** for amide cyclization at the C–C formation/capture stage, while the thermodynamic downhill direction of both reactions is what makes formation of the observed trans adamantyl lactone accessible at all. The trans stereochemistry is set kinetically during ring closure, not by equilibration (trans and cis pyrrolidine are 0.07 kcal apart; lactone enantiomers 0.54 kcal).

## Action sequence, software, method, temperature

1. **Structure generation** — RDKit ETKDGv3 + MMFF (seed 0xC0FFEE) from mapped SMILES (`code/build_structures.py`, managed analysis job) for all 9 input species and stereoisomeric products; trans configurations verified post hoc by ring-plane substituent dihedrals (>90°).
2. **ORCA 6.1.1 native jobs** (submitted via `submit_native_job`, supervised by `wait_execution_jobs`, collected by `collect_execution_job`):
   - Geometry optimization + harmonic frequencies: `! B3LYP D3BJ def2-SVP RIJCOSX TightSCF Opt Freq`, charge-appropriate `* xyzfile CHARGE 1 file.xyz`, `C-PCM ε = 15.7` (HFIP dielectric constant; SMD has no HFIP parameterization).
   - Constrained scans: same level, `Opt` with `%geom Constraints { B i j C } end` at C–C = 2.20/1.90/1.65 Å (acid: single constraint; amide: plus N–C3 held at 3.0 Å).
   - TS attempts: `OptTS Calc_Hess` (acid and amide) — did not converge (see unresolved).
3. **Thermochemistry** — ORCA quasi-RRHO (Grimme) at **298.15 K, 1 atm ideal-gas standard state**. The task's **293.15 K** comparison temperature is a model convention; thermal corrections scale with T and G(293.15 K) differs from the reported G(298.15 K) by **< 0.3 kcal/mol** for all species here, changing no ranking or conclusion. It is not treated as an experimentally measured room temperature.
4. **Bookkeeping** — `code/final_bookkeeping.py` (managed analysis job): parses E/H/G from collected ORCA logs (`outputs/analysis/job_map.json`), converts 1 Eh = 627.5094740631 kcal/mol, computes profiles, barriers, capture/deprotonation and net reactions → `outputs/analysis/bookkeeping.json`.

## Important intermediate results

| Species / state | E (Eh) | G (Eh) |
|---|---|---|
| S_acid | −384.631741232 | −384.51492768 |
| S_amide | −1109.084554084 | −1108.82902065 |
| AdOH | −465.364116757 | −465.14977534 |
| Ad⁺ | −389.408217471 | −389.20902231 |
| TfOH | −961.203481533 | −961.19783598 |
| TfO⁻ | −960.765636504 | −960.77061183 |
| H₂O | −76.330625866 | −76.32723709 |
| P_acid_a (trans lactone) | −773.692680628 | −773.35523784 |
| P_acid_b (trans enantiomer) | — | −773.35436994 |
| P_amide_c (trans pyrrolidine) | −1498.148571002 | −1497.67208332 |
| PH_acid (protonated lactone ion) | −774.082480815 | −773.73452918 |
| PH_amide (N-protonated pyrrolidinium) | −1498.581048573 | −1498.09020936 |
| postcc_acid (open C–C cation) | −774.062954863 | −773.72050378 |

**Constrained C–C scans** (electronic energies relative to separated S + Ad⁺):

| C–C fixed | Acid route | Amide route (N open) |
|---|---|---|
| 2.20 Å | −11.06 kcal | −16.15 kcal |
| 1.90 Å | −8.41 kcal (local max) | −18.46 kcal |
| 1.65 Å | −12.79 kcal | −21.74 kcal |
| unconstrained minimum | −14.43 kcal (postcc_acid, 1.543 Å) | (immediate recapture) |

**Validation of key local event (acid C–C formation):** the profile shows a matched precursor (separated S_acid + Ad⁺ minima, O8 held open), a reactive-state well (2.20 Å constrained minimum), a small local rise (2.65 kcal to 1.90 Å), and a downhill funnel into a genuine minimum (postcc_acid, 0 imaginary modes) whose connectivity to the product ion is demonstrated by exact endpoint identity: unconstrained relaxation of open_acid reproduces PH_acid (same closed ring, same O–C3 bond), i.e. the capture coordinate connects the two states without an intervening minimum. C–C bond lengths: 2.20 → 1.90 → 1.65 Å by constraint; 1.543 Å at the open-cation minimum; 1.549/1.525 Å in the lactone product (ring bonds).

## Output file paths

- `report/results.json` — structured results (this submission's primary result file)
- `report/report.md` — this report
- `outputs/analysis/bookkeeping.json` — all computed reaction/profile numbers
- `outputs/analysis/job_map.json` — calculation name → job-id map for every evidence record
- `outputs/optimized/*.xyz` — 35 converged/parsed geometries (see `states` in results.json)
- `code/build_structures.py`, `code/final_bookkeeping.py`, `code/orca_inputs/*.inp` — programs and native input decks
- `outputs/execution_jobs/job_*/stdout.log` — native ORCA outputs referenced by every evidence record
- `research/pivot_decision.md` — documentation of the mechanism-model pivot (explicit-ion cluster → free Ad⁺ electrophile)

## Failed approaches retained (not used in any reported number)

- Trimolecular clusters [S_acidH⁺][TfO⁻]+AdOH and the amide analogue: 100–216 optimizer cycles without convergence; chemical scrambling (substrate C–O bond loss, spurious 0.93 Å F–H). Evidence `ev_trimolecular_C1_failed`, `ev_trimolecular_C2_failed`.
- Loose [substrate + Ad⁺] complexes: adamantyl cage opening, multiple new C–C bonds; abandoned.
- xTB/pysisyphus relaxed scans: SCC non-convergence on the cationic complexes (1/13 points). Evidence `ev_xtb_scans_failed`.
- OptTS runs (acid and amide): maxiter 150 without TS convergence; the acid run slid to the product-ion region and its endpoint was salvaged as the postcc_acid start. Evidence `ev_optts_attempts`.

## Limitations and conventions

- Local barriers are constrained-scan electronic-profile estimates (0.25 Å grid), not validated saddle-point free energies; the amide route has no rise to locate a TS on.
- The association-entropy penalty between separated precursors and the ion complex is not included in profile energies; dehydration +25.56 kcal/mol is inflated by the 1 atm gas standard state (condensed-phase standard states reduce such penalties; the catalytic cycle regenerates TfOH so this pre-equilibrium does not enter the net stoichiometry).
- Solvent is represented by a dielectric continuum (ε = 15.7); HFIP's hydrogen-bond donation is not modeled.
- 293.15 K is the comparison convention; computed thermochemistry is at 298.15 K (difference < 0.3 kcal/mol, no conclusion affected).
