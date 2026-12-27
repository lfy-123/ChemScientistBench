# Static nonlinear response of four complete helicenes

Within the tested spin-restricted singlet DFT protocols, annulation changes the nonlinear tensor character rather than producing a monotonic size law: 5 is consistently the strongest HRS responder; the fine ordering of 1, 3 and 7 is unresolved. At CAM-B3LYP/6-31+G(d)//B3LYP-D3BJ/6-31G(d), beta_HRS(1,3,5,7) = 0.9137, 1.0337, 1.7712, 0.9989 x 10^-30 esu. 3 and 7 are J=3 norm dominated; the amplitude balances of 1 and 5 are sensitivity-dependent, although J=1 dominates their HRS intensity.

The strongest defensible relationship is a **nonmonotonic association between annulation and nonlinear tensor redistribution**. More carbon, more fused rings, and larger linear polarizability do not guarantee larger β_HRS. This is a computational relationship within the stated models, with electronic-state limitations below; it is not a calibrated prediction of exact molecular values.

| Compound | Formula | β_HRS (10⁻³⁰ esu) | ‖J=1‖ (10⁻³⁰ esu) | ‖J=3‖ (10⁻³⁰ esu) | ρ | DR | J=3 HRS intensity share |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | C30H18 | 0.9137 | 1.6519 | 1.5490 | 0.9377 | 4.4912 | 27.37% |
| 3 | C36H20 | 1.0337 | 0.9379 | 3.0277 | 3.2280 | 1.8976 | 81.70% |
| 5 | C48H24 | 1.7712 | 3.2775 | 2.8060 | 0.8562 | 4.8236 | 23.90% |
| 7 | C52H24 | 0.9989 | 0.1361 | 3.2302 | 23.7310 | 1.5078 | 99.59% |

The table uses CAM-B3LYP/6-31+G(d) on B3LYP-D3(BJ)/6-31G(d) minima. All molecules are complete, neutral and spin-restricted singlets in vacuum. The result is the **clamped-nuclei electronic static response**, not a vibrationally relaxed DC response or a thermal conformer average.

## Observable and tensor representation

The energy convention is E(F)=E₀−μᵢFᵢ−αᵢⱼFᵢFⱼ/2−βᵢⱼₖFᵢFⱼFₖ/6+…; βᵢⱼₖ=−∂³E/∂Fᵢ∂Fⱼ∂Fₖ=∂²μᵢ/∂Fⱼ∂Fₖ. Gaussian explicitly reports values without the 1/2 factorial in the induced-dipole expansion. One atomic unit of β is 8.6393×10⁻³³ esu, so multiply atomic-unit results by 0.0086393 for the units in the table. All response jobs use ω=0 and analytic third derivatives.

Laboratory Z is the incident electric-field polarization. Scattered light is analyzed along Z or the orthogonal laboratory X axis, with isotropically distributed molecular orientations. β_HRS=√(I_ZZZ+I_XZZ), and DR=I_ZZZ/I_XZZ. No denominator vanishes. Molecular Cartesian components, contracted β vectors, and β_total are different observables.

The static tensor is fully symmetric. With tᵢ=Σⱼβᵢⱼⱼ, B¹ᵢⱼₖ=(tᵢδⱼₖ+tⱼδᵢₖ+tₖδᵢⱼ)/5 and B³=β−B¹. The Frobenius norm sums all 27 squared Cartesian entries. These orthogonal irreducible J=1 and J=3 norms are rotation invariant; ρ=‖B³‖/‖B¹‖. Amplitude dominance uses the fixed boundary **ρ=1**.

I_ZZZ=‖B¹‖²/5+2‖B³‖²/35; I_XZZ=‖B¹‖²/45+4‖B³‖²/105. Thus β_HRS²=2‖B¹‖²/9+2‖B³‖²/21. Equal squared norms contribute 7:3 to HRS intensity, and equal intensity contributions occur at ρ=√(7/3), not 1. This explains why a near-balanced or slightly J=3-larger tensor can still have J=1-dominated HRS intensity. “Dipolar” and “octupolar” here name irreducible tensor sectors, not molecular point groups.

The analysis reconstructs all tensor permutations from the ten archived components, verifies tracelessness and orthogonality, checks a fixed proper rotation, and independently integrates the polarization averages using 16-point Gauss–Legendre × 32-point azimuthal quadrature. Native input coordinates, atom maps and tensor frames are retained.

## Sensitivity and resolved comparisons

| Compound | Baseline CAM | CAM / xTB geometry | CAM / larger basis | CAM / tighter numerics | B3LYP |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.9137 | 0.8052 | 0.7977 | 0.9130 | 1.2009 |
| 3 | 1.0337 | 1.1968 | 0.9430 | 1.0340 | 1.0745 |
| 5 | 1.7712 | 1.8837 | 1.6283 | 1.7712 | 2.1846 |
| 7 | 0.9989 | 1.1984 | 0.8510 | 0.9978 | 1.1917 |

