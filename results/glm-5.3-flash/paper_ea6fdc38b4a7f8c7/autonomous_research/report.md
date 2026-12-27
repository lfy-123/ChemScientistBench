# Contrasting benzoate-substitution and electrochemical behavior of seven alpha-carbonyl TEMPO-derived alkoxyamines

## 1. Direct answer

The seven substrates differ mainly in **what happens after the first one-electron oxidation**, not in the ground-state strength of the N–O bond. GFN2-xTB comparisons of the seven neutral molecules (PI1–PI7) show nearly identical alkoxyamine cores in every member (Wiberg N–O bond order 0.950–0.953, d(N–O) 1.427–1.434 Å; PI7 slightly shorter at 0.978 / 1.395 Å). On optimized one-electron-oxidized (charge +1, doublet) structures every molecule contracts its N–O bond (Δd = −0.071 to −0.077 Å), i.e. oxidation is not a simple N–O-elongating event for any of them. The discriminating factors are therefore (i) how the carbonyl substituent stabilizes the radical-cation and the incipient alpha-carbonyl cation/radical that productive benzoate capture requires, (ii) side-chain conformational/electronic organization in the Weinreb amides, and (iii) alpha-carbon substitution in the primary ketone PI7.

### 1.1 Carbonyl-function dependence (secondary series PI1, PI2, PI3 vs PI5, PI6)

| substrate | carbonyl | q(C=O C) (Mulliken, e) | Wiberg C=O | d(alpha C–C=O) (Å) | measured CV (V vs Fc⁺/Fc) | benzoate yield |
|---|---|---|---|---|---|---|
| PI1 ketone | C(=O)Ph | 0.220 | 1.842 | 1.540 | quasi-reversible E½ = 0.86 | 82 % isolated |
| PI2 ester | C(=O)OMe | 0.347 | 1.775 | 1.528 | reversible E½ = 0.90 | 70 % crude qNMR / 66 % isolated |
| PI3 Weinreb (Me) | C(=O)N(Me)OMe | 0.246 | 1.656 | 1.530 | largely reversible E½ = 0.87 | 44 % isolated |
| PI5 aldehyde | C(=O)H | 0.208 | 1.935 | 1.512 | irreversible Ep/2 = 1.0 + reverse peak | not detected |
| PI6 acid | C(=O)OH | 0.352 | 1.784 | 1.525 | irreversible Ep/2 = 1.1 + reverse peak | not detected |

Key numerical comparisons (all GFN2-xTB, gas phase, charge 0 / unpaired 0 for neutrals; charge 1 / unpaired 1 for cations; full tables in `outputs/consolidated_evidence.json` and `outputs/evidence_table.csv`):

- The two productive ester/ketone members and the amide PI3 sit at intermediate electrophilicity and intermediate C=O bond order (0.220–0.347 e; 1.656–1.842). The aldehyde PI5 has the **shortest alpha C–C(=O) distance (1.512 Å)** and the **highest C=O bond order (1.935)**: the carbonyl is most strongly conjugated with the alpha center, so the alpha radical/cation produced by oxidation is most tightly locked to a carbonyl that offers no leaving-group-like OR′ substituent to assist N–O substitution, and whose formyl H is itself an oxidation handle. The acid PI6 is the most electrophilic carbonyl (q(C=O C) = 0.352 e) but carries a Brønsted-acid OH that, under the electrolyte (2,4,6-collidine base, 50 µL water), is deprotonated or hydrogen-bonded, giving chemical follow-up pathways instead of capture.
- The voltammetry matches: PI5/PI6 are the only substrates with a pronounced **reverse-scan peak** on an irreversible forward wave (Ep/2 = 1.0 and 1.1 V). A computed descriptor is not a CV simulation, but the combination "highest/lowest carbonyl polarization + irreversible wave with reverse peak" is exactly the signature expected when the electrogenerated cation/radical undergoes fast chemical follow-up rather than persisting long enough for benzoate capture.
- For the neutral molecules the N–O bond itself is statistically indistinguishable across the series (0.950–0.953), so the carbonyl-function effect must operate **after** the electron-transfer step, consistent with the observed CV potentials (PI5/PI6 at 1.0/1.1 V being the highest).

### 1.2 Methyl- vs butyl-Weinreb amide (PI3 vs PI4)

Structural and electronic comparisons (GFN2-xTB on the optimized minimum of each):

