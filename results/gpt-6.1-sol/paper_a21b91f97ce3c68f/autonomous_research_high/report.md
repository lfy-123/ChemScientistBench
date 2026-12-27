The calculated ring coupling reverses its conformational preference between the oxygen and sulfur scaffolds. For complete derivatives **6 and 7, equatorial has the larger |119Sn–13C J|; for 13, axial has the larger |J|**. The signed axial-minus-equatorial ring contrasts are +70.573, +61.533 and −112.895 Hz, respectively. Fermi contact (FC) accounts for most of each change, but total J includes measurable non-FC corrections. Matching the ring Sn–C distances preserves most of the differences. Atom-resolved evidence supports oxygen lone-pair donation into the ring Sn–C antibond in axial 6/7, and a different, ring-bond-to-C–S-antibond delocalization in equatorial 13. A universal bond-length or s-character-product rule fails. The common explanation therefore reaches FC-sensitive stereoelectronic response, with scaffold-dependent donor/acceptor pathways; it does not establish one shared microscopic cause or a unique orbital contribution in Hz.

All numbers below are calculated, unscaled, static isolated-molecule results. The supplied identities contain no reference coupling values. There is no experimental calibration, solvent model, population weighting or empirical coupling scaling.

**Molecules, atom mapping and physically justified forms.** Atom numbers throughout are the supplied one-based atom IDs, also preserved in the XYZ files. Sn is **5**. The ring coupling bond is **Sn5–C14**; the three butyl coupling bonds are **Sn5–C4, Sn5–C6 and Sn5–C10**. The complete formulas are C17H36OSn (6), C16H34O2Sn (7) and C16H34S2Sn (13). Every calculation retains all three n-butyl chains and all hydrogens, with charge 0 and singlet multiplicity.

The rings are C14–C15–C16–C17–C18–O19 in 6; C14–O15–C16–C17–C18–O19 in 7; and C14–C15–S16–C17–S18–C19 in 13, with closure to C14. Thus oxygen is directly adjacent to C14, whereas the sulfur atoms in 13 are separated from C14 by C15/C19. This constitutional difference matters when transferring an orbital explanation.

The workflow generated mapped chairs using ETKDGv3/UFF, screened eleven independent complete-molecule candidates using GFN2-xTB, and refined the lowest screened candidate in each axial/equatorial basin using r2SCAN-3c. The six optimized endpoints retain the intended chair assignments and are harmonic local minima. The axis cosine is the absolute cosine between C14→Sn5 and the best-fit ring-plane normal; the axial and equatorial assignments are geometrically distinct:

| Form | Sn5-C14 / Angstrom | Axis cosine | Lowest internal / cm^-1 | Negative frequencies |
| --- | --- | --- | --- | --- |
| 6_axial | 2.230 | 0.975 | 23.110 | 0 |
| 6_equatorial | 2.195 | 0.343 | 20.870 | 0 |
| 7_axial | 2.250 | 0.978 | 14.780 | 0 |
| 7_equatorial | 2.198 | 0.381 | 20.980 | 0 |
| 13_axial | 2.207 | 0.999 | 12.800 | 0 |
| 13_equatorial | 2.208 | 0.265 | 22.930 | 0 |

Distances are displayed to 0.001 Å; full precision is retained in the managed geometry analysis. The lowest modes are soft but positive. Zero negative frequencies, converged optimization and correct constitution establish suitable local conformers, not global minima. Butyl rotamers were screened finitely; ring-chair comparisons also include the associated side-chain reorganization. The frequencies use default native atomic masses, while the coupling response explicitly uses the requested isotopes.

**Plan, methods and actual relativistic treatment.** The dependency order was screening → geometry refinement → stationary-point validation and independent responses/electronic analyses → sensitivity and controlled geometric test → final comparison. The successful axial 6 X2C pilot was reused in the baseline set. Independent xTB inputs were grouped in a batch; independent native jobs were submitted concurrently within the 48-core/204800-MiB envelope. Most quantum jobs used eight cores and maxcore 3000 MB; xTB used four cores. Managed analysis jobs used one core except the initial embedding. All numerical parsing, orbital algebra, contrasts and table generation ran through Chemistry MCP programmable jobs with declared inputs/outputs; native calculations ran through managed Action/native jobs.

