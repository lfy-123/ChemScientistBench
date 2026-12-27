# Molecular factors behind the contrasting benzoate capture and electrochemistry of seven α-carbonyl TEMPO-derived alkoxyamines

All calculations were run as managed jobs (ORCA 6.1.1 native jobs; Python analyses through the
analysis runtime). Numbers quoted below are reproduced with their full arithmetic in
`outputs/final_numbers.json` (per substrate, per reaction) and tabulated in
`outputs/analysis/reaction_free_energies.csv`. Nothing here is a measured barrier, rate or
yield; the experimental values are those supplied in `data/system.json` (PI1–PI12) and are
re-stated in `research/notes/observed_outcomes.json`.

---

## 1. Direct answer

**The seven substrates do not differ in where the first electron goes, but in what happens to
the α-carbonyl carbocation that is unmasked when the N–O bond-assisted mesolytic C–O cleavage
occurs, and in which competing channel that cation (or its radical predecessor) is lost to.**

1. **Carbonyl functionality.** In every radical cation the unpaired electron sits on the
   aminoxyl N–O unit (Hirshfeld spin on N+O 0.694–0.761 e across all seven, with ≤ 0.024 e on
   the carbonyl and ≤ 0.038 e on the α-carbon), so the first oxidation is aminoxyl-centred
   throughout and the computed oxidation free
   energies span only 3.80 kcal mol⁻¹ (0.165 V) across the seven substrates
   (120.79 kcal mol⁻¹ for PI4 to 124.59 kcal mol⁻¹ for PI5). The differentiating quantity is
   the free energy of mesolytic cleavage of the radical cation to the α-carbonyl cation plus
   TEMPO, which spans **19.8 kcal mol⁻¹**: 7.94 (PI3, methyl Weinreb amide) < 14.37 (PI1, aryl
   ketone) ≈ 15.92 (PI4, butyl Weinreb amide) < 20.99 (PI7, primary aryl ketone) < 24.96 (PI2,
   methyl ester) < 26.05 (PI6, carboxylic acid) < 27.72 kcal mol⁻¹ (PI5, aldehyde). The
   functionality dependence is visible structurally: on cation formation the Cα–C(=O) bond
   contracts by 102 (PI1), 87 (PI2), 15 (PI3), 23 (PI4), 66 (PI5), 79 (PI6) and 96 mA (PI7),
   the α-carbon carries +0.12 to +0.22 e of Hirshfeld charge, and the carbonyl group (C+O)
   keeps a negative Hirshfeld charge only for the two Weinreb amides (−0.059 PI3, −0.136 PI4)
   while becoming positive for the ketones, aldehyde and acid (+0.126 to +0.196).
2. **Capture itself is not the discriminator.** Nucleophilic capture of every α-carbonyl cation
   by benzoate is strongly exergonic: −43.53 (PI3), −50.56 (PI1), −52.01 (PI4), −56.32 (PI7),
   −60.57 (PI2), −62.18 (PI6) and −63.77 kcal mol⁻¹ (PI5). The *net* transformation written with
   the stoichiometry of the real experiment, `S + PhCO2H → benzoate product + TEMPO-H`, is
   near-thermoneutral for all seven (−0.23 to −4.06 kcal mol⁻¹). The divergence is therefore a
   branching problem, not a thermodynamic dead end: the competing channel is
   collidine-mediated β-elimination to the enamide/vinyl carbonyl, which is 39.68 (PI3),
   46.82 (PI1), 52.81 (PI4), 57.54 (PI2), 58.95 (PI6) and 62.78 kcal mol⁻¹ (PI5) exergonic.
   Taking (capture − elimination) for the six substrates that have a β-H on the cationic
   carbon, five prefer capture (PI3 −3.84, PI1 −3.74, PI6 −3.23, PI2 −3.03, PI5 −0.99 kcal
   mol⁻¹) and **PI4 is the only one for which elimination is preferred (+0.80 kcal mol⁻¹)**.
   That sign change is the only computed discriminator that singles PI4 out from the three
   substrates that do give benzoate (PI1, PI2, PI3); it does not apply to PI5/PI6, which fail
   for a different reason (see §6).
3. **Methyl vs butyl Weinreb amide.** PI4's non-detection is *not* an oxidation-potential
   effect: its computed oxidation free energy is 2.29 kcal mol⁻¹ (0.099 V) *lower* than PI3's, and its
   reported half-peak potential (0.86 V, Ep/2) equals PI1's E1/2 numerically while being a
   different experimental quantity. Three quantitative differences carry the explanation:
   (a) mesolytic cleavage is 7.98 kcal mol⁻¹ harder for PI4 (15.92 vs 7.94); (b) the
   elimination channel becomes 13.12 kcal mol⁻¹ more exergonic (PI4 −52.81 vs PI3 −39.68),
   because the butyl chain allows an internal, conjugated enamide, flipping the
   capture/elimination balance from −3.84 to +0.80 kcal mol⁻¹; (c) conformationally, the butyl
   chain can bring a C–H to 2.14 Å from the aminoxyl oxygen at a C–H···O angle of 148.7°
   (86 % of the CREST GFN2-xTB/ALPB(MeCN) population has an H···O contact ≤ 2.6 Å), whereas
   the methyl analogue never exceeds 69.3° (20 % ≤ 2.6 Å) — i.e. only PI4 offers an
   intramolecular, near-linear HAT/PCET contact to its own aminoxyl. Consistently, HAT by
   TEMPO from the easiest butyl-chain C–H of the deoxygenated fragment is 8.23 kcal mol⁻¹
   easier than from the methyl analogue (equilibrium ratio ≈ 1 × 10⁶ at 298.15 K).
4. **Primary vs secondary.** The primary substrate PI7 is the *most* persistent radical cation
   (reversible E1/2 = 0.95 V) and yet gives the *least* product (12 % by crude ¹H NMR in a DCM
   screen), while PI1 (secondary, quasi-reversible E1/2 = 0.86 V) gives 82 % isolated. The
   computed difference is in the *unmasking* step, not the electron transfer: PI7's oxidation
   is only 0.50 kcal mol⁻¹ (0.022 V) harder than PI1's, but its mesolytic cleavage is
   6.62 kcal mol⁻¹ harder (20.99 vs 14.37) and the balanced isodesmic comparison
   `PI7_cation + RH_PI1 → PI1_cation + RH_PI7` gives **−9.31 kcal mol⁻¹**, i.e. the secondary
   cation is 9.31 kcal mol⁻¹ more stable than the primary one. A radical cation can therefore
   be fully reversible in CV (it survives the scan) and still fail to cleave productively. PI7
   also has no β-elimination channel (its cation carbon is a CH₂ with no β-H), so its 12 % is
   not explained by elimination and remains only partly accounted for.

**Unresolved:** no barrier, rate, yield or selectivity was computed, so the numbers above rank
and rationalise channels; they do not predict the observed percentages. PI5 and PI6 (no
detected product, highest computed barriers) and the origin of the extra reverse-scan CV peak
seen only for PI5/PI6 remain only partially explained — see §7.

---

## 2. Action sequence, software, method, conditions

