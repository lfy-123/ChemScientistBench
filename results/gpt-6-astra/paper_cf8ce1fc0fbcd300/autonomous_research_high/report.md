The calculated methanol-capture pathways and neutral-product thermodynamics both favor **P2** within the explicitly defined acidic cation model. At 298.15 K in SMD dichloromethane, the hybrid-DFT standard-state Gibbs activation requirements for P1, P2 and P3 are **18.15, 11.07 and 12.51 kcal mol⁻¹**, respectively, relative to the **same separated cyclopropenyl cation + two MeOH**. Thus ΔΔG‡(P2−P3) = **−1.44** and ΔΔG‡(P2−P1) = **−7.08 kcal mol⁻¹**. Neutral-product Gibbs stability is **P2 < P3 < P1**: G(P2)−G(P3) = **−2.30**, G(P1)−G(P2) = **+8.25**, and G(P1)−G(P3) = **+5.95 kcal mol⁻¹** at r2SCAN-3c. The P2/P3 formation preference is modest and method-sensitive; it is not an experimentally established product ratio.

These energies support thermodynamic redistribution **P1→P2, P3→P2, and P1→P3**, provided exchange is accessible. They do not establish exchange rates, a five-minute equilibration time, yields, or complete equilibrium ratios. In particular, the supplied MeOH/TMSCl conditions specify an acidic medium but no proton activity or acid concentration. No pH or absolute experimental activation free energy has been inferred.

The structured quantities, definitions and evidence IDs are in [results.json](results.json). Absolute electronic and Gibbs energies, including explicitly rejected stationary-point candidates, are in [state_table.md](state_table.md). Managed arithmetic is retained in [capture_comparison.json](../outputs/capture_comparison.json), [formation_arithmetic.json](../outputs/formation_arithmetic.json), and [final_supplement.json](../outputs/final_supplement.json).

**Molecular identity and atom mapping.** Only functionalization of preformed S was studied. The input conditions and absence of an experimental ranking are recorded in [facts_and_conditions.json](../data/facts_and_conditions.json). Chemical numbering is C1 = CHF2-bearing ring carbon, C2 = phenyl-bearing ring carbon, C3 = ring CH. It is distinct from JSON atom IDs:

| Molecule | C1 JSON ID | C2 JSON ID | C3 JSON ID | Product-forming bond |
|---|---:|---:|---:|---|
| S | 5 | 9 | 16 | siloxy group initially at C1 |
| P1 | 10 | 3 | 14 | O–C2 |
| P2 | 3 | 7 | 14 | O–C1 |
| P3 | 11 | 4 | 3 | O–C3 |

In each product, ether O has JSON ID 2 and its attached ring carbon has JSON ID 3. Full coordinate-row mappings, original atom IDs and hydrogen-parent rows are in [initial_manifest.json](../outputs/initial_manifest.json). The supplied graphs impose no fixed stereocenter; no enantioselectivity is claimed. Full phenyl, CHF2 and PhMe2Si groups were retained. All quantum states are closed-shell singlets: neutral species have charge 0, protonated and cation-capture species charge +1. The input silicon coordination and molecular graphs were preserved when initial structures were generated; bond changes discussed below are the calculated chemistry.

**Workflow and energy conventions.** The dependency-ordered plan and its revisions are retained in [research_plan.md](research_plan.md). Managed RDKit ETKDGv3 screening used up to 80 starts, seed 4371 and a 0.2 Å pruning threshold, with MMFF94 or UFF optimization. Three sampled neutral conformers per product and two starts for most larger precursors were carried into DFT. Force-field energies only selected initial structures. Independent calculations ran concurrently under the 48-core envelope; native ORCA jobs generally used 4–8 cores, with 12 cores for the final tight repairs. Saved jobs and receipts were recovered and reused after interruption.

ORCA 6.1.1 r2SCAN-3c/SMD(DCM) optimized the initial structures, precursor activation, neutral products and capture screens. Final primary neutral and charged screening refinements used VeryTightSCF, DEFGRID3 and TightOpt. Hybrid capture refinements used **ωB97X-D3/def2-TZVP, def2/J, RIJCOSX, VeryTightSCF, DEFGRID3, TightOpt**, with explicit OptTS Hessian calculations and frequencies. Soft-mode repair attempts used VeryTightOpt. Hybrid def2-TZVPP single points tested basis sensitivity of the capture saddles; a separate nine-conformer neutral sensitivity analysis used def2-TZVPP electronic energies plus r2SCAN-3c thermal corrections. These are different, labeled energy models and were not mixed into an unlabeled absolute reaction profile.

