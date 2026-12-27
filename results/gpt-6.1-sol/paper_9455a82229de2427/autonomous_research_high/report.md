# Formation of the specified silicon–nitrogen ring

**The calculations support formation of the specified singlet C5H7NSi ring through atomic-H loss at the supplied collision energy, within the finite route and electronic-structure model investigated.** The supported mechanism is N-end addition of SiN to intact trans-isoprene, rotation within the bound radical adduct, six-membered Si–C ring closure, C→N hydrogen migration, C→Si hydrogen migration, and Si–H dissociation. The atom-balanced composite reaction energy is **ΔE0 = −150.75 kJ/mol**, compatible with the supplied **−162 ± 27 kJ/mol** channel energy. This establishes a viable candidate route; it does not uniquely identify the measured product or determine its branching fraction.

The highest characterized saddle is the C→N hydrogen-transfer saddle at **−33.05 kJ/mol relative to separated reactants**. It is 57.05 kJ/mol below even the lower supplied collision energy, 24 kJ/mol. Large local barriers above deep intermediates therefore do not by themselves prohibit the route. Finite entrance and release profiles provide separate electronic-energy evidence, with the coverage limits described below.

## States, target identity and energy model

The conserved inventory is neutral-doublet SiN (21 electrons) plus neutral-singlet isoprene (38 electrons): **15 atoms and 59 electrons**. All full-inventory complexes and paths are neutral doublets. The separated product channel is the neutral-singlet ring (14 atoms, 58 electrons) plus neutral-doublet H. The [supplied target graph](../data/target_product.json) defines the constitution investigated; it is not experimental proof of that product.

The optimized target realizes all specified heavy connections and exact attached-H counts, including one N–H and no Si–H. Si has two heavy covalent neighbors. Representative distances are Si–N 1.8005 Å, Si–C 1.8449 Å, and the two conjugated C–C bonds 1.3853 and 1.3722 Å. Mayer orders support this constitution without being interpreted as exact integer formal bond orders. The target is a harmonic minimum with a stable RKS solution. A locally optimized triplet is 245.83 kJ/mol higher at DFT E0. SiN's UKS solution was also explicitly stable. See the [target identity validation](../outputs/execution_jobs/job_afd8dc2cb840439d9b2cd49b548d93da/outputs/target_identity_validation.json) and [optimized target](../outputs/execution_jobs/job_740dfad26b0346d5b4721fc490e3b5aa/target_minus.xyz).

ORCA 6.1.1 optimized and characterized structures with **B3LYP-D3BJ/def2-SVP, RIJCOSX, TightSCF**, generally TightOpt, in the isolated gas phase. Harmonic ZPE was unscaled. Final minima have no imaginary vibrational modes. Saddle assignments use an appropriate single imaginary mode and native paths with relaxed endpoint checks. Electronic refinement used UHF/RHF **DLPNO-CCSD(T), TightPNO, def2-TZVPP and def2-TZVPP/C** on the DFT geometries. H used UHF/def2-TZVPP; a one-electron atom has neither correlation energy nor vibrational ZPE.

For stationary species, **E0 = electronic energy + ZPE at 0 K**. No solvent or thermal Gibbs term is used; the collision experiment is not assigned an equilibrium temperature. All scientific analyses ran as managed programs with named `JobContext` inputs/outputs in the explicit core runtime; numerical array analyses used NumPy 2.4.6. Native inputs, commands, state declarations and outputs are linked in [results.json](results.json).

The screening sequence constructed target and intermediate candidates, repaired soft imaginary modes in initial planar structures, explored bond/dihedral coordinates, refined actual saddles, and validated connections. Eight-core pilots suffered severe MPI overhead; serial comparison agreed energetically and was faster. Subsequent independent serial jobs ran concurrently. Resource choices and failed attempts remain in the [saved job inventory](../outputs/terminal_scientific_job_inventory.json).

## Atom-balanced channel arithmetic

The stoichiometric expression is

**ΔE0 = E0(C5H7NSi, singlet) + E0(H, doublet) − E0(SiN, doublet) − E0(C5H8, singlet).**

Using the calculated composite values in Eh:

```
[−537.983463633235 − 0.499809832231]
− [−343.596993505797 − 194.828861228962]
= −0.057418730707 Eh
× 2625.49963948 kJ mol⁻¹ Eh⁻¹
= −150.75285677 kJ/mol.
```

