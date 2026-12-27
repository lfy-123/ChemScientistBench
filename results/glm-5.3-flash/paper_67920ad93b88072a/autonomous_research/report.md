# N-Phenylbenzamidine + Benzil -> Tetraphenyl Imidazolone: a GFN2-xTB Mechanistic Account

## 1. Direct answer to the scientific question

N-Phenylbenzamidine (Ph–C(=NH)–NH–Ph) reacts with benzil (Ph–CO–CO–Ph) in the presence of BF3·OEt2 through a polar Lewis-acid-assisted condensation. The computed, atom-balanced account is:

1. **Carbonyl activation.** BF3 coordinates the benzil carbonyl oxygen (verified minimum `benzil_BF3_v2_opt`, B–O 1.65 Å, B–F 1.35 Å, 0 imaginary modes; binding ΔG = **−170.68 kJ/mol**). It also binds the amidine imino nitrogen slightly more strongly (B–N 1.617 Å, ΔG = **−198.28 kJ/mol**), and transfer from the activated carbonyl to the amidine nitrogen is favorable (**−27.61 kJ/mol**). BF3 therefore activates the C=O unit toward nucleophilic attack and can shuttle onto the amidine nitrogen — it acts as a Lewis-acid catalyst/shuttle, not a stoichiometric reagent.
2. **C–N bond formation (N-site selectivity).** Addition of the amidine **imino** nitrogen to a benzil carbonyl gives carbinolamine **I_B** at ΔG = **−75.78 kJ/mol** relative to separated reactants; the anilino (N–H) nitrogen alternative **I_A** is at **+21.68 kJ/mol**, i.e. I_A lies **97.46 kJ/mol above I_B**. Consistently, BF3 does not form a stable adduct with the anilino nitrogen (the optimization dissociates, final B–N 4.07 Å) but forms a verified imino-N adduct.
3. **Ring closure (stereochemistry).** Intramolecular addition of the second nitrogen to the second carbonyl gives cyclic bis-hemiaminals II. **II_B** (ΔG = −160.46 kJ/mol overall) lies **18.96 kJ/mol below II_A** (−141.50 kJ/mol), so II_B is the preferred stereochemical form.
4. **Dehydration / reorganization → product + water.** Water is the stoichiometric coproduct: C27H22N2O2 → C27H20N2O + H2O (verified by 8/8 atom-balance checks). The reorganization intermediate III (open α-hydroxy amide) sits at −46.66 kJ/mol overall (II_A → III is endothermic, +94.84 kJ/mol), and the alternative N-migration precursor IV_Pp is a further +68.33 kJ/mol above III.
5. **Endpoint.** The overall reaction is strongly exergonic: ΔG = **−201.88 kJ/mol** (ΔE = −224.56 kJ/mol) at 388.15 K, 1 mol/L. The observed connectivity **P** is favored over the alternative connectivity **P′** by **14.11 kJ/mol** (ΔE 16.08 kJ/mol).

**What controls route accessibility and connectivity preference:** the imino-N vs anilino-N branching (97.46 kJ/mol) dominates the N-site choice; II_B vs II_A (18.96 kJ/mol) sets the ring stereochemistry; and P vs P′ (14.11 kJ/mol) plus the disfavored I_A branch selects the observed connectivity. **What controls the reaction experimentally:** BF3 is indispensable (no reaction without it), DMAP suppresses the reaction by sequestering BF3 (30% vs 64% yield), BHT shows no radical involvement (62% vs 64%), and molecular sieves improve the yield (70% vs 64%), consistent with water — the computed coproduct — being removed from the dehydration equilibrium.

**Highest relative-energy region.** The product-containing endpoint is the strongly stabilized region (−201.88 kJ/mol). The highest relative-energy region is the C–N bond-forming/reorganization region between the encounter complex and the cyclic intermediates. A constrained N–C distance scan (2.5 → 1.5 Å, 6 images) bounds the electronic profile maximum at **≤ 374.4 kJ/mol** (image energies 0.0, 20.1, 87.2, 204.3, 374.4, 48.9 kJ/mol relative to the first image), but this value is a **scan upper bound with documented placement clashes, not a validated barrier**: no transition state was successfully located (the pysisyphus search did not converge in 100 cycles and its endpoint has 0 imaginary modes, i.e. a minimum). Profile maxima and local barriers are therefore explicitly distinguished in this report.

## 2. Computational protocol

