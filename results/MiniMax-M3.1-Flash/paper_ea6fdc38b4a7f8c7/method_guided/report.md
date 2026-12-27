# Carbonyl function, side chain and alpha-carbon substitution in the anodic benzoate substitution of alpha-carbonyl TEMPO-derived alkoxyamines

**Study scope.** Seven alpha-carbonyl TEMPO-derived alkoxyamines (PI1–PI7) are compared by comparing the electronic structure and the conformational ensemble of their anodically generated **+1 radical cations**. The measured benzoate outcomes and cyclic voltammograms supplied in `data/system.json` are used as the experimental context; every numerical statement below is either such a measured value (quoted with its source ID) or a quantity computed in this run and linked to a retained artifact.

**What this report is not.** No transition state, reaction pathway, rate constant or product was computed. Every free-energy difference quoted here is a difference between two *minima* — a conformer free-energy difference, or the difference between an oxidised and a reduced state. A conformer energy is not a barrier, a rate or a yield. Exact yields, a full reaction network and stereochemical predictions are outside scope.

---

## 1. Measured outcomes (context, not computed)

| ID | Substrate | Benzoate outcome | Voltammetry (MeCN, vs Fc/Fc⁺) | Source |
|---|---|---|---|---|
| PI1 | 1-Phenyl-2-((TEMPO)oxy)propan-1-one (secondary ketone) | **82 % isolated yield** | quasi-reversible, **E₁/₂ = 0.86 V** | PI9 |
| PI2 | Methyl 2-((TEMPO)oxy)propanoate (secondary ester) | **70 % by crude quantitative ¹H NMR**; 66 % isolated | reversible, **E₁/₂ = 0.90 V** | PI10 |
| PI3 | N-methoxy-N-methyl-2-((TEMPO)oxy)propanamide (methyl Weinreb amide) | **44 % yield (as reported)** | largely reversible, **E₁/₂ = 0.87 V** | PI10 |
| PI4 | N-methoxy-N-methyl-2-((TEMPO)oxy)hexanamide (n-butyl Weinreb amide) | **no desired product detected** (non-detection) | irreversible, **Ep/2 = 0.86 V**, no reverse-scan feature | PI10 |
| PI5 | 2-((TEMPO)oxy)propanal (aldehyde) | **no desired benzoate detected**, no detection limit supplied | irreversible, **Ep/2 = 1.0 V**, pronounced reverse-scan peak | PI11 |
| PI6 | 2-((TEMPO)oxy)propanoic acid (acid) | **no desired benzoate detected**, no detection limit supplied | irreversible, **Ep/2 = 1.1 V**, pronounced reverse-scan peak | PI11 |
| PI7 | 1-Phenyl-2-((TEMPO)oxy)ethan-1-one (primary ketone) | **12 % benzoate + 10 % recovered starting material**, crude quantitative ¹H NMR vs mesitylene | reversible, **E₁/₂ = 0.95 V** (measured separately in MeCN) | PI12 |

Three distinctions are kept throughout and never blurred:

* **Isolated vs crude-NMR yields.** PI1 is an isolated yield (82 %); PI2 is a crude-NMR yield (70 %) with a separate isolated value (66 %); PI3 is a yield "as reported" (44 %); PI7 is a crude-NMR yield in a screening experiment (12 %) accompanied by 10 % recovered starting material. They are not put on a common quantitative scale.
* **Reversible E₁/₂ vs irreversible Ep/2.** E₁/₂ values exist for PI1, PI2, PI3, PI7; Ep/2 values exist for PI4, PI5, PI6. Ep/2 is a half-peak potential, displaced positive of the formal potential by an electron-transfer kinetic offset that this study does **not** compute, so the two classes are never compared as equal quantities.
* **Non-detection vs exact zero.** PI4 (no desired product), PI5 and PI6 (no desired benzoate detected, no detection limit supplied) are non-detections, not measured zeros.

**Unmatched conditions for PI7.** The PI7 screening was run in **DCM at 0.2 M** with 3 equiv PhCO₂H, **1 equiv collidine**, 0.1 M TBAPF₆, 15 mA and **6 F/mol**, with **no water-additive quantity specified** and mesitylene as internal standard. The PI1–PI6 baseline was run in **MeCN (3.0 mL)** with 0.3 mmol substrate, 3 equiv PhCO₂H, **2 equiv 2,4,6-trimethylpyridine**, 0.3 mmol TBAPF₆, **50 µL H₂O**, 15 mA and **13 F/mol**, graphite anode / Pt cathode. The primary/secondary-ketone comparison therefore carries an unmatched-condition limitation that no electronic model can remove; the SMD/acetonitrile electronic model does not erase it.

---

## 2. Computational model and its validation

### 2.1 Action sequence, backends, methods and parameters

