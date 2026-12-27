The specified silicon–nitrogen ring can be formed through the calculated neutral-doublet network. Its singlet-target-plus-H channel has **ΔE0 = −152.4 kJ/mol** with DLPNO-CCSD(T)/def2-TZVPP electronic energies plus DFT zero-point corrections, and **−167.3 kJ/mol** at B3LYP-D3BJ/def2-TZVP. Both are compatible with the supplied −162 ± 27 kJ/mol observation. A connected mechanism supports formation at 25 ± 1 kJ/mol collision energy within the methods and finite path coverage described below. This establishes a formation route for the specified target; it does not identify a unique measured product or determine a branching fraction.

The complete reacting inventory is neutral C5H8NSi: 15 atoms and 59 electrons, with total multiplicity two. The starting fragments are neutral-doublet SiN and neutral-singlet isoprene. The outgoing fragments are the specified 14-atom, 58-electron neutral-singlet C5H7NSi ring and neutral-doublet H. H remains in every combined reaction-path calculation. No H atom was inserted or deleted to create an intermediate.

The target optimization retains the supplied six-membered heavy-atom cycle and seven attached hydrogens. Silicon has the specified two-coordinate constitution. The harmonic singlet minimum has no significant imaginary mode, and its native SCF stability calculation reports a stable wavefunction. One independently optimized triplet candidate lies 239.44 kJ/mol higher in E0; this is a limited state check, not an exhaustive spin-surface search. The ring fragment at the final release point matches the independently optimized target to 0.0147 Å all-atom RMSD after proper alignment and has exactly the supplied hydrogen counts. See the [target geometry](../outputs/execution_jobs/job_6315c9b8ab6348b998ddfcc28ac6c247/target_restart.xyz), [stability output](../outputs/execution_jobs/job_d2c4c0d9bcce48449d907aacb4eb2074/stdout.log) and [release-identity audit](../outputs/execution_jobs/job_b39ae99c0dfd46bbb7b3e84380737bd0/outputs/target_release_identity_audit.json).

The investigation used ORCA 6.1.1 native calculations and managed Python analyses in the explicitly selected `core` runtime. Structure preparation, path screening, constrained scans, saddle searches and directional IRC traces used B3LYP-D3BJ/def2-SVP with explicit charge zero and the specified multiplicity. The workflow first screened candidate connections, refined retained stationary structures with B3LYP-D3BJ/def2-TZVP, and validated actual saddle modes and endpoint identities. TightSCF and TightOpt settings were used for retained stationary refinements; exact native decks preserve convergence, NEB-image, IRC and constraint settings. DLPNO-CCSD(T)/def2-TZVPP with TightPNO supplied electronic single-point checks on the refined geometries. Open-shell calculations used unrestricted references. The one-electron H contribution to the coupled-cluster energy column uses UHF in the same larger basis, for which correlation vanishes. No solvent model, thermal solution free energy, rate fitting or branching model was used.

All stationary comparisons use **0 K E0 = Eelectronic + ZPE**, with unscaled harmonic zero-point energies. The coupled-cluster column adds the same DFT ZPE to the coupled-cluster electronic energy. Each method has its own common separated SiN + isoprene reference. Native outputs also print finite-temperature thermochemical quantities; those Gibbs energies were not used here.

The atom-balanced reaction and arithmetic are

**SiN(0, doublet) + C5H8(0, singlet) → C5H7NSi(0, singlet) + H(0, doublet)**,

**ΔE0 = [E0(target) + E0(H)] − [E0(SiN) + E0(isoprene)].**

| Species | DFT electronic / Eh | ZPE / Eh | CC electronic / Eh |
|---|---:|---:|---:|
| SiN | -344.090342206199 | 0.00268449 | -343.599502198708 |
| isoprene | -195.267685150627 | 0.11322699 | -194.942124922629 |
| target | -538.918454834953 | 0.11138223 | -538.095339099498 |
| H | -0.498764293374 | 0.00000000 | -0.499809832231 |

dft: [-539.305836898327 − (-539.242115876826)] Eh × 2625.49963948 kJ mol⁻¹ Eh⁻¹ = **-167.300 kJ/mol**.

CC: [-538.483766701729 − (-538.425715641337)] Eh × 2625.49963948 kJ mol⁻¹ Eh⁻¹ = **-152.413 kJ/mol**.

The observed interval is an experimental channel-energy constraint, not a universal computational tolerance. Compatibility of the two calculated endpoints is useful evidence, but the pathway investigation below is needed to support actual formation. The complete numerical extraction and source logs are linked by the [final energy inventory](../outputs/execution_jobs/job_ca599a8e2e644d2fa1bd8aeb4a310b38/outputs/final_energy_inventory.json) and structured [results](results.json).

The connected primary route is:

1. The **N end of SiN approaches isoprene C5**, forming an N–C5-bound trans adduct while retaining the carbon skeleton and all eight hydrogens.
2. **Adduct torsion folds the carbon chain.** This is a separate elementary conformational step. The first saddle initially sought as ring closure was reidentified from its actual endpoints as this torsion.
3. **Si–C1 bond formation closes the six-membered Si–N–C4 ring.** A separately located saddle connects the folded N-bound adduct and the ring; this connection is not inferred from the intended endpoint drawings.
4. **C5-to-N hydrogen transfer creates N–H.** The native path moves original isoprene H12 to N.
5. **C1-to-Si hydrogen transfer creates Si–H.** This path moves original isoprene H7, while N–H12 remains intact.
6. **Si–H extension releases atomic H7**, leaving the specified divalent-silicon singlet ring.

All four internal saddles have one significant imaginary mode at the refined level: adduct torsion −122.18 cm⁻¹, actual ring closure −281.43 cm⁻¹, C5-to-N H transfer −1779.97 cm⁻¹ and C1-to-Si H transfer −956.54 cm⁻¹. Their identities follow the native directional evidence and separately optimized endpoint checks. A [native-Hessian basis-continuity audit](../outputs/execution_jobs/job_ea8aa5f505d54322b4b836ca0222b85a/outputs/TS_basis_continuity.json) gives SVP/TZVP all-atom saddle RMSDs of 0.018–0.028 Å and normalized absolute imaginary-mode overlaps of 0.976–1.000. This supports assigning the refined energies to the traced saddles; it is not an independent TZVP IRC. These directions and their actual coverage are tabulated here; original failed jobs remain recorded even when a later serial run completes the required direction.

| Native connection | Direction and endpoint | IRC frames | Selected direction converged |
|---|---|---:|---|
| Adduct torsion | forward → Capture_trans | 100 | False |
| Adduct torsion | backward → Ncis | 9 | True |
| Si-C1 closure | forward → Ncis | 63 | True |
| Si-C1 closure | backward → ring | 13 | True |
| C5-to-N H transfer | forward → NH_ring | 33 | True |
| C5-to-N H transfer | backward → ring | 28 | True |
| C1-to-Si H transfer | forward → NH_ring | 26 | True |
| C1-to-Si H transfer | backward → SiH_ring | 44 | True |

Seven of the eight selected primary directions meet ORCA's IRC convergence criterion. The torsion forward serial run terminated normally at its 100-step limit **without IRC convergence**; it is a retained partial trace, not a completed IRC. Native tight endpoint optimizations supply the explicitly identified relaxation connections to stationary minima. IRC stopping geometries can differ appreciably from these tight minima; small inter-segment join RMSDs quoted below compare optimized minima, not the raw last IRC frames. The latest serial endpoints were independently relaxed and checked against the prior minima ([latest endpoint identity audit](../outputs/execution_jobs/job_a81615d56e5e4c84973e3fae16e6b5b3/outputs/latest_serial_endpoint_identity.json)).

The [native-path coverage audit](../outputs/execution_jobs/job_649d03eb36074b7f90ae400c1554bbb4/outputs/primary_native_IRC_coverage.json) identifies every raw log, trajectory, selected direction, job termination status and endpoint comparison. Useful native starting records include the [torsion search](../outputs/execution_jobs/job_612c377419ac4c6c87232c97cb484884/ring_closure_neb_only.inp), [actual ring-closure search](../outputs/execution_jobs/job_6f1c26b585c9468d9c24a4cc14afd57b/Ncis_to_ring.inp), [N–H transfer search](../outputs/execution_jobs/job_35144de722b14f44b15911aee9826c69/H_shift_neb.inp) and [C-to-Si H-transfer input and IRC](../outputs/execution_jobs/job_a872162ca2e04bb3b139461e6fe35fce/release_TS.inp). Their raw outputs, refined frequency calculations and exact input hashes remain in the corresponding job directories and artifact records.

The following stationary E0 values are in kJ/mol relative to separated SiN + isoprene, set to zero separately in each column. The actual captured trans conformer was refined independently: an earlier optimized N-bound rotamer is geometrically different and its energy was not substituted for the capture state.

| Stationary channel/node | DFT E0 | CC electronic + DFT ZPE |
|---|---:|---:|
| Separated SiN + isoprene | 0.00 | 0.00 |
| Trans N-bound capture adduct | -223.11 | -208.66 |
| Adduct torsion TS | -168.70 | -154.68 |
| Folded N-bound adduct | -221.62 | -207.76 |
| Si-C1 ring-closure TS | -180.79 | -158.26 |
| Six-membered ring before N-H formation | -202.48 | -179.59 |
| C5-to-N H-transfer TS | -58.39 | -34.84 |
| NH ring | -314.50 | -290.46 |
| C1-to-Si H-transfer TS | -231.95 | -197.24 |
| SiH ring | -349.70 | -320.98 |
| Specified target + H | -167.30 | -152.41 |