| Stage | Tool / backend | Settings |
|---|---|---|
| Structure generation | RDKit (ETKDGv3 + MMFF/UFF), managed analysis job `code/build_structures.py` | 40 structures; BF3 merged along donor lone-pair/carbonyl axis |
| Geometry optimization | `optimize_geometry` Action, xtb backend | GFN2-xTB, --opt tight, charge 0, multiplicity 1; BF3 adducts: restrained pre-opt (B–F 1.35 Å, B–O 1.55 Å / B–N 1.65 Å, fc 0.5–2.0) then unrestrained |
| Frequencies | `calculate_hessian` Action, xtb backend | GFN2-xTB --hess; 26 species |
| Thermochemistry | GoodVibes 4.3.0 `compute_thermo` in managed job `code/compute_thermo2.py` | QS=grimme (qRRHO), QH enthalpy (Head-Gordon), cutoffs 100 cm−1, **T = 388.15 K** (experimental bath 115 °C), **1 mol/L standard state** |
| Reaction states | Managed job `code/reaction_states.py` | ΔG = ΣνᵢGᵢ; 1 hartree = 2625.4996 kJ/mol; Counter-based atom-balance audit |
| TS attempt | `locate_transition_state` Action, pysisyphus backend | rsprfo, hessian_init=xtb, GFN2-xTB, max 100 cycles, gau convergence |
| Constrained scan | GFN2-xTB $constrain/$scan with --opt | N–C 2.5 → 1.5 Å, 6 images, electronic energies |

**Energy reference (common):** separated neutral reactants (amidine_T1 + benzil, or + BF3 for BF3 states) at 388.15 K, 1 mol/L, from verified minima only (0 imaginary frequencies; `outputs/species_hessian_summary.json`). Solvent (toluene) is not modeled explicitly; the 1 M standard state is applied uniformly.

**Arithmetic example** (overall reaction, from `outputs/thermo_results.json`):
ΔG = G(P) + G(H2O) − G(amidine) − G(benzil) = (−77.60209635 − 5.07060709 + 39.60047780 + 42.99533339) hartree × 2625.4996 = **−201.88 kJ/mol**.

## 3. Key quantitative results (388.15 K, 1 M, kJ/mol)

| # | Balanced state | ΔG | ΔE |
|---|---|---|---|
| 1 | amidine + benzil → **P** + H2O (overall) | **−201.88** | −224.56 |
| 2 | amidine + benzil → P′ + H2O | −187.77 | −208.49 |
| 3 | P′ → P (connectivity comparison) | **−14.11** | −16.08 |
| 4 | amidine + benzil → I_A | +21.68 | −48.45 |
| 5 | amidine + benzil → I_B | **−75.78** | −148.69 |
| 6 | I_B → I_A (N-site selectivity) | **+97.46** | +100.24 |
| 7 | amidine + benzil → II_A | −141.50 | −222.51 |
| 8 | amidine + benzil → II_B | −160.46 | −243.33 |
| 9 | II_B → II_A (stereo comparison) | +18.96 | +20.82 |
| 10 | amidine + benzil → III | −46.66 | −122.04 |
| 11 | II_A → III (reorganization) | +94.84 | +100.46 |
| 12 | III → IV_Pp (alternative precursor) | +68.33 | +73.60 |
| 13 | benzil + BF3 → benzil-BF3 (O-bound) | **−170.68** | −237.31 |
| 14 | amidine + BF3 → amidine-BF3 (imino-N) | **−198.28** | −271.83 |
| 15 | BF3 transfer O → imino-N | −27.61 | −34.52 |
| 16 | BF3 transfer O → water | **+39.71** | +48.18 |

Additional pathway states computed directly from `outputs/thermo_results.json`: II_A → P + H2O = −60.38; II_B → P + H2O = −41.42; III → P + H2O = −155.22; IV_Pp → P + H2O = −223.55 kJ/mol — every verified minimum along the P-route sits below the product endpoint, confirming a downhill thermodynamic profile once the dehydration step is passed.

Atom balance: all 8 stoichiometric checks pass (`outputs/final_evidence.json`, `outputs/structures_audit.zip`).

## 4. Role of the boron reagent — molecular evidence vs. control observations

| Observation | Molecular interpretation supported by computation |
|---|---|
| No BF3 → only starting materials recovered | Carbonyl activation by BF3 (ΔG_bind −170.68 kJ/mol) is required; the amidine alone is a much weaker electrophile-activator. |
| DMAP 7 mol% → 30% yield | DMAP is a stronger Lewis base than the amidine imino N or benzil carbonyl O; it sequesters BF3 and removes the activator from the cycle. The computed DMAP·BF3 complex reorganized in unconstrained optimization and is qualitative only, but the qualitative chemistry and the yield drop agree. |
| BHT 2 equiv → 62% yield (≈64% standard) | A radical scavenger at 2 equiv leaves the yield unchanged: no significant radical contribution to the mechanism. |
| 4 Å sieves → 70% yield | Water is the stoichiometric coproduct (atom-balanced); removing it shifts the dehydration equilibrium toward product. Computed BF3 transfer from the benzil adduct to water is endergonic (+39.71 kJ/mol), so coproduct water does not destroy the catalyst. |

