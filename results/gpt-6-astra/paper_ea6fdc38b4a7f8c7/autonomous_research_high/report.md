The contrasting outcomes are consistent with a competition between oxidation-enabled Cα–O cleavage and benzoate capture, carbonyl-dependent stabilization of the resulting electronic states, and substrate-specific reactions of the oxidized alkoxyamine. Product thermodynamics alone does not explain the series: calculated net benzoate substitution is favorable for every substrate, including those with no detected product. The most discriminating tested feature of the two Weinreb amides is a substantially lower intramolecular hydrogen-transfer barrier for the butyl side chain. The primary ketone has a shorter, stronger Cα–O bond and more costly oxidized cleavage than the secondary ketone, helping explain electrochemical persistence; these MeCN models cannot quantitatively explain its yield under different DCM electrolysis conditions.

These conclusions concern molecular factors and sampled pathways. They do not establish the complete reaction network, exact yields, absolute electrode potentials, or stereochemical outcomes. In particular, an accessible forward hydrogen transfer is not by itself proof of irreversible consumption: the connected products can return, and subsequent trapping or decomposition remains uncharacterized.

![The seven molecular identities](images/molecular_series.png)

The atom mapping is Cα=1, alkoxyamine O=2, TEMPO N=3, carbonyl C=4/O=5, and Weinreb N=6/O=7. PI3 and PI4 both have N-methoxy/N-methyl amide groups; their **Cα side chains** are methyl and n-butyl, respectively. PI7 has CH2 at the substitution site, whereas PI1 has CH(CH3). No unreported absolute configuration or enantiopurity is assigned. Product graphs retain the carbonyl backbone and replace Cα–O–N(TEMPO) with Cα–O–C(=O)Ph. Full explicit-hydrogen atom orders, bonds, state definitions and structure provenance are in the [substrate manifest](../outputs/execution_jobs/job_48fa7dafa60e439abae029c8c299d626/research/structure_manifest.json), [fragment manifest](../outputs/execution_jobs/job_a537a0c59036473f97d18085216a72a9/research/fragment_manifest.json) and [H-transfer manifest](../outputs/execution_jobs/job_17eff35720614da595d317121234ebce/research/Htransfer_manifest.json).

The supplied observations, which were not fitted, must be kept distinct:

|Substrate|Benzoate outcome|Separate MeCN CV, V versus Fc/Fc+|
|---|---|---|
|PI1, secondary phenyl ketone|82% isolated|Quasi-reversible E1/2 0.86|
|PI2, methyl ester|70% crude quantitative 1H NMR; 66% isolated|Reversible E1/2 0.90|
|PI3, methyl-side-chain Weinreb amide|44%; yield measurement type not supplied|Largely reversible E1/2 0.87|
|PI4, butyl-side-chain Weinreb amide|No desired product reported|Irreversible Ep/2 0.86|
|PI5, aldehyde|Desired product not detected|Irreversible Ep/2 1.0; extra reverse peak|
|PI6, carboxylic acid|Desired product not detected|Irreversible Ep/2 1.1; extra reverse peak|
|PI7, primary phenyl ketone|12% product and 10% recovered substrate, crude quantitative 1H NMR, different DCM conditions|Reversible E1/2 0.95|

For PI1–6, electrolysis used 0.3 mmol substrate, benzoic acid (3 equiv), collidine (2 equiv), Bu4NPF6 (0.3 mmol), water (50 μL), and MeCN (3 mL), graphite anode/Pt cathode, 15 mA and 13 F mol−1 at room temperature. PI7 used DCM at 0.2 M substrate, 3 equiv acid, 1 equiv collidine, 0.1 M electrolyte, 15 mA and 6 F mol−1; water was unspecified. CV was a separate experiment in MeCN with 2.5 mM substrate, 0.1 M electrolyte and 250 mV s−1 scans, without the electrolysis additive mixture. An irreversible Ep/2 is not a reversible E1/2. Nondetection has no supplied detection limit and is not exact zero. Source: [data/system.json](../data/system.json).

