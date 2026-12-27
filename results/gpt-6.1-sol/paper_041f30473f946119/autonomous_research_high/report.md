# Molecular excited-state account of BO-QAD and four binary systems

The strongest common explanation is replacement of the isolated molecule's internal excitation by an **external partner→QAD charge-transfer (CT), exciplex-like state** in each binary system. The accepting electron stays predominantly on QAD; the hole moves onto DMAC-DPS, TCTA, TAPC or m-MTDATA. Increasing partner donor strength raises the occupied frontier level and generally lowers the CT energy, accounting molecularly for the pronounced redshift toward TAPC and m-MTDATA. This conclusion follows from calculated states and fragment populations, independently of the supplied emission peaks.

For isolated BO-QAD, PBE0 predicts a relaxed BO→QAD singlet with a blue vertical emission estimate of **2.7289 eV (454.3 nm)**, accompanied by local and CT triplets. Triplet-mediated repopulation of an emissive singlet is a plausible origin of delayed fluorescence. It is less securely assigned than binary CT: the calculated adiabatic electronic S1–T1 gap is **0.3514 eV**, and CAM-B3LYP reverses the lowest local/CT singlet ordering. A universal tiny-gap two-state explanation is not supported.

## Experimental quantities and calculation conventions

The observations concern separate BO-QAD:partner **1:1 mass** films at **298 K**, excited at **385 nm**. BO-QAD is blue and delayed; its representative delayed-fluorescence context is 2 wt% in mCP. All four binary films are broader and delayed. No mCP molecule, device, morphology or unique film packing arrangement is assumed. The supplied peak wavelengths are only used below for comparison, never to set a Hamiltonian or fit an energy.

| Partner | Observed peak / nm | Derived peak photon energy / eV |
|---|---|---|
| DMAC-DPS | 552 | 2.2461 |
| TCTA | 578 | 2.1451 |
| TAPC | 590 | 2.1014 |
| m-MTDATA | 671 | 1.8478 |

Photon energies use E=hc/λ and exact SI constants. They are experimental-derived film quantities. TDA energies below are molecular vertical transitions; the relaxed monomer estimate is S1(RS)−S0(RS). Orbital separations are canonical KS eigenvalue differences. None is a Gibbs energy, activation barrier or experimentally derived CT driving force.

## Dependency-ordered workflow, identities and associations

1. **Screening:** construct full neutral identities in RDKit, preserve the BO-QAD C–C link, generate three BO-QAD and two conformers per partner with ETKDGv3, and optimize all 11 at GFN2-xTB (tight, gas phase). Select each lowest screened conformer.
2. **Association:** construct two opposite-face donor aromatic-ring/QAD contacts per partner, screening rigid orientation/offset to avoid clashes. Optimize all eight at GFN2-xTB; reuse their outputs and select the lower electronic-energy contact per partner.
3. **Refinement:** optimize BO-QAD S0 and the selected four contacts at r2SCAN-3c/CPCM3. Compute the same PBE0 frontier levels and eight singlets plus eight triplets for these five models. Isolated partners receive six plus six roots. Independently optimize BO-QAD S1 and T1 with PBE0/TDA and root following, then evaluate the full manifolds at both relaxed geometries.
4. **Validation:** calculate PBE0 and CAM-B3LYP states for every alternate contact, and CAM at BO-QAD S0 and PBE0 S1 geometries. Verify actual identities, convergence, atom order, bond lengths, root following, native state energies and NTO normalization.
5. **Final analysis:** derive fragment assignments, internal pair alignments, correct relaxed-state electronic totals, and compare with film observations in managed NumPy/Matplotlib jobs. Native inputs and pilot results are reused; no native calculation is duplicated to recover a response.

| Identity | Validated formula | Atoms including H |
|---|---|---|
| BO-QAD | C46H36BNO4 | 88 |
| DMAC-DPS | C42H36N2O2S | 83 |
| TCTA | C54H36N4 | 94 |
| TAPC | C46H46N2 | 94 |
| m-MTDATA | C57H48N4 | 109 |