| step | what was done | tool / backend | job ids | output |
|---|---|---|---|---|
| 1 | Build explicit-H 3-D structures (RDKit ETKDGv3 + MMFF94s) with declared charge/multiplicity and an atom-role contract | analysis runtime `core` (RDKit 2025.9.5) | `job_e05e65f3…`, `job_e1846b4a…`, `job_e1aaa69a…`, `job_14ba4849…`, `job_066521b5…` | `research/structures/*.xyz` (47) + `research/structures_extra|_ref|_ref2|_ref3/` (9+9+5+4), each with its `species_manifest*.json` |
| 2 | Correct stoichiometry defects found by a formula/electron-count audit (PI6 cation C₄H₆O₂⁺→C₃H₅O₂⁺; collidinium C₇→C₈H₁₂N⁺; RH_PI4 C₇→C₈H₁₇NO₂) and add TEMPO-free α-radicals | analysis runtime | `job_86432dd9…`, `job_accccfba…`, `job_a8f5271d…` | `research/structures_fix/` (1), `research/structures_fix2/` (9), `research/structures_fix3/` (7) |
| 3 | Geometry optimisation + analytic frequencies, one species per ORCA job (84 species) | ORCA 6.1.1 native, `! r2SCAN-3c [UKS] Opt Freq CPCM(acetonitrile) TightOpt TightSCF`, `%pal nprocs 4`, `%maxcore 2500` | 84 jobs (see `research/orca/logs/job_map.json`) | `research/orca/logs/*.orca.log` (one file per species, named by species id), per-job `outputs/execution_jobs/<job_id>/stdout.log` |
| 4 | Conformer ensembles of the intact substrates | CREST 3.0.2, GFN2-xTB / ALPB(acetonitrile), `--ewin 8.0` | PI3 `job_ad790586…`; PI4 `job_5421b682…` | `research/crest_out/PI3|PI4/` |
| 5 | Parse logs, assign chemical roles by graph matching, audit balance, compute isodesmic free energies, spin/charge and geometry descriptors | analysis runtime | `job_1ecdc653…` (reaction-analysis-v8) | `outputs/analysis/reaction_free_energies.csv`, `reaction_analysis.json`, `parse_issues.json` |
| 6 | Boltzmann contact analysis of the ETKDG and CREST ensembles | analysis runtime | `job_795458210…` (conformer-analysis-v5) | `outputs/analysis/conformer_analysis.json` |
| 7 | Displace along the one residual imaginary mode and re-optimise twice | analysis runtime + ORCA native | `job_a79cb800…`, `job_31962b7e…`, `job_4c53cbe4…` | `research/orca/redisc/` |
| 8 | Assemble every reported number with its stoichiometry and arithmetic | analysis runtime | `job_b56e50b8…` (report-numbers-v7) | `outputs/final_numbers.json` |
| 9 | Re-emit §8 as a self-checking arithmetic block: re-sum every printed term, re-derive every quoted difference, and carry each reaction's balance flags | analysis runtime | `job_d24ee942…` (report-arithmetic-v7) | `outputs/analysis/report_arithmetic_block.md` |

* **Temperature:** 298.15 K for all thermochemistry, Boltzmann weights and isodesmic comparisons.
* **Level of theory:** r2SCAN-3c composite (def2-mZVP-quality basis, HF-3c-like corrections) with
  the conductor-like polarisable continuum, ε = 36.763 (acetonitrile), on QM-optimised
  geometries with analytic harmonic frequencies. 84/84 species terminated normally and matched
  their declared charge and multiplicity; 82/84 have zero imaginary frequencies and two have a
  single small imaginary mode (Rfree_PI3_methyl −53.8 cm⁻¹; ferrocene −117.3 cm⁻¹, discussed
  in §7).
* **Standard state:** every reaction evaluated below is species-balanced with equal species
  counts on both sides, so the ORCA ideal-gas (1 atm) standard state cancels exactly. Charge-DOS
  is not corrected for the free energy of the electron; that is why all potentials are used
  relatively, anchored once on the measured PI1 E1/2 = 0.86 V. The anchor offset is −1.028 V,
  which is the size of the systematic error (mostly the omitted electron free energy plus the
  isolated-ion continuum-solvation error of the Fc/Fc⁺ pair, whose computed oxidation free
  energy is 79.79 kcal mol⁻¹ = 3.46 V).

---

## 3. Validation of identities, states, units and stationary points

* **Identity/site mapping.** The ORCA log prints the final geometry in the order of its input
  deck, and for 13 species that order differs from the order implied by the recorded SMILES
  (PI2_cation, PI3_cation, PI5, PI5_product, PI5_rad_alpha, PI5_radcat, PI7, PI7_cation,
  PI7_rad, PI7_radcat, Rfree_PI2, Rfree_PI3, Rfree_PI7). Chemical roles (carbonyl C/O, α-C,
  alkoxy O, TEMPO N, Weinreb N/OMe/NMe, aryl, alkyl chain) were therefore assigned by matching a
  bond-order-free, charge-free skeleton query onto a connectivity graph rebuilt from each logged
  geometry (`rdDetermineBonds.DetermineConnectivity`), and every mapped role was then checked
  against its expected element and against its expected bond length. All 82 non-metal mappings
  passed and 0 role geometries were implausible; the two metal-placeholder species (ferrocene,
  ferrocenium, SMILES `[Fe]`) were skipped as role mappings by design and enter only as Gibbs
  energies. The audit is `role_mapping_audit` and `role_geometry_check` in
  `reaction_analysis.json`, with the skip list in `parse_issues.json → issues`.
  This step matters: an earlier role assignment that assumed AddHs ordering produced a
  spurious "spin on the aldehyde carbonyl" for PI5 and a spurious "hole on the aryl ring" for
  PI7; both artefacts disappear once the mapping is done by graph matching (PI5 N+O spin 0.743,
  carbonyl 0.002; PI7 N+O 0.694, carbonyl 0.024).
* **Charge and spin** are declared per species in the decks and verified from the log
  (`Total Charge`, `Multiplicity`) and from the formula/electron-count audit; the 84 species
  span (q, 2S+1) = (0,1) ×38, (0,2) ×25, (+1,1) ×11, (+1,2) ×8, (−1,1) ×2.
* **Balance.** Nine reaction definitions were applied to the seven substrates, giving 62
  computed per-substrate free energies (the 63rd slot, PI7 β-elimination, is undefined because
  PI7's cation carbon carries no β-H). All 62 plus the seven net-capture reactions (one per
  substrate) and the two α-radical decarbonylation/decarboxylation reactions were audited for
  heavy-atom and charge balance from the species formulas; 0 unbalanced reactions
  (`n_unbalanced_or_failed_reactions = 0`), and the 14 chain-position BDE/HAT reactions carry
  their own balance objects (`chain_position_series[*].balance_bde`/`balance_hat`), all
  balanced. The PI6-versus-benzoic-acid proton transfer is balanced too
  (`carboxyl_acidity.balance`). Only the Fc/Fc⁺ reference pair is not formula-audited, because
  both species carry the placeholder SMILES `[Fe]` and only their Gibbs energies are used (as
  the zero of the potential scale). The only charge imbalance anywhere is the deliberate
  +1 of the oxidation step (one electron removed, its free energy not computed), which is
  flagged as an allowed Δq = +1 rather than hidden.
* **Units.** Free energies in kcal mol⁻¹ (1 Eh = 627.5094740631 kcal mol⁻¹), lengths in Å,
  potentials in V vs Fc/Fc⁺ (1 V = 23.0605 kcal mol⁻¹ for a one-electron step), populations
  dimensionless, temperatures in K.
* **Stationary points.** 82/84 are true minima (zero imaginary modes). The two exceptions are
  reported as such and treated as follows: ferrocene's −117.3 cm⁻¹ mode is a low-frequency
  Cp-ring libration of the eclipsed reference and only shifts the anchor; Rfree_PI3_methyl's
  −53.8 cm⁻¹ mode was pursued by displacing the geometry ±0.15 Å RMS along that normal mode and
  re-optimising (`job_31962b7e…`, −59.4 cm⁻¹; `job_4c53cbe4…`, −37.8 cm⁻¹). Both re-optimisations
  returned to a stationary point that still carries one small imaginary mode, i.e. this species
  sits on a very flat, nearly degenerate region rather than a clean minimum. Its use is confined
  to the secondary chain-position comparison, where the effect of a ~0.5 kcal mol⁻¹ anharmonic
  error cannot change the 8.2 kcal mol⁻¹ conclusion.

