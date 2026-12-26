## Scientific question
Can the molecular structural trend caused by bridge methylation in diphosphine dioxides A–C jointly explain donor preorganization and vibrational response, and what do agreement and disagreement with crystalline C establish?

## Input files
- `data/system.json`: complete chemical identities, supplied observations, conditions and the scientific question.
- `data/infrared_C.png`: the supplied unassigned experimental infrared spectrum of C; interpret it with the peak list, measurement conditions and observational uncertainties in `data/system.json`.
- `data/structure_01.cif`, `data/structure_02.cif`, `data/structure_03.cif`: experimental crystal structures. Select relevant identities and components using `data/crystal_structures_index.json`; read `data/crystal_structures_README.md` for coordinate, disorder and model-conversion guidance. These are measured structures, not computed answers.

## Scope
Compare the three neutral free diphosphine dioxide ligands A, B and C defined in data/system.json, preserving zero, one and two methyl substituents on the specified bridge carbon. Either enantiomer of B is admissible for these achiral comparisons. Address molecular conformation, donor arrangement, vibrational response and geometric suitability for two-oxygen chelation, together with the supplied crystal and infrared observations for C. Use the identity index to select the free-ligand C crystal from the supplied CIF files. The experimental infrared trace is data/infrared_C.png, to be interpreted alongside the selected peak list and its stated uncertainties. Actinide-complex calculations, binding thermodynamics, kinetics and extraction selectivity are outside the question.

## Required results
Explain how successive bridge methyl substitution changes the ligands' molecular organization, vibrational behavior and geometric suitability for chelation. Establish the comparative account across A-C and its agreement or disagreement with the supplied crystal and infrared observations for C, with the physical meaning and limits of the molecular-to-solid comparison made explicit.

Connect actual donor geometry with mode character and intensities across A–C, and compare the resulting C spectrum with the experimental trace and selected peak list. A normal-mode count or selected-peak count is not a count of resolved absorption bands. Identify which residuals concern mode assignment, frequency convention or molecular-versus-solid modeling; do not force one-to-one peak matching. Chelation conclusions concern geometric preorganization. A single computed conformer does not exclude other conformers, and a plausible packing explanation is not a calculated packing cause. No competing-conformer survey or metal-binding calculation is required.

Formulate the research approach yourself and select the hypotheses, models, calculations and analyses needed to answer the question within this scope. Support the final scientific account with actual computational evidence, consistent physical definitions and comparison conditions, and explicit assumptions and limitations.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` following `submission_schema.json` and `submission_guide.md`. Retain native computational evidence at its original workspace paths, including `outputs/execution_jobs/` where produced, and link it directly. Additional analysis may be stored under `code/`, `research/` or `outputs/`.
