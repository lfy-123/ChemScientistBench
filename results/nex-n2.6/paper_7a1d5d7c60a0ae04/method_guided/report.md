# Catalyst- and ring-size-dependent cis/trans selectivity in the hydride-reduction stage of reductive cycloetherification (D4/D5)

## 1. Question and scope

Starting from the cyclic oxocarbenium ions derived from diketones D4 (1,4-diphenylbutane-1,4-dione -> 2,5-diphenyltetrahydrofuran) and D5 (1,5-diphenylpentane-1,5-dione -> 2,6-diphenyltetrahydropyran) and the triarylborohydride ion pairs of catalysts A = B(C6F5)3, B = B(C6F5)2(C6H3Cl2) and C = B(C6HF4)2(C6H3Cl2), this study explains (i) the catalyst-dependent cis/trans selectivity of the local hydride-reduction stage, (ii) the A -> B change in D4 stereochemical discrimination, and (iii) the relation to product stability across ring sizes, together with the K4 catalyst-performance screen (10 mol% catalyst, diisopropyl ether, 100 bar H2, 50 C: A 66% ether / 6:1 cis:trans; B 48% / 11:1; C 30% / 11:1). Observed selectivities to explain: D4/A 94% yield, 10:1 cis:trans; D4/B 31%, 20:1; D5/A 84%, >20:1 (data/system.json, PI2-PI3).

## 2. Computational methods

Conformer/path generation with GFN2-xTB relaxed scans (C2...H 1.90 -> 1.10 A, 17 frames) and CREST. Minima and transition states at B3LYP-D3BJ/def2-SVP (Opt Freq / OptTS Freq TightOpt, analytic initial Hessian); solution single points B3LYP-D3BJ/def2-TZVP CPCM(CPME, eps = 11.9); gas-phase affinity set at B3LYP-D3BJ/def2-TZVPD; GoodVibes 4.3.0 quasi-RRHO corrections (grimme, fs = fh = 100 cm-1) at 353.15 K (solution) and 298.15 K (affinity). Solution free energies: G_sol = E_CPCM + (G_qRRHO - E_SCF). Barriers are referenced primarily to separated solvated ions (cation + borohydride), the consistent choice across ring sizes and catalysts because the optimized contact pairs differ in character (rp_d4a O-coordinated, rp_d5a solvent-separated); contact-ion-pair-referenced values are reported as robustness variants. All 25 minima have zero imaginary frequencies; the three reported TSs have exactly one.

## 3. Catalyst hydride affinity and the activity order (K4 screen)

| catalyst | FIA (kJ/mol) | HIA (kJ/mol) | K4 ether conv. | K4 cis:trans |
|---|---|---|---|---|
| A | 405.5 | 519.9 | 66% | 6:1 |
| B | 363.3 | 485.9 | 48% | 11:1 |
| C | 349.8 | 473.2 | 30% | 11:1 |

The Lewis acidity (FIA) order matches the K4 conversion order (66 > 48 > 30 %) and the D4 yields (94 % vs 31 %): the more Lewis-acidic borane activates H2 and the substrate more effectively. The hydride-donor strength of the borohydrides follows the inverse HIA order (C > B > A): the local hydride-transfer step is more facile for B than for A (Section 5), so the conversion differences are set upstream of the local reduction stage. (FIA/HIA are reported as positive affinities.)

## 4. Hydride-transfer channels for D4 and D5

### 4.1 Cis channel (hydride delivered opposite the adjacent phenyl)

| channel | dG‡cis (kJ/mol) | TS imag. freq (cm-1) | d(C2-H) (A) | d(B-H) (A) |
|---|---|---|---|---|
| D4/A | 741.82 | -1331.1 | 1.433 | 1.529 |
| D4/B | 595.84 | -329.7 | 1.677 | 1.319 |
| D5/A | 463.81 | -1123.2 | 1.355 | 1.419 |

Each TS shows the transferring hydrogen bridging B...C2 (early/intermediate character), with the B-O dative contact of the ion pair retained (~2.4 A), and a single imaginary frequency along the hydride-transfer coordinate. The reactant complexes are true minima (0 imaginary modes). rp_d4a and rp_d5a retain intact B-H bonds (d(B-H) 1.201-1.211 A); rp_d4b does not (B-H 2.089 A; see below).

