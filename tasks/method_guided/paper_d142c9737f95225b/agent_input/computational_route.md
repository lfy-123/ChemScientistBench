# Computational route

## 1. System and scope

Use the complete Me and tBu ligands, precursors, acetophenone and basic isopropanol conditions in `data/molecules.json`, `data/precursor_definitions.json` and `data/facts_and_conditions.json`. Preserve public atom mappings and coordination/stereochemical constraints. The sulfur-free HL_0 experimental NN control is distinct from a sulfur-containing ligand with an unbound thioether arm.

Compare candidate formation, alcohol binding, both transfer-hydrogenation half-reactions and face preferences. Exact solution populations, absolute experimental rates, bulk ee and an additional fully computed mirror network are outside the required scope.

## 2. Candidate routes and hypotheses

For each R = Me or tBu, construct two Mn(I) amido candidates: NN coordination through imidazole N3 and amido N with three C-bound CO ligands and a pendant thioether; and NNS coordination through these two N atoms and S with two CO ligands. They are neutral candidates without N–H or Mn–H. Their amine-hydride partners contain one N–H and one Mn–H. Compare the carbonyl/coordination alternatives without assuming which dominates the solution.

Test stepwise outer-sphere hydrogen transfer: isopropanol O–H transfer to amido N and C–H transfer to Mn, yielding acetone and an amine-hydride; then Mn–H transfer to acetophenone carbon and N–H transfer to oxygen. Locate the intervening states rather than assuming the proposed steps exist. Include N-protonated Mn-isopropoxide alcohol-bound candidates as references for effective activation demands. For reduction, construct both carbonyl-face approaches for each explicitly defined catalyst configuration and assign the resulting product configurations from connectivity.

For the tBu NNS candidate, also compare the local inner-sphere alcohol-oxidation alternative: form the N-protonated Mn-isopropoxide, examine sulfur-arm decoordination, beta-hydride elimination and acetone release, then sulfur recoordination. Compare this branch with the outer-sphere route using matched alcohol-bound and amido references. Neither branch is assigned a preference here.

For precursor accessibility, consider bromide/alkoxide exchange and alcohol elimination to form amido candidates, and CO exchange when comparing NN/NNS composition. Use (KOtBu)4 and K4Br(OtBu)3 for bromide substitution; retain tBuOH and CO wherever the balanced transformation requires them. A different justified reservoir representation must be balanced and labeled. The local inner-sphere comparison does not require a complete activation-kinetics study or an additional full catalytic network.

## 3. Scientific methods

Obtain full-ligand DFT geometries/frequencies and dispersion/solvation-corrected electronic energies in isopropanol. Compare formation, binding and both hydrogen-transfer half-reactions with consistent thermal corrections and component inventories. Use the potassium alkoxide/bromide reservoir representation consistently in precursor-conversion comparisons.

## 4. Calculation stages and dependencies

1. Compare all four full-ligand families: Me and tBu variants, each with NN/three-CO/pendant-S and NNS/two-CO coordination. Within each family distinguish the amido form from the amine–hydride form; these differ by N–H and Mn–H inventory.
2. Examine precursor conversion through bromide/alkoxide exchange and alcohol elimination. Use the potassium alkoxide/bromide clusters, with tBuOH and CO retained as required. In an NN-to-NNS comparison, CO loss changes the free-component inventory rather than making a ligand disappear.
3. For isopropanol oxidation, follow O–H transfer to amido nitrogen and C–H transfer to Mn, through the intervening states, to reach acetone plus the amine–hydride. Compare alcohol-bound/isopropoxide states as possible references for the effective activation demand. For the tBu NNS family include the local sulfur-decoordination/beta-hydride-elimination competitor described above; retain its coordination and reference changes in the comparison.
4. For ketone reduction, follow Mn–H transfer to carbonyl carbon and N–H transfer to oxygen. Compare both substrate faces for each defined catalyst configuration and relate the resulting alcohol to the regenerated amido state. Use the same hydrogen identities across each half-reaction.
5. Compare each connected profile both from its local precursor and from its relevant resting-state inventory. A change from an amido reference to an amine–hydride reference also exchanges alcohol/ketone components. Compare substituent and coordination effects only after these inventories match, then distinguish a single-configuration face preference from a population-weighted prediction.

## 5. Validation and troubleshooting

Check molecular identity, CO count, sulfur coordination, N–H/Mn–H inventory and oxidation-state assignment before comparing energies. Require converged minima with no genuine imaginary mode and transition states with one chemically relevant imaginary mode. Use IRC followed by endpoint optimization, or explicitly documented mode displacement and endpoint calculations, to establish claimed connectivity. A partial IRC supports only the connection actually reached.

If a saddle search collapses, inspect the mode and endpoint graph before changing numerical controls or rebuilding an approach geometry. If a free-energy ordinate lies below a neighboring state, inspect electronic energies, entropy and reference inventories; this alone does not prove an electronically barrierless path. A barrierless claim needs a computed profile. Preserve unresolved conformers and method-sensitive near-degeneracies without imposing a predetermined order.

Verify a mirror relation by transforming the catalyst configuration and its associated product mapping together. Exchanging substrate approaches around a fixed catalyst is a different operation. A molecular symmetry mapping does not require a second complete quantum-chemical network.

## 6. Analysis

Use G_i = E_i(refined, solution) + Gcorr_i(geometry calculation) and ΔG = Σ_i ν_iG_i with signed, atom/charge-balanced coefficients. Here, `Gcorr_i = G_i,geometry(T,p°) − E_i,geometry`, using the same molecular state, geometry and electronic treatment for both terms. The enthalpy correction `H_i,geometry − E_i,geometry` is a different quantity. Include each thermal and standard-state contribution once. Define local barriers as G_TS − G_connected precursor. Separately report each half-reaction's highest supported ordinate above its stated resting-state inventory; conversion between amido and hydride references must include the appropriate alcohol/ketone reservoirs. Do not compare unequal-composition absolute energies.

For a fixed catalyst configuration C, define ΔΔG‡_R−S(C) = ΔG‡_R(C) − ΔG‡_S(C), stating which connected barrier or pathway envelope is used. Under a stated transition-state-theory approximation, k_R(C)/k_S(C) = exp[−ΔΔG‡_R−S(C)/RT]. Establish mirror-related face mappings from molecular symmetry and the assigned products. Macroscopic rates sum over configurations, r_R/r_S = Σ_C p_C k_R(C)/Σ_C p_C k_S(C); a single configuration's ratio is not an ensemble ee. Explain the implications of the supplied symmetry/population assumptions without inventing actual populations.

Answer all five original requirements, relating formation/binding, both half-reactions and conditional stereochemistry to the supplied activity facts.
