## Scientific question

What molecular chemical and electronic changes account for probe P's distinct responses to bisulfite, hydrogen peroxide and increasing viscosity? Determine how far a common molecular explanation applies across the three responses.

## Input files

- `data/system.json`: The starting probe graph, formal charge and bromide counterion, chemical stimuli, solution conditions and the given green/orange/red fluorescence observations.
- `data/molecules.json`: the same starting probe as charge-balanced mapped SMILES, including its bromide counterion and E linker. The atom-map correspondence preserves the A1–A14 labels in system.json.

## Scope

Investigate the same probe separately with bisulfite, with hydrogen peroxide, and with increasing viscosity in the stated solution conditions. Preserve the starting connectivity and linker stereochemistry. Identify the responsive molecular species and justify their chemical states and any solvent or counterion approximation. Do not combine the two analytes into an additional reaction problem.

The question is the molecular chemical and electronic explanation of the supplied observations and the relative absorption properties of the responsive species. Distinguish absorption-band positions, individual excitations and fluorescence emission. A supported endpoint or static photophysical interpretation does not establish a reaction rate or viscosity-dependent dynamics. Quantitative fluorescence yields, electron-transfer rates, kinetic pathways, a viscosity law and biological injury or therapeutic effects are outside the required outcomes.

## Required results

Identify and justify the molecular accounts of the two chemical responses and the viscosity response, explaining why they produce distinguishable optical behavior. Establish the chemical and electronic relationships among the intact probe and the responsive species, including the relative main absorption bands, and the strength and limits of the resulting chemical and photophysical interpretation. Use 400–750 nm as the specified visible-band comparison window. Define the main band consistently from calculated excitation energies and strengths (for example, the maximum of an identically broadened absorption envelope), with adequate state coverage through the short-wavelength boundary. Retain lower-energy weak states and important transitions outside the visible window; S1 is not automatically the main absorption band. Compare the spatial electronic character of the relevant lowest and visible-band states in the parent and each responsive species, and use this comparison to establish the scope of your proposed molecular explanation across states and species. Resolve the response connectivity and charge states yourself. For the viscosity response, investigate how conformational freedom and conjugation in the intact probe relate to its electronic response, using actual structural and electronic evidence and distinguishing a static molecular account from viscosity-dependent kinetics. Transition-state searches, vibrational frequency calculations, excited-state torsional surfaces and trajectories are not required.

Formulate the research approach yourself and select the hypotheses, models, calculations and analyses needed to answer the question within this scope. Support the final scientific account with actual computational evidence, consistent physical definitions and comparison conditions, and explicit assumptions and limitations.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission

Follow `submission_schema.json` and `submission_guide.md`. Submit `report/results.json`, `report/report.md` and their referenced native calculation and analysis artifacts.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
