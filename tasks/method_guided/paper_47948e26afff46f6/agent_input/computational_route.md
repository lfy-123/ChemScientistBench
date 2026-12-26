# Computational route

## 1. System and scope

Use the supplied quinoxalinone, diazo ester and both candidate product graphs in `data/molecules.json`, with `data/facts_and_conditions.json`. Preserve all substituents and an explicit map between chemical positions and JSON atom IDs. The target is the local N/O bond-formation competition. Neither supplied product is designated as the outcome.

## 2. Candidate routes and hypotheses

Construct a common local model after loss of the diazo N2 unit and transfer of the quinoxalinone N–H hydrogen to the diazo-derived carbon. Retain that hydrogen on the carbon fragment for both channels. The resulting quinoxalinone-derived radical and carbon-centered radical form a neutral triplet radical-pair candidate. Its upstream formation is an explicit model assumption, not a result established by constructing it.

From this common composition and proton placement, test coupling of the carbon radical to the quinoxalinone nitrogen and to its carbonyl oxygen. Sample relevant mutual fragment orientations for both channels without assigning a preferred orientation in advance. Use consistent triplet electronic solutions for the local comparison. Obtain a neutral closed-shell product minimum for the connection favored by the computed comparison and verify its graph against the supplied candidates.

Investigate orbital localization and interfragment contacts as possible explanations of the computed difference. QRO or NCI analysis can help test such hypotheses, but an attractive contact or spin-density plot alone does not determine the preferred bond-formation route. A triplet profile and singlet product minimum do not establish a spin-crossing rate.

## 3. Scientific methods

Compare the N/O coupling channels on a common triplet radical-pair model using solution DFT structures, vibrational evidence and refined energies. Use orbital and noncovalent-interaction analysis to examine their differences. Characterize the connected closed-shell product separately, and keep one thermochemical definition across the local channel comparison.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Common local model | Public reactants and the stated local transformation | Build and optimize the neutral triplet radical pair; record removed N2 and transferred H separately in the atom map. | Qualified common precursor and conformers |
| Local competition | This run's precursor conformers | Search both N–C and O–C bond-forming saddles and characterize their reaction modes and local connections. | Validated channel-specific structures |
| Energy comparison | Matched optimized geometries and frequencies | Perform larger-basis solution single points and assemble both barriers relative to one common precursor reference. | Comparable Gibbs barriers and signed difference |
| Product support | The connection selected by this run's barriers and the public candidate graphs | Optimize its closed-shell product and validate local stability and identity. | Computed product support |
| Explanation | Computed channel geometries and electronic solutions | Test the proposed electronic/contact explanation and analyze dependence on precursor/state assumptions. | Conditional local site-preference prediction |

## 5. Validation and troubleshooting

Check atom and proton mapping, total charge, actual SCF multiplicity and spin contamination. Confirm minima with converged forces and no meaningful imaginary modes; confirm each TS with converged forces and one mode involving the intended N–C or O–C change. Establish local connections using endpoints, mode following or other suitable computed evidence. Neither normal program termination nor a label assigned before calculation establishes chemical identity.

Investigate extra soft imaginary modes by checking the geometry, numerical Hessian displacement, grid and SCF precision; do not delete them or reverse their signs. Keep failed candidates and any different electronic solutions distinct. Confirm the geometry pairing of low-level thermal terms with high-level single points. Full product thermochemistry for both connectivities, upstream photogeneration and a complete spin-conversion network remain outside the original required scope.

Retain the transferred hydrogen on the carbon fragment when identifying either capture event. A constrained reactive configuration is an exploratory point unless stationarity and the relevant local connection support its activation interpretation; failure to locate a saddle does not establish a barrierless channel.

## 6. Analysis

For each state use `G = E_refined,solution + Gcorr_geometry`, where `Gcorr_geometry = G_geometry(T,p°) − E_geometry` under the stated thermochemical convention, using the same molecular state, geometry and electronic treatment for both terms. The enthalpy correction `H_geometry − E_geometry` is a different quantity. Include each thermal and standard-state contribution once; do not add zero-point energy twice. Report `ΔG‡_N = G_TS,N − G_precursor` and `ΔG‡_O = G_TS,O − G_precursor`, followed by a declared difference, for example `ΔΔG‡ = ΔG‡_O − ΔG‡_N`. If different precursor conformers are used, include their energy offsets before making this common-reference comparison.

Determine the favored connection from those quantities and verify the resulting product's local minimum. Report precursor/reactive-state energies, units, state assumptions and sensitivity sufficient to support that local prediction. Explain its chemical origin using this run's evidence. Keep the conclusion conditional on the local precursor and spin model, separate from whole-reaction selectivity, populations and yield.
