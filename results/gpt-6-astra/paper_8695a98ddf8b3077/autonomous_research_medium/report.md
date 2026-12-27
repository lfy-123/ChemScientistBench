# Emission response of 5-methoxyflavone

The calculations support an environment-sensitive, multi-state account for the neutral molecule and a distinct protonated species for the acidic response. In the bare neutral B3LYP/TDA model, the lowest singlet is a carbonyl n→π* state with negligible oscillator strength; the next state is bright and predominantly π→π*. Water dielectric screening alone does not make the bare lowest state bright. In a one-water cluster, however, B3LYP reverses the first two states. Relaxing bright and weak states separately produces two different hydrated minima: the bright structure has a shorter carbonyl–water hydrogen bond and nearly planar carbonyl region, while the weak state puckers more and has a longer contact. The verified bright minimum emits at 420.7 nm with f = 0.0651; the dark minimum has f = 1.36×10⁻⁵. This provides a calculated local structural mechanism that is consistent with the observed increase in protic media and the 420 nm neutral-like film band.

The hydrated state ordering is method sensitive. CAM-B3LYP with matched equilibrium solvent response at the hydrated S0 geometry also makes the lowest state bright; a prior nonequilibrium CAM calculation made it nearly dark. The one-water B3LYP reversal is therefore useful evidence for hydrogen-bond-sensitive state mixing and relaxation, but is not a functional-independent state ordering. The two-water ground geometry and vertical spectra were calculated, but its excited-state calculations did not complete and are not used to support a conclusion.

All three oxygen-protonation starting models converged to carbonyl protonation. At B3LYP/TDA, the relaxed cation bright transition is at 476.4 nm with f = 0.0739, a plausible molecular analogue for the approximately 500 nm acidic-film band. The 420 nm band is consistent with emission from neutral-like chromophore. Rigid phenyl twisting alone shifts the calculated cation transition by only 24 nm over 0–90°, so it does not explain the red band. CAM-B3LYP transitions at matched CPCMEQ conditions differ substantially, so the calculated cation wavelength is qualitative and method dependent.

The contrasting solution and film observations can be reconciled if protonated chromophores in acidic solution access efficient nonradiative relaxation, while hydrogen bonding and restricted local motion in PVA stabilize a radiative cation geometry. The finite calculations establish that such species and local structures are spectrally plausible. They do not establish the proposed efficiency difference, polymer structure, proton activity in the solid, or film morphology.

## Methods and evidence

RDKit 2025.09.5 generated starting conformers. ORCA 6.1.1 was used for B3LYP-D3BJ/def2-SVP RIJCOSX TightSCF CPCM(water) optimizations, TD-TDA spectra, excited-state optimizations and numerical frequencies. Charge and singlet multiplicity were explicit. Excited-state optimizations used CPCMEQ equilibrium solvent response (ORCA default for gradients); vertical checks explicitly varied CPCMEQ as documented. Selected CAM-B3LYP and def2-TZVP calculations assessed method sensitivity. Managed core-runtime analysis calculated Lowdin MO populations, geometry descriptors, energy differences and summaries. No thermal corrections or fixed temperature were used.

For the bare molecule in vacuum, B3LYP/TDA gives S1 = 3.588 eV, f = 0.000300 and S2 = 3.777 eV, f = 0.1186. In water continuum, the bare values are 3.273 eV, f = 0.0000527 and 3.893 eV, f = 0.07996. The occupied donor orbital of the weak state has 0.643 carbonyl-oxygen Lowdin population. The one-water B3LYP vertical states are S1 = 3.705 eV, f = 0.1265 and S2 = 3.762 eV, f = 0.00171. The refined bright excited-state Hessian has no imaginary frequencies; its lowest real mode is 16.38 cm⁻¹.

For acid, the balanced electronic reaction considered was

`5-methoxyflavone + H3O+ -> 5-methoxyflavone-H+···H2O`

Using separately optimized species in CPCM water, E(products) = −918.371827 Eh and E(reactants) = E(neutral chromophore) + E(hydronium) = −918.322477 Eh, so ΔE = E(products) − E(reactants) = −0.0493498 Eh = −129.57 kJ mol⁻¹. This electronic comparison includes product association and lacks zero-point, thermal, entropy and standard-state corrections; it is not a pKa or solution free energy.

Native calculation logs, structures and managed analysis outputs are indexed in `report/results.json`. The original bare dark-state optimization failed because ORCA native B3LYP lacked a required derivative; a documented LibXC B3LYP calculation was then used. The original one-water bright geometry had a small negative mode; two opposite displacements and tighter reoptimization reached the same bright minimum, and a refined frequency calculation verified it as a minimum.

## Unresolved questions

No fluorescence yields, lifetimes, decay rates, proton-transfer trajectories, conical intersections, bulk polymer model, polymer morphology or solid-state pH were calculated. A converged excited-state minimum establishes a possible relaxed state, not emission efficiency. The exact acid-band wavelength and the role of state ordering remain sensitive to functional, basis, solvent response and microscopic environment.
