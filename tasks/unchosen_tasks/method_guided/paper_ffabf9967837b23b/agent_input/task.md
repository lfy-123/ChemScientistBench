## Scientific question
How do bridge identity and pyrrole α-bromination affect the low-energy optical excitations of dyes D1–D4, and what molecular electronic explanation accounts for the associated differences in absorption and fluorescence?

## Input files
- `data/system.json` defines the four complete dye identities and the supplied optical context and qualitative Stokes-shift observation. Preserve the estrone stereochemistry, BODIPY connectivity, bridge identity and α-bromination positions when constructing models.

## Scope
Compare the four isolated molecular dyes D1–D4 defined in `data/system.json`, using declared comparable electronic states and molecular representations. The input identifies the measurement environments and supplies a qualitative Stokes-shift observation to interpret. Absorption ordering and the molecular electronic explanation remain to be determined.

The scope is the relative low-energy absorption/excitation behavior across the four dyes, the electronic character of the relevant excitations, and a qualified interpretation of the associated optical shifts. Quantitative emission energies or rates, intersystem crossing, ROS, ultrasound activation, biological efficacy and device modeling are outside the required outcomes; no separate emission-surface calculation is required. Distinguish calculated molecular excitation energies from solution absorption and emission observations.

## Required results
Determine and explain the relative low-energy optical behavior across D1-D4, resolving the bridge and bromination effects and their combined ordering. Establish the character of the relevant excitations and a supported molecular interpretation of the associated absorption, fluorescence and absorption-emission separation, using the supplied Stokes-shift observation as experimental context and keeping calculated observables distinct from inferred emission behavior.

Formulate the research approach yourself and select the hypotheses, models, calculations and analyses needed to answer the question within this scope. Support the final scientific account with actual computational evidence, consistent physical definitions and comparison conditions, and explicit assumptions and limitations.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Follow `submission_schema.json` and `submission_guide.md`. Submit `report/results.json`, `report/report.md` and their referenced native calculation and analysis artifacts.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
