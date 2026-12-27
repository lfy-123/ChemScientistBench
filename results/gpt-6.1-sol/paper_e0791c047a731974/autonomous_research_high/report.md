Cy2’s higher supplied triplet yield is consistent with its heavy atoms participating directly in the low-lying excited-state densities: the two Se atoms carry much more hole/electron population than the two I atoms in Cy1. The primary calculation also gives Cy2 the smallest S1–T1 separation. These observations support a qualitative molecular explanation involving electronic participation and state energetics. They do not calculate spin–orbit coupling, ISC kinetics or a triplet yield. A smallest S1–T2 separation alone fails to explain the contrast: Cy1, rather than Cy2, has the closest pair in both primary response approximations.

The requested electronic adiabatic T1 gaps are **1.040233 eV (IR780), 1.036544 eV (Cy1), 1.088706 eV (Cy2), and 1.020025 eV (rubrene)**. These refer to separately relaxed S0 and T1 structures with PBE0-D4/scalar-X2C/x2c-SVPall in equilibrium SMD chloroform, with no zero-point or thermal correction. All eight primary endpoints have converged optimizations, correct atom/state assignments, preserved specified stereochemistry, and no negative harmonic modes in complete 3N frequency lists. They are local minima within the declared model and finite conformer search.

**Molecules, construction and models.** The complete cations IR780 (C36H44ClN2+,83 atoms), Cy1 (C34H38ClI2N2+,77 atoms), Cy2 (C27H29N2O2Se2+,62 atoms) and neutral rubrene (C42H28,70 atoms) were constructed without counterions. The mapped SMILES determined stereochemistry; the absence of stereo fields in the connectivity tables was not interpreted as permission to change configurations. RDKit 2025.09.5 ETKDGv3, seed 78120 and 0.4 Å RMS pruning generated 8/7/8/1 conformers, all screened using GFN2-xTB 6.7.1/ALPB chloroform. The lowest eligible conformers were IR780 c5, Cy1 c4, Cy2 c6 and rubrene c0. Atom maps, element counts, charge, connectivity and specified alkene configurations were audited before and after refinement. The small finite screen is not a global-minimum or solution-ensemble proof.

ORCA 6.1.1 refined restricted S0 and unrestricted multiplicity 3 T1 endpoints using PBE0-D4, all-electron scalar X2C with x2c-SVPall on every atom, x2c/J RIJCOSX, TightSCF, TightOpt and DEFGRID3. SCF/geometry iteration limits were 350/250. The same equilibrium SMD chloroform treatment, including its empirical CDS contribution, was used for both endpoints (dielectric 4.7113,refractive index 1.4459). D4 and CDS are included in the reported electronic model energy; vibrational and thermal terms are excluded. Electronic energies do not require an imposed molecular temperature. Native harmonic thermochemistry used 298.15 K; the unscaled ZPE used below is reported separately.

Scalar X2C treats Se and I consistently without discarding their core electrons. It does not supply spin–orbit mixing here. Native geometry/Hessian derivatives used ORCA’s default PictureChange 1 approximation, omitting the decoupling-matrix response; this is an explicit limitation. Full-response TDDFT, a larger all-electron x2c-TZVPall basis, and CAM-B3LYP tests assess selected method sensitivities. The sensitizers differ in their molecular frameworks, so this is not an otherwise identical substitution series.

**State-resolved diagram.** At each primary S0 minimum, spin-adapted TDA-PBE0 computed five singlet and five triplet roots. S1,T1,T2 denote the lowest singlet, lowest triplet and second triplet energetic roots. Energies below are excitation differences relative to the electronic S0 at that exact geometry, in eV. Full TDDFT values use the identical geometry. The native response calculation uses non-equilibrium LR-CPCM solvent response at the SMD S0 reference. D4 cancels in a vertical difference at fixed geometry.

| Molecule | TDA S1 | TDA T1 | TDA T2 | Full S1 | Full T1 | Full T2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| IR780 | 2.175622 | 1.085403 | 2.322188 | 1.970070 | 0.943931 | 2.189127 |
| Cy1 | 2.110338 | 1.080022 | 2.248801 | 1.925141 | 0.940660 | 2.120026 |
| Cy2 | 2.070858 | 1.147692 | 2.271597 | 1.921759 | 1.045018 | 2.163305 |
| rubrene | 2.515104 | 1.286009 | 2.573321 | 2.302797 | 0.788449 | 2.299173 |

![Primary vertical state diagram](images/vertical_state_diagram.png)

