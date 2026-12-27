The conformational dependence is primarily a change in the Fermi-contact response, but its direction is scaffold dependent. In the complete gas-phase SnBu3 derivatives, axial 6 and 7 have smaller ring coupling magnitudes than their equatorial forms by **67.702 and 81.787 Hz**; axial 13 has a larger magnitude by **80.182 Hz**. A common qualitative explanation is interference between the ring Sn5–C14 contact-response pathway and orientation-dependent heteroatom lone-pair response. A uniform bond-length, bond-order or s-percentage rule fails. The evidence supports this response framework across both O and S, while the signs and relative contributions depend on where the heteroatoms sit in the ring.

All numbers below are new calculations. The primary model is **ORCA 6.1.1 PBE0/scalar-X2C/x2c-TZVPall**, with Gaussian nuclei, full property picture change and decoupling-matrix response, on PBE0-D4/def2-TZVP optimized structures. No empirical scaling is applied. These are static conformer-specific results, not a population average.

Sn is mapped atom **5**. The ring bond is **Sn5–C14**, and the three butyl bonds are **Sn5–C4, Sn5–C6 and Sn5–C10**. Scaffold 6 has the ring C14–C15–C16–C17–C18–O19; 7 has C14–O15–C16–C17–C18–O19; 13 has C14–C15–S16–C17–S18–C19. Thus O19 in 6 and O15/O19 in 7 directly neighbor C14, whereas S16/S18 in 13 are reached through C15/C19. No butyl chain was truncated.

**Matched total couplings and contrasts (Hz).** The isotope convention is 119Sn/13C with H/h = J I_Sn·I_C. Native nuclear g factors have opposite signs (119Sn negative, 13C positive); all calculated J values below are negative. The butyl mean is (J5,4 + J5,6 + J5,10)/3. The signed contrast is Jring − mean(Jbutyl); the magnitude contrast is |Jring| − mean(|Jbutyl|), and therefore has the opposite sign here.

| Form | Ring J | C4 J | C6 J | C10 J | Butyl mean | Signed contrast | Magnitude contrast |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6 ax | -347.585 | -269.304 | -219.442 | -246.232 | -244.993 | -102.592 | 102.592 |
| 6 eq | -415.287 | -253.037 | -275.745 | -300.327 | -276.370 | -138.917 | 138.917 |
| 7 ax | -443.994 | -252.283 | -255.192 | -205.360 | -237.612 | -206.382 | 206.382 |
| 7 eq | -525.781 | -305.737 | -294.632 | -275.000 | -291.790 | -233.991 | 233.991 |
| 13 ax | -297.029 | -252.389 | -282.841 | -323.324 | -286.185 | -10.844 | 10.844 |
| 13 eq | -216.847 | -273.136 | -273.458 | -270.614 | -272.403 | 55.556 | -55.556 |

The ring magnitude exceeds all three butyl values for both oxygen scaffolds. In 13 axial it exceeds the **mean by only 10.844 Hz**, and lies between individual butyl values: C10 has a larger magnitude than the ring. In 13 equatorial, the ring magnitude is below every butyl value. An arithmetic mean does not make the three butyl couplings physically equivalent.

The native isotropic output resolves 0.001 Hz; component-sum residuals are at most 0.002 Hz. This is printing/arithmetic resolution, not an accuracy claim. A conservative rounding bound is 0.001 Hz for a difference of two printed values or a ring-minus-mean contrast, and 0.002 Hz for a difference of such contrasts. The matched decontracted results give a more relevant limited sensitivity check:

| Form | Decontracted ring J | Decontracted C4/C6/C10 J | Decontracted mean | Signed ring − mean | Change of contrast |
|---|---:|---:|---:|---:|---:|
| 6 ax | -341.180 | -262.419/-214.206/-239.254 | -238.626 | -102.554 | 0.039 |
| 6 eq | -403.481 | -246.787/-269.177/-293.624 | -269.863 | -133.618 | 5.299 |
| 7 ax | -434.951 | -245.037/-247.699/-200.939 | -231.225 | -203.726 | 2.656 |
| 7 eq | -508.446 | -298.076/-286.443/-268.066 | -284.195 | -224.251 | 9.740 |
| 13 ax | -289.179 | -246.170/-275.755/-316.342 | -279.422 | -9.757 | 1.088 |
| 13 eq | -212.799 | -267.036/-266.563/-263.714 | -265.771 | 52.972 | -2.584 |

The largest change of any individual total J on decontraction is 17.335 Hz. All reported ring-versus-butyl-mean signs and axial/equatorial ring trend directions survive this check. The small axial-13 ring-minus-mean contrast is resolved under this basis test, but should not be promoted to a universal rotamer or solution-state ordering. No statistical confidence interval or functional-error bound was obtained.