Local barrier heights must be distinguished from this common reference. The ring-to-NH H-transfer barrier is 144.75 kJ/mol above the preceding ring at the coupled-cluster-plus-ZPE level, but its saddle is **−34.84 kJ/mol relative to separated reactants**. The Ncis ring-closure barrier is 49.50 kJ/mol locally, and the NH-to-SiH migration barrier is 93.22 kJ/mol locally; their common-reference heights are −158.26 and −197.24 kJ/mol. The product asymptote is 168.57 kJ/mol above the deep SiH well while remaining −152.41 kJ/mol below reactants. Thus comparing these local well depths directly with the 25 kJ/mol collision energy would be incorrect. The isolated adduct is chemically activated by the energy released on capture; the primary internal saddles all lie below the common reactant E0 reference.

Entrance evidence is explicitly nonstationary and electronic-only. The [defined rigid approach geometries and native inputs](../outputs/execution_jobs/job_b86bb8db326941b7880ede874ac445f9/outputs/rigid_N_tzvp_profile_inputs/) place intact, independently optimized ground-state reactants along a normal N-end approach over isoprene C5. At twelve sampled N–C5 distances from **6.0 to 1.8 Å**, the B3LYP-D3BJ/def2-TZVP electronic energy decreases from **+0.223 to −57.844 kJ/mol** relative to separated electronic reactants; the sampled maximum is the 6 Å point. The analogous SVP profile decreases from +0.080 to −70.975 kJ/mol. Its 6 Å calculation was reused from the original intact-reactant pilot rather than repeated. The [larger-basis profile audit](../outputs/execution_jobs/job_4485e420694c43c88a720baf17efa518/outputs/rigid_N_tzvp_entry_profile_audit.json) records every energy, state diagnostic and source job. These finite curves hold fragment internal coordinates fixed and are not claimed to be minimum-energy paths or E0 curves.

Starting at the short end of the SVP profile, a native unconstrained optimization reaches the actual N-bound adduct in 21 retained frames, with unchanged H attachments and a maximum electronic energy of −70.975 kJ/mol relative to separated SVP reactants. It matches the trans endpoint of the torsion path within 0.0041 Å. The [native capture input/output](../outputs/execution_jobs/job_88ead46645e244c9abb0c4e76e34badb/N_capture_from_intact.inp) and [relaxation audit](../outputs/execution_jobs/job_67d23fec1adf49bb81e9eeffde493060/outputs/capture_relaxation_audit.json) distinguish optimizer frames from IRC frames. This completes the finite entrance-to-adduct connection without replacing intact isoprene by a preassembled ring.

Exit evidence is also electronic-only. Twenty unique converged relaxed constrained points cover **Si–H = 1.5–7.0 Å**, combining twelve points before an MPI interruption with a nine-point continuation and omitting the repeated overlap. The sampled energy rises toward separated target + H without a sampled overshoot. At 7 Å, the remaining interaction is **−0.159 kJ/mol** relative to separately calculated SVP electronic products, and H is **5.921 Å** from its nearest heavy atom. The native Mulliken diagnostic places spin population 0.999989 on departing H and approximately zero on the ring, with total ⟨S²⟩ = 0.750000. At the entrance's 6 Å point, spin is localized on SiN and both fragments are effectively neutral. The [release profile](../outputs/execution_jobs/job_8e2bc77fc9ca46d1a36ba46f895e29cc/outputs/release_profile_audit.json), [head input](../outputs/execution_jobs/job_176a501de61a4272ac83bcedc0101fc1/SiH_release.inp), [continuation input](../outputs/execution_jobs/job_381326f12a8546a39f634e29f7d8fbae/SiH_release_continue.inp) and [asymptotic-state audit](../outputs/execution_jobs/job_ae64e22f959d45e4850da3875ed90747/outputs/asymptotic_states_audit.json) retain the native evidence. These samples support the outgoing connection over their stated domain; they do not establish a universal barrierless exit at every orientation or beyond the sampled range.

The complete correspondence starts with original source rows `SiN:Si1`, `SiN:N1`, then isoprene IDs 1–13. The heavy map is SiN Si1→target Si2 and N1→target N1; isoprene C1→target C3, C2→C4, C3→C7, C4→C5 and C5→C6. Proper rotations and graph-allowed H permutations join shared optimized minima. One fixed map applies to every frame in each native segment; there is no frame-by-frame H relabeling. The largest optimized-minimum join mismatch is 0.00825 Å. The [source mapping audit](../outputs/execution_jobs/job_9361b598f9f84058a7d95e7ea0e3a7aa/outputs/source_mapped_route_audit.json) and [mapped structures and trajectories](../outputs/execution_jobs/job_9361b598f9f84058a7d95e7ea0e3a7aa/outputs/source_mapped_route/) provide the actual files.

