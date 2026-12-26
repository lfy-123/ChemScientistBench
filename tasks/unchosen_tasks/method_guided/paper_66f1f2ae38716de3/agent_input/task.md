## Scientific question
Which of the two candidate Zn-binding arrangements is supported by the molecular electronic evidence in relation to the observed absorption change, and what can the computed structures and electronic properties explain about the accompanying fluorescence changes?

## Input files
`data/system.json` defines complete benzothiazole–imidazole phenol probe FBTZ-IMZ, its 1:1 Zn composition boundary and the two competing N/O arrangements. In ethanol, Zn addition changes absorption from356 to377 nm and decreases the486 nm emission while increasing the434 nm emission; these are supplied observations.

## Scope
Study the free probe and Zn arrangements involving phenolic O with either benzothiazole N or the available imidazole N. Determine and justify protonation and auxiliary coordination, keeping the two bound models chemically comparable. Compare their electronic/optical properties relative to the free probe. A matched-composition total-energy comparison may be used as a diagnostic, but no energy ranking or agreement between energy and optical criteria is required. State charge, spin, ancillary ligands, medium, basis/response definitions and what each criterion measures. No binding arrangement is supplied as the unique experimental species.

Ground-state electronic descriptors may support a conditional absorption tendency; they are not actual absorption or emission transition energies. Static chelation and proton-donor changes may support proposed fluorescence interpretations but do not demonstrate dynamic rigidification or rates. Full solution speciation, Gibbs-energy populations, transition states, excited-state surfaces, quantitative spectra/rates/yields and complete conformer ensembles are outside scope.

## Required results
1. Establish both candidate coordination structures and oxygen protonation. Use both candidates and the free-probe comparison to infer which donor-site arrangement is supported by the absorption change, and state what this evidence can and cannot identify.
2. Establish separately the free-to-benzothiazole-site and free-to-imidazole-site electronic changes using matched definitions. Explain their conditional relationship to the observed absorption red shift.
3. Assess the proposed origin of declining486 nm fluorescence from the actual free-probe proton-transfer motif and its change on chelation.
4. Assess the proposed origin of growing434 nm fluorescence from actual chelate structure and electronic evidence. Distinguish added structural constraints from measured or calculated dynamic rigidity, and identify the evidence still needed for stronger assignments.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` under the schema and guide with actual native calculations and reproducible analysis. Use public inputs, available tools and general documentation. Private evaluator material and prior verification archives are not public inputs.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
