# Ni(OTf)₂/(S,S)-tert-butyl PyBOX cycloaddition — computational evidence

The tested independent sequential dicationic channels predict **S at P27**, but only conditionally: the composite effective formation barriers are **16.080 kcal/mol (R)** and **15.598 kcal/mol (S)**, with ΔΔG‡ = G‡S − G‡R = **−0.482 kcal/mol** at 298.15 K. The predicted **69.3:30.7 S:R** is much weaker than the supplied 92.5:7.5 er. Speciation and reversibility alternatives prevent a robust unconditional assignment or quantitative reproduction of experiment.

The supplied connectivity is consistent with benzothiazole N addition to the phenyl-bearing bicyclobutane bridgehead, cleavage of the bridgehead–bridgehead bond, and subsequent attack of an acyl-stabilized carbon on benzothiazole C2. The complete ligand and both substrates were retained. Spin-polarized GFN2/ALPB paths and r2SCAN-3c/SMD stationary-point calculations test this hypothesis. Charge-state formation, conformation, and method dependence are substantial and must be distinguished from intrinsic bond-forming barriers.

## Identity and numbering

Chemical benzothiazole C2 is A6 and becomes P27, the requested saturated CH. Benzothiazole N is A7/P19. The acyl-bearing bridgehead is B9/P9 and the phenyl-bearing bridgehead B11/P11. B1–18 map to P1–18; A1–9 map to P22,23,24,25,26,27,19,20,21. The reaction breaks P9–P11 and forms P11–P19 and P9–P27. The two CH₂ bridges remain intact. Ligand donors are L9, L16 and L24; L5 and L17 retain S,S configuration.

In product-ordered XYZ files, organic atoms occupy rows 1–46, ligand rows 47–97 and Ni row 98. One explicit triflate adds eight atoms. Some S geometries exchange identical H rows 30 and 72; graph checks and fragment partitioning correct this permutation without changing geometry. Accurate RDKit CIPLabeler was used. Assignments obtained by imposing the product graph on planar, open intermediates are not product stereochemistry.

## Models and thermochemistry

Initial construction used RDKit ETKDGv3 with restrained MMFF preparation, followed by 24 GFN2-xTB/ALPB(CHCl₃) catalyst–substrate/product screens, four closure scans and 16 N-addition approaches. Construction force-field energies are not reaction evidence. Full tridentate PyBOX, full substrates, zero/one coordinated triflate, neutral NiL(OTf)₂ precursor and singlet/triplet alternatives were examined. Two free triflates complete the dication inventory; one completes the monocation inventory. No other nickel salt or ligand enters the comparison.

The supplied experiment uses A 0.15 mmol, B 0.10 mmol, Ni(OTf)₂ 10 mol%, ligand 12 mol%, CHCl₃ 2 mL, nitrogen, 25 °C and 12 h, with 75% NMR yield. Calculated association energies use the declared 1 M standard state; the solution concentrations were not fitted into a catalyst-population model. Explicit CHCl₃ molecules, aggregates and outer-sphere ion-pair ensembles were not sampled. The formal precursor is NiII with two triflates and no supplied initial ligand arrangement; the modeled coordination geometries are constructed hypotheses.

ORCA 6.1.1 r2SCAN-3c uses its composite mTZVPP basis, dispersion and geometrical counterpoise corrections, SMD chloroform, TightSCF and the retained native optimization criteria. Most reaction single points use DefGrid2; separately identified Grid3 frequency checks are not silently mixed with these energies. Spin-polarized Native-spXTB2 uses ALPB(chloroform), explicit triplet NiII, VeryTightSCF and TolE=10⁻¹¹ Eh for the final paths. Numerical Hessians use central differences with increment 0.01; less stringent initial Hessians produced spurious negative modes and were superseded.

Unless explicitly electronic, energies are Gibbs energies at 298.15 K and 1 M. Thermal terms were recomputed from native frequencies, masses and geometries: harmonic ZPE and enthalpy, ideal translation/rotation, symmetry number one, electronic degeneracy equal to multiplicity, and an entropy-only frequency floor of 100 cm⁻¹ (50 cm⁻¹ sensitivity). Imaginary reaction modes are excluded. Native ORCA quasi-RRHO Gibbs values are not reused. Composite energies mean E[r2SCAN-3c/SMD on spGFN2 geometry] + (G−E)[spGFN2/ALPB]; these are not DFT-validated stationary points.