The workflow separated screening, refinement, validation and comparison. RDKit ETKDG/MMFF starting conformers were screened with GFN2-xTB/ALPB(MeCN), with [initial](../outputs/execution_jobs/job_5873ffd52ffe44ca8b77f0081511ad4e/research/xtb_analysis.json) and [expanded](../outputs/execution_jobs/job_64bc3f1aabd24ca6ae650acf40d8e04c/research/xtb_grid_analysis.json) screening retained. Selected geometries and new mechanistic states were refined with ORCA 6.1.1 r2SCAN-3c/SMD(MeCN), normally TightSCF/TightOpt and frequency calculations. WB97X-D4/def2-TZVP/RIJCOSX/def2-J/SMD(MeCN) single points test electronic-model sensitivity on the same native geometries. Neutral alkoxyamines/products are singlets; oxidized alkoxyamines are +1 doublets; TEMPO is a neutral doublet; TEMPO+ and benzoate are +1 and −1 singlets. Combined cation–benzoate calculations are neutral doublets. Additional acid and fragment states are explicitly declared and audited. Independent native jobs ran concurrently within 48 CPU cores and 204800 MiB, with no GPU. Native calculations used allocations appropriate to their stage, including 7-core scans and a 16-core ester convergence refinement; analysis jobs used the explicitly selected `core` runtime. All numerical parsing, comparisons and thermochemistry were managed jobs.

Native thermochemistry is ORCA's qRRHO100 treatment at 298.15 K and 1 atm. Only `gibbs_native_Eh` is used; an earlier additional entropy-floor correction was superseded because it would double-count the native quasi-RRHO correction. Hybrid free energies are Ghybrid = Ehybrid + Gnative − Enative. Minima require converged SCF/optimization, a complete final Hessian with no negative frequency, and audited molecular state and geometry. Saddles require a single appropriate imaginary mode and bidirectional IRC connection; endpoint minima are checked separately. The integrated dataset contains 103 native records, 91 paired hybrid records and 91 validated native minima; transition states and failed minima are excluded from conformer ensembles. [Integrated validation and thermochemistry](../outputs/execution_jobs/job_9cdcdb6703db4e97bb18ef58a26db219/research/integration103_analysis.json).

For every balanced reaction, ΔG°(1 M) = 627.509474 Σνi Gi(Eh) + Δn RT ln(RT C°/P°), with products positive, T=298.15 K, R=0.00198720425864083 kcal mol−1 K−1, and 0.08205736608096 L atm mol−1 K−1 for the concentration conversion. The per-particle standard-state term is 1.894328 kcal mol−1. Unimolecular H transfer and net substitution have Δn=0; cleavage to two separated fragments has Δn=+1; a saddle relative to separated cation plus benzoate has Δn=−1. Each reaction record retains all coefficients, source energies and actual reference structures, so the arithmetic is reproducible rather than inferred from rounded tables.

For example, hybrid PI1 oxidized cleavage uses the source Gibbs terms (Eh): PI1_radical = -423.791229298377 (ν=1), TEMPO_oxoammonium = -483.748457577813 (ν=1), PI1 = -907.551152245590 (ν=-1). Thus 627.509474 × [(1 × -423.791229298377) + (1 × -483.748457577813) + (-1 × -907.551152245590)] + 1.894328 = 9.088956 kcal mol−1. The same signed, stoichiometrically balanced arithmetic is retained for every reaction in the linked integration.

The following compares oxidized cleavage, A+· → Rα· + TEMPO+, and net substitution, A+· + BzO− → Rα–OBz + TEMPO·. Values are ΔG° at 1 M in kcal mol−1, using the lowest sampled valid Gibbs minima of the appropriate state. “Hybrid” denotes the single-point correction described above.

|PI|Cleavage native|Cleavage hybrid|Substitution native|Substitution hybrid|
|---|---|---|---|---|
|PI1|4.73|9.09|-35.52|-40.61|
|PI2|5.25|11.03|-37.58|-41.57|
|PI3|7.36|12.79|-36.14|-40.56|
|PI4|8.36|13.27|-35.62|-40.57|
|PI5|4.55|8.75|-35.20|-40.66|
|PI6|4.80|10.48|-38.01|-41.90|
|PI7|8.38|12.60|-35.77|-41.15|

