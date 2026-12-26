## Scientific question

What structural and electronic features account for the short Ir–Ir contact in the supplied dimer, and how do the metal–ligand environment and relative arrangement of its coordination units constrain that account?

## Input files

- `data/Hap_core_identity.json` defines the complete neutral Ir2(Hap)4 composition, C24H20Ir2N4O4, with 54 atoms. It does not assign the metal–metal bond order or an equilibrium geometry.
- `data/Egan_identity.json` and `data/dimer_identity.json` define the experimental system for interpreting the molecular-model boundary.
- `data/problem_context.json` supplies the experimental Ir–Ir distance and diamagnetism observations.

## Scope

Study the complete neutral singlet Hap model in the gas phase. Construct and characterize a physically supported stable molecular structure and establish the electronic explanation from actual calculations. The supplied singlet model does not establish an ordering over all spin states.

The experimental Egan dimer has an Ir–Ir distance of 2.5584(4) angstrom and is reported diamagnetic. These are observations to interpret. Hap omits Egan's straps and substituents. Full-Egan calculations, other spin states, explicit SOC, new ligands, optical spectra, a complete orientational surface and a unique experimental bond-order determination are outside scope. State electronic and thermal quantities separately; use 298.15 K and a declared molecular standard state if reporting thermochemical quantities.

## Required results

1. Establish a supported stable molecular structure of the complete Hap model, report its Ir–Ir distance and describe the associated metal–ligand environment. Provide evidence for the stationary and electronic character actually claimed, without claiming a global minimum from a finite search.
2. Develop and test a net metal–metal bonding account that includes the relevant occupied and unoccupied contributions and the participation of both metals and ligands. Explain which interactions support or oppose net bonding. A short distance, one bonding-looking orbital, a formal oxidation label or a scalar bond index alone is insufficient.
3. Propose a finite structural test of how relative coordination-unit orientation affects the bonding account. Establish comparable geometry, energy and spatial-electronic evidence for the arrangements used, and characterize their actual stationary or constrained character. Use this evidence to test the proposed explanation; do not infer a cause from a single distance or interpret a constrained saddle as a stable conformer.
4. Relate the calculated bonding account to the experimental short-contact observation. Identify which qualitative inference the model supports and how the actual model and bonding representation limit stronger conclusions. Generic caution without a calculated molecular account does not answer the question.

Choose the structures, electronic representations and any finite tests needed to distinguish your proposed account. No specified symmetry pair, author relative energy, orbital-index list, perturbation grid or particular population analysis is required. The structural test is finite, not a complete orientation surface, and does not require a uniquely isolated energy decomposition.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission

Submit `report/results.json` and `report/report.md` under the existing schema and guide, with native structures, calculation outputs and reproducible electronic analyses. State model identity, references and limitations consistently in both reports.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