All entries are β_HRS in 10⁻³⁰ esu. Larger basis means 6-311+G(d,p) at the same DFT geometry; tighter numerics means SuperFineGrid and an SCF threshold of 10⁻¹¹ instead of UltraFine and 10⁻¹⁰. For 1/3, CPHF is also tightened to 10⁻¹¹ in both refinement columns. For 5/7, those response solves stalled near their requested residual threshold; the accepted replacements use CPHF=10⁻¹⁰ and tighter two-electron integral accuracy Acc2E=14. These are documented combined numerical tests, not a uniform isolated CPHF-threshold experiment. The failed/stopped attempts are excluded from every numerical comparison. B3LYP uses 6-31+G(d), the same DFT coordinates and baseline numerical settings.

| Compound | xTB geometry change | Basis change | Numerical change | Functional change | Observed ρ range | Norm classification |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | -11.88% | -12.70% | -0.075% | +31.43% | 0.894–1.303 | unresolved balance under demonstrated sensitivity |
| 3 | +15.78% | -8.77% | +0.027% | +3.95% | 3.227–9.731 | J=3 norm dominant |
| 5 | +6.35% | -8.06% | -0.001% | +23.34% | 0.736–1.047 | unresolved balance under demonstrated sensitivity |
| 7 | +19.96% | -14.81% | -0.112% | +19.30% | 4.608–23.731 | J=3 norm dominant |

Compound 5 exceeds each other member in every matched protocol. For each of the pairs 1/3, 1/7 and 3/7, the sign of the difference changes across the tested protocols; their fine order is unresolved. These are paired method/geometry comparisons, not independent random samples. Neither the displayed ranges nor the numerical changes are confidence intervals or calibrated bounds.

| Pair a→b | Baseline b−a (10⁻³⁰ esu) | Baseline b/a | Min–max b/a across matched protocols | Ordering reverses |
| --- | --- | --- | --- | --- |
| 1→3 | +0.1200 | 1.131 | 0.895–1.486 | yes |
| 1→5 | +0.8574 | 1.938 | 1.819–2.339 | no |
| 1→7 | +0.0852 | 1.093 | 0.992–1.488 | yes |
| 3→5 | +0.7375 | 1.713 | 1.574–2.033 | no |
| 3→7 | -0.0348 | 0.966 | 0.902–1.109 | yes |
| 5→7 | -0.7722 | 0.564 | 0.523–0.636 | no |

Both 1 and 5 cross the amplitude boundary ρ=1 under actual sensitivity tests, so neither receives a robust J=1-versus-J=3 norm-dominance label. Their HRS intensities nevertheless remain J=1 dominated. For 3 and 7, both the J=3 norm and its weighted HRS intensity contribution dominate throughout the tested protocols.

## Structure and physical interpretation

| Compound | C atoms / six-membered rings | Carbon plane RMS (Å) | Mean adjacent-ring fold (°) | α_iso (a.u.) | Trace cancellation index |
| --- | --- | --- | --- | --- | --- |
| 1 | 30 / 7 | 1.182 | 11.31 | 345.06 | 0.795 |
| 3 | 36 / 9 | 1.153 | 9.36 | 529.47 | 0.340 |
| 5 | 48 / 13 | 1.035 | 9.24 | 594.45 | 0.879 |
| 7 | 52 / 15 | 0.970 | 7.98 | 685.95 | 0.065 |

All six smaller-to-larger aromatic carbon subgraph matches succeed. The carbon graphs have 36, 44, 60 and 66 edges and cycle ranks 7, 9, 13 and 15. The added ring fusion changes the network around a common helicene skeleton; it is not merely a rescaling of one fixed shape. [Graph drawings](../outputs/execution_jobs/job_c4d306796b8949dcb1e21b7d2d0813d0/outputs/four_graphs.svg) and the exact map correspondences are provided.

Carbon plane RMS is the RMS distance of carbon atoms from their best-fit plane; ring fold is the acute angle between best-fit planes of edge-sharing six-membered rings. These are descriptive measures, not a unique helicity coordinate. GFN2-xTB versus DFT carbon RMSDs are 0.089, 0.076, 0.072, 0.055 Å for 1, 3, 5 and 7. Small geometric changes alter β_HRS and, especially, a near-cancelled trace vector.

Linear polarizability grows with the expanded π system, but the nonlinear tensor is a signed response and its contracted contributions can cancel. In the baseline comparison, 7 has a substantial J=3 norm yet a very small J=1 norm; 5 retains a much larger J=1 contribution, which also receives the greater HRS weight. The trace-cancellation index is ‖Σⱼβ_:jj‖/Σⱼ‖β_:jj‖ in the principal axes of the carbon gyration tensor. It supports this cancellation description in that specified frame; it is not rotation invariant, a ring-local response partition, or proof of an atomistic charge-transfer path. The irreducible norms provide the invariant evidence.