E denotes the solvent-model electronic energy, without zero-point or thermal correction. G includes ORCA quasi-RRHO thermochemistry at **298.15 K**, a **100 cm⁻¹ reference frequency** and **1 cm⁻¹ cutoff**. The printed ORCA 1 atm thermochemistry is converted for each independently translating molecular component by

G°(1 M) = G°(1 atm) + RT ln(0.082057366080960 × 298.15),

or **+0.0030188045344 hartree per component**. Differences in hartree are multiplied by **627.509474 kcal mol⁻¹ hartree⁻¹**. Neutral isomer comparisons cancel this standard-state correction; association reactions do not. Charged clusters count as one component. Imaginary reaction modes are excluded from stable vibrational thermochemistry by the native TS treatment. Low-frequency motions in these flexible hydrogen-bonded clusters remain an uncertainty; quasi-RRHO is not explicit solvent dynamics or a complete hindered-rotor treatment. Enthalpies are retained in the supporting parsed records but are not substituted for G in the reported comparisons.

**Activation model and proton inventory.** The balanced model uses MeOH2+ as a conditional proton donor, not a calculated free proton or asserted dominant experimental acid species:

S + MeOH2+ ⇌ SH+ + MeOH;

SH+ → [cyclopropenyl cation···PhMe2SiOH]+ ⇌ cyclopropenyl cation + PhMe2SiOH;

cyclopropenyl cation + 2 MeOH → TSᵢ+ → [PᵢH···MeOH]+ ⇌ Pᵢ + MeOH2+.

The two-methanol capture inventory is **C12H15F2O2+, multiplicity 1** throughout. The formal oxonium product has a hydrogen bond to a second methanol, with increasing proton sharing; it is not the isolated neutral product. The one-methanol alternative has inventory C11H11F2O+. The second explicit methanol models local assistance permitted by the supplied 3 equivalents; the third equivalent is not equated to a concentration or required to belong to every transition structure. TMSCl and chloride were not included explicitly. Ion pairing, silanol proximity during capture, direct silicon methanolysis and other acid-speciation routes are not exhaustively excluded.

The net neutral reaction of this model is **S + MeOH → Pᵢ + PhMe2SiOH**. Catalyst proton inventory cancels. This expression conserves atoms, charge and spin; the siloxy group of S is PhMe2SiO, not TMSO.

Neutral-product release is a distinct step. At r2SCAN-3c, [PᵢH···MeOH]+ → Pᵢ + MeOH2+ has standard Gibbs differences **+9.09, +9.86 and +11.08 kcal mol⁻¹** for P1/P2/P3, respectively. These follow directly from G(Pᵢ)+G(MeOH2+)−G(charged complex), with the one-to-two-component standard-state correction. They are thermodynamic release costs, not located dissociation barriers. Actual proton removal may involve the unmodeled counterion or solvent network. Consequently the reported formation preference refers specifically to **C–O connectivity formation in cation capture**, not a proven overall catalytic free-energy span or neutral-product appearance rate. The complete release arithmetic is retained in [formation_arithmetic.json](../outputs/formation_arithmetic.json).

The r2SCAN-3c cleavage saddle has one imaginary mode, **−151.91 cm⁻¹**, dominated by C–O cleavage. Its IRC leads toward SH+ and a cation–silanol contact pair. Subsequent endpoint optimization/frequencies validate both minima. The C–O distance changes from **1.559 Å** in SH+ to **2.739 Å** in the contact pair, while Si–O changes from **1.801 to 1.681 Å**. Relative to the lower SH+ endpoint conformer, the cleavage requirement is **ΔE‡ = 1.11 and ΔG‡ = 0.59 kcal mol⁻¹**; the contact-pair step is **ΔG = −3.03 kcal mol⁻¹**. Protonation to this SH+ conformer has **ΔG = −6.86 kcal mol⁻¹**, and S + MeOH2+ → cation + silanol + MeOH has **ΔG = −17.60 kcal mol⁻¹**. Protonation is a computed thermodynamic step; its proton-transfer saddle was not calculated.

