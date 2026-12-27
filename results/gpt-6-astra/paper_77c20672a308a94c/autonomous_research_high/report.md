Replacing terminal BDD with 3T-CN produces a modestly harder-to-ionize, more polar finite donor segment, together with a more twisted and more torsionally compliant terminal junction. For the lower-energy sampled conformers, PBE0-D4 gives HOMO energies of **−5.3449 → −5.4073 eV** and vertical ionization energies of **5.9939 → 6.0590 eV**. The terminal junction departs from planarity by **6.99° → 25.54°**. These are results for the specified four-residue backbones, not extrapolations from one isolated unit.

The mechanism is not a transferable “CN lowers the polymer HOMO” rule. Isolated 3T-CN is harder to ionize than isolated BDD, but the incorporated frontier orbitals mix several residues, and the substitution response changes with conformation. In a matched planar-backbone control, replacing BDD actually raises the HOMO slightly. The more flexible, less planar junction provides a molecular route toward less coherent π-stacking; its increased polarity supplies a competing possible attraction. **The net bulk aggregation tendency is not calculated.**

The models follow the complete input identities in `data/inputs/system.json`. BDT-F retains its fluorinated pendant thiophenes; BDD retains the specified fused dione and its two backbone thiophenes; 3T-CN retains the carbon-bound nitrile on central position 3′. Every long alkyl substituent becomes methyl. Unused coupling valences are hydrogen-capped. The third BDT-F connects to the **5″ end of 3T-CN**, distal along the graph from the nitrile, and the unprimed 5 end is capped. There are no precursor bromines. The composition labels 5–20% were not treated as compositions of these finite segments.

| Computational object | Formula | Atoms including H |
|---|---|---:|
| Isolated BDT-F | C20H12F2S4 | 38 |
| Isolated BDD | C20H12O2S4 | 38 |
| Isolated 3T-CN | C15H11NS3 | 30 |
| BDT-F–BDD–BDT-F–BDD | C80H42F4O4S16 | 146 |
| BDT-F–BDD–BDT-F–3T-CN | C75H41F4NO2S15 | 138 |

The graph, atom/residue mapping, caps and starting structures are inspectable in `outputs/model_manifest.json`, `outputs/models/` and `report/graph_figures/`. The compared terminal S–C–C–S torsions use zero-based atom indices **[63,62,98,94]** for BDD and **[63,62,92,88]** for CN. All structural conclusions below concern this third-to-fourth junction. BDT pendant-ring twists are not substituted for backbone twists.

The dependency-ordered workflow used screening, refinement, validation and final analysis:

1. Construct and sanitize the explicit graphs with RDKit 2025.09.5. Generate ETKDGv3 candidates using seed 77123, RMS pruning 0.4 Å, 20 requested conformers per unit and 36 per chain; relax with MMFF94s. Select four candidates per unit and eight per chain for GFN2-xTB screening. All 28 xTB optimizations converged and passed the geometry checks. These calculations supplied the later seeds and were reused.
2. Refine selected conformers with ORCA 6.1.1 r2SCAN-3c, using its composite basis/dispersion/counterpoise model, TightOpt and TightSCF initially. Two distinct conformational basins per chain were examined. A failed BDD optimization was repaired from its saved geometry with DEFGRID3 and VeryTightSCF. A consistent-grid BDD-alt single point was used for conformer ranking. Coordinate analyses verified atom order, expected bond lengths and absence of severe clashes.
3. Run independent forward/reverse GFN2-xTB terminal scans, 25 points each, −180° to 180° in 15° increments and back, harmonic restraint constant 0.5, tight optimization, accuracy 0.5 and electronic temperature 300 K. Recompute all 50 forward structures without restraint, accuracy 1, to establish the meaning of the reported energies. Check four angles per chain with r2SCAN-3c single points.
4. Calculate neutral-singlet and fixed-geometry cation-doublet energies with PBE0-D4/def2-TZVP, def2/J, RIJCOSX, TightSCF and DEFGRID3. Use ωB97X-D4/def2-TZVP as an independent functional check on the units and selected chains. The repaired CN 90° control used VeryTightSCF. Export native MO coefficients and overlap matrices with `orca_2json`; calculate Löwdin residue populations and compare Mulliken partitions. Verify molecular identity, charge/spin, SCF convergence, normal termination and MO normalization before use.
5. Prepare four rigid electronic controls with identical coordinates for every atom of the first three residues and terminal torsions of 180° or 90°. Internal terminal-residue coordinates come from the converged syn-like conformers. These are unoptimized counterfactuals, not equilibrium structures. Combine complete outputs in managed Python analyses using NumPy 2.4.6 and Matplotlib 3.10.9.