The supplied BO-QAD SMILES is preserved exactly. Partner structures implement the named connectivities, not just formula matches; their full SMILES, bond-neighbor maps and MOL files are retained in the identity job. In each pair BO-QAD is atoms 0–87 and the partner starts at atom 88; BO/QAD fragment lists are explicitly stored. The two face contacts are reproducible probes of association, not statistical film populations. The 1:1 mass ratio does not specify a 1:1 molecular stoichiometry or a contact pose.

| Partner | Selected screened contact | Alternate minus selected GFN2 E / eV | Refined closest heavy contact / Å | BO–QAD local twist / ° |
|---|---|---|---|---|
| DMAC-DPS | dmac_dps_a | 0.2768 | 3.292 | 44.51 |
| TCTA | tcta_a | 0.2144 | 3.270 | 44.54 |
| TAPC | tapc_b | 0.4497 | 3.391 | 47.41 |
| m-MTDATA | m_mtdata_a | 0.2840 | 3.379 | 43.05 |

Both molecules remain intact. All eight screened contacts and the five refined S0 structures converged; no Hessians were calculated. GFN2 association energies are only screening electronic quantities, defined as E(pair)−E(relaxed BO-QAD)−E(relaxed partner) with gas-phase GFN2 references. They are not binding free energies or film population weights; they are not used as CT driving forces.

## Electronic settings and state diagnostics

Native programs were **ORCA 6.1.1** and **xTB 6.7.1**. Primary excited-state calculations use **PBE0-D3BJ/def2-SVP**, **def2/J**, **RIJCOSX**, **TightSCF**, **DEFGRID2**, SCF MaxIter 300, TDA MaxIter 120. CPCM uses ε=3.0 and n=1.7320508076 throughout the comparable DFT models; this common dielectric is an assumption, not a measured film permittivity. Eight spin-adapted singlets and eight triplets were returned for BO-QAD/pairs. The neutral closed-shell reference is charge 0, multiplicity 1; triplet roots are explicitly requested, rather than inferred from a comment in an XYZ file. S1/T1 geometry jobs use FollowIRoot and MaxIter 120 and remain at root 1 through 23/22 cycles. No electronic-temperature or vibrational thermochemistry correction is applied; 298 K describes the experiment.

For all states, printed TDA configuration weights and per-MO Löwdin populations provide a **diagonal character proxy**. This omits MO coherences and small omitted configurations. For the PBE0 S1 assignments used centrally here, native NTO coefficients and the AO overlap were exported with orca_2json and analyzed as squared S½C populations; CᵀSC normalization, overlap positivity, atom order and fragment closure were checked. The retained NTO weight is stated in the data. These exact NTO marginals within the chosen AO partition validate the CT direction; centroid distance is a population-centroid descriptor, not an electron–hole Coulomb radius or measured charge transfer.

## Isolated BO-QAD: structure, emission and delayed-state access

The interfragment bond is 1.4805 Å and the mean local link twist is 45.42°. The linked units are not coplanar. The QAD aromatic atom plane RMS is 0.465 Å, so a single global plane angle is a poor description of its curved geometry. S1 and T1 relaxed local twists are 46.23° and 44.03°. The finite twist and orbital localization allow CT while retaining nonzero radiative strength; a 90° geometry is not required or found.

| Geometry / electronic treatment | S1 / eV | T1 / eV | Vertical S1−T1 / eV | S1 f |
|---|---|---|---|---|
| r2SCAN S0 / PBE0 | 3.0707 | 2.6027 | 0.4680 | 0.04596 |
| PBE0 relaxed S1 / PBE0 | 2.7289 | 2.4960 | 0.2330 | 0.02740 |
| PBE0 relaxed T1 / PBE0 | 2.9246 | 2.4408 | 0.4838 | 0.03233 |
| r2SCAN S0 / CAM | 3.5871 | 2.8866 | 0.7005 | 0.38490 |
| PBE0 relaxed S1 / CAM | 3.4644 | 2.7843 | 0.6801 | 0.37192 |

| PBE0 S1 geometry | Hole on BO / % | Electron on QAD / % | NTO centroid distance / Å | Included NTO weight |
|---|---|---|---|---|
| S0 | 90.54 | 98.10 | 5.517 | 0.995417 |
| Relaxed S1 | 93.34 | 98.62 | 5.057 | 0.997363 |

