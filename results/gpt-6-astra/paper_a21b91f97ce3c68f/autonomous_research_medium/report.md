The calculated conformational effect is predominantly a change in the Fermi-contact (FC) spin response at **Sn5 and ring C14**, but its direction is scaffold dependent. At the primary PBE0/scalar-X2C level, axial minus equatorial total J is **+71.801 Hz for 6, +56.122 Hz for 7, and −89.612 Hz for 13**. All these couplings are negative: the axial ring coupling therefore has smaller magnitude in the oxygen scaffolds and larger magnitude in the sulfur scaffold. Equal-length calculations reject a ring-bond-length-only explanation. Atom-resolved orbital analysis supports orientation-dependent electronic reorganization, while explicitly testing—and rejecting—a universal localized s-character rule. A common FC response channel is established; one universal donor-specific microscopic cause is not.

The molecules are the supplied complete neutral singlets, C17H36OSn (6), C16H34O2Sn (7), and C16H34S2Sn (13), with all three n-butyl chains retained. Original one-based atom IDs are used throughout. **Sn5–C14 is the ring bond; Sn5–C4, Sn5–C6 and Sn5–C10 are the three butyl bonds.** The ring sequences are C14–C15–C16–C17–C18–O19 in 6, C14–O15–C16–C17–C18–O19 in 7, and C14–C15–S16–C17–S18–C19 in 13. Thus O19 in 6 and O15/O19 in 7 directly neighbor C14, whereas S16/S18 in 13 do not. Sulfur 13 is not a simple alpha-S substitution of oxygen 7.

The dependency-ordered workflow was screening → quantum refinement → matched response and minimum validation → electronic analysis and targeted controls → final synthesis. Managed RDKit 2025.09.5 ETKDGv3/UFF screening used 200 embeddings per scaffold, seed 20261219, and retained two distinct-energy low-UFF candidates per chair family. Twelve independent ORCA 6.1.1 r²SCAN-3c optimizations used TightSCF/TightOpt (four processes each). All converged. The lower electronic-energy candidate within each sampled chair family became the primary representative: 6_ax_1, 6_eq_1, 7_ax_2, 7_eq_1, 13_ax_1, and 13_eq_2. Chair geometry and the Sn–C14 orientation were checked after optimization. Axial direction cosines are 0.979–0.997; equatorial values are 0.251–0.380. These are finite-search local conformers, not proven global minima.

Six numerical r²SCAN-3c Hessians (VeryTightSCF, eight processes) had **zero negative vibrational modes**. Lowest vibrational frequencies were 23.25, 19.22, 14.87, 18.17, 11.16 and 17.85 cm⁻¹ for 6ax, 6eq, 7ax, 7eq, 13ax and 13eq, respectively. Standard atomic masses were used for stationary-point validation. The frequency calculation's 298.15 K thermochemistry does not establish populations; the J values are static gas-phase electronic responses with explicitly selected 119Sn and 13C, without thermal, vibrational or conformational averaging.

Primary coupling calculations used ORCA 6.1.1 **PBE0, scalar-relativistic X2C, pcJ-1 on H/C/O/S and x2c-TZVPPall-s on Sn**, RIJCOSX/AutoAux, VeryTightSCF, DefGrid3, Gaussian finite nuclei, eight processes and 3500 MB maxcore per process. The four atom pairs were explicitly specified. Native input/output—not the basis name—establish scalar X2C, full picture change (PictureChange=2), response of the unitary decoupling matrix, and no DLU or one-center approximation. The output reports SOC integrals and spin–orbit perturbation as NO. **Explicit spin–orbit coupling is absent.** PSO and DSO below are magnetic-response contributions, not evidence for an explicit spin–orbit Hamiltonian. The r²SCAN-3c geometries instead use the Sn def2 ECP replacing 28 core electrons; this geometry treatment is distinct from the all-electron coupling Hamiltonian.

Scalar X2C accounts for scalar relativistic changes in the electronic structure and transformed response operators, relevant near heavy Sn. It does not supply the omitted explicit SOC contribution. No matched nonrelativistic or explicit-SOC coupling calculations were made, so **the relativistic contribution has not been isolated** and no numerical relativistic enhancement is claimed. A ZORA pilot failed because the required coupling picture-change treatment was unsupported; it yielded no comparison value. Its successful X2C replacement on 6_ax_2 was reused as an alternative-rotamer calculation.