All calculations are gas phase. The reported energies exclude vibrational, thermal, solvent and solid-state corrections. The xTB 300 K setting is **electronic smearing**, not a nuclear ensemble temperature. Frequency-program thermochemistry at 298.15 K was not used. Neither scan populations nor polymer entropy were calculated. Native jobs and analysis programs were executed through the managed Chemistry MCP layers. Initial chain optimizations used 8 cores; most chain hybrid calculations used 12 cores and 40,000 MiB reservations, with independent jobs filling the 48-core envelope. The successful BDD repair used 12 cores/48,000 MiB and 7290 s wall time; its neutral PBE0 calculation used 3606 s and its cation calculation 6005 s. Native resource receipts remain with the jobs and wait-response records.

The isolated-unit comparison establishes a chemical contribution, with a qualification about electron acceptance. The refined 3T-CN unit has a lower HOMO and higher vertical IP than BDD, but its LUMO is **higher**, not lower. Its large dipole therefore does not imply uniformly stronger electron acceptance at every orbital. The whole-residue replacement changes the dione-containing skeleton, ring connectivity, nitrile and alkyl attachment positions simultaneously; this experiment cannot assign a unique nitrile-only contribution.

| Isolated unit | HOMO (eV) | LUMO (eV) | Vertical IP (eV) | Dipole (D) |
|---|---:|---:|---:|---:|
| BDT-F | −5.7150 | −1.7929 | 6.9176 | 0.0001 |
| BDD | −5.8652 | −2.3775 | 7.0451 | 0.3079 |
| 3T-CN, refined geometry | −5.9302 | −2.2593 | 7.1915 | 4.2584 |

The refined CN-minus-BDD differences are −0.0650 eV in HOMO, +0.1182 eV in LUMO and +0.1464 eV in IP. The original CN geometry gave essentially the same result (IP 7.1931 eV). The independent unit functional check also lowers the CN HOMO and raises its LUMO relative to BDD. Evidence: `outputs/unit_electronic_energies.json`, `outputs/unit_validation.json`, `outputs/initial_chain_electronics.json`, and their native-log references.

Neither isolated residue is fully planar in the selected conformer: BDD's two outer-thiophene/core twists are 15.94° and 16.68°, while refined 3T-CN's two inter-ring twists are 19.13° and 16.83°. These intramolecular unit angles are distinct from the newly formed third-to-fourth backbone junction. They do not by themselves predict its twist or torsional stiffness. The unit geometry evidence is in `outputs/execution_jobs/job_2c2899c7f41641eda91d2f75068147b2/outputs/geometry_summary.json` and `outputs/execution_jobs/job_2cc71fb800e443dd9ac77d9a320c1ba4/outputs/geometry_summary.json`.

Incorporation substantially changes absolute donor energetics and the distribution of the frontier orbitals. The finite chains ionize at approximately 6.0 eV rather than the approximately 7.0–7.2 eV unit values. The table includes both sampled conformers to expose conformational sensitivity. “Anti” and “syn” describe the terminal sulfur-based torsional basin; the chains also differ in other relaxed coordinates.

| Four-residue chain conformer | HOMO (eV) | LUMO (eV) | Vertical IP (eV) | Dipole (D) | Terminal twist from planar |
|---|---:|---:|---:|---:|---:|
| BDD anti, repaired | −5.3449 | −2.8477 | 5.9939 | 2.2555 | 6.99° |
| BDD syn | −5.3705 | −2.8652 | 6.0143 | 0.5078 | 11.63° |
| CN anti | −5.3809 | −2.8505 | 6.0368 | 2.9558 | 19.83° |
| CN syn | −5.4073 | −2.8381 | 6.0590 | 4.1517 | 25.54° |

The BDD anti structure is 0.968 kcal/mol below the sampled BDD syn structure on the consistent DEFGRID3 comparison; CN syn is 0.570 kcal/mol below CN anti at the original r2SCAN-3c settings. These are sampled electronic-energy rankings, not global-minimum assignments or free-energy populations. Comparing the lower-energy sampled conformers gives a HOMO shift of −0.0624 eV and IP shift of +0.0651 eV. Across all four cross-comparisons of the two BDD and two CN conformers, CN remains harder to ionize by 0.0225–0.0651 eV. ωB97X-D4 gives a −0.0815 eV HOMO shift for the selected pair, supporting the direction despite large functional differences in absolute orbital energies. Backbone LUMO shifts are small and conformation-dependent, including a sign change; the isolated-unit LUMO shift is not quantitatively transferable.