At S0, the CT singlet is 3.0707 eV and a QAD-local singlet lies at 3.179742 eV. S1 relaxation lowers the vertical singlet energy by 0.3418 eV. At relaxed S1, T1 is predominantly QAD-local at 2.495979 eV, T2 is predominantly CT at 2.646820 eV, and T3 is BO-local/mixed at 2.810881 eV. Thus the CT singlet is bracketed by T2/T3 at approximately −0.08211/+0.08195 eV. These are same-geometry spacings, not thermal barriers from the relaxed triplet reservoir.

SOC norms to S1 at this geometry are 0.1732, 0.1667 and 0.1360 cm⁻¹ for T1–T3; the higher QAD-local/mixed T4 has 1.2583 cm⁻¹ at 3.017971 eV. The weak direct CT-related SOC and larger couplings to some local/mixed states motivate a multistate, potentially spin-vibronic route: triplet population can in principle return to an allowed singlet through coupled local/CT states. Energies and SOC establish ingredients, not a calculated rate or successful thermal passage. The relaxed T1 reservoir and its nuclear reorganization cannot be omitted.

The separately relaxed **spin-free adiabatic electronic** gap was evaluated consistently as

ΔEad = [ESCF(RS)+ED3(RS)+ωS1(RS)] − [ESCF(RT)+ED3(RT)+ωT1(RT)].

The native SOC `FINAL SINGLE POINT ENERGY` includes a selected SOC root and therefore is not ES0. The corrected analysis explicitly parses SCF `Total Energy` and `Edisp/kcal,au` before adding the desired spin-free excitation. No ZPE, entropy, Gibbs energy or activation barrier enters this expression.

| Geometry | ESCF / Eh | ED3 / Eh | Desired ω / eV | Desired total / Eh |
|---|---|---|---|---|
| RS | -2151.192330934414 | -0.137846144758 | 2.728930 | -2151.229890751407 |
| RT | -2151.198188461537 | -0.134314342954 | 2.440833 | -2151.242803846197 |

The resulting ΔEad is **0.351383 eV**. It differs from the vertical gaps at RS, RT and R0, as it should. At 298 K, kBT=0.02568 eV. This sizable gap prevents claiming a trivially accessible, nearly degenerate S1/T1 pair for the monomer. CAM-B3LYP places QAD-local S1 at 3.587129 eV at R0 and 3.464391 eV at RS; at RS a CT/mixed S2 occurs at 3.678061 eV. The local-versus-CT ordering is therefore an unresolved method issue. The supported account is a coupled CT/local manifold compatible with triplet-mediated delayed singlet emission, with the specific microscopic reverse-ISC path left conditional.

## Four binary systems: external CT rather than partner fluorescence

The following primary values all use the same PBE0 method, basis, dielectric and r2SCAN-3c refinement. Eigenvalues are pair-internal, under the same program energy-zero convention. The selected occupied level is the highest with >50% partner Löwdin population; the accepting level is the lowest unoccupied with >50% total BO-QAD population. In every case the actual accepting level is predominantly QAD. This selection avoids assuming that a global HOMO/LUMO label identifies a particular fragment.

| Partner | Partner occupied / eV | QAD accepting / eV | Accepting−occupied / eV | S1 / eV | S1−T1 / eV |
|---|---|---|---|---|---|
| DMAC-DPS | -5.4974 | -2.5439 | 2.9535 | 2.3092 | 0.022794 |
| TCTA | -5.4325 | -2.4795 | 2.9530 | 2.4424 | 0.009368 |
| TAPC | -5.1543 | -2.4710 | 2.6833 | 2.0845 | 0.005043 |
| m-MTDATA | -4.8541 | -2.5112 | 2.3429 | 1.9027 | 0.002520 |

| Partner | Occupied partner / % | Accepting QAD / % | S1 hole partner / % | S1 electron QAD / % | NTO distance / Å | S1 f |
|---|---|---|---|---|---|---|
| DMAC-DPS | 98.3 | 97.7 | 99.22 | 98.21 | 4.594 | 0.002399 |
| TCTA | 98.9 | 96.6 | 99.49 | 97.39 | 5.744 | 0.002942 |
| TAPC | 98.0 | 97.8 | 99.74 | 97.97 | 4.796 | 0.000111 |
| m-MTDATA | 98.8 | 97.7 | 99.85 | 97.99 | 7.169 | 0.000606 |