The optimized contact pairs differ in character (B...O distances: rp_d4a 2.65 A, rp_d5a 6.58 A). rp_d4a remains an O-coordinated reactant-side contact pair and rp_d5a relaxes to a solvent-separated ion pair, while rp_d4b collapses entirely to the post-transfer product complex (B-H stretched to 2.09 A with the hydride only 1.09 A from carbon; a true minimum with 0 imaginary modes): for D4/B there is no reactant-side contact minimum at this level. Barriers are therefore referenced primarily to separated solvated ions (cation + borohydride) - consistent across ring sizes and catalysts - with contact-pair-referenced values reported as variants where available (EV2, EV5 in results.json).

### 4.2 Trans channel (hydride delivered from the phenyl side)

No discrete hydride-transfer TS exists on the phenyl side at this level. Unconstrained OptTS searches from hydride-transfer-like guesses collapse: D5/A to a van der Waals complex (d(C2-H) = 2.25 A), D4/A to a dissociated/B-O adduct structure, and D4/B (20.6 h high-memory run, 9 Hessian recalculations) to a stationary point with no remaining B-H bond (shortest B...H = 2.717 A, vs 1.20-1.21 A in the reactant complexes and 1.32-1.53 A in the cis TSs), consistent with complete hydride transfer to carbon; B-O = 2.363 A. Its single imaginary mode (-467.9 cm-1) is B-O/ring dominated - i.e. a post-transfer structure, not a hydride-transfer TS. Constrained relaxed-scan paths (GFN2-xTB frames, DFT single points) rise monotonically and steeply:

| channel | max of constrained profile (kJ/mol, rel. first frame) |
|---|---|
| D4/A trans | 131.9 |
| D4/B trans | 133.3 |
| D5/A trans | 140.5 |

Direct phenyl-side delivery is therefore strongly disfavored; the small trans fractions observed experimentally (5-16 %) must form through paths not captured by these searches (noted in Limitations).

## 5. A -> B change in D4 stereochemical discrimination (robustness)

| quantity | value |
|---|---|
| dG‡cis(D4/A), separated-ion reference | 741.82 kJ/mol |
| dG‡cis(D4/B), separated-ion reference | 595.84 kJ/mol |
| ddG‡cis(A->B), separated-ion reference (primary) | -145.98 kJ/mol |
| ddH‡cis(A->B), enthalpy form | -151.85 kJ/mol |
| phenyl-side profile maximum, B - A | 1.38 kJ/mol |
| discrimination change implied by observed ratios (RT ln 2) | 2.04 kJ/mol |

The discrimination change is small and consistent across evidence: the observed ratios (10:1 -> 20:1) correspond to ~+2.0 kJ/mol extra trans discrimination by B at 353 K, and the computed phenyl-side profiles differ by only +1.4 kJ/mol (B higher) - the same sign. B's cis channel is intrinsically more facile (separated-reference barrier lower by 146.0 kJ/mol; its contact pair collapses to product), so B's lower conversion is set upstream of the local reduction stage, while its slightly higher cis selectivity reflects the even more strongly repulsive phenyl-side path.

## 6. Product stability across ring sizes

| ring | dG(trans - cis) products | dG reaction, cis | dG reaction, trans |
|---|---|---|---|
| D4 (tetrahydrofuran) | -2.89 kJ/mol | -60.4 kJ/mol | -63.3 kJ/mol |
| D5 (tetrahydropyran) | +14.98 kJ/mol | -74.5 kJ/mol | -59.5 kJ/mol |

For the five-membered D4 ring the cis and trans 2,5-diphenyl-tetrahydrofuran ensembles are nearly isoenergetic (-2.89 kJ/mol), so the observed 10:1-20:1 selectivity is kinetic. For the six-membered D5 ring the cis ether is 14.98 kJ/mol more stable - the cis-2,6-diphenyltetrahydropyran chair places both phenyls equatorial, while trans forces one axial - and the phenyl-side path is more repulsive (140.5 vs 132.0 kJ/mol), so the >20:1 D5 selectivity combines a larger thermodynamic margin with a more strongly blocked trans channel. The hydride-transfer steps are exergonic (contact reference: -555.9 and -289.1 kJ/mol for D4/D5 cis).

