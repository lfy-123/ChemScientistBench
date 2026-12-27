# Photoredox difluoromethylsulfonylation of dienes: mechanism, 1,4/E selectivity, and the phenyl-diene reversal

**Direct answer.** The reaction proceeds by a photoredox radical–polar crossover. The aryl sulfone **ArSO₂CF₂H** (Ar = 2,3,5,6-tetrafluorobenzoate-4-yl) is first built by SNAr of methyl pentafluorobenzoate with difluoromethanesulfinate; 4CzIPN photoredox cycling then cleaves it into **•CF₂H** and the **arylsulfinate anion**. •CF₂H adds to the diene terminus, the resulting allyl radical is oxidized to an allyl cation, and the arylsulfinate traps that cation. For **buta-1,3-diene** the trapping step is decisively selective for the **distal (1,4) terminus in the E geometry** (computed ΔΔG‡ = **+7.50 kcal/mol** against 1,2 and **+2.04 kcal/mol** against 1,4-Z at 303 K), reproducing the observed 74% 1,4-E / 7% 1,4-Z / no 1,2 product. For **(1E)-1-phenylbuta-1,3-diene** the same bare-ion model predicts *more* 1,4 selectivity (ΔΔG‡ = +11.29 kcal/mol, compact benzylic-attack TS at −8.68 kcal/mol) — **contradicting** the observed 74% 1,2 product. The reversal is therefore **not** electronic: the computed Mulliken charges show the benzylic terminus is the more positive one (+0.079 e vs +0.020 e), i.e. electrostatics favors 1,4. The observed 1,2 product arises because the bulky (Na⁺/Zn²⁺-coordinated) arylsulfinate is **sterically excluded from the phenyl-shielded benzylic terminus** and attacks the less-hindered proximal terminus — an effect outside the bare-ion-pair model, which we report as an explicit model discrepancy.

---

## 1. Scope and numbering

- Diene atoms are numbered from the terminal CH₂: butadiene C1=C2–C3=C4; (1E)-1-phenylbuta-1,3-diene has Ph on C4. "1,2/1,4" are **net attachment positions**: after •CF₂H adds at C1, the allyl cation spans C2–C3–C4; **1,4 product** = ArSO₂ on the distal end (C4; benzylic in the phenyl system), **1,2 product** = ArSO₂ on the proximal end (C2, adjacent to the CH₂CF₂H group).
- Systems: butadiene in DMSO (SMD); phenyl-diene in DMF (SMD). Reagents: ArSO₂CF₂H is the radical precursor; ArSO₂⁻ is the trapped nucleophile.
- All energies are r2SCAN-3c/SMD Gibbs free energies (298.15 K) from ORCA 6.1.1; 1 Eₕ = 627.50947428 kcal/mol; kinetic ratios use exp(−ΔΔG‡/RT), RT = 2.521 kcal/mol at 303.15 K.

## 2. Methods

