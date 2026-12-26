# Computational route

## 1. System and scope

Use `data/precursor_1_cis.xyz` as an unvalidated starting geometry and preserve its one-based atom indices. `data/molecular_structures.json` and `data/product_2.sdf` give the observed product graph and atom correspondence. Calculate an isolated-molecule, neutral-singlet endpoint-energy and site-electronic rationale for the successive closures. The supplied product graph is an experimental input, not evidence for a computed preference.

## 2. Candidate routes and hypotheses

For the arm attached to precursor C23, construct first-closure candidates forming either C49–C21 or C49–C25. For the arm attached to C1, the corresponding alternatives are C51–C3 or C51–C11. These are original precursor indices; the numbering remains fixed when hydrogens are removed. Use the molecular graph to identify equivalent starting-arm descriptions and avoid counting duplicates as independent evidence.

A first photochemical closure produces a nonaromatized cyclized candidate with the precursor hydrogen inventory. Construct both site alternatives, with valence-consistent bond orders. For candidates retained by the first-stage comparison, examine aromatization and a competing second closure before aromatization. After first aromatization, compare the two second-closure sites on that actual monoaromatized scaffold. Finally examine aromatization of the second cyclized structures. Do not select the first site or the second-stage scaffold solely because it leads to the supplied product.

Compare site-specific LUMO distributions on the precursor and the appropriate monoaromatized scaffold as an independent electronic rationale. Investigate whether this evidence and the same-composition endpoint energetics consistently distinguish the closure sites; neither supplies excited-state reaction rates by itself.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| Endpoint optimization and harmonic frequencies | B3LYP/6-31G(d,p), isolated neutral singlets, with D3 dispersion | Published method |
| Explicit lower-level dispersion implementation | D3(BJ) damping | Benchmark convention; the published D3 description does not identify damping |
| Refined electronic energies | Native ωB97X-D/def2-TZVP single points at the optimized structures, without adding a second dispersion correction | Published functional/basis; benchmark interpretation of dispersion wording |
| Primary energetic comparison | G_refined = E_high + (G_low − E_low), with all thermal corrections evaluated at a stated common temperature and standard state | Published Gibbs comparison; benchmark convention uses 298.15 K native harmonic thermochemistry |
| Site comparison | Consistently evaluated LUMO distributions and mapped site descriptors; record orbital level, grid and population definition | Published orbital-analysis approach; implementation chosen by Agent |

The temperature convention is a computational convention, not an additional experimental condition. A justified same-composition alternative energy definition can support the original task when its omitted terms and scope are stated; electronic energies must not be reported as Gibbs energies.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Precursor | Public displaced geometry and mapped graph | Optimize relevant cis conformers and calculate the site orbitals | Valid precursor models and first-site evidence |
| First closure | Both mapped bond alternatives | Build, optimize and frequency-check same-composition cyclized candidates; refine energies | Numerical first-site comparison |
| Event sequence | This run's first cyclized candidates | Construct their monoaromatized and twice-cyclized alternatives; track every removed H | Explicit candidate sequence with balanced comparisons |
| Second closure | Appropriate computed monoaromatized scaffold | Obtain its site orbitals; optimize both remaining closure alternatives and refine energies | Independent second-site energetic and electronic comparison |
| Product correspondence | Computed terminal candidates and supplied graph | Track final aromatization, bonds and H inventory | Supported connection to the observed product |

## 5. Validation and troubleshooting

Check charge, valence, ring connectivity and the original atom map for every candidate. Initial closures retain hydrogens; aromatization changes composition by removal of two H atoms from the joined carbons. Verify that this operation preserves the intended molecular graph instead of silently removing a different pair. Track C30H22, C30H20 and C30H18 separately.

Check convergence and frequencies for claimed minima. A collapsed candidate should be identified from its final bonds and not kept under the proposed label. Compare conformers consistently. No fixed transition-state inventory is imposed for this endpoint rationale; any additional claimed barrier or path needs its own corresponding evidence.

For orbital analysis, use the same sampling convention at competing sites. Orbital phase has arbitrary global sign; amplitude, phase and integrated density are distinct quantities. A visual plot or a few grid samples cannot establish every nodal or atom-basin claim. Retain inconclusive and contrary results.

## 6. Analysis and reporting

Report within-stage ΔG = G_candidate B − G_candidate A, or an explicitly justified alternative quantity, with units and conformer definitions. Convert Eh differences with 627.509474 kcal mol−1 per Eh. Never subtract absolute energies of different hydrogen inventories as an oxidation energy. Where cross-composition thermodynamics are needed, write a balanced reference such as cyclized species → aromatized species + H2 and compute every reference consistently; this bookkeeping model does not establish the experimental oxidation mechanism.

Present the first-site comparison, the independent first-site rationale, the second-site comparison and its scaffold-specific rationale before integrating the event sequence. Identify which candidate bonds and H removals yield the supplied product. Explain how far endpoint energetics and orbital evidence support a selectivity rationale, without converting them into photochemical branching ratios. Preserve all original submission and native-evidence requirements.
