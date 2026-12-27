# Methanethiolate addition to PI1 and PI2: final computational report

This is a **partial scientific prediction**, closed out using completed evidence. A unique observed or kinetically dominant monoaddition product cannot be assigned for either substrate. The most defensible thermodynamic result is that **β′ sulfur addition (S at C21) gives the lowest sampled open anion for both PI1 and PI2**. Protonated-product ordering differs from anion ordering. PI2 oxygen-cyclized endpoints are more favorable relative to simple addition, and its validated carbon-closure saddle elevation is lower than PI1's. Second MeSH addition to PI1 can be thermodynamically favorable, but the answer depends on the monoaddition connectivity.

No measured distribution, counterion, proton-donor activity or reaction time was supplied. No yields or product fractions are inferred. The operator ended research and authorized report-only closeout; unresolved calculations and unvalidated paths are not treated as completed scientific evidence.

## Molecular identity and model

The supplied [system](../data/system.json) and [mapped graphs](../data/molecular_structures.json) specify the (2Z,4E) dienoates bearing cyclopentenone (PI1) or cyclohexenone (PI2). SDF coordinates were treated as two-dimensional depictions, not minima. α, β, γ, δ, α′ and β′ correspond to C2, C3, C4, C5, C20 and C21. The ring ketone is C24/O25 in PI1 and C25/O26 in PI2. The candidate labels were not used as rankings; β/γ attacks and alternative protonation graphs were also examined.

Neutral parents, MeSH and neutral mono/bisadducts have charge 0; MeS−, enolates and enolate–MeSH complexes have charge −1. Every state is a closed-shell singlet. MeSH is an explicitly chosen proton/thiol reservoir. No counterion is modeled.

The workflow was mapped-graph/stereoisomer construction and RDKit conformer sampling, GFN2-xTB/ALPB chloroform screening, then ORCA 6.1.1 r2SCAN-3c/SMD chloroform optimization and frequencies (TightSCF, TightOpt). The endpoint dataset contains 103 records, of which 93 passed minimum/connectivity/stereochemical checks. Informative geometries received 42 endpoint wB97X-D4/def2-TZVPD single points (def2/J, RIJCOSX, TightSCF, DEFGRID3, SMD chloroform). Three audited closure saddles also have hybrid single points. Hybrid free energies mean E(hybrid)+G(r2SCAN)-E(r2SCAN) on matching geometries; they are not hybrid optimized free energies.

The initial [candidate-generation program](../outputs/execution_jobs/job_8643f35e2ef14a50ac18b0b6ba165140/code/agent_program.py) used RDKit ETKDGv3, 24 attempted conformers per enumerated stereoisomer, seed 20261127 plus stereoisomer index, and 0.4 Å RMS pruning. Unassigned stereoisomers were capped at 64 and enantiomer pairs reduced for the achiral model. MMFF94s optimization used up to 1000 iterations, with UFF where MMFF parameters were unavailable; initially at most four neutral and two anionic representatives per connectivity were retained. Later targeted hypotheses and displaced minima supplemented this finite screen. Native screening used xTB 6.7.1, GFN2, tight optimization, ALPB CHCl3 and zero unpaired electrons ([example request](../outputs/execution_jobs/job_df6fab19b66a47268dc23b1466cf4d1d/request.json), [output/version](../outputs/execution_jobs/job_df6fab19b66a47268dc23b1466cf4d1d/stdout.log)). This is limited conformer/stereoisomer coverage, not an exhaustive search.

The minimum validator rejects frequencies below −10 cm−1 and records smaller negative modes separately, along with state, frequency-count, bond-distance and retained E/Z checks. “Validated minimum” refers to those implemented checks; no electronic-structure method provides an exact experimental structure or energy.

All free energies below are kcal/mol at 298.15 K and a 1 M solution standard state, using the ORCA qRRHO treatment with a 100 cm−1 reference unless stated otherwise. Each molecular free energy receives RT ln(0.08205736608096 T) for conversion from the 1 atm convention to 1 M. This does not set an experimental concentration. RRHO and a 100 cm−1 entropy-floor model provide sensitivity checks. Numerical parsing, geometry generation and calculations were managed jobs; full native evidence remains at its original paths.