These values are not relaxed T1 gaps or experimental absorption maxima. The supplied 830 nm excitation and approximately 557 nm mixture emission are measurement context, not independent measurements of these molecular state energies. A difference between a response-theory vertical T1 and a separately optimized UKS gap includes changes in electronic approximation and solvent response, and must not be called a pure geometry-relaxation energy.

The particularly large TDA/full-response difference for rubrene T1 (1.286009 versus 0.788449 eV) exposes substantial response-approximation sensitivity. TDA provides the consistent spin-adapted vectors used for spatial analysis; separately relaxed state-specific electronic energies supply the transfer-energy comparison. No response model was selected to reproduce the observed yields, and the vertical results do not diagnose a triplet instability by themselves.

| Molecule | TDA S1−T1 | TDA T2−S1 | Full S1−T1 | Full T2−S1 |
| --- | ---: | ---: | ---: | ---: |
| IR780 | 1.090219 | 0.146566 | 1.026139 | 0.219057 |
| Cy1 | 1.030316 | 0.138463 | 0.984481 | 0.194885 |
| Cy2 | 0.923166 | 0.200739 | 0.876741 | 0.241546 |

All three sensitizer T2 roots lie above S1 at these geometries. Cy2 has the smallest S1−T1 gap; Cy1 has the smallest T2−S1 gap. Neither establishes an accessible singlet/triplet crossing or a transition probability.

Complete native TDA vectors were matched to states using multiplicity, spin-local order, energy and printed transition amplitudes. Canonical MO exports and AO overlaps were checked for atom order and CᵀSC=I; complete CI file size and vector normalization were verified. ORCA6’s stale triplet binary root index was detected by an initial failed assertion and handled using the independently checked spin-local sequence. No state was matched solely by an orbital-number label. Across methods, S1/T1/T2 retain their energetic definitions; population similarities and all five roots per spin are retained to reveal possible mixing/reordering, without claiming exact diabatic wavefunction correspondence.

**Spatial evidence and sensitization.** For every normalized complete TDA excitation, hole and electron density matrices were formed as D_h=C_oXXᵀC_oᵀ and D_e=C_vXᵀXC_vᵀ. Summing atom-owned diagonals of S½D_h/eS½ gives symmetric Löwdin populations. All NTO singular values enter the density. The table gives percentages for the indicated element, summed over both I or both Se atoms where applicable; mean=(hole+electron)/2. A Mulliken partition and CAM calculations test descriptor sensitivity.

| Molecule/state | Element | PBE0 hole % | electron % | mean % | Mulliken mean % | CAM mean % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| IR780 S1 | Cl | 0.075 | 1.590 | 0.833 | 0.775 | 0.876 |
| IR780 T1 | Cl | 0.038 | 1.744 | 0.891 | 0.828 | 0.938 |
| IR780 T2 | Cl | 4.239 | 1.593 | 2.916 | 2.759 | 2.465 |
| Cy1 S1 | I | 6.147 | 1.030 | 3.588 | 3.481 | 1.123 |
| Cy1 T1 | I | 1.454 | 0.596 | 1.025 | 0.967 | 0.403 |
| Cy1 T2 | I | 8.826 | 0.711 | 4.768 | 4.647 | 1.237 |
| Cy2 S1 | Se | 17.237 | 9.804 | 13.520 | 13.343 | 10.939 |
| Cy2 T1 | Se | 11.969 | 9.354 | 10.661 | 10.452 | 8.328 |
| Cy2 T2 | Se | 18.202 | 9.576 | 13.889 | 13.699 | 11.911 |

![Atomic participation of the low-lying states](images/state_participation.png)

The dominant population remains on the conjugated carbon/nitrogen framework. Selenium in Cy2 is part of that electronically active framework, whereas iodine in Cy1 has much smaller state participation. Therefore atomic identity and atomic number alone are insufficient: iodine’s larger Z does not imply a larger contribution to these molecular states. The Se-versus-I participation contrast survives both population partitions and the second functional. CAM spatial sensitivity uses independently optimized CAM S0 structures for Cy1/Cy2 and the validated PBE0 S0 structure for IR780, because IR780 CAM optimizations did not converge; it is not a strictly fixed-geometry three-molecule control.

Taken together, state participation and the smaller Cy2 S1–T1 separation support a plausible internal-heavy-atom contribution consistent with the experimental 7%, 9%, 23% triplet-yield summaries. The S1–T2 counterexample prevents elevating proximity alone into an explanation. These are electronic descriptors and energetic correlations, not numerical SOC matrix elements or rates; nuclear motion, vibronic coupling, competing decay and solvent-dependent branching were not calculated. The supplied yields have no raw spectra or fit covariance, so the small 7-versus-9 percent distinction is not quantitatively resolved. Framework differences prevent assigning the entire contrast causally to iodine versus selenium alone.

