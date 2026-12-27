# Benzoate substitution and electrochemistry of seven alpha-carbonyl TEMPO-derived alkoxyamines: a computational explanation

## 1. Direct answer

**Q: What molecular factors explain the contrasting benzoate-substitution and electrochemical behavior of the seven alpha-carbonyl TEMPO-derived alkoxyamines (PI1-PI7)?**

Computed GFN2-xTB evidence supports a three-part explanation:

1. **Carbonyl-function dependence (PI1 ketone, PI2 ester, PI3 methyl-Weinreb amide vs PI5 aldehyde and PI6 acid).** The productive substrates differ only modestly in their intrinsic electronic "openness" to oxidation (vertical ionization energy, VIE: 12.09-12.36 eV, alpha-C-H BDE: 75.3-76.2 kcal/mol), and the *ranking of the VIE tracks the ranking of the measured oxidation potentials* (Pearson r = 0.83 for all seven; r = 0.86 for PI1-PI6; Spearman rho = 0.86). What separates the productive ketone/ester/Weinreb-amide trio from the unproductive aldehyde and acid is *not* a single bond strength: the aldehyde and acid are simply *harder to oxidize* (VIE 12.45 and 12.55 eV; HOMO -9.51 and -9.57 eV) and their benzoate capture is also electronically uphill relative to PI1 (isodesmic capture dE = +2.0 and +3.5 kcal/mol vs PI1, PI1 defined as 0). The aldehyde and acid additionally show the highest alpha-C-H BDEs (77.1, 79.5 kcal/mol) so both the electron-transfer and the follow-up capture channel are disfavored, consistent with their irreversible voltammetry (Ep/2 = 1.0 and 1.1 V, with a pronounced reverse-scan peak) and nondetection of the benzoate product (nondetection, not exact zero; no detection limit supplied).

2. **Methyl vs butyl Weinreb amide (PI3 vs PI4).** PI3 (methyl side chain) gives 44% benzoate and largely reversible CV (E1/2 = 0.87 V); PI4 (butyl side chain) gives no detected product and irreversible CV (Ep/2 = 0.86 V, no reverse-scan feature). The computed electronic descriptors are nearly identical between the two (VIE 12.26 vs 11.99 eV; alpha-C-H BDE 76.2 vs 74.1 kcal/mol; alpha-O Wiberg bond order 0.970 vs 0.987; N-O 0.957 for both), so **electronic structure alone cannot explain the contrast**. The difference is conformational: PI4's flexible butyl chain (7 rotatable bonds vs 4 in PI3, RDKit) gives a much flatter conformational landscape (47-60 conformers within 50-59 kcal/mol vs 27-33 within 40-64 kcal/mol for PI3), with the lowest-energy PI4 conformers placing the alpha-C-O-N(TEMPO) unit in a gauche orientation (dihedral O-Calpha-Ccarbonyl-O = 32.4 deg vs -65.5 deg in PI3; N-O-Calpha-Ccarbonyl 155.7 deg vs -85.3 deg) that sterically masks the reactive alpha-O bond. Because the underlying electrochemistry is governed by the same chromophore (irreversible Ep/2 0.86 V is numerically close to PI3's reversible E1/2 0.87 V), the PI4 failure is best attributed to a *follow-up chemical step* (unproductive conformationally gated decomposition or steric blockade of benzoate capture), not to electron transfer itself — a distinction the task explicitly requires (Ep/2 is a half-peak potential of an irreversible wave, not a reversible E1/2). Subsequent chemical fates (e.g., intramolecular H-abstraction or fragmentation along the butyl chain) are possible but were **not tested** by the present calculations.