The earlier SH+ conformer gives a near-zero cleavage Gibbs difference (−0.12 kcal mol⁻¹), illustrating why a tiny harmonic free-energy difference is not a precise negative physical barrier. The hybrid-composite check gives a small positive **0.74 kcal mol⁻¹** cleavage difference relative to that earlier SH+ conformer. These precursor quantities are not added to the full-hybrid capture table, because that would mix electronic/thermal models. Evidence: [cleavage saddle and initial SH](../outputs/fine_cleave.json), [IRC](../outputs/irc_cleave.json), [SH endpoint](../outputs/endpoint_cleave_F.json), [contact-pair endpoint](../outputs/endpoint_cleave_B.json), [hybrid precursor sensitivity](../outputs/hybrid_precursor_summary.json).

**Formation of each connectivity.** The comparable hybrid table below uses R = cation + 2 MeOH, each at 1 M, and the same one-excess-proton inventory. Bᵢ is the validated charged product complex, not neutral Pᵢ.

| Channel | New bond | E(TSᵢ)−E(R) | G(TSᵢ)−G(R) | G(Bᵢ)−G(R) | G(TSᵢ)−G(Bᵢ) |
|---|---|---:|---:|---:|---:|
| P1 | O–C2 | −4.39 | 18.15 | 14.55 | 3.60 |
| P2 | O–C1 | −11.27 | 11.07 | 5.71 | 5.36 |
| P3 | O–C3 | −10.68 | 12.51 | 7.78 | 4.73 |

All energies in this table are kcal mol⁻¹. The last column is only local cleavage of an already protonated methanol-bound product complex; it is not the neutral-isomer exchange barrier. Negative electronic TS energies relative to separated fragments coexist with positive standard-state Gibbs requirements because association and thermal terms differ.

For example, the explicit arithmetic for P2 is

ΔG‡₂ = [−816.0698513254655 − (−584.6627388354656) − 2(−115.71237713546559)] × 627.509474 = **11.07038 kcal mol⁻¹**.

Using the alternative common precursor **cation + neutral methanol dimer**, the corresponding G requirements are **14.00, 6.92 and 8.36 kcal mol⁻¹** for P1/P2/P3. This is a different association reference, not a different saddle. It leaves the channel differences unchanged. The neutral dimer is independently optimized and frequency-validated; its concentration was not assumed.

P1 capture at the phenyl-bearing C2 has a forming C–O distance **1.906 Å** and exactly one imaginary mode **−278.14 cm⁻¹**, with a C–O mode projection magnitude 0.953 in the retained normal-mode normalization. Opposite mode displacements optimize to a validated encounter (C–O **3.051 Å**) and P1 product complex (**1.507 Å**), both with zero imaginary modes. The local encounter barrier is **ΔE‡ = 8.01, ΔG‡ = 10.11 kcal mol⁻¹**. The two-methanol geometry stabilizes the otherwise labile oxonium connectivity. See [P1 saddle](../outputs/hybrid_TS_P1_repair.json), [encounter](../outputs/hybrid_P1_precursor.json), [product](../outputs/hybrid_P1_product.json).

P2 capture at the CHF2-bearing C1 has C–O **2.006 Å**, one imaginary mode **−197.54 cm⁻¹**, and C–O projection 0.915. Its 14-point relaxed hybrid scan from **2.85 to 1.55 Å** has a maximum near 2.05 Å and retains the intended connectivity. Mode displacements reach the encounter (**2.747 Å**, zero imaginary modes) and product basin. A residual soft product mode was followed and removed by tighter optimization, giving a validated product with C–O **1.491 Å** and zero imaginary modes. The endpoint encounter gives **ΔE‡ = 2.06, ΔG‡ = 1.99 kcal mol⁻¹**. See [P2 scan](../outputs/hybrid_P2_scan_analysis.json), [saddle](../outputs/hybrid_TS_P2.json), [encounter endpoint](../outputs/hybrid_P2_endpoint_plus.json), [validated product repair](../outputs/hybrid_P2_repair_minus.json).