---

## 4. Important intermediate results

### 4.1 Oxidation is aminoxyl-centred for all seven

| | PI1 | PI2 | PI3 | PI4 | PI5 | PI6 | PI7 |
|---|---|---|---|---|---|---|---|
| Hirshfeld spin on N+O of the radical cation (e) | 0.750 | 0.757 | 0.761 | 0.760 | 0.743 | 0.754 | 0.694 |
| spin on C=O (e) | 0.003 | 0.004 | 0.005 | 0.007 | 0.002 | 0.004 | 0.024 |
| spin on α-C (e) | 0.025 | 0.024 | 0.023 | 0.023 | 0.029 | 0.025 | 0.038 |
| N–O bond, substrate → radical cation (Å) | 1.453→1.340 | 1.457→1.341 | 1.456→1.338 | 1.453→1.336 | 1.457→1.342 | 1.455→1.342 | 1.451→1.349 |
| Cα–O(alkoxy), substrate → radical cation (mÅ) | +53.5 | +42.7 | +49.6 | +53.9 | +57.1 | +46.6 | +53.5 |

Removing one electron shortens N–O by 0.102–0.118 Å and lengthens Cα–O by 43–57 mÅ in every
case: the radical cation is a TEMPO-like aminoxyl radical π-system with a weakened C–O bond, i.e.
it is already primed for mesolytic cleavage. This is why no carbonyl-specific signature appears in
the oxidation step. The per-substrate substrate/radical-cation/cation lengths and their signed
differences are tabulated in `outputs/analysis/geometry_deltas.json` (job `job_a951c91b…`), where
a positive sign means the later state is longer.

### 4.2 Computed oxidation energies vs measured potentials

| | PI1 | PI2 | PI3 | PI4 | PI5 | PI6 | PI7 |
|---|---|---|---|---|---|---|---|
| computed ΔG_ox (kcal mol⁻¹, e⁻ excluded) | 123.33 | 123.67 | 123.08 | 120.79 | 124.59 | 124.13 | 123.83 |
| computed E_rel vs computed Fc/Fc⁺ (V) | 1.888 | 1.903 | 1.877 | 1.778 | 1.942 | 1.923 | 1.910 |
| anchored E (V) = E_rel − 1.028 V | 0.860 | 0.875 | 0.849 | 0.750 | 0.914 | 0.894 | 0.882 |
| measured (V) | 0.86 E1/2 | 0.90 E1/2 | 0.87 E1/2 | 0.86 Ep/2 | 1.00 Ep/2 | 1.10 Ep/2 | 0.95 E1/2 |
| anchored − measured (V) | 0.000 | −0.025 | −0.021 | −0.110 | −0.086 | −0.206 | −0.068 |

Spearman ρ = 0.901 over the seven, mean absolute deviation 0.074 V. The ordering is reproduced
(the aldehyde and acid are computed hardest to oxidise, the butyl amide easiest), but the
*spread* is far too small (0.165 V computed vs 0.24 V measured) and PI4 is placed 0.11 V too
low. A computed oxidation ordering of this quality can support "the carbonyl does not
differentiate the first electron transfer"; it cannot support a per-substrate potential
prediction, and E1/2 (reversible) and Ep/2 (irreversible) are not interchangeable quantities.

### 4.3 The branching that does differentiate

| kcal mol⁻¹ | PI1 | PI2 | PI3 | PI4 | PI5 | PI6 | PI7 |
|---|---|---|---|---|---|---|---|
| R⁺• → R⁺ + TEMPO• | 14.37 | 24.96 | 7.94 | 15.92 | 27.72 | 26.05 | 20.99 |
| R⁺• → R• + TEMPO=O⁺ | 0.00 | 2.54 | 3.62 | 4.00 | −1.40 | 2.26 | 4.07 |
| R⁺ + PhCOO⁻ → benzoate | −50.56 | −60.57 | −43.53 | −52.01 | −63.77 | −62.18 | −56.32 |
| R⁺ + collidine → alkene + collidinium | −46.82 | −57.54 | −39.68 | −52.81 | −62.78 | −58.95 | n/a |
| capture − elimination | −3.74 | −3.03 | −3.84 | **+0.80** | −0.99 | −3.23 | n/a |
| R⁺ + propane → R–H + iPr⁺ | −12.80 | −23.07 | −4.95 | −13.29 | −26.51 | −25.07 | −22.11 |
| R–H + TEMPO• → R• + TEMPO–H (α-C–H) | 22.89 | 25.10 | 25.08 | 25.83 | 21.84 | 25.73 | 29.64 |
| R⁺• + collidine → R• + collidinium | −20.73 | −16.47 | −11.54 | −10.53 | −25.21 | −18.21 | −18.70 |
| observed yield | 82 % iso | 66 % iso (70 % crude) | 44 % | none detected | none detected | none detected | 12 % crude (DCM) |

Two features deserve emphasis. First, for every cation that can eliminate, that cation is
*both* a good electrophile and a good source of alkene, and the two channels are within
4 kcal mol⁻¹ of each other — so the product outcome is decided by a fine balance, not by one
channel being impossible. Second, PI4 is the only substrate where the balance tips towards
elimination (by 0.80 kcal mol⁻¹), and among the substrates that have a β-H it is the only one
for which no benzoate was detected while its first oxidation is still an ordinary irreversible
Ep/2 wave at 0.86 V.

### 4.4 The Net reaction is near-thermoneutral for everyone

`S + PhCO2H → benzoate product + TEMPO-H` (heavy-atom and charge balanced for all seven):

PI1 −1.62, PI2 −0.70, PI3 −1.28, PI4 −4.06, PI5 −0.23, PI6 −0.77, PI7 −0.26 kcal mol⁻¹.

This bookkeeping reaction (the aminoxyl leaves as the hydroxylamine) shows that no substrate is
thermodynamically barred from giving the benzoate. The observed pattern — 82 % isolated (PI1),
66 % isolated / 70 % crude (PI2), 44 % (PI3), no desired product detected (PI4, PI5, PI6, with
no detection limit supplied) and 12 % crude under different conditions (PI7) — must therefore
come from the kinetics and branching of competing channels, which is exactly what a set of
equilibrium free energies can bound but not predict.

---

## 5. Why the methyl Weinreb amide gives product (44 %) and the butyl one does not (none detected)

**Electronic comparison (identical functional group).** Both radical cations are aminoxyl-centred
(0.761 vs 0.760 e on N+O). The cations differ markedly in how the amide responds to the
positive charge:

| | PI3 substrate | PI3 cation | PI4 substrate | PI4 cation |
|---|---|---|---|---|
| C(=O)–N (Å) | 1.360 | 1.400 | 1.369 | 1.352 |
| N–O(OMe) (Å) | 1.402 | **1.509** | 1.409 | 1.395 |
| O(=C)···O(OMe) (Å) | 3.506 | **3.271** | 3.481 | 3.481 |
| amide N out-of-plane (Å) | 0.168 | **0.435** | 0.250 | 0.179 |
| Hirshfeld charge on amide N | +0.007 | +0.023 | −0.004 | +0.029 |