RDKit 2025.09.5 ETKDGv3 used 160 embedding attempts per identity, seed 610713, pruning RMS 0.35 Å, followed by UFF minimization up to 1500 iterations and chair classification. GFN2-xTB used verytight optimization, charge 0 and no unpaired electrons. ORCA 6.1.1 refinement used r2SCAN-3c TightSCF TightOpt (def2-mTZVPP, D4, gCP), followed by harmonic Hessians with DEFGRID3 and 298.15 K thermochemistry. **Native geometry output identifies a Sn def2 effective core potential replacing 28 core electrons. This is the geometry treatment.**

The baseline coupling calculation is **ORCA 6.1.1 B3LYP/scalar-X2C/x2c-TZVPall**, AutoAux, RIJCOSX, VeryTightSCF, DEFGRID3, at those optimized geometries. The input requests ssall for Sn5 isotope 119 and C4/C6/C10/C14 isotope 13, four explicit pairs, and PrintReducedCoupling true. Native output states “Scalar-relativistic X2c transformation in RKB enabled”, “Response of the unitary decoupling matrix: on”, and finite-nucleus model off; the input processing activates picture-change corrections. The electronic spin–orbit perturbation is reported NO. **The successful coupling calculation is all-electron scalar X2C with point nuclei, not an ECP coupling calculation and not an explicit-SOC calculation.** This conclusion comes from settings/output, not the basis name.

Scalar relativity and operator picture change are included in the reported response. Explicit electronic SOC and finite-nucleus effects are not tested. No comparable nonrelativistic J calculation was performed successfully, so **the relativistic contribution has not been isolated**, and no numerical relativistic enhancement is claimed. PSO/DSO response labels do not establish an explicit electronic spin–orbit Hamiltonian. Two exploratory ZORA pilots yielded no couplings: `job_07ecb129b25f483c835628c80d787daa` failed because nuclei were specified before coordinates, and corrected `job_28ee2d259b7e4a36ad3103b845ad191b` reached an unsupported ZORA coupling picture-change implementation. Their native diagnostics are retained and excluded from results.

The sign convention is H/h = J I_A·I_B, with dimensionless nuclear spin operators. ORCA explicitly prints 13C and 119Sn, nuclear g factors approximately +1.405 and −2.095. The isotope-specific total J values are negative. Therefore a positive signed axial-minus-equatorial contrast means a smaller axial magnitude. Couplings are static response properties, with no assigned thermodynamic population temperature; 298.15 K applies only to harmonic thermochemistry.

**All six conformers and all four directly bonded carbons.** The following entries are total isotropic J in Hz, not FC alone. The butyl mean is exactly [J(Sn5,C4)+J(Sn5,C6)+J(Sn5,C10)]/3, rounded for display. It is an arithmetic mean over three bonds within one conformer, not a conformational population average.

| Scaffold/form | Ring C14 J | Butyl C4 J | Butyl C6 J | Butyl C10 J | Butyl mean J |
| --- | --- | --- | --- | --- | --- |
| 6_axial | -311.866 | -184.127 | -236.111 | -199.129 | -206.456 |
| 6_equatorial | -382.439 | -238.747 | -224.658 | -274.865 | -246.090 |
| 7_axial | -412.166 | -212.330 | -209.385 | -167.259 | -196.325 |
| 7_equatorial | -473.699 | -277.826 | -267.690 | -240.947 | -262.154 |
| 13_axial | -283.291 | -222.985 | -319.367 | -223.661 | -255.338 |
| 13_equatorial | -170.396 | -236.032 | -236.626 | -231.973 | -234.877 |

Define delta J = J_axial−J_equatorial and delta |J| = |J_axial|−|J_equatorial|. “Ring−mean” uses signed ring total minus the signed butyl mean in that same conformer; its magnitude contrast is the negative of the displayed signed number because all four couplings are negative.