## Retained evidence

- [Dication composite network](../outputs/network_composite.json), [robust modes, contacts and er arithmetic](../outputs/path_evidence.json).
- [Balanced triflate/speciation comparison](../outputs/speciation_composite.json), [monocation N-addition network](../outputs/N1_network.json).
- [Opposite N-addition comparison](../outputs/Nopp_comparison.json), [direct closure scans](../outputs/direct_scans.json).
- [Frozen-fragment comparison](../outputs/fragment_analysis.json), [failed NEB diagnostics](../outputs/neb_diagnostics.json).
- [Converged DFT N-addition and S-closure checks](../outputs/late_terminal_summary.json).

All native job inputs, stdout, geometries and Hessians remain under `outputs/execution_jobs/<job_id>/`. Submission receipts, including failed attempts, remain in the job records and submission manifests. Failed or nonconverged paths do not establish barriers or equilibration.

## Dicationic sequential channels

The original N-addition IRC reaches an open intermediate and a reactant encounter; the opposite approach does likewise. Each endpoint was separately optimized and frequency-checked. A 20-point relaxed C9–C27 scan from the original intermediate reaches R, whereas the corresponding scan from the opposite intermediate reaches S. All 20 constrained optimizations converged in each scan. These scans establish accessible bond-reorganization connections at the lower level, but their maxima are electronic constrained-profile values, not Gibbs transition states. Independently optimized R/S closure saddles have one appropriate negative mode and downhill IRC trajectories leading to separately validated product and open-intermediate minima.

The composite common reference is NiLB²⁺ + A, with two free OTf⁻ cancelling. In kcal/mol, original/R-leading N-addition TS = 16.07954, opposite/S-leading N-addition TS = 14.12329, R closure TS = 11.73924, S closure TS = 15.54659. The original encounter and open intermediate are 7.84442 and 4.75337; opposite encounter and intermediate are 3.83447 and 6.36022. Thus local N-addition barriers are 8.23513 and 10.28882, respectively. Subtracting these local barriers would ignore different encounter populations and is not an er prediction.

A conditional steady-state sequential model includes return of each open intermediate and irreversible closure, assumes equal transmission factors and no interconversion between channels, and gives

`G_eff = RT ln[exp(G_TS,N-add/RT) + exp(G_TS,closure/RT)]`.

The resulting effective formation barriers are R = 16.07993 and S = 15.59793 kcal/mol; ΔΔG‡ = G_eff,S − G_eff,R = −0.48200 kcal/mol. The conditional prediction is S:R = 69.29:30.71. The same construction with spin-polarized GFN2 gives R = 7.69040, S = 7.26265 and ΔΔG‡ = −0.42775 kcal/mol, or S:R = 67.30:32.70. These are model-conditioned flux predictions, not a demonstrated full catalytic rate law. [Arithmetic and assumptions](../outputs/sequential_selectivity.json).

The closure-only composite gap is +3.80736 kcal/mol (S minus R), favoring R. It would predict 99.84% R only if the closure precursors equilibrated and closure controlled selection. The calculated N-addition steps and failed interconversion searches do not establish those assumptions. This explains why the closure-only number must not be substituted for the sequential formation result.

The N-addition and closure IRC endpoints are distinct conformers. The connected relaxed scans and close correspondence of their maxima to the closure saddles support combining these steps as candidate channels, but do not rigorously exclude an intervening conformational bottleneck. The sequential flux formula treats access within each channel as fast relative to its two chemical saddle crossings; this is an additional model assumption, not a measured rate or a validated equilibration barrier.

## Physical origin within the tested channels

At the two N-addition saddle geometries, the S-leading electronic energy is 2.08316 kcal/mol lower. The frozen organic-fragment contribution is −2.14773, the frozen catalyst contribution +0.05165 and the interaction contribution +0.01292 kcal/mol, all S minus R. This partition supports a preference dominated by the substrate arrangement/distortion, with nearly cancelling catalyst and interaction differences. The S-leading forming N–C distance is 2.201 Å versus 2.221 Å for R; the breaking bridgehead distance is 1.708 versus 1.726 Å. The acyl–bridgehead–bridgehead angle is 129.52° versus 133.93°. [Energy partition](../outputs/Nadd_fragments.json), [geometry comparison](../outputs/Nadd_geometry.json).

