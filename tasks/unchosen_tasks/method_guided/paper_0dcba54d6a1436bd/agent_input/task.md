## Scientific question
How do NPCZCS, AQCZCS and PQCZCS differ in their low-energy vertical singlet excitations in dichloromethane, and how does the appended acceptor influence their electronic excitation character and absorption intensity distribution?

## Input files
`data/systems.json` defines the complete neutral Z molecular identities, formulas and singlet ground states. Retain all named alkyl substituents. No excitation energy, preferred ordering or state assignment is supplied for autonomous investigation.

## Scope
Compare molecular absorption from physically justified relaxed ground-state geometries with a declared dichloromethane representation. Define S1 as the actual lowest singlet excited state and distinguish its vertical excitation energy from an orbital gap, a higher bright transition or an emission energy. A state index alone does not establish correspondence across models. Choose methods and explanatory tests independently. Restrict conclusions to these three molecules and solution absorption; aggregate, solid-state, emission-rate and device behavior are outside the question.

## Required results
1. Report the S0→S1 vertical excitation energy in eV for each molecule and compare the three values under compatible definitions.
2. Establish for each molecule how the low-energy excitation relates to the stronger absorption transitions, using computed transition energies and intensities.
3. Determine the spatial character of the relevant low-energy singlet excitations, with state-resolved evidence and explicit treatment of any close-state mixing or reordering.
4. Explain how the acceptor-specific electronic structure connects the excitation character to the distinction between absorption onset and the dominant band. State the physical scope supported by that explanation.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` using `submission_schema.json` and `submission_guide.md`. Link the native inputs, outputs and analysis that support each final result. State identities, physical definitions, units, uncertainty and the limits of the modeled system. Use only the supplied public inputs and available tools; general scientific/software documentation is allowed. Private evaluation files and prior verification archives are not public resources.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
