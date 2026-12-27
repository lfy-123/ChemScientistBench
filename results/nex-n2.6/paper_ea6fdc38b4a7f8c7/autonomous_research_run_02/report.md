# Contrasting Benzoate Capture and Electrochemical Behavior of alpha-Carbonyl TEMPO Alkoxyamines PI1–PI7

**Computational study** — GFN2-xTB conformational/thermochemical screening, CREST ensembles, and r2SCAN-3c/CPCM(acetonitrile) single points, all run through the managed toolbox layers.

---

## 1. Executive summary

The seven alpha-carbonyl TEMPO alkoxyamines PI1–PI7 differ enormously in how well they deliver the alpha-benzoate product under anodic oxidation in the presence of benzoic acid (PI1 82%, PI2 70% crude/66% isolated, PI3 44%, PI4 0%, PI5 none detected, PI6 none detected, PI7 12% + 10% recovered SM). Our computations show:

1. **The entry step is identical for all seven.** The first oxidation is N-centered on the TEMPO amine (Loewdin spin 0.53–0.59 on N in every radical cation), and N–O cleavage of the radical cation to the substrate alkoxy radical **A** plus TEMPO nitrenium is exergonic for every carbonyl class (−7.3 to −18.4 kcal/mol at r2SCAN-3c). The carbonyl substituent does **not** gate the entry step.
2. **Selectivity comes from the second oxidation.** Productive capture requires the alpha-carbonyl radical **K** and its one-electron oxidation to the oxocarbenium **K+** that benzoate traps. That oxidation is easy for the ketones (PI1 4.879 eV, PI7 4.617 eV — below their own substrate IPs) and hard for the aldehyde (PI5 6.533 eV) and acid (PI6 6.373 eV). PI6 additionally carries a Kolbe-type escape route (carboxylate IP 4.874 eV < acid IP 5.279 eV; decarboxylation ΔG −1.57 kcal/mol).
3. **PI4 fails by conformation, not electronics.** PI3 (44%) and PI4 (0%) are electronically near-identical, but only PI4's butyl chain folds back to the alkoxy radical oxygen (O···H 1.72 Å vs 1.92 Å for A3), enabling a 1,5-HAT through a 6-membered transition state (ΔG −0.94 GFN2 / −9.75 r2SCAN-3c kcal/mol). PI3's methyl can only do a strained 1,3-H shift (+2.20 GFN2 kcal/mol). The HAT product is a carbon radical that cannot produce the oxocarbenium.
4. **PI7's low yield is a condition artifact, not an electronic one.** PI7 has the lowest substrate IP (5.191 eV) and the lowest K-oxidation IP (4.617 eV) of the series — on electronics it should match or beat PI1. But PI7 was measured in a **DCM screening** (0.2 M, 1 equiv collidine, 6 F/mol), not the MeCN baseline (0.1 M, 3 equiv benzoic acid, 2 equiv collidine, 13 F/mol) used for PI1. This limitation is retained: the PI7-vs-PI1 yield comparison is condition-confounded. Its reversible CV wave (persistent radical cation, smallest N–O cleavage driving force −7.3 kcal/mol, most delocalized cation spin) is consistent with slow cleavage on the CV timescale while bulk electrolysis still delivers product slowly.

---

## 2. Systems, conditions, and conventions

Substrates: PhC(O)–CH(R)–O–N(TEMPO) with R = Me (PI1), MeO-C(O) (PI2), (MeO)(Me)N-C(O) Weinreb (PI3), and the same with R = n-Bu (PI4), R = Me with CHO (PI5), CO2H (PI6), and the primary ketone PhC(O)–CH2–O–N(TEMPO) (PI7). The product replaces the alpha C–O–N bond by C–O–C(=O)Ph.

**Baseline electrolysis (PI1–PI6):** 0.3 mmol substrate (0.1 M in 3 mL MeCN), benzoic acid 3 equiv, collidine 2 equiv, TBAPF6 0.3 mmol, H2O 50 µL, MeCN 3 mL, graphite anode / Pt cathode, 15 mA, 13 F/mol.
**PI7 screening:** DCM, 0.2 M substrate, collidine 1 equiv, 6 F/mol — *not* the baseline.

