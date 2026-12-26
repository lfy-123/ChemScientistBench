# Computational route

## 1. System and scope

Use the complete probe graph, its E linker and bromide counterion in `data/system.json` and `data/molecules.json`. Keep the separate bisulfite, peroxide and viscosity comparisons. The task concerns response identities, electronic explanations and absorption; it does not request reaction barriers, quantum yields or a viscosity-dependent rate law.

## 2. Candidate routes and hypotheses

For bisulfite, construct addition candidates across the mapped linker C=C, considering the two regio-orientations rather than selecting a product by label. Transfer the bisulfite H to the complementary carbon and attach the sulfonate group to the attacked carbon with a complete valence/charge account. The +1 chromophore plus HSO3^- gives a net-neutral candidate; preserve the remaining scaffold and N substituent.

For peroxide, consider phenol/phenoxide formation by aryl-boronate oxidation and the phenoxide-mediated elimination candidate. Test N-benzyl 1,6-elimination with explicit proton and charge bookkeeping, and compare the precursor and released neutral quinoline chromophore as unranked response models. Track the removed protecting group in the molecular representation you choose.

For viscosity, characterize the intact probe's rotatable connections, torsional geometry and conjugation together with the spatial character of the relevant electronic states. Use these computed features to assess the restricted-motion interpretation of the supplied viscosity response. Where needed to distinguish the proposed explanation, compare suitable ground-state torsional configurations; a fixed torsion series, excited-state surface or kinetic model is not prescribed. Test charge-transfer/quenching interpretations for the parent and each chemical-response candidate separately. No common mechanism or state ordering is preselected.

## 3. Scientific methods

Characterize the chemically balanced bisulfite- and peroxide-response candidates and the intact probe's rotor geometry and conjugation. Calculate excitation energies, oscillator strengths and transition-density or fragment character using a consistent solvent/counterion treatment. Compare absorption bands and low-state electronic character across the candidates, then relate parent torsion/conjugation to the viscosity response. Additional ground-state torsional comparisons may be used to distinguish the proposed explanation where needed.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Candidate identities | Public mapped probe and transformation plans | Build valence-balanced bisulfite and peroxide-response alternatives | Defined models without assumed assignments |
| Molecular models | Candidate structures | Optimize relevant chromophores and characterize the intact probe's rotatable connections and torsional geometry; add ground-state torsional contrasts where needed to distinguish the explanation | Geometries for optical/electronic tests |
| Excitation coverage | Computed geometries | Calculate states through the visible-window boundary, retaining lower weak states | Energies, strengths and state character |
| Molecular interpretation | State densities and mapped fragments | Compare low-state/visible-band charge-transfer character and parent rotor effects | Tests of chemical and viscosity-response explanations |
| Integration | Spectral envelopes and electronic evidence | Relate each response separately to the supplied observations | Original three-response account |

## 5. Validation and troubleshooting

Audit the bisulfite H/S/O inventory and which linker bond changes; check that peroxide modeling has not removed unrelated scaffold atoms. Do not compare total energies of differently composed chromophores as reaction free energies. Diagnose SCF instability, root coverage and unintended connectivity changes before interpreting spectra.

Use one broadening prescription and common coverage for all spectra. S1 is not automatically the visible main band. Inspect actual transition densities, not only orbital names, and retain charge-transfer states that remain relevant. Static torsional evidence can establish a plausible conjugation/response relation but not a measured viscosity law or nonradiative rate.

## 6. Analysis

Identify the main band consistently in the supplied window using excitation energies and strengths. For a Gaussian energy envelope, `I(E)=Σk f_k exp[-(E-Ek)^2/(2σ^2)]`; use a common, declared broadening convention for all compared spectra. Report the relevant lower states and transitions outside the window as required by the original task. Compare both excitation energies and spatial electronic character.

Use this run's structures and electronic results to assess which chemical forms explain the observations and how far a common electron-transfer account applies. Keep absorption, emission observations, oscillator strength and quantum yield distinct.