The methyl-amide cation pyramidalises its nitrogen (0.17 → 0.43 Å), lengthens N–O by 0.107 Å
and closes the two oxygens from 3.51 to 3.27 Å — it can reorganise. The butyl-amide cation does
none of these things (N–O 1.409→1.395 Å, O···O unchanged); instead its C(=O)–N bond shortens and
its α-carbon is by far the most crowded of the series (10 heavy atoms within 4.5 Å of the
α-carbon, versus 7 for PI3, 6 for PI1, 5 for PI2/PI7, 4 for PI6, 3 for PI5). So the butyl cation
is both harder to reach (mesolytic ΔG 15.92 vs 7.94 kcal mol⁻¹, +7.98) and, once reached, sits in
a geometry whose only low-energy outlet is loss of the butyl β-H to the conjugated enamide
(elimination 13.12 kcal mol⁻¹ more exergonic than for PI3), which flips the capture/elimination
preference from −3.84 to +0.80 kcal mol⁻¹. Note that the same comparison in terms of
electrophilicity points the other way (capture is 8.48 kcal mol⁻¹ *more* exergonic for PI4), so
the non-detection is a competition effect, not a "worse cation" effect.

**Conformational comparison (the requested quantification).** Two independent ensembles of the
*intact* substrates, measuring the shortest alkyl C–H···O(aminoxyl) contact and its C–H···O
angle (a geometric accessibility criterion, not a barrier):

| ensemble | PI1 | PI2 | PI3 | PI4 | PI5 | PI6 | PI7 |
|---|---|---|---|---|---|---|---|
| ETKDG/MMFF94s conformers | 359 | 368 | 386 | 400 | 379 | 358 | 345 |
| ETKDG: shortest chain H···O (Å) | 2.571 | 2.597 | 2.552 | 2.408 | 2.586 | 2.578 | – (no chain) |
| ETKDG: angle at that contact (°) | 24.8 | 58.7 | 53.9 | 75.5 | 69.7 | 57.4 | – |
| CREST GFN2-xTB/ALPB(MeCN) conformers | – | – | 166 | 914 | – | – | – |
| CREST: shortest chain H···O (Å) | – | – | 2.518 | **2.142** | – | – | – |
| CREST: Boltzmann mean H···O (Å) | – | – | 2.639 | 2.527 | – | – | – |
| CREST: population with H···O ≤ 2.6 Å | – | – | 0.198 | **0.859** | – | – | – |
| CREST: angle at closest contact (°) | – | – | 69.3 | **148.7** | – | – | – |

The butyl chain explores 5.5× more unique conformers than the methyl (914 vs 166 in the same
8 kcal mol⁻¹ window), puts a chain C–H within 2.6 Å of its own aminoxyl oxygen in 86 % of the
Boltzmann population (versus 20 %), and is the only one of the two that reaches a near-linear
C–H···O approach (148.7° vs 69.3°). Neither reaches the strict HAT-competent cut-off used here
(d ≤ 2.8 Å **and** angle ≥ 150°): PI4 sits just below it. The honest statement is therefore
that PI4 has a geometrically *accessible* intramolecular contact and PI3 does not, at the
threshold of HAT competence — an additional unproductive channel unique to PI4, not a
demonstrated HAT.

**Supporting thermodynamics for that channel.** For the deoxygenated fragments (i.e. after C–O
cleavage, when the aminoxyl is free to abstract a C–H), HAT by TEMPO:

| radical position | α-C2 (2°) | β-C3 (2°) | γ-C4 (2°) | δ-C5 (2°) | ε-C6 (1°) | PI3 α-Me (1°) | PI1 α-Me (1°) |
|---|---|---|---|---|---|---|---|
| ΔG_HAT (kcal mol⁻¹) | 25.83 | 31.39 | 30.50 | 30.37 | 33.28 | 34.06 | 33.80 |
| ΔG(C–H BDE vs ethane) | −6.05 | −0.49 | −1.38 | −1.50 | +1.41 | +2.19 | +1.93 |

Every secondary chain position of the butyl fragment is 2.7–3.7 kcal mol⁻¹ easier to abstract
than the methyl of the methyl-amide fragment, and the α-C–H is 8.23 kcal mol⁻¹ easier
(equilibrium ratio exp(8.23/0.5925) ≈ 1.1 × 10⁶ at 298.15 K). This is a thermodynamic
preference of an HAT equilibrium, not a rate ratio, and it applies to the fragment rather than
to the intact alkoxyamine.

---

## 6. Primary vs secondary: persistence is not capture

PI7 (primary, R = H on the α-carbon) shows a **reversible** E1/2 at 0.95 V yet only 12 % benzoate
by crude ¹H NMR, in a DCM optimisation screen with 10 % starting material recovered. PI1
(secondary) shows a quasi-reversible E1/2 at 0.86 V and gives 82 % isolated product. The computed
contrast localises the difference in the step *after* electron transfer:

* oxidation: PI7 123.83 vs PI1 123.33 kcal mol⁻¹ → PI7 harder by 0.50 kcal mol⁻¹ (0.022 V);
  measured difference 0.09 V, same sign;
* mesolytic cleavage: PI7 20.99 vs PI1 14.37 kcal mol⁻¹ → PI7 harder by 6.62 kcal mol⁻¹;
* balanced isodesmic cation comparison `PI7_cation + RH_PI1 → PI1_cation + RH_PI7`:
  **−9.31 kcal mol⁻¹**, so the secondary cation is 9.31 kcal mol⁻¹ more stable;
* hydride-affinity isodesmic `R⁺ + propane → R–H + iPr⁺`: PI7 −22.11 vs PI1 −12.80 kcal mol⁻¹,
  the same conclusion from an independent reference reaction;
* PI7's cation has no β-H on the cationic carbon (it is a CH₂ flanked by C=O), so the
  β-elimination channel that dominates for the secondary substrates does not exist for PI7.

So a reversible voltammetric wave reports that the radical cation survives the scan
(250 mV/s, 0 → positive → 0 V) on the CV timescale; it says nothing about whether that radical
cation goes on to cleave, and PI7 is the clearest demonstration that the two are decoupled. With
no β-H and a 9.3 kcal mol⁻¹ less stable cation, PI7 has to rely on direct capture of a cation
that is harder to form — consistent with 12 % instead of 82 %.

PI5 and PI6 (both secondary) illustrate the other end: they have the two highest mesolytic
barriers (27.72 and 26.05 kcal mol⁻¹) and the most acidic/hydridic α-C–H
(ΔG_HAT by TEMPO 21.84 and 25.73; ΔG_deprot. by collidine −25.21 and −18.21 kcal mol⁻¹), so the
radical cation is more likely to lose a proton than to cleave. Two further computed facts are
specific to them:

* **PI6 is largely deprotonated under the reaction conditions.** `PI6 + PhCOO⁻ → PI6-carboxylate + PhCOOH`
  is +0.45 kcal mol⁻¹, i.e. the carboxylic acid is almost exactly as acidic as benzoic acid, so
  with 3 equivalents of PhCO₂H and 2 equivalents of collidine a large fraction of PI6 is the
  carboxylate. The carboxylate's own oxidation was not computed (see §7).
* **The acid's α-radical can decarboxylate.** `Rfree_PI6 → CH₃CH₂• + CO₂` is −4.30 kcal mol⁻¹,
  whereas the aldehyde's `Rfree_PI5 → CH₃CH₂• + CO` is +10.20 kcal mol⁻¹. Decarboxylation is thus
  an exergonic unproductive fate available to PI6 and not to PI5.
* The extra reverse-scan CV feature reported for PI5 and PI6 (and absent for PI4) is consistent
  with a follow-up redox-active species produced after the first oxidation, but the computed
  quantities do not separate PI5/PI6 from PI1 (whose deprotonation is also strongly favourable,
  −20.73 kcal mol⁻¹) — so the microscopic origin of that feature is not settled here.

---

## 7. Limitations and what remains unresolved

1. **No barriers, rates or yields were computed.** Every quantity is an equilibrium free energy,
   a spin/charge population or a geometric criterion. Ranking channels is legitimate; predicting
   82 % vs 44 % is not.
