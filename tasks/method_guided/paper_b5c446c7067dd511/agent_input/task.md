## Scientific question

How can triplet excitation connect to the lowest singlet excited state S1 in the four supplied molecules at the level of molecular electronic evidence, and how does aromatic substitution affect that account?

## Input files

- `data/Ph-mP_identity.json`, `Na-mP_identity.json`, `An-mP_identity.json` and `Py-mP_identity.json` define the complete neutral molecules.
- `data/problem_context.json` gives the molecular boundary and limited measurement context. It supplies no pathway rate or state assignment.

## Scope

Study the four full molecules in the isolated-molecule limit. Compare vertical electronic states at each molecule's own common S0 reference geometry. Keep vertical response separate from relaxed excitation energies and solution or solid-state observations.

Use the lowest singlet and triplet excitations as physical reference states. Identify additional low-energy states relevant to the proposed triplet-to-singlet electronic account yourself, with neighboring-state evidence sufficient to establish their identity and energy placement. Track physical character across geometries or methods rather than assigning correspondence from root number or proximity to a desired energy.

The task concerns electronic support for possible pathways. Numerical RISC or ISC rates, kinetic dominance, explicit SOC, excited-state trajectories, device efficiencies and experimental quantum-yield prediction are outside scope. No complete high-state spectrum, fixed number of response roots or exact state-character percentage is required.

## Required results

1. For each molecule, establish the actual state-energy and spatial-excitation evidence needed to assess its triplet-to-S1 account. Report relevant vertical energies and singlet oscillator strengths with references and use normalized, explicitly defined spatial contributions or an equivalent representation.
2. Develop and substantiate the electronic pathway account for each molecule. Connect state alignment to physical excitation character; energy proximity alone does not establish the account. Identify the states actually used and explain what the evidence establishes without promoting a molecular possibility to a rate or dominant kinetic pathway.
3. Determine how aromatic substitution affects the molecular electronic picture across all four compounds. Support the proposed structural relationship with comparable state and spatial evidence, distinguish a general relationship from an unsupported fine ordering, and avoid counting repeated individual-state labels as a new explanation.

Choose the additional states, electronic representations and investigation sequence needed for these claims. No preselected boundary-state label or author orbital/root index is required.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission

Submit `report/results.json` and `report/report.md` using the existing schema and guide, with traceable native responses, model identities and reproducible analyses. Keep failed, withdrawn and final claims distinct and retain uncertainty honestly.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
