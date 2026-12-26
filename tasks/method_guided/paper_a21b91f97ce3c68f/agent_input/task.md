## Scientific question

What electronic factors explain the conformational dependence of tin–carbon scalar coupling across the three supplied heterocycles, and how far does a common explanation apply across the oxygen and sulfur scaffolds?

## Input files
`data/problem_context.json` links `pair_6_identity.json`, `pair_7_identity.json` and `pair_13_identity.json`. They define complete neutral SnBu3 derivatives 6 (C17H36OSn), 7 (C16H34O2Sn) and 13 (C16H34S2Sn), retaining all three n-butyl chains. Sn is atom 5, the directly bonded ring carbon is 14 and the directly bonded butyl carbons are 4, 6 and 10. These are constitutional identities, not optimized conformers or coupling results.

## Scope
Study physically justified axial/equatorial forms of each complete molecule using consistent 119Sn/13C isotopes, sign convention and environment. Distinguish total J in Hz from Fermi-contact and other response contributions, reduced K and empirical scaling. State the relativistic treatment actually used for the coupling calculation (for example nonrelativistic, scalar-relativistic ZORA/X2C, an effective-core-potential treatment or explicit spin-orbit treatment), identifying it from program settings and output rather than the basis-set name. Explain its implications and limitations for interpreting J. Quantify a treatment-dependent change only if supported by comparable calculations; otherwise state that the relativistic contribution has not been isolated. Choose electronic analyses independently. Every electronic interpretation must identify the actual atoms, bonds and molecular regions it concerns, distinguishing the ring Sn–C bond from the three butyl Sn–C bonds. No particular electronic-analysis implementation, prescribed descriptor, empirical scaling factor, extra relativistic Hamiltonian or additional scaffold is mandatory. Conformer-specific responses do not establish a population average without population evidence.

## Required results
1. Compare the six conformers' ring total J values and all three directly bonded butyl-carbon total J values. Give each butyl arithmetic mean, consistent signed/magnitude contrasts and their resolution.
2. Determine which response contributions account for the conformational changes, retaining the difference between total J and dominant components. Connect the response interpretation to correctly mapped electronic interactions.
3. Use the matched total coupling responses and atom-resolved electronic evidence to propose and test explanations of the axial/equatorial trends across all three scaffolds. Establish the explanatory reach of the proposed relationships and any scaffold-dependent differences, linking the account to the actual mapped ring Sn–C bond and relevant molecular fragments. A ranking or descriptor correlation alone does not establish a common cause.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` with actual native calculations and reproducible analyses as specified in the schema and guide. Use public inputs, available tools and general documentation. Private evaluator files and prior verification archives are not public resources.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
