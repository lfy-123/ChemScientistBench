**Conformational dependence of ¹¹⁹Sn–¹³C coupling in complete derivatives 6, 7 and 13**

The calculations support a shared **Fermi-contact response mechanism**, but not one transferable oxygen/sulfur donor interaction. The equatorial ring coupling has greater magnitude in oxygen derivatives 6 and 7, by **64.917 and 62.543 Hz**, respectively. Sulfur derivative 13 reverses this trend: its axial ring coupling has greater magnitude by **112.979 Hz**. Matching the ring Sn–C distance accounts for little of these changes. Atom-resolved electronic evidence instead points to conformation-dependent polarization, hybridization and delocalization of the actual **Sn5–C14 ring bond**, with different neighboring orbital interactions in the oxygen and sulfur scaffolds. Specific orbital contributions to FC have not been uniquely isolated.

All results below concern selected, complete neutral molecules retaining three n-butyl chains. They are static gas-phase conformer results, not population-averaged predictions or experimental measurements.

**Molecular mapping and calculation design.** Atom numbers always mean the supplied one-based `atom_id`. Sn is 5; its ring carbon is 14; its three directly bonded butyl carbons are 4, 6 and 10. The ring paths are:

| Derivative | Formula | Ring path, closing to C14 | Relevant heteroatom placement |
| --- | --- | --- | --- |
| 6 | C17H36OSn | C14–C15–C16–C17–C18–O19 | O19 directly bonds C14 |
| 7 | C16H34O2Sn | C14–O15–C16–C17–C18–O19 | Both O15 and O19 directly bond C14 |
| 13 | C16H34S2Sn | C14–C15–S16–C17–S18–C19 | S16/S18 are separated from C14 by C15/C19 |

Thus 13 is not simply an O→S replacement at the heteroatom sites of 7. Calling S16 or S18 directly attached to the ring Sn-bearing carbon would give an incorrect mechanism.

The dependency-ordered workflow was: independent conformer screening of each supplied graph; six independent geometry optimizations; harmonic and geometric validation; matched coupling calculations and independent electronic analyses; basis/response checks and three controlled structural perturbations; managed parsing and final comparisons. All calculations and numerical analyses ran as Chemistry MCP native or programmable jobs. No scientific interpreter was launched through the shell.

RDKit 2025.09.5 generated 150 ETKDGv3 candidates per graph, with fixed seeds, 0.2 Å RMS pruning and UFF minimization. The lowest UFF candidate in each axial/equatorial class seeded ORCA 6.1.1 gas-phase **r2SCAN-3c/TightSCF optimization**, followed by an analytic harmonic Hessian. UFF energies selected starting structures only. All atoms were ordered by their original IDs and checked against the supplied identities. No atoms or butyl chains were removed.

All six optimized structures are chairs and local minima. The angle classification uses the absolute cosine between C14→Sn5 and the least-squares ring-plane normal. Cremer–Pople polar angles near 0° or 180° independently verify chair puckering; their pole depends on ring ordering/orientation.

| Conformer | Atoms | Axis cosine | Puckering Q / Å | Puckering θ / degrees | Lowest vibration / cm⁻¹ | Imaginary modes |
| --- | --- | --- | --- | --- | --- | --- |
| 6 axial | 55 | 0.9782 | 0.5585 | 0.43 | 14.39 | 0 |
| 6 equatorial | 55 | 0.3556 | 0.5661 | 1.50 | 21.01 | 0 |
| 7 axial | 53 | 0.9786 | 0.5523 | 178.80 | 20.79 | 0 |
| 7 equatorial | 53 | 0.3763 | 0.5627 | 0.94 | 21.55 | 0 |
| 13 axial | 53 | 0.9980 | 0.7332 | 4.86 | 23.13 | 0 |
| 13 equatorial | 53 | 0.2596 | 0.7320 | 7.24 | 19.75 | 0 |

The primary response method was **PBE0/scalar-X2C/x2c-TZVPall-s with the orbital basis fully decontracted**, RIJCOSX/AutoAux, DEFGRID3 and VeryTightSCF. Charge 0 and multiplicity 1 were explicit. All four Sn–C pairs requested all response terms. The same settings, isotopes and environment were used for the six endpoints and structural controls. Contracted-basis calculations were retained as a sensitivity test. Native jobs used eight cores and 28–32 GB reservations; the two tighter response checks used twelve cores and 40 GB. Combined reservations respected the 48-core/204800-MB envelope.