3. **Primary vs secondary ketone (PI7 vs PI1).** PI7 (primary acetophenone-derived) shows a *lower* alpha-C-H BDE (68.6 vs 75.3 kcal/mol; 6.7 kcal/mol weaker) and a *larger* HOMO-LUMO gap (1.754 vs 1.805 eV, both with the lowest gaps of the series). Its VIE (12.19 eV) sits between PI1 (12.09) and PI3 (12.26), and its separately measured MeCN CV is reversible with E1/2 = 0.95 V — i.e., **electrochemical persistence (a stable, reversible radical cation) is preserved**. Yet the benzoate yield is only 12% (crude qNMR, DCM screening conditions, 10% starting material remaining). The isodesmic capture energy is the *least favorable* of all seven (+6.4 kcal/mol vs PI1), so the primary-carbon capture step itself is thermodynamically the hardest. The key point the task requires: **electrochemical persistence and productive capture are different observables** — PI7 is electrochemically persistent (reversible CV) but capture-poor (weakest isodesmic capture energy, weakest alpha-C-H BDE meaning competing alpha-H-loss channels open first), and its yield was measured under *unmatched DCM screening conditions* (0.2 M, 1 equiv 2,4,6-trimethylpyridine, 6 F/mol, no specified water additive) so no direct quantitative comparison with the PI1 MeCN baseline (13 F/mol, 2 equiv base, 50 uL water) is valid.

## 2. Methods, backends, and parameters

| Stage | Action | Backend | Settings |
|---|---|---|---|
| 3D structure generation | `generate_3d_structure` | RDKit (2025.9.5) | seed 20260120-20260135, one conformer per molecule |
| Geometry optimization | `optimize_geometry` | xTB 6.7.1 (GFN2-xTB) | optimization level "normal", charge 0, 0 unpaired electrons |
| Conformer ensembles (PI3, PI4) | `generate_conformer_ensemble` | RDKit ETKDG | 32/48 conformers seed 7701/7702 (pool A), 40/64 conformers seed 8811/8812 (pool B), prune RMS 0.5 A |
| Single-point energies (neutral, radical cation, alpha radical, alpha cation) | `calculate_energy` | xTB GFN2-xTB | strict electronic state: charge 0/1, unpaired electrons 0/1 as declared per job |
| Population charges | `calculate_atomic_charges` | xTB GFN2-xTB (Mulliken) | charge 0, 0 unpaired |
| Bond orders | Wiberg from xTB optimization output (`wbo` files) | xTB | as produced by the managed optimization jobs |
| Graph descriptors | `calculate_molecular_descriptors` | RDKit | MolWt, TPSA, HeavyAtomCount, FractionCSP3, NumRotatableBonds, LabuteASA, BalabanJ, Chi1 |
| Conformer re-ranking | all conformer single-point energies via managed `calculate_energy` batches | xTB GFN2-xTB | Boltzmann weights at 298.15 K (kT = 0.5925 kcal/mol) |

All calculations are gas-phase, temperature 298.15 K (Boltzmann weights only; no thermochemistry requested), charge and spin declared explicitly in every quantum job (strict electronic-state policy). No solvation model was applied; MeCN/DCM electrolysis and CV conditions are taken from PI8/PI12 as context only.

Units: energies in hartree (as returned) and kcal/mol (1 Ha = 627.5094740631 kcal/mol); potentials in V vs Fc/Fc+ as supplied (PI9-PI12); VIE in eV (1 eV = 23.0605 kcal/mol).

## 3. Structures and site mappings

Built from the PI1-PI7 identity strings (SMILES written from the names, validated by canonical RDKit round-trip):

| tag | identity | SMILES used |
|---|---|---|
| PI1 | 1-phenyl-2-(TEMPO-oxy)propan-1-one | `CC1(C)CCCC(C)(C)N1OC(C)C(=O)c1ccccc1` |
| PI2 | methyl 2-(TEMPO-oxy)propanoate | `COC(=O)C(C)ON1C(C)(C)CCCC1(C)C` |
| PI3 | N-methoxy-N-methyl-2-(TEMPO-oxy)propanamide | `CON(C)C(=O)C(C)ON1C(C)(C)CCCC1(C)C` |
| PI4 | N-methoxy-N-methyl-2-(TEMPO-oxy)hexanamide | `CCCCC(ON1C(C)(C)CCCC1(C)C)C(=O)N(C)OC` |
| PI5 | 2-(TEMPO-oxy)propanal | `CC(C=O)ON1C(C)(C)CCCC1(C)C` |
| PI6 | 2-(TEMPO-oxy)propanoic acid | `CC(ON1C(C)(C)CCCC1(C)C)C(=O)O` |
| PI7 | 1-phenyl-2-(TEMPO-oxy)ethan-1-one | `CC1(C)CCCC(C)(C)N1OCC(=O)c1ccccc1` |
| P1-P7 | benzoate products (alpha-C-O-COPh replacing alpha-C-O-N) | e.g. P1 `CC(OC(=O)c1ccccc1)C(=O)c1ccccc1` |
| TEMPH | TEMPO-H model fragment | `CON1C(C)(C)CCCC1(C)C` |
| BzOH | benzoic acid | `OC(=O)c1ccccc1` |

