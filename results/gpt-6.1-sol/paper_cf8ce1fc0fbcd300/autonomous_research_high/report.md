# case_03: competition in methanol functionalization of S

**Completed within the stated computational model.** At 298.15 K in CPCM dichloromethane, formation through the calculated capture pathways favors **P3, then P2, then P1**, while neutral-product Gibbs stability favors **P2, then P3, then P1**. Thus formation competition and product stability favor different products. Relative neutral Gibbs energies are P2 **0.00**, P3 **2.18**, and P1 **7.03 kcal/mol**. These are calculated preferences for the selected mechanism and sampled structures, not experimental yields or equilibrium fractions.

Neutral energies support P1 → P2 **-7.03 kcal/mol**; P1 → P3 **-4.85 kcal/mol**; P3 → P2 **-2.18 kcal/mol**, conditional on exchange being accessible. P2 is the thermodynamic sink among these three products. Unspecified acid activity prevents an absolute overall S-referenced barrier or redistribution rate prediction.

## Identities, mapping and mechanism

Full supplied substituents were retained; no molecule was truncated. S is neutral C18H18F2OSi and the products are neutral C11H10F2O, all closed-shell singlets. O-protonated S (SH), cyclopropenyl cation and capture/proton-relay clusters are +1 singlets. Supplied SMILES and atom/bond graphs define the structures. Undefined stereocenters are not treated as experimentally known dominant configurations; mirror images are equivalent in this achiral model.

Physical A101 (CHF2-bearing), B102 (Ph-bearing), and C103 (H-bearing ring carbon) are separate from molecule-local JSON atom_id. No chemical-name numbering is used.

| Physical label | S atom_id | P1 atom_id | P2 atom_id | P3 atom_id |
|---|---:|---:|---:|---:|
| A101 | 5 | 10 | 3 | 11 |
| B102 | 9 | 3 | 7 | 4 |
| C103 | 16 | 14 | 14 | 3 |

Incoming O302/methyl301 correspond to product atom_id 2/1. Original O204/Si202 correspond to S atom_id 4/2. The new connectivities are **B–O/P1**, **A–O/P2**, and **C–O/P3**. Full mappings and hydrogen orders: [model manifest](../outputs/model_manifest.json), [relay manifest](../outputs/relay_manifest.json).

The selected mechanism is O-protonated S cleavage to cyclopropenyl cation + dimethylphenylsilanol, followed by methanol capture at each ring carbon with a second methanol proton relay. Every capture branch has **cation+2MeOH = C12H15F2O2+**, charge +1, singlet. Covalent endpoints have the Pi connectivity and a proton shared between product O and relay MeOH. Their compositional representation Pi+MeOH2+ is not asserted to be a separated pair. Deprotonation would give neutral Pi. Overall neutral stoichiometry is **S+MeOH→Pi+dimethylphenylsilanol**.

The experimental MeOH 3 equiv/TMSCl 5 mol% defines the acidic-medium context, without a microscopic activity or acid concentration. Explicit TMSCl chemistry, chloride counterion and explicit DCM molecules were omitted. Conclusions are conditional on the tested route; direct substitution/desilylation alternatives were not ruled out.

## Dependency-ordered workflow and method

1. **Screening:** managed RDKit ETKDGv3 (36 embeddings, seed 7303), MMFF94/UFF, retaining up to three distinct conformers per identity. Pilots were reused.
2. **Refinement:** independent ORCA 6.1.1 r2SCAN-3c/CPCM(DCM) optimizations/Hessians and wB97X + separate D4/def2-TZVP single points screened products, cleavage and capture. Independent inputs in shared Action stages were batched. Relaxed scans seeded unconstrained saddle searches.
3. **Validation:** direct hybrid OptTS/NumFreq refined all three capture saddles. Normal modes and opposite ±0.15 Å maximum-atom displacements seeded unconstrained endpoint optimizations. Soft modes justified tighter geometry refinement, independently validated by analytic hybrid/CPCM Hessians. The successful analytic pilot was reused; the refined P3 mode was followed in both directions with new Opt/Freq jobs.
4. **Analysis:** complete managed records supplied matched-inventory Gibbs arithmetic and report assembly. Saved submissions/jobs were reconciled after interruptions; no infrastructure-triggered replacement calculations were launched.