Electronic interpretation used both the **Mayer populations from the actual X2C coupling wavefunctions** and a separate **Gaussian 16 C.01 PBE0/def2-TZVP NBO 3.1 analysis** at the identical optimized coordinates. The latter used an explicitly reported 28-electron Sn ECP, SCF(Tight,XQC), UltraFine integration, NoSymm, NPA and Wiberg indices. It provides independent valence-orbital evidence; its E2 energies are not an orbital decomposition of the X2C coupling.

**Isotope, sign and relativistic convention.** Values are the signed isotropic total **J in Hz**, trace(J tensor)/3, for explicitly selected **¹¹⁹Sn and ¹³C**. ORCA prints negative nuclear g for ¹¹⁹Sn and positive g for ¹³C. All calculated total one-bond J values here are negative. Throughout, ΔJ = J(axial) − J(equatorial); consequently Δ|J| = −ΔJ for these pairs. The arithmetic butyl mean is `(J5,4 + J5,6 + J5,10)/3`, without any population weighting.

Relativity is identified from settings **and native output**, not the basis name: `Relativistic Method ... X2C`, Gaussian nucleus, `Scalar-relativistic X2c transformation in RKB enabled`, picture-change setting 2, and response of the unitary decoupling matrix on. FC/SD and nucleus-orbit integrals and spin–spin properties are marked `YES(X2C)`. One-center and DLU approximations are off. Explicit SOC perturbations and SCF SOC stabilization are not requested. This is an all-electron, spin-free scalar-X2C response treatment with finite nuclei and picture-change response, not an ECP coupling calculation and not a full explicit-SOC treatment. The ECP used in geometry preparation or the separate NBO analysis does not change that identification.

Core-sensitive FC therefore includes this scalar-relativistic treatment. Omitted explicit SOC, functional and basis limitations can affect absolute heavy-atom couplings. **The relativistic contribution has not been isolated:** no matched nonrelativistic/explicit-SOC comparison was made. PSO and DSO response labels must not be mistaken for the increment caused by switching on a relativistic Hamiltonian.

Native isotope-independent reduced **K**, in `10^19 T J^-2`, is retained alongside J in [all_responses.json](../outputs/all_responses.json) and the structured results. K and J are different quantities; the signs differ here because the nuclear g product is negative. No empirical scaling or fitted correction was applied to either total J or FC. Couplings use fixed geometries without thermal/vibrational averaging; there is no temperature-dependent population model. Harmonic validation does not supply one.

**All directly bonded carbon totals.** Every entry in the next table is total J in Hz. The last two columns compare the ring bond with the three-bond butyl mean within each conformer.

| Conformer | Ring C14 | Butyl C4 | Butyl C6 | Butyl C10 | Butyl mean | Ring − mean | Ring magnitude − mean magnitude |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6 axial | -338.479 | -206.345 | -256.266 | -213.648 | -225.420 | -113.059 | 113.059 |
| 6 equatorial | -403.396 | -236.538 | -269.558 | -281.856 | -262.651 | -140.745 | 140.745 |
| 7 axial | -433.985 | -197.561 | -231.609 | -240.386 | -223.185 | -210.800 | 210.800 |
| 7 equatorial | -496.528 | -272.626 | -259.024 | -294.661 | -275.437 | -221.091 | 221.091 |
| 13 axial | -308.603 | -252.477 | -224.297 | -330.066 | -268.947 | -39.656 | 39.656 |
| 13 equatorial | -195.624 | -252.183 | -252.342 | -255.522 | -253.349 | 57.725 | -57.725 |

The ring magnitude exceeds every butyl magnitude in 6 and 7. In 13 axial, C10 has greater magnitude than the ring bond; in 13 equatorial, all three butyl magnitudes exceed the ring value. The butyl mean signed axial-minus-equatorial changes are **+37.231, +52.252 and −15.598 Hz** for 6, 7 and 13; the corresponding magnitude changes have opposite signs. Individual butyl bonds need not follow their mean: 13 has nearly unchanged C4, a positive signed C6 contrast and a large negative C10 contrast.

**Response contributions and resolution.** The ring response components, all in Hz, are:

