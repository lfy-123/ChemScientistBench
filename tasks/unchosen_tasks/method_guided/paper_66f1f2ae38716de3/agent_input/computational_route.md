# Computational route

## 1. System and scope
Use the complete probe identity, ethanol observations and 1:1 Zn boundary in `data/system.json`. Generate initial coordinates from the public connectivity. Compare the free probe and the two specified N/O arrangements; do not expand the question to metal selectivity, aggregates, biological performance or full solution speciation.

## 2. Candidate routes and hypotheses
Construct Zn arrangements involving phenolic O and either benzothiazole N or the available imidazole N. Examine protonation and ancillary coordination explicitly. Treat electronic changes, proton-donor/acceptor availability and chelation constraints as candidate explanations to investigate. ESIPT-related and chelation-enhanced fluorescence hypotheses can be tested at the level of their structural/electronic prerequisites; the association of either hypothesis with a particular observed band must follow your analysis. No donor-site preference or sign of an electronic change is supplied.

## 3. Methods and conventions
The published ground-state baseline uses B3LYP and LANL2DZ for Zn. The printed non-Zn basis notation does not fully specify the polarization/angular convention. A benchmark implementation is 6-31G(d), spherical 5D/7F, for non-Zn atoms with the corresponding LANL2DZ Zn effective core potential and basis; state this choice rather than presenting it as a uniquely recovered author setting. Keep these definitions matched across comparisons.

A tractable starting model is the neutral singlet free probe and a neutral singlet bound inventory L-minus/Zn(II)/chloride/ethanol, with the removed proton accounted for. This is an implementation hypothesis, not an established solution species. Test whether the intended N/O coordination and protonation are actually retained, and revise an inadequate model with justification. The source leaves the auxiliary shell incompletely defined. The published molecular baseline does not uniquely establish solution solvation settings: a gas-phase baseline is permissible with its limitation to ethanol observations stated; any added solvent treatment must be consistent across comparable models.

## 4. Calculation stages and dependencies
1. Build and inspect the complete free probe and both bound candidates. Map donor atoms, check valence, and record composition, protonation, charge, spin and auxiliary ligands.
2. Obtain ground-state optimized structures for the declared models. Inspect actual N/O contacts and the free/bound proton-donor/acceptor motifs; do not infer retained coordination from an input drawing.
3. Extract matched electronic descriptors and spatial orbital information for the free probe and each bound model. If using frontier gaps, calculate them with the same convention and distinguish eigenvalue differences from optical transition energies. An appropriate response calculation is an optional alternative, not a new task requirement.
4. Compare each model's electronic change with the supplied absorption observation; use the two-model comparison to assess the donor-site inference. Optional total-energy comparisons require matched inventories and do not by themselves establish solution populations.
5. Relate the actual local proton-transfer motif and chelation constraints to each fluorescence observation, distinguishing a supported molecular hypothesis from a calculated excited-state mechanism or rate.

## 5. Validation and troubleshooting
Check native convergence and final identities, not just job status. Track unexpected donor changes, proton transfer or loss of ancillary ligands before comparing models. Keep angular basis, units, charge and medium consistent. An SCF frontier gap is not an absorption/emission energy. A static structure alone does not measure dynamic rigidity, and a failed geometry does not rule out a mechanism. If a necessary comparison is missing, diagnose and repair it; no full excited-state surface, kinetics, frequency survey or complete ensemble is required by this task.

## 6. Analysis and reporting
Report mapped structures, native quantitative evidence and the electronic definition behind each inference. Separate the individual free-to-bound comparisons from the joint site inference. Explain both observed fluorescence changes using the computed molecular evidence, stating the evidential strength and model-specific limitations. Do not infer quantitative spectra, rates or unique solution speciation from a ground-state calculation.
