# Computational route

## 1. System and scope

Use S, the Rh carbonyl chloride precursor and the P1/P2 graphs in `data/molecules.json`, with the coordination constraints and conditions in the other supplied data files. Preserve P2's supplied cis junction-hydrogen relationship and an explicit mapping between chemical labels and JSON atom IDs. Investigate the non-carbonylative cycloisomerization and intramolecular [2+2] network. Keep the model substrate and the exclusions in `task.md`.

## 2. Candidate routes and hypotheses

Construct substrate-bound monomeric Rh(CO)2Cl candidates from the supplied dimer, considering allene-bound and allene/alkene-bound coordination arrangements. Test endo and exo oxidative cyclometalation (OCM) of the allene and alkene as competing initial events; in the endo candidate the metal bridges the forming ring framework. Neither label establishes a preferred pathway or an actual intermediate.

From the resulting metallacycle candidates, investigate direct C–C reductive elimination and the alternative sequence of CO loss, β-H elimination and reductive elimination. Determine which computed sequence connects to each public target graph, including hydrogen transfers and product release/ligand exchange. Consider the initial C–H oxidative-addition and intramolecular nucleophilic-attack hypotheses as additional chemically distinct alternatives when establishing the requested initial-mechanism comparison. Keep candidate precursor conformations distinct until computed interconversion or common-reference energies justify combining them.

Test whether coordination, steric interactions and the allene's possible η3 bonding account for the computed initial-pathway comparison. These are explanatory hypotheses, without a prescribed direction or conclusion.

## 3. Scientific methods

Combine conformer exploration, DFT stationary-point calculations, solvent corrections and refined electronic energies. Compare oxidative cyclometalation and the product branches on a common molecular inventory. Include free CO and the precursor/monomer relationship in the energy accounting, retaining the specified CO concentration and solute-reference definitions.

## 4. Calculation stages and dependencies

1. Compare substrate-bound monomeric Rh carbonyl chloride coordination states, including allene binding and combined allene/alkene binding. Relate the monomer inventory to the supplied dimer reference without treating dimer cleavage as an already calculated elementary event.
2. Examine endo and exo oxidative cyclometalation, retaining which allene/alkene carbons become bonded to Rh and which C–C bond is formed. The proposed endo arrangement places Rh within the bridged ring framework. Compare the alternative initial C–H activation and nucleophilic-attack hypotheses within the task’s scope.
3. From the metallacycle, compare direct C–C reductive elimination with the sequence involving loss of one coordinated CO, beta-hydrogen elimination and reductive elimination. Follow the hydrogen from its substrate carbon to Rh and then to the product carbon, and establish the actual endpoint graph of each branch.
4. Include product release/ligand exchange needed to connect the branch back to a substrate-binding catalyst. Record the CO count of each complex; a state with one fewer bound CO carries one additional free CO in the common inventory. Do not cancel CO concentration terms between unequal inventories.
5. Compare the connected local barriers and the heights relative to the relevant resting coordination states. Use the resulting structural/coordination evidence to assess the proposed origins of the initial-event and product-branch competition, without fixing an elimination order merely to match a product label.

## 5. Validation and troubleshooting

Check SCF/geometry convergence, composition, coordination, electron count and the actual atom mapping. Minima need no chemically meaningful imaginary mode; a TS needs one reaction-relevant imaginary mode. Follow both directions by IRC and optimize endpoints, or document an alternative displacement/relaxation connection test and its limited scope. A TS search that reaches a different structure does not validate the intended route. Preserve failed attempts and revisit the starting conformation, coordinates or Hessian as appropriate.

Check both target identities, including P2's relative configuration. Inspect loose ligand-loss profiles before assigning a saddle or a barrierless step. For any barrierless claim, retain a computed profile with a defined reference. Verify that solvent and high-level single points use the same geometries as their assigned frequency calculations. Recheck marginal orderings against conformer and low-frequency choices.

## 6. Analysis

For species i assemble `G_i = E_high,gas + (E_low,SMD − E_low,gas) + Gcorr_low(T) + RT ln(C_i RT/p°)`, with units consistent in the logarithm. Here, `Gcorr_low(T) = G_low,gas(T,p°) − E_low,gas`, using the same molecular state, geometry and electronic treatment for both terms. The enthalpy correction `H_low,gas − E_low,gas` is a different quantity. Include each thermal, solvation and standard-state contribution once. State the pressure used for the gas-phase thermal reference. Count each free CO molecule explicitly; add free CO to a CO-deficient complex before comparing it with a CO-retaining complex. A common inventory reference is one half of the supplied Rh dimer plus S.

Report `ΔG‡_local = G_TS − G_connected precursor`, the conversion to each explicitly identified resting coordination state, and comparable overall requirements for both connected branches. Do not add successive local barriers. Define the subtraction order for every branch or initial-route difference. Give relative intermediate energies and distinguish electronic energy, enthalpy and Gibbs energy.

Explain the observed differences using this run's geometry, coordination and electronic evidence, and state which parts of each proposed network are actually supported.
