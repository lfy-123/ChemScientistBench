# Case 08: Ni/PyBOX cycloaddition — evidence and limits

**Status: partial; the entry path remains unresolved.** The calculations support a polar, stepwise candidate: Ni binds the bicyclobutane's acylimidazole N/O donors; benzothiazole N addition opens its central bond; the resulting enolate-like intermediate closes by forming a bond to benzothiazole C2. Both R and S C–C closure saddles have chemically assigned imaginary modes and valid minima on both sides. Formation of the open intermediate from the encounter complex is not yet established by a validated saddle/path. These results do not establish a complete catalytic cycle.

The sampled closure saddles give a weak, entropy-sensitive preference. Harmonic BP86 and composite B3LYP free energies favor **R at P27**, whereas 50/100 cm⁻¹ entropy-floor models weakly favor **S**. The signed sensitivity envelope is **−0.169 to +0.374 kcal mol⁻¹** for G(S saddle)−G(R saddle), corresponding conditionally to **42.93–65.26% R** at 298.15 K. This envelope describes the tested models, not a confidence interval or a bound on the real reaction. A robust experimental major configuration therefore remains unresolved. The experimental 92.5:7.5 er requires an effective barrier difference of **1.489 kcal mol⁻¹** under irreversible competition and equal-prefactor assumptions. The strongest tested closure bias is at least **1.115 kcal mol⁻¹ smaller**.

## Identity, mapping, and molecular scope

Inputs are [molecules.json](../molecules.json), [precursor definitions](../precursor_definitions.json), and [permitted facts](../facts_and_conditions.json). Only the supplied benzothiazole A, bicyclobutane B, product P, (S,S)-tert-butyl PyBOX L and nickel precursor were considered. Experimental conditions are 25 °C, CHCl₃, nitrogen, A 0.15 mmol, B 0.10 mmol, Ni(OTf)₂ 10 mol%, L 12 mol%, 2 mL, 12 h. The supplied 75% NMR yield and er are context, not computed results.

The primary model is [NiII(L)(B)]²⁺ plus A, with **all atoms of L/A/B retained**. It omits both triflates as an outer-sphere approximation and represents CHCl₃ by CPCM. Neither this active-species assignment nor outer-sphere triflate behavior is experimentally supplied or proven here. Singlet and triplet binding minima were calculated; the reaction branch uses charge +2, multiplicity 3. Neutral free A and B are singlets. No alternative nickel salt or ligand data were imported. Explicit ion pairing, solvent coordination, other active charges/spins, spin crossing, and a broad conformer ensemble remain untested.

Chemical C2 of benzothiazole is **A atom_id 6 → P atom_id 27**; benzothiazole N is A7→P19 and S is A5→P26. The complete A→P mapping is {1:22, 2:23, 3:24, 4:25, 5:26, 6:27, 7:19, 8:20, 9:21}; B1–B18 map identically to P1–P18. See [corrected mapping](../outputs/intact_reaction_mapping.json). In full native geometries the zero-based indices are Ni51, A6=89, A7=90, B9=60, B11=62, carbonyl O8=59, imidazole N5=56. Ligand donor atom_ids L9/L24/L16 have indices 23/22/14; ligand stereocenters are L5/L17 = S/S. Name numbering and atom_id numbering are distinct.

The required graph change is **break B9–B11; form A7–B11 and A6–B9**, retaining both CH₂ bridges and fused aryl–S/aryl–N bonds. At P27, the priorities are S > N > C > H. RDKit 2025.09.5 `rdCIPLabeler.AssignCIPLabels` applied to the supplied product graph and calculated coordinates gives P9/P11/P27 = S/S/R for the R product and R/R/S for the S product, while L remains S/S. Product labels projected onto a preclosure structure are only branch labels, not a claim of an established tetrahedral center.

## Execution and energy conventions

