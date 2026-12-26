# Computational route

## 1. System and scope

Use catalysts A–E, reagents, mixing order and conditions in `data/system.json`, with the time-dependent measurements in `data/observations.json`. Preserve A and B as separately prepared axial isomers. Model initial activation in THF at 193.15 K through chloride binding, conformational accessibility and donor electronic properties; relate these molecular calculations to the original A/B, C/D, C/E and uncatalyzed comparisons.

## 2. Candidate routes and hypotheses

Investigate whether catalyst–chloride association can stabilize the chloride-containing ion-pair environment generated during initial activation. For each donor, construct plausible chloride approaches along the C–I bond extensions, including one-site and two-site binding where geometrically possible. Do not infer a binding topology solely from the number of iodine atoms.

Keep A/B's prepared relative iodine arrangements fixed as distinct starting identities. For C and D, compare syn/anti conformations and their interconversion when conformational availability is used in the explanation. Include E as its supplied molecular structure, with relevant local conformers. Test whether iodine-centered electrostatic potential, binding geometry/affinity and accessibility together explain the activity contrasts. A chloride affinity is a molecular descriptor, not a catalytic rate or a prediction of the time-course crossing.

## 3. Scientific methods

Combine solution conformer energetics, chloride binding, conformational interconversion, electrostatic potentials and noncovalent-interaction analysis. Account for iodine in the THF continuum model. Compare potentials on a common electron-density surface and binding using complete donor/chloride inventories. Evaluate affinity, conformer availability and electrostatic descriptors separately before integrating the catalytic interpretation.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Free donors | Public molecular graphs and A/B axial constraints | Optimize the prepared A/B identities, C/D syn/anti candidates and E models; frequency-check minima | Matched free donor/conformer references |
| Chloride binding | This run's donors and free chloride | Optimize one-/two-site complexes and evaluate binding geometry and Gibbs energies | Quantitative association comparisons |
| Accessibility | Computed C/D conformers | Locate relevant rotational saddles and verify their endpoints when accessibility supports the explanation | Actual conformer-interconversion activation data |
| Electronic descriptors | Qualified donor wavefunctions | Evaluate iodine-axis ESP on the common density surface | Comparable electronic evidence |
| Interpretation | Binding, geometry, accessibility and ESP results | Compare A/B, C/D, C/E and the no-donor background against the public time course | Bounded initial-activation explanation |

## 5. Validation and troubleshooting

Verify the iodine arrangement, composition, charge/spin and final identity of each donor and complex. Match every complex with its corresponding free conformer and the same chloride reference. Check convergence and frequencies; monatomic chloride has no vibrational modes. A rotational saddle needs one relevant mode and demonstrated connection to the intended conformer basins, using IRC or mode-displaced endpoint relaxation.

If a complex changes conformer, report both reorganization and binding rather than attributing their sum to an unchanged donor. Do not assume A/B equilibration or C/D equilibrium populations solely from a free-energy difference; use the calculated accessibility and the preparation/temperature context. For ESP, use matched grids and surface conventions, identify local iodine-axis maxima, and examine sampling sensitivity. A finite-grid maximum is not a certified continuous-surface extremum. Preserve failed or alternative structures and adverse comparisons.

## 6. Analysis

For matched species, calculate ΔG_bind = G(donor·Cl−) − G(donor) − G(Cl−). Report raw thermal convention, energies and matched conformer identities. Converting every independent solute from 1 atm to 1 M adds RT ln(C°RT/p°) to its chemical potential; the two-to-one association correction is −RT ln(C°RT/p°). Keep raw and converted values separate.

Tabulate binding free energies, I···Cl distances/C–I···Cl angles, donor ESP descriptors and any conformational activation quantities used. Connect these actual results to all four original comparisons, including a quantitative C/E comparison and the mechanistic implication of adding a chloride-binding donor relative to the uncatalyzed case. Discuss each measured time point under its own definition; static affinity or ESP alone does not determine yields, changing time order or rate constants. Explain the supported initial-activation contribution and remaining causes without substituting generic uncertainty for the required molecular comparisons.