2. **Absolute ion energies carry large systematic error.** Mesolytic and capture reactions
   separate charge. The 3.46 V offset needed to align the computed Fc/Fc⁺ couple shows the size
   of the systematic error; only differences within the series (same charge type, same
   stoichiometry) are used.
3. **One conformer per species for the DFT thermochemistry**, with the conformer ensembles
   confined to force-field (MMFF94s) and GFN2-xTB/ALPB levels. A different DFT conformer could
   change a few kcal mol⁻¹, which matters for the 0.80 kcal mol⁻¹ capture/elimination difference
   of PI4 — that particular number should be read as "the sign flips", not as "0.8 kcal mol⁻¹".
4. **Nondetection is not zero yield.** No detection limit is supplied for PI4, PI5 or PI6, so
   "no desired product detected" is reported as such and never as 0 %.
5. **PI7's yield is not comparable with the others.** 12 % is a crude ¹H NMR value from a DCM
   optimisation screen (0.2 M, 1 eq collidine, 6 F/mol, no specified water additive), whereas
   PI1–PI6 use the MeCN baseline (13 F/mol, 2 eq collidine, 50 µL water). The comparison in §6 is
   mechanistic, not quantitative, and the unmatched conditions cannot be corrected for here.
6. **Counterions, ion pairs and explicit solvent are absent** (continuum only); the actual
   redox mediator (TEMPO/oxoammonium vs electrode) and the base (collidine) are modelled as
   isolated species. Proton transfers to collidine are therefore upper-bound estimates of
   base-assisted steps.
7. **PI6-carboxylate oxidation and the PI5/PI6 reverse-scan species were not computed**, and the
   mechanism behind the extra reverse-scan peak is unresolved.
8. **Rfree_PI3_methyl is a flat saddle, not a clean minimum** (−53.8 cm⁻¹; two re-optimisations
   from ±0.15 Å displacements along that mode returned −59.4 and −37.8 cm⁻¹). Its use is
   restricted to the chain-position comparison where the conclusion margin is 8.2 kcal mol⁻¹.
9. **The intramolecular HAT hypothesis for PI4 is geometric plus thermodynamic, not demonstrated.**
   No transition state for intramolecular HAT was located, and the strict HAT-competence
   cut-off is not met by any conformer of any substrate.
10. **Ferrocene's reference geometry** has one small imaginary mode (−117.3 cm⁻¹, Cp libration);
    it enters only as the zero of the potential scale, which is then re-anchored on PI1 anyway.

---

## 8. Stoichiometric expressions and arithmetic

Every free energy below is the ORCA `Final Gibbs free energy` at 298.15 K in Eh, converted
with 1 Eh = 627.5094740631 kcal mol⁻¹. The machine-readable source of the whole section is
`outputs/analysis/reaction_analysis.json → reaction_audit` (species lists, Eh expression,
kcal value, balance audit), reproduced as
`outputs/final_numbers.json → stoichiometry_and_arithmetic`, and the block below is generated
verbatim by `code/14_emit_arithmetic.py` (job `job_d24ee942…`, report-arithmetic-v7) into
`outputs/analysis/report_arithmetic_block.md`. That generator re-sums every printed term and
refuses to emit a line whose terms do not reproduce the stored total, and it re-derives each
difference quoted earlier in this report. Terms are printed to 1 × 10⁻⁶ Eh, so re-adding the
printed terms by hand can differ from the printed total in the last digit; the total is the
exact sum of the unrounded ORCA values.

```
Oxidation of the substrate (electron free energy excluded; series-relative only)

[PI1] PI1 -> PI1_radcat
    -906.555197 +906.751740 = +0.196543 Eh = +123.33 kcal/mol [atoms balanced: True, charge delta 1]
[PI2] PI2 -> PI2_radcat
    -790.130231 +790.327310 = +0.197079 Eh = +123.67 kcal/mol [atoms balanced: True, charge delta 1]
[PI3] PI3 -> PI3_radcat
    -884.669128 +884.865263 = +0.196135 Eh = +123.08 kcal/mol [atoms balanced: True, charge delta 1]
[PI4] PI4 -> PI4_radcat
    -1002.490589 +1002.683079 = +0.192491 Eh = +120.79 kcal/mol [atoms balanced: True, charge delta 1]
[PI5] PI5 -> PI5_radcat
    -675.616971 +675.815510 = +0.198539 Eh = +124.59 kcal/mol [atoms balanced: True, charge delta 1]
[PI6] PI6 -> PI6_radcat
    -750.872919 +751.070729 = +0.197810 Eh = +124.13 kcal/mol [atoms balanced: True, charge delta 1]
[PI7] PI7 -> PI7_radcat
    -867.277074 +867.474416 = +0.197342 Eh = +123.83 kcal/mol [atoms balanced: True, charge delta 1]
```

```
Mesolytic C-O cleavage to the alpha-carbonyl cation plus TEMPO

[PI1] PI1_radcat -> PI1_cation + TEMPO
    -423.149313 -483.382982 +906.555197 = +0.022903 Eh = +14.37 kcal/mol [atoms balanced: True, charge delta 0]
[PI2] PI2_radcat -> PI2_cation + TEMPO
    -306.707466 -483.382982 +790.130231 = +0.039784 Eh = +24.96 kcal/mol [atoms balanced: True, charge delta 0]
[PI3] PI3_radcat -> PI3_cation + TEMPO
    -401.273496 -483.382982 +884.669128 = +0.012651 Eh = +7.94 kcal/mol [atoms balanced: True, charge delta 0]
[PI4] PI4_radcat -> PI4_cation + TEMPO
    -519.082242 -483.382982 +1002.490589 = +0.025365 Eh = +15.92 kcal/mol [atoms balanced: True, charge delta 0]
[PI5] PI5_radcat -> PI5_cation + TEMPO
    -192.189813 -483.382982 +675.616971 = +0.044176 Eh = +27.72 kcal/mol [atoms balanced: True, charge delta 0]
[PI6] PI6_radcat -> PI6_cation + TEMPO
    -267.448423 -483.382982 +750.872919 = +0.041515 Eh = +26.05 kcal/mol [atoms balanced: True, charge delta 0]
[PI7] PI7_radcat -> PI7_cation + TEMPO
    -383.860641 -483.382982 +867.277074 = +0.033450 Eh = +20.99 kcal/mol [atoms balanced: True, charge delta 0]
```

```
Mesolytic cleavage to the alpha-carbonyl radical plus oxoammonium (the alternative charge-separated channel)

[PI1] PI1_radcat -> Rfree_PI1 + TEMPO_cation
    -423.356098 -483.199098 +906.555197 = +0.000001 Eh = +0.00 kcal/mol [atoms balanced: True, charge delta 0]
[PI2] PI2_radcat -> Rfree_PI2 + TEMPO_cation
    -306.927092 -483.199098 +790.130231 = +0.004040 Eh = +2.54 kcal/mol [atoms balanced: True, charge delta 0]
[PI3] PI3_radcat -> Rfree_PI3 + TEMPO_cation
    -401.464268 -483.199098 +884.669128 = +0.005762 Eh = +3.62 kcal/mol [atoms balanced: True, charge delta 0]
[PI4] PI4_radcat -> Rfree_PI4 + TEMPO_cation
    -519.285119 -483.199098 +1002.490589 = +0.006371 Eh = +4.00 kcal/mol [atoms balanced: True, charge delta 0]
[PI5] PI5_radcat -> Rfree_PI5 + TEMPO_cation
    -192.420102 -483.199098 +675.616971 = -0.002230 Eh = -1.40 kcal/mol [atoms balanced: True, charge delta 0]
[PI6] PI6_radcat -> Rfree_PI6 + TEMPO_cation
    -267.670225 -483.199098 +750.872919 = +0.003596 Eh = +2.26 kcal/mol [atoms balanced: True, charge delta 0]
[PI7] PI7_radcat -> Rfree_PI7 + TEMPO_cation
    -384.071497 -483.199098 +867.277074 = +0.006478 Eh = +4.07 kcal/mol [atoms balanced: True, charge delta 0]
```

