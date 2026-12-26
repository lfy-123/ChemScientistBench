# Computational route

## 1. System and scope

Use the benzothiazole, bicyclobutane (BCB), Ni(OTf)2 and (S,S)-tert-butyl PyBOX identities and product connectivity in `data/molecules.json`, with the conditions and experimental er in `data/facts_and_conditions.json`. Retain both ligand stereocenters and predict the configuration at the specified product CH from this run. Keep the specified ligand, nickel salt and CHCl3 throughout.

## 2. Candidate routes and hypotheses

Compare BCB binding through its carbonyl O and imidazole N together, through O alone and through N alone. The bidentate candidate contains one inner-sphere triflate and an outer-sphere counterion; the monodentate candidates may retain both inner-sphere triflates. Account for this different distribution when comparing binding energies.

Test benzothiazole-N attack at the phenyl-bearing BCB bridgehead coupled to cleavage of the bridgehead–bridgehead bond, producing an enolate-like intermediate. Then test C–C closure between the acyl-bearing bridgehead and the original benzothiazole C2 carbon. Construct both facial approaches leading to R and S at the specified saturated CH, with conformational alternatives that change the ligand–substrate environment. Neither label specifies a winner. Distinguish an attack-coupled opening from a separately opened zwitterionic candidate if the computed entrance profile requires it; do not assume a barrierless entrance from the absence of a located saddle.

Investigate whether differing distortion and ligand–substrate noncovalent contacts can explain the computed R/S competition. This is a comparative hypothesis, not an assigned physical cause.

## 3. Scientific methods

Compare catalyst–substrate binding models and the subsequent opening/closure pathways using DFT structures, vibrational characterization and solution free energies. Analyze the competing stereochemical arrangements through structural and electronic descriptors. Balance the different triflate inventories and distinguish local barriers from solution-species populations.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Models | Public molecular graphs and precursor inventory | Construct catalyst, free reactants and alternative bound complexes; map atoms and charge/spin | Comparable binding candidates |
| Entrance | Optimized binding candidates and benzothiazole | Search the coupled N-attack/BCB-opening step and validate the ring-opened state; use a profile to examine unresolved or apparently barrierless motion | Entrance activation data and intermediate |
| Competition | This run's ring-opened conformers | Locate both closure saddle families and product minima; trace each reaction mode toward its endpoints | Validated R/S formation connections and structures |
| Energies | Qualified states and frequencies | Refine electronic energies, add consistent corrections and balance free species | Binding, opening and closure free-energy profile |
| Explanation | Computed R/S saddles and electronic data | Compare distortion, mapped contact geometries and selected noncovalent descriptors | Evidence for the preference and its limits |

## 5. Validation and troubleshooting

Check composition, triflate inventory, ligand chirality and the product atom mapping before energy subtraction. Minima require converged optimization and no chemically significant imaginary mode; saddles require one relevant mode. Use IRC or displaced-mode endpoint optimizations with adequate connectivity evidence. When a search collapses to another structure, identify that structure and revise the guess rather than retaining its intended label. Inspect spin contamination and wavefunction stability where needed for the Ni model.

Do not compare different component inventories without adding the missing free species. A visual contact or an IGMH integral is not an isolated interaction energy. Use matched fragment definitions and geometries for both branches if decomposing energies, and distinguish electronic, thermal and solvation contributions. Preserve countervailing observations and failed candidates.

## 6. Analysis

Report binding, opening and closure quantities from explicit common references. A local barrier is G_TS − G_preceding state; a global profile height is a different quantity. Assign R/S from the optimized product geometry and its correspondence to each saddle, not from the ligand label.

Define ΔΔG‡ = ΔG‡_S − ΔG‡_R. Under a common-precursor/equal-prefactor kinetic model, k_R/k_S = exp(ΔΔG‡/RT); combine relevant computed conformer contributions if a single pair is inadequate. Compare the computed ratio and its sensitivity with the supplied experimental er, including the magnitude of any discrepancy and the physical assumptions that control that comparison. Model limitations do not replace the required explanation of the observed selectivity. Connect the energy difference to actual comparative structural/electronic data.
