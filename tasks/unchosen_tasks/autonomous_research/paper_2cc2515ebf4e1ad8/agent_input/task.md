## Scientific question
How do the specified structural changes across coumarin-fused BODIPY dyes A, B and C alter their electronic structure and lowest singlet optical response, and what molecular explanation connects the shared fused framework and peripheral substitutions to their visible-to-near-infrared spectral variation?

## Input files
- `data/system.json`: complete chemical identities, supplied observations, conditions and the scientific question.
- `data/structure_01.cif`, `data/structure_02.cif`: experimental crystal structures. Select relevant identities and components using `data/crystal_structures_index.json`; read `data/crystal_structures_README.md` for coordinate, disorder and model-conversion guidance. These are measured structures, not computed answers.

## Scope
Investigate the intact neutral coumarin-fused BODIPY dyes A, B and C defined by the complete molecular graphs in data/system.json. Preserve the fusion connectivity, substitution positions, BF2 coordination and specified alkene configuration. Address the electronic effects of both A-to-B and B-to-C modifications, the role of their shared fused framework, and the character, allowedness and relative energy of the lowest singlet optical response. Interpret any experimental crystal structures against the graph-defined identities; an additional compound in a crystal file does not become an additional target. Toluene absorption and fluorescence provide the solution context, whereas computed electronic energy separations and vertical excitations are distinct physical quantities. Choose and justify the molecular models, methods and analyses. Quantitative relaxed emission spectra, decay kinetics, synthesis, biological imaging, crystal packing and photobleaching are outside scope.

## Required results
Develop a coherent account of how the shared fused framework and the two successive structural modifications determine the electronic and lowest-singlet optical behavior of A, B and C. Resolve the substitution-dependent energy relationships, the chemical roles of the molecular regions and the contribution of the connected framework to the optical response, including its excitation character and allowedness.

Formulate the research approach yourself and select the hypotheses, models, calculations and analyses needed to answer the question within this scope. Support the final scientific account with actual computational evidence, consistent physical definitions and comparison conditions, and explicit assumptions and limitations.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` following `submission_schema.json` and `submission_guide.md`. Retain native computational evidence at its original workspace paths, including `outputs/execution_jobs/` where produced, and link it directly. Additional analysis may be stored under `code/`, `research/` or `outputs/`.