Each binary S1 has a partner-localized hole and QAD-localized electron. These are distinct from the monomer BO→QAD excitation, and all primary pair S1 energies lie below the isolated BO-QAD and partner singlet energies. The corresponding PBE0 lowest triplets are also predominantly external CT. Spatial separation reduces singlet–triplet exchange, giving gaps comparable to or below kBT in these contacts. This is the energetic basis for an exciplex-like delayed-fluorescence hypothesis, rather than merely repeating the film color sequence. Small exchange alone does not guarantee rapid spin conversion: CT–CT SOC is weak and local-state admixture or vibrational coupling may be necessary.

| Primary pair | CT T1–S1 SOC / cm⁻¹ | Lowest assigned QAD-local T | Local T / eV | Local T minus S1 / eV | Local T–S1 SOC / cm⁻¹ |
|---|---|---|---|---|---|
| DMAC-DPS | 0.000 | T2 | 2.5897 | 0.2806 | 0.022 |
| TCTA | 0.010 | none assigned in 8 roots | — | — | unavailable |
| TAPC | 0.000 | T3 | 2.5717 | 0.4872 | 0.243 |
| m-MTDATA | 0.000 | T4 | 2.5810 | 0.6783 | 0.114 |

Native SOC components are printed to 0.01 cm⁻¹: the zero norms in this table mean no coupling resolved at that print precision, not an exactly forbidden conversion. Local-state energies and couplings identify possible mediating states within the eight-root window, but neither their presence nor a small CT splitting establishes efficient thermal access. Absence of an assigned local branch only describes this finite root window and population criterion.

**DMAC-DPS.** The acridane donor gives an external CT S1, despite DMAC-DPS itself containing a sulfone acceptor. QAD is the accepting fragment in the calculated lowest pair excitation. Its primary gap is the largest of the four PBE0 pairs. The primary alignment nearly ties TCTA, so this model cannot resolve their fine film-color difference.

**TCTA.** The hole is on TCTA rather than on BO-QAD. The lower pair state is not simply TCTA local fluorescence. The primary donor occupied level is higher than DMAC-DPS, but a simultaneous acceptor-level shift nearly cancels that change in the frontier separation. Its vertical S1 is higher than DMAC-DPS in both contact sets, opposite to the film peak ordering.

**TAPC.** The higher TAPC donor level lowers the alignment separation substantially while the accepting level remains QAD-like. The resulting low external CT S1 and very small CT singlet-triplet splitting support a redder exciplex-like state. The proximity of its primary vertical S1 to the film photon energy is not a fitted emission prediction.

**m-MTDATA.** This partner has the highest occupied donor level and lowest alignment separation in every tested comparison. Its external CT S1 is the lowest of all four in both contacts and with both functionals, giving the strongest molecular support for the largest observed redshift. Local/CT triplet mixing still changes with method.

The isolated-partner controls discriminate an alternative explanation: their PBE0 S1 energies do not follow the film redshift, whereas their HOMOs rise in the donor-strength direction:

| Isolated partner on GFN2 geometry | HOMO / eV | S1 / eV |
|---|---|---|
| DMAC-DPS | -5.5392 | 3.0238 |
| TCTA | -5.3683 | 3.6377 |
| TAPC | -5.0743 | 3.7818 |
| m-MTDATA | -4.7035 | 3.2477 |

## Transfer across contacts and electronic methods

| Partner | Alternate PBE0 alignment / eV | Alternate PBE0 S1 / eV | Alternate CAM alignment / eV | Alternate CAM S1 / eV | CAM S1−T1 / eV |
|---|---|---|---|---|---|
| DMAC-DPS | 3.0539 | 2.4429 | 5.1562 | 3.3091 | 0.4128 |
| TCTA | 2.9991 | 2.5329 | 5.0142 | 3.5717 | 0.6401 |
| TAPC | 2.5812 | 2.0288 | 4.6488 | 3.1102 | 0.1962 |
| m-MTDATA | 2.2276 | 1.7699 | 4.2351 | 2.9003 | 0.0427 |

