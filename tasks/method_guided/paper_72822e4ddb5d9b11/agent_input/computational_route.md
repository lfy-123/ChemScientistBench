# Computational route

## 1. System and scope

Use `data/complex4_identity.json` and `data/problem_context.json`; construct a reasonable starting geometry from the supplied adjacency while preserving atom mapping. Keep all 165 atoms, neutral charge and 678 electrons, including both axial chlorides.

## 2. Candidate routes and hypotheses

Compare a restricted closed-shell singlet, an unrestricted broken-symmetry singlet trial and a triplet trial. Generate distinct electronic guesses rather than merely changing a label on one wavefunction. Test metal-centered and ligand-involved open-shell descriptions where consistent with this inventory.

Investigate axial Ni-Cl and equatorial Ni-C/N bonding separately. Examine whether metal d and ligand orbitals mix and whether the electronic information identifies a unique physical metal oxidation state. Formal ionic bookkeeping and a population-analysis charge are different hypotheses/representations, not interchangeable answers.

## 3. Scientific methods

Compare closed-shell singlet, open-shell singlet and triplet trials under contrasting hybrid and GGA density-functional treatments. Characterize the resulting electronic states and stationary geometries before comparing them. Analyze axial and equatorial metal–ligand channels through occupations and spatial orbital mixing, distinguishing formal-valence representations from population charges.

## 4. Calculation stages and dependencies

1. Compare closed-shell singlet, open-shell singlet and triplet descriptions of the same complete neutral complex. These are distinct electronic trials, not three labels to attach to one converged wavefunction.
2. Determine the actual converged electronic character and stationary geometry of each trial. Compare hybrid and GGA density-functional descriptions with concrete choices stated and justified. If two trials converge to the same electronic state, record that correspondence rather than retaining a fictitious extra state.
3. Resolve the metal–ligand analysis into the axial Ni–Cl channel and the equatorial Ni–C/N channels. Examine occupations and spatial metal-d/ligand contributions, including both occupied and relevant unoccupied combinations.
4. Compare how the alternative electronic descriptions affect geometry, energy and the orbital-mixing account. Use the occupied metal/ligand character to assess formal-valence interpretations without equating a population charge with a unique physical oxidation state.
5. Report which state and bonding interpretations are supported, which depend on the chosen representation, and what the calculation cannot establish.

## 5. Validation and troubleshooting

Check the input basis assignment and complete molecular identity in the native output. An unrestricted trial can change character or converge to another solution; identify the resulting spin density and occupations rather than assuming it retained its starting description. Check electronic stability, spin contamination and meaningful imaginary modes where a minimum is claimed. Reinitialize orbitals or displace an unstable geometry when warranted.

Keep total electronic energy, zero-point and thermal corrections separate; choose one consistently defined state comparison and do not select corrections to obtain a desired order. A geometry, multiplicity label, atomic charge or formal ligand count alone cannot establish the electronic ground state or physical oxidation state.

## 6. Analysis

Report quantitative state differences with references and units, including actual convergences and the scope of the state search. Explain axial and equatorial bonding using separately mapped orbital/density evidence.

For formal bookkeeping use total molecular charge equal to the sum of assigned metal and ligand formal charges, with the organic fragment's assignment justified from its bonding representation. Then compare the limitations of that formal description with computed occupations, spin and charge partitions.