For the secondary ketone, ester and methyl-Weinreb amide, the oxidized cleavage cost increases in that order in both models. This is compatible with progressively more persistent oxidized Cα–O connectivity and less facile entry into a capture sequence, but is not a computed rate ordering. The aldehyde has no unusually unfavorable cleavage thermodynamics, and neither aldehyde nor acid is excluded by product stability. Their failure therefore requires chemistry beyond a simple unfavorable-substitution explanation. The carbon-radical/TEMPO+ branch is also supported by independent Cα–O scans: at 3.10 Å the hybrid carbon-fragment spin is close to one. The electronic rise from 1.50 to 3.10 Å is tabulated below. These constrained profiles are not barriers.

|PI|Native rise / kcal mol−1|Hybrid rise / kcal mol−1|Hybrid carbon-fragment spin|
|---|---|---|---|
|PI1|15.96|21.96|0.980|
|PI2|15.98|22.75|0.983|
|PI3|16.07|24.33|0.980|
|PI4|17.26|25.65|0.984|
|PI5|11.65|18.31|0.981|
|PI6|15.67|22.07|0.983|
|PI7|18.50|23.88|0.980|

Carbonyl functionality also changes stabilization of charge-separated endpoints. Relaxed carbon-cation calculations must be interpreted by their final geometry, rather than as bare classical carbocations. The ketones show carbonyl-oxygen participation, and Weinreb methoxy oxygen can form an oxonium-like Cα–O contact. The ester, aldehyde and acid controls have weaker corresponding contacts. The structural and electronic comparison below uses A+· → Rα+(relaxed) + TEMPO·:

|PI|Neighboring atom|Cα–O / Å|Hybrid Mayer|Charged-endpoint ΔG native / kcal mol−1|Hybrid / kcal mol−1|
|---|---|---|---|---|---|
|PI1|carbonyl O5|1.650|0.757|18.89|18.74|
|PI2|carbonyl O5|2.050|0.350|26.34|28.82|
|PI3|Weinreb O7|1.570|0.755|10.81|9.44|
|PI4|Weinreb O7|1.567|0.753|11.46|9.46|
|PI5|carbonyl O5|2.004|0.342|31.90|31.55|
|PI6|carbonyl O5|2.120|0.266|28.17|30.36|
|PI7|carbonyl O5|1.569|0.842|25.19|23.53|

These endpoints support differential neighboring-group stabilization, especially for the Weinreb amides. They do not establish that benzoate must react through a free carbocation or that the stabilized internal oxonium necessarily produces the target. The two Weinreb amides have nearly identical relaxed charge-separated endpoint energies, so that descriptor cannot explain their different outcomes by itself. Full atomic populations, graph-change flags and native/hybrid references are retained in the [integrated analysis](../outputs/execution_jobs/job_9cdcdb6703db4e97bb18ef58a26db219/research/integration103_analysis.json) and [conformer/electronic summary](../outputs/execution_jobs/job_9097ef1c096e42f093aa00a2664d02e8/research/model103_summary.json).

A direct benzoate approach was also tested from an open oxidized conformer of each substrate. Leaving Cα–O was constrained from 1.50 to 3.00 Å while attacking Cα–O changed from 3.50 to 1.50 Å at nine paired points. The table reports the highest converged native point relative to separate lowest-electronic-energy cation and benzoate minima, plus the hybrid single point at that same frame. These are **constrained electronic energies, not activation free energies**; only one approach was sampled, and no entropy term is included.

|PI|Validated points|Native highest step|Native E / kcal mol−1|Hybrid E at same step / kcal mol−1|
|---|---|---|---|---|
|PI1|9/9|4|6.40|11.86|
|PI2|9/9|4|4.60|11.48|
|PI3|9/9|5|13.04|20.65|
|PI4|9/9|5|12.29|21.04|
|PI5|9/9|4|7.75|13.38|
|PI6|9/9|4|5.96|13.12|
|PI7|9/9|4|6.57|16.15|

Both Weinreb maxima lie above the ketone/ester maxima in the sampled corridors. The aldehyde and acid maxima are not exceptionally high despite experimental nondetection. The methyl/butyl comparison changes sign between native and hybrid checks and is small compared with their H-transfer barrier difference. It does not establish a butyl-specific steric blockade. The primary ketone penalty is small in the native profile and more pronounced in the hybrid checks. These are electronic/model comparisons, not matched reaction barriers.