Primary calculations use **ORCA 6.1.1, wB97X with separate D4, def2-TZVP, RIJCOSX, DEFGRID3, CPCM dichloromethane**, native hybrid geometries and native hybrid thermal corrections. P1/P2 saddle and neutral precursor optimizations use TightSCF/TightOpt; soft-mode repairs use VeryTightSCF/VeryTightOpt, and analytic validation uses VeryTightSCF. Exact state, resource and optimizer settings are in each native deck, linked by the [evidence index](evidence_index.md).

Thermochemistry adopts **298.15 K**, **ORCA Grimme QRRHO entropy damping 100 cm−1**, harmonic vibrational enthalpy, symmetry number 1, and **1 M per species**. Imaginary saddle modes are excluded by native thermochemistry; no residual negative minimum mode is ignored in the primary dataset. Full spectra are retained.

G1M = G1atm + RT ln(0.082057366*T), with R = 3.166811563×10−6 Eh/K; 1 Eh = 627.509474 kcal/mol.

The separate baseline scheme is G(hybridSP+r2SCANthermal) = E(hybrid)+G(r2SCAN)−E(r2SCAN). It is never silently mixed with direct-hybrid Gibbs values. Earlier native combined wB97X-D4 keyword calculations invoked a different functional and are excluded: [method audit](../outputs/method_audit_note.md).

All scientific scripts used managed jobs in the single **quantum** runtime. NumPy 2.4.6 and RDKit 2025.9.5 were declared where used. Two new native endpoints each used 16 cores/32,000 MB; the seven analytic stage jobs each used 6 cores/24,000 MB. Combined reservations stayed within 48 cores/204,800 MB.

## Actual evidence for three connectivities

| Product | Entrance C–O, Å | Saddle C–O, Å | Covalent endpoint C–O, Å | Endpoint ring C=C, Å | Imaginary frequency, cm−1 |
|---|---:|---:|---:|---:|---:|
| P1 | 3.0716 | 1.9303 | 1.4850 | 1.2941 | -289.85 |
| P2 | 2.5945 | 1.9446 | 1.4709 | 1.2988 | -246.93 |
| P3 | 2.5792 | 1.9987 | 1.4865 | 1.3029 | -237.80 |

**P1:** One −289.85 cm−1 B–O-forming mode; opposite displacements change B–O by 0.514 Å. Plus optimization reaches cation/two-MeOH entrance; minus reaches B–O-bonded P1 with A=C. Soft endpoint curvature was removed by tighter optimization; final independent analytic Hessians have no negative frequencies. [Mode](../outputs/P1_hybrid_TS_validation.json), [thermochemistry](../outputs/P1_hybrid_TS_thermo.json), [refined endpoints](../outputs/analytic_final_characterization.json).

**P2:** One −246.93 cm−1 A–O-forming mode; opposite displacements change A–O by −0.478 Å. Minus reaches a noncovalent entrance, subsequently refined and analytically characterized; plus reaches P2 with A–O and B=C. Both accepted endpoints have no negative frequencies. [Mode](../outputs/P2_hybrid_TS_validation.json), [thermochemistry](../outputs/P2_P3_hybrid_saddles_thermo.json), [product](../outputs/P2_hybrid_plus_characterization.json), [refined entrance](../outputs/analytic_final_characterization.json).