The dependency-ordered workflow was: (1) construct and screen intact coordination/reactive poses and compare singlet/triplet binding; (2) refine intact minima, perform relaxed N-addition/closure scans and optimize candidate saddles; (3) validate final Hessians, ligand/product identity, modes and displaced endpoints; (4) refine electronic energies with a larger basis/hybrid functional and analyze solvent, dispersion, charge/bond indices, and entropy sensitivity; (5) assemble results on common inventories. Pilot scan frames were reused as saddle guesses. Independent free-component and single-point calculations ran concurrently within 48 cores/204800 MiB. Invalid fragmented screens were excluded, not recycled as scientific energies.

Native calculations used **ORCA 6.1.1**. Geometry optimization and analytic frequency calculations used BP86-D3BJ/def2-SVP, RI with def2/J, TightSCF, CPCM(CHCl₃), 298.15 K; selected endpoint jobs used TightOpt. Hybrid single points used **B3LYP-D3BJ/def2-TZVP, RIJCOSX/def2/J, TightSCF**, on BP86 solvent geometries, both with CPCM(CHCl₃) and without solvent. Native decks record exact iteration and optimizer settings. Typical jobs used 16 cores/32768 MiB, endpoint jobs 8 cores/16384 MiB. Scientific programs ran only as managed jobs in the single selected `quantum` runtime, using ASE 3.29.0, NumPy 2.4.6 and RDKit 2025.09.5 where required. No unmanaged scientific interpreter was used.

Electronic energies E, enthalpies H and Gibbs energies G are distinguished. Native harmonic G is at 298.15 K and 1 atm. A per-species RT ln(RT C°/p°) correction converts to 1 M; for a 2→1 association this is **−1.894328445 kcal mol⁻¹**. It cancels between saddles with the same Ni+L+A+B, +2 triplet inventory. Composite G = E(B3LYP/TZVP) + [G(BP86/SVP)−E(BP86/SVP)]. The 50 and 100 cm⁻¹ sensitivity models replace only the entropy of each positive low-frequency harmonic mode by that at the floor; they retain harmonic ZPE and enthalpy and exclude the imaginary mode. They are not a full hindered-rotor treatment. Conversion: 1 Eh = 627.509474 kcal mol⁻¹. No BSSE correction was applied.

## Binding and connectivity evidence

Both NiLB spin-state minima retain all organic bonds and ligand S/S configuration and have no imaginary frequencies. Triplet minus singlet energies are ΔE = **−2.955 kcal mol⁻¹**, ΔG(harmonic) = **−4.304 kcal mol⁻¹** at BP86/SVP. This supports selecting a triplet branch in this model, but does not exclude other spin states along the reaction.

For NiL²⁺ + B → NiLB²⁺, BP86 ΔE = **−60.544**, ΔH = **−57.390**, ΔG°₁M = **−43.194 kcal mol⁻¹**; the entropy-floor range is −43.187 to −42.549. B3LYP composite harmonic ΔG°₁M is **−40.233 kcal mol⁻¹**. Strong binding to an unsaturated dication is model-dependent and is not a measured solution equilibrium. Triplet Ni–N(imidazole B5) and Ni–O(B8) distances are **2.007 and 2.167 Å**; the three ligand Ni–N distances are 2.175/2.037/2.096 Å. See [binding validation](../outputs/validated_binding.json), [thermochemistry](../outputs/binding_thermochemistry.json), and [environment analysis](../outputs/environment_analysis.json). In `binding_thermochemistry.json`, the legacy `binding.E_Eh/G_Eh/H_Eh` names contain differences in **kcal mol⁻¹**, not Eh; the species-level energy fields are Eh.

The intact encounter minimum has N(A7)···B11 = **3.789 Å**, A6···B9 = **4.183 Å**, and B9–B11 = **1.604 Å**. Its association from NiLB+A has ΔE = −19.174 and ΔG°₁M = −5.422 kcal mol⁻¹. The relaxed N-addition scan provides only screening evidence: a discontinuity accompanies ring opening and the 26.071 kcal mol⁻¹ scan maximum relative to its start is **not a validated activation barrier**. The [scan analysis](../outputs/stepwise_dft_scan_analysis.json) preserves all points. The entry FAST-NEB-TS calculation did not yield a converged path result during this run.