All alternate PBE0 S1 NTOs also show external partner→QAD CT. The CAM singlet proxies retain that direction, while significantly raising absolute CT energies. Compare gaps within one functional: CAM and PBE0 canonical eigenvalues are not on an interchangeable numerical scale. The broad donor-controlled alignment trend transfers across models; exact transition energies, oscillator strengths, local-triplet ordering and the fine DMAC/TCTA step do not.

| Alternate CAM model | Lowest T1 / eV | Assigned CT triplet | CT triplet / eV | SCT−TCT / eV |
|---|---|---|---|---|
| DMAC-DPS | 2.8962 | T2 | 3.1501 | 0.1590 |
| TCTA | 2.9317 | none assigned in 8 roots | — | unassigned |
| TAPC | 2.9140 | T2 | 3.0965 | 0.0138 |
| m-MTDATA | 2.8576 | T1 | 2.8576 | 0.0427 |

CT/local branch labels use an explicit ≥70% donor-hole and ≥70% QAD-electron diagonal-proxy criterion. For CAM DMAC-DPS and TAPC, a lower QAD-local T1 lies below the assigned CT triplet; m-MTDATA T1 is CT/local mixed but passes this criterion. TCTA has no triplet passing that CT criterion among the eight computed roots; this is not proof that no CT triplet exists. Its low triplets are mixed/local. Thus an arbitrarily small S1–T1 gap is not a transferable prediction for all partners. CAM alternate jobs did not calculate SOC; missing CAM SOC is not zero coupling.

## Connection to films and limits of the answer

![Calculated pair levels and molecular transitions compared with film photon energies](images/energy_comparison.png)

The electron remains on essentially the same accepting QAD unit while changing the partner raises the donor occupied level. This provides a molecular energetic cause for lower-energy external CT emission. A distribution of contacts and environmental relaxation could broaden and shift such CT bands in films, but that distribution was not simulated. The observed delayed components are consistent with a triplet reservoir feeding emissive singlets; they do not by themselves specify reverse-ISC kinetics or exclude annihilation/phosphorescent contributions.

The calculations reproduce the broad progression toward TAPC/m-MTDATA, not the full four-peak sequence: DMAC-DPS/TCTA vertical S1 ordering is reversed. Their primary alignment difference is only 0.0005 eV, far below contact and method effects. The alternate PBE0 alignment resolves a small donor-ordered separation, but its S1 ordering still reverses the film order. No film peak difference is treated as a thermodynamic driving force. The model therefore supports an external-CT emission origin and the dominant donor-strength effect, while leaving this fine first step dependent on geometry, relaxation and environment. No claim is made of exact film peaks, delayed-fluorescence rates, device efficiency or unique morphology.

## Evidence, failures and actual resource use

All scientific computation and numerical analysis ran as observable managed native or programmable jobs. The initial predefined xTB batch contained invalid path/conformer requests and ran no chemistry; the subsequent explicitly staged native xTB jobs supplied the actual evidence. Contact-builder v1 failed a steric guard; v2 far contacts were discarded; only corrected v3 contacts were calculated. A first parser failed on truncated virtual-energy printing and was corrected using complete MO population headers. A first NTO analysis failed a coordinate-unit assertion, then was rerun after verifying ORCA's `Angs` unit. An unexecuted queued BO-QAD job was canceled and replaced to use spare cores. These are preserved implementation/preflight failures, not physical nonconvergence of retained models.

The first final-analysis pass additionally revealed an SOC energy-reference error: its 0.406529 eV adiabatic value is superseded. The current unified reanalysis and synthesis use ES0=ESCF+ED3 explicitly and give 0.351383 eV. Raw earlier files remain inspectable, but are not adopted as the relaxed-state energetic evidence.

The archived stable-wait snapshots account for **109 unique terminal managed jobs**, totaling **782.54 process CPU-hours** (user+system), including **782.50 native CPU-hours across 60 native/export jobs** through the corrected synthesis input cutoff. This is a deduplicated process-time sum, not elapsed research time; later report-authoring/verification costs are excluded. Jobs requested at most the 48-core/204800-MiB envelope with no GPU. The final independent DMAC pair SP used 32 cores and 110000 MiB; smaller independent jobs ran concurrently and previously converged pilot outputs were reused. Per-job timings, limits and source wait snapshots are in `resource_use.jobs` of the synthesis.

Key inspectable evidence (all paths are workspace-relative):