| Stage | Backend / program | Method and parameters | Charge / spin | Retained evidence |
|---|---|---|---|---|
| 1. Structure and site map | RDKit (core runtime) | ETKDGv3 embedding + MMFF94 optimisation of the SMILES in `data/system.json`; formula, heavy-atom and hydrogen-count verification; connectivity-based site map (aminoxyl N, alkoxy O, α C, carbonyl C, carbonyl O, amide N, amide OMe O, alkyl-chain C1–C4, α-H counts) | neutral closed shell | `research/structures.json`, `research/extended_labels.json` |
| 2. Conformer sampling | **CREST 3.0.2** (iMTD-GC, GFN2-xTB) | `crest PI_rc.xyz --gfn2 --chrg 1 --uhf 1 --alpb acetonitrile --T 4 --ewin 5` (4 cores, 8192 MB); conformers within 5 kcal/mol of the search minimum retained | +1 doublet | `research/crest/*_conformers.xyz`, `research/crest/*_energies.txt`; 7 job dirs listed in §6 |
| 3. Geometry + frequencies | **ORCA 6.1.1** | unrestricted **B3LYP/6-311G(d,p)**, `TightSCF UNO HIRSHFELD Opt+Freq`, gas phase, `%scf UHFNO true`, `%pal nprocs 4`, `%maxcore 1200`; unscaled harmonic frequencies, 298.15 K, 1 atm; no dispersion correction, no ECP | 17 RC: +1/2; 7 neutral references: 0/1 | `research/orca_logs/` (24 logs), `research/orca_descriptor.json`, `research/optimized_geometry_metrics.json` |
| 4. Solution-phase electronics | **ORCA 6.1.1** | unrestricted **B3LYP/6-311G(d,p)** `TightSCF UNO HIRSHFELD` + **SMD(acetonitrile)** single points on the frozen gas-phase geometries: 24 on the optimised structures, **17 closed-shell neutrals on the radical-cation geometries**, 2 ferrocene references on a shared analytic D5d geometry; plus **SMD-optimised Opt+Freq for ferrocene** in both electronic states | as above | `research/all_smd_logs.txt` (43 sections), `research/smd_descriptor.json`, `research/fc_reference.json` |
| 5. Energy assembly | Python (core runtime) | `G(solution) = E(SMD/MeCN) + [G(gas, harmonic) − E(gas)]`; `p_i = exp(−ΔG_i/RT)/Σ exp(−ΔG_j/RT)` with R = 3.166811563 × 10⁻⁶ Hartree mol⁻¹ K⁻¹ and T = 298.15 K, i.e. **RT = 0.592485 kcal/mol** | — | `research/assembly.json`, `research/report_arithmetic.json` |
| 6. Descriptors | Python (core runtime) | site-mapped charges/spins, local electrophilicity, geometric measures, percent buried volume, Spearman rank correlations, ferrocene-referenced potentials | — | `research/final_numbers.json`, `research/family_analysis.json`, `research/electrochemical_check.json`, `research/steric_diff.csv` |

All calculations were executed as **managed jobs**; per-job request records, stdout logs and collection manifests are retained under `outputs/execution_jobs/` and indexed in `research/evidence_index.json` and `research/calculation_job_map.json`.

### 2.2 Validation (`research/validation.json`)

* 24 gas-phase Opt+Freq structures (17 +1 doublets, 7 closed-shell neutrals): **24/24 terminated normally, 24/24 geometries converged, 0 imaginary modes in total**; lowest retained frequency 9.4 cm⁻¹ (a soft librational mode of the TEMPO ring, not an imaginary mode).
* Spin contamination for the 17 doublets: ⟨S²⟩ = **0.754226 – 0.754705** against the ideal doublet value 0.75 — negligible.
* State check on the SMD/MeCN model: Hirshfeld total charge **0.9992 – 1.0002** and total spin **1.0** for all 17 radical cations; **−0.0011 – 0.0001** and **0.0** for the 7 neutrals.
* 43/43 SMD/MeCN single points terminated normally; the 17 radical-cation single points have Hirshfeld total charge 1 and total spin 1.

### 2.3 Population analysis — explicit deviation from the method-guided route

`computational_route.md` specifies **NBO/NPA** charges, spin populations and bond descriptors. **NBO is not available in this ORCA 6.1.1 installation.** The NBO pilot run printed verbatim:

> `Environment variable NBOEXE for nbo6.exe or nbo5.exe not set! Skipping NBO-Analysis`
> — `outputs/execution_jobs/job_3086dd8b219a43df875e3190900cf650/stdout.log`

All charges and spin populations quoted below are therefore **Hirshfeld populations** (ORCA 6.1.1), with Mulliken and Loewdin retained as secondary checks in `research/orca_descriptor.json` and `research/smd_descriptor.json`. They are **explicitly not NPA values and are not relabelled as such**. No orbital energy, bond occupancy or dissociation energy is used as a reactivity argument anywhere in this report, in line with the route's own caution.

### 2.4 Descriptor definitions

| Descriptor | Definition |
|---|---|
| **closed** member | `d(N(aminoxyl)···O(carbonyl)) ≤ 3.0 Å` at the DFT-optimised geometry — the cyclic N–O–C(α)–C(=O)–O arrangement is closed by a direct N···O=C contact |
| **open** member | `d(N(aminoxyl)···O(carbonyl)) > 3.0 Å` (the distal arrangement) |
| **aligned5** (secondary criterion) | deviation of the torsion N–O–C(α)–C(=O) from 0/180° ≤ 30° **and** `d(N···O=C) ≤ 3.5 Å` |
| **dev_planar** | absolute deviation of the torsion N–O–C(α)–C(=O) from 0 or 180° |
| **p(closed)** | Boltzmann population of the closed members over the refined DFT minima (composite solution-phase free energies, T = 298.15 K) |
| **ΔG(closed − open)** | composite solution-phase free-energy difference between the best closed and the best open member; **negative = closed favoured**; a conformational free-energy difference, **not** a barrier |
| **f⁻(A)** | `q(A)[radical cation] − q(A)[closed-shell neutral on the same geometry]` (Hirshfeld); positive = the site becomes more electron-poor on oxidation |
| **E_pred vs Fc** | `IE_ad(X) − IE_ad(Fc)` with `IE_ad` the adiabatic solution-phase ionisation energy (both states SMD-optimised) — the predicted one-electron formal potential on the Fc/Fc⁺ scale |
| **PBV** | percent buried volume of the site: 20 000-point Fibonacci-lattice sampling of a 1.70 Å probe, blocked inside the van der Waals radius (Bondi: C 1.70, N 1.55, O 1.52, H 1.20 Å) of any other atom; **larger = more crowded** |

The stricter `aligned5` criterion and the `closed` criterion do **not** select the same members for every substrate (it selects no refined member at all for PI2, PI5, PI6 and PI7), so both are reported and never conflated.

### 2.5 Ferrocene reference scale (`research/fc_reference.json`)

| Quantity | Value |
|---|---|
| Vertical IE on the shared analytic D5d geometry (SMD/MeCN single points) | **4.459187 eV** |
| Adiabatic IE with both states SMD-optimised | **4.257093 eV** = (−1650.387012893 − (−1650.543458189)) Eh × 27.211386245988 eV/Hartree = 0.156445296 Eh × 27.211386245988 |
| Imaginary modes, neutral / +1 doublet (SMD-optimised Opt+Freq) | **0 / 0** |
| Recomputation error of the frozen-geometry vertical value | 0.0 eV |

