The connected [3,3] rearrangement is locally favored: composite forward Gibbs demands are 20.97 and 24.09 kcal/mol for [3,3] and [5,5], respectively, from R03 at 298.15 K (gas, 1 atm, RRHO). The validated cycloaddition is higher at 50.39 kcal/mol. The located paths support concerted, predominantly closed-shell bond reorganization, with modest method-dependent electronic softness at [5,5].

The [5,5] minus [3,3] Gibbs difference is **3.13 kcal/mol**. This is a finite local kinetic prediction; no measured rate or product distribution was supplied.

The complete molecule retains all 11 carbons and 14 hydrogens with maps 1–25. The input cis stereochemistry is 1S,2R when atom-map labels are excluded from CIP priorities. The bridge is 1–2–3, and the conjugated arms are 1–8=10–14=16 and 2–11=13–18=20.

![Mapped reactant and connected products](../outputs/final_analysis/mapped_products.svg)

The connected [3,3] product is a seven-membered ring: bond 1–2 breaks, 10–13 forms, 1–8 and 2–11 become double, and 8–10 and 11–13 become single. The terminal double bonds remain. The connected [5,5] product is an eleven-membered tetraene: 1–2 breaks and 16–20 forms, with alternating bond shifts through both whole arms. The validated [4+2] alternative forms 8–11 and 13–16 while retaining the cyclopropane; it also closes the four-membered tether cycle 1–8–11–2.

Product stereochemistry is taken from the connected optimized structures, not from independently embedded endpoint guesses:

| Product | Stereocenters (maps ignored in CIP priorities) | Mapped structure |
|---|---|---|
| P33 | {'10': 'R', '13': 'S'} | [MOL](../outputs/connection_C33B/C33_to_product/endpoint_mapped.mol) |
| P55 | none; alkene stereochemistry retained in MOL/SMILES | [MOL](../outputs/connection_C55/C55_to_product/endpoint_mapped.mol) |
| P42 | {'1': 'S', '2': 'R', '8': 'S', '11': 'R', '13': 'S'} | [MOL](../outputs/connection_C42/C42_to_product/endpoint_mapped.mol) |

Alkene E/Z assignments and stereo-defining atoms are listed in [the complete analysis](../outputs/final_analysis/summary.json); the MOL files retain the 3D stereochemistry and all explicit mapped hydrogens.

All final heights use the same lowest established reactant R03. The final energy definition is `Gcomp = E[DLPNO-CCSD(T1)] + (G[PBE0] − E[PBE0])`; every relative energy is the corresponding TS quantity minus R03. Hartree differences are multiplied by 627.509474 kcal mol⁻¹ Eh⁻¹.

| Route | ΔE‡ CC(T1) (kcal/mol) | ΔG‡ composite (kcal/mol) | ΔG‡ PBE0 (kcal/mol) | Imaginary mode (cm⁻¹) | CC T1 diagnostic |
|---|---:|---:|---:|---:|---:|
| [3,3] | 18.70 | 20.97 | 20.05 | -293.73 | 0.010569 |
| [5,5] | 20.97 | 24.09 | 20.79 | -256.54 | 0.010438 |
| [4+2] | 47.39 | 50.39 | 46.52 | -543.44 | 0.010161 |

The connected folded reactant lies 1.55 kcal/mol above R03 in composite Gibbs energy. The [3,3] demand measured from that folded minimum is 19.42 kcal/mol; adding preparation recovers 20.97. Thus preparation is included in the comparison. Both bridge-opening reactant branches optimize to the same folded arrangement to the precision relevant here. R00 and R01 are higher than R03; the screening/low-conformer hierarchy and absolute E/G values are retained in [energies.csv](../outputs/final_analysis/energies.csv).

The workflow was ETKDG/MMFF hypothesis construction, r2SCAN-3c screening of 20 reactant seed arrangements, local constrained guesses followed by unconstrained saddle optimization, hybrid Opt/Freq refinement, two-sided path following and endpoint optimization, stability diagnostics, then correlated single points and managed analysis. Nineteen screening seed optimizations have minimum-type Hessians; this is not a count of distinct conformers. The shallow R02 negative mode was not accepted as a reactant minimum. Initial endpoint guesses included both bridge-opening products and four cycloaddition connectivities. Several guesses converged to the same [5,5] saddle, so their labels were not counted as different mechanisms.