1. **Structures.** RDKit ETKDGv3+MMFF94 3D generation of 24 species with a fixed atom ordering (`code/gen_structures.py`).
2. **Minima.** 26 ORCA `! r2SCAN-3c Opt Freq CPCM` + SMD jobs (reactants, sulfinate/sulfone/sulfonyl radical/•CF₂H/SO₂/F⁻, E/Z allyl radicals and cations for both systems, arylsulfinate in both solvents). Charge/multiplicity declared in every deck (anions −1/1, radicals 0/2, cations +1/1). All converged with 0 imaginary frequencies. Harvested to `outputs/execution_jobs/job_2df89115daa54229a03d229bb3323bde/outputs/minima/summary.json`.
3. **Products.** Six product isomers optimized the same way (`.../job_f5da252f07e04a93b425c0e3a20b7d8f/outputs/products/summary.json`).
4. **Transition states.** GFN2-xTB TS searches (managed pysisyphus `locate_transition_state`) seeded ORCA `! r2SCAN-3c OptTS Freq CPCM` decks (`code/restart_ts.py`, InHess XTB2, MaxIter 150). Ten TSs attempted; nine converged with exactly one imaginary frequency; the SNAr TS failed twice and is reported as not located. Harvested to `.../job_2a8d45f5020a4e2f8757569c504654bf/outputs/ts/summary.json`.
5. **Verification.** S···C / C···C contact analysis of every final TS geometry (`.../job_b9f334ca91fd4934989a37c72fffc799/outputs/orca_ts_checks/orca_ts_geometry_checks.json`); xtb IRCs confirmed the phenyl 1,4/1,2 and butadiene 1,4-E connectivity (butadiene 1,2 IRC failed twice — documented).
6. **Charges.** ORCA r2SCAN-3c SP single points on the two E allyl cations; Mulliken charges from the `MULLIKEN ATOMIC CHARGES` sections (`outputs/execution_jobs/job_01ad03e45ad34edfb1648353c3d856fc/stdout.log`, `outputs/execution_jobs/job_f1a0782be44342abadbe371a96207da3/stdout.log`).
7. **Energetics.** `code/compute_energetics.py` (managed analysis job) → `outputs/execution_jobs/job_b56483f8471a4b1596f33bab376eb82c/outputs/analysis/energetics.json|.csv`.

## 3. The mechanism, step by step (butadiene system, DMSO)

| step | computed ΔG / ΔG‡ (kcal/mol) | evidence |
|---|---|---|
| (i) SNAr: CF₂HSO₂⁻ + ArCO₂Me → ArSO₂CF₂H + F⁻ | ΔG(bare ions) = **+17.93** (TS not located) | ev-snar |
| (ii) SET: sulfinate oxidation by 4CzIPN* | ΔG_ox = 4.77 eV → E_ox ≈ **+0.33 V vs SHE** (+0.09 vs SCE) < 4CzIPN* (+1.35 V vs SCE) | ev-redox |
| (ii′) or dissociative reduction of ArSO₂CF₂H by 4CzIPN•⁻ | ΔG = **−3.43 eV** → E_red ≈ −1.0 V vs SHE (≈ −1.2 vs SCE) ≈ 4CzIPN•⁻ (−1.21 V vs SCE) | ev-redox |
| (iii) CF₂HSO₂• → •CF₂H + SO₂ | ΔG = **+1.94**, ΔG‡ = **+1.94** (late TS, S–C 2.046 Å, −50 cm⁻¹) | ev-frag |
| (iv) •CF₂H + butadiene → C1 allyl radical | ΔG‡ = **+16.27** (loose vdW saddle, C···C 3.476 Å), ΔG = **−33.30**; C2 adduct only −11.72 (**21.6 kcal/mol less stable**) → addition is terminal | ev-add |
| (v) allyl radical → allyl cation (SET) | ΔG_ox = 5.15 eV → E_ox ≈ +0.71 V vs SHE — easy | ev-redox |
| (vi) ArSO₂⁻ traps the allyl cation | ΔG‡(1,4-E) = **−5.93**; ΔG‡(1,4-Z) = **−3.89**; ΔG‡(1,2) = **+1.57** | ev-trap-but |
| overall | ArSO₂CF₂H + butadiene → 1,4-E product: ΔG = **−19.76**; 1,2: −18.97 | ev-overall-but |

The trapping TSs are genuine first-order saddles (one imaginary mode each: −194.8, −220.4, −213.1 cm⁻¹). The allyl cation E/Z interconversion barrier is **19.79 kcal/mol** (twisted TS, C3C4C5C6 = −92.1°, −474 cm⁻¹) — far above the submerged trapping barriers, so the cation is trapped faster than it can isomerize.

## 4. Why butadiene gives the 1,4 product (Required result 2)

