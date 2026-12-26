## Scientific question

Which intramolecular thermal rearrangement is kinetically favored for the supplied cyclopropane-bridged polyene within a finite local investigation, and what molecular mechanism explains that preference?

## Input files

- `data/systems.json` defines the complete atom-mapped C11H14 structure and starting stereochemistry of 3a.
- `data/observations.json` supplies the available context; no measured rate or product distribution is provided.
- `data/source_facts.json` defines the molecular and thermochemical boundaries.

## Scope

Study rearrangements involving the two conjugated side arms and their cyclopropane linkage in the complete neutral-singlet molecule. Propose competing bond-reorganization and conformational hypotheses, construct the corresponding products and choose the investigation sequence yourself. Keep the starting stereochemistry and complete atom inventory. Additional bridged scaffolds, external reagents, decomposition networks and trajectories are outside scope.

The scientific target is a finite, evidence-supported local mechanism selection, not merely the existence of one possible rearrangement. Establish comparable forward activation demands for the relevant competing product-forming mechanisms and explain their electronic and structural basis. No preset reaction-class or conformation list is supplied. An exhaustive reaction or conformational network, complete reverse paths, measured product ratios and global fastest-route proof are not required.

Keep electronic and Gibbs quantities distinct. Use one declared temperature, molecular standard state and thermal treatment. Reference competing forward barriers to the same lowest reactant conformer established in this finite investigation, including conformational preparation where relevant. Do not confuse a height above a separately optimized product with a reverse barrier along an established connection.

## Required results

1. Establish the candidate reactant arrangements, competing bond changes and actual connected products needed to decide the local rearrangement preference. Preserve atom mapping and product stereochemistry and support the relevant stationary structures and connections.
2. Determine which product-forming mechanism has the lower forward activation demand on a consistent reference and explain what this establishes within the investigated domain. Substantiate the competing mechanism as well as the selected one; a single pathway, endpoint stability or a reaction name cannot establish preference.
3. Determine the mechanistic and electronic character of the selected and relevant competing rearrangements from suitable path and state evidence. Distinguish concerted versus stepwise descriptions and predominantly closed-shell versus open-shell character using actual evidence rather than the supplied spin label.
4. Explain how the bridge-connected molecular organization bears on the supported bond reorganization, using quantitative structural and electronic evidence. A local geometrical account does not require an isolated strain-energy decomposition, another scaffold or an additional complete family of transition states.

Choose methods and evidence appropriate to these claims. Candidate names, atom numbers from a publication, exact barrier values, particular software and a fixed search grid are not prescribed.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission

Submit `report/results.json` and `report/report.md` following the existing schema and guide. Link native paths, mapped structures, electronic diagnostics and reproducible analyses. Keep failed and withdrawn exploratory claims distinct from the final supported answer.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
