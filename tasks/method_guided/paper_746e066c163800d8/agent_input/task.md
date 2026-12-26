## Scientific question

What structure–response relationship can be established for the four supplied helicenes from their static nonlinear optical response and tensor character? Establish the physical basis and limits of that relationship within these four members; prediction of new derivatives is outside scope.

## Input files
- `data/systems.json` defines the four complete mapped molecular graphs, formulas, neutral charge and singlet state. No optimized geometry or response ordering is supplied.
- `data/problem_facts.json` defines the isotropically averaged HRS observable, optional depolarization ratio and static limit.

## Scope
Use complete gas-phase neutral singlets at zero optical frequency. The formulas of 1, 3, 5 and 7 are C30H18, C36H20, C48H24 and C52H24. The observable is beta_HRS=sqrt(<beta_ZZZ²>+<beta_XZZ²>) with an isotropic orientational average and explicit laboratory-axis convention, reported in 10^-30 esu. State the tensor derivative convention and unit conversion; beta_total or a Cartesian component is a different observable. Choose valid geometries, response methods and analyses. New derivatives, finite-frequency response, bulk performance, a prescribed torsion-intervention grid and unique structural causality are outside scope.

## Required results

The order of the scientific results below does not prescribe the investigation or calculation sequence.
1. Establish comparable static responses for all four molecules and formulate a structure–response relationship from the complete series. Quantify the differences needed to support that relationship and assess which comparisons the actual evidence resolves. Select and justify the informative structural descriptions and comparisons yourself; do not infer behavior outside the supplied four-member family.
2. Determine and compare the physical tensor character of the four responses using tensor, polarization or equivalent evidence; define the representation and invariants used. For this tensor-character comparison, compare the norms of the irreducible J=1 and J=3 components, with rho = ||beta(J=3)|| / ||beta(J=1)||. Distinguish tensor-amplitude dominance from the differently weighted contributions to the orientationally averaged HRS intensity. Equivalent tensor or polarization analyses are acceptable when they establish this same physical comparison. Treat a balance unresolved under demonstrated sensitivity as unresolved, rather than changing the classification convention.
3. Connect molecular structure and response physics into a supported explanation. Report how the geometrical/numerical variations you assessed affect the response comparisons and the strength of the structural explanation. Use that evidence to identify which fine-ordering or attribution claims remain supported or unresolved, distinguishing an association from a uniquely isolated cause. These sensitivity comparisons do not establish a calibrated error bound or confidence interval.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` using `submission_schema.json` and `submission_guide.md`. Link numerical findings to actual native inputs/outputs and reproducible analysis, with identities, states, environments, physical definitions, units and relevant uncertainty. Evidence must establish the stated conclusions; missing work or failed convergence is not evidence of non-identifiability. Choose methods and evidence appropriate to your claims.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