**P3:** The original saddle's secondary −3.462 cm−1 relay-MeOH mode invalidated strict first-order assignment. Tighter geometry refinement plus independent analytic Hessian gives exactly one **−237.80 cm−1** C–O-forming mode; opposite displacements change C–O by **0.522 Å**. Refined/original aligned all-atom RMSD is **0.00678 Å**. New plus optimization reaches cation/two-MeOH entrance; new minus reaches C–O-bonded P3 with A=B. Both converge and both analytic Hessians have no negative frequencies. [Refined saddle](../outputs/analytic_final_characterization.json), [mode seeds](../outputs/P3_refined_analytic_mode_seeds/P3_saddle_mode6_plus.xyz), [new endpoints](../outputs/P3_refined_endpoint_characterization.json), [submission receipts](../outputs/P3_refined_endpoint_submissions.json).

No IRC is claimed. Assigned reaction modes, opposite seeds, native unconstrained optimization trajectories and chemically assigned final minima supply connectivity evidence; optimizer frames are not represented as dynamical trajectories.

Eight precursor Opt/NumFreq jobs were cancelled during numerical Hessians after geometry convergence. Their incomplete/initial Hessians are excluded. Independent analytic Hessians link to the saved optimized XYZ geometries exactly. ORCA Hessian coordinates are in Bohr and translated relative to XYZ; after unit conversion/removing translation, maximum atom deviations are below 3×10−8 Å in the eight-state validation. [Program](../code/characterize_analytic_stage.py), [complete characterization](../outputs/analytic_final_characterization.json), [staged evidence archive](../outputs/analytic_final_evidence.tar), [analytic submissions](../outputs/analytic_curvature_submissions.json).

## Comparable formation and neutral stability

| Product | Saddle above cation+2MeOH | Local forward barrier | Local reverse barrier | Relative neutral G |
|---|---:|---:|---:|---:|
| P1 | 15.764 | 9.109 | 4.636 | 7.030 |
| P2 | 11.969 | 5.588 | 7.500 | 0.000 |
| P3 | 9.755 | 3.379 | 5.458 | 2.184 |

All values are **Gibbs energies, kcal/mol**, 298.15 K, CPCM DCM, 1 M. Local barriers reference each connected entrance/product cluster and omit association costs. Common-reference energies include the standard-state cost of combining separated cation and two MeOH. They are not overall S-referenced activation energies.

Common reference: G(cation)+2G(MeOH) = −584.6624440054673 + 2(−115.71386524546726) = **−816.0901744964018 Eh**.

Saddle G1M values: P1 **−816.0650523154673**, P2 **−816.0711011054673**, P3 **−816.0746282754673 Eh**.

ΔG‡common(i) = [G(TSi)−G(cation)−2G(MeOH)]×627.509474.

For P3: [−816.0746282754673−(−816.0901744964018)]×627.509474 = **9.755400921 kcal/mol**.

Local forward/reverse expressions are [G(TSi)−G(entrance_i)]×627.509474 and [G(TSi)−G(product_cluster_i)]×627.509474. All absolute values and the final P3 endpoint substitution are in the [comparison JSON](../outputs/direct_hybrid_comparison_final.json) and [CSV](../outputs/direct_hybrid_comparison_final.csv).

P3's saddle is **2.213 kcal/mol** below P2; P2 is **3.796 kcal/mol** below P1. This favors P3>P2>P1 within the accessible modeled reactive ensembles. Entrance populations, ion pairing and acid-dependent protonation are not known.

| Product | Neutral G1M, Eh |
|---|---:|
| P1 | -699.959295785467 |
| P2 | -699.970498405467 |
| P3 | -699.967017665467 |

ΔGredistribution(i→j) = [G(Pj)−G(Pi)]×627.509474.

For P3→P2: [−699.9704984054672−(−699.9670176654672)]×627.509474 = **−2.184197327 kcal/mol**.

Neutral C–O distances are P1 1.405/P2 1.410/P3 1.406 Å, with A=C/B=C/A=B respectively; every neutral product is a converged minimum without negative frequencies. Relative electronic energies also order P2<P3<P1 (P3 2.12/P1 7.33 kcal/mol). Thermal corrections preserve that order. [Full neutral/mapped-bond characterization](../outputs/analytic_final_characterization.json), [managed final assembly](../code/assemble_final_results.py).