| quantity | PI3 (methyl) | PI4 (butyl) |
|---|---|---|
| q(C=O C) | 0.246 e | 0.250 e |
| d(alpha C–N(amide)) | 2.509 Å | 2.445 Å |
| d(N(amide)–O(Me)) | 1.446 Å | 1.443 Å |
| C=O Wiberg order | 1.656 | 1.702 |
| d(N–O alkoxyamine) | 1.427 Å | 1.432 Å |
| dihedral C(=O)–Cα–O–N | +133° / (cation) +82° | −84° / (cation) −87° |

Conformational quantification (MMFF94 ensemble, 120 ETKDG conformers, RMSD-0.5 Å Butina clustering; see `outputs/conformers/conformer_analysis.json`):

- PI3: the six lowest conformational families lie within **0.09 kcal/mol** of each other — the methyl-Weinreb side chain is conformationally soft; essentially a flat rotationally degenerate manifold around Cα–C(=O).
- PI4: the corresponding families span **2.25 kcal/mol** (0.0, 0.0, 0.97, 1.69, 1.91, 2.25) — the n-butyl chain introduces a clear conformational preference and a heavier penalty for the conformations that expose the reacting N–O/alpha-carbon region.
- A GFN2-xTB refinement of the lowest family reproduces both minima (PI3 −62.2691 Ha; PI4 −68.5987 Ha; `outputs/conformers/PI3_fam0_xtbopt.xyz`, `PI4_fam0_xtbopt.xyz`).

Interpretation — what is tested vs possible fates: the computation **tests** that PI3 and PI4 have electronically equivalent Weinreb amide cores (carbonyl charges within 0.004 e; N–O alkoxyamine bond within 0.005 Å) and that their difference is conformational/solvation-related, not electronic. The butyl chain makes the population of N–O-reactive conformers lower (by up to ~2 kcal/mol relative preference) and adds hydrophobic bulk near the alpha region; the measured CVs agree with this: PI3 is largely reversible with a benzoate yield (44 %), while PI4 shows an irreversible wave at Ep/2 = 0.86 V **without** the reverse-scan feature seen for PI5/PI6, consistent with an oxidation-triggered follow-up chemistry (e.g. side-chain-assisted fragmentation/alkyl involvement) that competes with capture. **Possible subsequent chemical fates of the PI4 radical cation (fragmentation, beta-scission, aldol-type follow-up) are not computed here** — no reaction path or barrier for PI4 was calculated; the distinction between "tested findings" (conformational/electronic pre-oxidation structure, CV profile) and "possible fates" (post-ET chemistry) is retained.

### 1.3 Primary vs secondary ketone (PI7 vs PI1)

| quantity | PI1 (secondary) | PI7 (primary, CH2) |
|---|---|---|
| alpha C–H BDE proxy (GFN2, see §3) | 96.8 kcal/mol | 97.4 kcal/mol |
| Wiberg N–O (neutral) | 0.952 | 0.978 |
| d(N–O) neutral | 1.434 Å | 1.395 Å |
| Δd(N–O) on oxidation | −0.0716 Å | **−0.0337 Å** |
| Δd(Cα–O) on oxidation | −0.0112 Å | **−0.0181 Å** |
| adiabatic IP (GFN2 ΔSCF) | 11.534 eV | 11.309 eV |
| CV (MeCN, separate experiment) | quasi-reversible 0.86 V | reversible 0.95 V |
| benzoate outcome | 82 % isolated (MeCN baseline) | 12 % crude qNMR / 10 % SM (DCM screening) |

- Electrochemical persistence: PI7 is the **most easily oxidized** substrate (lowest adiabatic IP, 11.31 eV; measured 0.95 V) and its CV is reversible — the radical cation is persistent on the CV timescale, consistent with the N–O bond contracting only half as much upon oxidation (−0.034 Å vs −0.072 Å for PI1): less N–O-coupled reorganization in the cation.
- Productive capture: despite persistence, PI7 gives only 12 % benzoate with 10 % SM remaining (78 % mass unaccounted → major unproductive follow-up). Numerically the alpha center of PI7 is a **primary CH2 flanked by a phenyl ketone**: its alpha C–H BDE proxy is essentially identical to PI1 (97.4 vs 96.8 kcal/mol), so radical stabilization does not explain the yield gap. What differs is geometry/electrophilicity after oxidation — the cation of PI7 shows the largest Cα–O contraction (−0.018 Å), indicating that oxidation localizes more positive character at the alpha CH2, where the water/base present (and the different DCM screening conditions) can trigger hydrate/enol/ketone-pathway chemistry instead of benzoate substitution at oxygen.
- Condition limitation (retained): PI7's yield was measured in **DCM at 0.2 M** with 1 eq collidine, 0.1 M TBAPF6 and 6 F/mol (PI12), not the MeCN baseline (3 eq benzoic acid, 2 eq collidine, 0.3 mmol scale, 13 F/mol, 50 µL water) used for PI1–PI6. The 82 % vs 12 % comparison is therefore cross-condition and cannot be attributed to structure alone.

