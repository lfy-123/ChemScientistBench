# Molecular basis of probe P's three solution responses

## Executive conclusion

The three observations do **not** share one covalent mechanism. Bisulfite is best explained by addition across the donor–quinolinium vinyl linker, which removes its π bond and eliminates the parent's low-energy acceptor-directed absorption manifold. Hydrogen peroxide is assigned to oxidative replacement of aryl–B(pin) by aryl–OH; this preserves the vinyl linker, quinolinium center, and nearly all of the calculated vertical spectrum. Increasing viscosity is a physical perturbation of the intact donor–linker–acceptor rotor, for which conformational restriction is a plausible contributor to red fluorescence enhancement.

The common explanation is therefore limited to **control of a donor/linker/acceptor chromophore and its excited-state decay**, not a common bond change or a common absorption shift. Vertical absorption calculations alone do not prove any of the three fluorescence enhancements.

## Chemical assignments

P was retained as the supplied mapped E-configured, N-benzylated quinolinium dye cation, `C55H50BN2O3+` (111 atoms), with Br− treated as a separate counterion.

- **Bisulfite:** HSO3− addition across C34=C35. The principal model, `P_HSO3`, has C34–SO3− and C35–H2, retains quinolinium N+, and is the neutral zwitterion `C55H51BN2O6S` (116 atoms). A reversed C35–SO3−/C34–H2 model was retained as a regiochemical control. Independent gas-phase GFN2-xTB energies favor the principal model by 0.011648716205 Eh; this is not a solvated reaction free energy or proof of product distribution.
- **Hydrogen peroxide:** oxidative aryl–B(pin) → aryl–OH substitution on the N-benzyl arm, yielding `P_OH`, `C49H39N2O2+` (92 atoms). The E vinyl linker and quinolinium +1 center are unchanged. This is a proposed responsive species, not a resolved experimental reaction pathway.
- **Viscosity:** no chemical transformation was imposed.

Mapped identities and formulas are recorded in `outputs/execution_jobs/job_34e2c1045fdc4217ae5610c0d3ca66c0/outputs/chemical_identity.json`.

## Computational approach

Geometries were independently optimized with GFN2-xTB using charges +1 for P, P_OH and torsional models, and 0 for both bisulfite zwitterions. Vertical singlet spectra were calculated with ORCA 6.1.1 using TDA/ωB97X-D3/def2-SVP, def2/J, RIJCOSX, TightSCF and CPCM/SMD DMSO, with 15 roots, `etol=rtol=1e-6`, `maxiter=100`, and NTO generation. Native excited-state jobs used 8 CPU cores, 32768 MB job memory and `%maxcore 2048` MB per process.

For every structure, the visible envelope uses the same definition:

- energy range 1.653270–3.099588 eV (750–400 nm), 6000 grid points;
- ORCA length-gauge electric-dipole oscillator strengths;
- Gaussian FWHM 0.30 eV;
- `I(E) = Σ_i f_i exp[-0.5((E-E_i)/σ_i)^2]` with a common σ, all 15 roots and their tails included.

This prevents S1 or a frontier-orbital gap from being misidentified as the strongest overall transition. The complete parsed states, NTO occupations, mapped geometries and populations are in `outputs/execution_jobs/job_877133611222412199ca37ff3348cd06/outputs/full_analysis.json`.

## Absorption and spatial electronic character

| Structure | Lowest root: nm (eV), f | Strongest out-of-window root discussed | Broadened 400–750 nm maximum |
|---|---:|---:|---:|
| P | S1 550.6 (2.251657), 1.112388 | S2 334.5 nm, f 1.465246 | 550.634 nm |
| P_HSO3 | S1 332.2 (3.732596), 1.181268 | S2 284.3 nm, f 0.377045 | 400.002 nm, UV-tail edge |
| P_HSO3_alt | S1 348.9 (3.553522), 0.733099 | S2 329.3 nm, f 0.326656 | 400.002 nm, UV-tail edge |
| P_OH | S1 550.8 (2.251107), 1.120932 | S2 335.0 nm, f 1.481871 | 550.752 nm |
| Twist30 | S1 538.4 (2.302631), 1.128772 | S2 328.7 nm, f 1.445397 | 538.469 nm |
| Twist90 | S1 530.2 (2.338593), 1.202304 | S2 318.0 nm, f 1.229870 | 530.142 nm |

Neither bisulfite model has any calculated root within 400–750 nm. Their 400 nm maxima are not new visible bands. P and P_OH also have stronger S2 transitions than S1, although S2 lies outside the visible window.

Dominant-pair NTO populations were evaluated as AO-overlap-weighted `c·(S@c)` on mapped groups, with each H assigned to its nearest heavy atom. Values below are **unweighted particle-minus-hole diagnostics for the dominant pair**, not full excited-state charge differences.

- **P S1** (NTO weight 0.93871051): quinolinium population rises from 0.18956 to 0.38832, a gain of 0.19876, while the xanthene/core contribution decreases by 0.18107. This is acceptor-directed redistribution.
- **P S2** (weight 0.71999085): triphenylamine population falls from 0.73860 to 0.24482 (loss 0.49378), with increases on the core, linker and quinolinium. The stronger UV state is more donor-involving than S1.
- **P_OH:** S1 weight 0.93874372 and quinolinium gain 0.19550 closely reproduce P. Phenolic oxygen has only 0.000012 particle population in the dominant S1 pair, so its direct participation in this transition is minimal.
- **P_HSO3 S1** (weight 0.89644013): hole and particle are overwhelmingly in the donor/core subsystem (0.83617/0.84577 core); quinolinium populations are only 0.000538/0.000590. S2 and S3 remain UV donor/core excitations rather than restored quinolinium CT states.