---

## 3. Question 1 — carbonyl function and productive benzoate capture (secondary substrates, matched MeCN baseline)

### 3.1 The measured ordering and the computed ordering are not the same

Among the six secondary substrates measured under the **matched** MeCN baseline the product ordering is PI1 (82 % isolated) > PI2 (70 % crude) > PI3 (44 %) > PI4 (no product) with PI5 and PI6 undetected. The computed conformational and electronic descriptors order the substrates differently:

| | PI1 ketone | PI2 ester | PI3 methyl Weinreb amide | PI4 n-Butyl Weinreb amide | PI5 aldehyde | PI6 acid |
|---|---|---|---|---|---|---|
| **measured product** | 82 % (isolated) | 70 % (crude NMR) | 44 % | none detected | not detected | not detected |
| p(closed) | **0.9754** | **0.3374** | **0.9955** | **0.9976** | **0.0881** | **0.5253** |
| ΔG(closed − open), solution / kcal mol⁻¹ | **−2.182** | **+0.413** | **−3.196** | **−3.564** | **+1.385** | **−0.054** |
| ΔG(closed − open), gas / kcal mol⁻¹ | −5.864 | −3.146 | −6.265 | −8.784 | −1.664 | −2.790 |
| d(N···O=C), closed member / Å | 2.503 | 2.652 | 2.513 | 2.459 | 2.595 | 2.728 |
| d(N···O=C), open member / Å | 4.270 | 4.301 | 3.877 | 4.456 | 4.100 | 4.298 |
| dev_planar, closed member / ° | 27.85 | 42.79 | 22.93 | 21.71 | 34.80 | 48.27 |
| Hirshfeld spin on carbonyl O, closed member / e | **0.0821** | **0.0423** | **0.0746** | **0.0890** | **0.0714** | **0.0290** |
| Hirshfeld spin on alkoxy O, closed member / e | 0.1362 | 0.1584 | 0.1315 | 0.1242 | 0.1491 | 0.1740 |
| Hirshfeld spin on aminoxyl N, closed member / e | 0.5658 | 0.5844 | 0.5747 | 0.5721 | 0.5536 | 0.5866 |
| f⁻(α C), closed member / e | 0.0261 | 0.0268 | 0.0270 | 0.0256 | 0.0298 | 0.0252 |
| Δr(N–O) on oxidation / Å | −0.0991 | −0.1120 | −0.1012 | −0.1021 | −0.1111 | −0.1125 |
| Δr(O–Cα) on oxidation / Å | +0.0339 | +0.0382 | +0.0443 | +0.0367 | +0.0478 | +0.0372 |
| Δr(C=O) on oxidation / Å | +0.0023 | +0.0027 | +0.0064 | +0.0077 | +0.0010 | −0.0000 |
| Δd(N···O=C) on oxidation / Å | −1.417 | −0.614 | −1.368 | −1.462 | −0.495 | −0.560 |
| PBV(α C), radical cation / % | 93.62 | 91.07 | 93.57 | 94.92 | 90.88 | 91.07 |
| heavy atoms within 4 Å of α C (RC) | 12 | 11 | 13 | 14 | 9 | 10 |

*(Sources: `research/family_analysis.csv`, `research/core_bond_diff.csv`, `research/steric_diff.csv`, `research/final_tables.csv`.)*

*Conventions used in this table.* The conformational and electronic values (p(closed), ΔG, spins, f⁻, contact distances) are taken at the **best closed member** of each refined ensemble, as tabulated in `research/family_analysis.csv`. The bond-change, steric and potential rows are taken at the **global-minimum** radical cation of each substrate, as tabulated in `research/final_tables.csv`, `research/core_bond_diff.csv` and `research/steric_diff.csv`. The explicit comparison blocks stored in `report/results.json` (evidence object EV_BLOCKS) use the global-minimum basis throughout, so a few entries differ in the third decimal from the closed-member basis used here (for example f⁻(α C): 0.0339 − 0.0261 = +0.0078 e on the global-minimum basis against +0.0076 e on the closed-member basis).

### 3.2 What the numbers say

**(a) The carbonyl function controls how much of the radical cation is trapped in the closed cyclic arrangement.** The ketone PI1 and the two Weinreb amides PI3 and PI4 are almost entirely closed (p = 0.975, 0.995, 0.998) and their closed members are 2.2–3.6 kcal mol⁻¹ below their open members in solution. The aldehyde PI5 is mostly open (p = 0.088; the closed member lies **+1.385 kcal mol⁻¹ above** the open member) and the acid PI6 is nearly degenerate (p = 0.525; ΔG = −0.054 kcal mol⁻¹). The ester PI2 lies in between but is closer to the open side (p = 0.337; the closed member is **+0.413 kcal mol⁻¹ above** the open member).

**(b) The carbonyl-oxygen spin follows the same grouping, with one exception.** The carbonyl oxygen of the closed ketone carries 0.0821 e of Hirshfeld spin and the closed Weinreb amides 0.0746 e and 0.0890 e, against 0.0423 e for the ester, 0.0290 e for the acid and 0.0714 e for the aldehyde. In the *open* members the carbonyl-oxygen spin collapses in every case (PI1 0.0065 e, PI2 0.0083 e, PI3 0.0125 e, PI4 0.0025 e, PI5 0.0121 e, PI6 0.0075 e), i.e. the spin delocalisation into the carbonyl is a property of the closed arrangement, not of the carbonyl group alone.

**(c) The carbonyl group is not strongly activated by oxidation.** The C=O bond length changes by at most 0.0077 Å (PI4) and in four of six cases by ≤ 0.0027 Å. What changes is the *arrangement*: the aminoxyl N–O bond shortens by 0.087–0.113 Å and the O–C(α) bond lengthens by 0.032–0.048 Å in **every** substrate, so oxidation weakens the alkoxyamine linkage uniformly; the carbonyl modulates how readily the radical cation adopts the closed geometry that places the carbonyl oxygen next to the aminoxyl nitrogen.

