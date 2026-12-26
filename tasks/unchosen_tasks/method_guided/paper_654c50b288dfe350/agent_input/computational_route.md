# Computational route

## 1. System and scope

Use the atom-numbered A/B frameworks, relative-parity definitions and solution observations in `data/system.json`. A has two allowed carbonyl placements and two globally inverted hands for each placement. B has its own two allowed hands; do not assign B from A without evidence. All candidates are neutral closed-shell molecules. No full digitized experimental spectrum is assumed available.

## 2. Candidate routes and hypotheses

Generate three-dimensional conformers independently for each allowed constitutional framework while preserving the supplied relative configuration. Use calculated carbon NMR to compare A's carbonyl-placement alternatives, and ensemble ECD to compare absolute hands for A and B independently. In achiral methanol, enantiomers have the same scalar energies/NMR and opposite rotational strengths; a consistently constructed mirror ECD can therefore represent the globally inverted candidate, with its parity mapping documented.

Do not provide or assume a selected carbonyl site, absolute configuration or A/B relationship. Test whether the available observables actually discriminate the alternatives.

## 3. Methods and conventions

| Stage | Primary method and conditions | Basis |
|---|---|---|
| Conformer generation | MMFF search; retain chemically distinct candidates within a 10 kcal/mol preliminary energy window, then deduplicate without changing configuration | Published search family/window; software implementation is selectable |
| Geometry/frequencies | ωB97X-D/TZVP, PCM methanol | Chosen published methodology; use consistently rather than mixing conflicting coordinate-caption methods |
| Energy refinement and weights | M06-2X/def2-TZVP single points, SMD methanol; 298.15 K ensemble weights | Published refinement/population approach |
| Thermal implementation | `G_i=E_refined,i+(G_geometry,i-E_geometry,i)` using unscaled harmonic RRHO at 298.15 K and 1 atm as the primary convention | Benchmark resolution of unspecified population details |
| Carbon NMR | GIAO mPW1PW91/6-311+G(d,p), IEFPCM methanol; calculate TMS consistently | Published property method |
| ECD | Singlet TD-PBE1PBE/TZVP, IEFPCM methanol; begin with 40 roots and extend if the supplied short-wavelength region is not covered | Published property method; starting root coverage is a benchmark choice |
| ECD envelope | Dipole-length rotational strengths and `exp[-((E-Ek)/w)^2]` broadening with w=0.20 eV, followed by conformer weighting | Published line-shape specification with explicit width convention |

Use a consistent density grid, convergence thresholds and duplicate criterion. Do not reuse source conformer coordinates or weights. A quasi-RRHO sensitivity calculation may be useful for material low-frequency ambiguity, but is not a new compulsory ensemble or a new scoring target.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Candidate construction | Public graphs and parity tuples | Build both A constitutional candidates and independent A/B hands | Mapped conformer pools |
| Ensemble definition | Newly generated conformers | Optimize, frequency-check, refine energies and deduplicate | This run's conformers and normalized weights |
| NMR comparison | Each A ensemble plus TMS | Compute and average shieldings; compare both constitutional candidates under the same assignment/fitting freedoms | Carbonyl-placement evidence |
| Chiroptical comparison | Independently computed A/B ensembles | Calculate rotational strengths, broaden and weight; generate or compute documented mirrors | Absolute-hand evidence for each sample |
| Joint identification | NMR/ECD evidence and permitted observations | Assess identity, hand and their relationship with remaining ambiguity | Original structural answers |

## 5. Validation and troubleshooting

Check local parity after every optimization; CIP labels can change with constitutional priorities without a spatial inversion. Verify frequencies and retain distinct conformers without counting duplicates as additional statistical weight. Repair convergence or unintended stereochemical changes before forming an ensemble.

The NMR peak list does not establish a unique atom assignment. Compare permissible assignments within the supplied C/CH/CH2/CH3 classes, using identical rules for both candidates. A primary offline comparison is an equal-degree affine fit of calculated shifts to observations under those allowed assignments, accompanied by unscaled/TMS-referenced residuals. This is a descriptive comparison, not an invented DP4+ probability. DP4+ is optional only with a fully specified, available error model; no external calibration table is required by the primary route.

Check ECD state coverage, broadening convention and ensemble sensitivity. Do not tune wavelength shifts or weights separately to force a candidate to agree with the observed signs.

## 6. Analysis and reporting

Use `p_i=exp[-(G_i-Gmin)/(RT)]/Σj exp[-(G_j-Gmin)/(RT)]` and `δ=σ(TMS)-σ(sample)`. Report ensemble assumptions, permitted NMR assignments and equal-complexity residual comparisons. For ECD, show the computed sign/shape evidence at the level of the supplied observations, retaining disagreements and lack of a digitized full spectrum.

Give atom-mapped assignments for A's carbonyl and each sample's hand, then infer the A/B relationship. A similarity in experimental spectra alone is not an independently computed hand assignment. Preserve the original submission contract and native evidence.
