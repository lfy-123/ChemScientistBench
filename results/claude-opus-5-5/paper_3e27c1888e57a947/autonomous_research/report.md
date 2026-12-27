# Polyfluoroaryl sulfones from buta-1,3-diene / (1E)-1-phenylbuta-1,3-diene, CHF2SO2Na and methyl pentafluorobenzoate under 4CzIPN photoredox conditions

*Updated report (session 2, after the storage incident was fixed). It replaces the provisional report.*

**Conventions.** All energies are r2SCAN-3c/SMD values in kJ mol⁻¹.
- Free energies G: 298.15 K, 1 atm, 1 M standard state.
- Values marked "elec" are electronic energies from relaxed scans, with no ZPE or entropy.
- Experimental ratios are converted at 303.15 K using ΔΔG = −RT ln(ratio).
- Potentials are in V vs SCE.

## 1. Direct answer

### 1.1 How the sulfone forms

The pathway, with bonds made and broken:

| step | reaction | bond change | key numbers |
|---|---|---|---|
| S1 | CHF2SO2⁻ → CHF2SO2• + e⁻ (4CzIPN* oxidation) | electron loss | E(CHF2SO2•/⁻) = +0.29 V; vs E(PC*/PC•⁻) = +1.35 V (literature) → −1.06 eV |
| S2 | CHF2SO2• → CHF2• + SO2 | C–S broken | ΔG +10.41 |
| S3 | CHF2• + diene C1 → allyl• | C–C formed | no electronic barrier (scan max +0.11); ΔG −139.92 (bd), −147.41 (Ph) |
| S4 | allyl• + SO2 → allyl–SO2• (same SO2 recaptured) | C–S formed | regiodetermining for butadiene |
| S5 | allyl–SO2• + PC•⁻ → allyl–SO2⁻ | electron gain | −0.70 to −1.16 eV |
| S6 | allyl–SO2⁻ + ArF → ArSO2–allyl + F⁻ (para SNAr) | C_Ar–S formed, C_Ar–F broken | MeSO2⁻ model: para scan max +25.2 (elec); near-concerted F⁻ loss; para favoured over ortho by 25.7 |

**Net reaction** (electron-balanced; SO2 and the photocatalyst electron cancel):

CHF2SO2⁻ + diene + C6F5CO2Me → ArSO2–(C5 chain)–CHF2 + F⁻

Atoms balance as C13H10F7O4S⁻ on both sides for butadiene.

| product | ΔG_net with free F⁻ / kJ mol⁻¹ | solvent |
|---|---|---|
| butadiene (E)-1,4 | −30.85 | DMSO |
| butadiene (Z)-1,4 | −27.83 | DMSO |
| butadiene 1,2 | −12.02 | DMSO |
| Ph-diene 1,2 | −6.29 | DMF |
| Ph-diene 1,4 | +3.31 | DMF |

**Fluoride capture.**
- F⁻ capture by ZnCl2 (→ ZnCl2F⁻) adds about −185 kJ mol⁻¹ in the continuum model. This overestimates the effect because no solvent ligands on Zn are included.
- It is identical for every regioisomer, so it is a driving force only and does not affect selectivity.
- Light only drives S1 and S5. The allyl radical cannot be reduced by PC•⁻ (+0.57 eV bd, +0.30 eV Ph), so the photocatalyst reduces the SO2-containing species.

### 1.2 Butadiene: 1,4 over 1,2

- **Comparable free-energy difference** (common reference, isomers with identical atoms): G(1,4-E sulfonyl radical) − G(1,2 sulfonyl radical) = **−20.05 kJ mol⁻¹**, about 2.8×10³ : 1 at 303 K.
- **Products** differ by −18.83 (DMSO) and −18.66 (DMF).
- **Physical origin:**
  - SO2 forms a real C–S σ-bond only at the unhindered terminal CH2 (C4): 1.96 Å, 0.74 spin on SO2. The relaxed C–S scan rises monotonically to +12 (elec), so capture is barrierless.
  - At the internal C2 the bonded radical is only metastable and slides into a 2.75 Å contact complex 8.0 (elec) lower.
  - The 1,4 adduct also keeps a disubstituted internal alkene.