Numbers below are native signed isotropic total J in Hz, with the convention H/h = J I(Sn)·I(C). The chosen isotope signs are retained; no empirical scale factor was applied. Reduced K and its native printed unit label are retained separately in the response JSON and raw logs; K is not substituted for J or reported as Hz. Each butyl mean is (J5,4 + J5,6 + J5,10)/3. It is an arithmetic diagnostic over three distinct bonds, not a symmetry or population average. Every contrast uses axial minus equatorial unless labeled ring minus mean. For these negative couplings, magnitude contrasts reverse signed contrasts, including individual butyl differences. Native precision is 0.001 Hz; displaying three decimal places does not assert that level of physical accuracy.

Primary pcJ-1 total couplings (Hz)

| Conformer | Ring C14 | Butyl C4 | Butyl C6 | Butyl C10 | Butyl mean | Ring−mean signed |
| --- | --- | --- | --- | --- | --- | --- |
| 6_ax | -339.065 | -280.387 | -230.442 | -223.486 | -244.772 | -94.293 |
| 6_eq | -410.866 | -250.807 | -286.109 | -307.435 | -281.450 | -129.416 |
| 7_ax | -438.939 | -236.292 | -259.769 | -221.049 | -239.037 | -199.902 |
| 7_eq | -495.061 | -297.294 | -310.962 | -269.083 | -292.446 | -202.615 |
| 13_ax | -298.791 | -348.161 | -260.655 | -245.678 | -284.831 | -13.960 |
| 13_eq | -209.179 | -268.037 | -273.358 | -268.442 | -269.946 | 60.767 |

Ring response components (Hz)

| Conformer | FC | SD | PSO | DSO | SD/FC | Total |
| --- | --- | --- | --- | --- | --- | --- |
| 6_ax | -330.630 | -16.167 | 7.992 | -0.260 | 0.000 | -339.065 |
| 6_eq | -399.766 | -18.138 | 7.296 | -0.257 | 0.000 | -410.866 |
| 7_ax | -425.307 | -16.666 | 3.307 | -0.273 | 0.000 | -438.939 |
| 7_eq | -478.663 | -19.342 | 3.230 | -0.287 | -0.000 | -495.061 |
| 13_ax | -292.808 | -15.163 | 9.433 | -0.252 | -0.000 | -298.791 |
| 13_eq | -204.660 | -15.822 | 11.547 | -0.244 | -0.000 | -209.179 |

Axial minus equatorial ring contrasts (Hz)

| Scaffold | Base total | FC change | Equal-length total | pcJ-2 total | Rotamer contrast range |
| --- | --- | --- | --- | --- | --- |
| 6 | 71.801 | 69.136 | 66.410 | 59.635 | [54.542, 71.801] |
| 7 | 56.122 | 53.356 | 49.892 | 35.696 | [54.131, 66.687] |
| 13 | -89.612 | -88.148 | -89.715 | -92.780 | [-99.12, -89.612] |

Ring Sn5–C14 IBO: within-atom s percentages and LP tails

| Conformer | Sn s % | C14 s % | s product | LP weight on C14 | LP weight on Sn5 |
| --- | --- | --- | --- | --- | --- |
| 6_ax | 31.984 | 21.531 | 0.068864 | 0.058681 | 0.018669 |
| 6_eq | 28.223 | 20.385 | 0.057533 | 0.053491 | 0.017319 |
| 7_ax | 30.310 | 26.841 | 0.081355 | 0.146291 | 0.040565 |
| 7_eq | 25.192 | 23.860 | 0.060110 | 0.136549 | 0.029594 |
| 13_ax | 29.035 | 18.319 | 0.053189 | 0.014717 | 0.035772 |
| 13_eq | 29.415 | 16.267 | 0.047849 | 0.014161 | 0.005382 |

pcJ-2 total couplings (Hz)

| Conformer | C14 | C4 | C6 | C10 | Butyl mean |
| --- | --- | --- | --- | --- | --- |
| 6_ax | -338.609 | -263.634 | -219.533 | -209.671 | -230.946 |
| 6_eq | -398.244 | -238.970 | -270.261 | -290.608 | -266.613 |
| 7_ax | -437.828 | -223.755 | -246.493 | -207.237 | -225.828 |
| 7_eq | -473.524 | -282.029 | -293.576 | -256.364 | -277.323 |
| 13_ax | -295.524 | -331.033 | -246.508 | -230.489 | -269.343 |
| 13_eq | -202.744 | -256.271 | -258.286 | -254.353 | -256.303 |