P3 capture at C3 has C–O **1.999 Å**, one imaginary mode **−220.25 cm⁻¹**, and C–O projection magnitude 0.971. Its 14-point hybrid scan also has a maximum near 2.05 Å. Mode displacement toward product reaches C–O **1.507 Å** with zero imaginary modes. The opposite displacement reaches the encounter region (**2.629 Å**, other O–ring distances 3.291 and 3.108 Å), but the endpoint retains a soft imaginary mode unrelated to C–O formation. Several refinements did not establish a fully stable encounter. Accordingly **no validated local P3 encounter Gibbs barrier is claimed**. The reaction mode, continuous relaxed scan, approach-side endpoint connectivity and validated product endpoint support the C3-capture assignment; the reported activation requirement uses the independently validated separated cation and methanol references. See [P3 scan](../outputs/hybrid_P3_scan_analysis.json), [saddle](../outputs/hybrid_TS_P3.json), [product endpoint](../outputs/hybrid_P3_endpoint_plus.json), [encounter-region endpoint](../outputs/hybrid_P3_endpoint_minus.json). This is equivalent connectivity evidence rather than a claim of a fully converged hybrid IRC.

**Competition and alternatives.** Define ΔΔG‡(P2−P3) = [G(TS₂)−G(R)] − [G(TS₃)−G(R)] = G(TS₂)−G(TS₃), and likewise P2−P1. The subtraction order matters:

| Difference, first minus second | ΔΔE‡, TZVP | ΔΔG‡, TZVP | ΔΔG‡, TZVPP composite |
|---|---:|---:|---:|
| P2 − P3 | −0.5877 | **−1.4404** | −1.4406 |
| P2 − P1 | −6.8761 | **−7.0800** | −7.0909 |

Units are kcal mol⁻¹. The composite is E(TZVPP)//geometry(TZVP) + G(TZVP) − E(TZVP); no new TZVPP Hessian is implied. Basis enlargement barely changes these differences, but it does not measure total functional, conformer or solvation error. P1 is clearly higher in the studied model; the 1.44 kcal mol⁻¹ P2/P3 margin warrants a limited, conditional preference rather than strong selectivity claims.

The r2SCAN-3c alternatives demonstrate substantial method sensitivity in the inner capture surface. Twenty fully converged relaxed points from **C–O 3.45 to 1.55 Å** descend monotonically for both P2 and P3, by **9.39 and 8.15 kcal mol⁻¹**, respectively. Relative to each explicitly stated 3.45 Å constrained start, the maximum sampled uphill electronic excursion is **0.00 kcal mol⁻¹**. Thus there is no resolved intrinsic electronic barrier on these finite inner profiles. This is not a zero standard-state Gibbs barrier, not proof of barrierlessness from infinite separation, and not a measured rate. The outer P3 scan changes approach orientation and cannot be spliced into a single uninterrupted P3 path. The hybrid method resolves low saddles in the same connectivity channels. P1 has an r2SCAN saddle (**−179.32 cm⁻¹**) and product-side IRC/endpoint evidence, but its long-distance branch can migrate toward P2. See [P2 inner profile](../outputs/P2_reverse_analysis.json), [P3 inner profile](../outputs/P3_reverse_analysis.json), [P1 saddle](../outputs/TS_assisted_P1.json), and [P1 path](../outputs/IRC_assisted_P1.json).

With only one methanol, attempted P1H/P2H oxonium optimizations dissociate into encounter structures and constrained shortening profiles do not establish stable covalent minima. That is evidence against those particular unassisted local models, not an infinite barrier or impossibility theorem. P3H does have a validated minimum and an unassisted capture saddle (**−117.63 cm⁻¹**). Small-step path displacements followed by endpoint optimizations connect that saddle to the P3H and encounter basins. Its r2SCAN requirements are **ΔE‡ = 1.92, ΔG‡ = 4.03 kcal mol⁻¹** from the encounter and **ΔG‡ = 8.86 kcal mol⁻¹** from cation + MeOH. The TZVPP/r2 composite gives **7.07** and **13.36 kcal mol⁻¹**, respectively. The missing spectator MeOH can be added to both sides to balance comparisons, but the unassisted and assisted thermal models are not identical, and their relative contributions depend on methanol activity. Evidence: [capture connectivity](../outputs/capture_connectivity.json), [unassisted energy comparison](../outputs/charged_energy_summary.json), [fine stationary points](../outputs/fine_completed.json), [local product endpoint](../outputs/late_states.json), [local encounter endpoint](../outputs/neutral_endpoints.json). The study therefore supports an assisted route for all three connectivities without assigning a unique experimental microscopic mechanism.