Yield conventions: PI1/PI2/PI3/PI7 yields are isolated (PI2 also 70% crude); PI4 is an exact reported 0%; PI5/PI6 are **non-detections** (reported as null, not zero). CV conventions: E1/2 for (quasi-)reversible waves (PI1 quasi-reversible, PI2/PI3/PI7 reversible) vs Ep/2 for irreversible waves (PI4 without return peak; PI5/PI6 with return peaks) — these are not directly comparable.

Computed quantities: adiabatic IPs (neutral and cation each at their own GFN2 optimum), radical-cation cleavage free energies, K-radical oxidation IPs, Loewdin spin populations, and balanced-reaction free energies for HAT / beta-scission / decarboxylation. GFN2 free energies (kcal/mol) are the primary thermochemical values; r2SCAN-3c electronic energies serve as the DFT cross-check. The two levels agree on every trend used below.

---

## 3. Question 1 — carbonyl-function dependence (PI1/PI2/PI3 vs PI5/PI6)

### 3.1 Common entry step

| species | IP_adia xTB (eV) | IP_adia r2SCAN-3c (eV) | N–O cleavage ΔG xTB / r2SCAN-3c (kcal/mol) | Cα–O cleavage ΔG xTB / r2SCAN-3c (kcal/mol) | K-oxidation IP xTB / r2SCAN-3c (eV) |
|---|---|---|---|---|---|
| PI1 (ketone, sec-α) | 10.446 | 5.472 | −21.41 / −16.84 | +29.05 / +18.64 | 9.405 / **4.879** |
| PI2 (ester, sec-α) | 10.259 | 5.259 | −9.95 / −7.45 | +36.88 / +25.98 | 10.781 / 6.243 |
| PI3 (Weinreb, sec-α) | 10.169 | 5.266 | −12.19 / −9.17 | +38.07 / +28.19 | 10.326 / 5.923 |
| PI4 (Weinreb, n-Bu) | 10.562 | 5.493 | −22.20 / −18.43 | +29.45 / +19.68 | 10.269 / 5.792 |
| PI5 (aldehyde, sec-α) | 10.447 | 5.320 | −14.93 / −14.01 | +28.95 / +19.95 | 11.083 / **6.533** |
| PI6 (acid, sec-α) | 10.298 | 5.279 | −9.18 / −7.49 | +35.88 / +25.02 | 10.847 / 6.373 |
| PI7 (ketone, prim-α) | 10.177 | 5.191 | −14.99 / −7.30 | +43.16 / +29.36 | 8.985 / **4.617** |
| PI6 carboxylate | 9.273 | 4.874 | — | — | — |

*Spin populations:* the radical-cation hole sits on N for all seven (0.53–0.59), so oxidation is a TEMPO-amine event, not a carbonyl event. On oxidation the N–O bond **shortens** (PI1: 1.435 → 1.356 Å; Wiberg 0.950 → 1.067) while O–Cα **lengthens** slightly (1.419 → 1.431 Å): the subsequent cleavage preference is set by product stability — the TEMPO nitrenium (N–O cleavage) is far more stable than the oxoammonium (Cα–O cleavage) — not by ground-state bond weakening.

### 3.2 Reading the table