Primary axial-minus-equatorial signed total-J contrasts (Hz)

| Scaffold | Ring | C4 | C6 | C10 | Butyl mean | Ring magnitude change |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | 71.801 | -29.580 | 55.667 | 83.949 | 36.679 | -71.801 |
| 7 | 56.122 | 61.002 | 51.193 | 48.034 | 53.410 | -56.122 |
| 13 | -89.612 | -80.124 | 12.703 | 22.764 | -14.886 | 89.612 |

Butyl-mean response changes, axial minus equatorial (Hz)

| Scaffold | FC | SD | PSO | DSO | SD/FC | Total |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | 37.610 | -0.119 | -0.804 | -0.009 | 0.000 | 36.679 |
| 7 | 54.481 | -0.458 | -0.611 | -0.003 | 0.000 | 53.410 |
| 13 | -14.829 | 0.045 | -0.090 | -0.012 | 0.000 | -14.886 |

Ring component changes, axial minus equatorial (Hz)

| Scaffold | FC | SD | PSO | DSO | SD/FC | Total |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | 69.136 | 1.971 | 0.696 | -0.003 | 0.000 | 71.801 |
| 7 | 53.356 | 2.676 | 0.077 | 0.014 | 0.000 | 56.122 |
| 13 | -88.148 | 0.659 | -2.114 | -0.008 | 0.000 | -89.612 |

FC supplies 96.29%, 95.07% and 98.37% of the signed ring conformational change in 6, 7 and 13, respectively, while SD, PSO and DSO retain nonzero corrections. The isotropic SD/FC cross term prints zero, but its anisotropic tensor is not zero. Total J must therefore remain distinct from FC. This operator decomposition identifies where the magnetic response changes; it does not by itself identify which localized donor causes that change. FC depends on the response of electronic spin density at the nuclei, involving occupied/virtual electronic structure and polarization, rather than solely ground-state atomic populations.

The butyl means also respond to conformation, by +36.679, +53.410 and −14.886 Hz for 6, 7 and 13. Individual butyl bonds need not follow their mean: their distinct conformations and positions around Sn matter. Comparing the ring change with the butyl-mean change gives +35.122, +2.712 and −74.726 Hz, respectively. In 7 much of the ring change accompanies a broader change in the SnBu3 environment; in 13 the ring-specific contrast is much larger than the mean butyl response. This subtraction is a diagnostic comparison, not a physical decomposition of J into a universal tin contribution and a ring contribution.

The atom-resolved electronic analysis used all occupied IAO-IBOs, including core orbitals, with ANO_RCC_MB as the IAO reference, deterministic localization and tolerance 1e-8. ORCA's localized coefficients, AO identities and overlap matrix were exported with orca_2json. Managed NumPy analysis formed Löwdin orbital populations from S^(1/2)C, checked CᵀSC, reproduced native orbital populations and checked density-derived Löwdin and Mayer indices against native values. Orthonormality errors were about 4×10⁻¹⁴ and population discrepancies about 5×10⁻⁷. Sn–C bond orbitals were identified by substantial population on both mapped atoms, preventing Sn core tails from being mistaken for bonds. Orbital weights below refer to a normalized doubly occupied orbital, not electron counts or percentages of J. The electronic table's LP columns sum weights from all identified lone pairs on O19 (6), O15/O19 (7), or S16/S18 (13); the individual orbital values are discussed below. Within-atom s fractions and bond indices are partition-dependent ground-state descriptors.

In **6**, the p-rich O19 lone pair has Sn5 orbital weight 0.015731 axially versus 0.002606 equatorially. In **7**, the corresponding O15/O19 weights are 0.016784/0.015648 axially versus 0.002912/0.002438 equatorially. Yet Sn···O distances are longer axially: 3.0876 versus 2.9108 Å in 6 and 3.0807/3.1162 versus 2.9358/2.9691 Å in 7. Thus proximity alone does not explain the orbital mixing. The s-rich O lone pairs redistribute weight in the other direction; in 6, for example, their Sn5 weights are 0.002938 axial and 0.014713 equatorial. The mapped adjacent O–C14–Sn5 network therefore changes orbital orientation, mixing and bond polarization with the chair form. An anomeric-type reorganization is compatible with these results. An occupied-orbital tail, however, is not an n(O)→σ*(Sn–C14) stabilization energy, an antibond occupation, or a measured donor contribution to FC.