The common separated-reactant composite E0 is **−538.425854734759 Eh**. Full arithmetic, electronic energies, ZPE, frequencies, coupled-cluster diagnostics and source identities are in the [final stationary-energy analysis](../outputs/execution_jobs/job_7a631bcb1e4c4a188c0d57f0b4ae950e/outputs/final_stationary_energies.json).

The DFT E0 channel is −199.99 kJ/mol. This method dependence and elevated SiN open-shell coupled-cluster diagnostics limit absolute accuracy; no statistical computational error bar is claimed. A canonical UCCSD(T) SiN check differs from DLPNO by 1.58 kJ/mol, testing that approximation locally rather than quantifying the total error. The experimental ±27 kJ/mol is an uncertainty on the supplied channel observation, not a universal computational tolerance. Agreement of the composite endpoint with that observation supports compatibility, not unique assignment.

## Connected formation mechanism

The following stationary energies share the same separated-reactant E0 reference. Local barriers use the preceding well as their reference.

| Stationary structure/channel | Composite E0, kJ/mol | Forward local barrier, kJ/mol |
|---|---:|---:|
| SiN + ground trans-isoprene | 0.00 | — |
| Captured trans N-bound adduct | −207.67 | — |
| Bound trans→cis rotation saddle | −154.22 | 53.45 |
| Cis N-bound adduct | −206.88 | — |
| Si–C ring-closure saddle | −157.38 | 49.51 |
| Six-membered cycloadduct | −179.13 | — |
| C→N H-transfer saddle | −33.05 | 146.07 |
| NH radical minimum | −288.87 | — |
| C→Si H-transfer saddle | −195.54 | 93.33 |
| SiH radical minimum | −318.74 | — |
| Singlet target + separated doublet H | −150.75 | — |

![Stationary E0 energies and separate finite electronic entrance/release profiles](../outputs/execution_jobs/job_86952023d2fa4be79b9d5ea53f532507/outputs/route_energy_profiles.png)

The [standalone SVG figure](../outputs/execution_jobs/job_86952023d2fa4be79b9d5ea53f532507/outputs/route_energy_profiles.svg) and [figure data](../outputs/execution_jobs/job_86952023d2fa4be79b9d5ea53f532507/outputs/figure_data.json) are reproducible managed outputs. Dotted joins between stationary levels guide the eye and are not computed trajectories.

**Entrance.** Optimized ground-state SiN and trans-isoprene were placed intact with N approaching the terminal carbon that becomes target C6. Sixteen independent axial single points cover N–C = 10–1.5 Å, reusing five pilot calculations. Their sampled electronic maximum is **+0.11955 kJ/mol** at 7 Å. At 2.2 Å the energy is −53.78186 kJ/mol. Unconstrained native optimizations from axial and 45° tilted 2.2 Å geometries reach the same trans N-bound minimum, with no imaginary frequencies. Every original C–C bond and C–H attachment is retained. The axial native descent contains 30 frames, with a maximum atom displacement between optimizer frames of 0.188 Å. These are finite approach and geometry-descent records, not collision trajectories or an entrance IRC. See the [approach profile](../outputs/execution_jobs/job_3d174efdf5d446c7b419409e850c14df/outputs/refined_intact_entrance_profile.json), [capture trajectories](../outputs/execution_jobs/job_306a2f1c87e8420da0678aac2aad2e0b/outputs/intact_capture_paths.json) and [identity audit](../outputs/execution_jobs/job_9ea2f0c1343f4dc498185a1c51306259/outputs/intact_capture_torsion_identity_audit.json).

**Bound rotation.** The central diene torsion rotates after capture. Its saddle has one imaginary mode, −117.07 cm⁻¹, at a 98.54° torsion; displacement along that mode changes the torsion. The native IRC has 111 frames. Its forward branch reached the 100-step cap at 146.40°, while the backward branch met ORCA's IRC gradient threshold at 73.04°. Actual unconstrained endpoint optimizations reach the trans and cis minima, respectively. Their native optimization trajectories are included in the mapped route. Thus this connection is **finite IRC plus endpoint relaxation**, not two IRC branches fully converged to minima. An independent 23-point relaxed torsion scan, 176.64→0.70°, preserves all C–C bonds and H attachments and has a sampled electronic maximum of −193.05 kJ/mol. See the [mode check](../outputs/execution_jobs/job_775675c7916443ba87dd411808191cdf/outputs/bound_torsion_TS_mode.json), [IRC/endpoint analysis](../outputs/execution_jobs/job_41227eab14134206aae55e5fe09b821d/outputs/torsion_IRC_plus_relaxation_connection.json), and [torsion scan](../outputs/execution_jobs/job_1e89257fcb5a4b38944375b3812e01ea/outputs/bound_torsion_scan.json). Common-orientation reoptimization of the torsion-derived and closure-derived cis endpoints gives an all-atom RMSD of **0.001857 Å** and an electronic difference of **0.02775 kJ/mol**, confirming their shared basin ([validation](../outputs/execution_jobs/job_2443093477f5453a8c994411e093dc51/outputs/cis_junction_common_orientation.json)).