| Scaffold | Ring delta J | Ring delta \|J\| | C4 delta J | C6 delta J | C10 delta J | Mean delta J | Mean delta \|J\| | Ring-mean axial | Ring-mean equatorial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | 70.573 | -70.573 | 54.620 | -11.453 | 75.736 | 39.634 | -39.634 | -105.410 | -136.349 |
| 7 | 61.533 | -61.533 | 65.496 | 58.305 | 73.688 | 65.830 | -65.830 | -215.841 | -211.545 |
| 13 | -112.895 | 112.895 | 13.047 | -82.741 | 8.312 | -20.461 | 20.461 | -27.953 | 64.481 |

The individual butyl bonds do not respond identically. In 6, C6 changes in the opposite signed direction from C4/C10. In 13, the larger axial butyl mean magnitude is driven by **Sn5–C6**; Sn5–C4 and Sn5–C10 instead have smaller axial magnitudes. The arithmetic mean must not be interpreted as three equivalent Sn–C environments. In equatorial 13, the ring magnitude is also smaller than the butyl mean, unlike the two oxygen endpoints. These are properties of the selected complete conformers, including their side-chain arrangements.

**Which response terms change.** Ring contributions and totals, in Hz:

| Form | Ring FC | Ring SD | Ring PSO | Ring DSO | Ring total |
| --- | --- | --- | --- | --- | --- |
| 6_axial | -304.030 | -15.593 | 8.029 | -0.271 | -311.866 |
| 6_equatorial | -371.485 | -17.290 | 6.608 | -0.272 | -382.439 |
| 7_axial | -402.192 | -14.614 | 4.927 | -0.286 | -412.166 |
| 7_equatorial | -458.247 | -18.375 | 3.209 | -0.286 | -473.699 |
| 13_axial | -277.592 | -14.433 | 9.005 | -0.271 | -283.291 |
| 13_equatorial | -165.444 | -15.393 | 10.688 | -0.247 | -170.396 |

The axial-minus-equatorial component changes for the ring, each butyl bond and the arithmetic butyl mean are:

| Scaffold | Region | delta FC | delta SD | delta PSO | delta DSO | delta total | delta(total-FC) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | ring C14 | 67.455 | 1.697 | 1.421 | 0.001 | 70.573 | 3.118 |
| 6 | butyl C4 | 56.423 | -0.293 | -1.503 | -0.006 | 54.620 | -1.803 |
| 6 | butyl C6 | -12.388 | 0.215 | 0.731 | -0.010 | -11.453 | 0.935 |
| 6 | butyl C10 | 78.413 | -0.647 | -2.032 | 0.002 | 75.736 | -2.677 |
| 6 | butyl mean | 40.816 | -0.242 | -0.935 | -0.005 | 39.634 | -1.182 |
| 7 | ring C14 | 56.055 | 3.761 | 1.718 | 0.000 | 61.533 | 5.478 |
| 7 | butyl C4 | 67.420 | -0.635 | -1.283 | -0.006 | 65.496 | -1.924 |
| 7 | butyl C6 | 60.161 | -0.419 | -1.431 | -0.005 | 58.305 | -1.856 |
| 7 | butyl C10 | 77.346 | -0.783 | -2.867 | -0.010 | 73.688 | -3.658 |
| 7 | butyl mean | 68.309 | -0.612 | -1.860 | -0.007 | 65.830 | -2.479 |
| 13 | ring C14 | -112.148 | 0.960 | -1.683 | -0.024 | -112.895 | -0.747 |
| 13 | butyl C4 | 14.601 | -0.355 | -1.184 | -0.015 | 13.047 | -1.554 |
| 13 | butyl C6 | -84.315 | 0.841 | 0.753 | -0.020 | -82.741 | 1.574 |
| 13 | butyl C10 | 7.393 | 0.129 | 0.801 | -0.010 | 8.312 | 0.919 |
| 13 | butyl mean | -20.774 | 0.205 | 0.123 | -0.015 | -20.461 | 0.313 |

