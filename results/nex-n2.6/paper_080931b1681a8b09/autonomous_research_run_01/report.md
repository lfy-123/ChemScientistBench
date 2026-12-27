# Case 08 — Ni(OTf)₂/(S,S)-tert-butyl-PyBOX-catalyzed cycloaddition of benzothiazole with a phenyl/acylimidazole bicyclo[1.1.0]butane

## 1. Question and approach

The supplied reaction combines **benzothiazole (A)** with the acylimidazole-substituted **bicyclo[1.1.0]butane (B)** under Ni(OTf)₂/(S,S)-tert-butyl-PyBOX catalysis in CHCl₃ at 25 °C, giving the formal [2+2] cycloadduct (1-methyl-1H-imidazol-2-yl)(1-phenyl-1,2-dihydro-1,3-methanobenzo[d]pyrrolo[2,1-b]thiazol-3(3aH)-yl)methanone in 75 % NMR yield and **92.5:7.5 er** (facts PI1–PI4). The task is to (i) explain the binding and bond-reorganization chemistry, (ii) predict the absolute R/S configuration at the saturated CH of the product (benzothiazole C2 = product atom_id 27), and (iii) rationalize the selectivity physically and compare it with the supplied er.

All models were built from the supplied molecular graphs (no coordinates were supplied). The workflow was: fragment generation and verification → catalyst/substrate complex screening at GFN2-xTB → constrained relaxed scans along each bond-making/breaking event → Hessian validation of every stationary point → r²SCAN-3c single points for the final energy ladder. An earlier generation of complex builds was found to contain a broken bicyclobutane fragment (central bond 2.7–6.8 Å); every structure reported here was re-built from verified-intact fragments and re-checked (BCB central bond 1.55 Å, all C–C bridge bonds 1.49–1.51 Å) before use.

## 2. Models

| id | level | use |
|---|---|---|
| `model_xtb` | GFN2-xTB, ALPB(CHCl₃), 298.15 K | geometries, constrained relaxed scans, Hessians (Gibbs corrections) |
| `model_dft` | r²SCAN-3c (def2-mTZVP+D4+gCP), SMD(CHCl₃), TightSCF | single-point energies on the xtb geometries |

Charges: +1 for all Ni complexes, 0 for free A and B. All Ni complexes are closed-shell singlets; GFN2-xTB triplet single points lie **24.5–28.0 kcal/mol above** the singlets for SC and INT2, supporting the singlet assignment. Final Gibbs energies are `E(r²SCAN-3c) + G_corr(GFN2-xTB Hessian)`.

## 3. Catalyst binding and the bond-reorganization pathway

**Binding.** The cationic [Ni(L)(OTf)]⁺ fragment (L = (S,S)-tBu-PyBOX; Ni–N_ox 2.05/2.20 Å, Ni–N_py 1.77 Å, OTf κ¹ through the anionic O trans to the pyridine N) binds B through its **carbonyl O8** (Ni–O8 = 1.91 Å in SC). The computed binding is exergonic at xtb (ΔG = −10.3 kcal/mol) and electronically favorable at DFT (ΔE = −14.5 kcal/mol; ΔG = +2.0 kcal/mol once the dimerization entropy is paid) — a labile, directing binding mode, consistent with a Lewis-acid-activated bicyclobutane.

**Step 1 — attack-coupled ring opening.** Isolated stretching of the BCB central bond C9–C11 in SC costs ~12.7 kcal/mol and is *endergonic* (up to +50 kcal at 2.52 Å): without a trap, the ring-opened zwitterion (benzylic cation at the phenyl-bearing C11 / Ni-enolate at the acyl-bearing C9) is not a stable intermediate. When benzothiazole is present, everything changes: the constrained N3···C11 scan from the open-face encounter complex rises by only **≤1.7 kcal/mol**, then falls steeply by **−35.7 kcal/mol** while the central bond opens (C9–C11 → 2.09 Å) and the N3–C11 bond forms (1.49 Å). The productive pathway is therefore **attack-coupled ring opening**, giving the N-alkylated benzothiazolium–enolate **INT2** (a genuine minimum, 0 imaginary frequencies). This step also explains the role of the acylimidazole: its carbonyl (bound to Ni) stabilizes the enolate end of the opened bicyclobutane, while the phenyl substituent stabilizes the cationic end.

**Step 2 — ee-determining C–C closure.** From INT2 the C9 enolate attacks the planar benzothiazolium C2 (the iminium carbon). Constrained C2···C9 scans from the two diastereomeric rotamers of INT2 locate two transition states, **TS_R** (leading to R at C2) and **TS_S** (leading to S), each with exactly **one imaginary frequency along the C2–C9 bond-forming coordinate** (2.04 → 2.37 Å and 2.17 → 2.51 Å along the mode). During closure the C2=N3 bond lengthens (1.32 → 1.45 Å, iminium → amine) and the enolate re-forms the ketone (C7–O8 1.32 → 1.25 Å) — exactly the bond pattern of the observed product.

## 4. Predicted configuration and comparison with the experimental er

Barriers are quoted from the common intermediate INT2 (the rotamer pool interconverts by rotation about the N3–C11 bond, so Curtin–Hammett conditions apply):

