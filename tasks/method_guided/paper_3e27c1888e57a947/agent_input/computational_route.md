# Computational route

## 1. System and scope

Use the identities, products and separate reaction settings in `data/system.json`. Number each diene from the terminal CH2 end, with phenyl on C4 in the second system. The observed regioselectivity and butadiene E preference are supplied facts to explain computationally. Preserve the different solvent and base conditions and the original exclusions; the comparison does not isolate the effect of phenyl substitution alone.

## 2. Candidate routes and hypotheses

Test a cascade consisting of oxidative fragmentation of difluoromethanesulfinate into CF2H radical and SO2, radical addition to the diene, SO2 capture by the resulting allylic radical, reduction of the sulfonyl radical to a sulfinate anion, and aromatic substitution on the supplied polyfluoroarene with C–S formation and C–F cleavage. Explicitly balance the electrons and counterions at the boundaries of each molecular segment.

For both dienes, compare SO2 capture at the positions giving net 1,2 and 1,4 attachment. For butadiene include allylic conformations and capture geometries leading to E and Z products. Test a Na+-assisted cyclic substitution arrangement as a molecular model for the late step; state its relation to the supplied salts. This model does not establish the actual solution ion distribution.

Test whether radical spin distribution and radical/SO2 distortion and interaction account for the competing formation energetics. Do not infer a kinetic preference from a spin population or product energy alone. If E/Z interpretation assumes precursor interconversion, examine that assumption separately from capture barriers.

## 3. Scientific methods

Determine stationary points, connections and solution free energies for radical addition, SO2 capture, electron transfer and substitution. Analyze selectivity through spin distribution and matched distortion/interaction comparisons. Distinguish the two solvent systems and balance donor oxidation with sulfonyl-radical reduction.

## 4. Calculation stages and dependencies

1. Use the photoredox-cycle hypothesis to define the molecular inputs: photoexcited 4CzIPN is reductively quenched by difluoromethanesulfinate, supplying CF2H radical, SO2 and reduced 4CzIPN.
2. Examine CF2H addition to each diene and characterize the resulting allylic radical. From the corresponding precursors compare SO2 capture at the positions leading to 1,2 and 1,4 products; for butadiene also compare the E/Z-related capture arrangements.
3. Examine the reduction segment: reduced 4CzIPN transfers an electron to the sulfonyl radical. The balanced local electron-transfer relation is `4CzIPN radical anion + RSO2 radical -> 4CzIPN + RSO2 anion`. Keep donor oxidation and acceptor reduction together; an unspecified free-electron energy is not this comparison.
4. Examine reaction of the sulfinate with the supplied polyfluoroarene, including the cation-assisted substitution candidate with C–S formation and C–F cleavage. Track counterions and the fluoride-containing product inventory separately from the neutral sulfone.
5. Integrate the molecular connections with both selectivity comparisons. Use calculated radical spin distribution and, where informative, matched distortion/interaction analysis to assess the explanatory hypotheses; neither descriptor supplies an activation ordering by itself.

## 5. Validation and troubleshooting

Check convergence, charge/multiplicity, spin contamination, atomic inventories and chemical identities. Confirm minima by frequencies and candidate TSs by one relevant imaginary mode and both connected endpoints. Distinguish an incomplete IRC followed by optimization from a completed IRC. If a candidate relaxes to a different conformation or bond graph, relabel it and continue the intended comparison rather than retaining its original assignment.

Verify that each large-basis single point uses the geometry whose thermal correction is attached to it. Check C–S formation, C–F cleavage, double-bond geometry and diene-position mapping explicitly. Keep Na+, fluoride and electron references consistent. A numerical SCF failure or absent saddle is not evidence against a route. Retain failed calculations and diagnose the electronic solution, geometry or search coordinates.

## 6. Analysis

Assemble `G = E_solution,high + (G_low − E_low)` with the stated standard state. Define local barriers from the connected precursor, and define common-reference saddle heights separately. For each competing pair, report `ΔΔG‡ = ΔG‡_route A − ΔG‡_route B` with explicit labels and any precursor-energy conversion.

For an optional distortion/interaction decomposition use the same fragment states and method throughout: `ΔE_dist = Σ(E_fragment at TS geometry − E_relaxed fragment)` and `ΔE_int = E_TS − ΣE_fragment at TS geometry`. These electronic terms do not themselves include the free-energy entropy contribution.

Use a conditional rate-ratio relation `k_A/k_B ≈ exp[−(ΔG‡_A − ΔG‡_B)/(RT)]` only when the precursor, equilibration and kinetic assumptions justify it. Report E/Z local-barrier differences and common-reference differences distinctly. Explain the two systems under their own conditions; do not convert isolated yields or an unspecified detection threshold into rate constants. Tie the connected cascade, both butadiene selectivities and the phenyl-system comparison to this run's evidence.