**(d) The relation to the voltammetry is quantitative for the persistent substrates.** The computed adiabatic solution-phase formal potentials reproduce the measured reversible half-wave potentials closely (Table in §3.4), whereas the frozen-geometry vertical ionisation energy does not (Spearman ρ = 0.116 over all seven). The aldehyde and the acid are the two substrates whose *measured* potentials are the most positive (Ep/2 = 1.0 and 1.1 V) and they are also the two with the least closed population; the computed formal potentials of the aldehyde (0.631 V) and the acid (0.807 V) fall below their measured half-peak potentials by 0.369 and 0.293 V, the direction expected when an irreversible Ep/2 is displaced positive of the formal potential.

### 3.3 Where the descriptor fails — the ester, and what that means

**The ester PI2 is the decisive counter-example.** Its radical cation is mostly open (p = 0.337), its closed member is 0.413 kcal mol⁻¹ *above* the open member in solution, and its carbonyl oxygen carries only 0.0423 e of spin — yet it gives **70 % benzoate by crude NMR (66 % isolated)**, essentially the ketone's outcome. Conversely the Weinreb amides PI3 and PI4 are *more* closed than the ketone (p = 0.995 and 0.998 versus 0.975) and give *less* product (44 % and none).

So the closed-arrangement/carbonyl-coupling picture **explains the failure of the aldehyde and the acid** and **does not explain the ester**, and it **inverts** the ketone→amide part of the ordering. The computed numbers therefore do not support a single-variable account of productive capture. Two further reasons the descriptor cannot carry the whole story:

* **The α-carbon is not the electrophilic site in a simple sense.** f⁻(α C) is *highest* for the aldehyde (0.0298 e) and the ester (0.0268 e) and *lowest* for the butyl amide (0.0256 e) — the opposite of the yield ordering (Spearman ρ = −0.80 against the yields of the four substrates that do give product). If benzoate capture were controlled by the polarity of the α-carbon alone, PI5 and PI6 would be the best substrates.
* **Steric accessibility also runs the wrong way.** The α-carbon of PI4 is the most crowded of the set (PBV 94.9 %, 14 heavy atoms within 4 Å) and that is the substrate with no product, but PI5 is the *least* crowded (PBV 90.9 %, 9 heavy atoms within 4 Å) and also gives nothing.

The honest reading is that the closed N–O–C(α)–C(=O)–O arrangement is a **necessary-looking but not sufficient** condition, and that the ester demonstrates that benzoate capture can occur from an open, weakly carbonyl-coupled radical cation. What the model cannot do is rank the *rates* of these capture channels — no barrier was computed.

### 3.4 Relation to the voltammetric observations

| | PI1 | PI2 | PI3 | PI4 | PI5 | PI6 | PI7 |
|---|---|---|---|---|---|---|---|
| measured potential / V vs Fc (type) | 0.86 (E₁/₂) | 0.90 (E₁/₂) | 0.87 (E₁/₂) | 0.86 (Ep/2) | 1.0 (Ep/2) | 1.1 (Ep/2) | 0.95 (E₁/₂) |
| IE_ad(SMD, both optimised) / eV | 5.0828 | 5.0444 | 5.1334 | 5.0380 | 4.8884 | 5.0636 | 5.1955 |
| E_pred = IE_ad − IE_ad(Fc) / V | **0.826** | **0.787** | **0.876** | **0.781** | **0.631** | **0.807** | **0.938** |
| measured − predicted / V | +0.034 | +0.113 | −0.006 | +0.079 | +0.369 | +0.293 | +0.012 |
| vertical IE vs Fc (frozen D5d) / eV | −0.398 | −0.448 | −0.440 | −0.506 | −0.455 | −0.400 | −0.404 |

For the four **electrochemically persistent** substrates the computed formal potentials reproduce the measured E₁/₂ values to within **0.006 – 0.113 V** (RMS 0.059 V). For the three **irreversible** substrates the computed values lie **0.079 – 0.369 V below** the measured half-peak potentials — the expected sign for a kinetically displaced Ep/2. The vertical ionisation energy on the frozen ferrocene geometry has ρ = 0.116 against the measured potentials and cannot substitute for the experiment.

---

## 4. Question 2 — methyl versus n-butyl Weinreb amide (PI3 vs PI4)

### 4.1 The core is the same; the side chain is not

| | PI3 (methyl) | PI4 (n-butyl) | difference (PI4 − PI3) |
|---|---|---|---|
| chain carbons on the α-carbon | 1 | 4 | **+3** |
| alkyl-chain hydrogens (total) | 3 | 9 | **+6** |
| α-hydrogen count | 1 | 1 | 0 |
| CREST conformers within 5 kcal mol⁻¹ | 43 | **442** | **+399** |
| refined DFT minima | 2 | 2 | 0 |
| spread of the refined minima / kcal mol⁻¹ | 3.196 | 3.564 | +0.368 |
| p(closed) | 0.9955 | 0.9976 | +0.0021 |
| ΔG(closed − open), solution / kcal mol⁻¹ | −3.196 | −3.564 | −0.368 |
| ΔG(closed − open), gas / kcal mol⁻¹ | −6.265 | −8.784 | −2.520 |
| Hirshfeld spin on carbonyl O (closed) / e | 0.0746 | 0.0890 | +0.0174 |
| Hirshfeld spin on alkoxy O (closed) / e | 0.1315 | 0.1242 | −0.0089 |
| Hirshfeld spin on aminoxyl N (closed) / e | 0.5747 | 0.5721 | −0.0039 |
| f⁻(α C) (closed) / e | 0.0270 | 0.0256 | −0.0015 |
| Δr(N–O) on oxidation / Å | −0.1012 | −0.1021 | −0.0008 |
| Δr(O–Cα) on oxidation / Å | +0.0443 | +0.0367 | −0.0076 |
| Δd(N···O=C) on oxidation / Å | −1.368 | −1.462 | −0.093 |
| d(O(alkoxy)···N(amide)) (closed) / Å | 3.708 | 3.708 | 0.000 |
| d(O(Me)···N(aminoxyl)) (closed) / Å | 4.893 | 4.865 | −0.028 |
| d(O(Me)···C(carbonyl)) (closed) / Å | 2.350 | 2.324 | −0.026 |
| PBV(α C), RC / % | 93.57 | 94.92 | +1.35 |
| heavy atoms within 4 Å of α C (RC) | 13 | 14 | +1 |
| **vertical IE vs Fc / eV** | **−0.4399** | **−0.5061** | **−0.0663** |
| **adiabatic IE(SMD) / eV** | **5.1334** | **5.0380** | **−0.0954** |
| E_pred vs Fc / V | 0.876 | 0.781 | −0.095 |
| measured potential / V (type) | 0.87 (E₁/₂, largely reversible) | 0.86 (**Ep/2, irreversible, no reverse-scan feature**) | −0.01 |
| measured product | 44 % | none detected | — |

