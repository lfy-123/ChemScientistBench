## Scientific question

Which molecular changes explain the combined acid–base optical and NMR observations of dye 2a, and what evidence distinguishes net changes in proton inventory from internal proton or bonding rearrangements within the same inventory?

## Input files
- `data/parent_identity.json` supplies the neutral C30H20N6O4 molecular graph and atom mapping. Preserve its C30N6O4 heavy-atom skeleton.
- `data/observations.json` supplies aqueous absorption maxima at pH 2 and 14 and the aromatic-proton NMR signals adjacent to phenolic groups under nominal acid/neutral/base conditions, referenced to TMS in the DMSO comparison. These observations are known facts to explain.
- `data/problem_context.json` summarizes the problem, input limitations and available-resource boundary.

- `data/parent_structure.sdf`: a text connection table for the same mapped neutral parent defined in `data/parent_identity.json`. Its coordinates are a 2D depiction, not a 3D calculation geometry.

## Scope
Study reversible molecular acid–base response, allowing chemically admissible proton exchange and internal proton/bond rearrangement. Choose the responsive species and the comparisons needed to test their explanatory power. Map added, removed and relocated protons and state total charge, electron count and spin. Keep water optical response distinct from DMSO NMR and its reference. Synthesis, degradation, redox chemistry and sensor-device performance are outside the question.

Starting from the mapped parent, propose chemically admissible responsive models and select evidence that distinguishes net proton exchange from redistribution within an unchanged inventory. State each model's proton inventory, charge and atom mapping. No named alternative structure or candidate count is prescribed. The supplied condition labels and spectra do not preassign the responsive site or a unique solution population; the parent molecular graph does not supply acid/base endpoint structures.

## Required results

The order of the scientific results below does not prescribe the investigation or calculation sequence.

1. Explain the aqueous absorption change using calculated dominant transition energies, intensities and spatial electronic character. Establish both the acid/base band comparison and its electronic explanation, with energies in eV or wavelengths in nm and a consistent solvent-response convention.
2. Determine the acid-versus-neutral and base-versus-neutral changes separately for all corresponding mapped aromatic protons adjacent to phenolic groups. Report shifts in ppm, the solvent/reference and averaging convention, and assess both trends and quantitative residuals against the supplied observations.
3. Determine whether redistribution within the unchanged neutral inventory can account for the principal switch without net proton exchange. Use actual discriminating computations: a chemically admissible alternative model or equivalent evidence that constrains the same physical explanation. Merely listing charged-model inventories, matching one charged-model band, redrawing resonance, failing to find a candidate or failing to converge does not establish this distinction. Bound the conclusion to the alternatives actually constrained, without claiming exclusion of every neutral microspecies.
4. Give separate acid- and base-responsive species assignments supported jointly by the actual optical and local NMR evidence. Establish which functionality and proton/charge changes are identified and which site/population details remain unresolved. Retain quantitative mismatches and explain what can and cannot be inferred jointly across water optics and DMSO NMR; the two contexts need not share a dominant microspecies.

Different proton counts require a balanced proton reference for any population thermodynamics. A single matching peak cannot establish a unique protonation site. Evidence must support the claimed degree of identification, without a fixed candidate count, conformer count or control matrix.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` using `submission_schema.json` and `submission_guide.md`. Link actual model identities, native calculations and reproducible analyses to the final answers, retaining distinct physical states, solvents and reference conventions. Use the supplied public inputs and tools/resources exposed by the runner; report partial or failed work honestly.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