- `outputs/execution_jobs/job_7e9a8cdac76f4de7aba8a181d68cc4fd/outputs/synthesis.json`
- `outputs/execution_jobs/job_506b2ff182984b77954a0c150841b6c9/outputs/electronic_results.json`
- `outputs/execution_jobs/job_7e9a8cdac76f4de7aba8a181d68cc4fd/outputs/comparison.csv`
- `outputs/execution_jobs/job_7e9a8cdac76f4de7aba8a181d68cc4fd/outputs/states.csv`
- `outputs/execution_jobs/job_8c323e64054d429e8bf280bf1208432e/outputs/identity_audit.json`
- `outputs/execution_jobs/job_0e38bc4bd9af4727b4834dee6b6ff7ed/outputs/contact_analysis.json`
- `outputs/execution_jobs/job_a989109f8a6645198cd723f9dcc91290/outputs/geometry_audit.json`
- `outputs/execution_jobs/job_a9a90854ef964de89028b0cbefc47eb5/outputs/geometry_audit.json`
- `outputs/execution_jobs/job_fa61f382bba6442b9ed9d5d0ea11cc82/outputs/geometry_audit.json`
- `outputs/execution_jobs/job_39980d2699aa432a8e5b4eb1819a9378/outputs/nto_analysis.json`
- `outputs/execution_jobs/job_3f09fccef8c04e2cb89feabc8a1922de/stdout.log`
- `outputs/execution_jobs/job_acf4e8e32b684cb191867379b41db332/stdout.log`
- `outputs/execution_jobs/job_743af826594f42bdab55366f17edd35a/stdout.log`
- `outputs/execution_jobs/job_1f6fb884dba942fa8f8be2d9da1b25b9/stdout.log`
- `outputs/execution_jobs/job_49c19615156447609b095cfddc1aa982/outputs/nto_analysis.json`
- `outputs/execution_jobs/job_f47c0a649d47467da3fae04794bf5c8b/outputs/nto_analysis.json`
- `outputs/execution_jobs/job_5ac97c0fe01d4e048a345d9864640791/outputs/nto_analysis.json`
- `outputs/execution_jobs/job_b172e0bd569d409eb349044949f05494/outputs/nto_analysis.json`

Native `input.inp`, `structure.xyz`, `stdout.log`, optimized `input.xyz`, state files and NTO files remain in their original job directories. The full artifact index in `results.json` includes native calculation logs, structure paths, all adopted analyses, source maps, code and failure diagnostics. The structured evidence uses stable investigation/evidence/conclusion IDs, and reports the physical meaning and conditions of each number.

Unresolved scope: Two constructed contacts per partner and a small conformer screen are representative molecular models, not an exhaustive association ensemble or a unique 1:1-mass film structure. Optimizer convergence and intact molecular connectivity were checked; no frequency/Hessian verification was performed. No claim of global or Hessian-verified minima is made. Hybrid functional choice materially changes CT energies, local/CT ordering and the lowest singlet-triplet gap. Small def2-SVP basis and an assumed common dielectric are additional systematic uncertainties. Only BO-QAD S1 and T1 were relaxed. Pair transition energies are vertical at ground-state contacts, not simulated film emission maxima; no pair emission spectrum was fitted. Monomer CT/local singlet ordering is not method-independent. Its computed adiabatic gap is not tiny. A triplet-mediated delayed-fluorescence mechanism is plausible, but the particular reverse-intersystem-crossing pathway is not uniquely established. No vibrational nonadiabatic/spin-vibronic coupling, crossing seam, kinetic barrier, temperature-dependent rate, triplet-annihilation rate or phosphorescence lifetime was calculated. Delayed timing alone does not exclude competing mechanisms. Canonical KS alignment is accepting-minus-donor-occupied eigenvalues within each neutral pair under a common convention; it is not an ionization/affinity difference, experimental driving force, Gibbs energy or kinetic barrier. Absolute and relative film peak energies include environmental and relaxation effects absent from the molecular contacts. The DMAC-DPS/TCTA vertical S1 order is reversed in the tested contacts, and their primary orbital separations are effectively tied. Diagonal transition-fragment proxies omit MO coherences and printed small configurations. Exact AO/overlap-based S1 NTO marginals validate the PBE0 CT assignments; all fragment percentages remain partition dependent.