FC supplies the dominant ring changes: +67.455, +56.055 and −112.148 Hz for 6, 7 and 13. SD and PSO account for most of the remaining ring changes; DSO changes little. The dominant FC change is therefore close to, but distinct from, the total contrast. The same distinction applies to the individual butyl bonds and means. Full endpoint component data are in the response JSON/CSV. The mixed SD/FC contribution has zero isotropic trace at the printed precision; its anisotropic tensor is not zero. Managed parsing checks the sum of all isotropic terms against total, allowing native rounding (residuals about 0.001 Hz). Total J is never replaced by the FC value.

**Resolution under a second response protocol.** At the identical endpoint geometries, the second protocol uses x2c-TZVPall-s, ExtremeSCF, AngularGrid7, IntAcc6 and EPRNMR Tol1e-9, with the same B3LYP/scalar-X2C/isotopes. This changes basis and numerical settings together, so their separate effects are not isolated. Its total J values in Hz are:

| Form | Tight ring J | Tight C4 J | Tight C6 J | Tight C10 J | Tight butyl mean |
| --- | --- | --- | --- | --- | --- |
| 6_axial | -304.182 | -172.835 | -223.852 | -188.293 | -194.993 |
| 6_equatorial | -372.442 | -227.065 | -214.132 | -262.459 | -234.552 |
| 7_axial | -406.790 | -200.071 | -196.876 | -156.091 | -184.346 |
| 7_equatorial | -464.315 | -264.921 | -255.091 | -229.150 | -249.721 |
| 13_axial | -274.676 | -211.036 | -306.458 | -212.139 | -243.211 |
| 13_equatorial | -161.699 | -223.786 | -224.647 | -219.262 | -222.565 |

The resulting signed contrast comparison is:

| Scaffold | C atom/mean | Baseline delta J | Tight delta J | Absolute contrast shift | Same sign |
| --- | --- | --- | --- | --- | --- |
| 6 | 4 | 54.620 | 54.230 | 0.390 | yes |
| 6 | 6 | -11.453 | -9.720 | 1.733 | yes |
| 6 | 10 | 75.736 | 74.166 | 1.570 | yes |
| 6 | 14 | 70.573 | 68.260 | 2.313 | yes |
| 6 | butyl_mean | 39.634 | 39.559 | 0.076 | yes |
| 7 | 4 | 65.496 | 64.850 | 0.646 | yes |
| 7 | 6 | 58.305 | 58.215 | 0.090 | yes |
| 7 | 10 | 73.688 | 73.059 | 0.629 | yes |
| 7 | 14 | 61.533 | 57.525 | 4.008 | yes |
| 7 | butyl_mean | 65.830 | 65.375 | 0.455 | yes |
| 13 | 4 | 13.047 | 12.750 | 0.297 | yes |
| 13 | 6 | -82.741 | -81.811 | 0.930 | yes |
| 13 | 10 | 8.312 | 7.123 | 1.189 | yes |
| 13 | 14 | -112.895 | -112.977 | 0.082 | yes |
| 13 | butyl_mean | -20.461 | -20.646 | 0.185 | yes |

Every ring and individual butyl contrast sign survives. The contrasts are resolved relative to this tested protocol variation; even the smaller individual butyl differences keep their signs. Absolute values shift by roughly 5–13 Hz, while contrasts generally shift less. These two-protocol ranges are sensitivity evidence, not confidence intervals, complete basis limits, full absolute-error bounds or functional validation. Native isotope-specific totals remain unscaled.

**Independent electronic analyses and a failed universal descriptor.** Gaussian 16 C.01 B3LYP/DGDZVP all-electron, nonrelativistic NBO 3.1 analysis was run at each identical endpoint geometry. This provides mapped bonding/antibonding occupancies, atom-side hybrids and donor/acceptor E2 terms. It is complementary model evidence from a different Hamiltonian and basis; it does not measure the relativistic change in J.

Separately, ORCA IAO-IBO localization used the exact converged baseline X2C wavefunctions without further SCF iterations. Canonical/localized MO coefficients and overlap matrices were exported through orca_2json. Managed NumPy analysis verified occupied-projector invariance to approximately 10^-13, then computed symmetric Löwdin atom/orbital populations. An IBO s-weight product multiplies the Sn-side and carbon-side s populations of the mapped bond orbital, including their atom weights. It is distinct from the product of NBO atom-normalized hybrid s fractions; neither is itself FC.

