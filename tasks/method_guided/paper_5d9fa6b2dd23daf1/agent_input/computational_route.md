# Computational route

## 1. System and scope

Use both E-alkenyl substrates, adamantan-1-ol, TfOH, HFIP and the supplied trans product identities in `data/molecules.json` and `data/facts_and_conditions.json`. Retain explicit atom mapping and the original scope: connected local product formation, the acid/sulfonamide kinetic comparison and two balanced net reaction free energies. The 293.15 K comparison temperature is a model convention, not an exact interpretation of experimental room temperature.

## 2. Candidate routes and hypotheses

Test TfOH-assisted conversion of adamantan-1-ol (AdOH) and HFIP to an adamantyl HFIP ether with water release, followed by ether ionization to Ad+ with HFIP release. Investigate electrophilic C–C formation between Ad+ and each alkene coupled to intramolecular O or N capture, followed by deprotonation. The local bond-forming candidates retain the substrate's acidic O–H or N–H proton and have total charge +1; construct and validate the trans connection against the public target graph.

The starting local cyclization model contains Ad+ and the substrate without explicit triflate or HFIP. Treat the omitted species as defined inventory components, not missing atoms in a whole-reaction energy comparison. Test whether a coupled bond-forming event connects the appropriate precursor and protonated product; do not assume concertedness solely from the proposed mechanism.

For either substrate X, use this balanced inventory at each stage:

| Stage | Inventory |
|---|---|
| Initial | AdOH + X + TfOH + HFIP |
| Ether | Ad–O–CH(CF3)2 + X + H2O + TfOH |
| Ionized | Ad+ + X + OTf− + H2O + HFIP |
| Local cyclization | [Ad+X]+ + OTf− + H2O + HFIP, with the substrate proton retained |
| Final | Neutral product + TfOH + H2O + HFIP |

These are candidate states and bookkeeping definitions, not established intermediates or energy orderings.

## 3. Scientific methods

Characterize ether formation/ionization and the two local cyclizations using DFT stationary points and refined solution energies in the HFIP environment. Assemble free energies from matched structures and thermal corrections under a consistent environmental treatment. Balance acid, water and solvent components across stages.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Common species | Public AdOH, TfOH, HFIP and candidate ether/cation inventory | Construct and characterize the common constituents, including water and triflate; evaluate activation-species thermodynamics. | Valid species and balanced reference components |
| Substrate models | Both public E-substrates | Optimize conformations with the acidic proton retained; prepare mapped Ad+/substrate arrangements. | Comparable local precursors |
| Bond formation and release | Local precursor candidates | Search each C–C/intramolecular-capture event, validate its connections and trans identity, and account for deprotonation to the neutral product. | Connected local profiles and separate product minima |
| Energies | Qualified geometries and their own frequencies | Obtain solution-refined energies and assemble all inventory energies. | Local barriers, profile heights and net reaction Gibbs energies |
| Comparison | Both profiles under the same conventions | Compare the corresponding local activation requirements and interpret the separate thermodynamic quantities. | Original four scientific results |

## 5. Validation and troubleshooting

Check convergence, chemical identity, proton location, atom balance and charge/multiplicity. Minima require appropriate force convergence and no meaningful imaginary modes; a TS requires one relevant mode involving the intended bond changes. Follow the mode/IRC toward both sides and optimize endpoints, or retain equivalent local connection evidence. Verify trans stereochemistry from the actual product structures.

For loose encounter complexes, distinguish a connected geometric arrangement from a qualified thermochemical minimum. If relaxation separates fragments, use independently qualified fragment free energies for a clearly defined separated reference rather than a nonconverged supermolecule. Label electronic, thermal and solution contributions, and verify identical geometries for paired stages. Retain failed candidates; a missing saddle does not establish a barrierless pathway. Any barrierless claim needs a computed profile and reference.

## 6. Analysis

Assemble `G_i = E_refined,solution + Gcorr_geometry` under the stated thermal convention. Here, `Gcorr_geometry = G_geometry(T,p°) − E_geometry`, using the same molecular state, geometry and electronic treatment for both terms. The enthalpy correction `H_geometry − E_geometry` is a different quantity. Include each thermal and standard-state contribution once. For the separated local reference, `ΔG‡_local,X = G_TS,X − G_Ad+ − G_X`; if a bound precursor is used instead, report its association offset and convert both substrate comparisons to a compatible reference. Define the subtraction order for `ΔΔG‡`.

For each full profile, sum all components in its inventory before subtracting the initial inventory. For the net transformation, `ΔG_rxn,X = G_product + G_H2O − G_AdOH − G_X`, after explicitly showing cancellation of regenerated TfOH and HFIP. Compute this separately for the acid and sulfonamide. A cation-generation reaction free energy is not its activation barrier, and a charged local TS energy is not the height above the neutral alcohol-based starting inventory.

Report the two connected routes, both local bond-forming events, the kinetic comparison and both net reaction energies with native evidence. Judge what the computed differences support about reactivity; do not infer exact yields, a robust ranking from marginal product energies, or uncomputed cis/terminal-alkene pathways.