**Closure and H migrations.** Si bonds to the other diene terminus, creating the six-membered Si–N–C4 ring and reorganizing the π bonds. The next step transfers one terminal-carbon H to N. A hydrogen on the opposite terminal carbon then migrates to Si, producing the SiH radical that releases H.

| Connection | Imaginary mode, cm⁻¹ | Native path evidence |
|---|---:|---|
| Si–C ring closure | −268.39 | [94-frame IRC and relaxed endpoints](../outputs/execution_jobs/job_8af884bd2ffe4743a655301ffeb7a5dc/outputs/actual_closure_connection.json), both IRC directions converged |
| C→N H migration | −1829.20 | [60-frame IRC and relaxed endpoints](../outputs/execution_jobs/job_0dde917877fa4d0ab36c6cfa79ad1c74/outputs/TS_NH_connection.json), both directions converged |
| C→Si H migration | −967.51 | [89-frame IRC and relaxed endpoints](../outputs/execution_jobs/job_5e0ff1961c814413ac4b05c1519e7a86/outputs/TS_SiH_connection.json), both directions converged |

**Exit.** The native 24-point relaxed Si–H scan covers 1.52–6 Å and rises monotonically in total electronic energy. Its sampled maximum remains **−189.06 kJ/mol electronically relative to reactants**. At the last frame H is at least **5.3456 Å** from every heavy atom. It has Mulliken charge +0.000018 e and spin population 0.999969, supporting neutral atomic-H character. A closest-heavy label changing at large separation is not formation of another bond. The residual singlet ring optimizes to the independently calculated target: heavy RMSD 0.000256 Å and all-atom RMSD 0.00390 Å. See the [release profile](../outputs/execution_jobs/job_c8356272cc9841398fe6c7130a08eeb7/outputs/SiH_scan_analysis.json), [H population check](../outputs/execution_jobs/job_ca82597f2da14cffa89d98ecd0da292b/outputs/released_H_mulliken_only.json), and [product comparison](../outputs/execution_jobs/job_c207ae5ba6114d9bb96eb8af0a41f95d/outputs/mapped_comparisons.json). The channel E0 uses independently calculated **separated H**, not the finite 6 Å endpoint.

## Continuous atom and hydrogen correspondence

Full-inventory zero-based rows are Si0, N1, followed by isoprene local atoms 1–13 as rows 2–14. Heavy correspondence is:

| Reactant identity | Global row | Target label |
|---|---:|---|
| SiN Si1 | 0 | Si2 |
| SiN N1 | 1 | N1 |
| Isoprene C1 | 2 | C3 |
| Isoprene C2 | 3 | C4 |
| Isoprene methyl C3 | 4 | C7 |
| Isoprene C4 | 5 | C5 |
| Isoprene C5 | 6 | C6 |

The **final global mapping** gives the fate of every original H:

| Isoprene local H ID | Global row | Fate in this route |
|---|---:|---|
| 6 | 7 | Remains on target C3 |
| 7 | 8 | C3→Si2→separated atomic H |
| 8, 9, 10 | 9, 10, 11 | Remain on methyl target C7 |
| 11 | 12 | Remains on target C5 |
| 12 | 13 | Target C6→N1; retained as N–H |
| 13 | 14 | Remains on target C6 |