- **Sulfinate stage:** 1,4-E is lower by only 3.80. Selectivity is therefore set at radical SO2 capture, before reduction. Interconversion of the 1,4 and 1,2 sulfinates through an SO2-migration path costs up to 88.5 (elec), which is an upper bound.

### 1.3 E preference (butadiene 1,4)

**Precursor and interconversion assumptions:**
- CHF2• addition is barrierless (s-trans scan).
- s-trans butadiene gives the anti (E) allyl radical; gauche butadiene (+14.66) gives the syn (Z) radical.
- The anti→syn radical rotation barrier is 71.4 (elec), with t½ ≈ 0.2 s at 303 K, so the allyl isomers do not interconvert before SO2 capture.

**Local vs common-reference differences:**

| quantity | ΔG(E − Z) / kJ mol⁻¹ | E:Z at 303 K |
|---|---|---|
| measured, 74 : 7 | −5.94 | 10.6 |
| A. precursor control (s-trans : 2 × gauche) | −12.91 | 168 (upper bound) |
| B. sulfonyl radicals, common reference | −6.63 | 13.9 |
| C. products, common reference | −3.02 | 3.3 (lower bound) |
| D. local S4 (each radical from its own allyl precursor) | −2.18 | 2.4 |

E is preferred because the dominant s-trans diene gives the anti allyl radical, which does not rotate. In addition, the E adducts are intrinsically lower at every stage. The measured value lies between the precursor-control and product-equilibrium limits. Model B matches numerically, but it assumes radical interconversion that the rotation barrier does not support, so the match is not taken as a mechanism proof.

### 1.4 Ph-diene: reversal to 1,2

- **Radical stage:** the terminal phenyl delocalises the allyl radical (spin C2/C4 0.62/0.67 vs 0.76/0.81 in butadiene). SO2 then forms only radical·SO2 contact complexes at both termini (C···S 2.70–2.78 Å, 0.25–0.28 spin on SO2), even from bonded starting geometries. These are nearly isoenergetic: G(1,2) − G(1,4) = **+3.22**. Radical SO2 capture cannot select regiochemistry here.
- **Reductive C–S bond formation:** the contact complexes are reduced by PC•⁻ (E = −0.43 / −0.51 V, so −0.78 / −0.70 eV). The resulting allyl anion + SO2 forms the C–S bond with no barrier at either terminus; all sulfinate C–S stretch scans rise monotonically.
- **Closed-shell surface favours 1,2:**
  - sulfinate: **−4.44** (5.8 : 1);
  - SNAr step: S6 = +45.46 (1,2) vs +50.63 (1,4);
  - final sulfone: **−9.60** in DMF (45 : 1), −9.15 in DMSO.
  - The 1,2 product keeps the Ph–CH=CH styrenyl conjugation; the 1,4 product breaks it.
- **Ph 1,4 sulfinate bond:** its C–S bond is long (2.13 Å) and soft (+17.8 at +0.5 Å, vs +21.0 for Ph-1,2 and +32.4 for butadiene-1,4E). This suggests it reverts more easily, but I did not observe 1,4→1,2 migration within 3.6 Å.

**Conditions caveat.** The two experiments differ in solvent (DMSO/THF vs DMF), base (Na2CO3 vs none) and light (5 W vs 40 W). The comparison is therefore *not* a controlled substituent-only test.
- Swapping the SMD solvent changes key product ΔΔG values by ≤0.45, so continuum solvent does not cause the switch.
- Base and light intensity were not modelled. The higher photon flux may raise the PC•⁻ concentration, which would favour the reductive route the Ph system needs. This is a hypothesis, not computed.

## 2. Model choices

- **Charges and spin:**
  - Closed-shell neutrals: q = 0, singlet.
  - CHF2•, CHF2SO2•, allyl•, allyl–SO2•: q = 0, doublet (UKS).
  - Sulfinates, allyl⁻, F⁻, MeSO2⁻, ZnCl2F⁻: q = −1, singlet.
- **Solvent:** SMD DMSO for butadiene (THF co-solvent ignored), SMD DMF for Ph, with cross-solvent checks. Na⁺, carbonate and 4CzIPN are not explicit. ZnCl2 is included only as an F⁻ acceptor.
- **Free-electron steps:** S1 and S5 are used only inside electron-balanced cycles, or as potentials compared with literature 4CzIPN potentials (+1.35 / −1.21 V vs SCE, an external scale).
- **Absolute potentials:** E = −ΔG/F − 4.28 V (SHE); SCE = SHE − 0.241 V. Expected uncertainty is 0.2–0.3 V.
- **Local vs common reference:**
  - *local* = relative to each species' own precursor;
  - *common* = isomers with identical atoms and charge;
  - *local reaction free energy* = a single step;
  - *whole reaction* = the electron-balanced net cycle.