The validated R open intermediate contains an N(A7)–B11 bond of **1.495 Å**, a broken central bond at **2.134 Å**, and an unformed A6···B9 bond at **3.126 Å**. Its final Hessian has no imaginary modes. Mayer indices support an enolate-like/polar intermediate: acyl C7–B9 increases from 1.0344 in free B to **1.5637** in the open state while C7–O8 decreases from 2.0129 to **1.3179**. The new N–C index is **0.8581**; central B9–B11 and new C–C are not printed above ORCA's 0.1 threshold (not exact zero). The A-fragment Mulliken charge is **+0.7017 e** in the open state, +0.3343 e at R closure and +0.0548 e in the product. This partition-dependent evidence supports charge transfer and bond reorganization, not a unique oxidation-state assignment. Spin remains predominantly on Ni (~1.57 Mulliken spin population). See [electronic analysis](../outputs/electronic_identity_analysis.json).

|State|N(A7)–B11 / Å|A6–B9 / Å|B9···B11 / Å|Final imaginary modes / cm⁻¹|
|---|---:|---:|---:|---|
|R open intermediate|1.4952|3.1258|2.1342|none|
|R closure saddle|1.5102|2.1368|2.0896|−263.05|
|R product|1.5218|1.5767|2.0464|none|
|S closure saddle|1.5069|2.1301|2.0898|−275.81|
|S product endpoint|1.5211|1.5735|2.0468|none|

Both closure saddles converged and have one final imaginary mode dominated by the forming A6–B9 bond. Normalizing the mode to unit maximum atomic displacement, its C–C distance derivative is −1.6201 for R and +1.6390 for S; corresponding N–C derivatives are only −0.0222/+0.0271. The signs depend on arbitrary eigenvector direction. R ±0.35 Å displacements relaxed to an open minimum and the R product minimum. The S saddle's two displacements relaxed to a valid S product minimum and, after soft-mode refinement, a valid open minimum. Thus mode chemistry plus endpoints, not the mere presence of one imaginary frequency, establishes both closure connections. These endpoint optimizations are not an IRC trajectory and do not establish the entry step.

The native files and state audits are indexed in [evidence_index.md](evidence_index.md). Important audits are [R TS](../outputs/R_TS_validation.json), [S TS](../outputs/S_TS_validation.json), [R open endpoint](../outputs/R_TS_minus_endpoint_validation.json), [R product endpoint](../outputs/R_TS_plus_endpoint_validation.json), [S product endpoint](../outputs/S_TS_minus_endpoint_validation.json), [S open endpoint](../outputs/S_open_endpoint_minus_refined_validation.json), [R product identity](../outputs/product_R_and_mirror_audit.json), [S product](../outputs/S_product_validation.json), [R mode](../outputs/R_TS_mode_S_scan.json), and [S mode](../outputs/S_TS_mode.json).

## Conditional selectivity and its physical origin

Define ΔΔG = G(S closure saddle)−G(R closure saddle), with the same charge, spin, component inventory and standard state. For equilibrating accessible intermediates and equal transmission factors, kR/kS = exp(ΔΔG/RT). Without precursor equilibration and entry-path competition, this is not an overall product-er prediction. These two saddles are diastereomeric catalyst complexes that lead to enantiomeric organic products.

|Electronic model / thermal treatment|ΔΔG / kcal mol⁻¹|Conditional R:S|
|---|---:|---:|
|BP86/SVP, harmonic|+0.373512|65.258:34.742|
|BP86/SVP, 50 cm⁻¹ entropy floor|−0.155056|43.494:56.506|
|BP86/SVP, 100 cm⁻¹ entropy floor|−0.060583|47.446:52.554|
|B3LYP/TZVP composite, harmonic|+0.359956|64.738:35.262|
|B3LYP/TZVP composite, 50 cm⁻¹ entropy floor|−0.168612|42.933:57.067|
|B3LYP/TZVP composite, 100 cm⁻¹ entropy floor|−0.074139|46.876:53.124|