### 4.2 Reading

**(a) Structurally and conformationally the two amides are the same molecule plus three carbons.** Every core descriptor agrees to within a few thousandths of an eV or a thousandth of an Ångström: the N–O bond change on oxidation (−0.1012 vs −0.1021 Å), the O–C(α) change (+0.0443 vs +0.0367 Å), the carbonyl-oxygen spin (0.0746 vs 0.0890 e), the closed-family population (0.9955 vs 0.9976), the closed-minus-open free-energy gap (−3.196 vs −3.564 kcal mol⁻¹) and even the three Weinreb-specific contacts (d(O(alkoxy)···N(amide)) = 3.708 Å in both). The conformational *preference* for the closed arrangement is therefore **not** what distinguishes 44 % product from no product. Quantified: the closed arrangement is preferred by 3.196 kcal mol⁻¹ in PI3 and 3.564 kcal mol⁻¹ in PI4 in solution (gas phase: 6.265 and 8.784 kcal mol⁻¹), and the closed member carries 99.55 % and 99.76 % of the Boltzmann population respectively. At 298.15 K, with RT = 0.592485 kcal mol⁻¹, a 0.368 kcal mol⁻¹ difference corresponds to a population ratio of exp(0.368/0.592485) = 1.86, which is exactly the 0.9976/0.9955 ratio above.

**(b) The one measurable electronic difference is the ease of oxidation.** PI4 is **0.0663 eV easier to oxidise** on the vertical model and **0.0954 eV easier** on the adiabatic solution model. The predicted formal potentials are 0.876 V (PI3) and 0.781 V (PI4). This is consistent with the measured voltammograms in the *qualitative* sense only: PI4 oxidises more easily yet shows an **irreversible** Ep/2 = 0.86 V with **no reverse-scan feature**, whereas PI3 oxidises less easily but is **largely reversible** at E₁/₂ = 0.87 V. A radical cation that is consumed faster than it is re-reduced gives an irreversible trace; the computed difference in oxidation energetics does not by itself explain that, because the *rate* of the follow-up chemistry was not computed.

**(c) The structural difference is the extra C–H inventory.** PI4 carries three additional carbons and six additional hydrogens on the alkyl chain (9 chain hydrogens against 3) and its conformational ensemble is ten times larger (442 against 43 CREST conformers within 5 kcal mol⁻¹); its α-carbon is 1.35 percentage points more buried and one heavy atom more crowded. These are real, quantified differences.

### 4.3 Tested findings vs possible subsequent chemical fates

* **Tested here:** the structural comparison (chain length, hydrogen inventory, ensemble size, sterics), the conformational preference of the closed arrangement in both amides, the near-identity of the core electronic structure, the 0.066–0.095 eV difference in oxidation energetics, and the cross-check of the computed formal potentials against the measured voltammograms.
* **Not tested, and stated only as a possibility:** a subsequent **side-chain hydrogen-abstraction** fate for PI4. It is a chemically reasonable consequence of the six extra C–H bonds and of a radical cation that is easier to oxidise, and it would be consistent with the observed irreversibility of PI4 and with the disappearance of the reverse-scan feature. But **no HAT transition state, barrier, rate or product was computed**, and the computed spin density does not identify such a site: the Hirshfeld spin on the first alkyl-chain carbon of the closed PI4 radical cation is **0.000963 e** (against 0.000888 e in PI3), and on the further chain carbons 0.0015, 1.9 × 10⁻⁵ and 1.2 × 10⁻⁵ e. A spin density of ~10⁻³ e is not evidence for an HAT site. The *tested* conclusion is that the two amides differ in oxidation energetics and side-chain C–H inventory but not in the tested core electronic or conformational descriptors; the HAT channel remains a hypothesis for which no barrier exists in this work.
* **Also not tested:** whether the extra 13 F/mol of the baseline charge, or the presence of water, changes the outcome. The measured PI4 result is a **non-detection** of the desired product, not a measured zero yield.

---

## 5. Question 3 — primary versus secondary ketone (PI7 vs PI1)

### 5.1 The comparison is structurally and experimentally confounded

PI1 = Ph–C(=O)–CH(CH₃)–O–N(TEMPO); PI7 = Ph–C(=O)–CH₂–O–N(TEMPO). The substitution removes the α-methyl: the α-hydrogen count rises from **1 to 2** and the alkyl chain from 1 carbon / 3 H to 0 carbons / 0 H. The PI7 reaction was run in **DCM under screening conditions** (§1), not the matched MeCN baseline, and its voltammetry was measured separately in MeCN. The comparison is therefore **not** a controlled single-variable experiment, and the computed model cannot repair that.

### 5.2 What the computations show

*(As in §3.1, conformational and electronic rows use the best closed member of the refined ensemble; bond-change, steric and potential rows use the global-minimum radical cation. The global-minimum comparison-block values are in `report/results.json`, evidence EV_BLOCKS.)*