## 3. Action sequence, software, settings

1. **Conformers:** RDKit ETKDGv3 (seed 20261119) with MMFF94s pre-optimisation. Builders are in `code/build_*.py`.
2. **Minima:** ORCA 6.1.1, `! r2SCAN-3c Opt Freq TightSCF TightOpt`, `%cpcm smd true SMDsolvent "DMSO"|"DMF"`, `%pal nprocs 4`, `%maxcore 2500`.
   - quasi-RRHO G at 298.15 K, 1 atm; 1 Eh = 2625.4996 kJ mol⁻¹.
   - All 88 minima used (81 harvested + syn allyl radical + 6 session-2 species) have 0 imaginary frequencies.
3. **Relaxed scans** (`Opt` + `%geom Scan`):
   - sulfonyl-radical C–S stretch;
   - CHF2···C1 approach;
   - allyl torsion;
   - session 2: sulfinate C–S stretch, r0 → 3.60 Å, 15 points, q = −1;
   - session 2: MeSO2⁻ S···C_para / C_ortho approach, 3.00 → 1.80 Å, 13 points.
4. **OptTS attempts:** 8 in total (5 for SO2 capture, 3 for CHF2 addition). **None converged to a first-order saddle**, so every barrier is a relaxed-scan bracket.
5. **Analysis jobs** (all in the "core" runtime):

   | script | job(s) | purpose |
   |---|---|---|
   | `code/extract_orca_minima.py` | 39946a54…, 85c1b8b7… | harvest |
   | `code/analyze_energetics.py` | 3bcb501b… | step and cycle energetics |
   | `code/analyze_allyl_electronic.py` | ba0bdbdc… | spin/charge descriptors |
   | `code/analyze_ez_models.py` | 55148b3f… | E/Z models |
   | `code/assemble_report_numbers.py` | 1e84f3c6… | first-session numbers |
   | `code/analyze_redox.py` | a5580e93… | redox potentials |
   | `code/analyze_session2.py` | 8a5da7be… | session-2 numbers |

## 4. Intermediate results

### 4.1 Elementary steps (DMSO for butadiene, DMF for Ph)

| step | ΔG / kJ mol⁻¹ |
|---|---|
| S2 | +10.41 |
| S3 bd / Ph | −139.92 / −147.41 |
| S4 bd 1,4-E / 1,4-Z / 1,2 | +20.82 / +27.46 / +40.88 |
| S4 Ph 1,2 / 1,4 (contact complexes) | +18.44 / +15.22 |
| S5 bd 1,4-E / 1,2 (free e⁻) | −414.76 / −431.02 |
| S5 Ph 1,2 / 1,4 (free e⁻) | −395.06 / −387.40 |
| S6 bd 1,4-E / 1,2 | +28.83 / +43.87 |
| S6 Ph 1,2 / 1,4 | +45.46 / +50.63 |
| S1 (free e⁻) | +463.78 |

**Arithmetic check (butadiene 1,4-E):**

463.78 + 10.41 − 139.92 + 20.82 − 414.76 + 28.83 = −30.84

This equals CYCLE-bd-14E = −30.85 to rounding; the audit residual is 0.000.

**Stoichiometry:**
- Electrons: +1 in S1 and −1 in S5.
- SO2: +1 in S2 and −1 in S4.
- Atoms: CHF2O2S⁻ + C4H6 + C8H3F5O2 = C13H10F6O4S + F⁻.

**SNAr model:** MeSO2⁻ + ArF → MeSO2Ar + F⁻, ΔG = +18.88 (DMSO). Adding ZnCl2 + F⁻ → ZnCl2F⁻ (−185.08 DMSO, −184.66 DMF) gives net cycles of:

| product | net cycle with ZnCl2 / kJ mol⁻¹ |
|---|---|
| bd 1,4-E | −215.93 |
| bd 1,4-Z | −212.91 |
| bd 1,2 | −197.10 |
| Ph 1,2 | −190.95 |
| Ph 1,4 | −181.35 |