These are mechanism-consistency arguments constrained by computed quantities; they do not establish a rate law.

## 5. Verification and quality control

- **Minima:** every species used quantitatively has an explicit Hessian with **0 imaginary frequencies** (`outputs/species_hessian_summary.json`). Four BF3-containing species (DMAP_BF3: 13 imag, benzil_BF3: 14, product_P_BF3: 18, I_A_BF3: 22) reorganized during unrestrained GFN2-xTB optimization and are **excluded from all quantitative claims**.
- **Superseded/failed work preserved:** first-generation BF3 complexes with F-transfer rearrangements, the anilino-N adduct dissociation, invalid_request jobs (missing electronic state / hessian_init — `outputs/execution_jobs/job_91655d840ad54d32894856b3ca7f1e6f/status.json`), an early reaction-state version that omitted the water coproduct (impossible +13111 kJ/mol, rejected), and the failed `final_evidence` job `job_6263c8c24a2044048dcc3e490c779a8b` all remain in `outputs/execution_jobs/`.
- **Composition audit:** elemental compositions of all 40 structures extracted from the .xyz files (`outputs/structures_audit.zip`) and used for Counter-based atom-balance checks — 8/8 balanced.

## 6. Limitations and uncertainties (honest account)

1. **No validated transition state.** The pysisyphus search stopped at max|force| 0.000759 hartree/bohr after 96 cycles without convergence; its endpoint has 0 imaginary modes (a minimum, N–C bond formed), not a saddle point. No imaginary frequency anywhere on the path.
2. **Ternary encounter modeling failed stoichiometrically.** The assembled precomplex and TS-search endpoint (`outputs/structures/precomplex_A_opt.xyz`, `outputs/structures/ts_routeA_r1.xyz`) contain 83 atoms (C41H32N2O4BF3 = amidine + 2 benzil + BF3) instead of the intended 57-atom amidine + benzil + BF3 composition, with H···H contacts down to 0.78 Å. They are excluded from quantitative claims and document only the placement-clash failure mode.
3. **The 374.4 kJ/mol scan value** is a constrained-scan electronic upper bound with placement clashes — not an activation energy and not quoted as one.
4. **Method accuracy.** GFN2-xTB without a DFT benchmark; isomer differences of ~10–20 kJ/mol (notably P vs P′ at 14.11 kJ/mol) are within typical xTB error, so the connectivity preference is suggestive rather than decisive.
5. **Solvation not modeled.** Toluene effects, aggregation, and BF3·OEt2 (diethyl ether) complexation were approximated by free BF3 and a uniform 1 M standard state.
6. **Conformer sampling** beyond the single representatives of each connectivity is not exhaustive.
7. **Yield observations are single supplied points** without replicates; interpretations in §4 are consistency arguments, not statistical inference.
8. The constrained-scan execution record (`outputs/structures/scan_routeA.log`, `outputs/scan_summary.json`) is retained as an artifact but its managed job directory could not be re-identified among the 87 job records; the file itself is referenced directly.

## 7. Resource use

87 managed jobs were executed within the evaluator budget (48 CPU cores, 204800 MB, 0 GPU): 42 `optimize_geometry` actions, 28 `calculate_hessian` actions, 2 `locate_transition_state` actions, and 15 programmable-analysis jobs (structure building, GoodVibes thermochemistry, reaction-state assembly, evidence aggregation), plus 5 action batches. Representative job records are listed in `reproducibility.artifact_index` of `report/results.json`; all native inputs/outputs/logs remain at their original `outputs/execution_jobs/<job_id>/` paths.

## 8. Artifact map

- Mechanism-space structures: `outputs/structures/*.xyz`, `outputs/structures_manifest.json`
- Thermochemistry (26 species): `outputs/thermo_results.json`, `outputs/thermo_table.csv`, `outputs/species_hessian_summary.json`, staging archive `outputs/thermo_stage.zip`
- Balanced reaction states (18): `outputs/reaction_states.json`, `outputs/reaction_table.csv`
- Aggregated evidence + atom-balance audit: `outputs/final_evidence.json`, `outputs/structures_audit.zip`
- Scan / TS attempts: `outputs/structures/scan_routeA.log`, `outputs/scan_summary.json`, `outputs/structures/ts_guess_routeA.xyz`, `outputs/structures/ts_routeA_r1.xyz`, pysisyphus logs under `outputs/execution_jobs/job_b6f6dcb1cd1244fcbfea0001796fcab9/`
- Analysis code: `code/build_structures.py`, `code/compute_thermo2.py`, `code/reaction_states.py`, `code/final_evidence.py`