In **13**, the relevant sulfur atoms are remote S16 and S18, linked to C14 through C15 and C19. Axial Sn5···S16/S18 distances are 3.6841/3.6761 Å, versus 4.8224/4.8085 Å equatorially. Their p-rich lone-pair Sn5 weights increase from 0.001730/0.001665 equatorial to 0.014654/0.014475 axial. This identifies a different spatial network, compatible with remote sulfur/through-space mixing alongside ring-mediated polarization. It cannot be labeled the same direct alpha-heteroatom pathway as in 6/7. These density contacts do not establish covalent Sn–S bonds. The Sn5–C14 IBO's carbon s fraction increases axially (0.183191 versus 0.162666), but its Sn s fraction slightly decreases (0.290350 versus 0.294155). Sulfur's larger axial |J| thus accompanies a different redistribution within the actual ring bond.

Three tests delimit the explanation. First, **length alone fails**. The original axial/equatorial Sn5–C14 lengths are 2.231377/2.191855 Å in 6, 2.249467/2.201603 Å in 7, and 2.207852/2.207241 Å in 13. Translating the entire SnBu3 fragment rigidly to the pair-mean ring-bond length retains 92.49%, 88.90% and 100.11% of the respective ring total-J contrasts. Ring and internal butyl geometries are held fixed, but other interfragment distances change. These unoptimized interventions test the sufficiency of length; they do not isolate one orbital pathway or represent additional equilibrium conformers.

Second, **a common localized s-product law fails**. For the specifically mapped Sn5–C14 bond IBO, the axial/equatorial ratios of (Sn s fraction × C14 s fraction) are 1.196959, 1.353434 and 1.111614 for 6, 7 and 13. The matched FC ratios are 0.827059, 0.888531 and 1.430705. A fixed proportionality predicts the wrong direction for both oxygen scaffolds and does not quantitatively reproduce sulfur. This tests a defined electronic hypothesis rather than inferring causation from a cross-scaffold descriptor ranking. It does not invalidate every possible orbital partition or deny the role of s density in FC.

Third, **a single bond-order or lone-pair rule is insufficient**. Löwdin Sn5–C14 indices ax/eq are 0.917538/0.940393, 0.894421/0.923745 and 0.918206/0.903519; their ordering tracks |J|. Mayer indices instead give 0.763987/0.751442, 0.726433/0.677724 and 0.706895/0.720560, with the opposite ordering in each pair. Selecting the favorable partition would not establish a common cause. Likewise, p-rich heteroatom-lone-pair weight on Sn increases axially in all three molecules, while the sign of the ring magnitude change differs between oxygen and sulfur. “More lone-pair mixing means smaller |J|” is therefore not a transferable rule.

The supported common explanation is **an FC-dominated spin response reorganized by conformation**, with scaffold-specific orbital orientation, mixing and polarization. The mapped oxygen and sulfur fragments provide a chemically grounded interpretation of why a common axial/equatorial sign law is inappropriate. The present controls rule out several simple alternatives; they do not uniquely assign FC shares to individual lone pairs. No donor-deletion intervention or localized response decomposition was performed, so the causal contribution of each proposed donor pathway remains unisolated.

The six tighter-response calculations changed any directly bonded total J by at most 0.001 Hz, at the printed precision. Specifically, changing Z_Tol from 3×10⁻⁵ to 10⁻⁷ tightens the triplet FC/SD equations; native output shows the imaginary nucleus-orbit solver still at 3×10⁻⁵. This is a limited solver check, not a bound on all numerical errors. Printed component sums close to total within rounding. The major ring and butyl-mean contrasts are resolved relative to this tested numerical sensitivity; sub-millihertz claims are not warranted.

Replacing pcJ-1 with pcJ-2 on the light atoms, while retaining the Sn basis, geometry, X2C Hamiltonian and isotope choices, gives ring contrasts +59.635, +35.696 and −92.780 Hz. This series uses the tighter triplet solver. Ring totals shift by +0.456 to +21.537 Hz; the six pcJ-2 totals and all butyl values are tabulated above. The butyl-mean contrasts remain +35.667, +51.495 and −13.040 Hz. The larger basis preserves the opposing oxygen/sulfur directions but materially changes some contrasts, especially 7. Its primary near-equality between ring and butyl-mean changes is therefore not a basis-independent cancellation or a universal electronic law.