## Balanced definitions

The calculations compare these distinct reactions:

- Initial addition: PI + MeS− → adduct−; ΔG = G(adduct−) − G(PI) − G(MeS−).
- Overall neutral monoaddition: PI + MeSH → neutral monoadduct; ΔG = G(mono) − G(PI) − G(MeSH).
- Proton transfer: adduct− + MeSH → neutral monoadduct + MeS−; ΔG = G(mono) + G(MeS−) − G(adduct−) − G(MeSH).
- Second addition: mono + MeSH → bisadduct; ΔG₂ = G(bis) − G(mono) − G(MeSH).

Equal-composition product differences need no reservoir term. Native energies in Eh are converted with 627.509474 kcal mol−1 Eh−1. The [balanced analysis](../outputs/execution_jobs/job_50232c1db92448f89f27af455a2b0e5c/outputs/balanced_comparisons.json) contains each selected conformer, signed coefficient, energy and arithmetic; the [CSV](../outputs/execution_jobs/job_50232c1db92448f89f27af455a2b0e5c/outputs/balanced_comparisons.csv) provides all 146 comparisons. An anion energy is never subtracted directly from a neutral-product energy without balancing the proton reservoir.

## Initial addition and PI1 monoaddition assignment

Open-anion free energies relative to β′ (zero), shown as r2SCAN / hybrid composite. The r2SCAN column includes the lower completed route endpoints checked at closeout; hybrid values use only geometries for which a hybrid calculation actually finished:

| Sulfur site | PI1 | PI2 |
|---|---:|---:|
| α, C2 | +6.00 / +3.64 | +6.91 / +3.63 |
| δ, C5 | +9.99 / +6.94 | +12.70 / +8.58 |
| β′, C21 | 0 / 0 | 0 / 0 |
| γ, C4 | +14.48 / +12.49 | +13.90 / +10.81 |

This supports β′ as the thermodynamic open-anion preference, not automatically as the fastest initial sulfur attack. PI1 β′ anion formation is −10.79 / −7.32 kcal/mol relative to PI1 + MeS−. The corresponding PI2 values are −9.32 / −4.78. The original 93-minimum library gave PI2 α = +7.32 and PI1 γ = +14.51 at r2SCAN. Late validated endpoints lower these by 0.408 and 0.025 kcal/mol, respectively; no hybrid calculation exists on those late geometries. The [reference audit](../outputs/execution_jobs/job_9f09c407e0804b9a9a609c3491aedb0e/outputs/reference_corrections.json) preserves both references.

Neutral endpoint energies below use the corresponding **standard β′ product S21/H20** as zero. S identifies initial sulfur attachment; H identifies the subsequently protonated carbon. Oα/Oγ cycles arise after S21 attachment and form O25/O26–C2 or –C4, respectively, with H at C5. The carbon cycle arises after S2 attachment, forms **C5–C21**, and has H at C20. Thus “α cyclization” is not synonymous with initial α sulfur attack.

| Neutral connectivity | PI1 r2SCAN / hybrid | PI2 r2SCAN / hybrid |
|---|---:|---:|
| Standard α, S2/H5 | +0.52 / −2.30 | +0.31 / −2.80 |
| Standard δ, S5/H2 | −1.56 / −3.61 | −0.52 / −3.67 |
| Standard β′, S21/H20 | 0 / 0 | 0 / 0 |
| γ simple, S4/H5 | −3.26 / −5.27 | −1.88 / −4.33 |
| Remote β′, S21/H2; C3=C20 | −3.08 / −2.92 | −1.29 / −1.80 |
| Adjacent-H α, S2/H3 | −0.28 / −2.83 | +0.03 / −2.33 |
| Adjacent-H δ, S5/H4 | −2.58 / −4.18 | −1.72 / −3.95 |
| Oα cycle | +10.51 / +7.20 | +0.03 / −3.25 |
| Oγ cycle | +2.92 / +2.45 | −6.92 / −7.42 |
| Carbon cycle, C5–C21 | −8.39 / −14.96 | −7.60 / −14.16 |