**Neutral-product stability, kept separate from charged capture states.** Fine-grid r2SCAN-3c optimization/frequency calculations validate all three neutral products with no imaginary modes. Their absolute G°(1 M) values are:

| Neutral product | G° / hartree | Relative G° / kcal mol⁻¹, P2 = 0 |
|---|---:|---:|
| P1 | −699.7582411454655 | 8.2503 |
| P2 | −699.7713887954656 | 0 |
| P3 | −699.7677241054655 | 2.2996 |

The full required differences are:

| Neutral difference | r2SCAN-3c G | Hybrid composite G |
|---|---:|---:|
| G(P2) − G(P3) | **−2.2996** | −1.7490 |
| G(P1) − G(P2) | **+8.2503** | +6.9972 |
| G(P1) − G(P3) | **+5.9506** | +5.2483 |

Units are kcal mol⁻¹. For example, [−699.7713887954656 − (−699.7677241054655)] × 627.509474 = −2.29963. The initial three-conformer r2SCAN comparison gave −2.3227, +8.1090 and +5.7863, respectively; fine-grid refinement does not change the order. The nine-conformer hybrid composite check likewise retains P2 < P3 < P1. The lowest sampled conformer is used, not an asserted exhaustive Boltzmann ensemble; duplicate structures after DFT relaxation were not treated as distinct physical degeneracies. Evidence: [neutral opt/frequency results](../outputs/neutral_endpoints.json), [initial conformer comparison](../outputs/neutral_summary.json), [hybrid sensitivity](../outputs/hybrid_summary.json).

For the balanced net reaction S + MeOH → Pᵢ + PhMe2SiOH,

ΔG°ᵢ = G(Pᵢ) + G(PhMe2SiOH) − G(S) − G(MeOH).

The common r2SCAN terms are −676.6360739454656, −1260.7295952254656 and −115.6710964654656 hartree for silanol, S and MeOH, respectively. Substitution yields **+4.00 (P1), −4.25 (P2), −1.95 (P3) kcal mol⁻¹**. These are reaction Gibbs energies, not activation barriers. The complete coefficients and arithmetic are retained in [formation_arithmetic.json](../outputs/formation_arithmetic.json) and results metrics `net_P1_G_1M`, `net_P2_G_1M`, `net_P3_G_1M`.

**Evidence quality and inference limits.** A normal native exit was not treated as proof of a valid minimum or saddle. Accepted stationary points require optimization convergence, a complete frequency calculation, appropriate imaginary-mode count and chemically assigned geometry. Every accepted hybrid saddle has exactly one intended C–O mode. P1/P2 have validated approach and product minima; P3 has validated product and equivalent approach-connectivity evidence but an unresolved soft encounter geometry. The soft or unconverged encounter Gibbs values are explicitly excluded from activation arithmetic. Original native inputs, stdout, XYZ and Hessian files remain in the job directories linked by each result evidence object; all energy analyses ran as managed programs using declared inputs and JobContext outputs.

Retained unsuccessful attempts include the Hessian-parser failure (`job_980e0698954f445dbfb7d223703da61e`), invalid small-step IRC keyword (`job_416a6336c98e46acb28c015ee7983b23`, corrected in a distinct job), the nonconverged final P1 scan step (`job_f68b8bc81d9e4d2993ec4402e1fe380f`), the two-imaginary-mode first hybrid P1 saddle (`job_bce69a4460a24be095012e5c13ee269e`, replaced by the validated repair), and the soft P2/P3 cluster refinements. Both final P3 VeryTightOpt attempts, [positive displacement](../outputs/execution_jobs/job_adead375376549c4b415b79af132503a/stdout.log) and [negative displacement](../outputs/execution_jobs/job_ed0cb3853ae74c81be0e8d34f773da5e/stdout.log), reached their optimization limits despite normal program termination; neither supplies minimum Gibbs evidence. Initial scans, truncated IRCs and unconstrained optimization jumps were not used as standalone proof of barrierlessness.

The resulting inference is therefore conditional but chemically explicit: the computed hybrid capture competition and independently computed neutral stability point toward the same connectivity, P2. Neutral thermodynamics additionally orders P3 below P1. Whether the real acidic mixture follows this route, how quickly neutral products interconvert, and whether redistribution occurs within the supplied experimental duration require acid/speciation, concentration and exchange-path information beyond these calculations.