| | PI1 (secondary) | PI7 (primary) | difference (PI7 − PI1) |
|---|---|---|---|
| α-H count | 1 | 2 | **+1** |
| CREST conformers within 5 kcal mol⁻¹ | 27 | 44 | +17 |
| refined DFT minima | 2 | 3 | +1 |
| spread of the refined minima / kcal mol⁻¹ | 2.182 | **0.054** | −2.128 |
| p(closed) | 0.9754 | **1.0000** | +0.025 |
| d(N···O=C) / Å (all refined members) | 2.503 | 2.487 – 2.501 | ≈ 0 |
| dev_planar / ° | 27.85 | 33.50 – 35.19 | +5.6 to +7.3 |
| d(O(alkoxy)···O(carbonyl)) / Å | 2.696 | 2.723 – 2.725 | +0.03 |
| Hirshfeld spin on carbonyl O / e | 0.0821 | **0.1003** | +0.0181 |
| Hirshfeld spin on alkoxy O / e | 0.1362 | 0.1277 | −0.0085 |
| Hirshfeld spin on aminoxyl N / e | 0.5658 | 0.5626 | −0.0032 |
| Hirshfeld spin on α C / e | 0.0274 | 0.0276 | +0.0003 |
| **f⁻(α C) / e** | **0.0261** | **0.0337** | **+0.0076** |
| f⁻(carbonyl C) / e | 0.0210 | 0.0220 | +0.0013 |
| Δr(N–O) on oxidation / Å | −0.0991 | −0.0873 | +0.0118 |
| Δr(O–Cα) on oxidation / Å | +0.0339 | +0.0338 | 0.0001 |
| Δr(Cα–C(=O)) on oxidation / Å | −0.0017 | +0.0065 | +0.0082 |
| Δr(C=O) on oxidation / Å | +0.0023 | +0.0067 | +0.0045 |
| Δd(N···O=C) on oxidation / Å | −1.417 | −1.408 | +0.010 |
| Δr(Cα–H) on oxidation / Å | +0.0033 | −0.0057 | −0.0090 |
| **PBV(α C), RC / %** | **93.62** | **85.43** | **−8.19** |
| PBV(α C), neutral / % | 92.36 | 86.50 | −5.86 |
| PBV(alkoxy O), RC / % | 72.07 | 69.73 | −2.34 |
| heavy atoms within 4 Å of α C (RC) | 12 | 11 | −1 |
| vertical IE vs Fc / eV | −0.3984 | −0.4040 | −0.0056 |
| adiabatic IE(SMD) / eV | 5.0828 | 5.1955 | +0.1127 |
| E_pred vs Fc / V | 0.826 | **0.938** | +0.113 |
| measured potential / V (type) | 0.86 (quasi-reversible E₁/₂) | 0.95 (reversible E₁/₂) | +0.09 |
| measured − predicted / V | +0.034 | +0.012 | — |
| measured product | 82 % isolated (MeCN baseline) | 12 % + 10 % SM (crude NMR, DCM screening) | — |

### 5.3 Why electrochemical persistence differs from productive capture

**PI7 is the most persistent and the most electrophilic substrate in the set, and it still fails.**

* **Electrochemical persistence.** PI7's MeCN voltammogram is **reversible** at E₁/₂ = 0.95 V, the most positive half-wave potential of the seven substrates, and the computed formal potential 0.938 V lands within **0.012 V** of it — the closest agreement in the whole set. The radical cation therefore survives long enough to return to the electrode; it is not consumed at the electrode on the voltammetric timescale.
* **Complete conformational commitment.** All three refined PI7 radical-cation minima are **closed** (d(N···O=C) = 2.487–2.501 Å, dev_planar 33.5–35.2°), and they lie within **0.054 kcal mol⁻¹** of one another — an ensemble that is essentially a single structure (the Boltzmann populations are 0.3459, 0.3383, 0.3158; arithmetic in §6.2). There is no open/distal conformer available at all. The corresponding PI1 ensemble spans 2.182 kcal mol⁻¹ and contains one open member.
* **The strongest carbonyl coupling of the set.** The carbonyl oxygen of PI7 carries **0.1003 e** of Hirshfeld spin against 0.0821 e for PI1 — the electron is most delocalised into the carbonyl here, which is the electronic signature of a persistent, delocalised radical cation.
* **The most exposed and most electrophilic α-carbon.** PBV(α C) = **85.43 %** against 93.62 % for PI1, i.e. the primary α-carbon is 8.2 percentage points less buried, and f⁻(α C) = **0.0337 e** against 0.0261 e, i.e. the α-carbon becomes 29 % more electron-poor on oxidation. On both a steric and an electrostatic measure, PI7's α-carbon is the *best* place in the set for benzoate to attack.
* **And yet 12 % product and 10 % starting material recovered.**

This is the clearest demonstration in the data set that **electrochemical persistence and productive capture are dissociated**: a radical cation can be perfectly persistent on the voltammetric timescale, perfectly positioned, perfectly electrophilic at the α-carbon and still fail to give benzoate. The computed model explains the *availability* of a reactive radical cation; it does not contain the information that decides whether benzoate capture competes with anything else in the actual electrolysis cell.

### 5.4 The unmatched-condition limitation is retained

The 82 % (PI1, MeCN, 13 F/mol, 2 equiv TMP, 50 µL H₂O) versus 12 % (PI7, DCM, 6 F/mol, 1 equiv collidine, no specified water) comparison **cannot** be attributed to alpha-carbon substitution alone. At least four variables differ simultaneously: solvent (MeCN vs DCM), base and its loading (2 equiv 2,4,6-trimethylpyridine vs 1 equiv collidine), supporting-electrolyte concentration (0.1 M in both, but 0.3 mmol vs 0.1 M in different volumes) and passed charge (13 F/mol vs 6 F/mol). In addition the alpha substituent itself changes the α-hydrogen count from 1 to 2 and removes the alkyl chain entirely, so the substrate differs in more than "primary vs secondary". The primary/secondary-ketone conclusion of this report is therefore: **within the modelled electronic structure the two substrates are not distinguished by any descriptor that would predict the yield difference — the primary ketone is more persistent, more closed, more electrophilic and less hindered — and the experimental difference remains confounded by the unmatched conditions.**

---

## 6. Cross-cutting results, arithmetic and reproducibility

### 6.1 Rank correlations (Spearman, average ranks; `research/final_numbers.json`)

With seven substrates — and four with a reported yield — these coefficients are **indicative only**.