```
Capture of the cation by benzoate

[PI1] PI1_cation + benzoate -> PI1_product
    -843.457793 +423.149313 +420.227911 = -0.080570 Eh = -50.56 kcal/mol [atoms balanced: True, charge delta 0]
[PI2] PI2_cation + benzoate -> PI2_product
    -727.031903 +306.707466 +420.227911 = -0.096527 Eh = -60.57 kcal/mol [atoms balanced: True, charge delta 0]
[PI3] PI3_cation + benzoate -> PI3_product
    -821.570773 +401.273496 +420.227911 = -0.069366 Eh = -43.53 kcal/mol [atoms balanced: True, charge delta 0]
[PI4] PI4_cation + benzoate -> PI4_product
    -939.393029 +519.082242 +420.227911 = -0.082876 Eh = -52.01 kcal/mol [atoms balanced: True, charge delta 0]
[PI5] PI5_cation + benzoate -> PI5_product
    -612.519347 +192.189813 +420.227911 = -0.101623 Eh = -63.77 kcal/mol [atoms balanced: True, charge delta 0]
[PI6] PI6_cation + benzoate -> PI6_product
    -687.775425 +267.448423 +420.227911 = -0.099092 Eh = -62.18 kcal/mol [atoms balanced: True, charge delta 0]
[PI7] PI7_cation + benzoate -> PI7_product
    -804.178299 +383.860641 +420.227911 = -0.089747 Eh = -56.32 kcal/mol [atoms balanced: True, charge delta 0]
```

```
Collidine-mediated beta-elimination

[PI1] PI1_cation + collidine -> E_PI1 + collidinium
    -422.778048 -366.459479 +423.149313 +366.013604 = -0.074610 Eh = -46.82 kcal/mol [atoms balanced: True, charge delta 0]
[PI2] PI2_cation + collidine -> E_PI2 + collidinium
    -306.353285 -366.459479 +306.707466 +366.013604 = -0.091695 Eh = -57.54 kcal/mol [atoms balanced: True, charge delta 0]
[PI3] PI3_cation + collidine -> PI3_enamide + collidinium
    -400.890862 -366.459479 +401.273496 +366.013604 = -0.063241 Eh = -39.68 kcal/mol [atoms balanced: True, charge delta 0]
[PI4] PI4_cation + collidine -> PI4_enamide + collidinium
    -518.720523 -366.459479 +519.082242 +366.013604 = -0.084157 Eh = -52.81 kcal/mol [atoms balanced: True, charge delta 0]
[PI5] PI5_cation + collidine -> E_PI5 + collidinium
    -191.843984 -366.459479 +192.189813 +366.013604 = -0.100046 Eh = -62.78 kcal/mol [atoms balanced: True, charge delta 0]
[PI6] PI6_cation + collidine -> E_PI6 + collidinium
    -267.096492 -366.459479 +267.448423 +366.013604 = -0.093945 Eh = -58.95 kcal/mol [atoms balanced: True, charge delta 0]
[PI7] reaction not defined for this substrate (no such product exists for this substrate)
```

```
Radical-cation deprotonation by collidine

[PI1] PI1_radcat + collidine -> PI1_rad + collidinium
    -906.142361 -366.459479 +906.555197 +366.013604 = -0.033039 Eh = -20.73 kcal/mol [atoms balanced: True, charge delta 0]
[PI2] PI2_radcat + collidine -> PI2_rad + collidinium
    -789.710603 -366.459479 +790.130231 +366.013604 = -0.026247 Eh = -16.47 kcal/mol [atoms balanced: True, charge delta 0]
[PI3] PI3_radcat + collidine -> PI3_rad + collidinium
    -884.241643 -366.459479 +884.669128 +366.013604 = -0.018390 Eh = -11.54 kcal/mol [atoms balanced: True, charge delta 0]
[PI4] PI4_radcat + collidine -> PI4_rad + collidinium
    -1002.061499 -366.459479 +1002.490589 +366.013604 = -0.016786 Eh = -10.53 kcal/mol [atoms balanced: True, charge delta 0]
[PI5] PI5_radcat + collidine -> PI5_rad_alpha + collidinium
    -675.211265 -366.459479 +675.616971 +366.013604 = -0.040170 Eh = -25.21 kcal/mol [atoms balanced: True, charge delta 0]
[PI6] PI6_radcat + collidine -> PI6_rad_alpha + collidinium
    -750.456071 -366.459479 +750.872919 +366.013604 = -0.029027 Eh = -18.21 kcal/mol [atoms balanced: True, charge delta 0]
[PI7] PI7_radcat + collidine -> PI7_rad + collidinium
    -866.860995 -366.459479 +867.277074 +366.013604 = -0.029796 Eh = -18.70 kcal/mol [atoms balanced: True, charge delta 0]
```

```
alpha-C-H hydrogen-atom transfer to TEMPO (alpha position)

[PI1] RH_PI1 + TEMPO -> Rfree_PI1 + TEMPO_H
    -423.356098 -483.976890 +423.986479 +483.382982 = +0.036473 Eh = +22.89 kcal/mol [atoms balanced: True, charge delta 0]
[PI2] RH_PI2 + TEMPO -> Rfree_PI2 + TEMPO_H
    -306.927092 -483.976890 +307.560993 +483.382982 = +0.039992 Eh = +25.10 kcal/mol [atoms balanced: True, charge delta 0]
[PI3] RH_PI3 + TEMPO -> Rfree_PI3 + TEMPO_H
    -401.464268 -483.976890 +402.098145 +483.382982 = +0.039969 Eh = +25.08 kcal/mol [atoms balanced: True, charge delta 0]
[PI4] RH_PI4 + TEMPO -> Rfree_PI4 + TEMPO_H
    -519.285119 -483.976890 +519.920186 +483.382982 = +0.041159 Eh = +25.83 kcal/mol [atoms balanced: True, charge delta 0]
[PI5] RH_PI5 + TEMPO -> Rfree_PI5 + TEMPO_H
    -192.420102 -483.976890 +193.048814 +483.382982 = +0.034804 Eh = +21.84 kcal/mol [atoms balanced: True, charge delta 0]
[PI6] RH_PI6 + TEMPO -> Rfree_PI6 + TEMPO_H
    -267.670225 -483.976890 +268.305134 +483.382982 = +0.041000 Eh = +25.73 kcal/mol [atoms balanced: True, charge delta 0]
[PI7] RH_PI7 + TEMPO -> Rfree_PI7 + TEMPO_H
    -384.071497 -483.976890 +384.712640 +483.382982 = +0.047234 Eh = +29.64 kcal/mol [atoms balanced: True, charge delta 0]
```