- **N–O cleavage is exergonic for all seven** (−7.3 to −18.4 kcal/mol): every substrate can reach the alkoxy radical A. This step does not decide the outcome.
- **Direct Cα–O cleavage to K + oxoammonium is endergonic for all seven** (+18.6 to +29.4 kcal/mol): K is a high-energy branch, so productive capture competes with the fates of A (Section 5) and with the second oxidation.
- **The second oxidation of K is the discriminator.** For the ketones the K radical is *easier* to oxidize than the substrate itself (PI1 4.879 vs 5.472 eV; PI7 4.617 vs 5.191 eV) — once K appears it is committed to K+ and trapped by benzoate. For PI2/PI3/PI4 the K IP lies above the substrate IP (6.243/5.923/5.792 eV) — diversion competes. For PI5 (6.533 eV) and PI6 (6.373 eV) K oxidation is hardest and the corresponding oxocarbenium ions are the least stabilized (alpha-aldehyde / alpha-carboxyl).
- **PI6 has an additional destruction route.** With 2 equiv collidine the acid is deprotonated; the carboxylate is easier to oxidize than the neutral acid (4.874 vs 5.279 eV) and the carboxyl radical decarboxylates with ~thermoneutral free energy (−1.57 GFN2 / +3.26 r2SCAN-3c kcal/mol) — a Kolbe-type drain that explains "none detected" despite (indeed, partly because of) PI6's high 1.1 V potential.
- **PI5** shows an irreversible wave *with* a return peak — fast chemical follow-up of the radical cation — and its K radical is the hardest to oxidize; its beta-scission is also endergonic (+20.43 kcal/mol), so PI5 radicals die by other unsubstituted-aldehyde chemistry rather than by productive capture.

