# Computational route

## 1. System and scope

Use all seven complete neutral graphs in `data/system.json` to construct the corresponding anodically oxidized radical cations. Retain the supplied benzoate connectivity, electrolysis conditions, voltammetry definitions and measured outcomes. The three comparisons concern carbonyl functionality, methyl versus butyl Weinreb-amide side chains, and primary versus secondary ketones. No absolute configuration is added. The primary-ketone DCM experiment and secondary-ketone MeCN experiment remain unmatched conditions.

## 2. Candidate routes and hypotheses

Compare the +1 doublet states of all seven substrates using consistently mapped local charge, spin and bonding descriptors. Identify the carbon bearing the alkoxyamine oxygen, that oxygen, the aminoxyl nitrogen and the carbonyl group by connectivity in each public graph.

Test conformations that align the N–O and C=O groups into a five-membered organization against distal arrangements, especially for both Weinreb amides. Investigate whether changes in conformation and spin localization help explain productive capture and electrochemical persistence. Side-chain hydrogen abstraction is a possible subsequent fate to discuss only to the extent supported by the electronic evidence; neither a conformer gap nor spin localization establishes its barrier or actual occurrence. These are electronic-structure comparisons, with no required substitution, cleavage or HAT transition-state network.

## 3. Scientific methods

Combine radical-cation conformational sampling, DFT geometry/frequency calculations, solution energies and natural-population/bonding analysis. Compare corresponding local descriptors and conformational organization across the seven substrates using consistent definitions. Relate these quantities to the three experimental comparisons without treating a descriptor as an activation barrier.

## 4. Calculation stages and dependencies

1. Compare the seven full radical cations after conformational exploration. In each graph identify the carbon bearing the alkoxyamine oxygen, the N–O group, and the neighboring carbonyl functionality. Use these connectivity roles to map corresponding analysis sites.
2. For the carbonyl-functionality question, compare the local carbon/oxygen charges and C–O bonding descriptors together with the supplied electrochemical and reaction observations. Keep each descriptor’s definition consistent across substrates.
3. For the methyl/butyl Weinreb comparison, examine the relative arrangement of N–O and C=O, including the proposed five-membered organization and distal conformations. Compare conformer energies and where spin is localized. This analysis tests the proposed electronic/conformational explanation; it does not calculate a HAT barrier.
4. For primary versus secondary ketones, compare corresponding C–O polarization/bonding and the local geometry. Retain the different experimental solvents as a limitation on direct causal attribution.
5. Combine the three comparisons. If a descriptor does not support the proposed explanation, check whether the compared species/conformers and descriptor definitions correspond, then report the actual limitation. Do not turn an orbital-energy or occupancy column into a dissociation/activation energy, or infer subsequent chemistry solely from spin localization.

## 5. Validation and troubleshooting

Check graph identity, charge/multiplicity, SCF convergence, spin contamination and geometry convergence. Minima should have no genuine imaginary mode; inspect suspicious low modes and refine the optimization before using a thermal correction. If distinct starting conformers collapse to the same minimum, record that outcome without inferring global absence of another family. Compare total charge and spin sums against the intended state.

For convergence problems, first check the graph and state, then improve numerical controls or starting orbitals without silently changing the physical method. Preserve failed attempts. Orbital energies, bond occupancies, dissociation energies and activation barriers are different quantities; do not treat a negative orbital-energy descriptor as a bond-breaking energy. No unique bond-energy descriptor is required when its definition is unavailable.

## 6. Analysis

For conformer i, use G_i(solution) = E_i(SMD) + [G_i(gas, harmonic) − E_i(gas)]. Compare conformers of the same composition by ΔG_ij = G_i − G_j. If populations are useful, state the sampled ensemble and use p_i = exp(−ΔG_i/RT)/Σ_j exp(−ΔG_j/RT); an incomplete ensemble limits this estimate. Do not compare raw total energies across different molecular formulas as a stability ranking.

Organize the report around the original three questions, with numerical structural/electronic support and conformer comparisons where used. Distinguish isolated from crude-NMR yields, reversible E1/2 from irreversible Ep/2, and nondetection from exact zero. Explain what the computed descriptors support about the observations and what they cannot establish about kinetics, exact yields or subsequent decomposition.