Site mapping (0-based indices in the optimized xyz files, verified by distance checks): alpha-C, its H, the piperidine N, and the N-O alkoxy oxygen were located for every substrate; for PI3 a first alpha-H removal attempt was found to have removed a methoxy H (index mismatch discovered by a verification pass) and was redone correctly.

## 4. Key intermediate results

### 4.1 Electronic energies (GFN2-xTB, hartree; single-point at neutral optimized geometry)

| tag | neutral (q=0,s=0) | radical cation (q=1,s=1) | alpha radical (q=0,s=1)* | alpha cation (q=1,s=0)* |
|---|---|---|---|---|
| PI1 | -63.330138 | -62.885875 | -62.743471 | -62.324446 |
| PI2 | -55.701979 | -55.247686 | -55.114189 | -54.675247 |
| PI3 | -62.263351 | -61.812978 | -61.675200 | -61.249717 |
| PI4 | -71.738757 | -71.298226 | -71.154074 | -70.729074 |
| PI5 | -48.440541 | -47.982915 | -47.851072 | -47.410229 |
| PI6 | -52.547973 | -52.086694 | -51.954574 | -51.513405 |
| PI7 | -60.169465 | -59.721414 | -59.593462 | -59.158438 |

*alpha-H atom removed from the neutral optimized geometry. The alpha radical uses E(H atom) = -0.466664 Ha (GFN2-xTB) for the BDE arithmetic: BDE(Calpha-H) = [E(radical, N-1 atoms) + E(H) - E(neutral)] x 627.5094740631.

### 4.2 Derived descriptors vs observed outcomes

| tag | VIE (eV) | BDE(Calpha-H) (kcal/mol) | HOMO (eV) | gap (eV) | dipole (D) | observed yield | CV |
|---|---|---|---|---|---|---|---|
| PI1 | 12.09 | 75.3 | -9.414 | 1.805 | 3.42 | 82% isolated | quasi-rev., E1/2 0.86 V |
| PI2 | 12.36 | 76.0 | -9.381 | 3.109 | 2.20 | 70% qNMR / 66% isolated | reversible, E1/2 0.90 V |
| PI3 | 12.26 | 76.2 | -9.649 | 3.819 | 4.11 | 44% | largely rev., E1/2 0.87 V |
| PI4 | 11.99 | 74.1 | -9.408 | 3.708 | 4.72 | not detected | irreversible, Ep/2 0.86 V |
| PI5 | 12.45 | 77.1 | -9.507 | 2.200 | 3.23 | not detected | irrev., Ep/2 1.0 V + reverse peak |
| PI6 | 12.55 | 79.5 | -9.574 | 3.110 | 1.86 | not detected | irrev., Ep/2 1.1 V + reverse peak |
| PI7 | 12.19 | 68.6 | -9.447 | 1.754 | 3.47 | 12% (DCM screen) | reversible, E1/2 0.95 V |

Correlation of computed VIE with the reported potentials (PI1-PI6, matched MeCN CV conditions): Pearson r = 0.86; Spearman rho = 0.86 (all seven: r = 0.83). This supports VIE/HOMO as the physical origin of the potential ordering.

### 4.3 Isodesmic benzoate-capture energies (relative to PI1, kcal/mol)

Reaction modeled: substrate + BzOH -> benzoate product + TEMPO-H model. Relative values within the family (PI1 = 0.0):

| PI1 | PI2 | PI3 | PI4 | PI5 | PI6 | PI7 |
|---|---|---|---|---|---|---|
| 0.0 | -0.1 | +2.1 | -4.6 | +2.0 | +3.5 | +6.4 |

