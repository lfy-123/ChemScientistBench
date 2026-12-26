# Computational route

## 1. System and scope

Use radical R and its atom-map namespace in `data/molecules.json`, with `data/initial_geometry.xyz` and its mapping as the original unoptimized starting guess. Retain C21H24F2NO4S, charge 0 and multiplicity 2, in the DMSO model at 298.15 K. The local task excludes radical generation, photocatalyst chemistry and later oxidation/aromatization.

## 2. Candidate routes and hypotheses

Test additions of radical C10 to both tethered aryl groups:

| Candidate | Forming bond in the public atom-map namespace | Proposed closed cycle |
|---|---|---|
| Benzyl-aryl addition | C10–C15, or the symmetry-related ortho C19 | C10–C11–N12–C13–C14–C15–C10 |
| Sulfonyl-aryl addition | C10–C24, or the symmetry-related ortho C29 | C10–C11–N12–S20–C23–C24–C10 |

These are two candidate six-membered ring skeletons to validate, not established products or an ordering. The target atom is an aryl carbon, not sulfur. Generate relevant approach conformations for both branches and keep any additional regioisomers distinct from these ortho candidates. Symmetry-related sites can be the same chemical outcome while having different approach conformations.

For local radical addition, retain the hydrogen already on C10 and the hydrogen on the attacked aryl carbon. Update aromatic bond orders and the delocalized cyclohexadienyl radical description consistently; do not remove hydrogen to create the later aromatic product. Test whether tether geometry, deformation and aryl electronic properties account for the calculated ordering without presupposing which contribution favors either branch.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| All final optimizations and frequencies | Unrestricted B3LYP-D3/def2-TZVPP with SMD(DMSO), neutral doublets; Gaussian 16 or equivalent | Published method and supplied electronic state |
| Dispersion/numerics | D3 zero damping (GD3), a suitably fine integration grid and tight SCF convergence | Benchmark implementation of the published D3 notation |
| Energy definition | Harmonic Gibbs energies at 298.15 K and 1 atm; each state's own thermal correction | Supplied temperature and benchmark thermal/standard-state convention |

This is a single-level geometry/frequency/energy protocol; no lower-basis optimization/high-basis composite is specified. A lower-cost search may generate guesses, but decisive stationary points must be refined and characterized at the stated level. Keep any quasi-harmonic or other sensitivity calculation separate from the primary harmonic result. Record actual numerical choices and any necessary physical-method deviation.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Reference | Public R graph and original initial guess | Explore relevant uncyclized conformers, optimize and frequency-check | One common validated R minimum |
| Candidate approaches | Independently generated conformations of the same R | Use relaxed scans or path searches to prepare both C–C closure saddle guesses | Candidate saddle geometries |
| Stationary-point validation | Candidate saddles and computed endpoints | Refine saddles, compute frequencies and test reaction connections | Chemically assigned branch saddles and cyclized radical states |
| Comparison | Each validated state's native energy/thermal output | Rebase both channels to the same R minimum and compare | Barriers, their defined difference and supported selection |

## 5. Validation and troubleshooting

Check formula, hydrogen inventory, doublet state and atom mapping throughout. Inspect spin contamination and radical localization; a wrong closed-shell or dehydrogenated structure is a different system. The R reference must be a valid minimum; each proposed saddle must have one imaginary mode corresponding to the named C–C formation. Establish its connection by mode displacement and endpoint relaxation or IRC where needed.

A relaxed-scan maximum only supplies a guess. If optimization finds an unrelated mode or closes the wrong ring, revise the approach geometry and recharacterize the result. Label branches from their forming atoms and connectivity, never from their relative energy. Preserve failed searches. Equivalent connection evidence is acceptable when adequate for the claim; do not claim an IRC that was not performed.

## 6. Analysis and reporting

For each branch i, calculate `ΔG‡_i = G(TS_i) − G(R_common)` in kcal mol−1. If a reactive conformer differs from the common R minimum, include its conformational cost in that reference. Define the difference explicitly, for example `ΔΔG‡ = ΔG‡_sulfonyl aryl − ΔG‡_benzyl aryl`, and determine its sign from this run.

Report reference, reactive-conformer and saddle energies with their electronic and thermal components. A cyclized radical's free energy is a reaction energy, not a formation barrier. Use the validated barriers and connections to select the supported connectivity, explain structural/electronic evidence and sensitivity, and distinguish additional tested regioisomers from the final selection. Retain the original evidence and submission format.