For the actual ring bond Sn5–C14:

| Form | Ring sigma occupancy | Ring sigma* occupancy | Sn s % | C14 s % | NBO s product | X2C IBO s-weight product | LP to ring sigma* printed E2 sum / kcal mol^-1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6_axial | 1.93386 | 0.08134 | 24.63 | 21.40 | 0.05270820 | 0.01127702 | 10.60 |
| 6_equatorial | 1.93196 | 0.04517 | 23.79 | 21.56 | 0.05129124 | 0.00935562 | unprinted |
| 7_axial | 1.94551 | 0.09547 | 23.11 | 25.65 | 0.05927715 | 0.01280010 | 19.04 |
| 7_equatorial | 1.93442 | 0.03926 | 22.43 | 25.54 | 0.05728622 | 0.01009928 | unprinted |
| 13_axial | 1.91643 | 0.07155 | 24.30 | 19.00 | 0.04617000 | 0.00820569 | 2.46 |
| 13_equatorial | 1.88071 | 0.05392 | 24.15 | 17.47 | 0.04219005 | 0.00753164 | unprinted |

Both s-product definitions are larger axially in all three scaffolds. They predict the wrong magnitude direction for the oxygen couplings. Thus a single monotonic “more Sn–C s-character → larger |J|” descriptor rule is refuted for this set, even when the descriptor is obtained from the actual X2C occupied space. This does not contradict the contact nature of FC: the coupled response depends on electronic perturbations, virtual-state mixing, polarization and excitation denominators, which an occupied ground-state s fraction alone does not describe. No fitted correlation or scaling is used to repair this failure.

**Oxygen-specific interpretation, mapped to C14.** In axial 6 the actual NBO donors are the two lone pairs on **O19**, with printed n(O19)→sigma*(Sn5–C14) E2 terms 2.50 and 8.10 kcal/mol. In axial 7, **O15 and O19** both donate into that same ring antibond: 3.62/5.83 and 3.60/5.99 kcal/mol, respectively. These are not donations into the butyl Sn–C bonds. The corresponding individual terms are unprinted in the equatorial endpoints at the default 0.5-kcal/mol printing threshold; this does not establish exact zero donation.

The larger axial ring antibond occupancies (0.08134 versus 0.04517 in 6; 0.09547 versus 0.03926 in 7), longer axial Sn5–C14 distances and lower axial |FC| form a consistent orientation-dependent donor/antibond picture. However, the ring bonding-NBO occupancies themselves are not uniformly lower axially, and the s-product test fails. The inference concerns ring antibond population and response reorganization, not a universal scalar measure of bond strength. O19 is actually closer to Sn in equatorial 6 (2.912 versus 3.081 Å); O15/O19 are also closer equatorially in 7 (~2.946 versus 3.105–3.112 Å). Hence a simple nearest-heteroatom distance or generic “stronger direct Sn–O coordination” rule would misidentify the evidence. Orbital orientation into the **ring** antibond is the relevant observed model distinction. It is consistent with the FC trend but does not uniquely assign its Hz difference to those E2 terms.

**Sulfur-specific interpretation, mapped to adjacent ring fragments.** In equatorial 13 the **bonding** NBO sigma(Sn5–C14) donates to **sigma*(C15–S16)** and **sigma*(S18–C19)**, with E2 = 10.63 and 10.62 kcal/mol, energy gaps 0.57 Eh and Fock elements 0.071 Eh each. This is the opposite donor/acceptor direction from the oxygen ring-antibond donation. In axial 13 the prominent analogous acceptors are C15–H49 and C19–H53 antibonds, with E2=6.71/6.60 kcal/mol and larger 0.93-Eh gaps. Correctly identifying these ring atoms prevents treating sulfur as if it occupied O15/O19 of scaffold 7.

