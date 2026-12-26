# Computational route

## 1. System and scope

Use the 3-nitropyrrole, propargyl bromide and NaH/DMF conditions in `data/molecules.json` and `data/facts_and_conditions.json`. Preserve the nitro position and the N-propargyl product connectivity. The task concerns the local conversion, its activation requirements and its balanced net Gibbs energy.

## 2. Candidate routes and hypotheses

Test N–H deprotonation by hydride with H–H formation, followed by attack of pyrrolide N at the propargylic carbon and C–Br cleavage. Build the base/substrate and pyrrolide/propargyl-bromide encounters from the supplied graphs, including distinct approach orientations as needed. Determine whether the proposed local intermediates and connections are supported; do not assume that an apparent negative free-energy ordinate establishes a barrierless event.

The primary local ionic boundary is nitropyrrole + H− + propargyl bromide → N-propargyl product + H2 + Br−. Sodium is omitted from this model, with the same spectator-ion boundary on both sides. This is a solvated molecular/ionic approximation, not a complete model of solid or aggregated NaH. Explicit sodium pairing would change the model and requires consistent new references on both sides.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| Geometry, frequencies and reaction connections | B3LYP/6-31+G(d), SMD DMF for minima, transition states and connection calculations; no added dispersion correction or ECP. | Published method. |
| Electronic states | −1 singlets for hydride and pyrrolide reacting assemblies and bromide-containing product assemblies; neutral singlets for H2, organic neutral substrates and neutral product. | Benchmark reconstruction from the ionic molecular inventory. |
| Gibbs energies | Harmonic RRHO at 298.15 K and 1 atm using each optimized state's own frequencies. | Benchmark thermal convention; not a fully reported source input deck. |

Choose and record convergence controls, grids and software version. Apply any standard-state conversion consistently using actual molecularity. Keep the primary SMD-DMF model throughout; do not switch to gas-phase thermochemistry or insert an uncomputed sodium salt into the energy balance.

## 4. Calculation stages and dependencies

1. Build mapped initial encounters and required isolated species from the public graphs. Check formula, charge and spin before optimization.
2. Search the N–H-breaking/H–H-forming event. Compute frequencies and connect the candidate to a base/substrate precursor and pyrrolide/H2 endpoint, or compute a valid profile supporting a barrierless assignment.
3. Build the pyrrolide/propargyl-bromide encounter and search N–C formation with C–Br cleavage. Connect it to the mapped N-propargyl product and bromide-containing endpoint.
4. Compute every component needed by the declared complete reactant/product inventory, including H2 and bromide. Distinguish contact complexes from separated fragments; calculate any dissociation terms needed to change between these definitions.
5. Assemble a common balanced profile. When the deprotonation branch retains H2 in a contact complex and the substitution branch does not, include the displaced H2 and propargyl bromide consistently in the energy ledger.

## 5. Validation and troubleshooting

Verify that nitro substitution, the terminal alkyne and the N–CH2–C≡CH product are retained. Confirm SCF/geometry convergence, charge and multiplicity; minima require no genuine imaginary mode, while each saddle requires one mode describing its proposed bond changes. Use IRC and relaxed endpoints, or equivalent supported connectivity evidence. A scan or saddle energy without connected endpoints is insufficient to establish the local mechanism.

If a search finds a different product or a spectator rotation, inspect the mapped graph and mode and rebuild the candidate. If IRC stops early, distinguish accepted trajectory points from failed steps and optimize reached endpoints before interpreting them. Check low-frequency sensitivity of loose ionic encounters. A low or negative Gibbs barrier relative to separated reactants does not remove a local electronic saddle or establish the experimental NaH rate.

## 6. Analysis and reporting

For each step, define ΔG‡_local = G_TS − G_connected precursor and report the precursor's energy relative to the common balanced inventory. Compare the two local demands, not bare transition-state energies with different compositions. Record electronic and Gibbs energies separately.

For the separated ionic boundary, ΔG_net = G_product + G_H2 + G_Br− − G_nitropyrrole − G_H− − G_propargyl bromide. If using explicitly declared contact complexes instead, write their full compositions and identify the association/dissociation contribution separating that quantity from the separated-species reaction. Convert Hartree differences to the reported energy units only after balancing.

Answer the original three requirements with actual connectivity, local activation energies, precursor/reactive-state differences and a complete net Gibbs balance. Explain the model's thermodynamic direction separately from local activation difficulty and from heterogeneous NaH behavior. Retain all native evidence required by the original submission contract.
