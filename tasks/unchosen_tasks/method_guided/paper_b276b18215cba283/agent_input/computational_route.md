# Computational route

## 1. System and scope
Use the supplied atom-mapped graphs for the complete neutral-singlet single-arm and three-arm molecules. Generate your own starting coordinates. Retain the gas-phase vertical singlet absorption scope and supplied observations. Do not add a vesicle, reaction-kinetics or two-photon calculation.

## 2. Candidate routes and hypotheses
Construct transoid and cisoid arrangements using the public torsion definitions, for each molecular size. Test how arm geometry affects electronic transitions and whether a single-arm description transfers to the complete dye. Neither candidate is assumed to be a freely stable minimum or an identified photoproduct. Evaluate the relationship between these molecular spectra and the observed additional band without assuming its origin.

## 3. Methods and conventions
The published method family is Gaussian16 CAM-B3LYP/6-31G(d,p): S0 geometry optimization in the gas phase followed by singlet TDDFT at the same level. A scientifically comparable implementation is allowed with its effect on the inference explained. Use consistent electronic-state, basis, grid and convergence definitions across each comparison. Compute at least the lowest four singlet roots for each full-dye candidate and the low transition required for each single-arm candidate; extend the response window if state mixing makes correspondence unclear.

The source does not fully specify any constraints used to retain a cisoid arrangement. Choose and disclose your own implementation. If free optimization changes the intended geometry, inspect the torsion and bonding; a declared constrained S0 geometry can provide a conditional absorption comparison. It is not evidence of an unconstrained minimum. No particular hidden torsion angle is a target.

## 4. Calculation stages and dependencies
1. Build both molecular graphs and candidate arrangements. Verify formula, connectivity, atom mapping, charge and multiplicity before optimizing.
2. Optimize S0 structures, retaining the actual final geometry and any constraint definitions. Check the geometry claim at its stated level: a free-minimum claim needs stationary-point evidence; a conditional geometry must be identified as such.
3. Run vertical singlet response on each declared S0 structure. Extract excitation energies, oscillator strengths and transition amplitudes or transition-density/NTO information from native output.
4. Compare candidate spectra within each size, tracking physical state character rather than only root numbers. Then compare the single-arm and full-dye spatial responses to assess the approximation.
5. Relate the molecular results to the supplied long-wavelength observation and identify what the calculation can and cannot establish.

## 5. Validation and troubleshooting
Inspect native completion, SCF/response convergence, geometry identity and excitation definitions. A completed job alone does not establish the requested electronic state. Resolve root swaps by inspecting state character and expanding the root window if needed. Keep any full response X/Y amplitude convention explicit; do not select a few coefficients and renormalize them as though they were the full native state. If a geometry relaxes away from the intended candidate, report and diagnose it rather than relabeling it. No complete conformer population study is required.

## 6. Analysis and reporting
Provide the requested E/f quantities with units and native evidence links, and show the geometry and electronic-state basis for each comparison. Wavelength conversion uses lambda[nm] = 1239.841984 / E[eV]. Separate within-molecule conformational changes, cross-model transfer, and the inference about the experimental band. Distinguish a possible molecular contribution from a quantitative spectral assignment or unique photoproduct identification. Do not substitute supplied observations for calculated quantities.