**Relaxed triplet energies and rubrene.** The requested quantity is

ΔE_T(M)=[E_M(T1,R_T1)−E_M(S0,R_S0)]×27.211386245988eV/Eh.

Each molecule has its own separately relaxed S0/T1 geometry and electronic S0 reference. No experimental rubrene triplet value is inserted. The native primary endpoint energies and stationary-point evidence are:

| Molecule | S0 energy / Eh | T1 energy / Eh | T1 ⟨S²⟩ | lowest S0 / cm⁻¹ | lowest T1 / cm⁻¹ |
| --- | ---: | ---: | ---: | ---: | ---: |
| IR780 | -1966.894068587769 | -1966.855840719381 | 2.011933 | 7.51 | 10.26 |
| Cy1 | -16116.488614259206 | -16116.450521952673 | 2.012050 | 9.99 | 10.36 |
| Cy2 | -6162.687774111182 | -6162.647764888434 | 2.008198 | 10.39 | 7.71 |
| rubrene | -1615.085518160731 | -1615.048032922605 | 2.038282 | 2.66 | 9.17 |

The primary T1 ⟨S²⟩ values are close to 2; residual contamination, especially rubrene’s value, remains a model limitation. The complete frequency checks found six projected zero modes and no negative internal frequencies. Repeating the electronic energies during frequency calculations changed the endpoint energies by less than 0.000044 eV. This measures numerical repeatability, not physical accuracy. The lowest positive modes are soft torsions, so harmonic thermodynamics and conformer populations require care.

The relaxed triplets also retain the expected spatial character. Normalized Löwdin spin populations put 1.037% on iodine in Cy1 and 11.834% on selenium in Cy2. Per-atom cosine similarities between the vertical TDA T1 hole/electron mean and the relaxed UKS spin density are 0.9734, 0.9730 and 0.9838 for IR780, Cy1 and Cy2. This supports correspondence of the low triplet character across relaxation; it is not a wavefunction overlap or proof that every alternative triplet solution was excluded. The [managed correspondence analysis](../outputs/execution_jobs/job_8fdbad38d7cf477394387e4936edeef4/outputs/response_to_relaxed_triplet_correspondence.json) retains the atom-resolved sources.

| Molecule | Primary electronic | TZ SP//PBE0 | CAM SP//PBE0 | CAM relaxed | Primary harmonic 0–0 |
| --- | ---: | ---: | ---: | ---: | ---: |
| IR780 | 1.040233 | 1.044737 | 1.021087 | unresolved | 0.992088 |
| Cy1 | 1.036544 | 1.040557 | 1.022498 | 1.020968 | 0.982004 |
| Cy2 | 1.088706 | 1.102713 | 1.111423 | 1.112012 | 1.055473 |
| rubrene | 1.020025 | 1.026718 | 1.063376 | 1.064295 | 0.950617 |

The harmonic 0–0 estimate is ΔE_T+ZPE(T1)−ZPE(S0), not the electronic gap. The ZPE corrections are −0.048145,−0.054540,−0.033233,−0.069408eV for IR780,Cy1,Cy2,rubrene. No thermal free-energy correction has been merged into the requested electronic numbers. The larger-basis values are single points at the primary separate minima. CAM SP//PBE0 likewise changes the functional at those same separate structures; neither is an independently minimized gap of the changed method. Independently converged CAM endpoint gaps are additionally available for Cy1,Cy2,rubrene. Four IR780 CAM optimization attempts, including exact X2C derivatives and a Hessian guide, failed convergence; no relaxed CAM IR780 energy is fabricated.

For D(T1)+rubrene(S0)→D(S0)+rubrene(T1), define the signed donor margin

m_D=ΔE_T(D)−ΔE_T(rubrene), so the model transfer reaction energy is ΔE_transfer=−m_D.

| Donor | Primary m / eV | TZ SP m | CAM SP m | CAM relaxed m | Harmonic 0–0 m |
| --- | ---: | ---: | ---: | ---: | ---: |
| IR780 | +0.020208 | +0.018019 | -0.042289 | unresolved | +0.041471 |
| Cy1 | +0.016519 | +0.013839 | -0.040878 | -0.043328 | +0.031387 |
| Cy2 | +0.068681 | +0.075995 | +0.048047 | +0.047716 | +0.104856 |