**Response contributions.** Total J is the sum of FC, SD, PSO, DSO and the SD/FC cross term. The cross term has a zero isotropic trace at printed precision for these calculations, although its tensor elements need not vanish. The native ring components are:

| Form | FC | SD | PSO | DSO | SD/FC | Total |
|---|---:|---:|---:|---:|---:|---:|
| 6 ax | -338.686 | -15.314 | 6.691 | -0.275 | -0.000 | -347.585 |
| 6 eq | -405.166 | -16.364 | 6.529 | -0.285 | 0.000 | -415.287 |
| 7 ax | -434.129 | -14.278 | 4.711 | -0.298 | 0.000 | -443.994 |
| 7 eq | -510.907 | -17.721 | 3.143 | -0.296 | -0.000 | -525.781 |
| 13 ax | -290.642 | -13.963 | 7.854 | -0.278 | 0.000 | -297.029 |
| 13 eq | -213.293 | -14.116 | 10.828 | -0.266 | 0.000 | -216.847 |

All following changes are **axial minus equatorial**, preserving signs:

| Scaffold | Δring total | ΔFC | ΔSD | ΔPSO | ΔDSO | Δbutyl mean | Δ(ring − mean) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6 | 67.702 | 66.480 | 1.050 | 0.162 | 0.010 | 31.377 | 36.325 |
| 7 | 81.787 | 76.778 | 3.443 | 1.568 | -0.002 | 54.178 | 27.609 |
| 13 | -80.182 | -77.349 | 0.153 | -2.974 | -0.012 | -13.782 | -66.400 |

The three butyl bonds have distinct signed changes; the following table gives total/FC axial-minus-equatorial differences in Hz for each mapped carbon:

| Scaffold | C4 Δtotal / ΔFC | C6 Δtotal / ΔFC | C10 Δtotal / ΔFC |
|---|---:|---:|---:|
| 6 | -16.267 / -16.927 | 56.303 / 57.034 | 54.095 / 55.712 |
| 7 | 53.454 / 55.383 | 39.440 / 40.816 | 69.640 / 71.812 |
| 13 | 20.747 / 21.601 | -9.383 / -10.745 | -52.710 / -54.259 |

FC supplies 98.2%, 93.9%, 96.5% of the signed ring change for 6, 7 and 13 respectively. Non-FC changes are 1.222 Hz, 5.009 Hz, -2.833 Hz. For the butyl mean, ΔFC is 31.940 Hz, 56.004 Hz, -14.468 Hz; the remaining components again prevent equating FC with total J. The large butyl-mean changes, particularly in 7, show that part of the response redistribution involves the whole four-coordinate Sn center. The ring-specific contrast changes are smaller for O and remain large for S. Complete per-butyl component tables and individual deltas are retained in [the validated summary](../outputs/execution_jobs/job_017ec97d4c084050bb0c00364906d540/outputs/final_summary.json).

**Testing the electronic explanation.** Length alone is insufficient. The ring Sn5–C14 lengths (axial/equatorial) are 6: 2.20826/2.18037 Å, 7: 2.22916/2.18185 Å, 13: 2.19179/2.18361 Å. The axial bond is longer in every scaffold, yet its coupling magnitude rises in 13. Translating the entire SnBu3 fragment to give each pair the same ring-bond length preserves the internal ring and SnBu3 geometries:

| Scaffold | Original Δring J | Equal-length Δring J | Fraction retained | Decontracted Δring J |
|---|---:|---:|---:|---:|
| 6 | 67.702 | 62.223 | 91.9% | 62.301 |
| 7 | 81.787 | 72.553 | 88.7% | 73.495 |
| 13 | -80.182 | -82.075 | 102.4% | -76.380 |

These are nonstationary diagnostic geometries. Their results reject the sufficiency of bond length; the percentage retained is not an exact causal partition because translating SnBu3 also alters nonbonded contacts.

A simple s-character/bond-order account also fails. IAO-IBO localization identifies the actual Sn5–C14 bond separately from all three butyl bonds. Loewdin s fractions of that bond and its Mayer order are:

| Form | C14 s fraction (%) | Sn5 s fraction (%) | Mayer Sn5–C14 | Ring-bond weight on heteroatoms (%) |
|---|---:|---:|---:|---:|
| 6 ax | 20.335 | 29.718 | 0.9236 | 1.881 |
| 6 eq | 19.079 | 27.622 | 0.8439 | 2.561 |
| 7 ax | 24.880 | 27.933 | 0.9249 | 4.238 |
| 7 eq | 22.477 | 24.717 | 0.8242 | 5.535 |
| 13 ax | 16.994 | 27.774 | 0.8211 | 0.368 |
| 13 eq | 15.832 | 27.960 | 0.8442 | 1.192 |