Differences between products are unchanged.

### 4.2 Redox potentials (V vs SCE, computed)

| couple | E / V | driving force with 4CzIPN / eV |
|---|---|---|
| CHF2SO2•/⁻ (DMSO) | +0.286 | oxidation by PC*: −1.06 |
| CHF2SO2•/⁻ (DMF) | +0.275 | oxidation by PC*: −1.08 |
| bd 1,4-E sulfonyl radical/sulfinate | −0.222 | reduction by PC•⁻: −0.99 |
| bd 1,4-Z | −0.163 | −1.05 |
| bd 1,2 | −0.054 | −1.16 |
| Ph 1,2 complex/sulfinate | −0.427 | −0.78 |
| Ph 1,4 complex/sulfinate | −0.506 | −0.70 |
| bd allyl•/⁻ | −1.777 | +0.57 (uphill) |
| Ph allyl•/⁻ | −1.513 | +0.30 (uphill) |

### 4.3 Barrier brackets (elec; relaxed scans; no saddle points)

- **CHF2···C1 (s-trans):** maximum +0.11 at 3.10 Å, then monotonic descent.
- **Sulfonyl-radical C–S stretch:**
  - bd 1,4-E: +12.05 at 3.01 Å;
  - bd 1,4-Z: +13.05 at 3.20 Å;
  - bd 1,2: maximum +0.12 at 2.13 Å, then a −8.0 contact minimum.
- **Sulfinate C–S stretch (q = −1, session 2):** all monotonic, so anion + SO2 capture is barrierless.

  | sulfinate | r0 / Å | rise at r0 + 0.5 Å | value at 3.60 Å |
  |---|---|---|---|
  | bd 1,4-E | 1.94 | +32.37 | – (SO2 migrates to C2 at 3.24 Å; maximum before migration +88.52) |
  | bd 1,2 | 1.98 | +27.97 | +106.70 |
  | Ph 1,2 | 2.01 | +21.03 | +84.78 |
  | Ph 1,4 | 2.13 | +17.76 | +67.42 |

- **Allyl torsion:** anti→syn barrier 71.44 at 90°, k ≈ 3.1 s⁻¹ at 303 K. The syn radical lies +4.45 (G) above anti.
- **SNAr model (MeSO2⁻, DMSO):**
  - para: maximum +25.18 at S···C 2.30 Å, relative to the 3.0 Å complex. The C–F bond stretches 1.34 → 1.49 Å by 2.0 Å, and F⁻ leaves between 2.0 and 1.9 Å.
  - ortho: maximum +44.95 at 1.90 Å relative to its own complex.
  - Common-reference difference of the maxima (same atoms): **+25.66** favouring para (local difference +19.77).

### 4.4 Electronic descriptors (Mulliken)

| species | spin C2 / C4 | C···S / Å | spin on SO2 |
|---|---|---|---|
| allyl• bd | 0.76 / 0.81 | – | – |
| allyl• Ph | 0.62 / 0.67 | – | – |
| bd 1,4-E sulfonyl radical | – | 1.96 | 0.74 |
| bd 1,2 sulfonyl radical | – | 2.04 | 0.70 |
| Ph 1,2 complex | – | 2.73 | 0.28 |
| Ph 1,4 complex | – | 2.78 | 0.25 |
| Ph 1,2 / 1,4 sulfinate | – | 2.01 / 2.13 | – |

### 4.5 Branch pairs on a common reference (ratio = first : second at 303 K)

| pair | ΔΔG / kJ mol⁻¹ | ratio |
|---|---|---|
| bd sulfonyl radical 1,4-E vs 1,2 | −20.05 | 2849 |
| bd sulfinate 1,4-E vs 1,2 | −3.80 | 4.5 |
| bd product 1,4-E vs 1,2 | −18.83 | 1756 |
| Ph complex 1,2 vs 1,4 | +3.22 | 0.28 |
| Ph sulfinate 1,2 vs 1,4 | −4.44 | 5.8 |
| Ph product 1,2 vs 1,4 | −9.60 | 45 |

**E/Z arithmetic:**
- Model A: ΔG_eff = −(14.66 − RT ln 2) = −12.91 kJ mol⁻¹.
- Measured: −RT ln(74/7) = −0.0083145 × 303.15 × ln 10.571 = −5.94 kJ mol⁻¹.