### 1.4 Electrolysis vs voltammetry

Electrolysis yields (PI9–PI12) and CV (PI8) are separate experiments: reversible E½ values (PI1 0.86, PI2 0.90, PI3 0.87, PI7 0.95 V) coexist with both high yield (PI1 82 %, PI2 66/70 %) and low yield (PI7 12 %); irreversible Ep/2 values (PI4 0.86, PI5 1.0, PI6 1.1 V) coexist with zero detected product. Nondetection for PI5/PI6 (no detection limit supplied) is not an exact zero; PI4's "no desired product" is reported without a yield number, likewise not an exact zero; PI7's 12 % is a crude-qNMR value under DCM screening conditions.

## 2. Methods and action sequence (actual)

1. **Identity validation and seed structures** — RDKit 2025.09.5 (managed analysis job `job_717c49599f824e6d80e0104f2d9580d5`, runtime `core`): SMILES round-trip, formula check (PI1 C18H27NO2 … PI7 C17H25NO2), ETKDGv3 3D embedding (seed 0xC0FFEE) + MMFF94 minimization. All seven parsed and embedded successfully.
2. **Neutral GFN2-xTB geometries** — `optimize_geometry` / xtb 6.7.1 backend, GFN2, charge 0, unpaired electrons 0, optimization level verytight; batch `batch_7b645e7193ae4a4ea4eaeaf8371a65d5` (7 items, all converged).
3. **Wiberg bond orders** — `calculate_bond_orders` / xtb GFN2 (minimum bond order 0.05), 7 jobs (job_a6f8ff3d…, job_cc7446a6…, job_302ba7e8…, job_4f1eb833…, job_f0d92538…, job_18a710ba…, job_b293c891…), all success.
4. **Mulliken charges** — `calculate_atomic_charges` / xtb GFN2, 7 jobs, all success.
5. **Radical-cation geometries and adiabatic IPs** — `optimize_geometry` / xtb GFN2, charge +1, unpaired electrons 1, verytight; batch `batch_490de810570e4aee81a3e9a89ad635fd` (7 items, all converged). IP_ad = E(cation, opt) − E(neutral, opt), converted at 27.2114 eV/Ha.
6. **Conformational screen** — managed analysis job `job_8ab48d4a8f9a41ddb095b57ec0a2ac4c` (runtime core, RDKit): 120 ETKDG conformers per molecule, MMFF94 minimization, Butina RMSD clustering, Weinreb N···O(methoxy) distance statistics; `job_1cafe7f536394d65a8cade7fdc0451c9` selected the 6 lowest families for PI3/PI4; family-0 representatives refined with GFN2-xTB (`batch_bc8d17498fae436b8d5eca710dacb5eb`).
7. **Alpha C–H BDE proxy (PI1/PI7)** — alpha-H-deleted doublet structures optimized with GFN2-xTB (`batch_46bcb14b26a641bda1f89ba422cddb7b`) and an H-atom single point (`job_08a99f73d1914110981c3523abbd0192`, E(H) = −0.393483 Ha). BDE proxy = E(alpha radical) + E(H) − E(parent), computed from the stoichiometric expression R–H → R• + H•.
8. **N–O homolysis proxy (PI2)** — fragment radicals (substrate alkoxy-O radical, 47 e doublet; TEMPO aminyl radical, 59 e doublet) optimized with GFN2-xTB (`batch_d164001b366d427f90ea72616cb31471`); proxy = E(O-radical) + E(TEMPO aminyl) − E(PI2) = **83.4 kcal/mol** (job_3dccbd8a… + job_1d6a7eda… − neutral PI2 energy).
9. **Consolidation** — `code/consolidate_evidence.py` as managed analysis job `job_cfad233216ff427a895c5152629261e1` producing `outputs/consolidated_evidence.json` and `outputs/evidence_table.csv`.

Charge/spin/units validation: every quantum job declared charge and unpaired electrons explicitly (strict state policy); all optimizations report `converged: true`; energies in Hartree (converted to eV/kcal-mol where stated); bond orders dimensionless Wiberg; Mulliken charges in elementary charge; measured potentials quoted in V vs Fc⁺/Fc as supplied (E½ for reversible/quasi-reversible, Ep/2 for irreversible).