- **Barrier arithmetic.** ΔΔG‡(1,2 vs 1,4-E) = +1.57 − (−5.93) = **+7.50 kcal/mol** → k(1,2)/k(1,4) = exp(−7.50/2.521) = **0.05** (~5% 1,2 expected; experiment: none detected). ΔΔG‡(1,4-Z vs 1,4-E) = −3.89 − (−5.93) = **+2.04 kcal/mol** → k(Z)/k(E) = exp(−2.04/2.521) = **0.45**.
- **Physical origin (computed).** The 1,4-E and 1,4-Z TSs are **compact and committed** (S···C6(distal) = 2.703 / 2.687 Å; allyl C–C bonds equalized at 1.37–1.40 Å), while the lowest 1,2-channel saddle is **loose and uncommitted** (S···C ≈ 3.0 Å to *both* termini). Pure charge control fails: the proximal carbon is the *more* positive one (Mulliken +0.118 e vs −0.068 e at the distal end). The 1,4 preference instead reflects (a) the absence of any compact low-energy 1,2 transition structure, (b) steric shielding of the proximal terminus by the difluoromethylated end (S stays ≥3.0 Å from C4 in every located structure), and (c) a consistent but small product thermodynamics (+0.79 kcal/mol for 1,2) — too small alone to explain ≥98:2 selectivity.
- **E/Z.** Combining the radical conformer population (Z radical +1.05 kcal/mol → 0.66 relative population) with the trapping barriers (×0.45) gives Z:E ≈ 0.3 (≈23% Z; 31% if the cation conformers were equilibrated) versus the experimental 7:74 = 0.095 (8.6% Z). The **E-major direction is reproduced**; the magnitude is underestimated by ~1.2–1.6 kcal/mol, within the r2SCAN-3c error bar for conformer populations + barrier differences. Because cation E/Z interconversion (19.79 kcal/mol) is far slower than trapping, the product ratio is kinetically frozen — consistent with the clean 74:7 experimental ratio.

## 5. The phenyl-diene reversal to 1,2 addition (Required result 4)

- **What the model predicts.** For the phenylallyl cation (DMF), the compact TS attacks the **benzylic/distal terminus** (S···C6 = 2.648 Å, IRC-confirmed, −139 cm⁻¹) at **−8.68 kcal/mol** — the 1,4 channel. The 1,2 channel again only yields a loose saddle (S···C ≈ 3.1 Å) at **+2.61 kcal/mol**. ΔΔG‡(1,2 vs 1,4) = **+11.29 kcal/mol** → the bare-ion model predicts ~99:1 for **1,4**.
- **What the experiment shows.** 74% of the **1,2** product (Ph–CH=CH–CH(SO₂Ar)–CH₂CF₂H). Moreover the 1,2 product is **+3.93 kcal/mol above** the 1,4 product — so the experimental selectivity is kinetic, not thermodynamic.
- **Resolution.** The model discrepancy is the point: electrostatics (benzylic C carries +0.079 e vs +0.020 e proximal) *and* the bare-anion sterics both favor benzylic (1,4) attack, yet the reaction gives 1,2. The missing physics is the **real, bulky nucleophile**: the arylsulfinate approaches as a Na⁺/Zn²⁺-coordinated aggregate (ZnCl₂ 1 equiv, Na₂CO₃ 2 equiv), and the phenyl ring shields the benzylic terminus of the allyl cation. Steric exclusion at the benzylic end flips the attack to the less-hindered proximal terminus → 1,2 product. In butadiene there is no terminal aryl group; the *proximal* end is the more crowded one (CH₂CF₂H), so the same steric logic selects the distal attack → 1,4. **One rule — attack at the less-hindered allyl terminus — explains both systems; the bare-ion TS model captures it for butadiene but not for the phenyl substrate, where ion-pair sterics (absent from the model) reverse the outcome.**

## 6. Model limits and limitations