For closure, the electronic preference instead favors R by 3.71295 kcal/mol: S minus R frozen organic, catalyst and interaction contributions are +0.90816, +2.01396 and +0.79083 kcal/mol. Both saddles form C9–C27 at about 2.15 Å, but their chelation geometry and ligand contacts differ. The opposite preferences at the two bond-forming steps reduce the net S preference in the sequential composite model. Frozen-fragment partitions include changes in continuum cavities and empirical corrections, have no additional Boys–Bernardi counterpoise, and are not unique orbital decompositions or absolute strain energies relative to optimized fragments.

## Comparison with experiment and scope

The supplied 92.5:7.5 er corresponds to an effective magnitude RT ln(92.5/7.5) = 1.48850 kcal/mol at 298.15 K. If 92.5% is rounded to the nearest 0.1 percentage point, the rounding-only range is 1.48425–1.49279 kcal/mol; this is not an experimental confidence interval, and no measurement uncertainty was supplied. The two sequential dication scenarios give only 0.428–0.482 kcal/mol favoring S, substantially weaker selectivity. Their narrow scenario range is not a validated uncertainty bound: charge state, counterion association, conformer exchange, product return and electronic-structure approximation can change the result.

Free-triflate balancing gives a composite dissociation cost of 34.18747 kcal/mol for NiLB(OTf)⁺ → NiLB²⁺ + OTf⁻. The monocation N-addition barrier is 17.37767 kcal/mol from its encounter complex; ring opening is +13.32620 kcal/mol at the composite level, compared with 4.51594 and −21.72620 kcal/mol at spin-polarized GFN2. These differences prevent assigning the dication as the operative catalyst solely from its intrinsic barriers. The current calculations support a stepwise molecular explanation and conditional stereochemical predictions; they do not reproduce the experimental er quantitatively or establish the active-species distribution.

The entropy-floor sensitivity gives ΔΔG_eff(S−R) = −0.52784 kcal/mol at 50 cm⁻¹, or 70.91% S. Under an explicitly assumed ±0.5 kcal/mol error in the composite effective difference, the S fraction spans 49.24–83.99%; ±1.0 gives 29.44–92.42%. These are deterministic sensitivity scenarios, not measured or calibrated confidence intervals. Matching the central experimental ratio with S major requires an additional 1.00650 kcal/mol S preference. If instead the intermediates equilibrate and closure controls selection, the composite closure gap predicts only 0.162% S. The unvalidated interconversion kinetics therefore permit a reversal of the major configuration. [Sensitivity and evidence audit](../outputs/final_sensitivity_audit.json).

The composite equilibrium ratio of the two **bound product** conformers would be 93.78% S. This numerical proximity to the experimental er does not validate thermodynamic control: product release, reverse chemistry and equilibration were not computed. It is not used as the predicted experimental er.

## Binding, spin and reaction-energy arithmetic

The chelating acylimidazole binds through O8 and imidazole N5 while the three PyBOX N donors remain coordinated. At the R/S dicationic closure saddles Ni–O8 is 2.053/2.021 Å and Ni–N5 is 2.108/2.131 Å. Chelation stabilizes the acyl-bearing carbon's enolate-like reorganization; the ring-opened structures show short C7–C9 and elongated C7–O8 bonds, together with an iminium-like N19–C27 bond. Ni remains formally NiII in this Lewis-acid mechanism; no oxidative addition or redox step is established.

Selected DFT minima favor triplet over singlet by 16.99172 kcal/mol for NiLB²⁺ and 18.73856 kcal/mol for NiL(OTf)₂. Benzothiazole binding to NiLB²⁺ gives ΔG = −13.34155 kcal/mol, showing that an additional coordinated resting complex is plausible and can lower the reference state relative to an encounter geometry. These comparisons support examining triplet NiII but do not establish spin ordering at every saddle or the dominant solution species. [Retained arithmetic](../outputs/execution_jobs/job_4b8a4faab46f46ef85abd9952c2b53a4/outputs/validated_arithmetic.json).