| Original isoprene H ID | Initial attached atom | Calculated fate |
|---|---|---|
| 6 | isoprene:1 | isoprene:1; none |
| 7 | isoprene:1 | separated atomic H; C1 to Si to atomic H |
| 8 | isoprene:3 | isoprene:3; none |
| 9 | isoprene:3 | isoprene:3; none |
| 10 | isoprene:3 | isoprene:3; none |
| 11 | isoprene:4 | isoprene:4; none |
| 12 | isoprene:5 | SiN:N1; C5 to N |
| 13 | isoprene:5 | isoprene:5; none |

Thus **isoprene:12** supplies N–H, while **isoprene:7** leaves through Si–H. H7/H12 numbering is a reproducible correspondence for the supplied graph-labeled homotopic hydrogens in the chosen embedding, not an experimental isotope assignment.

Several unsuccessful calculations changed the investigation. The original supposed ring-closure saddle connected two open adduct conformers and was relabeled torsion. A distant-H NEB result had two soft imaginary modes and trivial asymptotic traces and was rejected as an elementary exit saddle. A reverse entrance scan completed numerically but broke the isoprene carbon skeleton and was rejected as entrance proof. Extracting and optimizing the hydrocarbon fragment of a Si-bound intermediate produced cyclobutene rather than cis-isoprene; its dependent scans were cancelled. A separately prepared planar cis-isoprene structure retained the diene but had a torsional imaginary mode, so it was not substituted for the optimized trans reference. Optional additional approach scans were cancelled once the chosen N-end entrance was connected. Original parser, coordinate-constraint, memory and MPI failures, and their genuine partial outputs, remain in the operation records; they are not relabeled as completed paths.

A limited exploratory branch within this same-target investigation found a five-membered SiC4 intermediate with exocyclic N and a candidate N-insertion/ring-expansion saddle. Its refined E0 is +8.66 kJ/mol on the coupled-cluster common reference (−5.44 kJ/mol at DFT), with one imaginary mode, −510.62 cm⁻¹. The [native directional audit](../outputs/execution_jobs/job_3f018fbe8c0d4f80b22ed864881949e2/outputs/Si5_exploratory_IRC_audit.json) retains the interrupted 40-frame forward trace and the converged 42-frame backward trace. Separate normal, zero-imaginary endpoint optimizations match the [primary six-membered ring](../outputs/execution_jobs/job_79e651659ec0421ea3c48c62e29f9ce9/outputs/Si5_expansion_F_ring_identity.json) to 0.00170 Å and the [five-membered intermediate](../outputs/execution_jobs/job_eea4c78b45c548d29b714893f46371f5/outputs/Si5_expansion_B_identity.json) to 0.00135 Å all-atom RMSD. These IRC-plus-relaxation results support that intramolecular connection, while the forward IRC itself remains incomplete. No complete separate Si-end entrance or second product network is asserted, and this exploratory connection is not needed for the primary N-capture conclusion.

The primary mechanistic conclusion rests on native calculations rather than endpoint compatibility alone. The finite entrance has no sampled electronic excess remotely comparable to 25 kJ/mol, and the validated primary internal stationary saddles are below separated-reactant E0. The outgoing profile connects the SiH minimum toward the correct singlet-ring-plus-doublet-H limit. These results support formation under the supplied collision conditions, conditional on the stated electronic-structure approximations and finite configuration coverage. They do not calculate a collision probability or angular-momentum-resolved threshold.

No calibrated computational uncertainty is assigned. SiN has T1 = 0.0441, warning that single-reference electronic energies may have appreciable error. DFT/CC differences, finite basis and PNO approximations, unscaled harmonic ZPE, spin contamination and incomplete sampling are not converted into the experimental ±27 kJ/mol uncertainty. The SCF stability result applies specifically to the optimized target; it is not a proof of all roots on every surface. Finite approach and release profiles use electronic energies and their own separated electronic references, while all stationary channel and saddle comparisons use E0. Other product networks, all-isomer exclusion, branching fractions and interstellar rates remain outside scope.

Reproducible numerical analyses include [stationary energy extraction](../code/finalize_energy_inventory.py), [source mapping](../code/map_complete_route.py), [native IRC coverage](../code/audit_native_IRC_coverage.py), [rigid entrance analysis](../code/analyze_rigid_N_tzvp_profile.py) and [release analysis](../code/release_profile_audit.py). Their executed frozen programs, declared inputs/outputs and hashes are linked in `results.json`; the original native inputs, outputs, Hessians, structures and trajectories remain under `outputs/execution_jobs/`. The copied [public observations](../outputs/public_inputs/observations.json) preserve the supplied measurement and its interpretation limit.
