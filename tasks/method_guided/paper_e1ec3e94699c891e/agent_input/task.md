## Scientific question

What molecular account connects the luminescence and light-induced ROS-related behavior of the three supplied dyes? Establish the structural and electronic relationships needed to explain their similarities and differences, and distinguish an energetic propensity from an established photochemical rate or yield.

## Scope and required outcomes

Study YBL-OH, YBL and YOL with the molecular identities and observations in `data/inputs/system.json`. SMILES, molecular formulas and charges are provided in `data/inputs/molecular_identities.json`, with the organic cations and bromide counterion specified separately. State the chemical species and conditions represented. Develop and test models that connect their long-wavelength behavior, aggregation-sensitive emission and excitation energetics relevant to the ROS response.

Determine which molecular differences matter to each comparison and which proposed distinctions are not supported. Use physical state correspondence and spatial electronic evidence, rather than relying on a dye-class label or a single orbital gap. An observed difference in a ROS indicator does not by itself establish a distinct molecular rate constant.

Report electronic-state excitation energies in eV, identifying the states, nuclear geometry and environmental treatment used. A vertical excitation is an electronic-state energy difference at one fixed geometry; at the S0 geometry R0, DeltaE_vert(X) = E_X(R0) - E_S0(R0), where X is the stated excited state. An adiabatic gap uses separately relaxed state geometries and must be labelled accordingly. Define any reported singlet-triplet separation from consistently referenced singlet and triplet energies. Report HOMO-LUMO orbital gaps separately from electronic-state excitation energies and distinguish both from emission energies.

Quantitative ROS yields, intersystem-crossing rates, spin-orbit-coupling calculations, reaction pathways with oxygen, bulk heating and therapeutic performance are outside the required outcomes. The task seeks the finite molecular interpretation supported by the supplied phenomena and your calculations, without requiring a particular computational protocol.

## Submission

Follow `submission_schema.json` and `submission_guide.md`. Submit `report/results.json` and `report/report.md`, with inspectable native calculation and analysis evidence referenced by valid workspace-relative paths. Evidence may remain where it was produced; no particular evidence-directory name is required. Check actual outputs, chemical identities and physical meaning before treating a tool status as a scientific result. State supported conclusions, failed or incomplete calculations and unresolved questions consistently. Do not substitute plans, supplied observations or speculation for calculations actually performed.

## Method-guided research

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