The [complete correspondence record](../outputs/execution_jobs/job_21b57720a739436195de3c1ee3e0b406/outputs/final_global_route_correspondence.json) specifies one fixed nuclear permutation and orthogonal spatial transformation for every entire native component. This resolves equivalent H labels and mirror-related geometries at junctions; it is not a physical H-exchange step. Raw labels differ between independent native calculations, so earlier partial mapping conventions must not be mixed with this final table. Representative globally mapped files are the [C→N IRC](../outputs/execution_jobs/job_21b57720a739436195de3c1ee3e0b406/outputs/final_global_mapped_route/NHtransfer_IRC.xyz), [C→Si IRC](../outputs/execution_jobs/job_21b57720a739436195de3c1ee3e0b406/outputs/final_global_mapped_route/SiHtransfer_IRC.xyz), [release scan](../outputs/execution_jobs/job_21b57720a739436195de3c1ee3e0b406/outputs/final_global_mapped_route/release_scan.xyz), and [released ring](../outputs/execution_jobs/job_21b57720a739436195de3c1ee3e0b406/outputs/final_global_mapped_route/released_target.xyz).

## Collision interpretation and coverage limits

The evidence supports energetic accessibility of this finite route at 25 ± 1 kJ/mol. Exothermic capture creates a chemically activated isolated complex; no collisional stabilization or thermalization of each intermediate is assumed. The local C→N barrier is 146.07 kJ/mol, but its saddle is −33.05 kJ/mol on the common reactant E0 reference. Comparing that local barrier directly with 25 kJ/mol would use inconsistent references.

Finite profiles instead use **total DFT electronic energies without ZPE**, referenced to Eelectronic(SiN)+Eelectronic(isoprene) = **−538.968083895519 Eh**. They remain separate from stationary E0. The [balanced native path audit](../outputs/execution_jobs/job_ba09d323fd9349c2aae2e4aaba2112bf/outputs/final_global_path_energy_and_H_audit.json) reports actual sampled maxima: torsion IRC −176.32, closure IRC −209.43, C→N IRC −79.05, and C→Si IRC −260.92 kJ/mol electronically. Initial IRC algorithm steps can lie above the optimized saddle electronically; these recorded steps are retained rather than silently replaced by the saddle energy. All remain submerged. Target-only frames in this final audit include the independent H electronic energy to preserve the full inventory.

Coverage is finite: one axial rigid approach family, two capture orientations, four characterized saddles, the stated native paths and endpoint descents, and a finite Si–H release coordinate. Samples do not prove an upper bound between points, infinite-range topology, every orientation/impact parameter, dynamical passage, or competition with other channels. The experimental observation and computed route do not supply a branching fraction, rate, unique product identity or all-isomer exclusion. The singlet/triplet comparison and SCF stability checks are local electronic-state tests, not an exhaustive state search.

## Revisions, failures and reproducibility

The original N–C release scan completed normally but broke the diene C5–C6 bond and retained SiN on another carbon. It is [rejected as entrance evidence](../outputs/execution_jobs/job_1fd3b846033948e2af425fb0c2294222/outputs/Nbound_entrance_profile.json); its energy maximum is not used for intact-reactant formation. The replacement route explicitly starts from intact ground trans-isoprene. An isolated-isoprene torsion scan reached +28.86 kJ/mol electronically; no pre-capture cis rotation is assumed.

A midpoint closure search found a methyl-torsion saddle, not closure. The actual closure saddle came from a relaxed Si–C scan maximum and was checked by native IRC. Native ORCA NEB crashed with exit 139. Alternative pysisyphus paths were partial or had conflicting convergence metadata, and do not replace the native validated connections. Cancelled job `job_879085fdb45049fea08e20e2b69e2e18` has a missing identity-bound Action result; its saved outcome and accessible raw partial files are preserved, and no scientific validity is inferred from the inaccessible result. Nothing was resubmitted merely to repair a recovery index.

Earlier scan analyses using `relaxscanscf.dat` were superseded: that table omits terms. Corrected analyses use `relaxscanact.dat` and check it against native XYZ total energies. An initial global audit also omitted separated H for the isolated 14-atom product; it is superseded by the linked balanced audit. These corrections do not relabel failed or partial calculations as successful mechanisms.

[results.json](results.json) records models, operations, quantitative results, claims, validations and actual SHA256 hashes for selected original inputs/outputs, Hessians, mapped structures and executed analysis sources. Native job directories retain the exact `request.json`, native input files, `stdout.log`, structures and other generated outputs. The [terminal scientific job inventory](../outputs/terminal_scientific_job_inventory.json) preserves successful, failed, cancelled and partial outcomes. The [evidence hash record](../outputs/execution_jobs/job_f143132efa824bf388c55ec3256dea90/outputs/submission_evidence_hashes.json) was generated by a managed program from the archived selected files. No numerical claim relies on a guessed energy or an inaccessible saved result.
