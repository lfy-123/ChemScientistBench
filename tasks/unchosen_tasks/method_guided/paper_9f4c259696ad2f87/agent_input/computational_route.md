# Computational route

## 1. System and scope

Use the complete PXX1, PXX2 and B(C6F5)3 graphs in `data/objects.json` and the solution observations in `data/observations.json`. The primary models are free PXX1/PXX2, PXX1·A, PXX2·A and PXX2·A2, with A the full neutral acid. All start as neutral singlets. An acid-added experimental label does not assign an adduct stoichiometry.

## 2. Candidate routes and hypotheses

Construct carbonyl-O/Lewis-acid association candidates and chemically admissible alternative O-site/approach geometries; do not preassign a preferred site. For PXX2 examine mono-acid sites and bis-acid arrangements, including one acid near each carbonyl. Use a finite screening set to test association geometry, charge redistribution and optical response.

Test whether the spectra and stepwise thermodynamics can distinguish occupancy. No relative stability, spectral similarity, coexisting population or association-constant relationship is provided.

## 3. Methods and conventions

| Stage | Primary method and conditions | Basis |
|---|---|---|
| Association screening | CREST/GFN-FF noncovalent conformer screening with a 7 kcal/mol preliminary window; preserve the full acid/chromophore inventory | Published adduct-specific search route |
| Geometry/frequencies | Gaussian B3LYP-D3BJ/6-31G(d), PCM dichloromethane | Published adduct-specific method |
| Refined electronic energies and optics | B3LYP-D3BJ/6-311G(d), same medium; begin with 20 singlet TD roots and extend as needed for the relevant band | Published adduct method family; common refinement use is a benchmark convention |
| Solvent response | Equilibrium PCM for ground states; IEFPCM nonequilibrium response for vertical absorption | Explicit benchmark choice where the detailed response option is not settled |
| Association free energies | Refined electronic energy plus each geometry-level harmonic RRHO correction at 298.15 K, converted once from 1 atm to 1 M | Benchmark common thermal/standard-state convention |
| Spectral discrimination | One Gaussian energy broadening with σ=0.10 eV and oscillator-strength weighting for all compositions | Benchmark comparison definition |

Use the same 5D/7F basis representation, solvent data and convergence choices in each comparison. Optional width or low-frequency sensitivity tests should address an actual inference, not tune agreement. The primary route requires no new experimental titration data or externally fitted association constants.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Full model construction | Original graphs | Generate free and associated conformational/site candidates | Balanced composition/state inventory |
| Molecular relaxation | Screened candidates | Optimize, characterize and refine energies consistently | Geometries, thermal terms and wavefunctions |
| Optical response | Relevant computed structures | Obtain energies, strengths and NTO/electron-hole character | Free-to-adduct spectral changes |
| Sequential binding | PXX2, A, PXX2·A and PXX2·A2 energies | Compute the two balanced association Gibbs differences | Relative thermodynamic comparison |
| Occupancy discrimination | Mono/bis spectra and thermodynamics | Quantify spectral separation/overlap and assess what the supplied observations identify | Original identifiability conclusion |

## 5. Validation and troubleshooting

Check full ligand identity, connectivity, charge and basis/solvent definitions. Retain alternative binding geometries if they affect the comparison. Verify minima appropriately and distinguish a constrained site model from a relaxed association. Weak association modes can make harmonic entropy uncertain; report or test the relevant sensitivity consistently.

Follow corresponding low-energy band character and retain weak competing transitions. Build both broadened spectra on the same energy grid and coverage; do not normalize one differently or remove inconvenient states. A fitted or computed association free energy alone does not supply a complete solution population curve.

## 6. Analysis and reporting

Use `ΔG1=G(PXX2·A)-G(PXX2)-G(A)` and `ΔG2=G(PXX2·A2)-G(PXX2·A)-G(A)`. Define the 1 M conversion per species as `RT ln(C°RT/p°)` in consistent units, applying the reaction's stoichiometric count once. Keep any local frozen-geometry interaction energy separate from these relaxed association Gibbs energies.

For a declared common low-energy interval, form `I(E)=Σk f_k exp[-(E-Ek)^2/(2σ^2)]`; compare peak positions and normalized overlap or cosine similarity of mono/bis spectra. Document the interval and state coverage. Combine this discrimination with the computed association evidence to evaluate what can be identified, without assuming that equal-looking experimental features prove coexistence or equal binding constants. Use the unchanged submission contract.
