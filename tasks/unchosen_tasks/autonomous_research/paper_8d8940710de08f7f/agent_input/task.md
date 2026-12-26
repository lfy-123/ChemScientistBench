## Scientific question

What conformational preference and restriction are supported for SNaft and SAntr in vacuum and methanol, and what role do their intramolecular interactions play?

## Input files
- `data/systems.json` gives the complete mapped graphs of SNaft (C16H14N2O2S) and SAntr (C20H16N2O2S), each neutral and singlet.
- `data/problem_facts.json` specifies the physical meaning of energies, populations, constrained configurations and interaction evidence. No experimental conformer populations or optimized conformers are supplied.

## Scope
Keep the complete neutral-singlet SNaft (C16H14N2O2S) and SAntr (C20H16N2O2S) identities and the two media. Choose conformational families, torsional paths and electronic evidence. Define mapped descriptors and energy references separately for each molecule and medium. Electronic and Gibbs energies are distinct; specify temperature, standard state and thermal treatment for free energies. Distinguish local-contact effects, total conformational stability, finite accessibility and kinetics. No fixed conformer count, scan mesh, complete equilibrium population, global-minimum proof, converged transition state, rate, new solvent or biological inference is required.

## Required results

The order of the scientific results below does not prescribe the investigation or calculation sequence.

1. Determine the conformational preference and family energy differences for SNaft and SAntr separately in both media. Quantify and interpret the signed medium-induced change in each within-molecule gap using consistent observables and geometry conventions. Retain unresolved fine splittings separately from family separations.
2. Determine finite torsional accessibility for each molecule using quantitative energies along mapped configurations or connected paths. Here “locking” means the extent to which the calculated contacts restrict access in the investigated energetic/coordinate domain, not freezing on an experimentally determined timescale. State the sampled medium/domain, constraints and release status. A scan maximum is not automatically a verified kinetic barrier; independent relaxed paths in both media, transition states and rates are not required. Bound any transfer to another medium by the available evidence.
3. For each molecule, connect actual structural and electronic/interaction evidence to the preference and accessibility findings. Determine what degree of conformational restriction the local contacts support in the investigated domain, distinguishing a local interaction estimate from a total conformational energy difference and a kinetic barrier. The extent of restriction is a result to establish, not a supplied conclusion.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` using `submission_schema.json` and `submission_guide.md`. Link numerical findings to actual native inputs/outputs and reproducible analysis, with identities, states, environments, physical definitions, units and relevant uncertainty. Evidence must establish the stated conclusions; missing work or failed convergence is not evidence of non-identifiability. Choose methods and evidence appropriate to your claims.