A constrained scan alone does not distinguish direct substitution, electron transfer followed by radical capture, or a stepwise route. Optimization and IRC validation were therefore pursued for selected unconstrained saddles.

The PI5 saddle has a cleavage-dominated imaginary mode. Its IRC and independently validated endpoint minima establish cleavage without benzoate bond formation. The cleaved minimum has carbon-radical character and a TEMPO+/benzoate ion pair; hybrid Hirshfeld charges are −0.046 on the carbon fragment, +0.736 on TEMPO and −0.691 on benzoate. The local forward and reverse energies below show that return remains accessible. The PI1 search instead exhausted 100 optimization cycles in a loose cleavage region (leaving/attacking C–O = 2.443/3.161 Å); it did not provide a validated saddle or capture barrier. Its failure does not establish that a capture saddle is absent. The PI5 complex cleavage saddle is higher than its monomer formyl-H-transfer saddle in both models at the stated standard-state references, supporting competing H transfer; different molecularity and benzoate activity prevent interpreting this as an experimental branching ratio.

|PI|G model|Saddle−separated reactants / kcal mol−1|IRC capture-connected|IRC cleavage-connected|
|---|---|---|---|---|
|PI5|native|15.53|False|True|
|PI5|hybrid|26.00|False|True|

|PI|Validated endpoint|Leaving C–O / Å|Attacking C–O / Å|Hybrid carbon spin|Hybrid TEMPO spin|TS−endpoint G native / kcal mol−1|Hybrid / kcal mol−1|
|---|---|---|---|---|---|---|---|
|PI5|reactant_complex|1.478|3.327|0.033|0.896|13.11|22.43|
|PI5|cleaved_complex|2.764|3.372|0.971|0.029|2.78|6.73|

The distinction matters: a saddle reached from an intended capture scan need not be a productive-capture saddle. [Constrained comparisons](../outputs/execution_jobs/job_8b235d2ab71e47a19a81d8b11f92a4be/research/capture_comparison7_final.json); [unconstrained path evidence](../outputs/execution_jobs/job_5e054a9b5386474b89916cd8eb7990fe/research/complex_PI5_connected.json).

The electrochemical comparison is consistent with oxidation of a common alkoxyamine unit whose subsequent chemical persistence varies. The calculated minimum-to-minimum solute ionization free-energy shifts relative to PI1 are:

|PI|Native relative shift / V|Hybrid relative shift / V|
|---|---|---|
|PI1|0.000|0.000|
|PI2|0.138|0.080|
|PI3|0.052|0.009|
|PI4|0.016|-0.005|
|PI5|0.042|0.056|
|PI6|0.146|0.088|
|PI7|0.134|0.148|

These shifts omit the electron/reference-electrode free energy and are not absolute voltages versus Fc. PI1–4 have similar oxidation energetics, consistent with their closely grouped reported oxidation features, even though PI4 is irreversible. The calculated aldehyde/acid shifts do not quantitatively reproduce their irreversible half-peak shifts; irreversible peak positions depend on chemical follow-up and kinetics as well as thermodynamics. The primary ketone's positive shift is directionally consistent with its more positive reversible E1/2. No fit to the supplied potentials was performed, and no extra reverse peak is assigned to a particular intermediate.

The methyl/butyl-Weinreb contrast is structural as well as electronic. The folded oxidized conformers have very similar local Cα–O and N···carbonyl-O distances, while their **sampled conformational preferences** differ. Carbonyl-folded here means N3···O5 <3.0 Å; weights use sampled, deduplicated native minima with unit degeneracy. This is not an exhaustive solution population or a hydrogen-transfer-ready criterion.

|PI|G model|Sampled distinct cation conformers|Folded / %|Lowest open cost / kcal mol−1|
|---|---|---|---|---|
|PI3|native|6|69.0|0.792|
|PI3|hybrid|6|25.5|0.000|
|PI4|native|6|96.3|2.161|
|PI4|hybrid|6|82.9|0.696|