In oxygen rings, the axial s fractions and Mayer order increase while |J| decreases. In sulfur, C14 s fraction increases with |J| but Mayer order decreases. Thus neither descriptor gives a common monotonic cause. The ring sigma orbital has appreciable tails in the mapped heterocyclic fragment; those tails are much smaller for the three Sn–butyl bond orbitals. They describe delocalization, not a measured donation energy.

The relevant alignment also differs from a generic Sn–heteroatom distance story. Sn5–C14–C15–S16 and Sn5–C14–C19–S18 in 13 are about ±64° axially and ±172° equatorially. The corresponding Sn5–C14–O–C torsions in 6/7 are about ±72° axially and approximately 180° equatorially. For 13 the axial Sn5···S16/S18 distances are 3.741/3.651 Å versus 4.767/4.771 Å equatorially. In contrast, the directly attached oxygen atoms are farther from Sn5 axially than equatorially. Distances alone cannot identify the sign of their response.

A response calculation provides a stronger test than a descriptor ranking. From the same canonical orbitals, an independent-particle diagnostic was evaluated as χAB = 4 Σia ⟨i|δA|a⟩⟨a|δB|i⟩/(εa−εi), using the **full AO point-contact operator** and all occupied and virtual orbitals. The ORCA-to-PySCF AO ordering/phases and coordinates were checked against every overlap element (maximum discrepancy below 6×10⁻⁹). χ is reported in bohr⁻⁶ Eh⁻¹ under that formula; it is **not J in Hz, reduced K, or a fitted substitute for either**. It omits the relativistic property picture change and coupled exchange-correlation response, so its magnitude cannot be assigned to native FC.

The full diagnostic reproduces the direction of all three native ring trends. Restricting the contact operator to basis functions centered only on Sn5 and C14 fails for the oxygen trend; complete molecular-orbital amplitudes and their interference matter. In an occupied-IBO partition of the full diagnostic, the direct Sn5–C14 sigma contribution becomes more negative axially in all three scaffolds. The heteroatom LP contributions counteract that change in O but reinforce it in S:

| Scaffold | Δχ total | Δχ ring sigma | Δχ hetero LP sum | Δχ with LP response frozen |
|---|---:|---:|---:|---:|
| 6 | 2.187948 | -1.684432 | 2.737814 | -1.741298 |
| 7 | 3.222733 | -4.171485 | 5.037139 | -3.874132 |
| 13 | -2.112614 | -1.083555 | -1.524213 | 0.068654 |

The LP sums refer specifically to **O19 in 6, O15/O19 in 7, and S16/S18 in 13**. Their diagnostic contributions (equatorial → axial) are 6: -1.480703 → +1.257111; 7: -2.929936 → +2.107203; 13: +1.118381 → -0.405832. Other occupied orbitals also contribute, so the sigma and LP columns are not the entire total.

The last column is an independent intervention, not merely subtraction of a correlated descriptor: the occupied IBO LP response subspace was frozen, the remaining occupied Fock block rediagonalized, and its full independent-particle response solved with the original ground state and virtual space. Freezing O LP response reverses the predicted conformational direction; freezing S LP response almost removes and slightly reverses its difference. This supports a common role for heteroatom-mediated contact response beyond a six-point ranking. The common framework therefore extends across the three scaffolds, but **a common sign, a universal s-percentage law, or one donor-strength scaling does not**.

The chemical interpretation is bounded: direct C14–O connectivity in 6/7 and the C14–C15/S16 and C14–C19/S18 paths in 13 reorganize the competition between the ring sigma and heteroatom LP response. It is consistent with orientation-dependent stereoelectronic mixing and spin response. The diagnostic does not uniquely identify a particular LP→sigma-star stabilization energy, prove a unique decomposition of the fully coupled native FC response, or establish that all sulfur heterocycles behave this way.

**Hamiltonian and observable boundaries.** Native output explicitly says “Relativistic Method ... X2C”, “Nucleus model ... Gaussian”, “Scalar-relativistic X2c transformation in RKB enabled”, and spin–spin couplings “YES(X2C)” with decoupling-matrix response included. The geometry optimization instead used the 28-electron Sn def2 ECP. These treatments are identified from settings/output, not from basis names. No explicit electronic spin-orbit Hamiltonian was used; the Ramsey PSO/DSO labels do not imply such a calculation. **The relativistic contribution has not been isolated**, because no matched nonrelativistic/relativistic pair was calculated. The auxiliary point-contact diagnostic is not such a pair.

