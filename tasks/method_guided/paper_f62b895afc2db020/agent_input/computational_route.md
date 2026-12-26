# Computational route

## 1. System and scope

Use substrate S, thioxanthone, DMSO and the irradiation conditions in `data/molecules.json` and `data/facts_and_conditions.json`. Preserve the supplied molecular graph and both unranked product candidates, P_cis and P_trans. The product skeleton is known; its favored relative configuration remains to be predicted. Study state access, the local skeletal rearrangement and conditional formation selectivity without adding exact dr, yield or intersystem-crossing rates.

## 2. Candidate routes and hypotheses

Construct singlet ground states and candidate triplet states of the sensitizer and substrate. For S, consider alkene-localized and carbonyl-localized triplet character; compute and identify these states before deciding whether sensitization is energetically compatible. A photon energy alone does not establish a particular reactive state.

Test a triplet radical-addition route: alkene excitation followed by 5-exo-trig addition to the ketone carbonyl, a bicyclic diradical, cleavage of an original-ring C–C bond and a ring-expanded diradical. Map the skeletal bond changes to S and the supplied product graph. Consider the competing local 1,5-H-transfer possibility when needed to assess a contrary route from the same reactive state; this is not a requirement to build a full side-reaction network.

From relevant ring-expanded conformers, construct both cis-related and trans-related ring-closure arrangements. Investigate singlet/triplet crossing regions and closure on the appropriate surface. Do not assume one triplet localization, one closure arrangement or one surface is the only viable route. Establish how the selectivity precursor is reached from the skeletal sequence.

## 3. Scientific methods

Combine conformer exploration, solution DFT stationary points, refined electronic energies and quasi-harmonic thermochemistry. Evaluate triplet skeletal rearrangement and singlet/triplet crossing regions associated with closure. Keep stationary-point free energies and crossing electronic energies distinct, and use computed sensitizer/substrate state energies for the access comparison.

## 4. Calculation stages and dependencies

1. Compare sensitizer/substrate state access, distinguishing candidate alkene-localized and carbonyl-localized triplet character. Identify the calculated states from their electronic character; listing a triplet candidate does not establish that energy transfer populates it.
2. Examine the triplet radical-addition sequence: addition of the terminal alkene carbon to the ketone carbonyl carbon gives a bicyclic diradical candidate. In the public S atom namespace this is C8–C18 formation, with the alkene/carbonyl bonding reorganized accordingly.
3. Follow cleavage of the original ring bond between the carbonyl carbon and the substituted ring carbon, C18–C5 in S, with carbonyl reformation. This gives the ring-expanded diradical candidate. Keep the local competing hydrogen-transfer hypothesis distinct from this skeletal route.
4. From that connected ring-expanded precursor, compare both cis-related and trans-related closure arrangements. The closing radical–radical bond is C5–C7 in the S namespace. Investigate the singlet/triplet crossing regions and resulting closure/product connections for both arrangements; the product molecules have their own atom namespaces.
5. Assemble a state-resolved account of access, addition, cleavage and closure. Compare crossing/formation evidence separately from product stability, and identify any unestablished connection or electronic-state assumption.

## 5. Validation and troubleshooting

Check connectivity, atom mapping, charge/multiplicity and spin character at every stage. A triplet SCF solution may localize differently from the intended excitation; inspect spin densities/orbitals and track the state through a scan or pathway. Check SCF and geometry convergence and spin contamination. Ordinary minima should have no genuine imaginary mode; ordinary transition states need one relevant mode and connected endpoints.

A crossing is not certified by an ordinary one-imaginary-frequency criterion. Verify the two-surface energy gap, the crossing optimization's projected-gradient/stationarity conditions and the relationship to the precursor and closure. A high-level single point at a lower-level crossing geometry need not remain degenerate; report both energies without calling it a reoptimized high-level crossing. If the intended state collapses, reconsider the initial orbital/state guess and document the actual state reached. Do not infer an ISC rate from a crossing energy alone.

## 6. Analysis

Define a vertical triplet gap at the singlet geometry as E_T(R_S) − E_S(R_S); an adiabatic electronic gap is E_T(R_T) − E_S(R_S). Use matching definitions for sensitizer and substrate. State separately any thermal corrections and explain how the comparison bears on energy transfer under the supplied conditions.

For ordinary stationary points, use G_i = E_i(large basis) + [G_i(small basis, quasi-harmonic) − E_i(small basis)]. Quote local activation requirements from the connected state on the specified surface. For cis/trans closure, use the same precursor and same type of quantity: ΔΔE = (E_trans − E_precursor) − (E_cis − E_precursor), or an explicitly justified Gibbs analogue. Crossing electronic energies cannot be silently mixed with thermal Gibbs barriers.

Give the computed product-stability difference separately. Base the formation prediction on matched crossing/closure evidence and its connection to the skeletal route, not on product stability alone. State whether the preference is conditional on a local conformer or state and reconcile contradictory computed paths.
