# Why alpha-carbonyl TEMPO alkoxyamines behave differently: a computational study of PI1–PI7

**Question.** What molecular factors account for the contrasting benzoate-substitution yields and electrochemical (CV) behavior of the seven α-carbonyl TEMPO-derived alkoxyamines S1–S7, across (1) the carbonyl function (secondary ketone, ester, methyl/butyl Weinreb amide, aldehyde, carboxylic acid), (2) the methyl-vs-butyl Weinreb-amide pair, and (3) the primary-vs-secondary ketone pair (retaining the limitation that S7's yield was measured under unmatched DCM screening conditions)?

**Answer in brief.** Oxidation itself does **not** differentiate the substrates: all seven radical cations form within a 0.10 eV window and carry their spin on the alkoxyamine unit, priming N–O/C–O cleavage. The yields are decided **after** oxidation — by how expensive it is to assemble the α-oxocarbenium ion (a ~28 kcal/mol span across the carbonyl series), by whether that cation exists at all (the aldehyde cation collapses to an acylium; the acid diverts through carboxylate/Kolbe chemistry), and by how strongly benzoate — always preferred over water by 26–30 kcal/mol — can trap it. The Weinreb methyl/butyl contrast is **not** thermodynamic (nearly identical cycles); the computed 3 kcal/mol capture penalty and flatter rotamer landscape of the butyl substrate point to steric/kinetic inhibition of trapping. The primary ketone S7 is harder to oxidize, pays +5 kcal/mol for its primary cation, and its radical dimerizes 15 kcal/mol more strongly than S1's.

---

## 1. Systems and experimental observations

Substrates S1–S7 share the TEMPO alkoxyamine motif `R–CH(–O–N(TMP))–C(=O)X` (TMP = 2,2,6,6-tetramethylpiperidyl); S7 is the primary analog `PhCO–CH2–O–N(TMP)`.

| substrate | carbonyl X | α-substituent | yield (data/system.json) | CV (MeCN, 250 mV/s, vs Fc/Fc+) |
|---|---|---|---|---|
| S1 | ketone PhCO | CH3 (secondary) | 82% isolated | quasi-reversible E1/2 = 0.86 V |
| S2 | ester CO2Me | CH3 (secondary) | 70% crude qNMR / 66% isolated | reversible E1/2 = 0.90 V |
| S3 | Weinreb amide | CH3 (secondary) | 44% isolated | largely reversible E1/2 = 0.87 V |
| S4 | Weinreb amide | n-Bu (secondary) | none detected | irreversible Ep/2 = 0.86 V |
| S5 | aldehyde | CH3 (secondary) | none detected | irreversible Ep/2 = 1.0 V + reverse-scan peak |
| S6 | carboxylic acid | CH3 (secondary) | none detected | irreversible Ep/2 = 1.1 V + reverse-scan peak |
| S7 | ketone PhCO | H (primary) | 12% crude qNMR + 10% SM (DCM screening) | reversible E1/2 = 0.95 V |

Electrolysis baseline: 0.3 mmol substrate, benzoic acid (3 equiv), 2,4,6-collidine (2 equiv), TBAPF6, H2O (50 µL), MeCN (3 mL), graphite/Pt, 15 mA, 13 F/mol. S7 was screened in DCM at 0.2 M with 1 equiv collidine and 6 F/mol — **not** matched to the MeCN baseline.

## 2. Computational methods

- **Structures.** RDKit 2025.09.5 (ETKDGv3, seed 20261211, MMFF94/UFF): 43 species — neutral substrates, radical cations S1c–S7c, α-carbonyl radicals R1–R7, oxocarbenium ions C1–C7, TEMPO nitroxide/oxoammonium, benzoate/benzoic acid, water, benzoate-trapped products P1–P7, water-capture adducts, carboxylate/carboxyl radical/Kolbe fragments, radical dimers D1/D5/D7.
- **Conformer search.** CREST 3.0.2 (GFN2-xTB, ALPB acetonitrile, ewin 6 kcal/mol, 8 threads) for S1–S7, R3, R4, and later C2/C5.
- **DFT.** ORCA 6.1.1, **B97-3c** (def2-mTZVP + D4), **CPCM(acetonitrile)**, Opt+Freq, MaxIter 200, 8 cores/16 GiB (large) or 4 cores/8 GiB (small). wB97X-3c was piloted and rejected (vDZP-ECP basis, slower COSX). 56 decks in the main wave + 8 follow-up jobs (below); every job is retained under `outputs/execution_jobs/`.
- **Analysis.** Gibbs energies (298.15 K) from the same frequencies; thermochemical cycles built from species Gibbs energies with an **atom-balance audit** of every cycle; redox calibration E_calc = ΔG_ox(eV) + b against the four E¹/₂ values; Boltzmann rotamer populations; O=C–Cα–O dihedrals, Cα–O/O–N bonds, Weinreb O···Cα distances; Mulliken spin localization.

**Corrections made during the audit.** (i) C2/C5 cation first-pass geometries were saddle points (two imaginary modes); CREST-assisted re-optimization gave true minima for C2 (−6.8 kcal/mol). (ii) C5 stayed a saddle from two independent starts — the true C₃H₅O⁺ minimum is the **propionyl acylium** (45.5 kcal/mol lower). (iii) C4/R4 were built with one CH₂ too many and the water-capture adducts as neutral hydroxy ketones; corrected species (C4fix, R4fix, H1w, H7w) were built and optimized, and the analysis now excludes any job whose composition does not match its species definition.

## 3. Results

### 3.1 Redox: oxidation is not the differentiator

ΔG_ox spans only 5.104–5.200 eV across S1–S7. Calibrated potentials (b = −4.246 V, RMSE **0.031 V** on S1/S2/S3/S7):

| substrate | ΔG_ox (eV) | E_calc (V) | experiment (V) | type |
|---|---|---|---|---|
| S1 | 5.104 | 0.858 | 0.86 | E1/2 (quasi-rev.) |
| S2 | 5.130 | 0.884 | 0.90 | E1/2 (rev.) |
| S3 | 5.166 | 0.920 | 0.87 | E1/2 (largely rev.) |
| S4 | 5.135 | 0.889 | 0.86 | Ep/2 (irrev.) |
| S5 | 5.200 | 0.954 | 1.0 | Ep/2 (irrev.) |
| S6 | 5.150 | 0.904 | 1.1 | Ep/2 (irrev.) |
| S7 | 5.164 | 0.918 | 0.95 | E1/2 (rev.) |

In every radical cation the Mulliken spin sits on the alkoxyamine: 0.641–0.665 on the piperidine N and 0.842–0.868 over the N–O–C fragment — the hole is staged for N–O/C–O cleavage, not carbonyl chemistry. (The α-carbonyl radicals R1–R7 instead carry spin 0.69–0.77 on Cα.)

### 3.2 What happens after oxidation: two fragmentation channels

Channel A: S·⁺ → **C⁺** (oxocarbenium) + TEMPO·  |  Channel B: S·⁺ → **R·** (α-carbonyl radical) + TEMPO⁺

| substrate | ΔG channel A (kcal/mol) | ΔG channel B (kcal/mol) |
|---|---|---|
| S1 | +18.7 | +7.5 |
| S2 | +29.5 | +8.3 |
| S3 | **+9.7** | +4.9 |
| S4 | **+10.6** | +6.1 |
| S5 | +38.2 † | **+3.1** |
| S6 | +30.9 | +7.4 |
| S7 | +23.7 | +8.9 |

† C5 is a saddle point (upper bound). Both C3⁺ and C4⁺ are stabilized by a bridged oxonium: the Weinreb methoxy oxygen binds Cα at 1.565/1.562 Å.

**Aldehyde (S5).** The formyl oxocarbenium is not a stationary point: two independent optimizations converged to saddles (imaginary modes −111/−78 cm⁻¹), while the propionyl acylium CH₃CH₂C≡O⁺ is a true minimum **45.5 kcal/mol lower**. The aldehyde cation therefore never survives to be trapped.

**Acid (S6).** Deprotonation vs benzoate/benzoic acid is nearly thermoneutral (+1.6 kcal/mol); the carboxylate then oxidizes at **4.59 eV** — 0.57 eV *before* the neutral substrate — decarboxylates exergonically (−7.3 kcal/mol), and the resulting alkoxyalkyl radical oxidizes at only **3.72 eV**. A Kolbe-type sequence replaces productive trapping, matching S6's irreversible CV with a follow-up peak.

### 3.3 Trapping: benzoate always beats water

Benzoate capture ΔG (C⁺ + PhCO₂⁻ → P): S1 −44.3, S2 −55.5, S3 −39.8, S4 −36.8, S5 −65.6 (saddle reference), S6 −57.0, S7 −51.0 kcal/mol. Water capture (protonated hydrates H1w/H7w): S1 −14.1, S7 −25.0 kcal/mol — benzoate is favored by **30.2** and **26.1 kcal/mol** respectively. Wherever C⁺ exists, the product-forming step is strongly downhill.

### 3.4 Conformations (Weinreb S3 vs S4)

Refined rotamers (Boltzmann, 298 K): **S3** 0/1.26/5.17/7.29 kcal/mol → populations 0.893/0.107/0.0001/0; **S4** 0/0.58/3.15/7.64 → 0.726/0.271/0.0035/0. The rotamer geometries are nearly identical (O=C–Cα–O dihedral −127° to −130°; Weinreb O···Cα 3.74–3.77 Å), so the landscape difference is in populations, not geometry.

### 3.5 Radical dimers

ΔG(R· + R· → D): R1 −42.5, R5 −39.7, R7 **−57.4** kcal/mol — the primary radical R7 dimerizes 14.9 kcal/mol more exergonically than R1.

## 4. Answers to the three questions

**Q1 — Carbonyl function.** The oxidation step is isoenergetic (§3.1); the selectivity is set by the post-oxidation thermochemistry (§3.2–3.3): oxocarbenium formation costs +9.7/+10.6 (Weinreb), +18.7 (ketone), +29.5 (ester), +30.9 (acid), +38.2 kcal/mol (aldehyde). The aldehyde cation rearranges to an acylium (−45.5 kcal/mol) and the acid diverts through carboxylate oxidation/decarboxylation — hence 0% for S5/S6 with irreversible CV and follow-up peaks. Within the productive series, yield tracks the cation-formation cost and cation stabilization: S1 82% (cheapest cation among the ketone series), S2 70% (costlier cation, but the strongest capture −55.5), S3 44% (easiest fragmentation, weakest capture −39.8).

**Q2 — Methyl vs butyl Weinreb (S3 vs S4).** No thermodynamic descriptor separates them: ΔG_ox 5.166 vs 5.135 eV, channel A +9.7 vs +10.6, channel B +4.9 vs +6.1, near-identical rotamer geometries. The computed differences are (i) S4's benzoate capture is 3.0 kcal/mol less favorable (steric cost of the butyl chain) and (ii) S4's rotamer landscape is flatter (27% secondary-rotamer population vs 11%). The 44%-vs-0% contrast is therefore attributed to **steric/kinetic inhibition of the trapping step** — consistent with S4's irreversible CV despite S3-like thermodynamics. (No transition states were computed; this is the least certain of the conclusions.)

**Q3 — Primary vs secondary ketone (S7 vs S1).** S7 is harder to oxidize (+0.060 eV; E_calc 0.918 vs 0.858 V; experiment 0.95 vs 0.86 V), its primary oxocarbenium costs +5.0 kcal/mol more (+23.7 vs +18.7), and R7 dimerizes 14.9 kcal/mol more exergonically than R1 — a more competitive radical side channel. Benzoate capture remains strong (−51.0) and beats water by 26 kcal/mol, so the low S7 yield reflects the redox/fragmentation cost plus dimerization, not trapping failure. S7's yield was measured only under DCM screening conditions (0.2 M, 1 equiv collidine, 6 F/mol), so the yield comparison with S1 is indicative, not strict.

## 5. Limitations

1. Single DFT level (B97-3c/def2-mTZVP + D4, CPCM(MeCN)); no higher-level check of the redox energies; calibration on four points (RMSE 0.031 V).
2. Thermodynamic cycles only — no transition states or rate models; yield statements are inferences from reaction free energies.
3. C5 (aldehyde oxocarbenium) is a saddle at this level; its +38.2 kcal/mol fragmentation energy is an upper bound.
4. S7c (−11 cm⁻¹) and high-energy rotamers S34/S4d (−12/−32 cm⁻¹) retain soft imaginary modes (negligible Boltzmann weight).
5. The original C4/R4 structures had an extra CH₂ and the water adducts were initially neutral; all reported S4/water numbers use the corrected species (C4fix, R4fix, H1w, H7w). Mis-built jobs are retained in `outputs/execution_jobs/` and excluded automatically by composition checking.
6. S4/S5/S6 CVs are irreversible (Ep/2 ≥ E1/2); only qualitative comparison is valid.
7. Yields differ in provenance (isolated vs crude qNMR; S7 under unmatched DCM conditions).
8. Mechanism space bounded by the predefined species set; cathode chemistry and TEMPO-mediated pathways were not modeled.

## 6. Reproducibility

- **Software:** ORCA 6.1.1; CREST 3.0.2 (GFN2-xTB); RDKit 2025.09.5; Python 3 analysis runtimes.
- **Settings:** B97-3c/CPCM(acetonitrile) Opt+Freq, MaxIter 200, 8/4 cores, maxcore 1800/2000 MiB; CREST ALPB(MeCN), ewin 6 kcal/mol; ETKDGv3 seed 20261211.
- **Pipeline:** `code/build_structures.py` → `code/prepare_orca_jobs.py` (decks in `outputs/execution_jobs/job_66b80ab1efd04bb89315d071bf1d8d15/outputs/orca_jobs/`) → native ORCA/CREST runs (registry `code/submissions.tsv`; all outputs under `outputs/execution_jobs/`) → `code/prepare_cation_fixes.py`, `code/build_fix_species.py` (corrections) → `code/parse_orca.py` → `code/analyze_results.py` → `outputs/analysis/derived.json` (+ `redox_table.csv`, `fragmentation_table.csv`, `conformer_table.csv`).
- **Machine-readable results:** `report/results.json` (schema `research-submission/v1-20261014`).

All native calculation evidence (input decks, ORCA stdout logs, CREST ensembles, collection manifests) is preserved at its original paths under `outputs/execution_jobs/`.