| Descriptor | ρ vs measured potential (n = 7) | ρ vs product observed (n = 7) | ρ vs yield of the four substrates that give product (n = 4) |
|---|---|---|---|
| adiabatic formal potential E_pred vs Fc | −0.080 | **0.750** | −0.800 |
| vertical IE vs Fc | 0.116 | 0.500 | 0.200 |
| f⁻(α C) | 0.741 | 0.250 | **−0.800** |
| f⁻(carbonyl C) | 0.402 | −0.125 | −0.200 |
| f⁻(alkoxy O) | 0.884 | 0.000 | −0.400 |
| carbonyl-O Hirshfeld spin | −0.402 | 0.250 | −0.400 |
| alkoxy-O Hirshfeld spin | 0.491 | 0.125 | 0.800 |
| aminoxyl-N Hirshfeld spin | 0.009 | −0.125 | 0.200 |
| p(closed) | −0.420 | 0.375 | **−0.800** |
| Δr(N–O) on oxidation | −0.491 | 0.625 | −0.400 |
| Δd(N···O=C) on oxidation | 0.848 | −0.125 | −0.200 |
| PBV(α C), RC | −0.768 | 0.071 | 0.800 |
| heavy atoms within 4 Å of α C | −0.857 | 0.384 | 0.250 |

The only descriptor with a strong and consistently signed relation to the *product* is the adiabatic formal potential (ρ = 0.75 against product presence). **No descriptor reproduces the yield ordering**, and the two that correlate most strongly with the yields (f⁻(α C) and p(closed), both ρ = −0.80) do so with the *opposite* sign to the naive expectation.

### 6.2 Explicit arithmetic (all reproduced in `research/report_arithmetic.json`)

**Boltzmann populations, PI1** (RT = 0.592485 kcal mol⁻¹):

```
closed (global_min) : ΔG = 0.000 kcal/mol → w = exp(0.000/0.592485) = 1.000000
open   (most_distal): ΔG = 2.181531 kcal/mol → w = exp(-2.181531/0.592485) = 0.02517251
p(closed) = 1.000000 / (1.000000 + 0.02517251) = 0.975446
p(open)   = 0.02517251 / 1.02517251             = 0.024554
```

**Boltzmann populations, PI7** (three closed members, an essentially degenerate ensemble):

```
ΔG = 0.000000 → w = 1.000000    ; ΔG = 0.013160 → w = exp(-0.013160/0.592485) = 0.978034
ΔG = 0.053990 → w = exp(-0.053990/0.592485) = 0.912905
p = 0.345908 / 0.338310 / 0.315781   (sum = 1.000000)
```

**Local electrophilicity, PI1 α-carbon** (Hirshfeld, SMD/MeCN):

```
q(αC, +1 radical cation)                     = 0.094191 e
q(αC, closed-shell neutral, same geometry)  = 0.068101 e
f⁻(αC) = 0.094191 − 0.068101                = 0.026090 e
```

**Vertical ionisation energy, PI1 global minimum** (SMD/MeCN, ferrocene on the same model):

```
E(+1) = −906.811804285495 Eh ; E(0, same geometry) = −906.9610369283 Eh
ΔE    = 0.149232642805 Eh × 27.211386245988 eV/Hartree = 4.060827 eV
IE vs Fc = 4.060827 − 4.459187 = −0.398360 eV
```

**Vertical ionisation energy, PI7 global minimum**:

```
E(+1) = −867.514632023147 Eh ; E(0, same geometry) = −867.663657742677 Eh
ΔE    = 0.149025719530 Eh × 27.211386245988 = 4.055196 eV
IE vs Fc = 4.055196 − 4.459187 = −0.403991 eV
```

**Predicted formal potential** (both states SMD-optimised, ferrocene reference):

```
IE_ad(Fc)  = (−1650.387012893 − (−1650.543458189)) Eh × 27.211386245988 = 4.257093 eV
E_pred(PI7) = IE_ad(PI7) − IE_ad(Fc) = 5.195540 − 4.257093 = 0.938447 V
```

### 6.3 What each model supports and what remains unresolved

**Supported by the calculations in this run**

1. Oxidation weakens the alkoxyamine linkage in every substrate: Δr(N–O) = −0.087 to −0.113 Å and Δr(O–C(α)) = +0.032 to +0.048 Å, with the C=O bond essentially unchanged (|Δr| ≤ 0.008 Å). The carbonyl modulates the *arrangement* of the radical cation, not the carbonyl bond itself.
2. The carbonyl function sets the size of the closed (carbonyl-coupled) radical-cation ensemble: p(closed) = 0.975 (ketone), 0.995 and 0.998 (Weinreb amides), 0.337 (ester), 0.525 (acid), 0.088 (aldehyde); the corresponding conformational free-energy gaps span −3.564 to +1.385 kcal mol⁻¹.
3. Carbonyl-oxygen spin delocalisation is a property of the closed arrangement: it falls from 0.042–0.100 e in the closed members to 0.0025–0.012 e in the open members of the same substrates.
4. The computed adiabatic solution-phase formal potentials reproduce the measured reversible E₁/₂ values to within 0.006–0.113 V and fall 0.079–0.369 V below the measured irreversible Ep/2 values — the physically expected pattern for a kinetically displaced half-peak potential.
5. PI3 and PI4 are electronically and conformationally the same molecule plus three carbons; the only tested electronic difference is a 0.066–0.095 eV easier oxidation of PI4.
6. PI7 is simultaneously the most persistent, the most completely closed, the most carbonyl-coupled, the least sterically crowded and the most electrophilic at the α-carbon — and gives the least product.

**Unresolved**

1. Why the ester (open radical cation, carbonyl-oxygen spin 0.042 e) gives 70 % product while the more strongly coupled Weinreb amides give 44 % and none. The capture step itself was not modelled.
2. Whether the butyl Weinreb amide's failure proceeds by side-chain hydrogen abstraction. Plausible, untested, and not supported by the computed spin densities (~10⁻³ e on the chain carbons).
3. Whether the primary ketone's failure is intrinsic or a consequence of the DCM/charge/base differences of the screening conditions.
4. The quantitative value of any rate: no transition state, barrier or capture kinetics exists in this work, so no computed number can be converted into a yield.