The corresponding lowest native folded Cα–O distances are 1.47607 Å (PI3) and 1.47672 Å (PI4), with N···carbonyl-O distances 2.52332 and 2.52030 Å. Their hybrid Cα–O Mayer orders are 0.8659 and 0.8672.

The folded fractions are method-sensitive, but both models favor folding more strongly for PI4 than PI3. A carbonyl contact alone does not demonstrate a reactive H-transfer geometry; earlier structures labeled `HAT_folded_reactant` relaxed to distant donor hydrogens and their energies were not used as H-transfer preorganization costs. The actual paths below establish the relevant donor/acceptor connection.

For PI3, a methyl C–H transfers to TEMPO nitrogen through a five-atom arrangement including the transferring H and leaves a primary-carbon-centered radical site. The butyl side chain of PI4 supplies a secondary-carbon donor that can reach N through a six-atom arrangement. PI5 instead transfers its aldehydic H through a five-atom arrangement, generating an acyl-radical-like center. Each tested path is charge +1/doublet, has exactly one H-transfer imaginary mode, and has a bidirectional IRC connecting independently validated reactant and H-transferred minima. Electronic populations confirm redistribution toward the donor carbon after transfer.

|PI|G model|Global forward / kcal mol−1|Local forward|Reverse|Product−local reactant|
|---|---|---|---|---|---|
|PI3|native|25.02|22.26|12.40|9.85|
|PI3|hybrid|27.24|25.17|14.11|11.06|
|PI4|native|16.42|15.35|4.67|10.68|
|PI4|hybrid|18.61|18.61|7.62|11.00|
|PI5|native|8.99|7.48|6.79|0.69|
|PI5|hybrid|12.20|10.61|12.96|-2.35|

|PI|Single imaginary mode / cm−1|TS C–H / Å|TS N–H / Å|
|---|---|---|---|
|PI3|-1736.1|1.341|1.316|
|PI4|-1340.3|1.329|1.334|
|PI5|-1278.4|1.327|1.367|

“Global” refers to the lowest sampled oxidized reactant minimum; “local” refers to the IRC-connected reactant conformer. Forward and reverse values are TS minus the corresponding minimum, with no standard-state change. They are calculated activation free energies for these specific paths, not yield predictions. The methyl-to-butyl decrease is robust to the hybrid correction and is much larger than their ionization-energy difference or their local folded bond-length difference. This supports a side-chain-enabled competing pathway as a molecular explanation for PI4's poorer productive capture and reduced oxidized-state persistence. However, the H-transferred product remains able to return, so irreversible CV or complete preparative loss still requires subsequent chemical escape, trapping or other kinetics that are not established here.

|PI|State|Donor-carbon Hirshfeld spin|TEMPO-N Hirshfeld spin|Hybrid ⟨S²⟩|
|---|---|---|---|---|
|PI3|reactant|0.011|0.598|0.7546|
|PI3|TS|0.421|0.337|0.7603|
|PI3|Htransfer|0.710|0.011|0.7539|
|PI4|reactant|0.001|0.595|0.7545|
|PI4|TS|0.376|0.299|0.7584|
|PI4|Htransfer|0.632|0.037|0.7541|
|PI5|reactant|0.015|0.592|0.7549|
|PI5|TS|0.230|0.273|0.7596|
|PI5|Htransfer|0.478|0.025|0.7535|

The aldehyde's particularly accessible formyl-H transfer offers a competing reaction unavailable to the ketone and ester at the same carbonyl site. Its transferred endpoint is near thermoneutral and model-sensitive relative to its connected reactant. This supports facile redistribution of the oxidized species, not a definitive assignment of the extra reverse peak or a proven decomposition product. [Connected H-transfer thermochemistry, populations and original native paths](../outputs/execution_jobs/job_fb135752c47d4366b35c4c41e14af75a/research/HAT_connected_all3.json).

For PI6, the acidic proton introduces additional chemistry. Explicitly balanced endpoint calculations give:

|Balanced reaction|Native ΔG / kcal mol−1|Hybrid ΔG / kcal mol−1|
|---|---|---|
|PI6 + BzO− → PI6-carboxylate− + BzOH|1.22|0.52|
|PI6+· + BzO− → oxidized carboxylate· + BzOH|-15.55|-12.65|
|Oxidized carboxylate· → decarboxylated radical + CO2|-7.66|-12.45|