Vertical IP is calculated as

`IP = [E(cation doublet at neutral geometry) − E(neutral singlet)] × 27.211386245988 eV/Eh`.

For example, the BDD anti pair uses −10140.361717159387 and −10140.581989761280 Eh, giving 5.99392285 eV; CN syn uses −9455.619675789008 and −9455.842341115662 Eh, giving 6.05903221 eV. Only differences within the same composition/state comparison are used. Absolute total energies of differently constituted chains are not interpreted as substitution reaction energies. Cation ⟨S²⟩ values are approximately 0.7643–0.7648, close to the doublet value 0.75. These gas-phase vertical IPs and Kohn–Sham eigenvalues are not electrochemical potentials, device voltages or optical gaps.

The selected BDD-chain HOMO has Löwdin weights (0.0847, 0.3144, 0.4008, 0.2000) over residues 1–4; the CN-chain HOMO has (0.1301, 0.3624, 0.3416, 0.1659). The LUMO weight on the remaining, second-residue BDD increases from 0.4996 to 0.6430, while the terminal-residue weight decreases from 0.2359 to 0.0918. Thus the incorporated CN residue does not monopolize either frontier orbital. Ionization also redistributes charge throughout the chain: the CN syn cation-minus-neutral Hirshfeld changes are approximately (0.233, 0.291, 0.252, 0.224) e. These partition-dependent quantities support a collective backbone response, not a localized electron-removal event on one isolated monomer. Löwdin and Mulliken analyses give the same qualitative localization pattern; native `CᵀSC` normalization was checked to 10⁻⁶.

![Unit and backbone electronic properties and residue orbital weights](images/electronic_comparison.png)

The matched-prefix controls provide the direct test of transferability. All first-three-residue atoms are identical within these four calculations; only the terminal residue and imposed terminal torsion differ.

| Rigid control | HOMO (eV) | LUMO (eV) | Terminal HOMO fraction | Terminal LUMO fraction |
|---|---:|---:|---:|---:|
| BDD, 180° | −5.3773 | −2.8687 | 0.1814 | 0.2069 |
| CN, 180° | −5.3606 | −2.8432 | 0.1896 | 0.1295 |
| BDD, 90° | −5.4602 | −2.8023 | 0.0065 | 0.0052 |
| CN, 90° | −5.4810 | −2.8231 | 0.0059 | 0.0056 |

The CN-minus-BDD HOMO shift is **+0.0167 eV at 180°** but **−0.0208 eV at 90°**. Rotating the junction lowers the HOMO by 0.0829 eV for BDD and 0.1204 eV for CN, while almost eliminating terminal frontier-orbital participation. The small sign reversal should not be presented as a universal materials prediction. Its significance is that the isolated-unit ordering alone cannot predict the incorporated HOMO: the result depends on the geometry and inter-residue electronic interaction. Orthogonalization suppresses π participation but retains electrostatic and inductive interactions and rotates the molecular dipole. The grafted controls also retain different internal terminal geometries. Consequently this is not an exact decomposition into resonance, electrostatic and steric energies.

The terminal torsional evidence independently connects substitution to molecular packing propensity. GFN2-xTB forward/reverse energy spans are **7.243/7.219 kcal/mol for BDD** and **6.118/6.070 kcal/mol for CN**. Maximum directional disagreement is 0.448 and 0.091 kcal/mol, respectively. Unrestrained single points reproduce all forward trajectory energies within 1.5×10⁻⁶ kcal/mol, establishing that those trajectory values exclude the restraint energy. The r2SCAN-3c checks on GFN2 geometries give energies at −90°/+90° relative to the near-180° reference of **5.343/5.607 kcal/mol for BDD** and **2.862/3.241 kcal/mol for CN**. Both methods therefore support a lower energetic cost of accessing a strongly twisted terminal junction in the substituted chain.

![Bidirectional terminal torsion profiles and DFT checks](images/terminal_torsion.png)

These are relaxed constrained electronic-energy profiles and selected DFT single points, not transition-state activation free energies. The DFT check reverses the CN syn/anti ordering obtained with xTB; the final conformer discussion therefore uses the optimized DFT structures rather than silently adopting the screening rank. The different equilibrium twists and scan profiles belong to the incorporated junction and cannot be obtained from the isolated unit alone.

