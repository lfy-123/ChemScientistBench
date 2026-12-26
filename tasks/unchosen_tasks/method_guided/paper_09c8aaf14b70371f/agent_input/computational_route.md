# Computational route

## 1. System and scope

Use all five mapped E-chalcones and the experimental conditions and peak potentials in `data/chalcone_series.json`. Compare ACN and DMSO for every compound and add DCM for compound 3. The requested result is a bounded structure–reduction explanation. Keep unknown experimental conditions unknown.

## 2. Candidate routes and hypotheses

Use the neutral LUMO energy as the primary electron-acceptance descriptor. Test whether its ordering corresponds to the measured cathodic peak potentials within compounds 3–5 and whether the same relationship extends to 1 and 2. Do not assume that one descriptor predicts every comparison.

Construct neutral E conformers that differ in aryl–enone torsions and, where present, OH orientations and intramolecular hydrogen bonding. Include explicit conformer consideration for compound 2, while preserving its molecular graph and alkene configuration. To test an explanation involving the reduced state, construct the corresponding one-electron radical anion. Use substituent identity, conjugation geometry and hydrogen-bond environment as candidate explanatory factors; establish their effects from the calculations.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| Geometry, frequency and orbital descriptors | B3LYP/6-311+G(2df,2p), IEF-PCM for the respective ACN, DMSO or DCM solvent | Published method |
| Neutral state | Charge 0, singlet, restricted treatment | Public starting state / published model |
| Reduced state when used | Charge −1, doublet, unrestricted B3LYP at the same basis and solvent model | Published reduced-state approach |
| Thermal conformer comparison when needed | Harmonic Gibbs corrections at approximately 298 K; use a declared common temperature and native standard state | Published thermochemical method; exact implementation is an Agent choice |
| Numerical controls | Tight SCF/geometry convergence and a sufficiently fine integration grid; record actual settings | Benchmark numerical convention |

Use the same method and orbital extraction convention across the series. No absolute electrode-potential calibration is supplied. A reduction free-energy difference, if used, requires a consistent electron reference; relative same-solvent differences can cancel that reference. Do not silently identify a LUMO eigenvalue with a measured peak potential.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Molecular models | Public mapped identities | Generate E conformers and label torsions/OH arrangements | Traceable starting models |
| Neutral series | Candidate conformers in each required solvent | Optimize, frequency-check and extract LUMO energies | Validated structures and comparable descriptors |
| Targeted explanatory checks | Neutral results and a specific proposed cause | Compare conformer geometry and, where needed, optimized doublet anions or other appropriate electronic descriptors | Independent support or limits for the proposed cause |
| Solvent comparison | Matched compound/conformer/state results | Form within-compound ACN/DMSO differences and the compound-3 three-solvent comparison | Calculated solvent effects |
| Interpretation | Computed descriptors and public measurements | Compare rankings, identify ties or departures, and assess structural explanations | Original required results with evidence |

## 5. Validation and troubleshooting

Check each mapped structure, substituent and E configuration after optimization. A frequency calculation checks a local minimum, not completeness of the conformational search. Verify orbital occupation and the LUMO index; use the same energy unit and extraction method throughout. For anions, inspect spin contamination and electronic stability if the interpretation relies on that state.

If an optimization changes OH orientation or aryl torsion, relabel the resulting conformer and compare it consistently. A solvent comparison that changes conformer identity includes both effects; separate them where the claim requires it. If a difference is comparable to numerical or conformational sensitivity, report its resolution honestly and test the source of that sensitivity. Preserve failed calculations and do not tune offsets to measured values.

## 6. Analysis and reporting

Tabulate the computed electron-acceptance descriptors for all five compounds in ACN/DMSO and compound 3 in DCM. Express orbital energies in eV, using 1 Eh = 27.211386 eV if necessary. Test the heuristic that a lower neutral LUMO corresponds to easier electron acceptance and a more positive reduction potential; this is the relationship under investigation, not its verdict.

Define solvent shifts consistently, for example δε = ε_LUMO(DMSO) − ε_LUMO(ACN), and compare with the independently supplied experimental ΔEpc. Give the calculated ordering, unresolved ties, the comparison within 3–5, the explicit results for 1/2 and the compound-3 solvent direction. Tie the proposed structural explanation to actual optimized geometries or electronic comparisons. Distinguish a supported association from a unique electrochemical cause, and submit the original reports with native evidence.