```
alpha-C-H bond strength relative to ethane

[PI1] RH_PI1 + ethyl_radical -> Rfree_PI1 + ethane
    -423.356098 -79.740004 +423.986479 +79.095304 = -0.014320 Eh = -8.99 kcal/mol [atoms balanced: True, charge delta 0]
[PI2] RH_PI2 + ethyl_radical -> Rfree_PI2 + ethane
    -306.927092 -79.740004 +307.560993 +79.095304 = -0.010800 Eh = -6.78 kcal/mol [atoms balanced: True, charge delta 0]
[PI3] RH_PI3 + ethyl_radical -> Rfree_PI3 + ethane
    -401.464268 -79.740004 +402.098145 +79.095304 = -0.010823 Eh = -6.79 kcal/mol [atoms balanced: True, charge delta 0]
[PI4] RH_PI4 + ethyl_radical -> Rfree_PI4 + ethane
    -519.285119 -79.740004 +519.920186 +79.095304 = -0.009634 Eh = -6.05 kcal/mol [atoms balanced: True, charge delta 0]
[PI5] RH_PI5 + ethyl_radical -> Rfree_PI5 + ethane
    -192.420102 -79.740004 +193.048814 +79.095304 = -0.015989 Eh = -10.03 kcal/mol [atoms balanced: True, charge delta 0]
[PI6] RH_PI6 + ethyl_radical -> Rfree_PI6 + ethane
    -267.670225 -79.740004 +268.305134 +79.095304 = -0.009792 Eh = -6.14 kcal/mol [atoms balanced: True, charge delta 0]
[PI7] RH_PI7 + ethyl_radical -> Rfree_PI7 + ethane
    -384.071497 -79.740004 +384.712640 +79.095304 = -0.003558 Eh = -2.23 kcal/mol [atoms balanced: True, charge delta 0]
```

```
Cation stability, isodesmic: R+ + propane -> R-H + iPr+

[PI1] PI1_cation + propane -> RH_PI1 + isopropyl_cation
    -423.986479 -118.199378 +423.149313 +119.016140 = -0.020404 Eh = -12.80 kcal/mol [atoms balanced: True, charge delta 0]
[PI2] PI2_cation + propane -> RH_PI2 + isopropyl_cation
    -307.560993 -118.199378 +306.707466 +119.016140 = -0.036765 Eh = -23.07 kcal/mol [atoms balanced: True, charge delta 0]
[PI3] PI3_cation + propane -> RH_PI3 + isopropyl_cation
    -402.098145 -118.199378 +401.273496 +119.016140 = -0.007887 Eh = -4.95 kcal/mol [atoms balanced: True, charge delta 0]
[PI4] PI4_cation + propane -> RH_PI4 + isopropyl_cation
    -519.920186 -118.199378 +519.082242 +119.016140 = -0.021182 Eh = -13.29 kcal/mol [atoms balanced: True, charge delta 0]
[PI5] PI5_cation + propane -> RH_PI5 + isopropyl_cation
    -193.048814 -118.199378 +192.189813 +119.016140 = -0.042239 Eh = -26.51 kcal/mol [atoms balanced: True, charge delta 0]
[PI6] PI6_cation + propane -> RH_PI6 + isopropyl_cation
    -268.305134 -118.199378 +267.448423 +119.016140 = -0.039949 Eh = -25.07 kcal/mol [atoms balanced: True, charge delta 0]
[PI7] PI7_cation + propane -> RH_PI7 + isopropyl_cation
    -384.712640 -118.199378 +383.860641 +119.016140 = -0.035236 Eh = -22.11 kcal/mol [atoms balanced: True, charge delta 0]
```

```
Reference reactions

[ferrocene_oxidation] ferrocene -> ferrocenium
    -1650.169677 +1650.296831 = +0.127154 Eh = +79.79 kcal/mol [heavy-atom and charge audit not computed for this entry; the two ferrocene species carry the placeholder SMILES [Fe] and only their Gibbs energies are used, as the zero of the potential scale]
[PI6_vs_benzoic_acid] PI6 + benzoate -> PI6_anion + benzoic_acid
    -750.617560 -420.680363 +751.070729 +420.227911 = +0.000717 Eh = +0.45 kcal/mol [atoms balanced: True, charge delta 0]
```

```
Net productive capture (aminoxyl leaves as the hydroxylamine)

[PI1 + PhCO2H] PI1 + benzoic_acid -> PI1_product + TEMPO_H
    -843.457793 -483.976890 +906.751740 +420.680363 = -0.002580 Eh = -1.62 kcal/mol [atoms balanced: True, charge delta 0]
[PI2 + PhCO2H] PI2 + benzoic_acid -> PI2_product + TEMPO_H
    -727.031903 -483.976890 +790.327310 +420.680363 = -0.001120 Eh = -0.70 kcal/mol [atoms balanced: True, charge delta 0]
[PI3 + PhCO2H] PI3 + benzoic_acid -> PI3_product + TEMPO_H
    -821.570773 -483.976890 +884.865263 +420.680363 = -0.002037 Eh = -1.28 kcal/mol [atoms balanced: True, charge delta 0]
[PI4 + PhCO2H] PI4 + benzoic_acid -> PI4_product + TEMPO_H
    -939.393029 -483.976890 +1002.683079 +420.680363 = -0.006476 Eh = -4.06 kcal/mol [atoms balanced: True, charge delta 0]
[PI5 + PhCO2H] PI5 + benzoic_acid -> PI5_product + TEMPO_H
    -612.519347 -483.976890 +675.815510 +420.680363 = -0.000364 Eh = -0.23 kcal/mol [atoms balanced: True, charge delta 0]
[PI6 + PhCO2H] PI6 + benzoic_acid -> PI6_product + TEMPO_H
    -687.775425 -483.976890 +751.070729 +420.680363 = -0.001223 Eh = -0.77 kcal/mol [atoms balanced: True, charge delta 0]
[PI7 + PhCO2H] PI7 + benzoic_acid -> PI7_product + TEMPO_H
    -804.178299 -483.976890 +867.474416 +420.680363 = -0.000410 Eh = -0.26 kcal/mol [atoms balanced: True, charge delta 0]
```

```
alpha-radical decarbonylation / decarboxylation

[Rfree_PI5] Rfree_PI5 -> ethyl_radical + CO
    -79.095304 -113.308550 +192.420102 = +0.016248 Eh = +10.20 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI6] Rfree_PI6 -> ethyl_radical + CO2
    -79.095304 -188.581775 +267.670225 = -0.006854 Eh = -4.30 kcal/mol [atoms balanced: True, charge delta 0]
```

```
Chain-position C-H series (butyl chain of the PI4 fragment versus the PI3/PI1 alpha-methyls)

[Rfree_PI4 / BDE] RH_PI4 + ethyl_radical -> Rfree_PI4 + ethane
    -519.285119 -79.740004 +519.920186 +79.095304 = -0.009634 Eh = -6.05 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI4 / HAT] RH_PI4 + TEMPO -> Rfree_PI4 + TEMPO_H
    -519.285119 -483.976890 +519.920186 +483.382982 = +0.041159 Eh = +25.83 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI4_beta / BDE] RH_PI4 + ethyl_radical -> Rfree_PI4_beta + ethane
    -519.276260 -79.740004 +519.920186 +79.095304 = -0.000774 Eh = -0.49 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI4_beta / HAT] RH_PI4 + TEMPO -> Rfree_PI4_beta + TEMPO_H
    -519.276260 -483.976890 +519.920186 +483.382982 = +0.050019 Eh = +31.39 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI4_gamma / BDE] RH_PI4 + ethyl_radical -> Rfree_PI4_gamma + ethane
    -519.277678 -79.740004 +519.920186 +79.095304 = -0.002192 Eh = -1.38 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI4_gamma / HAT] RH_PI4 + TEMPO -> Rfree_PI4_gamma + TEMPO_H
    -519.277678 -483.976890 +519.920186 +483.382982 = +0.048600 Eh = +30.50 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI4_delta / BDE] RH_PI4 + ethyl_radical -> Rfree_PI4_delta + ethane
    -519.277875 -79.740004 +519.920186 +79.095304 = -0.002389 Eh = -1.50 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI4_delta / HAT] RH_PI4 + TEMPO -> Rfree_PI4_delta + TEMPO_H
    -519.277875 -483.976890 +519.920186 +483.382982 = +0.048403 Eh = +30.37 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI4_epsilon / BDE] RH_PI4 + ethyl_radical -> Rfree_PI4_epsilon + ethane
    -519.273243 -79.740004 +519.920186 +79.095304 = +0.002243 Eh = +1.41 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI4_epsilon / HAT] RH_PI4 + TEMPO -> Rfree_PI4_epsilon + TEMPO_H
    -519.273243 -483.976890 +519.920186 +483.382982 = +0.053035 Eh = +33.28 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI3_methyl / BDE] RH_PI3 + ethyl_radical -> Rfree_PI3_methyl + ethane
    -401.449956 -79.740004 +402.098145 +79.095304 = +0.003488 Eh = +2.19 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI3_methyl / HAT] RH_PI3 + TEMPO -> Rfree_PI3_methyl + TEMPO_H
    -401.449956 -483.976890 +402.098145 +483.382982 = +0.054281 Eh = +34.06 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI1_methyl / BDE] RH_PI1 + ethyl_radical -> Rfree_PI1_methyl + ethane
    -423.338706 -79.740004 +423.986479 +79.095304 = +0.003072 Eh = +1.93 kcal/mol [atoms balanced: True, charge delta 0]
[Rfree_PI1_methyl / HAT] RH_PI1 + TEMPO -> Rfree_PI1_methyl + TEMPO_H
    -423.338706 -483.976890 +423.986479 +483.382982 = +0.053865 Eh = +33.80 kcal/mol [atoms balanced: True, charge delta 0]
```