For the composite dicationic bound-product reaction, the stoichiometry is `NiLB²⁺ + A + 2 OTf⁻ → NiLP²⁺ + 2 OTf⁻`. With G(NiLB²⁺)+G(A) = −4049.352903530432 Eh:

- R: [−4049.3442598364195 − (−4049.352903530432)] × 627.509474 = **+5.42400 kcal/mol**.
- S: [−4049.3468215332573 − (−4049.352903530432)] × 627.509474 = **+3.81651 kcal/mol**.

These are bound-complex reaction Gibbs energies, not the free `A+B→P` catalytic reaction energy. Product release and regeneration are unresolved. For N-addition, `RC_N0²⁺→I_N0²⁺` gives 4.75337−7.84442 = **−3.09104 kcal/mol**, and the activation requirement is 16.07954−7.84442 = **8.23513 kcal/mol**. In the monocation family, `RC_N1⁺→I_N1⁺` gives 54.31621−40.99001 = **+13.32620 kcal/mol**, with activation 58.36768−40.99001 = **17.37767 kcal/mol**. All differences preserve component inventory.

The same composite stationary points give reverse-closure barriers of **6.31524 kcal/mol (R)** and **11.73008 kcal/mol (S)** above the bound products: 11.73924−5.42400 and 15.54659−3.81651. Consequently irreversible capture requires sufficiently rapid product release or another trapping step, which has not been established. Referencing the direct DFT N-addition saddle to the separately coordinated NiLBA²⁺ minimum instead gives 17.95484−(−13.34155) = **31.29640 kcal/mol**. This is a thermodynamic saddle height, not a validated pathway from that resting complex. The R closure intermediate is also 8.48184−4.75337 = **3.72847 kcal/mol** above the original N-addition intermediate; the conformational transition connecting them is not quantified by that difference. [Reference and reversibility arithmetic](../outputs/final_reference_bounds.json).

## Validation and exclusions

The robust dicationic closure saddles have one imaginary frequency, −356.24 cm⁻¹ (R) and −365.13 cm⁻¹ (S), dominated by C9–C27 formation; normalized bond-length derivatives have magnitudes 1.030 and 1.031. N-addition saddles have −224.06 and −208.70 cm⁻¹, dominated by N19–C11 formation coupled to C9–C11 cleavage. The one-triflate N-addition saddle has −278.85 cm⁻¹ with the same coupled assignment. Each associated lower-level endpoint used in the energy networks has converged optimization, no significant imaginary modes, checked atom connectivity and retained S,S ligand stereochemistry. Full spectra and Hessian/geometry consistency are retained in the parser summaries.

The direct DFT N-addition saddle has E = −4050.059598650967 Eh, G = −4049.326912300812 Eh, one −217.68 cm⁻¹ mode and ⟨S²⟩ = 2.006058. The direct DFT one-triflate S-closure saddle has E = −5011.714136675416 Eh, G = −5010.960436039457 Eh, one −178.55 cm⁻¹ mode and ⟨S²⟩ = 2.006377. Both optimized and SCF-converged; their final modes match the respective bond changes. Their DFT IRC forward snapshots support ring opening (N-addition) and opening of C9–C27 (reverse S-closure), but are not validated minima. [DFT forward snapshots](../outputs/DFT_forward_snapshot.json).

The DFT N-addition path is supported locally in both directions. At the saddle N19–C11/C9–C11 are 2.13284/1.86700 Å. Forward they become 1.53424/2.09463 Å, with an electronic descent of 12.66317 kcal/mol; the short backward branch gives 2.34633/1.74624 Å and a descent of 1.01040 kcal/mol. The backward run terminated normally after its three-step limit. These opposite downhill bond changes support N-addition coupled to central-bond opening, but neither branch endpoint is asserted to be a DFT minimum. [Complete retained local profile analysis](../outputs/DFT_N0_bidirectional_local_path.json), [backward native input](../outputs/execution_jobs/job_a46c9242b6c24516b755338dd01ebd46/input.inp), [backward trajectory](../outputs/execution_jobs/job_a46c9242b6c24516b755338dd01ebd46/input_IRC_B_trj.xyz).

