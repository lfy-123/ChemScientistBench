# Computational route

## 1. System and scope

Use `data/system.json`: the mapped terminal p-tolylacetylene and alkynyl bromide, diethylzinc, L-proline, cesium carbonate and ethanol. Preserve L-proline stereochemistry. Establish the unsymmetrical diyne from the two reacting sp-carbon atoms and track every ligand, proton, charge and coproduct.

The required profile ends at diyne formation and release, with an explicitly identified retained zinc species. Catalyst regeneration, a complete cycle, steady-state turnover and a catalytic energy-span model are outside this finite-path scope. Report the primary profile at 298.15 K and treat heating to 398.15 K under explicit kinetic assumptions.

## 2. Candidate routes and hypotheses

Compare the alternative zinc–proline descriptions: a formal Zn(0) candidate coordinated by neutral L-proline and Zn(II) complexes differing in ligand protonation, including the bis(prolinate) chelate candidate. Distinguish the metal's formal oxidation state from the total complex charge. Preserve the L-proline stereochemistry and distinguish removal of the carboxyl proton from removal of the ring N–H. Compare formation with the displaced ethyl-derived products and proton/electron inventories accounted for; do not rank bare complexes of unlike composition.

For the Zn(II) route, investigate terminal-alkyne activation/ligand exchange to a zinc acetylide-like state. Compare the carbonate/ligand-assisted proton-transfer and pendant-ligand possibilities where relevant to that activation. Follow C–C formation between acetylide and the brominated alkyne, with the accompanying C–Br and Zn–C changes, then product release with an identified retained zinc fragment.

The formal Zn(0) alternative proposes oxidative addition, acetylide transfer and reductive elimination. Its accessibility and reaction connections must be assessed rather than assumed from a formal metal label.

Choose and state the reference representation for ethyl, base, proton and displaced-ligand components.

## 3. Scientific methods

Use solution DFT structures, frequency/connection analysis and free energies to compare zinc–proline states and subsequent alkyne activation/coupling. Include ligand protonation and ethyl-derived components in formation comparisons. Distinguish formal oxidation states, population charges and accessibility, and define balanced reference inventories for displaced ligands and base/proton components.

## 4. Calculation stages and dependencies

1. Compare the proposed zinc/proline formation models from the same starting inventory, accounting for ligand protonation and ethyl-derived components. Establish the actual structures and electronic character before selecting a route for further investigation.
2. Examine alkyne activation and ligand/base participation for the candidate supported by that comparison. Relate the acetylide-like state to its preceding species through calculated connection evidence rather than a balanced formula alone.
3. Investigate the product-forming coupling hypothesis and its relevant alternatives. Follow the changing C–C, C–Br and metal–carbon connections and establish the diyne endpoint.
4. Include product release and the retained zinc, bromide and displaced ligand/base inventory in the finite profile. Compare local barriers and common-reference activation demands separately.
5. Relate the supported activation quantities to the original conditional temperature/timescale question. State kinetic and activity assumptions; a single-temperature free energy does not supply a measured turnover rate.

## 5. Validation and troubleshooting

Check molecular graphs, ligand stereochemistry, metal coordination, charge/multiplicity, atom and proton inventories. Verify SCF and optimization convergence. Minima require no genuine imaginary mode; a saddle requires one mode corresponding to the proposed chemical event. Use IRC with endpoint optimization or equivalent documented connection evidence. A scan maximum or a nonconverged structure is not a validated transition state.

Check the actual proline protonation and metal-bound acetylide identities. Include the charge and composition of the retained zinc fragment and all displaced components. If a reference species changes connectivity on relaxation, identify the actual species before using its energy.

If a metal complex changes coordination on optimization, identify the resulting species and rebalance its ligands before comparing energies. For loose modes or weakly bound species, inspect thermal sensitivity and distinguish an actual minimum from numerical drift. Failure of one starting geometry establishes only that attempt's failure. Charge analysis may support bonding interpretation, but formal oxidation state requires ligand and electron bookkeeping.

## 6. Analysis

For every state j, define a balanced inventory energy G̃_j = G_complex,j + Σ_i n_ij G_reservoir,i, then report G̃_j − G̃_reference. Compute precursor formation by ΔG_form = Σ_products G − Σ_reactants G; for example, the bis(prolinate) hypothesis must account for both displaced ethyl groups and both ligand protons. Verify that all profiles have identical total atoms and charge.

A local activation free energy is G̃_TS − G̃_connected precursor. The highest supported activation height of the finite product-forming path is max_j(G̃_TS,j − G̃_initial catalyst/reactants). Report both and explain their reference difference. The product-release net ΔG uses the retained zinc inventory; do not replace it with a regenerated-catalyst reaction energy.

For the chosen route, state the actual initial and product-release inventories, including the base, displaced ligands and ethyl-derived components wherever they enter. A comparison referenced to catalyst preparation must include its formation offset; one referenced to a later intermediate answers a different question.

For a stated transition-state-theory model, k(T) = κk_BT/h exp[−ΔG‡(T)/RT], with κ and reactant activities specified and the appropriate standard-state rate units. If a first-order or pseudo-first-order approximation applies, t_1/2 = ln(2)/k. Compare k at 298.15 and 398.15 K. Holding ΔG‡ fixed is a named approximation; alternatively derive ΔG‡(T) from explicitly computed thermal terms. An activation height above an unpopulated reference needs its population/activity assumption stated before it is used as an apparent rate parameter. These estimates address conditional elementary timescales, not measured rates or steady-state catalytic turnover.