BP86 electronic ΔΔE is +0.127605 and ΔΔH +0.146404 kcal mol⁻¹; entropy changes are large enough to reverse the small bias. **R is only the conditional harmonic prediction; no stable favored absolute configuration is supported across the tested thermal models.** Neither equilibrium product-energy differences nor scan maxima were used as kinetic er evidence. The experimental conversion is |ΔΔG‡eff| = RT ln(92.5/7.5) = **1.488503 kcal mol⁻¹** at 298.15 K; experiment alone does not identify its sign/configuration. The sampled closure models do not reproduce its strength. See [full selectivity analysis](../outputs/selectivity_analysis.json) and [CSV](../outputs/selectivity_sensitivity.csv).

Actual environmental calculations show why a simple steric story is insufficient. At the same solvent-optimized saddle geometries, B3LYP electronic S−R is **−1.111170 kcal mol⁻¹ in gas** and **+0.114049 in CPCM(CHCl₃)**, a solvent-dependent shift of **+1.225218 kcal mol⁻¹** toward R. The D3BJ contribution S−R is **+0.665008 kcal mol⁻¹**, favoring R dispersion. These are computed model terms, not an additive, unique causal decomposition of the full free energy. Solvent also weakens calculated B binding: ΔEbind changes from −79.765853 (gas) to −57.583254 (CPCM), **+22.182599 kcal mol⁻¹**, consistent with differential stabilization of the separated dication and neutral substrate.

The nearest benzothiazole/tert-butyl heavy-atom contact is A6–L23 = **4.151 Å** in R and A6–L3 = **3.693 Å** in S. The nearest B/tert-butyl contact is O8–L23 = **3.230/3.164 Å** (R/S); Ni–O is **2.070/2.088 Å** and Ni–N(B5) **1.990/1.991 Å**. The chiral pocket therefore produces measurably different placement and dispersion/solvent response, but the contacts do not prove a dominant repulsive clash or hydrogen bond. The supported explanation is a near-cancellation of electronic, solvation, dispersion and soft-mode entropy effects in this sampled dication model. Missing ion-pair and conformer effects could readily exceed the residual bias.

## Exclusions, unresolved work, and traceability

Early xTB/force-field screens fragmented identities and were excluded from thermochemistry/path claims. An early DFT NiLA model fragmented PyBOX. Direct concerted R/S saddle searches did not converge and were cancelled; their failure does not exclude a concerted mechanism. Early N-addition saddle attempts followed soft motions or failed convergence; a −16.41 cm⁻¹ mode was not assigned as an entry saddle. Soft N-adduct candidates (−18.59/−16.92 cm⁻¹) were superseded by the validated open endpoint. One S scan failed its SCF guess after two points and was resumed with a changed PAtom guess, keeping the original and resumed records separate. Native syntax failures and the superseded early atom mapping are retained but contribute no scientific energy claims. The corrected map did not change A6/P27 or native reaction indices.

A full mechanism and kinetic configuration prediction require validated entry paths and competing entry orientations, precursor interconversion, counterion/solvent coordination and conformer sampling, spin alternatives/crossings, and product release/catalyst regeneration. No statistical uncertainty is assigned. The result is an auditable partial molecular explanation, not a claim that the experimental reaction is weakly selective.

## Reaction-energy arithmetic and common references

The managed [final assembly](../code/assemble_final_results.py) produces [energy JSON](../outputs/final_thermochemistry.json) and [CSV](../outputs/final_thermochemistry.csv). Reaction values below refer to **NiLB²⁺ + A → NiLP²⁺**, not to isolated free product plus regenerated catalyst. The common reference is one triplet NiLB²⁺ and one singlet A, each in CPCM(CHCl₃). Product release is not computed.