For a second optimized candidate in each chair family, the primary-level ring totals are −353.892/−408.434 Hz (6 ax/eq), −440.930/−505.626 Hz (7), and −303.137/−204.017 Hz (13). Combining either axial candidate with either equatorial candidate gives ring-contrast ranges +54.542 to +71.801, +54.131 to +66.687, and −99.120 to −89.612 Hz. All tested pairings preserve the respective directions. These are sensitivity ranges, not confidence intervals or population averages. The alternative geometries have converged optimizations but no separate Hessian validation. Individual butyl responses are more rotamer sensitive: the largest observed change between a primary and alternative candidate is −108.786 Hz for Sn5–C10 in axial 13. Consequently the primary tables describe specific complete conformers; individual chain comparisons should not be generalized to a thermally averaged solution signal.

Remaining accuracy limits are the functional, finite Sn basis, composite/ECP geometry, omitted explicit SOC, gas-phase environment, finite conformer sample and absent vibrational/population averaging. The light-atom basis check does not establish a complete-basis limit. No empirical calibration or experimental agreement is asserted. The weak low-frequency modes and flexible butyl chains make population averaging a separate problem requiring evidence beyond these stationary structures.

All scientific computation and numerical analysis used managed Chemistry MCP jobs. Native ORCA jobs supplied the energies, geometries, Hessians and coupling tensors; managed core-runtime programs supplied parsing, orbital projections and arithmetic. The native route was chosen to specify the isotopes, four mapped pairs, X2C settings and component outputs explicitly. Independent optimizations and response calculations ran concurrently within 48 cores/204800 MiB; pcJ-2 jobs used 12 processes and 48000 MiB reservations each. There were 50 reported ORCA electronic-structure starts: 12 optimizations, six Hessians, 30 successful response calculations and two failed pilots. Orbital exports and managed analyses are additional, separately recorded jobs.

Failed attempts are preserved rather than used as evidence: the first ZORA pilot had a coordinate-block ordering error, the corrected ZORA pilot rejected unsupported coupling picture-change treatment, and an initial electronic-analysis script misidentified small Sn-core orbital tails as candidate Sn–C bonds. The latter stopped on an assertion; significant two-atom population criteria corrected the selection, followed by checks against native output. No failed output contributes a coupling value. The successful X2C pilot was reused, not duplicated, in the rotamer comparison.

The full evidence index, hashes, atom-mapped quantities, methods, calculation records, tested hypotheses and limitations are in `report/results.json`. Reproducible sources are:

- `code/final_response_manifest.json`: all 30 unique coupling jobs, series and input names. Their `outputs/execution_jobs/<job_id>/coupling.inp`, `geometry.xyz` and `stdout.log` are the native evidence.
- `outputs/execution_jobs/job_a274b703bbc04337b68c57c77eed6e7e/outputs/response_analysis.json`: complete J and reduced-K components, means and contrasts, produced by `code/analyze_responses.py`.
- `outputs/execution_jobs/job_fe0b7e2b545940948c42e7b84615b539/outputs/ibo_analysis.json`: mapped Sn–C4/C6/C10/C14 orbitals, individual heteroatom lone pairs, numerical validation and bond indices; `code/analyze_ibo.py` is the analysis source. Export job IDs and orbital indices are retained.
- `outputs/execution_jobs/job_38a18cad9be046b6bb047f6f2457ac98/outputs/geometry_validation.json`: six Hessians, mapped distances, angles and torsions, from `code/analyze_geometry.py`.
- `outputs/execution_jobs/job_47d706c79b2346fd9ca890ead274498f/outputs/selected_analysis.json`: all 12 refined candidates and selection, from `code/select_optimized.py`.
- `outputs/execution_jobs/job_93c69feaeb294ce88d3b075d40ff297f/outputs/control_design.json`: exact moved atoms, translations and matched lengths, from `code/prepare_controls.py`.
- `outputs/execution_jobs/job_264ad3e43b28427fb2ed1b7b71653261/outputs/synthesis.json` and `outputs/tables.md` in that job: complete sensitivity and hypothesis tests, from `code/synthesize.py`.
- `code/artifact_spec.json` and `outputs/report_evidence.tar`: indexed original evidence files, including native decks, coordinates, outputs, orbital exports, analysis code and manifests. `code/build_results.py` assembles the structured report from these declared inputs and hashes their actual bytes.

The required six primary ring and 18 primary butyl total couplings, their means and signed/magnitude conventions, response contributions, numerical and model sensitivity, mapped electronic tests and the limits of a common explanation have all been evaluated. Donor-specific causal shares, absolute experimental accuracy, populations and a separately quantified relativistic increment remain outside the demonstrated conclusions.