| Conformer | Total J | FC | SD | PSO | DSO | SD/FC cross term |
| --- | --- | --- | --- | --- | --- | --- |
| 6 axial | -338.479 | -330.350 | -15.987 | 8.126 | -0.267 | 0.000 |
| 6 equatorial | -403.396 | -392.350 | -17.971 | 7.190 | -0.265 | 0.000 |
| 7 axial | -433.985 | -421.131 | -16.111 | 3.545 | -0.289 | 0.000 |
| 7 equatorial | -496.528 | -480.653 | -19.120 | 3.533 | -0.288 | 0.000 |
| 13 axial | -308.603 | -303.310 | -14.876 | 9.857 | -0.274 | 0.000 |
| 13 equatorial | -195.624 | -190.957 | -15.676 | 11.264 | -0.254 | 0.000 |

The following signed contrasts include the ring and all butyl bonds. Δ means axial minus equatorial; each magnitude contrast is the negative of the listed Δtotal. The final column is the **contracted-basis** Δtotal, providing a directly comparable sensitivity check.

| Scaffold | Carbon bonded to Sn5 | Δtotal | ΔFC | ΔSD | ΔPSO | ΔDSO | Contracted Δtotal |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | Ring C14 | 64.917 | 62.000 | 1.984 | 0.936 | -0.002 | 68.450 |
| 6 | Butyl C4 | 30.193 | 31.632 | -0.147 | -1.281 | -0.013 | 31.503 |
| 6 | Butyl C6 | 13.292 | 12.790 | 0.043 | 0.467 | -0.008 | 13.089 |
| 6 | Butyl C10 | 68.208 | 70.273 | -0.753 | -1.315 | 0.005 | 69.227 |
| 7 | Ring C14 | 62.543 | 59.522 | 3.009 | 0.012 | -0.001 | 66.798 |
| 7 | Butyl C4 | 75.065 | 76.885 | -0.365 | -1.445 | -0.010 | 76.657 |
| 7 | Butyl C6 | 27.415 | 27.336 | -0.067 | 0.151 | -0.004 | 28.559 |
| 7 | Butyl C10 | 54.275 | 56.190 | -0.696 | -1.219 | -0.001 | 54.071 |
| 13 | Ring C14 | -112.979 | -112.353 | 0.800 | -1.407 | -0.020 | -118.751 |
| 13 | Butyl C4 | -0.294 | -0.205 | 0.060 | -0.134 | -0.016 | -0.896 |
| 13 | Butyl C6 | 28.045 | 28.413 | -0.103 | -0.255 | -0.012 | 27.133 |
| 13 | Butyl C10 | -74.544 | -74.629 | 0.530 | -0.426 | -0.021 | -74.022 |

FC accounts for the major conformational changes, including the sulfur reversal. SD and PSO add or cancel smaller contributions; they are retained in every total. Isotropic SD/FC cross terms vanish at the printed resolution, although their full anisotropic tensors can be large. Component sums recover totals within rounding of the 0.001-Hz printed values.

All ring contrasts and the substantial butyl contrasts retain their direction on decontraction. The changes in the ring contrasts are −3.533, −4.255 and +5.772 Hz for 6, 7 and 13. These are sensitivity measures, not confidence intervals. The small 13/C4 change is numerically represented but **not a robust chemical difference**: its −0.294-Hz value is smaller than the 0.602-Hz change under decontraction. Likewise, the small difference between the sizes of the two oxygen ring contrasts should not be treated as a securely ranked physical effect.

The primary decontracted jobs actually used orbital-response tolerance 10⁻⁷ and triplet-response tolerance 3×10⁻⁵. Repeating both 7 endpoints with **both** tolerances 10⁻⁷ left all four total J values unchanged to the printed 0.001 Hz. This verifies numerical response resolution for that pair; it does not establish 0.001-Hz predictive accuracy for the chemistry. Remaining basis/functional, geometry and environment errors are uncalibrated.

**Tests of electronic explanations.** The first test changed the axial Sn5–C14 distance to its equatorial value by translating the entire SnBu3 fragment along that bond. All ring coordinates and all internal SnBu3 coordinates were fixed. These deliberately nonstationary geometries retain the complete molecules and use exactly the primary response method. This intervention tests distance/separation sufficiency; it is not an orbital-deletion calculation.

| Scaffold | Axial distance / Å | Equatorial target / Å | Control total J / Hz | Control − axial / Hz | Actual equatorial − axial / Hz | Fraction reproduced |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | 2.228849 | 2.190157 | -344.880 | -6.401 | -64.917 | 9.86% |
| 7 | 2.250206 | 2.195124 | -442.570 | -8.585 | -62.543 | 13.73% |
| 13 | 2.208090 | 2.207347 | -308.709 | -0.106 | 112.979 | -0.09% |