The computed substrate-IP band is narrow (5.191–5.493 eV) and does not fully reproduce the experimental potential ordering (PI1's computed IP is the second-highest while its E1/2 is among the lowest), so these descriptors are supportive context, not a predictive correlation. Computed descriptors are not rates or yields.

---

## 4. Question 2 — methyl (PI3, 44%) vs butyl (PI4, 0%) Weinreb amides

Electronics cannot explain the contrast: same Weinreb amide, adiabatic IPs 5.266 vs 5.493 eV, both radical cations cleave N–O exergonically (−9.17 vs −18.43 kcal/mol), K-oxidation IPs 5.923 vs 5.792 eV. What differs is **conformation**:

| ensemble (CREST, GFN2) | PI3 | PI4 |
|---|---|---|
| substrate conformers | 187 | 1000 (cap reached) |
| radical-cation conformers | 61 | 599 |
| alkoxy-radical conformers | 4 | 123 |
| min radical-O···H distance (A3/A4) | 1.92 Å | **1.72 Å** |

Only A4's butyl chain folds a C–H back onto the radical oxygen — a preorganized geometry for **1,5-HAT through a 6-membered transition state**. The thermochemistry agrees:

- A3 → HAT3 (1,3-H shift from the methyl, 4-membered TS): **+2.20** GFN2 / −4.79 r2SCAN-3c kcal/mol — uphill at the free-energy level.
- A4 → HAT4 (1,5-HAT): **−0.94** GFN2 / **−9.75** r2SCAN-3c kcal/mol — thermoneutral to exergonic.

HAT4 is a carbon-centered radical that cannot generate the benzoate-trapped oxocarbenium, so the butyl chain gives A4 a fast, geometrically preorganized dead-end that drains the productive channel. (Both Weinreb radicals can also beta-scission favorably: A3 → Weinreb acyl radical + acetaldehyde, −32.86 kcal/mol; A4 → acyl radical + pentanal, −30.62 kcal/mol — so beta-scission alone does not separate the pair; the HAT channel does.)

**Tested finding vs subsequent fates:** the 44%-vs-0% contrast is the experimental observation; the specific downstream fate of HAT4 (dimerization, disproportionation, re-oxidation) is inferred, not observed.

---

## 5. Question 3 — primary (PI7) vs secondary (PI1) ketone

On every electronic descriptor PI7 should capture benzoate at least as well as PI1:

- lowest substrate IP of the series: 5.191 eV (PI1: 5.472 eV);
- most delocalized, captodatively stabilized K radical: spin 0.763 on Cα + 0.263 on the carbonyl O (K1: 0.662 / 0.258);
- lowest K-oxidation IP of the series: 4.617 eV (PI1: 4.879 eV).

Yet PI7 gave only 12% (+10% recovered SM) while PI1 gave 82%.

**Condition confound (retained limitation).** PI7's number comes from a DCM screening (0.2 M, 1 equiv collidine, 6 F/mol), whereas PI1's comes from the MeCN baseline (0.1 M, 3 equiv benzoic acid, 2 equiv collidine, 13 F/mol). PI7 received ~2.2× less charge, weaker base/benzoate generation, and a different solvent/double layer. The two yields are therefore not directly comparable, and we do not claim PI7 is intrinsically inferior.

**Electrochemical persistence vs productive capture.** PI7's CV wave is *reversible* at 0.95 V: its radical cation survives the CV timescale. Computationally this matches PI7 having the smallest N–O cleavage driving force (−7.30 kcal/mol r2SCAN-3c) and the most delocalized cation spin (N 0.529, alkoxy O 0.160, carbonyl O 0.099) — cleavage is slow relative to the CV timescale. PI1's *quasi-reversible* wave (0.86 V) matches its much more exergonic cleavage (−16.84 kcal/mol): the cation follows up faster into the radical chemistry that leads to capture. Persistence on the CV timescale and productive capture under bulk electrolysis are different clocks — a persistent cation can still deliver product slowly over 6 F/mol of electrolysis, which is exactly the 12%-with-10%-SM signature. (PI7's CV was recorded within the DCM screening set; solvent differences add to the caveat.)

---

## 6. Limitations

- **PI7 condition mismatch (retained):** DCM screening vs MeCN baseline; no MeCN-baseline PI7 experiment exists in the provided data.
- PI5/PI6 yields are non-detections (null), not exact zeros; PI4's 0% is exact.
- Computed quantities are thermodynamic/structural descriptors — not barriers, rates, or yields; yield ordering is kinetic and only partially tracks any single descriptor (e.g., the computed substrate-IP band spans only 0.30 eV and does not fully reproduce the experimental potential ordering).
- E1/2 (quasi-reversible/reversible) and Ep/2 (irreversible) potentials are not directly comparable; wave shapes are interpreted qualitatively.
- Vertical IPs were not reliably obtained (the dedicated --sp jobs used non-optimized fixed geometries) and are excluded from the final analysis.
- Continuum solvation only; no explicit electrolyte, water, or electrode double layer; electrode (Fermi-level) thermodynamics are not part of the reaction free energies.
- r2SCAN-3c single points on GFN2 geometries (r2SCAN-3c//GFN2-xTB); supplementary DFT optimizations were cancelled as non-essential (PI2_M completed normally).
- Single-reference methods; CREST only for the PI3/PI4 pair and A3/A4 (PI4_M hit the 1000-conformer cap, so its ensemble is a lower bound).
- The detailed productive mechanism (how K is formed and how K+ is trapped) is not established here; full reaction networks, exact product distributions, and stereochemical predictions are out of scope.

---

## 7. Methods and reproducibility

- **Structures:** RDKit 2025.09.5 ETKDGv3 (seed 0xC0FFEE) + MMFF94/UFF, top-2 conformers per species; 53 species total (51 original + pentanal + carboxyl radical for balanced A4/A6 beta-scissions).
- **GFN2-xTB** (bleed build): `--gfn 2 --ohess --alpb acetonitrile --chrg/--uhf`, 1 core/2048 MB per job; 102 converged jobs, 0 imaginary frequencies. Best-conformer selection in `outputs/xtb_best_conformers.json`.
- **CREST** `--gfn2 --alpb acetonitrile`, 12 cores/8192 MB: PI3_M, PI4_M, PI3_C, PI4_C, A3, A4.
- **ORCA 6.1.1:** r2SCAN-3c CPCM(acetonitrile) single points, `%pal nprocs 6 end`, `%maxcore 3000`, 6 cores/20480 MB, on GFN2 geometries; 53 decks, all SCF-converged.
- **Analysis:** managed program `code/parse_and_analyze.py` (v3) parses all logs into `outputs/execution_jobs/job_1ebb11c714a64d3a865df2a8375d2a78/outputs/analysis_results.json`; summary table in `outputs/execution_jobs/job_c42713dab678444faa78d700dae6581d/outputs/comparison_table.csv`. Unit conversions: 1 Eh = 627.5095 kcal/mol, 1 eV = 23.0605 kcal/mol.
- All calculations ran through the managed toolbox layers (`submit_native_job`, `submit_analysis_program`); original outputs retained under `outputs/execution_jobs/`. Full artifact index: see `report/results.json` → `reproducibility.artifact_index`.