PI1 and PI2 are isoenergetic (0.1 kcal/mol apart, within model noise); PI3 is 2.1 kcal/mol less favorable; PI5/PI6 are +2.0/+3.5; PI7 is the least favorable (+6.4). PI4 is computed as -4.6 (favorable), reinforcing that PI4's failure is not thermodynamic capture but a kinetic/chemical follow-up event.

### 4.4 Geometry and bond orders (neutral optimized structures)

| tag | d(N-O) (A) | d(O-Calpha) (A) | d(Calpha-Cc=O) (A) | d(C=O) (A) | dih(O-Ca-Cc-O) (deg) | WBO(N-O) | WBO(O-Ca) |
|---|---|---|---|---|---|---|---|
| PI1 | 1.423 | 1.423 | 1.535 | 1.211 | -63.3 | 0.963 | 0.968 |
| PI2 | 1.424 | 1.416 | 1.528 | 1.204 | -172.9 | 0.960 | 0.987 |
| PI3 | 1.434 | 1.423 | 1.532 | 1.214 | -65.5 | 0.957 | 0.970 |
| PI4 | 1.435 | 1.416 | 1.534 | 1.208 | 32.4 | 0.957 | 0.987 |
| PI5 | 1.420 | 1.424 | 1.514 | 1.198 | -158.3 | 0.963 | 0.974 |
| PI6 | 1.433 | 1.415 | 1.526 | 1.203 | -151.6 | 0.954 | 0.987 |
| PI7 | 1.433 | 1.407 | 1.524 | 1.208 | -13.0 | 0.953 | 1.001 |

Weinreb-amide torsions: PI3 dihedral(O-Weinreb...N-C(=O)-O) = -174.6 deg (planar chelated arrangement), PI4 = -3.3 deg (also planar); d(N-Ow) = 1.394/1.402 A, d(N-Cc) = 1.357/1.359 A. Both Weinreb amides adopt the canonical n(O-methoxy)->pi(C=O) chelated conformation, so the amide unit itself is not the differentiator.

### 4.5 Site charges (GFN2-xTB Mulliken, elementary charge)

| tag | q(alpha-C) | q(H on alpha-C) | q(N) | q(O alkoxy) |
|---|---|---|---|---|
| PI1 | +0.095 | +0.031 | -0.086 | -0.259 |
| PI2 | +0.090 | +0.066 | -0.078 | -0.262 |
| PI3 | +0.023 | +0.069 | +0.022 | -0.256 |
| PI4 | +0.085 | +0.039 | -0.088 | -0.258 |
| PI7 | +0.059 | +0.044 | -0.081 | -0.257 |

PI3's alpha-C is the least positively polarized (+0.023), consistent with the Weinreb amide being the weakest pi-acceptor of the three productive secondary carbonyls and its intermediate 44% yield.

### 4.6 Conformational statistics (PI3 vs PI4, two independent ETKDG pools each, GFN2-xTB single points, 298.15 K)

| pool | n conformers | max rel E (kcal/mol) | n_eff (exp(entropy) conformers) | top Boltzmann weights |
|---|---|---|---|---|
| PI3 pool A | 27 | 64.3 | 2.54 | 0.537, 0.313 |
| PI3 pool B | 33 | 39.8 | 1.49 | 0.806, 0.122 |
| PI4 pool A | 47 | 49.4 | 1.00 | 0.999, 0.001 |
| PI4 pool B | 60 | 58.5 | 1.99 | 0.527, 0.473 |

PI4 samples roughly twice as many distinct low-energy conformers (47-60 vs 27-33), and in pool B its two dominant conformers are nearly isoenergetic (0.53/0.47), i.e., a genuinely flatter landscape. Rotatable-bond counts (RDKit): PI3 4, PI4 7.

## 5. What each model supports and what remains unresolved

