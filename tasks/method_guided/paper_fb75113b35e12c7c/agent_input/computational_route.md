# Computational route

## 1. System and scope

Use PI1 and PI2, the five- and six-membered cyclic-enone dendralenes, methanethiolate and methanethiol in `data/system.json`, `data/molecular_structures.json` and the supplied SDF files. Preserve the mapped alkene configurations. The SDF coordinates are 2D depictions and must be used to build independent three-dimensional candidates.

Compare initial addition, simple protonated products and competing cyclization routes for both substrates; second MeSH addition concerns PI1 only. Use chloroform, 298.15 K and the specified 1 M standard state. Other substrates, nucleophiles, workup and exact yields are outside scope.

## 2. Candidate routes and hypotheses

For each substrate, test the unranked initial sulfur-addition sites α, δ and β′. Track the resulting enolate delocalization and plausible protonation positions to obtain neutral simple-addition products. The initial site and the later ring-closing site are different labels.

From the enolate formed after β′ sulfur addition, compare simple protonation with enolate-O attack at α, a 5(O)-endo-trig candidate, and at γ, a 5(O)-exo-trig candidate. Follow the resulting candidate connectivities through balanced protonation/tautomerization where appropriate. No ring closure is assumed accessible merely because its neutral endpoint can be drawn.

| Public atom-map role | PI1 | PI2 |
|---|---|---|
| α / β / γ / δ | C2 / C3 / C4 / C5 | C2 / C3 / C4 / C5 |
| α′ / β′ | C20 / C21 | C20 / C21 |
| Cyclic-enone oxygen | O25 | O26 |
| Candidate α closure | O25–C2 | O26–C2 |
| Candidate γ closure | O25–C4 | O26–C4 |

Both new ring paths pass through the original cyclic carbonyl carbon, C20 and C3 before the attacked carbon. Build the necessary bond-order and proton changes, rather than adding one bond to an unchanged valence graph. For PI1, construct a second-addition candidate from an explicitly identified monoaddition product and MeSH; test remaining chemically available electrophilic sites sufficient to support that comparison. Do not prescribe a favored monoaddition site in advance.

## 3. Scientific methods

Combine conformational exploration, solution DFT stationary points, refined electronic-energy comparisons and consistent thermal corrections. Compare initial sulfur-addition sites, subsequent oxygen cyclization, simple protonation and the specified second-addition case. Use corresponding structures and definitions when assessing sensitivity to electronic treatment or conformation.

## 4. Calculation stages and dependencies

1. Build both parent conformer sets and the MeS−/MeSH references from public graphs. Optimize and verify the supplied stereochemistry.
2. Construct α/δ/β′ addition anions and corresponding neutral simple-addition products. Refine conformers consistently and retain their complete inventories.
3. From the β′-addition enolate, build both mapped O-cyclization routes and competing simple protonation outcomes. Search saddles or compute connected profiles/relaxations appropriate to the accessibility claim. Determine whether the intended cyclic intermediate survives unconstrained optimization.
4. For PI1, compute the second-addition products and the monoaddition-plus-MeSH reference. This increment is separate from the total energy of two additions to the original substrate.
5. Refine the energies of characterized geometries and combine them with consistent thermal terms. Use the comparison across electronic treatments and conformers as the scientific plan for the original robustness question; choose and disclose the actual implementation.

## 5. Validation and troubleshooting

Check graph identity, alkene configurations, site mapping, valence, charge and atom/proton balance after every transformation. Confirm SCF and optimization convergence using the actual native criteria and residuals. Minima need no genuine imaginary mode; saddles need one relevant ring-forming or addition mode and connection evidence. Normal termination alone does not demonstrate the intended stationary-point identity.

If a cyclic candidate opens during relaxation, report what that particular seed does; it does not prove global nonexistence of every cyclic route. If a relaxed scan is used, retain converged points, state its direction and interval coverage, and compare electronic energies only against matching electronic references. A finite scan does not establish an exact Gibbs barrier or rule out an unresolved narrow maximum. Check alternative conformers or numerical convergence when small differences control an assignment, and preserve unresolved results without forcing a unique ordering.

## 6. Analysis

For each state i, assemble G_i = E_refined,solution,i + (G_geometry,i − E_geometry,i). E_refined,solution,i is the refined electronic energy including solvation, evaluated at that state's optimized geometry. G_geometry,i and E_geometry,i are the Gibbs and electronic energies from the same geometry/frequency calculation; their difference supplies that state's zero-point and thermal correction. Include this correction once and document the electronic treatments and solvation conventions. Convert each molecular free energy from 1 atm to 1 M by G°_1M = G°_1atm + RT ln(C°RT/p°), using dimensionally consistent constants and avoiding a repeated standard-state correction. Apply the signed stoichiometric sum to reaction energies; a 2→1 association and an isomerization have different net standard-state corrections.

Define anion formation as ΔG_anion = G_adduct− − G_substrate − G_MeS−, and neutral addition as ΔG_neutral = G_product − G_substrate − G_MeSH. Do not bridge these compositions with an implicit bare-proton energy. For PI1 second addition, ΔG_second = G_bis-adduct − G_selected mono-adduct − G_MeSH. For a cyclization saddle, use its connected anionic precursor as the local barrier reference and distinguish that from the separated-reactant profile height.

Report both substrates' site/product assignments, simple-versus-cyclic thermodynamics and accessibility, PI1's incremental second-addition energy, and quantitative robustness. For robustness, use informative comparisons of electronic treatment or conformation within the investigation. State what changed and what was held fixed, compare the same reaction-energy or barrier difference on compatible references, and quantify the change without assuming its sign. No fixed additional method or rerun is prescribed. Endpoint stability is not formation selectivity without evidence for the necessary accessibility and thermodynamic-control assumptions. Thermodynamic competitiveness of second addition is not its observed fraction or rate. Retain all six original results and native evidence requirements.
