## Scientific question

What molecular explanation connects the specified backbone substitution to the changes in donor electronic behavior and aggregation tendency? Develop and test representations that establish which effects belong to the constituent units and which arise when those units are incorporated into the PM6-derived backbone.

## Scope and required outcomes

Use the complete residue identities and connection sites in `data/inputs/system.json`. Use matched finite chain segments BDT-F–BDD–BDT-F–BDD and BDT-F–BDD–BDT-F–3T-CN, with the connection sites defined in the input. Replace the long alkyl substituents consistently by methyl groups and cap the two free backbone ends with hydrogen without changing the conjugated skeleton. Compare the substituted terminal junction (third BDT-F to the fourth unit), not unrelated internal links. No optimized structure or preferred conformation is supplied. Determine the relevant electronic and structural relationships and test whether conclusions drawn from isolated building blocks remain applicable in the incorporated backbone.

Explain the consequences for donor energetics and the molecular contribution to aggregation in one account. Distinguish actual calculated relationships from proposed bulk implications, and identify any effects your model cannot separate. A property of one isolated unit alone is not a result for the polymer backbone.

The composition labels define the material family. Simulating every composition, bulk aggregation free energies, random-sequence ensembles, polymer entropy, morphology, an optimum composition and device efficiency or voltage is outside scope. The finite sequences and terminal-junction comparison define the computational objects; implementations may differ but must preserve their constitution, length, caps and side-chain convention. Computational methods remain your choice.

## Submission

Follow `submission_schema.json` and `submission_guide.md`. Submit `report/results.json` and `report/report.md`, with inspectable native calculation and analysis evidence referenced by valid workspace-relative paths. Evidence may remain where it was produced; no particular evidence-directory name is required. Check actual outputs, chemical identities and physical meaning before treating a tool status as a scientific result. State supported conclusions, failed or incomplete calculations and unresolved questions consistently. Do not substitute plans, supplied observations or speculation for calculations actually performed.

## Method-guided research

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
