# Computational route

## 1. System and scope

Use the intact probe P, named amines and separate aqueous-absorption/MeCN-fluorescence observations in `data/system.json`. Preserve the full probe framework and external alkene configuration. The task asks for molecular explanations and one relevant emission estimate, not a complete condensation pathway, quantitative yield or concentration-dependent population model.

## 2. Candidate routes and hypotheses

Test three classes of response: noncovalent/basic interaction with the unchanged probe, aldehyde-to-N-propyl-imine conversion with propan-1-amine, and phenolic proton removal in the basic-amine environment. Within the imine candidate, construct phenolic enol and internally proton-transferred keto-like forms and test their excited-state relationship. These candidate transformations do not establish which form explains an observation.

Use the balanced inventories `P + propan-1-amine -> imine candidate + H2O` and `P-H + B -> P^- + BH+` for an acid-base model with B one of the supplied amines. Optical calculations may isolate the responsive chromophore, but must identify omitted water/ammonium partners. Neutral P, neutral imine tautomers and the singly charged phenolate candidate are closed-shell starting states; the latter has one fewer H and charge -1. Do not compare their naked total energies as if their compositions were identical.

## 3. Methods and conventions

| Stage | Primary method and conditions | Basis |
|---|---|---|
| Molecular structures and absorption | Gaussian B3LYP/6-31++G, isolated-molecule S0 optimization and linear-response singlet TDDFT | Published functional; explicit basis interpretation and gas-phase treatment are benchmark conventions |
| State coverage | Start with ten singlet roots and expand if the relevant states cannot be followed | Benchmark starting choice |
| Imine excited-state comparison | TD-B3LYP/6-31++G optimization of the relevant low singlet from enol/keto candidate starts, with state-character tracking | Benchmark protocol for the original emitting-state question |
| Proton-coordinate test | Define q=r(O-H)-r(N-H) for the phenolic O, imine N and transferring H; sample a relaxed S1 path between this run's candidate endpoints | Benchmark finite-path protocol; no fixed mesh or saddle target |
| Electronic interpretation | Transition amplitudes/NTOs, matched fragment charge or density changes and proton/bond geometry | Published analysis family with benchmark implementation choices |

The primary gas-phase model is a declared approximation for comparing molecular responses; it does not numerically reproduce both experimental solvent contexts. If a solvent sensitivity calculation is needed, use one specified PCM convention for the appropriate water or MeCN observable and recompute the relevant comparison consistently. Do not silently replace the explicit basis by a differently polarized set. Method deviations must be identified.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Candidate construction | Original probe/amine graphs and balanced transformations | Build unchanged, imine/enol/keto and deprotonated candidate chromophores | Defined identities, charges and atom mapping |
| Ground/absorption models | Candidate structures | Optimize S0 and compute corresponding absorption transitions and electronic distributions | Chemical/electronic response comparisons |
| Emitting-state models | Relevant primary-amine candidates and their low singlets | Relax candidate excited states; examine proton-coordinate continuity and competing state character | Emitting geometries and bounded proton-transfer evidence |
| Emission estimate | A justified relaxed excited-state geometry | Evaluate the excited-ground gap at that same geometry under one environment convention | At least one relevant emission energy and wavelength |
| Integration | State, structural and optical evidence | Compare primary-amine and concentrated-basic-amine accounts with the separate observations | Original connected explanation and its limits |

## 5. Validation and troubleshooting

Check atom conservation, imine connectivity, charge/proton accounting and the original alkene geometry. Follow state character through optimization/scan points; root number alone is not state identity. Inspect neighboring roots and restart from nearby valid geometries if state switching or convergence failure occurs.

An optimized endpoint without frequency characterization is not a certified minimum. A sampled path maximum is not a converged transition state, and a finite profile does not establish a rate or exclusive photochemical mechanism. Compare S0 and S1 tautomer energetics under matched definitions if making statements about which process is specific to excitation; do not assume an initial tautomer population from its name.

## 6. Analysis and reporting

Calculate `E_em=E_exc(R*)-E_ground(R*)` and `λ=hc/E_em`, identifying the responsive species, electronic state, relaxed geometry and environment. Keep this quantity separate from `εLUMO-εHOMO` and S0-geometry vertical absorption. For a solvent calculation, use a documented excited-state slow-polarization convention consistently on both terms of the vertical emission gap.

Relate computed absorption shifts, spatial redistribution and proton-coordinate evidence to the competing molecular accounts. Compare the emission estimate with the provided fluorescence observation and retain solvent/model discrepancies. Do not equate oscillator strengths with quantum yields. Use the unchanged submission fields and native evidence from this run.
