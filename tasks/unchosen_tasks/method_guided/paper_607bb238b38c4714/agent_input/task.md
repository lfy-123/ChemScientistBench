## Scientific objective

For the specified neutral Pt(II) monomers in dichloromethane, develop and test a molecular electronic explanation of the lowest-energy absorption and phosphorescence across the Cl, Br and I series. Determine which features of the electronic excitations persist and which change upon halide substitution. Support the proposed assignments and the cross-series explanation with calculations on the specified molecular systems.

## Public inputs and scientific boundaries

Use `data/inputs/system.json` for molecular identities and solution conditions, and `data/inputs/molecular_identity.json` for atom-mapped ligand connectivity, stereochemistry and metal coordination. The experimental CIF files and their identity index are in `data/inputs/crystal_structures/`. The same ligand stereochemistry and coordination graph apply to all three halides. The isocyanide is carbon-bound and trans to the coordinated nitrogen; the pendant fluoropyridine nitrogen is unbound.

The I crystal contains one independent monomer and the Br crystal two independent monomers in its asymmetric unit. Select individual molecular components for this solution study, retaining the defined identity and stereochemistry. No Cl crystal is supplied; its specified molecular identity differs only at the halide site. Experimental coordinates are structural inputs, not optimized computational geometries or evidence of a particular excited-state assignment.

Study individual complexes in dichloromethane at room temperature. The target is the electronic origin of absorption and phosphorescence and its halide dependence. Aggregate formation, heated solids, synthesis, chemical interconversion and photophysical rate constants are outside scope. No exact experimental peak-position reproduction is required.

## Required investigation

Propose testable explanations for the electronic origins of the two signals. Select and execute computational investigations that distinguish them, using comparable molecular and electronic-state definitions across the series. Establish the supported assignments and relationships, and explain limitations or unresolved parts. Methods, tools, numerical parameters and the choice of adequate electronic descriptors are yours to decide.

## Deliverables and stopping conditions

Follow `submission_schema.json` and `submission_guide.md`. Submit `report/results.json` and `report/report.md`, linking scientific conclusions to actual inputs, outputs, logs and executed analysis through safe workspace-relative paths. Evidence may remain where it was produced; no particular evidence-directory name is required. Preserve failed attempts and state unresolved questions honestly.

Complete the report when the evidence supports the conclusions you claim and their scope and uncertainties are clear, or report the work as scientifically incomplete. No fixed number of jobs or investigations is required. Follow the time and response budgets provided by the framework. Plans, supplied observations and unexecuted calculations do not substitute for results.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