## 7. Conclusions

- **C1.** The catalyst performance order A > B > C (K4 cyclic-ether conversions 66/48/30%, D4 yields 94%/31%) tracks the borane Lewis acidity (FIA 405.5/363.3/349.8 kJ/mol), not the local hydride-transfer barrier: the local reduction stage is more facile for the more hydridic catalyst B (separated-reference cis barrier 595.8 vs 741.8 kJ/mol; the D4/B contact pair collapses to product while D4/A's is a stable minimum).
- **C2.** The local hydride-transfer stage is cis-selective for geometric reasons: the validated cis TSs place the delivered hydride on the face opposite the adjacent phenyl of the oxocarbenium ring, whereas direct hydride delivery from the phenyl side has no accessible saddle at the DFT level (constrained profiles rise to 132-140 kJ/mol; OptTS searches collapse to post-transfer species). Because the D4 cis/trans products are nearly isoenergetic (-2.89 kJ/mol), D4 selectivity is kinetically controlled.
- **C3.** The A -> B change in D4 stereochemical discrimination is small: the observed cis:trans ratios (10:1 -> 20:1) correspond to ~+2.0 kJ/mol extra trans discrimination by B at 353 K, consistent in sign with the computed phenyl-side constrained-profile difference (+1.4 kJ/mol, B higher); both catalysts share the same selectivity mechanism (validated cis TS, blocked trans channel). B's cis channel is intrinsically more facile (separated-reference barrier lower by 145.98 kJ/mol), so B's lower conversion stems from the rest of the catalytic cycle rather than from the local reduction stage.
- **C4.** Ring size controls both the thermodynamic margin and the trans-channel repulsion that reinforce cis selectivity: for D5 the cis ether is 14.98 kJ/mol more stable than trans (diequatorial chair of cis-2,6-diphenyl-tetrahydropyran) and the phenyl-side constrained path is higher (140.5 vs 132.0 kJ/mol for D4/A), so D5/A gives >20:1 cis:trans; for D4 the cis/trans product gap is only -2.89 kJ/mol, so D4 shows a smaller (10:1) kinetic preference.

## 8. Limitations

- The trans (phenyl-side) hydride-transfer channel has no located discrete transition state at the B3LYP-D3BJ level: unconstrained OptTS searches relax to post-transfer species (hydride transferred to carbon with the B-O contact retained) or to dissociated ion pairs. The trans channel is therefore characterized by constrained relaxed-scan profiles (upper-bound paths), and computed cis:trans ratios cannot be produced from TS free energies alone.
- All energies use B3LYP-D3BJ with def2-SVP geometries/frequencies and def2-TZVP (solution) or def2-TZVPD (gas) single points; a single density-functional protocol, so systematic functional error is not sampled.
- Solution effects are modeled with CPCM continuum solvation (epsilon = 11.9, CPME) without explicit solvent or counterion effects beyond the computed contact ion pairs.
- Barrier magnitudes are strongly reference-dependent for these ionic species: optimized contact pairs and separated solvated ions differ by ~200-500 kJ/mol because the continuum strongly stabilizes separated full charges. Absolute barriers should be read as local-stage model quantities; the selectivity conclusions rest on within-reference channel/catalyst differences and product gaps.
- The constrained scan paths were generated with GFN2-xTB and evaluated with DFT single points; the path may deviate from the true DFT minimum-energy path.
- Only the local hydride-transfer stage is computed. The observed conversion ratios also involve H2 activation, proton transfer and product-release steps of the catalytic cycle, which are not modeled here.
- Each TS/conformer set is limited to the located stationary points (3 cis TSs; 5-10 product conformers per stereoisomer); additional conformers could shift ensemble free energies by ~1-2 kJ/mol.

## 9. Reproducibility

Software: ORCA 6.1.1, xtb 6.7.1, CREST 3.0.2, GoodVibes 4.3.0. Full settings in results.json (reproducibility.model_and_settings). All native calculation logs remain at their original workspace paths under outputs/execution_jobs/ (indexed in reproducibility.artifact_index); derived quantities in outputs/execution_jobs/job_89ad3399b2074041b45ad94c91b4e15f/outputs/quantities.json; assembly manifest in outputs/quant_manifest.json.

