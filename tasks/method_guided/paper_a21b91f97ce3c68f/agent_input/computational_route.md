# Computational route

## 1. System and scope

Use the three complete neutral SnBu3 derivatives in `data/problem_context.json` and its linked identity files. Preserve all three butyl chains. Sn is atom 5, the directly bound ring carbon is 14, and the three directly bound butyl carbons are 4, 6 and 10. The task compares axial/equatorial response and a cross-scaffold explanation, not population-averaged experimental coupling without population evidence.

## 2. Candidate routes and hypotheses

Generate axial and equatorial conformational families independently for each supplied scaffold, including reasonable butyl rotamers. Start with neutral closed-shell singlets and verify electronic stability. Select representative low-energy conformers within each family from this run's sampling without assuming that either family has the larger coupling or energy preference.

Test whether antiperiplanar heteroatom lone-pair or bond donation into the ring C-Sn antibonding orbital explains the responses across all three scaffolds. Map donor/acceptor orbitals to the actual ring C-Sn bond and distinguish them from butyl-Sn bonds.

## 3. Scientific methods

Combine conformational sampling, geometry/frequency and donor–acceptor orbital analysis with a separate spin–spin coupling calculation. Distinguish the geometry and response treatments, total coupling and its components, and ring C–Sn versus butyl C–Sn bonds. Use explicit isotope and Hamiltonian definitions for comparable coupling quantities.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Family construction | Public complete graphs | Sample axial/equatorial and butyl conformers while preserving identity | Candidate conformational families |
| Reference geometries | Selected candidates | Optimize and characterize both families for each scaffold | Six explicitly mapped representative structures |
| Coupling response | Computed geometries with the response basis | Calculate total Sn-ring and three Sn-butyl J values, with FC and remaining contributions | Complete response comparisons |
| Electronic interpretation | Geometry-stage wavefunctions and response components | Examine correctly mapped donor/acceptor interactions and their relation to response changes | An electronically specified explanation to test |
| Cross-scaffold test | All three matched pairs | Compare support and counterexamples without assuming transferability | Original scope of the common explanation |

## 5. Validation and troubleshooting

Verify atom mapping, complete chains, charge and conformational-family identity. Check frequencies and electronic convergence for claimed minima; a failed rotamer search is not a demonstrated family preference. Keep all three Sn-bound butyl-carbon results rather than choosing one convenient carbon.

Check printed basis/ECP, isotope and Hamiltonian information before interpreting the response. Quadrature or response convergence repairs are implementation changes; changing the Hamiltonian is a physical-method change and must be stated. Without a comparable second treatment, do not claim a quantitatively isolated relativistic contribution. No second Hamiltonian is compulsory.

## 6. Analysis

For each conformer calculate the arithmetic mean `J_Bu=(J_Sn,C4+J_Sn,C6+J_Sn,C10)/3`, retaining the individual values. Report a consistent signed axial-minus-equatorial contrast and any magnitude comparison separately. Decompose the total response without replacing it by the Fermi-contact term.

Compare the calculated coupling changes with atom-mapped electronic interactions across all three scaffolds. A descriptor correlation or a single donor/acceptor example is not a universal causal rule. Report where the proposed explanation is supported or limited using this run's results.