The arithmetic for the primary electronic convention is IR780:1.040233−1.020025=+0.020208eV; Cy1:1.036544−1.020025=+0.016519eV; Cy2:1.088706−1.020025=+0.068681eV. Thus all three are slightly downhill in that model, and Cy2 has the largest margin. A larger basis changes the margins by −0.002189,−0.002680,+0.007314eV respectively; basis enlargement alone does not reverse any sign.

The matched functional test gives a different answer for IR780/Cy1. CAM SP//PBE0 gaps are1.021087,1.022498,1.111423eV for the dyes and1.063376eV for rubrene. The resulting margins are −0.042289,−0.040878,+0.048047eV. Relative to primary, rubrene shifts upward by+0.043351eV, whereas IR780/Cy1 shift downward by−0.019146/−0.014046eV. Those noncancelling shifts exceed the small positive primary margins. **IR780 and Cy1 therefore have unresolved electronic driving-force signs and are only conditionally compatible with rubrene.** The independently relaxed CAM Cy1/rubrene pair reinforces this:1.020968−1.064295=−0.043328eV. A negative margin of this size is a modest molecular energy penalty within that model, not proof that transfer in solution is absent.

Cy2 has stronger evidence of compatibility: its electronic margins remain positive, from+0.047716eV for independently relaxed CAM endpoints to+0.075995eV in the PBE0 larger-basis test. Its primary ZPE-corrected margin is+0.104856eV. The positive sign is resolved against numerical repeatability and every tested matched electronic convention. Nevertheless, **compatibility of the actual solution remains conditional**, rather than an error-bounded proof of downhill transfer: the independently relaxed CAM donor and rubrene gaps move by+0.023305 and+0.044270eV, respectively. Their individual shifts are substantial on the scale of the remaining+0.047716eV margin. The sum of their magnitudes,+0.067575eV, illustrates why assuming donor/acceptor error cancellation would be unjustified; it is not an uncertainty bound. We can establish the ordering of evidence—Cy2 has the largest, consistently positive tested margin—but cannot certify that all untested differential errors are smaller than that margin.

The harmonic convention increases each primary margin because rubrene’s ZPE lowers its gap more than the donors’ gaps. It does not change the requested electronic results or repair the functional sign ambiguity for IR780/Cy1. Removing D4 or CDS terms at fixed original geometries also leaves the primary margins positive, as shown below. None of these convention tests makes a molecular energy difference a solution transfer rate.


| Method relative to primary | Donor | Donor gap shift | Rubrene gap shift | Margin shift |
| --- | ---: | ---: | ---: | ---: |
| CAM-B3LYP-D4-X2C-SVPall | Cy1 | -0.015577 | +0.044270 | -0.059847 |
| CAM-B3LYP-D4-X2C-SVPall | Cy2 | +0.023305 | +0.044270 | -0.020965 |
| PBE0-D4-X2C-TZVPall//SVPall | IR780 | +0.004504 | +0.006693 | -0.002189 |
| PBE0-D4-X2C-TZVPall//SVPall | Cy1 | +0.004013 | +0.006693 | -0.002680 |
| PBE0-D4-X2C-TZVPall//SVPall | Cy2 | +0.014007 | +0.006693 | +0.007314 |
| CAM-B3LYP-D4-X2C-SVPall//PBE0 | IR780 | -0.019146 | +0.043351 | -0.062497 |
| CAM-B3LYP-D4-X2C-SVPall//PBE0 | Cy1 | -0.014046 | +0.043351 | -0.057397 |
| CAM-B3LYP-D4-X2C-SVPall//PBE0 | Cy2 | +0.022716 | +0.043351 | -0.020635 |

| Convention diagnostic | IR780 m | Cy1 m | Cy2 m |
| --- | ---: | ---: | ---: |
| electronic_without_D4_on_D4_geometries | +0.027312 | +0.022327 | +0.079270 |
| electronic_without_CDS_on_SMD_geometries | +0.021061 | +0.017271 | +0.069025 |

The no-D4 and no-CDS rows remove the corresponding energy contributions on the original optimized geometries. They test bookkeeping conventions; they are not new minima or gas-phase calculations. Matched vertical T1 margins are tda: IR780 -0.200606 eV, Cy1 -0.205987 eV, Cy2 -0.138317 eV, full: IR780 +0.155482 eV, Cy1 +0.152211 eV, Cy2 +0.256569 eV. Their signs address vertical response energies at different molecular S0 structures, not relaxed triplet-transfer thermodynamics.