PI1 therefore has **no securely assigned unique protonated monoaddition product**. Conditional on β′ sulfur addition, remote C2 protonation is a more stable neutral connectivity than local C20 protonation by 3.08 / 2.92 kcal/mol. Yet transfer from MeSH to that remote site is +9.46 / +2.14 kcal/mol relative to β′ anion + MeSH. Standard C20 protonation is +12.54 / +5.07. The stability of the neutral products alone does not establish their population under this donor assumption.

These connectivity labels include bond-order changes: standard α and δ products have C3=C4; γ S4/H5 retains C2=C3 and the ring C20=C21; standard β′ retains both dienoate double bonds; remote S21/H2 replaces C2=C3 and ring C20=C21 with C3=C20. O-cycles retain a cyclic enol-ether bond C20=C24 (PI1) or C20=C25 (PI2), whereas the carbon cycle retains the ketone and has C3=C4. The β′/γ bisadduct has sulfur at C21 and C4 and added H at C20 and C5; the β′/δ bisadduct has sulfur at C21 and C5 and added H at C2 and C20. Full mapped SMILES and graph differences are in the [closeout graph audit](../outputs/execution_jobs/job_88be19b8d774453a8a054ed7bea5a1f0/outputs/closeout_audit.json). No unique absolute stereochemical product assignment is made.

## PI1 simple addition versus cyclization

PI1 Oγ cyclization is disfavored relative to several simple endpoints: it lies 6.18 / 7.71 kcal/mol above the γ simple product and 4.48 / 6.05 above standard δ. Oα is still higher. This does not mean every PI1 cycle is unstable: its carbon cycle is 8.39 / 14.96 kcal/mol below standard β′ simple addition.

The carbon-closure saddle is a validated first-order stationary point with a strictly downhill IRC and separately optimized open/cyclic endpoints. Its elevation above the lowest sampled α anion is **22.30 / 24.74 kcal/mol**. Relative to the particular reactive open conformer reached by displacement, the r2SCAN elevation is 14.84; that conformer itself lies 7.46 above the lowest sampled α anion. Access to that conformation is a separate, incompletely mapped step. Native saddle evidence: [PI1](../outputs/execution_jobs/job_982c0deb3190405f9bd3f7ad60c5d677/stdout.log); [strict IRC audit](../outputs/execution_jobs/job_d7ea45129b17425399373e038cb46589/outputs/irc_validation.json); [balanced route comparisons](../outputs/execution_jobs/job_f4b976b25de94168a854ed7c20bb0cd3/outputs/route_comparisons.json).

Initial attack has weaker, site-specific support. The completed direct α approach releases to an α anion with S–C2 = 1.874 Å and no imaginary modes, 1.92 kcal/mol above the lowest α minimum. A PI1 δ reverse sulfur scan recovers the supplied (2Z,4E) parent, with a 6.278 kcal/mol electronic rise from its bound end ([scan evidence](../outputs/execution_jobs/job_e20e0b53551c4031ade8bff38403eae5/outputs/scan_results.json)). This supports a sampled local δ connection, not an exact Gibbs barrier or preferred site. Some other reverse scans recover altered parent stereochemistry or another attachment site and cannot be used as formation paths from the supplied parent.

Explicit-MeSH complete relaxed scans provide complementary evidence. Relative to the same lowest electronic-energy β′ anion + MeSH reference, the sampled electronic maxima are 6.88 for remote C2 protonation, 10.75 for C20 protonation, and 13.76 for coupled Oγ closure/proton transfer. These suggest that simple protonation is easier along the sampled PI1 paths, but they are **finite constrained electronic profiles, not Gibbs activation barriers or a branching calculation**. Coordinates, donor orientations and conformers differ. See [normalized profiles](../outputs/execution_jobs/job_7db0c61669404306892af223b836b604/outputs/normalized_profiles.json).