```
Derived comparisons (all from the stored Gibbs energies)

oxidation spread                           +3.80 kcal/mol = +0.165 V
PI4 - PI3 mesolytic shift                  +7.98 kcal/mol
PI4 - PI3 elimination shift                -13.12 kcal/mol
PI4 - PI3 capture shift                    -8.48 kcal/mol
primary vs secondary cation isodesmic      -9.31 kcal/mol
PI7 - PI1 oxidation                        +0.50 kcal/mol = +0.022 V

capture - elimination per substrate:
  PI1: -3.74 kcal/mol
  PI2: -3.03 kcal/mol
  PI3: -3.84 kcal/mol
  PI4: +0.80 kcal/mol
  PI5: -0.99 kcal/mol
  PI6: -3.23 kcal/mol
  PI7: not defined (no beta-H)

anchored computed potential minus measured potential:
  PI1: 0.860 - 0.86 (E1/2) = -0.000 V
  PI2: 0.875 - 0.90 (E1/2) = -0.025 V
  PI3: 0.849 - 0.87 (E1/2) = -0.021 V
  PI4: 0.750 - 0.86 (Ep/2) = -0.110 V
  PI5: 0.914 - 1.00 (Ep/2) = -0.086 V
  PI6: 0.894 - 1.10 (Ep/2) = -0.206 V
  PI7: 0.882 - 0.95 (E1/2) = -0.068 V

HAT alpha-CH: easiest PI4 chain position Rfree_PI4 minus PI3 alpha-methyl = -8.23 kcal/mol; equilibrium ratio 1.086e+06
```

---

## 9. Where the numbers live

| content | path |
|---|---|
| per-substrate table (52 columns: yields, CV, all ΔG, spins, charges, bond lengths) | `outputs/analysis/reaction_free_energies.csv` |
| full analysis payload: every reaction with species lists, Eh expression, kcal value, balance audit; role-mapping audit; geometry and Hirshfeld descriptors for all 84 species | `outputs/analysis/reaction_analysis.json` |
| parsing/validation audit (84/84 valid, 0 unbalanced reactions, imaginary modes, non-identity mappings) | `outputs/analysis/parse_issues.json` |
| every number quoted in this report, with stoichiometry and arithmetic | `outputs/analysis/final_numbers.json`, `outputs/final_numbers.json` |
| §8 arithmetic block, generated and self-checked line by line (job `job_d24ee942…`) | `outputs/analysis/report_arithmetic_block.md` |
| bond-length changes on oxidation and on cation formation, per substrate (job `job_a951c91b…`) | `outputs/analysis/geometry_deltas.json` |
| conformer contact statistics (ETKDG/MMFF94s and CREST GFN2-xTB/ALPB(MeCN)) | `outputs/analysis/conformer_analysis.json` |
| mode-displacement diagnostic for Rfree_PI3_methyl | `outputs/analysis/displacement_report.json` |
| console logs of the analysis jobs | `outputs/analysis/reaction_analysis.stdout.log`, `outputs/analysis/conformer_analysis.stdout.log`, `outputs/execution_jobs/job_d24ee942a7d9482ca139f6d48a4d8a68/stdout.log` |
| raw ORCA logs (84 species) and the species→job map | `research/orca/logs/*.orca.log`, `research/orca/logs/job_map.json` |
| re-optimisation attempts of the flat saddle | `research/orca/redisc/Rfree_PI3_methyl_{plus,minus}.orca.log` |
| CREST ensembles (PI3 166, PI4 914 conformers) | `research/crest_out/PI3/`, `research/crest_out/PI4/`, `research/crest_out/crest_manifest.json` |
| native calculation evidence at its original path | `outputs/execution_jobs/<job_id>/` (stdout.log = ORCA output, `geom.xyz`, `job.inp`, `status.json`) |
| experimental inputs transcribed from `data/system.json` | `research/notes/observed_outcomes.json` |

### Failed or superseded jobs (retained, not deleted)

| job | what happened |
|---|---|
| `job_393fdc458988454ea824667d5532dfb1` (`dft-r2scan3c-PI6cat-of-v1`) | ORCA stopped with status 55: the first PI6-cation SMILES gave C₄H₆O₂⁺ (45 electrons) with a declared singlet → "multiplicity (1) is odd and number of electrons (45) is odd". Retained as `research/orca/logs/PI6_cation_BAD.orca.log`; replaced by the C₃H₅O₂⁺ rebuild. |
| `job_9c3648c537c047aaab9a89120e680fd6` | `invalid_request` on a predefined `calculate_energy` batch (`method_spec.method` missing); abandoned in favour of explicit ORCA native jobs. |
| `job_2af86bbbb0a5471f85a43a621c52b1d9`, `job_c17ea9b2405f4e8398f1e4d8e2ac3c5c`, `job_dbe33437acc44c159a35f1fcff63eff0`, `job_889c433ea31d44f39f901e424285c5ab`, `job_b75df88cdca04500b2dab5681ebcf07b` | earlier analysis-script revisions that failed with a `NoneType` format error, `Atom.IsAromatic`, a `None` atom index in the CREST path, and two null-handling bugs. Each was fixed and re-run; the superseded runs are kept with their stderr logs. |
| `job_31962b7e…`, `job_4c53cbe4…` | re-optimisations of Rfree_PI3_methyl from ±0.15 Å displacements along its −53.8 cm⁻¹ mode; both converged but still carry one small imaginary mode (−59.4, −37.8 cm⁻¹). Reported as such. |
| `job_ebe6121d…`, `job_bb345df0…`, `job_63b3442b…`, `job_9329b2ec…`, `job_793b1bc0…`, `job_e5e7d270…` | six successive revisions of the §8 arithmetic-block generator. `job_bb345df0…` failed with `re-sum 0.192490 != stored 0.1924907` because it compared a 1e-7 Eh tolerance against 6-dp printed terms; the others ran successfully but were superseded as the line format was made self-delimiting, the chain-position balance objects were attached, and the ferrocene placeholder was labelled as unaudited. The final version is `job_d24ee942…`; all superseded runs are retained under `outputs/execution_jobs/`. |