Shortening contributes in the oxygen direction but is far from sufficient. In 13, nearly identical equilibrium distances coexist with a large coupling reversal; the distance intervention changes J slightly in the opposite direction. A common “shorter ring Sn–C bond causes the trend” explanation is rejected for these endpoints.

The independent NBO analysis gives the following properties of **only the ring Sn5–C14 bond**. The s percentages are within the corresponding atom's bond hybrid, not its whole atomic population. WBI means Wiberg bond index; occupancies are electrons.

| Conformer | C14 hybrid s / % | Sn5 hybrid s / % | Sn5 share of bond / % | WBI | σ occupancy | σ* occupancy |
| --- | --- | --- | --- | --- | --- | --- |
| 6 axial | 21.99 | 24.48 | 31.63 | 0.7656 | 1.93800 | 0.08799 |
| 6 equatorial | 22.27 | 23.87 | 28.76 | 0.7484 | 1.93843 | 0.05203 |
| 7 axial | 24.87 | 22.95 | 32.44 | 0.7626 | 1.94381 | 0.10878 |
| 7 equatorial | 25.39 | 22.30 | 28.36 | 0.7396 | 1.94014 | 0.05325 |
| 13 axial | 20.71 | 24.31 | 27.62 | 0.7072 | 1.92612 | 0.07508 |
| 13 equatorial | 18.79 | 24.18 | 28.47 | 0.7038 | 1.89539 | 0.06266 |

For 6, axial **O19 lone pairs → σ*(Sn5–C14)** give E2 values of **1.68 and 7.41 kcal/mol**, whereas neither is printed above the native 0.50-kcal/mol threshold in the equatorial conformer. For 7, the analogous axial donations are **2.24 and 5.98 kcal/mol from O15**, and **2.36 and 6.19 kcal/mol from O19**, again with no corresponding equatorial entries above threshold. An absent entry means below the reporting threshold, not an exactly zero interaction. The larger axial Sn5–C14 antibond occupancies and longer axial bonds accompany these mapped donations.

These observations support an oxygen stereoelectronic account: orientation aligns the directly adjacent O lone pairs with the ring Sn–C antibond, redistributing the ring-bond density and its magnetic response. The lower axial FC magnitude is consistent with this altered bond polarization and C14 hybridization. The distance controls establish that the accompanying elongation alone does not explain the response. They do **not** assign the remaining change exclusively to the O donation. Equatorial ring-bond donation into other ring antibonds is also present: for 6, σ(Sn5–C14)→σ*(C15–C16) and σ*(C18–O19) have E2 values **4.66 and 5.23 kcal/mol**; for 7, donation into σ*(O15–C16) and σ*(C18–O19) gives **5.28 and 5.25 kcal/mol**. Both orientations therefore contain multiple competing interactions.

For 13, the characteristic equatorial pathways are instead **σ(Sn5–C14)→σ*(C15–S16)** and **σ*(S18–C19)**, with E2 **8.27 and 8.34 kcal/mol**, energy gaps **0.56 Eh**, and Fock couplings **0.062 Eh**. Its axial ring-bond donors mainly address **σ*(C15–H49)** and **σ*(C19–H53)**, with E2 **4.76 and 4.99 kcal/mol**. Equatorial σ(Sn5–C14) occupancy is lower, and its C14 bond hybrid has less s character. These actual ring-fragment changes are consistent with the greatly reduced equatorial FC magnitude despite unchanged Sn–C distance. Sulfur lone-pair donation into the ring antibond is weak at the displayed threshold: axial S18 entries are **0.54/0.73 kcal/mol**; equatorial S16/S18 entries are **0.59/0.58 kcal/mol**. That is a different electronic pattern from direct adjacent-O donation in 6/7.

Two further countertests bound a universal descriptor explanation. First, the oxygen axial ring WBIs and Sn-hybrid s percentages are larger even though axial |J| is smaller. The same-X2C **Mayer ring bond orders** also decrease from axial to equatorial, **0.8941→0.8316 in 6** and **0.8828→0.8069 in 7**, while |J| increases. In 13, Mayer order changes **0.8013→0.8104** while |J| decreases. Neither a simple bond-order rule nor a simple Sn s-character rule accounts for the responses. C14 s character follows the within-pair ring trend in all three, but that correlation is supporting evidence, not proof of a common cause: FC is a response involving induced spin polarization and occupied/virtual electronic structure, not a ground-state population alone.