NTO validation used the actual coefficient layout, not a guessed energy gap or duplicated occupation. Printed occupied/virtual labels directly identify hole/particle coefficient slots. Hole–particle overlap for P S1 is −1.94×10−16, confirming occupied–virtual separation. The JSON-exported particle `Occupancy` field is shifted relative to printed weights and was not used for pairing or weighting; ORCA's printed state-specific weights were retained. Schema checks are in `outputs/execution_jobs/job_cdf5e38d871d4916a9a940bf88a3d855/outputs/nto_schema.json`.

## Mechanistic interpretation by stimulus

### Bisulfite: covalent conjugation interruption

P has C34=C35 = 1.38101 Å and a nearly planar linker/quinolinium connection (mapped dihedral −7.23°). P_HSO3 has C34–C35 = 1.51169 Å, C35–C36 = 1.55125 Å, C34–S = 1.83946 Å, and a 135.01° linker/quinolinium dihedral. These structural changes directly show loss of linker π bonding and donor–acceptor decoupling.

The accompanying spectral change is large: S1 moves from 550.6 to 332.2 nm, all visible roots disappear, and the lowest NTO essentially excludes quinolinium. The reversed regiocontrol also has no visible roots, so the conjugation-loss conclusion is not dependent on choosing one regiochemistry.

The calculated product spectrum supports the chemical/electronic basis for a response. Assigning the **green fluorescence turn-on** additionally requires an emissive donor/core state and reduced nonradiative decay relative to the parent. That is a qualitative interpretation, not an emission energy, quantum yield, or rate calculated here.

### Hydrogen peroxide: remote recognition with a preserved chromophore

P_OH retains the vinyl bond (1.38156 Å), planar linker, quinolinium charge center and acceptor-directed S1. Its main band is only 0.118 nm from P under the common envelope, and its S1/S2 energies and NTO distributions are nearly identical. Thus the calculations support the proposed boronate-to-phenol recognition chemistry but **do not explain an orange turn-on as a large vertical absorption shift**.

A fluorescence-gating interpretation must therefore involve excited-state relaxation, solution/speciation, or nonradiative decay differences not captured by these ground-state vertical calculations. It would be incorrect to claim that the present spectra demonstrate orange emission enhancement or identify its rate mechanism.

### Viscosity: torsion-sensitive intact chromophore

Unconstrained P has a 34.38° donor/core torsion, while its linker remains nearly planar. Static models with donor/core torsions of 38.11° and a signed 128.56° shift S1 from 550.6 to 538.4 and 530.2 nm and alter the S1 quinolinium population gain from 0.19876 to 0.21990 and 0.22824, respectively. The linker π bond is retained. This supports sensitivity of the acceptor-directed state to conformation.

These are static electronic-structure models, not simulations of PBS–glycerol. The extreme structure reports `gnorm=2.123341420056` and is not tightly converged, so its values are qualitative only. The data do not establish a unique rotor coordinate, excited-state torsional dynamics, a viscosity law, or a quantitative fluorescence yield.

## Solvent, counterions and scope

SMD DMSO was used uniformly to compare structures; it is not an exact representation of 50% DMSO/PBS or PBS–glycerol. Br− was omitted and represented only through bulk screening. The bisulfite zwitterion had no added explicit counterion. Specific ion pairing, local solvation, pH/speciation and temperature effects remain outside the model.

No reaction barriers, reaction rates, electron-transfer rates, excited-state emission energies, fluorescence quantum yields, nonradiative rates, viscosity-dependent kinetics, biological effects or therapeutic implications are claimed.

## Reproducibility and execution record

Primary native outputs:

- P: `outputs/execution_jobs/job_a93772176d024274a3abe262baf40b19/stdout.log`
- P_HSO3: `outputs/execution_jobs/job_5b871f0243664e9a97c68f9f9df856a9/stdout.log`
- P_HSO3_alt: `outputs/execution_jobs/job_6f627143964744539f86c570f599a9f7/stdout.log`
- P_OH: `outputs/execution_jobs/job_e513c7c94e4347bcb3478e8d2f3c8b0c/stdout.log`
- Twist30: `outputs/execution_jobs/job_e26a11a66a394aa695cd35352e63f408/stdout.log`
- Twist90: `outputs/execution_jobs/job_b62d5a3f747d42cca91c03b2419116de/stdout.log`

Final managed analysis: `job_877133611222412199ca37ff3348cd06`, 4 CPU cores and 32768 MB requested, completed in 32.12 s. Schema diagnostics used 2 CPU cores and 8192 MB. GFN2-xTB jobs used separate saved outputs; native ORCA jobs used 8 cores and 32768 MB each. No GPU was used. A memory-exceeded ORCA pilot is retained at `outputs/execution_jobs/job_ee883be952414055aad773a0257db88a/status.json`; successful saved calculations were not rerun merely to repair analysis. Superseded NTO analyses remain in their job logs and are not used for the reported charge-transfer conclusions.

The complete artifact index, numerical evidence, assumptions and stable conclusion links are in `report/results.json`.