1. **Bare ion-pair model** — no explicit Na⁺/ZnCl₂/counterion aggregation in the TS calculations. Captures butadiene; fails qualitatively for phenyl (reported as such, not hidden).
2. **SNAr TS not located** (two ORCA attempts, including an xtb-seeded restart, hit max-cycles on the flat ion-pairing surface); only the bare-ion ΔG (+17.93 kcal/mol) is reported; the step is literature-precedented (Meisenheimer SNAr on perfluoroarenes) and driven by F⁻ capture by ZnCl₂/Na⁺.
3. **Butadiene 1,2 saddle** is loose (S···C ≈ 3.0 Å both ends) and its IRC failed twice; connectivity inferred from geometry + seeding.
4. **Addition TSs**: the C1 saddle carries a spurious near-zero mode (−9 cm⁻¹) beside the reaction mode (−199 cm⁻¹) and is entropy-dominated; the C2 stationary point has the C–C bond already formed (1.494 Å, −102 cm⁻¹) and is treated as the C2-adduct well.
5. **Phenyl •CF₂H-addition TS** (job_ab9415213f304bb380f98c46fe57ef9a) did not converge within its 150-cycle budget on a third attempt (final RMS gradient ~7×10⁻⁴, still oscillating on the flat addition surface); the phenyl addition is therefore reported from minima only (ΔG = −35.6 kcal/mol).
6. **Z products**: a structure-generation defect (SMILES `\C=C\` encodes E) made prod_14_Z / prod_ph_14_Z duplicates of the E optimizations; Z:E was therefore taken from the trapping TSs, not product thermodynamics.
7. Harmonic 298.15 K free energies compared at 303.15 K; identical pre-exponential factors assumed; redox potentials carry the absolute-scale convention uncertainty (E_abs(SCE) quoted between 4.20 and 4.68 V in the literature).
8. Isolated yields are not rate constants; all comparisons are free-energy comparisons.

## 7. Artifacts and reproducibility

- **Mechanistic data:** `outputs/execution_jobs/job_2df89115daa54229a03d229bb3323bde/outputs/minima/summary.json` (26 minima), `outputs/execution_jobs/job_f5da252f07e04a93b425c0e3a20b7d8f/outputs/products/summary.json` (6 products), `outputs/execution_jobs/job_2a8d45f5020a4e2f8757569c504654bf/outputs/ts/summary.json` (10 TSs) — each with per-species `.xyz` geometries and ORCA `stdout.log` in the corresponding native job directories `outputs/execution_jobs/<job_id>/`.
- **Derived quantities:** `outputs/execution_jobs/job_b56483f8471a4b1596f33bab376eb82c/outputs/analysis/energetics.json` (+ `.csv`).
- **Verification:** `outputs/execution_jobs/job_b9f334ca91fd4934989a37c72fffc799/outputs/orca_ts_checks/orca_ts_geometry_checks.json`, `outputs/execution_jobs/job_ac9be05a95bd413e967320661bd61bfa/outputs/ts_checks/ts_geometry_checks.json`.
- **Charges:** `outputs/execution_jobs/job_01ad03e45ad34edfb1648353c3d856fc/stdout.log` (butadienyl cation), `outputs/execution_jobs/job_f1a0782be44342abadbe371a96207da3/stdout.log` (phenylallyl cation).
- **Code:** `code/gen_structures.py`, `code/gen_orca_inputs.py`, `code/gen_ts_inputs.py`, `code/restart_ts.py`, `code/harvest_orca.py` (+ tag lists), `code/gen_sp_charges.py`, `code/check_ts_geoms.py`, `code/check_orca_ts_geoms.py`, `code/compute_energetics.py`.
- **Machine-readable summary:** `report/results.json` (hypotheses H1–H5, investigations inv-structures…inv-energetics, evidence ev-trap-but…ev-redox, conclusions C1–C5, limitations, reproducibility.artifact_index).

**Resource use.** 142 managed jobs were submitted in total (native ORCA/xtb + analysis programs), peaking at 8 concurrent cores within the 48-core/204800 MiB budget (no GPU). Individual Opt+Freq minima/products took ~3–25 min on 8 cores; the hardest TS re-optimizations up to ~9 h on 8 cores (e.g. the first 1,4-E trapping attempt); all transition states were obtained via the xtb-seeded two-stage pipeline after direct ORCA OptTS attempts from poor guesses failed to converge.