## 5. Failed, cancelled or unconverged work (retained, not used as evidence)

- **OptTS:** none converged.
  - SO2 capture decks: `outputs/orca_ts_inputs_v3/`; jobs 39d68b12…, f343eae4…, c583ebdb…, e2043512…, 7f8b5e7c….
  - CHF2 addition: jobs 281f316f…, 3d7d5f0f…, a5a57327…; the last also hit a write error during the storage incident.
- **Gauche-diene CHF2 addition scan:** failed three times at the first point.
  - Session 1: SHARK read error, then a write error while the disk was full (jobs de69b246…, 18e78bab…).
  - Session 2 on a healthy disk: the identical "Failed to read input file (scan_add_gauche_a.SHARKINP.tmp)" error (job 2fb5ff01…).

  It is reproducible for this deck, so it was not resubmitted. The gauche addition barrier is unknown; model A assumes it is barrierless, like s-trans.
- **Full-substrate SNAr scan** (`outputs/orca_snar/scan_snar_bd14E.inp`):
  - Session 1 job 32ec98c6…: aborted by the full disk.
  - Session 2 job afe48358…: ran but needed more than 80 optimisation cycles for its first point, so I **cancelled** it for cost and replaced it with the MeSO2⁻ model.

## 6. Resource use

- About 160 managed jobs in total.
- **Session 1:** largest jobs were the allyl rotation scan (4748 s wall) and the CHF2-addition OptTS runs (6400–7100 s wall each, 4 cores).
- **Session 2:**

  | job | wall / s | cores |
  |---|---|---|
  | sulfinate scans (4) | 4777–6301 each | 4 |
  | SNAr para scan | 9604 | 4 |
  | SNAr ortho scan | 12538 | 4 |
  | cancelled full-substrate SNAr | about 4900 | 8 |
  | Zn and MeSO2 minima (6) | 120–1207 each | 4 |

- Per-job CPU/memory: `outputs/execution_jobs/<job>/collection.json`.

## 7. Output files

- **Numbers:** `outputs/analysis/report_numbers.json` (session 1) and `outputs/analysis/session2_numbers.json` (session 2).
- **Energetics and models:**
  - `outputs/analysis/energetics_final.json`
  - `outputs/analysis/energetics_final_tables.md`
  - `outputs/analysis/ez_models.json`
  - `outputs/analysis/redox_potentials.json`
  - `outputs/analysis/allyl_descriptors.json`
- **Scans:**
  - `outputs/analysis/s4_scans/*.dat`
  - `outputs/analysis/rot_scan/allyl_rot.dat`
  - `outputs/analysis/add_scans/strans.dat`
  - `outputs/analysis/session2/*.dat`
- **Inputs:** `outputs/orca_sulf_scans/`, `outputs/orca_snar_model/`, `outputs/orca_zn/`
- **Logs:** `research/research_log.md`; native logs at `outputs/execution_jobs/<job_id>/stdout.log` (listed in `report/results.json`).

## 8. Limitations (unresolved)

- **No first-order saddle point was located.** All barriers are relaxed-scan electronic brackets along one coordinate, without ZPE or entropy.
- **SNAr was modelled with MeSO2⁻,** not the allyl sulfinates. The para-over-ortho preference comes from scan maxima, so the ratio is semi-quantitative.
- **The ZnCl2F⁻ capture energy is continuum-only** and overstates the driving force. Zn coordination of sulfinate or SO2, Na⁺ pairing and carbonate were not modelled.
- **4CzIPN potentials are literature values,** not computed. Computed absolute potentials carry 0.2–0.3 V uncertainty.
- **The gauche-diene addition barrier is unmeasured** (reproducible ORCA failure). The E/Z precursor model assumes barrierless addition for both conformers.
- **Error scale:** r2SCAN-3c/SMD errors are several kJ mol⁻¹, so ratios from 2–7 kJ mol⁻¹ differences are uncertain by up to an order of magnitude.
- **Yields are not rate constants.** No detection limits are known.
- **No absolute configuration** is assigned to the Ph 1,2 stereocentre.
- **The two systems differ in solvent, base and light.** Only the solvent difference was tested.
- **Conformer sampling** was limited to the lowest few RDKit conformers per species.
