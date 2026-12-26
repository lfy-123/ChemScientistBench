# Computational route

## 1. System and scope

Use S, MeOH, TMSCl and the three unranked neutral-product graphs in `data/molecules.json`, with `data/facts_and_conditions.json` and `data/README.md`. Study the methanol-functionalization stage of the prepared siloxy cyclopropene in DCM. The supplied conditions are MeOH 3.0 equiv and TMSCl 5 mol % at unspecified room temperature; declare the computational temperature used. Define a consistent acid reference for the channel comparisons.

## 2. Candidate routes and hypotheses

Use the proposed acid activation of the siloxy cyclopropene to define the local cyclopropenium/methanol model, then investigate methanol attack at each of the three ring carbons. In S’s atom namespace, C5 bears CF2H, C9 bears phenyl and C16 bears H; methanol-O attachment at these sites gives the P2, P1 and P3 connectivity candidates, respectively. Keep incoming methanol, substrate and product atom namespaces distinct.

Compare the local cation/methanol attack channels and the neutral products. Follow protonation state and the fate of the departing substrate-derived silicon/oxygen fragment when connecting that local model to the original reactant. The substrate contains PhSiMe2, whereas the additive contains Me3Si; they are not interchangeable fragments.

Consider HCl generation from MeOH/TMSCl and protonation of the substrate siloxy oxygen as the proposed activation chemistry. Candidate access to the cyclopropenium ion includes loss of PhMe2SiOH, or methanol exchange at silicon to give the cyclopropenol and PhMe2SiOMe followed by acid-promoted water loss. Use these candidates to define the chemical relationship and balanced acid/proton and silicon-fragment inventories between S and the local capture model. Keep proposed upstream connections distinct from calculated pathways.

Test O–H···F contacts, steric contacts and product conjugation as explanations of the computed differences. Preserve complete atom/charge accounting across the investigated connections.

## 3. Scientific methods

Determine solution DFT stationary points and free energies for the three cyclopropenium/methanol attack channels. Establish the local capture connections and compare their formation energies on compatible references. Calculate neutral-product stability independently, keeping charged capture states and neutral products on their respective balanced references.

## 4. Calculation stages and dependencies

1. Establish the original reactant and the proposed local cyclopropenium/methanol composition. Define how the local model relates to the supplied reactant and acid conditions, with balanced proton, counterion and silicon/oxygen inventories. If an absolute barrier from the initial S is claimed, support the preceding connections and reference offsets needed for that claim; local transition-state differences alone do not establish that absolute barrier.
2. Compare methanol attack at all three mapped positions from compatible precursor inventories. Establish each local C–O capture connection with reaction-mode, endpoint or equivalent evidence, and map the protonated endpoints to the corresponding neutral products with explicit proton accounting.
3. Independently characterize the three neutral products and compare their free energies. Product stability and formation barriers answer different parts of the question.
4. Assess the interaction/conjugation explanations using this run’s structures and electronic evidence, then combine formation and stability comparisons with the limitations of the activation model. The upstream photochemistry and a complete acid-exchange network are not added to the task.

## 5. Validation and troubleshooting

Verify ring connectivity, substituents, hydrogens and charge after optimization. Minima require no genuine imaginary modes; a claimed attack saddle requires one relevant C–O-forming mode plus endpoint or equivalent connection evidence. Use IRC or justified displaced-structure/path relaxation where needed to identify the actual connection. A constrained scan maximum must be refined before calling it a saddle; a barrierless assignment requires a computed profile with a defined precursor.

Do not subtract a charged attack energy from a neutral product energy with missing protons or components. A close O–H···F contact is geometric evidence, not by itself a causal interaction energy. Test whether conformational alternatives or soft-mode treatment materially affect a comparison. Preserve failed candidates and distinguish local channel evidence from a fully established activation/neutralization mechanism.

Check the substrate-derived silicon/oxygen and proton inventories in the model actually used. If a candidate dissociates or rearranges, identify the actual endpoint rather than retaining its intended name. A reservoir equation defines an energy-accounting model, not evidence of an elementary pathway.

Bind each reported energy to the actual converged geometry, electronic state and thermochemical output used for that comparison. Use the complete total energy of the stated method, including each dispersion and thermal contribution exactly once. Recompute the final signed differences from those selected records rather than from intermediate optimization samples.

## 6. Analysis

For channel j, report `DeltaG_dagger_j = G(TS_j) - G(R_j)` with a physically connected precursor and compatible complete inventory. Define any association/activation offsets used to relate it to the original S reference. Differences between same-inventory local saddles are not automatically absolute barriers from S.

Use balanced sums for any extended profile, stating the fate of the substrate-derived silicon fragment, proton and counterion components. The choice of that additional reference model belongs to the agent; a balanced reaction equation does not prove an activation saddle or actual acid activity.

Report the requested formation differences and, independently, the neutral-product differences/order. Combine the two to discuss possible redistribution without equating endpoint thermodynamics with exchange rates, time courses or exact yields.