Second, the three **butyl** Sn–C bonds cannot inherit a descriptor assigned to the **ring** bond. For example, 13/Sn5–C10 has Sn-hybrid s character **27.58% axial versus 25.31% equatorial**, accompanying its large axial coupling magnitude. Its carbon-hybrid s character changes in the opposite direction, **20.95% versus 21.44%**. In 6/Sn5–C10, carbon s also decreases from **21.94% to 21.10%** as the equatorial coupling magnitude increases. Full bond-specific NBO and same-X2C Mayer/charge results for all eighteen butyl bonds are included in [result_tables.md](../outputs/result_tables.md) and [mapped_nbo.json](../outputs/mapped_nbo.json). These counterexamples prevent extending a ring-C14 descriptor into a universal rule for all Sn–C bonds. The selected endpoints include relaxation of the whole molecule and butyl orientations; individual arm contrasts are not isolated ring-flip effects.

The explanatory reach is therefore bounded but substantive. Across all three scaffolds, orientation changes the electronic response predominantly through FC, with bond-specific polarization and stereoelectronic redistribution. Direct O-lone-pair donation into the ring antibond is a plausible contributor in the two oxygen scaffolds. The sulfur scaffold instead emphasizes donation **out of** the ring Sn–C bond into adjacent C–S antibonds and a different C14 hybridization response. The matched response data, correct connectivity and distance interventions reject a single distance or direct-O/S-donation cause. They support this scaffold-dependent interpretation without claiming unique orbital causal shares or converting E2 into Hz.

**Evidence, reproducibility and limits.** [results.json](results.json) contains the native records, quantities, hypotheses, decisions and SHA-256-linked artifacts. [all_responses.json](../outputs/all_responses.json) retains all J/K components, isotope/Hamiltonian checks, same-X2C charges and Mayer orders; [final_comparisons.json](../outputs/final_comparisons.json) contains the derived contrasts, controls and numerical checks. [endpoint_analysis.json](../outputs/endpoint_analysis.json) contains geometry, puckering, harmonic validation and mapped electronic evidence. Native decks, coordinates, complete output and submission/collection records are indexed by [job_index.json](../outputs/job_index.json) and bundled in [native_evidence.tar.gz](../outputs/evidence/native_evidence.tar.gz); their original job directories remain available.

The reproducible managed programs are [build_conformers.py](../code/build_conformers.py), [prepare_refinement.py](../code/prepare_refinement.py), [prepare_controls.py](../code/prepare_controls.py), [parse_couplings.py](../code/parse_couplings.py), [parse_nbo.py](../code/parse_nbo.py), [endpoint_analysis.py](../code/endpoint_analysis.py) and [final_analysis.py](../code/final_analysis.py). The primary native response deck is [coupling_refined.inp](../code/coupling_refined.inp); the tightened check is [coupling_numeric_check.inp](../code/coupling_numeric_check.inp). Analysis uses named JobContext inputs/outputs in the selected core runtime. Local ORCA 6.1 manual sections on NMR spin–spin coupling, relativistic Hamiltonians, basis decontraction and CP-SCF controls, and Gaussian's Population documentation supplied syntax and interpretation conventions.

There were 42 native engine launches, including seven input failures. The initial pilot required coordinates before the EPRNMR block; six first refinement inputs put `Z_Tol` in the wrong block. All failed before SCF, were corrected, and supplied no numerical evidence. One coupling-parser attempt failed because it assumed a fixed order for Sn/C indices; the corrected parser maps both pair orders explicitly. Final native calculations and managed analyses completed. The actual orbital/triplet response tolerances are reported above rather than inferred from input labels.

The investigation establishes the requested six-conformer comparisons and tests the proposed explanations at the stated level. It does not establish experimental absolute accuracy, a complete basis limit, functional independence, solvent or vibrational corrections, an isolated relativistic increment, explicit-SOC corrections, exhaustive butyl-rotamer robustness, or population-averaged couplings. NBO E2 values and hybrid populations remain model-dependent interpretations rather than a quantitative decomposition of J. These limits do not alter the observed opposite oxygen/sulfur trends within the matched calculations.