ORCA 6.1.1 used PBE0-D4/def2-TZVP with def2/J and RIJCOSX, TightSCF/TightOpt and analytic frequencies. Conditions are 298.15 K, ideal gas 1 atm, unscaled RRHO with the imaginary reaction mode omitted and QuasiRRHO disabled. DLPNO-CCSD(T1)/def2-TZVP with def2-TZVP/C and TightPNO correlates 58 electrons after freezing the 22-electron chemical core. The native output explicitly reports iterative triples; the separate T1 diagnostic is not the triples-method name. Jobs used up to 16 cores, with serial path recovery where MPI launches failed. Analyses ran as managed core-runtime programs with NumPy 2.4.6 and RDKit 2025.09.5.

The selected and competing bridge-opening paths each contain one first-order saddle, followed downhill to the input reactant graph in one direction and the assigned product in the other. This supports a concerted one-step description on the located PBE0 surface. It does not establish exact synchrony or exclude every separate stepwise route. Endpoint minima have complete 75-mode Hessians with no frequencies below −5 cm⁻¹. The connection evidence uses finite IRC portions followed by saved optimizer continuations, not a claim of fully gradient-converged IRC runs:

| Connection | Retained frames | Largest atom step (Å) | Largest restart boundary (Å) |
|---|---:|---:|---:|
| C33_to_reactant | 44 | 0.325 | 0.007 |
| C33_to_product | 54 | 0.298 | 0.291 |
| C55_to_reactant | 57 | 0.314 | 0.000 |
| C55_to_product | 57 | 0.152 | 0.000 |
| C42_to_reactant | 34 | 0.365 | 0.000 |
| C42_to_product | 23 | 0.234 | 0.000 |

All sampled connecting geometries remain below or at their associated saddle energy. The largest restart boundary (0.291 Å) occurs during late optimization within the already formed P33 basin, after a job was stopped mid-step; integer bond graph and stereochemistry are unchanged across it. It is an ordinary optimizer-scale displacement, not an unreported jump between reactant and product graphs. The [3,3] reactant-side optimizer has one small 0.0073 kcal/mol uphill fluctuation; the saddle remains the maximum. Native source jobs, stage selection and all boundary diagnostics are in the [C33 reactant](../outputs/connection_C33F/connection_summary.json), [C33 product](../outputs/connection_C33B/connection_summary.json), [C55](../outputs/connection_C55/connection_summary.json) and [C42](../outputs/connection_C42/connection_summary.json) records.

Electronic character was tested with UKS stability searches, three stability roots, unrestricted restart when unstable, spin expectation, UNO occupations and Mayer bond indices. At the refined [3,3] saddle, PBE0 and wB97X both give stable closed-shell determinants with ⟨S²⟩ = 0 and integer UNO occupations. PBE0 also gives a stable closed-shell [5,5] saddle. wB97X finds a small broken-symmetry component there (⟨S²⟩ = 0.026897; about 0.054 effective unpaired electrons from printed UNOs), while the sampled product-side [5,5] point is stable closed-shell in both hybrids. The corresponding [3,3] path-point diagnostics are retained in the analysis. Small CC T1 diagnostics support predominantly single-reference character, but neither determinant UNOs nor T1 alone are exact correlated radical populations.

The molecular organization supports the observed bond changes quantitatively:

| Geometry | d(1–2) (Å) | d(10–13) (Å) | d(16–20) (Å) | angle 1–3–2 (°) |
|---|---:|---:|---:|---:|
| R03 | 1.532 | 5.298 | 9.037 | 61.4 |
| TS [3,3] | 2.175 | 2.255 | 3.106 | 93.4 |
| TS [5,5] | 2.180 | 2.719 | 2.462 | 93.6 |
| TS [4+2] | 1.509 | 3.125 | 3.593 | 60.7 |

R03 has extended arms, so folding is necessary before either closure. The cis bridge keeps both arms attached in one molecular organization. Its arm-bearing edge 1–2 is longer than the other two bridge bonds in R03 and loses bond order as the bridge angle opens at the rearrangement saddles. The [3,3] route uses the proximal six-center reorganization while leaving the outer double bonds intact. The [5,5] saddle reorganizes the longer ten-center system, including the central arm bonds. This greater reorganization and electronic softness are consistent with its higher correlated demand; the calculations do not provide a unique partition of the energy into strain and orbital terms. The cycloaddition keeps the bridge and creates the additional four-membered tether cycle, consistent with its much higher barrier.