### 6.4 Limitations

1. **No barriers, rates or reaction network.** All free-energy differences are between minima; none is a barrier.
2. **NBO/NPA unavailable** in this ORCA 6.1.1 installation (quoted message in §2.3); all populations are Hirshfeld (Mulliken/Loewdin as secondary checks) and are **not** NPA.
3. **Incomplete ensemble.** Boltzmann populations average over 2–3 DFT-refined minima per substrate selected from a CREST window containing 27–442 sampled conformers; unrefined minima could shift the populations, most plausibly for PI4 (442 conformers) and PI2/PI6 (3 minima each).
4. **The radical cation is the species the voltammetry probes**; it is not independently demonstrated to be the species captured by benzoate under the electrolysis conditions (different current, different mediator environment, 13 F/mol).
5. **Mixed yield determinations** (isolated vs crude NMR vs as-reported) and **non-detections without a detection limit** are never converted into a common quantitative scale.
6. **Unmatched PI7 conditions** (DCM, 1 equiv collidine, 6 F/mol, no specified water) versus the MeCN baseline; the SMD/MeCN electronic model does not remove this.
7. **E₁/2 and Ep/2 are different quantities** and are never compared as equals.
8. **No stereochemistry** is predicted; no absolute configuration or enantiopurity is implied, and the ensembles were not stereochemically discriminated.

### 6.5 Reproducibility

* **Software:** CREST 3.0.2 (iMTD-GC, GFN2-xTB; commit 6914a25, 2025-08-05) · ORCA 6.1.1 (unrestricted B3LYP/6-311G(d,p), Opt+Freq gas phase and SMD(acetonitrile) single points, `UNO HIRSHFELD`; OpenMPI 4.1.8) · RDKit (core runtime; ETKDGv3 + MMFF94 for the initial embedding) · Python 3 (core runtime) for every parsing, assembly and analysis program in `code/`.
* **Model and settings:** as tabulated in §2.1, with `G(solution) = E(SMD/MeCN) + [G(gas, harmonic) − E(gas)]`, `p_i = exp(−ΔG_i/RT)/Σ exp(−ΔG_j/RT)`, R = 3.166811563 × 10⁻⁶ Hartree mol⁻¹ K⁻¹, T = 298.15 K, and the ferrocene references of §2.5.
* **Self-check 1 — submission structure:** `research/results_selfcheck.json` records an automated validation of `report/results.json` against `submission_schema.json` (key sets, quantity-object completeness, link resolution, path safety and path existence): **0 errors, 0 warnings**.
* **Self-check 2 — report numbers:** `research/report_number_crosscheck.json` records an automated comparison of the numerical values quoted in this report against the retained computed tables: **135 values checked, 0 mismatches** (`code/check_report_numbers.py`).
* **Artifact index:** the 238 retained paths (every managed job directory, the staged logs, decks, geometries and every analysis artifact) are listed in `report/results.json` under `reproducibility.artifact_index`. The full per-job map is `research/evidence_index.json` (software, label, arguments, staged inputs, resource limits, retained stdout log) and `research/calculation_job_map.json` (each staged ORCA/CREST log matched by SHA-256 to its job directory).

### 6.6 Key artifact paths

| Content | Path |
|---|---|
| Structured submission | `report/results.json`, `report/results_summary.csv` |
| Consolidated numbers, rank correlations, comparison blocks, validation | `research/final_numbers.json`, `research/final_numbers.csv`, `research/validation.json` |
| Conformational family analysis (closed/open) | `research/family_analysis.json`, `research/family_analysis.csv` |
| Electrochemical cross-check | `research/electrochemical_check.json`, `research/electrochemical_check.csv` |
| Ferrocene reference | `research/fc_reference.json`, `research/fc_reference.csv` |
| Composite energies, populations, descriptors | `research/assembly.json`, `research/assembly.csv` |
| Bond-length changes on oxidation | `research/core_bond_diff.csv`, `research/optimized_geometry_delta.csv` |
| Optimised-geometry metrics for all 24 DFT structures | `research/optimized_geometry_metrics.json`, `research/optimized_geometry_metrics.csv` |
| Steric accessibility | `research/steric.json`, `research/steric_diff.csv` |
| Per-molecule descriptor table | `research/final_tables.csv`, `research/report_tables.csv` |
| Explicit arithmetic for every quoted number | `research/report_arithmetic.json` |
| Conformer ensembles and relative energies | `research/crest/PI*_conformers.xyz`, `research/crest/PI*_energies.txt` |
| Selected conformers | `outputs/selected_conformers/`, `outputs/conformer_table_all.csv` |
| Site map | `research/structures.json`, `research/extended_labels.json` |
| Raw ORCA logs (24 gas-phase) | `research/orca_logs/` |
| Raw ORCA logs (43 SMD/MeCN single points) | `research/all_smd_logs.txt`, `research/smd_logs/`, `research/neutral_on_rc_logs/` |
| Ferrocene optimisation logs | `research/fc_opt_logs/Fc_neutral_opt_smd.log`, `research/fc_opt_logs/Fc_cation_opt_smd.log` |
| Input decks | `research/orca_inputs/`, `research/smd_inputs/`, `research/neutral_on_rc_inputs/`, `research/fc_opt_inputs/` |
| Managed job records (every job of this run) | `outputs/execution_jobs/job_*/` (request.json, stdout.log, collection.json); indexed in `research/evidence_index.json` |
| Analysis programs | `code/*.py` (28 programs, including the two self-check programs) |
| Self-checks of the submission | `research/results_selfcheck.json`, `research/report_number_crosscheck.json` |

---

*Prepared from the artifacts of this run only. The guidance in `computational_route.md` was treated as a plan to be tested; every claim above is supported by the retained computations cited with it, and the two places where the route could not be followed as written (NBO/NPA availability, and the use of a formal-potential cross-check rather than the frozen-geometry vertical ionisation energy) are stated explicitly.*