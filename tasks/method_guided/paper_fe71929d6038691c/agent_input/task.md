## Scientific objective

For the specified intact ruthenium dimer anion at approximately 298 K, determine whether its accessible ligand-handedness arrangements are thermodynamically equivalent or preferentially populated, and explain any preference at the molecular level. Develop and test the relevant stereochemical candidates within the given composition and coordination framework. Relate the supported molecular conclusions to the supplied salt structure while distinguishing intramolecular relative handedness, the enantiomeric composition of the sample, and the surrounding salt environment.

## Public inputs and scientific boundaries

Use `data/inputs/system.json` for the BIPHEP ligand, intact triply chlorido-bridged Ru2Cl5 coordination core, total charge -1, diethylammonium salt context and comparison temperature. The target is [{RuCl(BIPHEP)}2(mu-Cl)3]-, with two unsubstituted BIPHEP ligands. Preserve its composition and coordination framework when constructing relative axial-handedness and conformational alternatives.

The target salt's experimental crystal structure is `data/inputs/crystal_structures/structure_03.cif`; its index describes the anion, counterion and solvent components. Preserve the crystal symmetry operations when recovering complete molecular components from the asymmetric unit. This is an observed experimental geometry, not a supplied thermodynamic ranking. R/S descriptors here refer to the axial handedness of the two BIPHEP biphenyl backbones. The CIF encodes an observed arrangement, while the stability comparison is not restricted to that arrangement. Other relevant stereochemical arrangements and their stability remain to be investigated.

Compare the molecular anion at approximately 298 K with explicit environment and thermodynamic conventions. Interpret its relation to the observed salt structure while distinguishing intramolecular relative configuration from the overall sample's enantiomeric composition. Quantitative crystal packing, absolute solution populations, ligand exchange, interconversion rates and catalytic performance are outside scope. No exhaustive conformational search or additional counterion quantum calculation is required.

## Required investigation

Propose explanations, construct appropriate candidates and execute informative tests of their relative stability, equilibrium implications and molecular interactions. Check that compared states represent the intended chemical and stereochemical identities. Support the molecular explanation with evidence appropriate to its strength, and distinguish an interpretation supported by structure and thermodynamics from a separately quantified interaction energy. You choose methods, tools and parameters; no particular contact-analysis descriptor is prescribed.

## Deliverables and stopping conditions

Follow `submission_schema.json` and `submission_guide.md`. Submit `report/results.json` and `report/report.md`, linking scientific conclusions to actual inputs, outputs, logs and executed analysis through safe workspace-relative paths. Evidence may remain where it was produced; no particular evidence-directory name is required. Preserve failed attempts and state unresolved questions honestly.

Complete the report when the evidence supports the conclusions you claim and their scope and uncertainties are clear, or report the work as scientifically incomplete. No fixed number of jobs or investigations is required. Follow the time and response budgets provided by the framework. Plans, supplied observations and unexecuted calculations do not substitute for results.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