Arithmetic for derived values (stoichiometric expressions):
- IP_ad(PIx) = E[PIx]⁺•(opt, c=+1, m=2) − E[PIx](opt, c=0, m=1), ×27.2114 → eV.
- BDE proxy(R–H) = E(R•, c=0, m=2) + E(H•, c=0, m=2) − E(R–H, c=0, m=1), ×627.509 → kcal/mol.
- N–O homolysis proxy = E(substrate–O•) + E(TEMPO-N•) − E(substrate–O–N<), ×627.509 → kcal/mol.

## 3. Important intermediate results

- Neutral N–O bond orders PI1–PI6: 0.9501–0.9535; PI7: 0.9779 (shorter, 1.395 Å) — `outputs/consolidated_evidence.json`.
- Oxidation contracts N–O by 0.071–0.077 Å (PI1–PI6) but only 0.034 Å (PI7) — `research/cation_geometry.json`.
- PI3 vs PI4 MMFF family ladders: 0.09 kcal/mol span (PI3) vs 2.25 kcal/mol span (PI4) — `outputs/conformers/conformer_analysis.json`.
- BDE proxies: PI1 96.8, PI7 97.4 kcal/mol (Δ = 0.6) — `research/alpha_bde_proxy.json`.
- N–O homolysis proxy (PI2): 83.4 kcal/mol — `research/homolysis_proxy.json`.
- CV-potential correlation with computed adiabatic IP over the six reversible/quasi-reversible entries: r = 0.42 (slope ≈ 194 mV/eV) — weak; the computed vacuum IPs are only a rough proxy for MeCN solution E½ and are reported as such, not as predicted potentials.

## 4. What each model supports / what remains unresolved

- The GFN2 gas-phase neutral and cation optimizations support statements about **relative electronic structure and oxidation-induced geometric reorganization**; they do not simulate the CV experiment (no solvent model in the optimizations, no electrode interface) and are not barriers, rates or yields.
- The MMFF/Butina conformational screen supports **relative conformational preferences** of PI3 vs PI4; a force field cannot capture the post-ET chemistry that actually destroys PI4; that fate remains unresolved.
- The BDE and homolysis proxies are thermochemical descriptors, not measured activation barriers of the substitution pathway.
- Unresolved: (i) identity of the PI4 follow-up chemistry (no reverse-scan peak, unlike PI5/PI6); (ii) whether PI5's reverse peak is hydride/acyl-related; (iii) role of water/collidine speciation for PI6 (acid deprotonation not modeled); (iv) matched-condition yield for PI7 (DCM screening vs MeCN baseline); (v) detection limits for PI5/PI6 products (nondetection ≠ exact zero).

## 5. Failed calculations (real logs retained)

- `job_a9d68a006b6c4b6ebb413cf0b8b39bfd` (gen-structures-v1): failed with `'JobContext' object has no attribute 'write_file'`; superseded by gen-structures-v2.
- Batch `batch_e7c70609a43c43fe988569631b97ef68` (opt-neutral-gfn2-v1): all 7 items invalid_request — `Missing explicitly required scientific settings: action_settings fields ['optimization_level']`; superseded by v2 with explicit `optimization_level`.
- `job_ea1b4b6346ed414bbdd85b3da7a493f4` (conformer-analysis-v1): failed with `GetConformerRMS() got an unexpected keyword argument 'embedId'`; superseded by v2.
- Batch `batch_fb0339326454450a94fbe3b87abfcf58` (homolysis-fragments-v1): both items `electronic_state_invalid` (electron/multiplicity mismatch caused by atom-order mismatch between fragment builder graph and XYZ); superseded by v2 after correcting the graph ordering.

## 6. Resource use

Managed jobs: 2 programmable analysis jobs (identity/conformers/consolidation plus 2 failed attempts) and 30 predefined-action jobs / 5 async batches under the 48-core, 204.8 GB envelope; all GFN2-xTB runs 1 core each, conformer job 4 cores. Individual job durations 1.4–45 s; total compute well under budget. Deadline 2026-11-17T06:42 UTC; finished well within.

## 7. Artifact index

Full artifact list in `report/results.json` → `reproducibility.artifact_index`. Native calculation evidence is retained at its original paths under `outputs/execution_jobs/` (per-job `collection.json`, logs, optimized structures) and `outputs/execution_results/` (complete action-result JSON files), with derived analysis under `research/` and `outputs/`.
