# Computational route

## 1. System and scope

Use the seven complete model identities and their supplied charges in `data/system.json`, `data/identities.json` and `data/molecules.json`: the neutral/N-phenyl Ni, Pd and Pt pairs and the neutral Ni-BF3 adduct. Keep the common input models; do not substitute crystallographic coordinates or enlarge the redox question into quantitative solution potentials.

## 2. Candidate routes and hypotheses

Compare meso-N modification within each metal pair and compare the metals using physically corresponding Q-band excitations. Start with closed-shell singlet candidates at the specified charges and investigate an electronic-state ambiguity if the calculated stability or state character requires it. Test whether changes in orbital mixing, polarization and local magnetic response can jointly explain the optical and redox-related observations. Treat the BF3 adduct as another optical comparison, without supplying its position in any ranking.

## 3. Scientific methods

Use solution DFT geometries and singlet TDDFT response for the optical series, with orbital analysis to match the transitions. Evaluate the separate Pd/Pt magnetic comparison using Hartree–Fock/GIAO shielding on the corresponding geometries. Keep optical, local magnetic and redox-related orbital quantities distinct, with any alternative magnetic treatment identified.

## 4. Calculation stages and dependencies

1. Establish the seven complete model structures and their electronic states, maintaining the supplied metal/substituent/charge distinctions.
2. Calculate the low-energy optical response and identify corresponding Q-band states through transition energies, strengths and orbital/transition character. Match the physical excitation across each metal or substitution comparison rather than automatically selecting the same root number.
3. For the Pd/Pt magnetic comparison, evaluate corresponding local ring probes across the macrocycle subrings. Sample corresponding positions within the macrocyclic framework, retaining their separate values and identifying the rings consistently from the public graphs. Probe construction and numerical magnetic-response settings are implementation choices.
4. Compare orbital mixing and charge/polarization information alongside the optical and local magnetic responses. Use the pattern across regions to assess a macrocycle-wide interpretation; a single local probe or an average that hides opposing responses is insufficient by itself.
5. Include the Ni–BF3 optical comparison under the same excitation definitions. Assemble the optical, magnetic and bounded redox-related account while distinguishing orbital-level interpretation from an actual electrode-potential calculation.

## 5. Validation and troubleshooting

Check full molecular identity, charge, electron count and consistent electronic descriptions for all elements, including any effective core potentials. Inspect minima and electronic stability as appropriate. Q transitions are identified by character, not automatically by S1 or the largest oscillator strength. Preserve relevant weak states and avoid silently switching the compared excitation between models.

Use the same ring-centroid definition in each magnetic pair; retain the probe coordinates generated in this run. A local NICS sign or difference is not a direct integral of total ring current. Compare charged and neutral densities in a fixed molecular frame; a change in the origin-dependent dipole of a cation alone does not establish a causal charge redistribution.

## 6. Analysis

Report corresponding transition energies and dimensionless oscillator strengths, metal/substitution differences, and the optical comparison of the Ni adduct. Define `NICS(0)=-σ_iso` at each declared ghost point. Keep the individual ring responses so that an average does not conceal conflicting local behavior.

Use the actual transition and orbital/density evidence to interpret the changes. Frontier orbital eigenvalues support a bounded redox-related account, not computed electrode potentials.