On releasing the constrained C20-protonated complex, the proton returns to MeSH: H–C20 = 2.340 Å and S–H = 1.357 Å in a validated minimum ([validation](../outputs/execution_jobs/job_9c4ce2c1c292455891517c69df0d7ef5/outputs/endpoint_validation.json)). Thus that particular path does not establish a persistent C20-H product complex. Conversely, the Oγ protonated complex remains a minimum with O25–C4 = 1.487 Å and H–C5 = 1.122 Å ([validation](../outputs/execution_jobs/job_cfdae510b6c14773997864cef9743635/outputs/endpoint_validation.json)). A stable cyclic endpoint still does not prove competitive formation from the open enolate; its complete downhill connection is not established by the accepted evidence.

The Oγ products have a 5/5 fused system for PI1 and a 5/6 system for PI2 sharing the enol edge. The C3–C20–C21 angle is 141.596° versus 131.329°, and C21–C20–ketone-carbon is 109.521° versus 120.967° ([geometry analysis](../outputs/execution_jobs/job_fef8e1943ed147f38fa2570ca7249c80/outputs/fusion_geometry.json)). These distortions are consistent with a less accommodating PI1 fusion. They are not a quantitative strain-energy decomposition.

## Second MeSH addition to PI1

| Balanced incremental comparison | r2SCAN | Hybrid |
|---|---:|---:|
| Standard S21/H20 mono → β′/γ bis | −3.589 | −8.965 |
| γ mono → the same β′/γ bis | −0.327 | −3.700 |
| Remote S21/H2 mono → β′/δ bis, direct graph addition | +3.152 | −3.414 |

For example, the first row uses G values in Eh:

ΔG₂ = [−1756.852540745466 − (−1318.208126155466) − (−438.638694985466)] × 627.509474 = **−3.589 kcal/mol**.

The corresponding hybrid-composite arithmetic is [−1757.893248400533 − (−1319.131059898369) − (−438.747901789695)] × 627.509474 = **−8.965 kcal/mol**. Native r2SCAN outputs are [bisadduct](../outputs/execution_jobs/job_811dc5c2548f49e58a47c9abb2bda378/stdout.log), [monoadduct](../outputs/execution_jobs/job_648b0cfc8dd247a2bce849d153b87d3b/stdout.log) and [MeSH](../outputs/execution_jobs/job_b298c79a4d50407a94d9561af8e0d490/stdout.log). Thus second addition is thermodynamically competitive from the standard β′ monoaddition product. From the more stable γ monoaddition graph, its r2SCAN driving force is marginal. For the potentially relevant remote S21/H2 monoaddition graph, the direct β′/δ second addition changes sign between methods, so a robust favorable/unfavorable assignment is not justified. These arithmetic checks are reproduced in the [closeout audit](../outputs/execution_jobs/job_88be19b8d774453a8a054ed7bea5a1f0/outputs/closeout_audit.json).

Remote S21/H2 → β′/γ bis has a balanced endpoint difference of −0.507 / −6.041 kcal/mol, but requires proton redistribution; it must not be represented as direct second addition to that monoaddition graph. No second-addition barrier was established. These values predict neither rate nor observed bisadduct fraction.

## PI2 cyclic products and accessible routes

Both the carbon cycle and Oγ cycle are thermodynamically below the sampled simple products. Oα is a distinct competing connectivity: nearly degenerate with standard β′ at r2SCAN, but 3.25 kcal/mol below it with the hybrid correction. Carbon minus Oγ is −0.68 / −6.74 kcal/mol. Thus both methods favor the carbon endpoint, but its advantage over Oγ is strongly method-sensitive; the r2SCAN near tie cannot support a precise product ratio.

The strongest PI2 accessibility evidence is for **α-anion → carbon cyclic anion** and **β′-anion → Oα cyclic anion**. Both have first-order saddles, strictly downhill IRCs and validated endpoint structures. The carbon-closure elevation is **17.59 kcal/mol at r2SCAN** using the late lower α minimum. The original-library comparison was 17.18 / 20.16 kcal/mol at r2SCAN / hybrid, versus 22.30 / 24.74 for PI1; the hybrid value cannot be updated without a hybrid energy on the late geometry. The PI2 local reactive conformer gives a 5.51 kcal/mol r2SCAN elevation and lies 11.67 above the original-library α reference. Native saddle: [PI2 carbon](../outputs/execution_jobs/job_2760fef49046466aaefd4f5e8cf6dc75/stdout.log); [IRC audit](../outputs/execution_jobs/job_82d232ecf43c4ca6b5cfedfb777bb7db/outputs/irc_validation.json).