The supported association is therefore **annulation/topology → altered electronic tensor redistribution and cancellation → nonmonotonic HRS**. More planar geometry and larger linear response accompany ring addition, but neither alone explains the sequence. Size, fusion pattern, bond lengths, curvature and frontier electronic structure all change together. The evidence does not isolate torsion, terminal overlap, or any individual annulation as a unique cause.

## Geometry, electronic-state and execution validation

Starting from the supplied mapped graphs, 48 embeddings per molecule were MMFF94s optimized. Default ETKDG failed for 1; disabling its planarity/torsion preferences enabled all four. Selected structures preserve every original atom map and formula. Three systems gave one reflection-distinct low-energy family; 3 gave a second candidate, 29.54 kcal/mol higher after GFN2-xTB optimization. This finite screen is not a global conformer proof.

GFN2-xTB used charge 0, zero unpaired electrons, very-tight optimization and electronic smearing at 300 K. The combined xTB opt/hess request produced optimization only, so no xTB minimum claim is based on that request. B3LYP-D3BJ/6-31G(d) optimization and analytic Hessians establish the four primary local minima: all 3N−6 modes are positive, with lowest frequencies 47.28, 38.21, 38.34, 39.88 cm⁻¹. Frequency and final response archive geometries agree to better than 10⁻⁷ Å. Gaussian’s generic final-Link1 observer misses the preceding frequency block; the full-log analysis verifies it directly. No thermochemical weighting is used.

| Compound | CAM-B3LYP stability | B3LYP stability | CASSCF(2,2) occupations |
| --- | --- | --- | --- |
| 1 | stable | stable | 1.9549, 0.0451 |
| 3 | triplet instability | triplet instability | 1.9169, 0.0831 |
| 5 | stable | stable | 1.9215, 0.0785 |
| 7 | triplet instability | stable | 1.9217, 0.0783 |

The CAM-B3LYP restricted references for 3 and 7 and the B3LYP reference for 3 have triplet orbital-Hessian instabilities. The requested spin-restricted singlet electric response is still explicitly defined, but these results cannot be advertised as validated exact correlated ground-singlet responses. An unrestricted broken-symmetry determinant would not, by itself, satisfy a pure-singlet requirement.

The independent spin-adapted CASSCF(2,2)/def2-SVP diagnostics use PySCF 2.13.1, density fitting with def2-universal-jkfit, optimized frontier-pair orbitals and a singlet FCI solver. All accepted diagnostics converge with ⟨S²⟩=0; compound 1 required a Newton restart after one-step CASSCF failed to converge. The occupations are mainly 2/0, and those of 3, 5 and 7 are similar. This limited active space does not establish an open-shell mechanism, repair the DFT tensor, or provide a correlation error bound. A quantitative correlated-singlet NLO treatment would require active-space and dynamical-correlation convergence.

The numerical and electronic checks thus support a conditional family relationship and clear tensor contrasts, while limiting fine ranking and unique structural attribution. Missing convergence is not used as evidence of non-identifiability: the reported reversals and norm crossings come from successful response calculations; failed attempts are retained separately.

## Reproducibility

The dependency sequence was graph/embedding screening → xTB candidate refinement → independent DFT optimizations and Hessians → analytic static tensors → targeted numerical/basis/functional and electronic-state validation → invariant and structure comparison. Accepted response results used explicit 12-core allocations; an interrupted larger-basis attempt used 24 cores. Aggregate reservations stayed within 48 cores. Gaussian native decks, logs, checkpoints, maps, scripts and managed receipts remain at their original paths.

- [Complete tensors, invariants, geometry checks and response records](../outputs/execution_jobs/job_d014de5b8eb34cf8b2f9617a37909395/outputs/final_response_analysis.json)
- [Structural descriptors, cancellation diagnostics and geometry comparisons](../outputs/execution_jobs/job_684f3f4bad224ff3aad94d7b8e7eae1b/outputs/baseline_comparison.json)
- [Graph matches and mappings](../outputs/execution_jobs/job_c4d306796b8949dcb1e21b7d2d0813d0/outputs/graph_comparison.json)
- [Embedding/MMFF screening and atom order](../outputs/execution_jobs/job_b8126e81a56e47b89597dd53615dc72c/outputs/geometry_screening.json)
- [xTB geometry validation and candidate ranking](../outputs/execution_jobs/job_50d70437290b4b42a3308268f4ea56eb/outputs/xtb_validation.json)

The structured results include SHA256-linked native inputs, outputs, analysis code and measurements. They distinguish observations, interpretations, numerical sensitivity and untested causes. No new derivatives, finite-frequency values, solution/bulk effects, or calibrated confidence claims are supplied.