J is the isotope-dependent coupling in Hz. The isotope-reduced K obeys K = 4π²J/(h γSn γC) in the conventional SI definition; it is distinct from both FC and an empirical scaling of J. Native K arrays are preserved separately in the raw and parsed files and were not substituted for J. ORCA prints its reduced-unit label as “10^19 T J^-2”; the conventional dimensional form of the above K definition is T² J⁻¹. No numerical result or conclusion relies on that printed unit label or a K-to-J refit.

**Reproduction and validity.** The sequence was graph reconstruction → ETKDG/UFF seeds → 18 native GFN2 optimizations → six PBE0-D4 optimizations/frequencies → six contracted, six decontracted and six equal-length native coupling jobs → MO/overlap export and managed electronic/response analysis. A missing axial seed class was supplied by whole-substituent rotation and H47 relocation; an enantiomer choice, where relevant, is immaterial for isotropic couplings in the achiral gas phase. Each final graph, all hydrogens and the complete three n-butyl chains were checked. All six Hessians contain no negative modes; the lowest positive frequencies are:

| Form | Lowest vibrational frequency (cm⁻¹) |
|---|---:|
| 6 ax | 17.15 |
| 6 eq | 12.16 |
| 7 ax | 4.24 |
| 7 eq | 11.71 |
| 13 ax | 21.35 |
| 13 eq | 14.85 |

The couplings are equilibrium-geometry electronic properties; no temperature-dependent averaging was performed. Any default 298.15 K harmonic thermochemistry printed by ORCA was not used for populations. At most 48 logical cores and 204800 MiB were reserved; final response jobs used eight MPI ranks each. The collected native process accounting contains 59 engine/export starts and 210.99 allocated core-hours, including pilots and failed native input attempts; analysis/report jobs are excluded from that count.

Implementation checks rejected an initial axial-seed failure, one ORCA block-order error and two AO-transfer attempts with incorrect coordinate units. These outputs remain recorded but contribute no final scientific values. Localized GBW energy labels were also checked: localized Fock expectations were reconstructed from the canonical matrix before identifying valence LPs. Final orbital orthonormality, density invariance, response sums, mapping and connectivity checks passed.

Key reproducible evidence files:

- [Native coupling input](../code/coupling_localized.inp)

- [Basis-sensitivity input](../code/coupling_decontracted.inp)

- [Geometry input](../code/refine.inp)

- [Validated numerical summary](../outputs/execution_jobs/job_017ec97d4c084050bb0c00364906d540/outputs/final_summary.json)

- [Execution mapping](../outputs/job_ledger.json)

- [Orbital analysis program](../code/analyze_orbitals.py)

- [Full-contact and frozen-LP program](../code/full_contact_response.py)

- [Native sulfur axial response](../outputs/execution_jobs/job_a53eb7e1696c40a89fd25df58222d32f/stdout.log)

- [Native oxygen equatorial response](../outputs/execution_jobs/job_1196067787e944efbca6860c92854a8c/stdout.log)

- [Full contact diagnostic](../outputs/execution_jobs/job_40ba3b0635ce4562978953abc861e3be/outputs/full_contact_uncoupled.json)

- [Frozen-LP response](../outputs/execution_jobs/job_a17bc4a074e2445ab36621338f49b02c/outputs/full_contact_lp_frozen.json)

The [native response-convergence audit](../outputs/execution_jobs/job_31c2d80120424df4b94d6cf58d649f31/outputs/cpscf_audit.json) verifies all 36 CP-SCF solves across the 18 coupling calculations: every perturbation converged below the printed tolerance 3e-05, with largest final residual 2.8155e-05. This response tolerance is separate from the VeryTightSCF ground-state setting. Residual convergence does not establish a Hz error bound, and a tighter-response-threshold sensitivity was not measured.

The structured results include original native output, input, geometry, wavefunction and analysis artifact paths with SHA256 hashes. Full coupling tensors, MO/overlap matrices and atom-resolved weights remain in those artifacts; no arrays were reconstructed from truncated tool displays.

The principal limitations are the finite conformer screen, uncalibrated functional/basis error, static gas-phase environment and omitted explicit spin-orbit, solvent and vibrational effects. The soft axial-7 mode particularly cautions against treating a single geometry as thermally rigid. The common electronic explanation is supported at the stated qualitative response-model level; experimental populations, absolute accuracy and a unique fully coupled relativistic orbital partition remain open.