The late α endpoint came from an already completed direct approach, not a new closeout calculation. It has S–C2 = 1.882 Å, retained intended anion stereochemistry and no imaginary modes ([validation](../outputs/execution_jobs/job_00d1735bc3aa45429bbddfe29e911e03/outputs/endpoint_validation.json)). It supports the identity of an open α basin but does not repair the failed initial sulfur-saddle IRC connection.

PI2 Oα closure costs **28.38 / 32.42 kcal/mol** above the lowest β′ anion, or 19.79 at r2SCAN above its local reactive open conformer. The cyclic endpoint has O26–C2 = 1.444 Å and retains S–C21 = 1.873 Å ([endpoint validation](../outputs/execution_jobs/job_e9b8eaad1d11479884ea506c64c53ead/outputs/endpoint_validation.json)). This establishes a local route, not a low-barrier dominant route. Native saddle: [PI2 Oα](../outputs/execution_jobs/job_8a97cfcd0f9e402b8b93df9bab8569f1/stdout.log); [IRC audit](../outputs/execution_jobs/job_074606f2de704e3c9e288c288b7c6cb6/outputs/irc_validation.json). Protonation of these anions to the neutral cycles remains a separate step; a fully connected neutral-product network has not been demonstrated.

The carbon and Oα elevations start from different open anions and are not directly competing unimolecular rate constants. For an energy-only common β′-anion reference, the PI2 carbon saddle is +24.50 / +23.79 kcal/mol; this does not demonstrate a β′-to-carbon-cycle route or rapid α/β′ equilibration. The Oα endpoint validates the new heavy-atom connectivity, but its identity with the lowest sampled neutral cyclic stereoisomer is not established by the IRC alone.

The complete PI2 explicit-MeSH profiles have electronic maxima of 5.70 and 6.13 for the two remote-C2 protonation faces, 10.66 for the completed C20 route, and 8.05 for the completed Oγ/proton-transfer route, each relative to β′ anion + MeSH. PI2 thus has finite-profile support for remote simple protonation and assisted Oγ closure. The Oγ path is lower than the sampled PI1 Oγ path on comparable separated references, consistent with the structural and endpoint contrast. These scans do not establish exact relative Gibbs barriers; incomplete opposite-face scans are not full alternatives.

The Oγ-minus-remote-C2 sampled-maximum difference is 6.88 kcal/mol for PI1 but only 2.34 for PI2. The two PI2 remote-C2 faces differ by 0.43. These managed comparisons support a narrower competition between sampled simple protonation and Oγ closure for PI2, while leaving the Gibbs branching unresolved. The two carbon-closure imaginary frequencies are −297.90 cm−1 (PI1) and −230.71 cm−1 (PI2); PI2 Oα has −477.02 cm−1. Their normal-mode projections involve the stated forming bonds and their IRC audits pass. No equivalent complete validation is claimed for Oγ formation.

A unique preferred PI2 formation connectivity remains unresolved. In particular, the low Oγ endpoint is not by itself proof of an accessible unassisted O-enolate closure, and a locally connected carbon closure does not by itself establish supply of its α-anion precursor. The β′ sulfur saddle has separately optimized parent-encounter and β′-adduct minima ([validation](../outputs/execution_jobs/job_0587d15ef2af48a5ae69e358437b611a/outputs/endpoint_validation.json)), but the original default IRC overshot uphill and is excluded as continuous path proof.

## Reliability, validation failures and scope