## Cleavage and balanced neutral reaction: separate context and sensitivity

The hybrid-SP/r2SCAN-thermal calculation supports O-protonated S cleavage. Its accepted saddle has one −209.17 cm−1 mode, A101–O204 1.813 Å, Si202–O204 1.752 Å, and A–O mode response 0.465 Å. Opposite optimized endpoints give SH (A–O 1.568 Å) and noncovalent cation/silanol (A–O 2.690 Å, Si–O 1.682 Å), both characterized minima. Local forward/reverse barriers are **1.644/9.204 kcal/mol**; complex/separated ionization Gibbs energies are **−7.560/−11.102 kcal/mol**, relative to already-protonated SH.

ΔG‡cleavage = [G(TS)−G(SH)]×627.509474
= [−1261.4365510689358−(−1261.4391713205412)]×627.509474
= **1.644232707 kcal/mol**.

These mixed-level values are not added to direct-hybrid capture values. [Cleavage mode](../outputs/SH_fine_TS_validation.json), [SH endpoint](../outputs/SH_minus_endpoint_validation.json), [cation/silanol endpoint](../outputs/SH_plus_endpoint_validation.json), [arithmetic](../outputs/SH_connected_path_energies.json).

Balanced neutral stoichiometry: **S+MeOH→Pi+dimethylphenylsilanol**.

| Product | Balanced neutral ΔG, kcal/mol |
|---|---:|
| P1 | +2.529 |
| P2 | −3.969 |
| P3 | −1.658 |

ΔGneutral(i) = [G(Pi)+G(silanol)−G(S)−G(MeOH)]×627.509474.

For P2:
[−699.9735314739423−676.7923746491641+1261.045240631384+115.71433999087425]×627.509474
= **−3.969311710 kcal/mol**.

These matched hybrid-SP/r2SCAN-thermal values use baseline products, distinct from the direct-hybrid primary table. Two neutral species occur on each side, so net standard-state correction cancels. [Complete inventory/arithmetic](../outputs/neutral_balanced_reactions_final.json), [CSV](../outputs/neutral_balanced_reactions_final.csv), [program](../code/analyze_neutral_balance.py), [S minimum](../outputs/S_fine_thermo.json).

Baseline relative neutral values are P3 **2.31**, P1 **6.50 kcal/mol** above P2; r2SCAN-only values are P3 2.69/P1 7.69. Limited equal-degeneracy conformer sums preserve the order. Baseline connected saddle energies above the matched separated reference are P1 **15.706**, P2 **10.876 kcal/mol**, consistent with P2 capture being easier than P1. No accepted comparable baseline P3 saddle was obtained. [Product sensitivity](../outputs/product_stability.json), [P1 baseline](../outputs/P1_fine_connected_energies.json), [P2 baseline](../outputs/P2_connected_path_energies.json).

## Redistribution and limitations

Neutral energies supply a driving force toward P2. Reverse capture branches reach the common cation/two-MeOH composition and provide a candidate acid-mediated exchange route. The local reverse barriers apply to proton-sharing clusters. Neutral Pi→cation exchange additionally requires protonation/speciation; its complete kinetics were not quantified. Therefore these energies support redistribution direction, without asserting full equilibration, experimental ratios or time scales.

Finite conformer/orientation searches, continuum solvation, omitted counterion and unknown acid activity limit numerical precision and extrapolation. No experimental ranking was supplied or used. Direct substitution/desilylation alternatives remain untested.

Scan boundaries, forward-site drift, optimizer maxima, unconverged NEB and failed/cancelled saddle searches are excluded as barriers. The original two-mode P3 candidate and soft endpoint candidates are excluded as accepted stationary states. Public evidence is retained in the [prior catalog](../outputs/prior_evidence_catalog.json) and [archived provisional results](../outputs/baseline_and_provisional_results_archive.json). The [evidence index](evidence_index.md) links native inputs, outputs, geometries and Hessians; [results.json](results.json) supplies structured metrics, claims and unresolved limitations.