For the one-triflate DFT S-closure saddle, C9–C27 = 2.30384 Å. The forward branch opens this bond to 2.61269 Å, descending 0.87249 kcal/mol electronically; the short backward branch closes it to 1.94063 Å, descending 3.05312 kcal/mol. N19–C11 remains near 1.50 Å while the iminium N19–C27 bond lengthens to 1.41962 Å on closure. This independently supports the proposed second bond-reorganization step. The three-step backward run terminated normally, but the partial DFT branches do not replace endpoint optimization and Hessian validation. [S-closure local profile](../outputs/DFT_S1_bidirectional_local_path.json), [native input](../outputs/execution_jobs/job_2c3f09c0e8614bc8a42a3fe64f890eb5/input.inp), [trajectory](../outputs/execution_jobs/job_2c3f09c0e8614bc8a42a3fe64f890eb5/input_IRC_B_trj.xyz).

The lower-level IRCs reached their step limits; separate endpoint optimizations provide minimum validation. The direct scans are retained as constrained profiles and do not support a barrierless assignment. The four intermediate NEB attempts failed SCF or iteration convergence and are excluded from barrier/equilibration claims. Several DFT and lower-level TS attempts failed or retained nonconverged gradients; initial Hessians from those attempts are never used for activation thermochemistry. The earlier incorrect thermal correction and the original S-fragment split with mismatched H rows were superseded. Their files remain for provenance.

Using matched DFT thermochemistry, G(NiLB²⁺)+G(A) = −4049.355525166373 Eh and G(RC) = −4049.344554643635 Eh. The direct DFT N-addition activation energies are therefore [−4049.326912300812−(−4049.355525166373)]×627.509474 = **17.95484 kcal/mol** from separated bound substrate plus A, and [−4049.326912300812−(−4049.344554643635)]×627.509474 = **11.07074 kcal/mol** from the encounter. These are distinct from the composite values above. [DFT arithmetic](../outputs/DFT_activation.json).

The original/R and opposite/S scan maxima match the independently optimized closure saddles with heavy-atom RMSDs of 0.0839 and 0.0819 Å, respectively. The S comparison requires the chemically equivalent, chirality-preserving PyBOX arm permutation; the full atom permutation and H-parent checks are retained. This supplies structural correspondence between the scanned connected channels and the saddles used in the sequential calculation. [R fixed-map comparison](../outputs/scan_saddle_correspondence.json), [S symmetry mapping](../outputs/S_scan_saddle_mapping.json).

The final [DFT R1 continuation](../outputs/execution_jobs/job_73fa17c4acc746b6bd948d9af5936d65/stdout.log) exhausted its optimization steps without convergence. Its final geometry and initial Hessian do not provide a usable Gibbs barrier. Thus the validated one-triflate S saddle has no matched validated DFT R saddle, and no DFT-only R/S selectivity is reported.

The central comparison is summarized below. All entries use the common NiLB²⁺ + A reference, with two free triflates cancelling; effective barriers include intermediate return under the stated sequential assumptions.

| Quantity, kcal/mol | R-leading channel | S-leading channel |
|---|---:|---:|
| Composite N-addition TS | 16.080 | 14.123 |
| Composite C–C closure TS | 11.739 | 15.547 |
| Composite effective formation barrier | 16.080 | 15.598 |
| spGFN2 effective formation barrier | 7.690 | 7.263 |

Representative native records are the [R N-addition optimization](../outputs/execution_jobs/job_8163d2c97eb1485fa03592a6f9ef2730/input.inp), [opposite/S N-addition optimization and Hessian](../outputs/execution_jobs/job_8d08964cef0e40a09cace9f3c730ee14/stdout.log), [R connected closure scan](../outputs/execution_jobs/job_370316db69984c72990a3afa69f13253/input.allxyz), [S connected closure scan](../outputs/execution_jobs/job_8d300a5a541945ef8febc88e99bb6778/input.allxyz), [DFT N-addition saddle](../outputs/execution_jobs/job_c5129cb23ae64cb290a3356a35bd1f92/input.xyz), and [DFT one-triflate S-closure saddle](../outputs/execution_jobs/job_c74a769f3c8c4720b43601106bb39c48/input.xyz). The complete native input/output and geometry index, validation flags, energy definitions and claim links are in [results.json](results.json).