The original-library PI1 minus PI2 carbon-closure elevation is +5.12 kcal/mol at r2SCAN and +4.57 with the hybrid composite. RRHO and entropy-floor contrasts are 5.17/5.04 and 4.62/4.49, respectively. Including the late lower PI2 α endpoint changes the r2SCAN contrast to **+4.71 kcal/mol**. This is a relatively robust ring-size trend within the sampled model. The original-reference absolute barriers shift upward by about 2.4–3.0 kcal/mol with the hybrid method, while PI2 Oα shifts from 28.38 to 32.42.

Other conclusions are less robust. In the original-library comparison PI1 carbon-anion closure changes from +2.44 to −2.32 kcal/mol, whereas PI2 remains favorable at −6.02 / −10.65. A late PI1 cyclic endpoint lowers the r2SCAN closure value to +2.40, a small correction that preserves the method-dependent sign. The direct second addition from remote S21/H2 changes from +3.15 to −3.41. PI2 remote-C2 proton transfer changes from +8.58 to +0.067; the hybrid entropy-floor value is −0.022. Therefore proton-reservoir and second-addition conclusions near zero cannot be assigned a reliable sign. These differences are sensitivity evidence, not calibrated error bars.

PI2 carbon versus Oγ neutral-product ordering also changes which sampled carbon-cycle conformer is selected. On the hybrid-selected geometries, the electronic-method contribution to the composite gap shifts it by −6.49 kcal/mol. In contrast, PI1 remote-C2 versus standard-C20 neutral protonation retains the same selected conformers and changes by only +0.158 kcal/mol. The latter relative neutral connectivity preference is more stable across methods, even though its absolute MeSH protonation free energy remains sensitive. Only one hybrid conformer was available for the β′/γ bisadduct and for several protonated-product classes; this limits coverage rather than defining an error bar.

For standard β′ → β′/γ second addition, RRHO and entropy-floor values are −4.275/−3.488 at r2SCAN and −9.651/−8.864 with the hybrid composite: the favorable sign survives these entropy choices. Hybrid conformer coverage is incomplete; full coverage and matched-conformer checks are recorded in the balanced JSON.

A key validation correction concerns IRCs. The default Hessian-scaled first displacement jumped above several shallow sulfur-addition saddles and the PI1 assisted Oγ/PT saddle, despite native convergence and decreasing later frames. The strict validator requires the first and later frames to remain downhill within 0.001 kcal/mol. Those default paths were rejected; only the three intramolecular closures above pass the reported audit. The tighter repair attempts ended at the research limit, including jobs that never launched; none supplies a completed replacement connection. Failed initial PI2 δ-approach optimizations provide no converged energy profile. Unconverged constrained points, wrong parent stereochemistry, saddle contaminants and reopened intended rings are not counted as successful intended minima.

The [terminal registry](../research/closeout_job_registry.json) contains 693 original jobs: 615 execution-success records, 44 cancelled, 3 failed and 31 timeout. **No original research jobs remain active.** These are execution states, not counts of scientifically valid structures. Seven native jobs recorded as execution success have a failed software status in their collection records; complete profiles were not inferred from them. The endpoint library separately excludes ten records for imaginary modes, missing intended bonds or nonconvergence. Examples and their attempted inputs/logs are:

| Attempt | Actual issue and treatment | Existing evidence |
|---|---|---|
| Two PI2 δ direct scans | Initial encounter optimization did not converge within 220 steps; later PROPERTIES/SHARK failure; no converged profile | [minus input](../outputs/execution_jobs/job_3f4027fd422043b6a9946d78ae0632e3/input.inp), [minus output](../outputs/execution_jobs/job_3f4027fd422043b6a9946d78ae0632e3/stdout.log), [plus input](../outputs/execution_jobs/job_af94054f366d43859ce185cbd2747335/input.inp), [plus output](../outputs/execution_jobs/job_af94054f366d43859ce185cbd2747335/stdout.log) |
| Early PI1 carbon-TS attempt | Invalid GEOM-block syntax; later independently corrected successful TS is used | [input](../outputs/execution_jobs/job_a13dbe6f153b48248409bbef9bdf587f/input.inp), [error](../outputs/execution_jobs/job_a13dbe6f153b48248409bbef9bdf587f/stderr.log) |
| Early route parser | Hessian comment parsed as integer; no results from that failed parser used | [program](../outputs/execution_jobs/job_e39426ad16714d2083e02b220ea38035/code/agent_program.py), [error](../outputs/execution_jobs/job_e39426ad16714d2083e02b220ea38035/stderr.log) |
| Early scan parser | NumPy boolean serialization failed; corrected later analysis used | [program](../outputs/execution_jobs/job_0987f244d7494b61a0af31595b15e10b/code/agent_program.py), [error](../outputs/execution_jobs/job_0987f244d7494b61a0af31595b15e10b/stderr.log) |
| Tighter PI1 Oγ/PT IRC | Interrupted for effective research-time exhaustion; no full path claim | [input](../outputs/execution_jobs/job_1a2e3170cece44ad8fc533b365048d17/input.inp), [partial output](../outputs/execution_jobs/job_1a2e3170cece44ad8fc533b365048d17/stdout.log) |