For the R product, ΔE = [−4049.215472845590 − (−3326.748355112059) − (−722.429773491582)] × 627.509474 = **−23.433866 kcal mol⁻¹**. The harmonic free-energy expression is ΔG°₁M = [−4048.50267479 − (−3326.13305686) − (−722.36102268)] × 627.509474 − 1.894328445 = **−7.287929 kcal mol⁻¹**. The corresponding S product values are **−22.901328** (ΔE) and **−6.477036 kcal mol⁻¹** (ΔG°₁M). The displaced S endpoint is a slightly different product conformer, with ΔE = −23.151426 and ΔG°₁M = −6.650900. These differences reinforce that the conformer ensemble is incomplete; product stability is not kinetic selectivity.

|State minus NiLB+A|ΔE / kcal mol⁻¹|ΔH / kcal mol⁻¹|ΔG°₁M harmonic / kcal mol⁻¹|
|---|---:|---:|---:|
|R open|−20.171696|−18.380800|−5.409204|
|R closure saddle|−12.636099|−11.506924|+2.169611|
|S closure saddle|−12.508494|−11.360519|+2.543124|
|R product|−23.433866|−20.940248|−7.287929|
|S product initial conformer|−22.901328|−20.431646|−6.477036|
|S product endpoint conformer|−23.151426|−20.696235|−6.650900|

For the validated local R closure, ΔE‡ = E(R saddle)−E(R open) = **7.535597 kcal mol⁻¹**, ΔH‡ = **6.873877**, and ΔG‡ = [−4048.48760324 − (−4048.49968085)] × 627.509474 = **7.578815 kcal mol⁻¹**. The 50/100 cm⁻¹ entropy-floor barriers are **7.911990/7.680721 kcal mol⁻¹**. No association correction enters this 1→1 step. These are local closure barriers; the entry scan maximum is not a substituted overall activation free energy.

The subsequent hybrid refinement of the validated R open intermediate gives E(B3LYP/TZVP, CPCM) = **−4050.126893459977 Eh**. Combining this with the R saddle E = −4050.104506707574 Eh and the BP86 thermal correction gives a **14.091117 kcal mol⁻¹** local R closure free-energy barrier (50/100 cm⁻¹ floors: **14.424292/14.193023**). See [managed refinement](../outputs/refined_R_closure_barrier.json), [analysis code](../code/refine_local_barrier.py), and [native hybrid log](../outputs/execution_jobs/job_79bf1d71ae9f4c38bd338e1dbd01c0d1/stdout.log). This considerable absolute-barrier method dependence limits rate estimates; it does not alter the separately computed small R/S saddle difference.

The first S open endpoint and one soft-mode refinement retained two imaginary modes (−16.73/−14.00 and −16.60/−13.90 inverse cm). These structures are excluded as minima. The opposite soft-mode displacement produced the valid minimum described below; the failed refinements are retained as separate evidence.

The S saddle's other displacement yielded the required open-intermediate minimum after removing the soft modes. Its final Hessian has no imaginary frequencies; P27 is S, N(A7)–B11 = 1.4965 Å, B9–B11 = 2.1268 Å, and A6···B9 = 2.9923 Å. Together with the valid S product endpoint and the S closure mode dominated by A6–B9 shortening, this establishes the S closure connectivity. The S branch minimum audit is [here](../outputs/S_open_endpoint_minus_refined_validation.json); the two unsuccessful soft-mode audits remain separately recorded. The corresponding hybrid local-barrier calculation is complete and included below.

The entry FAST-NEB-TS job failed with exit code 2 after exhausting the NEB and subsequent TS optimization cycles. The native log reports nonconvergence and aborts before frequencies. No entry barrier or continuous entry path is claimed. Both closure branches remain supported, while overall kinetic selectivity and the experimentally major configuration remain unresolved.

The S open hybrid calculation gives a harmonic local closure barrier of **14.082294 kcal/mol**, with entropy-floor values **13.343702/12.949738** ([analysis](../outputs/refined_S_closure_barrier.json)). The R value is 14.091117 kcal/mol, so S minus R is **−0.008823 kcal/mol**. The floor treatments give larger local S preferences. These local barriers use different branch minima and exclude precursor population differences; they do not predict overall er.
