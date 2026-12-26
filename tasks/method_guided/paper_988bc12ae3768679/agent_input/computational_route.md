# Computational route

## 1. System and scope

Use the mapped neutral parent C30H20N6O4, its existing 2D representations, and the water absorption/DMSO NMR observations in the original `data/` files. Preserve the C30N6O4 heavy-atom skeleton. The two solvent contexts and nominal acid/base labels do not establish the same proton activity or a unique solution population.

## 2. Candidate routes and hypotheses

Generate unranked acid/base candidates by proton exchange at chemically plausible sites. Include phenolic proton exchange; compare it with the neutral internal proton/bond rearrangement discussed below. Choose any further competing sites or proton counts needed to test specificity yourself, with chemical and observational justification. A candidate formed by adding m protons has H20+m and charge +m; removing m protons gives H20-m and charge -m. These acid/base candidates are isoelectronic with the neutral parent and can start as closed-shell singlets, subject to validation.

Also construct a neutral azo-hydrazone-like internal proton/bond rearrangement: transfer a phenolic H to the associated azo N and change the local bond-order pattern without exchanging net H or charge. Compare its computed observables with the proton-exchange candidates. The candidate list supplies routes to test, not a preferred site, dominant species or an excluded alternative. Use a finite, chemically justified representative set rather than an exhaustive protonation grid.

## 3. Scientific methods

Compare aqueous optical response for acid/base candidates and DMSO proton NMR for neutral/acid/base candidates. Test the neutral azo–hydrazone alternative using corresponding discriminating observables. Use corrected linear-response solvation for the optical strand and a consistent NMR reference; evaluate the assignments jointly across the two measurement contexts.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Candidate inventory | Original mapped parent | Construct admissible proton-exchange and neutral-rearranged candidates, recording all H/charge changes | Unranked molecular hypotheses |
| Physical candidate models | Candidate graphs in water/DMSO | Optimize and characterize relevant structures and electronic states | Defined models for the two observables |
| Optical discrimination | Water models | Compute transition energies, oscillator strengths and electronic character | Candidate optical comparisons |
| Local NMR discrimination | DMSO models and TMS | Compute all mapped aromatic-proton shieldings adjacent to the phenolic groups | Acid/neutral/base local shift comparisons |
| Joint assessment | Both observable sets and the neutral alternative | Determine which assignments are supported, contradictory or unresolved | Original species-identification conclusion |

## 5. Validation and troubleshooting

Check atom/proton/electron accounting and map every candidate back to the common heavy-atom skeleton. Do not use the supplied 2D SDF coordinates as an already valid 3D geometry. Inspect convergence, unintended proton migration and electronic stability; if a proposed form relaxes to another, retain the resulting identity and what that calculation actually establishes.

Keep the same NMR referencing convention across all forms and do not refit TMS separately for each candidate. Do not equate nominal sample pH with an aqueous activity in DMSO. Use transition character/intensity rather than assuming S1 is the observed bright band. A single matching peak cannot establish a unique site or solution population.

## 6. Analysis

Use `δH=σH(TMS)-σH(sample)` and report every relevant mapped proton, averaging only under an explicitly justified equivalence/conformer convention. Calculate acid-minus-neutral and base-minus-neutral shift changes. For absorption report the dominant physically identified transitions in eV/nm and their strengths under the stated water-response convention.

Compare both observables jointly across proton-exchange and neutral-rearrangement candidates, retaining mismatches. Do not rank differently protonated species by unbalanced absolute energies, or claim an untested candidate excluded. Give the supported assignment and its limits with this run's evidence.
