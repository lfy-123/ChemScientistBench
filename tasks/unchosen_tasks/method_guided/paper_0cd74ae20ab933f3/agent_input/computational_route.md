# Computational route

## 1. System and scope

Use the three full neutral dimers in `data/molecular_identities.json`, the context in `data/problem_context.json`, and the existing 300 K comparison in `data/spin_population_observations.json`. Preserve four carboxylate bridges and two axial ligands in every member. The molecular exchange and finite population comparison do not require a lattice model or a temperature-dependent thermochromic simulation.

## 2. Candidate routes and hypotheses

Construct H, Me and OMe members with the same paddlewheel connectivity. Optimize a high-spin triplet structure separately for each member and use that member's geometry as the common reference for its coupled singlet/triplet calculation. The common reference is within a member; the three substituted molecules are not forced onto one fixed nuclear backbone. This is a geometry model to assess, not an assignment of the ground state. Test whether changes in axial-ligand/core electronic mixing account for differences in exchange; retain competing geometric and electronic explanations when they cannot be separated.

Calculate both physical singlet-like and triplet-like spin-flip solutions. Identify them by spin and electronic character rather than by their root number or their position in an energy-sorted list.

## 3. Scientific methods

Use each member's own optimized triplet geometry as an approximation to its equilibrium structure and calculate coupled-state energies with multicollinear spin-flip response. Distinguish SF-TDA from full SF-TDDFT and identify the approximation used for the gaps and NTO/electronic analysis. In either response, identify the matched physical singlet and triplet solutions rather than substituting the reference triplet determinant. Combine orbital/transition analysis with the specified two-level population model.

## 4. Calculation stages and dependencies

1. Establish a representative optimized triplet structure for each of H, Me and OMe, then retain each member's geometry for its matched state comparison. Preserve the carboxylate bridges and axial ligands.
2. At each geometry obtain the high-spin reference and the spin-flip excited-state description. Identify the physical singlet-like and triplet-like solutions from their spin and electronic character. The calculation must distinguish a response state from the underlying reference determinant; comparing a singlet response energy to the unexamined reference triplet is not the state-pair definition.
3. Obtain the exchange constant from the two matched physical-state energies, then compare the two specified substitution changes. If state identity or numerical resolution is unresolved, that uncertainty belongs to the exchange comparison.
4. Examine the orbital/transition character of the coupled states, including the metal-core and axial-ligand contributions. Use this evidence to assess how axial substitution affects coupling without assuming a fixed root index or an electronic trend.
5. Apply the shared two-level population model to this run’s exchange values and compare the supplied observations at the stated temperature. Keep the finite molecular/population interpretation separate from a lattice or full thermochromic simulation.

## 5. Validation and troubleshooting

Verify charge, atom inventory and coordination before comparing states. Check SCF stability, spin contamination, response residuals and state identity; distinguish a physical solution from spin contamination, root switching or an unconverged eigenpair. Tighten convergence or expand the root space when the quantities being compared are not numerically resolved. Characterize a claimed minimum appropriately; an optimized geometry without adequate vibrational evidence should retain that limitation.

Use equivalent settings across all members. A response residual or a change between two approximations is a conditional sensitivity measure, not a bound on all geometry and functional errors. Preserve failed calculations and diagnose them without replacing missing state evidence by the supplied experimental ordering.

## 6. Analysis

Convert `J=E(S)-E(T)` to cm^-1 consistently. Report `J(Me)-J(H)` and `J(OMe)-J(Me)` with the evidence supporting their resolution. For a wavenumber J, use `x=3 exp(h c J/(kB T))`, `pT=x/(1+x)` and `pS=1-pT`, with matching length units for c and J. Calculate model-minus-observation differences in percentage points and state which differences are physically interpretable.

Connect the state-resolved electronic evidence to the exchange and population comparisons. Separate what the molecular model establishes from implications for the material.

A fixed common-backbone comparison can diagnose electronic and structural contributions; it does not replace the final comparison among the three representative molecular structures.