Equatorial13 has lower ring sigma occupancy (1.88071 versus 1.91643), lower C14 NBO hybrid s fraction (17.47% versus 19.00%) and lower actual-X2C ring-IBO C14 s fraction (~0.1631 versus 0.1754). The X2C localized ring-bond orbital also has larger sulfur tails equatorially. These independent mapped observations support greater equatorial delocalization of ring Sn–C bonding into the two C–S regions, consistent with its much smaller |FC|. They do not prove a unique response-orbital pathway or convert perturbative E2 into a causal coupling decrement.

Weak axial n(S16/S18)→sigma*(Sn5–C14) terms of 1.24/1.22 kcal/mol also exist. Since axial 13 has the *larger* ring |J|, a universal oxygen-like lone-pair-to-ring-antibond rule cannot explain all three scaffolds. Weak sulfur donations additionally target **butyl** sigma*(Sn5–C4) and sigma*(Sn5–C10); these must not be reassigned to ring C14 or butyl C6. Sn–S separations are ~3.64–3.66 Å axially and ~4.81–4.82 Å equatorially. They establish a conformational proximity change, not strong covalent Sn–S coordination.

**Controlled test of bond-length sufficiency.** For each scaffold, both endpoint Sn5–C14 distances were set to their arithmetic pair mean by rigid translation of the entire SnBu3 fragment along that bond. Internal ring coordinates and all three butyl Sn–C lengths were preserved. The complete molecules were retained. Baseline X2C full responses and matching NBO analyses were then recomputed at all six diagnostic geometries. These are intentionally fixed structures, not optimized minima. Other interfragment distances change, so this is not an orbital-deletion experiment.

| Scaffold | Common length / Angstrom | Axial total J | Equatorial total J | Residual delta J | Residual delta FC | Contrast retained / % |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | 2.212 | -314.763 | -379.947 | 65.184 | 60.922 | 92.364 |
| 7 | 2.224 | -415.782 | -469.084 | 53.302 | 46.573 | 86.623 |
| 13 | 2.207 | -283.229 | -170.472 | -112.757 | -111.980 | 99.878 |

The residual contrasts are +65.184,+53.302 and−112.757 Hz. Matching length removes only a minority of the O-scaffold difference and essentially none of the S-scaffold difference. Length alone is therefore insufficient even though it changes the response in the expected direction for the O endpoints. The sulfur endpoints already differ in Sn5–C14 length by less than 0.001 Å.

The matching electronic analysis retains the same distinctions (E2 sums below in kcal/mol):

| Common-length form | sigma occupancy | sigma* occupancy | s product | LP to ring sigma* E2 sum | Ring sigma to C-S sigma* E2 sum |
| --- | --- | --- | --- | --- | --- |
| 6_axial | 1.93502 | 0.07944 | 0.05385627 | 10.39 | not applicable |
| 6_equatorial | 1.93106 | 0.04620 | 0.05015234 | unprinted | not applicable |
| 7_axial | 1.94734 | 0.09183 | 0.06117573 | 18.39 | not applicable |
| 7_equatorial | 1.93314 | 0.04086 | 0.05542680 | unprinted | not applicable |
| 13_axial | 1.91641 | 0.07157 | 0.04612671 | 2.46 | unprinted |
| 13_equatorial | 1.88073 | 0.05390 | 0.04223168 | unprinted | 21.25 |

Axial oxygen donation remains10.39 and 18.39 kcal/mol in 6/7, with substantially greater ring antibond occupancy than in their equatorial partners. Equatorial13 retains the two C–S acceptor terms totaling 21.25 kcal/mol and its lower ring bonding occupancy. The s-product mismatch for oxygen also survives. This paired response/electronic intervention strengthens the inference that orientation and molecular electronic organization matter beyond the scalar bond length. It does not isolate each donor/acceptor interaction as the unique cause, and the retained percentages are diagnostic model quantities rather than causal fractions assigned to an orbital.

**Butyl electronic evidence and the limit of transfer.** For completeness, the actual mapped peripheral bonds have the following descriptors; E2 sums concern donation into that specific butyl antibond, never into C14:

| Form | Butyl C | Sn-C / Angstrom | sigma occupancy | sigma* occupancy | X2C IBO s-weight product | LP to this sigma* E2 sum |
| --- | --- | --- | --- | --- | --- | --- |
| 6_axial | 4 | 2.185 | 1.94442 | 0.04534 | 0.00939850 | unprinted |
| 6_axial | 6 | 2.178 | 1.94441 | 0.03941 | 0.00953132 | unprinted |
| 6_axial | 10 | 2.189 | 1.94692 | 0.04410 | 0.00917292 | unprinted |
| 6_equatorial | 4 | 2.176 | 1.94722 | 0.03368 | 0.00954296 | unprinted |
| 6_equatorial | 6 | 2.185 | 1.94744 | 0.04345 | 0.00949701 | 0.57 |
| 6_equatorial | 10 | 2.171 | 1.94757 | 0.03339 | 0.00985273 | unprinted |
| 7_axial | 4 | 2.182 | 1.94553 | 0.04069 | 0.00952580 | unprinted |
| 7_axial | 6 | 2.182 | 1.94550 | 0.04009 | 0.00942276 | unprinted |
| 7_axial | 10 | 2.195 | 1.94509 | 0.05397 | 0.01055638 | unprinted |
| 7_equatorial | 4 | 2.168 | 1.94847 | 0.03266 | 0.01029276 | unprinted |
| 7_equatorial | 6 | 2.170 | 1.94785 | 0.03546 | 0.00956320 | unprinted |
| 7_equatorial | 10 | 2.175 | 1.94701 | 0.03477 | 0.00971331 | unprinted |
| 13_axial | 4 | 2.184 | 1.94365 | 0.04060 | 0.00852842 | 1.68 |
| 13_axial | 6 | 2.170 | 1.93892 | 0.04968 | 0.01094788 | unprinted |
| 13_axial | 10 | 2.180 | 1.94263 | 0.03860 | 0.00867268 | 1.26 |
| 13_equatorial | 4 | 2.177 | 1.94680 | 0.03429 | 0.00966812 | unprinted |
| 13_equatorial | 6 | 2.178 | 1.94673 | 0.03443 | 0.00956156 | unprinted |
| 13_equatorial | 10 | 2.179 | 1.94897 | 0.03536 | 0.00947205 | unprinted |

The side chains show distinct lengths, orbital populations and local environments. In particular, the axial 13 C6 response enhancement must not be attributed to the weak sulfur LP donations found for C4/C10. FC-dominated changes extend to the butyl arithmetic means, but the ring-specific donor/acceptor interpretation does not establish a common atom-by-atom mechanism for all three butyl bonds. This distinction explains why averaging those bonds cannot substitute for examining ring C14.

**Reduced coupling and scaling.** Native reduced total K is retained separately:

| Form | Ring C14 K | C4 K | C6 K | C10 K |
| --- | --- | --- | --- | --- |
| 6_axial | 275.291 | 162.533 | 208.420 | 175.776 |
| 6_equatorial | 337.588 | 210.747 | 198.311 | 242.629 |
| 7_axial | 363.828 | 187.429 | 184.829 | 147.643 |
| 7_equatorial | 418.145 | 245.243 | 236.296 | 212.689 |
| 13_axial | 250.068 | 196.834 | 281.913 | 197.430 |
| 13_equatorial | 150.413 | 208.351 | 208.875 | 204.768 |

These are the ORCA native reduced-coupling numbers; the output heading is reproduced verbatim as `10^19 T J^-2`. The parser's historical key `K_1e19_T_Jm2` is shorthand, not a validated SI conversion. Reduced K removes the nuclear gyromagnetic factors in the response convention, whereas J in Hz is isotope-specific; the opposite signs of the 119Sn and 13C nuclear factors account for opposite signs of native K and J. No native-K value is labeled Hz, and no empirical factor is applied. All scientific contrasts in this report use the native total J values, avoiding a unit reinterpretation of K.

**Reproducibility, evidence paths and scope.** The structured record [results.json](results.json) contains methods, hypotheses and rejected alternatives, decisions, native execution IDs, quantities, limitations, and SHA256-linked artifacts. Important managed products are:

- All 18 full response calculations and contrasts: [all_responses.json](../outputs/execution_jobs/job_8f4540e35a79474089117e8326931387/outputs/all_responses.json), with adjacent CSV.
- Optimized endpoints, response comparisons and mapped NBO/X2C orbital evidence: [evidence_synthesis.json](../outputs/execution_jobs/job_84072d0bb1ee47daaa279c4f97879417/outputs/evidence_synthesis.json).
- Common-length response/electronic test: [intervention_analysis.json](../outputs/execution_jobs/job_e9ca68dbfee547bcb68463144fbeace9/outputs/intervention_analysis.json).
- Matching diagnostic NBO terms: [nbo_equal_analysis.json](../outputs/execution_jobs/job_4419d31a2272486f8beb9e00fa91a181/outputs/nbo_equal_analysis.json).
- Scientific job/object/method inventory: [research_inventory.json](../code/research_inventory.json).
- Reproducible numerical programs: [parse_responses.py](../code/parse_responses.py), [analyze_nbo.py](../code/analyze_nbo.py), [analyze_orbitals.py](../code/analyze_orbitals.py), [integrate_intervention.py](../code/integrate_intervention.py), and [assemble_report.py](../code/assemble_report.py).

The native source jobs are:

| Form | Optimization job | Baseline response job | Tight response job | Common-length response job |
| --- | --- | --- | --- | --- |
| 6_axial | job_c6e915e1d5a64269aa50e548cd11180b | job_750e5b50b68b4908855c5b326efce058 | job_6bc928f8b4f94179923faeb71b963bb4 | job_3d1787048374484389e87b0506cc6ee6 |
| 6_equatorial | job_d95e3ce411c44d1489cf42489ba3a49b | job_5bf86ee67fc44cb38a0f91c1ebe7de3e | job_9694a1be19bb4fd696008bf4a38cf177 | job_d0fe4c81f2ab493dbd705a84590d1c40 |
| 7_axial | job_67e6377a86414d608a33f96ac85ddfb5 | job_380fc3ead05547e984bbf5b925efaf1e | job_b310d8889cbb4d9bba354b0e61b1a4d0 | job_f44c1f5aba5e4131b2f5c8742d2337bf |
| 7_equatorial | job_8033ce65095a4171a618278c76ad5915 | job_4a452ed1ab304c97b09822ea9dd4c996 | job_971be6503e154b279627d1d2fb3d6de0 | job_87ae0cb3e3344ab48cdd2294e9eb0fe2 |
| 13_axial | job_a5be13065bc146579ec56a7837d7434e | job_08cee5413a7a45549d8b5a903371e31d | job_cbb87099fcc4459cb3e4253d6ecfc7e1 | job_f5289fdd428d4be493c6e311f27f7588 |
| 13_equatorial | job_350c2d8a58b945868f10f3a989130f7a | job_01a78a9053334cf19ce80baa90b97765 | job_d06e65fe0a3344058366eaa8aa4cdaca | job_e3176b9100d04df5951d2cd59286836d |

For each native job, inputs, `stdout.log`, geometry, response properties and collection manifests remain under `outputs/execution_jobs/<job_id>/`. Electronic-analysis job references resolve in results.json and the inventory. The analysis/method record counts, including utility exports, are `{"analysis": 15, "embedding": 1, "export": 12, "gfn2": 11, "ibo": 6, "nbo": 12, "r2scan3c": 6, "r2scan3c_freq": 6, "x2c": 12, "x2c_aug": 6, "zora_pilot": 2}`. Aggregate elapsed/core time is not reconstructed from overlapping/partial wait snapshots; resource requests and individual managed provenance are retained. No large native evidence file has been duplicated into the report directory.

The supported common account is therefore FC-dominated sensitivity of mapped Sn–C electronic structure to conformation, with oxygen donation into the ring antibond and sulfur-dependent delocalization out of the ring bond providing different qualitative explanations. All six selected endpoints, all 24 directly bonded total couplings, their components, sensitivity and mapped electronic tests are covered. Remaining limits are finite conformer/side-chain sampling, DFT/basis/geometry approximation, no solvent or vibrational averaging, no matched isolation of relativity/SOC/finite-nucleus effects, and no unique orbital-to-Hz decomposition. Conformer-specific responses establish no equilibrium population average.