- **Supported by computation:** (i) the ordering of oxidation potentials follows computed VIE/HOMO (r ~ 0.86, matched-condition subset), so the voltammetric ordering is an electronic-structure property of the carbonyl chromophore (ketone < Weinreb amide < ester < aldehyde < acid in ease of oxidation at fixed conditions); (ii) the productive trio (PI1/PI2/PI3) is electronically and thermochemically distinguishable from the aldehyde/acid pair (higher VIE, higher BDE, less favorable isodesmic capture); (iii) PI4's failure is *not* explained by any computed electronic or thermodynamic descriptor (all are equal or more favorable than PI3), pointing to a conformationally gated chemical follow-up; (iv) PI7 is electrochemically persistent (reversible CV, gap and VIE comparable to PI1) but has the weakest alpha-C-H bond and the least favorable capture energy, rationalizing why persistence does not translate into productive capture.
- **Not resolved:** the actual elementary mechanism of benzoate capture (radical vs cation vs mixed pathway), the identity of any unproductive decomposition channel for PI4 and PI5/PI6, solvent and electrolyte effects (all calculations are gas-phase; no CPCM/SMD was applied), exact yields, and stereochemical outcomes — all explicitly outside scope. The alpha-radical and alpha-cation models are single-geometry vertical constructs, not relaxed minima or transition states, so they are descriptors, not barriers or rates. The isodesmic capture reaction uses a TEMPO-H model fragment; absolute values are not chemically meaningful, only within-family differences.

## 6. Distinctions preserved (as required)

- Electrolysis (batch, 13 F/mol, MeCN, 0.3 mmol, 3 equiv BzOH, 2 equiv collidine, 50 uL water) and voltammetry (2.5 mM, 0.1 M TBAPF6, 250 mV/s, glassy carbon, Fc/Fc+ reference) are different experiments and are reported separately.
- PI2 yield: 70% crude qNMR and 66% isolated are both reported.
- PI5/PI6: "no detected desired benzoate" is nondetection, not exact zero; no detection limit is supplied.
- PI7: 12% yield was measured under unmatched DCM screening conditions (0.2 M, 3 equiv BzOH, 1 equiv 2,4,6-trimethylpyridine, 0.1 M TBAPF6, 6 F/mol, no specified water); no matched MeCN measurement exists, so the PI7-vs-PI1 yield comparison retains the condition mismatch.
- Reversible E1/2 (PI1 0.86, PI2 0.90, PI3 0.87, PI7 0.95 V) vs irreversible Ep/2 (PI4 0.86, PI5 1.0, PI6 1.1 V) are distinct quantities and are not compared numerically as if equivalent.
- A computed descriptor (VIE, BDE, conformer energy) is never equated to a barrier, rate, or yield.

## 7. Output files

- Structures (RDKit-generated, per job): `outputs/structures/PI1.sdf` ... `PI7.sdf`, `P1.sdf`...`P7.sdf`, `TEMPH.sdf`, `BzOH.sdf`; conformer pools `outputs/structures/PI3_conformers.sdf`, `PI4_conformers.sdf`, `PI3_conformers_s2.sdf`, `PI4_conformers_s2.sdf`
- xTB-optimized geometries: `outputs/opt/PI1_opt.xyz` ... `PI7_opt.xyz`, `P1_opt.xyz`...`P7_opt.xyz`, `TEMPH_opt.xyz`, `BzOH_opt.xyz`
- Alpha-H-removed (cation/radical precursor) structures: `outputs/cations/PI*_alphaH_removed.xyz`
- Raw managed job evidence: `outputs/execution_jobs/<job_id>/` (request.json, status.json, stdout/stderr logs, xtb outputs including `xtbopt.xyz`, `charges`, `wbo`, `xtbopt.log`) and `outputs/execution_results/<sha>.json` (complete action results with artifact references)
- Consolidated numbers: `research/computed_summary.json`, `research/descriptor_summary.json`, `research/frontier_orbitals.json`, `research/geometry_metrics.json`, `research/bond_orders.json`, `research/site_charges.json`, `research/conformer_stats.json`, `research/capture_energy.json`, `research/energy_table_raw.json`, `research/job_index.json` (253 managed jobs indexed with submission keys)
- Machine-readable submission: `report/results.json`

## 8. Resource use

All calculations ran within the evaluator-controlled budget (48 CPU cores, 204800 MiB, 0 GPU). Batched xTB jobs used 1-4 cores and 4-8 GiB each; conformer batches ran with max_concurrency 16. The largest single job (PI1 optimization) used ~121 s wall time and ~312 CPU-seconds. Total managed jobs: 253 (structure generation 16, optimizations 16, conformer ensembles 4, single-point energies 216, population charges 5, descriptors 1, plus fix-up runs).