The remaining terminal timeouts include sulfur-IRC repairs, explicit proton-transfer refinements, α-enolate protonation competitors and hybrid sulfur-saddle checks. Their absence is a scientific limitation, not evidence against the corresponding chemistry. Earlier cancellations include peripheral refinements pruned after screening and queued resource reallocations; see the [pruning record](../research/refinement_pruning.json) and [reallocation receipts](../research/dft_stage1_reallocated_submissions.json). No cancelled hypothesis is declared impossible.

The missing evidence concerns a complete competing formation network, conformer access, donor-dependent trapping and validated initial sulfur-addition selectivity. Continuum free-anion calculations in chloroform omit ion pairing and concentration effects. No thermodynamic-control argument has been established that would justify converting endpoint energies to product selectivity.

## Evidence and reproducibility

The main result sets are the [93-minimum validation dataset](../outputs/execution_jobs/job_57f88f5948694448a71f12f8c1fdc9f1/outputs/dft_results.json), [balanced endpoint/second-addition analysis](../outputs/execution_jobs/job_50232c1db92448f89f27af455a2b0e5c/outputs/balanced_comparisons.json), [strictly validated closure comparisons](../outputs/execution_jobs/job_f4b976b25de94168a854ed7c20bb0cd3/outputs/route_comparisons.json), and [35 normalized finite profiles](../outputs/execution_jobs/job_7db0c61669404306892af223b836b604/outputs/normalized_profiles.json). The latter includes 25 complete profiles and explicitly flags partial or unusable points. Native inputs, stdout, geometries and Hessians are linked through these records and retained under outputs/execution_jobs/. The [plan](../research/plan.md), [method notes](../research/report_methods.md) and [research log](../research/recovery_state.md) document the actual investigations and corrections; historical “pending” entries describe their original time, not ongoing research.

The research used a 48-core envelope, generally five 9-core native jobs plus a 2-core native job and one analysis core; selected native examples report 1,244 s for the PI2 Oα hybrid single point, 2,053 s for PI1 α endpoint optimization/frequencies and 3,329 s for the PI1 Oγ protonated endpoint. The [resource audit](../outputs/execution_jobs/job_88be19b8d774453a8a054ed7bea5a1f0/outputs/closeout_audit.json) sums 14,008,463.56 recorded user/system CPU-seconds across 624 jobs with resource records. Summed durations are 2,115,649.21 job-seconds across 639 records; they overlap and are **not elapsed or effective research time**. Missing records are not assigned invented usage. The [job table](../outputs/execution_jobs/job_88be19b8d774453a8a054ed7bea5a1f0/outputs/job_audit.csv) preserves coverage and errors. Closeout checks used one CPU per job, at most two concurrently and 8 GiB combined. No new electronic-structure or mechanism calculations were performed during closeout.

The [final evidence index](../research/evidence_index.md) links original native files directly. Existing input graphs and alkene stereochemistry were retained; no experimental baseline or measured distribution was substituted. Routes that changed the supplied parent stereochemistry were explicitly excluded as evidence of that parent's formation pathway.

The machine-readable conclusions and evidence are in [results.json](results.json). The scientific answer remains conditional where the completed evidence does not resolve formation selectivity.