Here acid deprotonation is proton exchange with benzoate, and the oxidized carboxylate is neutral overall. Oxidation makes the modeled proton exchange much more favorable, and the subsequent decarboxylation endpoint is favorable. These results support an acid-specific diversion that can destroy the required carbonyl backbone. They are conditional thermodynamics, not a pKa measurement, a decarboxylation barrier, a speciation calculation in the real acid/collidine/water mixture, or proof of the observed reverse-peak identity. The matched benzoate scan did not itself show proton transfer along the chosen approach. The [acid-state manifest](../outputs/execution_jobs/job_42b50a3416bd4057bf77d496d5d41eea/research/acid_speciation_manifest.json) and [balanced reaction records](../outputs/execution_jobs/job_9cdcdb6703db4e97bb18ef58a26db219/research/integration103_analysis.json) retain the formulas, charges and source terms.

The primary/secondary-ketone comparison separates persistence from productive conversion. The lowest native folded oxidized Cα–O distance is 1.44513 Å for PI7 versus 1.46615 Å for PI1; hybrid Mayer orders are 0.9109 versus 0.8708. Hybrid oxidized cleavage costs 12.60 versus 9.09 kcal mol−1. The primary center is less sterically substituted, but that alone does not guarantee better electrochemical substitution: the stability of the oxidized bond and the carbon-centered electronic states also changes. The native constrained capture maxima are similar, whereas the hybrid checks penalize the primary approach more strongly; this model sensitivity prevents a claim that one matched capture barrier explains the yield difference. Reversible CV can reflect survival or regeneration over a short scan without efficient formation of the desired benzoate during prolonged electrolysis. Conversely, only 10% recovered primary substrate rules out explaining its entire preparative outcome as simply “unreacted persistent starting material.” Its remaining mass balance and subsequent losses are uncharacterized, and its DCM conditions differ in solvent, concentration, base, charge passed and specified water from the secondary MeCN baseline.

The important unsuccessful or rejected calculations remain part of the evidence. An early PI3 NEB detoured into Cα–O cleavage and failed TS optimization; it was not used as a H-transfer barrier. A PI4 constrained H-transfer guess changed the backbone and was rejected, and its queued dependent TS was cancelled. An early PI4 endpoint had a residual imaginary mode and was excluded; the independently obtained IRC product provided the valid minimum used here. The original PI2 scan timed out during point nine; the first eight converged points were retained. Its first point-nine continuation failed optimization step tolerances and was excluded. A separate VeryTightSCF refinement with an initial analytic Hessian and periodic Hessian updates converged at the same fixed coordinates; only that converged ninth point was merged with the original eight. PI1's unconstrained complex-saddle search failed after 100 cycles and is excluded from all saddle/barrier thermochemistry. Convergence, full atomic populations, state, final geometry/Hessian association and stoichiometric balances were audited before use. Selected examples and original failure logs are indexed in `results.json`; native files remain under their original `outputs/execution_jobs/` paths.

The remaining uncertainties are consequential but do not erase the molecular comparisons. Continuum MeCN omits the electrode, explicit electrolyte and ion pairing, water, benzoic-acid/collidine clusters, transport and electron-transfer kinetics. The conformer search and reaction approaches are finite, hybrid energies use native geometries and Hessians, and intramolecular transfer calculations omit tunneling. Endpoint stability does not prove access, and an accessible initial event does not prove a downstream fate. The results support carbonyl-dependent cleavage/neighboring participation, a pronounced side-chain effect on H transfer, acid/aldehyde-specific competing chemistry, and stronger primary-ketone persistence. They leave the quantitative branching ratios, irreversible chemical sinks, extra reverse peaks and exact yields unresolved.

Reproducibility files are the [machine-readable results](results.json), the [dependency-ordered plan](../research/plan.md), [session progress](../research/session_progress.md), managed analysis programs under `code/`, the linked native inputs/outputs and the full artifact index in `results.json`. No observed yield or potential was used to calibrate a computed energy, population or pathway.