| quantity | GFN2-xTB (Gibbs) | r²SCAN-3c//xtb (Gibbs) |
|---|---|---|
| ΔG‡ closure → **R** | 12.59 kcal/mol | 10.85 kcal/mol |
| ΔG‡ closure → **S** | 14.03 kcal/mol | 13.77 kcal/mol |
| **ΔΔG‡(S − R)** | **+1.44 kcal/mol** | **+2.92 kcal/mol** |
| predicted er (R:S) | 92.0 : 8.0 | 99.3 : 0.7 |
| experimental er (supplied) | **92.5 : 7.5** | (ΔΔG‡ = 1.49 kcal/mol, derived from the supplied er) |

**Prediction: the saturated CH (product atom_id 27, benzothiazole C2) is R in the major enantiomer.** Both levels agree on the sign. The xtb Gibbs difference (1.44 kcal/mol) reproduces the supplied 92.5:7.5 er (1.49 kcal/mol) almost exactly; the DFT single-point level widens the gap to 2.92 kcal/mol (99.3:0.7). The experimental value thus sits at the low-selectivity edge of the method spread: the **sign (R major) is robust, the magnitude is method-sensitive**, and the calculations support an er of roughly 92:8 to 99:1 for this catalyst/ligand pair. The configuration was assigned twice, independently: (i) a determinant-sign test calibrated on the two *known* (S)-configured oxazoline C4 centers of the ligand (both reproduce S), and (ii) RDKit `AssignStereochemistryFrom3D` on the extracted 46-atom product, which finds exactly one stereocenter (the product's only true stereocenter — the two quaternary bridgeheads have two equivalent ring paths) and gives R for the rot000 product and S for the rot090/rot180 products.

## 5. Physical origin of the selectivity

1. **Face shielding.** The ligand-side face of the Ni-bound bicyclobutane is blocked: the best rigid placement of benzothiazole attacking that face leaves a 0.99 Å heavy-atom overlap (vs 2.90 Å clearance for the productive open face), and the corresponding constrained scan collapses by ligand rearrangement. The opposite-face channel is therefore shut, fixing the N–C11 bond configuration before C2 is created.
2. **Differential contacts in the two closure transition states.** TS_R keeps the thiazole sulfur **2.86 Å** from the Ni-bound triflate oxygen (an attractive S···O contact; the next contacts are ≥3.3 Å) and forms the C2–C9 bond **earlier** (2.04 Å at the TS). TS_S presses the benzothiazole ring against the PyBOX framework (S···C_ligand 3.18 Å, C2···O_triflate 3.18 Å) with a later, more distorted TS. The 1.4–2.9 kcal/mol preference for TS_R is the sum of these small differences.

## 6. Key-state energy summary (r²SCAN-3c//xtb Gibbs, kcal/mol, reference = INT2)

| state | electronic (DFT) | Gibbs (DFT + xtb corr) | xtb Gibbs |
|---|---|---|---|
| SC + A (separated reference) | — | −11.39 | — |
| INT2 (N-alkylated enolate) | 0.00 | 0.00 | 0.00 |
| **TS_R** (closure to R) | +12.04 | **+10.85** | +12.59 |
| **TS_S** (closure to S) | +16.00 | **+13.77** | +14.03 |
| P_R (product complex) | −1.56 | −1.81 | +0.77 |
| P_S (product complex) | −1.90 | −2.70 | −0.37 |

Note that the products are formed under kinetic control (the cycloaddition is irreversible on the reaction timescale): although the S product complex is computed to be marginally more stable than the R one (−2.70 vs −1.81 kcal/mol DFT Gibbs), it is unreachable because its formation barrier is the higher one.

Overall cycloaddition electronic energy (P_R vs SC + free A): **−9.7 kcal/mol** (DFT) / **−39.8 kcal/mol** (xtb) — exergonic at both levels, with a large method spread typical for charge-separated organometallic complexes.

## 7. Limitations and unresolved items

- Transition states are relaxed-scan maxima validated by Hessian analysis (one imaginary mode along the reaction coordinate each); they were **not** re-optimized as fully stationary points, and DFT energies are single points on xtb geometries. Residual gradients (~0.008 Eh/bohr) add a small uncertainty to the Gibbs corrections.
- The predicted er is method-sensitive (92:8 – 99.3:0.7). The experimental 92.5:7.5 is reproduced at the xtb level and bracketed by the DFT level; distinguishing between the two levels would require higher-accuracy (e.g. DFT-optimized) transition states.
- Only one B conformer and one ligand-conformation family were propagated into the scans; the broader early screen was discarded because those builds contained a broken bicyclobutane fragment.
- The ligand-side-face attack could not be quantified as a TS (the scan collapses); its exclusion rests on the 0.99 Å overlap of the best rigid encounter complex.
- Spin states were verified only at the xtb level.

## 8. Provenance index

All paths are relative to the run workspace. Full job records (inputs, logs, energies) live under `outputs/execution_jobs/<job_id>/`; the mapping of every number to its job is given by the `evidence` entries in `report/results.json`. Key files: `outputs/ts_geoms/TS_R.xyz`, `outputs/ts_geoms/TS_S.xyz`, `outputs/ts_geoms/P_R.xyz`, `outputs/ts_geoms/P_S.xyz`, `outputs/execution_jobs/job_1a5c70a4b62040f3a10531fb5ae7268b/xtbopt.xyz` (SC), `outputs/execution_jobs/job_8b49cc9bac94460e8a654f0984797a73/xtbopt.xyz` (INT2), scan logs under the respective job directories, DFT inputs under `outputs/dft/`, and the collected numbers in `outputs/final_numbers.json`.
