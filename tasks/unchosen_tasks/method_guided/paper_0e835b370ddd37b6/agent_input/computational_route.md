# Computational route

## 1. System and scope

Use models 1, Vprime and 4, H2, atom mappings and observations in the original `data/` files. Retain all substituents, including both SiMe3 groups and N-phenyl in model 4. The comparison is one-equivalent H2 addition in benzene at 298 K and 1 atm, with separated relaxed reactants as the reference. These models do not supply experimental uptake rates.

## 2. Candidate routes and hypotheses

For each neutral singlet silylene, construct an H2 encounter candidate and a Si-dihydride addition candidate: break the H-H bond and form two Si-H bonds while preserving the ligand skeleton and total atoms. Explore chemically distinct H2 approach orientations where steric access differs. The resulting structures and connections must be established computationally.

Test Si lone-pair donation into H-H antibonding character and complementary H2-to-Si accepting interactions as explanations. For 4 versus 1, examine how the adjacent amino/carbonyl environment changes those interactions. These hypotheses do not specify which model has the larger barrier or more stable product.

## 3. Methods and conventions

| Stage | Primary method and conditions | Basis |
|---|---|---|
| Minima, transition structures and frequencies | Gaussian PBE0-D3BJ/def2-TZVP, SMD benzene; neutral singlet surfaces; 298 K, 1 atm harmonic thermochemistry | Published method |
| Connectivity | Bidirectional IRC from a characterized H-H-cleavage saddle, followed by endpoint relaxation | Published validation method |
| Electronic interpretation | Same-level orbitals and NBO donor/acceptor, occupancy and charge analysis, with explicit Si/H/ligand mapping | Published analysis family |
| Convergence | Tight optimization/SCF and an appropriate DFT integration grid; document any recovery changes | Benchmark implementation convention |

PBE0 is also named PBE1PBE in Gaussian. Use the same solvent and thermal convention for all reactants, saddles and products. Do not apply a 1 M correction to this task's 1 atm definition. Alternative functionals or spin states can diagnose an actual ambiguity but do not form an additional mandatory matrix.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| References | Full public silylene models and H2 | Build, optimize and characterize separated reactants | Molecular references and electronic properties |
| Addition candidates | Reactant structures and mapped Si/H-H changes | Construct product and encounter geometries; use a constrained H-H/Si-H approach to seed saddle searches | Candidate products and saddles |
| Channel validation | Candidate saddles | Frequency analysis, relevant-mode inspection and IRC/endpoint checks | Supported reaction connections |
| Thermodynamics and kinetics | Validated geometries and thermal outputs | Assemble activation and reaction Gibbs energies on separated-reactant references | Three comparable activation/formation results |
| Explanation | Reference and transition-region wavefunctions | Examine donation, accepting character, bond changes and ligand delocalization | Separate 1/Vprime and 4/1 explanations |

## 5. Validation and troubleshooting

Check the exact molecular graphs and that both H atoms remain in the inventory. Minima need appropriate vibrational characterization; a saddle needs the relevant H-H/Si-H motion and chemical connection, not merely one imaginary frequency. If IRC stalls, preserve it and use nearby displaced structures plus independent endpoint optimizations to establish only the finite connection actually supported. A finite check is not a complete IRC claim.

Check singlet wavefunction stability and any material open-shell ambiguity before treating energy differences as comparable. Restart numerical failures with consistent settings. Use donor/acceptor orbitals from the correctly mapped bonds; a single HOMO energy does not establish the entire activation mechanism.

## 6. Analysis and reporting

For each model M, calculate `ΔG‡=G(TS)-G(M)-G(H2)` and `ΔG_rxn=G(MH2)-G(M)-G(H2)`. If a local encounter-complex barrier is also reported, keep its different zero explicit. Explain kinetic accessibility and thermodynamic driving force separately.

Use computed electronic and structural comparisons to explain each requested molecular modification, retaining unresolved causal contributions. Do not infer a measured rate from product stabilization or from a guessed barrier. Submit original native evidence and the same report structure required by the shared task.
