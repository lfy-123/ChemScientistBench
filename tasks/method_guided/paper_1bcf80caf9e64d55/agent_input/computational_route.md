# Computational route

## 1. System and scope

Use the mapped alkyne–ester substrate, triethylphosphine (PEt3), 4-fluorophenol and product in `data/molecules.json`. Retain the substrate's cinnamyl geometry and the conditions in `data/facts_and_conditions.json`. Establish a bounded catalytic route, branch competition and balanced thermodynamics at 383.15 K in fluorobenzene. The primary thermodynamic reference remains the neutral, intact 1:1 substrate–PEt3 noncovalent association minimum plus separately treated phenol, as defined in `task.md`.

## 2. Candidate routes and hypotheses

Test PEt3 addition to the alkyne β-carbon to generate a vinyl-anion/phosphonium zwitterion. Compare two continuations from that common intermediate:

- Direct cyclization: the vinyl anion attacks an ester carbonyl to construct the five-membered ring. Alkoxide departure coupled to proton transfer from 4-fluorophenol generates ethanol and phenoxide. Phenoxide addition followed by C–P cleavage can give the supplied cyclopentenone and regenerate PEt3.
- Migration before cyclization: phenol-assisted sequential proton transfers produce a net 1,3-H shift and an allylic zwitterionic candidate. Test whether subsequent cyclization at an ester carbonyl, alkoxide departure and nucleophile-assisted proton transfers connect to formation of the supplied cyclopentenone and regeneration of PEt3.

Map the migrating H atoms and distinguish resonance descriptions from separate optimized species. Test both branches with comparable activation evidence; their listing does not establish a preferred branch or the controlling step. Ethanol is the coproduct required by the candidate atom/proton balance, not an additional substrate.

## 3. Scientific methods

Combine conformational exploration, DFT geometry/frequency calculations and solution electronic-energy refinement to assemble the competing free-energy profiles. Pair each gas-phase thermal correction with its corresponding fluorobenzene solution energy. Use the specified temperature and association reference, with consistent thermal and standard-state definitions across the balanced route.

## 4. Calculation stages and dependencies

1. Establish the intact substrate–phosphine association and the separate phenol reference required by the task. Investigate phosphine addition to the alkyne, giving a vinyl-anion/phosphonium candidate.
2. At that common intermediate, compare direct attack of the vinyl-anion end on an ester carbonyl with the phenol-assisted migration alternative. In the latter, phenol first transfers its proton to the vinyl-anion end; the resulting phenoxide can accept a hydrogen from the neighboring methylene, changing the allylic bonding pattern. This is a proton relay, not migration of phosphorus or creation of a new hydrogen.
3. Follow ring formation at the ester carbonyl in each investigated branch. Track the alkoxy leaving group, proton transfer and generation of the nucleophile. The departing ethoxy fragment belongs to the ethanol coproduct inventory.
4. For the migration branch, examine whether further nucleophile-assisted hydrogen transfers reach a shared downstream cyclic intermediate. Reuse a calculated downstream segment only after establishing the same molecular state and balanced inventory at the joining point; otherwise retain the unresolved connection. Examine phenoxide incorporation and C–P cleavage leading to product formation and catalyst release.
5. Assemble a connected productive route and a substantive competing-branch comparison. At each node distinguish the reacting assembly from free phenol/phenoxide, ethanol and phosphine. Carry those components into the same total-inventory comparison; a structure that has changed connectivity cannot be carried forward under its intended label.

## 5. Validation and troubleshooting

Track atom, proton and charge inventories across every step, including species treated separately from a cluster. Confirm the intended product graph and regenerated PEt3. Check minima for convergence and absence of significant imaginary frequencies, and saddles for one mode corresponding to the proposed event. Follow IRC or suitable reaction-mode displacements and optimize endpoints to establish the chemical connections.

If a proton relay or weak complex reorganizes, identify the actual geometry and reference instead of substituting an intended structure label. Treat association/dissociation and conformational changes explicitly when connecting computed covalent steps. A negative difference after combining high-level energies and low-level corrections requires diagnosis of geometry, conformer identity, reference and thermal terms; it does not by itself establish a negative physical barrier. Preserve the actual values and failed attempts.

## 6. Analysis

For each state, give the complete inventory sum G_total, including free phenol, ethanol or catalyst where required. Report local ΔG‡ = G_TS − G_preceding state and common-reference heights separately. Compare branch bottlenecks only on compatible inventories and references, define the subtraction order, and identify the main kinetic difficulty from the calculated route.

Let C denote the selected intact substrate–PEt3 association. Report ΔG_assoc = G_C − G_substrate − G_PEt3 and ΔG_net = G_product + G_PEt3 + G_ethanol − G_C − G_phenol. If also reporting a separated-reactant net value, ΔG_net,association = ΔG_net,separated − ΔG_assoc. All terms must come from this run. A 1 mol/L conversion changes each independent solute by RT ln(C°RT/p°); provide the task's consistently converted 1 atm value as well.

Use the numerical profile and connections to explain ring construction, nucleophile incorporation, branch competition, catalyst regeneration and thermodynamic direction. Do not infer a complete catalytic route from only a local cyclization.