Chemically, substitution replaces the fused dione-containing residue with a cyanoterthiophene and changes the local substituent environment: methyl at outer-ring position 4″ lies adjacent to the incoming 5″ connection, whereas the corresponding BDD backbone thiophene position is H-substituted. This changes both steric contacts and the π-electronic structure. The calculated greater twist and easier torsional deformation are consistent with a changed steric–conjugative balance. They provide a plausible route to more backbone disorder and less persistent planar contact for π-stacking. However, the CN chain also has a larger dipole in both sampled conformers, which could favor certain intermolecular orientations. No dimer binding energy, condensed-phase dielectric response or aggregation free energy was computed. The model does not determine which competing contribution dominates in a film, and methyl truncation removes much of the real side-chain packing environment.

Validation imposed material limits on the claims. Numerical unit Hessians contained small imaginary modes: −23.16 cm⁻¹ for BDT-F, −27.10 cm⁻¹ for BDD, −24.01 cm⁻¹ for the original CN conformer, and −19.71/−13.59 cm⁻¹ for its original alternative. Six displaced CN reoptimizations with DEFGRID3, VeryTightSCF and VeryTightOpt converged, but a refined CN numerical Hessian still contained −23.80 cm⁻¹. Direct DEFGRID3 energy tests along the most-negative mode raised the energy at every tested displacement ±0.1 and ±0.2 Å (maximum atomic displacement): ranges were 0.0248–0.1853 kcal/mol for BDT-F, 0.0059–0.0524 for BDD and 0.0142–0.1239 for CN. This supports finite-displacement stability along those directions, but does not resolve infinitesimal curvature, certify positive Hessians, or justify dismissing the frequencies as artifacts. No full chain Hessians were calculated. Accordingly, the report uses **optimized conformers**, not certified minima, and makes no harmonic free-energy or population claims.

Two native attempts were scientifically rejected despite scheduler success: the original main BDD optimization (`job_1fdb90d25cfc451fa96fbd7f6c4065c1`) failed in an SCF-gradient step, and the original CN 90° control (`job_b2a5fe66b1624e14811cca8f19f1d61c`) suffered improper MPI termination after SCF convergence. Their logs are retained. The changed-setting repairs (`job_d9a3a2b5c32f40b0956781037dd25606` and `job_f7ac2e63157449938733069115377f65`) completed normally and supplied the reported results. A recovery-analysis attempt also stopped on detecting the failed BDD calculation; the corrected analysis preserved that failure explicitly. Exploratory isolated-unit anion calculations lack diffuse basis functions and include positive anion SOMOs; they were not used to support a precise electron-affinity conclusion.

The inspectable evidence entry points are:

- `outputs/comparative_summary.json` and `outputs/electronic_comparison.csv`: managed differences, energies, orbital localization and ionization-induced residue charges.
- `outputs/final_chain_electronics.json`, `outputs/final_chain_electronic_specs.json`, `outputs/unit_electronic_specs.json` and `outputs/final_orbital_index.json`: links from each chemical object and state to native logs and orbital analyses.
- `outputs/bidirectional_scan.json`, `outputs/terminal_scan_energies.json` and `outputs/dft_scan_check.json`: complete torsional comparisons and independent energy checks.
- `outputs/repaired_BDD_geometry.json`, `outputs/recovered_results.json` and `outputs/mode_curvature_summary.json`: structural audits, failures, conformer ranking inputs and Hessian follow-up.
- `outputs/execution_jobs/job_bf5f556e881245aeaa6c75d17d4f3a84/outputs/backbone_controls/` and `outputs/execution_jobs/job_bf5f556e881245aeaa6c75d17d4f3a84/outputs/backbone_controls_manifest.json`: matched-prefix coordinates and construction audit.
- `code/build_models.py`, `code/analyze_electronic_energies.py`, `code/analyze_orbitals.py`, `code/synthesize_comparisons.py` and `outputs/synthesis_submission.json`: reproducible construction, analysis and managed-job lineage. Native inputs, GBW files, exported coefficients and full logs remain under the referenced `outputs/execution_jobs/<job_id>/` directories.

The supported scope is a molecular explanation for these two fixed finite sequences. End effects, incomplete conformer sampling, small energy shifts, functional dependence and unresolved soft vibrational curvature limit quantitative extrapolation. There is no prediction of a random-sequence ensemble, bulk aggregation free energy, morphology, optimum composition, efficiency or voltage.