![Sensitivity of matched donor–rubrene margins](images/triplet_margin_sensitivity.png)

In this figure, “CAM electronic” denotes CAM single points on the separately relaxed primary PBE0 structures. Independently relaxed CAM results are reported separately in the table.

A sensitivity range is not a total error bound. Basis and functional shifts do not calibrate unknown donor and acceptor errors, and their cancellation is not presumed. The scalar-relativistic derivative approximation, finite basis, approximate density functional, continuum solvent, unexamined conformer populations and possible state-specific errors remain relevant to margins of only a few hundredths of an eV. The primary diagrams and fully relaxed primary gaps are established within the declared model; transfer compatibility in the experimental solution has the qualifications above.

The experimental mixtures contained 10 μM sensitizer and 1.5 mM rubrene in argon-saturated chloroform. A positive matched margin is a molecular energy-compatibility result, and cannot establish encounter frequency, exchange coupling, activation barrier, transfer rate or efficiency in that solution. No explicit mixture, counterion, aggregation or oxygen dynamics is modeled. The observed emission is consistent with sensitization but does not uniquely identify the full mechanism. Cy3, films, absolute ISC/transfer kinetics and upconversion efficiency lie outside these results.

**Evidence and reproducibility.** All scientific calculations, parsing, numerical comparisons and plots ran as managed Chemistry MCP native or programmable jobs. The action sequence was identity/conformer construction→xTB screen→separate DFT endpoints→Hessians and vertical roots→native wavefunction export→complete-vector density analysis→matched sensitivity subtraction and report assembly. Saved submissions were reconciled after interruption; successful calculations were reused. Original IR780S0/Cy2T1 MPI failures were replaced by corrected PAL4 attempts; unsuccessful CAM optimizations were excluded. The complete machine-readable records include hashes, native inputs/outputs, charge/spin/geometry references and limitations.

[Complete numerical comparison](../outputs/execution_jobs/job_fa145978dc1b477ba57b09ece14e0e31/outputs/final_energy_comparison.json)

[State populations, root matching and descriptor sensitivities](../outputs/execution_jobs/job_66c9b0b9ac1e492586a237c97f0b76e7/outputs/final_state_evidence.json)

[Geometry and stereochemistry audit](../outputs/execution_jobs/job_afad3caa351642ebb3bc82e7558f50cd/outputs/final_geometry_audit.json)

[All primary Hessians and separate ZPE comparison](../outputs/execution_jobs/job_77a5548553264ff9b545a6916c82ae3f/outputs/primary_harmonic_comparison.json)

[Identity/conformer construction](../outputs/execution_jobs/job_2a51073a3fc947a7b9c65c3f8be1ead1/outputs/identity_geometry_audit.json)

[Screening/ranking](../outputs/execution_jobs/job_920f9e3f3d1c4523937d1d5dca722a3d/outputs/conformer_ranking.json)

[Energy-analysis program](../code/compare_energies.py)

[Complete-vector density program](../code/state_character.py)

[Plot program](../code/plot_evidence.py)

[Report/results assembly program](../code/build_submission.py)

[IR780 primary S0 native output](../outputs/execution_jobs/job_d4aab218581e43b2848acfe605cf7e00/stdout.log)

[IR780 primary T1 native output](../outputs/execution_jobs/job_f7a193b351cb4df6bb39a525c4c9702c/stdout.log)

[Cy1 primary S0 native output](../outputs/execution_jobs/job_95fdfe9169514ff59f3990d3b5fd17d2/stdout.log)

[Cy1 primary T1 native output](../outputs/execution_jobs/job_742e879571384a13902e3f7580c5f74c/stdout.log)

[Cy2 primary S0 native output](../outputs/execution_jobs/job_57827add81f04ee4be935295ab22928f/stdout.log)

[Cy2 primary T1 native output](../outputs/execution_jobs/job_764c8e0d61b442e8ab59d6fc71a81c13/stdout.log)

[rubrene primary S0 native output](../outputs/execution_jobs/job_676cf10b394d40bf89ae0843e036e32b/stdout.log)

[rubrene primary T1 native output](../outputs/execution_jobs/job_26eca05be0db4f3ca2b5b9ec1b996787/stdout.log)

ORCA’s native citation files accompany the inputs and outputs. The software reference is F.Neese, *WIREs Comput.Mol.Sci.*15,e70019(2025), doi:10.1002/wcms.70019; model/basis/solvent citations are retained in each native `.bibtex` output. The report’s electronic explanation is qualitative, while its state energies and signed margins are actual computed quantities with the definitions above.