| PBE0 Mayer index | R03 | TS [3,3] | TS [5,5] |
|---|---:|---:|---:|
| 1-2 | 0.843 | 0.247 | 0.247 |
| 1-3 | 0.924 | 0.957 | 0.951 |
| 1-8 | 1.034 | 1.687 | 1.646 |
| 8-10 | 1.828 | 1.205 | 1.242 |
| 10-14 | 1.067 | 1.115 | 1.348 |
| 14-16 | 1.854 | 1.829 | 1.553 |
| 10-13 | <0.1 (unprinted) | 0.452 | 0.228 |
| 16-20 | <0.1 (unprinted) | <0.1 (unprinted) | 0.312 |

Mayer indices are basis-dependent population measures. An unprinted pair is bounded by the 0.1 print threshold, not assigned zero. The bond-length, torsion, occupation and complete bond-index data are in [the full analysis](../outputs/final_analysis/summary.json).

Product stability is reported only as context. Each stoichiometry is one 3a molecule → one rearranged C11H14 molecule. At PBE0, the arithmetic is `ΔG = [G(product) − G(R03)] × 627.509474`:

- C33a: (-426.97133029 − (-426.96255593)) Eh × 627.509474 = -5.51 kcal/mol.
- C55a: (-426.97194848 − (-426.96255593)) Eh × 627.509474 = -5.89 kcal/mol.
- C42a: (-426.96921451 − (-426.96255593)) Eh × 627.509474 = -4.18 kcal/mol.

These endpoint differences are not used to rank kinetics and are not called reverse barriers.

Important native evidence remains at its original locations: [R03 Opt/Freq](../outputs/execution_jobs/job_fe431fe56dd0490381e72fdb683c7909/stdout.log), [TS33 Opt/Freq](../outputs/execution_jobs/job_db19dc7931f34b5d8a382aa0206775b2/stdout.log), [TS55 Opt/Freq](../outputs/execution_jobs/job_e6c9324167854f6d92e5a89679aa2a6a/stdout.log), [TS42 Opt/Freq](../outputs/execution_jobs/job_76e46b5300b94d1e92e3487cbfafcb2d/stdout.log), [CC TS33](../outputs/execution_jobs/job_8dd0c944169b41d49a2dfddb26893ac1/stdout.log), [CC TS55](../outputs/execution_jobs/job_250ead797f8e4d7aa0388d98a157bc59/stdout.log), [CC TS42](../outputs/execution_jobs/job_99dc199c1a0843c883030c439d53f546/stdout.log). The adjacent native input.xyz/input.hess files preserve saddle geometries and modes. Reproducible numerical and connection code is [final_analysis.py](../code/final_analysis.py) and [validate_connections.py](../code/validate_connections.py).

Failed and withdrawn work is separate from the final evidence. Initial distorted NEB attempts were withdrawn; r2SCAN ordering was superseded after method sensitivity checks; C42b exhausted its optimizer iterations; C42d remained an unconnected high saddle and is not used as a validated competing barrier. MPI startup/guess/gradient failures were recovered from retained structures. See [the research log](../outputs/withdrawn_searches.md) and [method revision](../outputs/method_revision.md).

The finite comparison supports [3,3] preference, subject to the following limits:

- Finite local arrangement and mechanism search; the 20 seed arrangements are not asserted to be 20 distinct minima. No exhaustive network or global fastest-route proof.
- Gas-phase 298.15 K ideal-gas 1 atm RRHO prediction, without measured rates/product distribution, solvent or dynamical transmission coefficients.
- CC energies are single points on PBE0 geometries; finite basis, PNO truncation and approximate thermal corrections remain. Functional sensitivity is material: r2SCAN screening reverses the final ordering.
- IRC portions are supplemented by optimizer continuations; full gradient-converged IRC trajectories and complete reverse networks were not required or claimed. The late product optimization restart gap is explicitly audited.
- Reactant conformer pre-equilibration is assumed when interpreting common-reference Gibbs demands; separate conformational gating transition states were not exhaustively located.
- Determinant UNO/stability and CC T1 diagnostics do not provide exact multireference natural occupations or an isolated decomposition of strain and orbital stabilization.

Managed resource accounting is retained in [resource_accounting.json](../outputs/resource_accounting.json). The structured report links calculation IDs, native evidence, derived values and hashes.
