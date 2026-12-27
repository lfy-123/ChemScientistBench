# Hydrogenation of phenyl(trimethylsilyl)methanone by C_A

## Bottom line

The chemically consistent working mechanism is **activation of the neutral cyclopentadienone–Fe tricarbonyl by N-oxide-assisted CO removal, heterolytic H2 cleavage at the dicarbonyl fragment to give an Fe–H/hydroxycyclopentadienyl pair, and outer-sphere delivery of Fe–H to the acylsilane carbonyl carbon with ligand O–H delivery to carbonyl oxygen**. Alcohol release and another H2-cleavage event would return the active pair. The calculations support these as chemically plausible organizations, not as a fully validated closed catalytic cycle.

The overall substrate hydrogenation is downhill by **−27.870 kcal mol−1 in electronic energy** at PBE0/def2-SVP/D4/SMD(toluene): E(alcohol) − [E(acylsilane)+E(H2)] = −754.389603945700 − (−753.181619880477 −1.163570752190) = −0.044413313033 Eh. All three species are neutral singlets. This is neither ΔG(353.15 K) nor a kinetic barrier; no concentration/pressure standard-state correction was applied. [Managed derivation](../outputs/execution_jobs/job_6eb46ddd468440b1859332c1c09cb17f/research/dft_reaction_energy.json).

**No defensible favored absolute configuration can be assigned from the completed calculations.** The reported 86:14 er is unsigned. R and S product structures are established, but there is no validated like-for-like A/B saddle-energy difference. The only frequency/IRC-characterized productive transfer segment is R-forming, whereas the geometry-converged active-pair alcohol-product-side structure is S-forming and was not frequency characterized as a vibrational minimum. Those observations answer different questions and do not determine kinetic selectivity. Accordingly, this report does **not** claim a predicted R or S product, an experimental er, or a ΔΔG‡.

## Models and conditions

C_A was built from the supplied graph as a neutral-singlet tricarbonyl with the two specified S,S pyrrolidine centers and N-sulfonyl-4-phenylphenyl arms; the initial structure is [CA_precatalyst_initial.xyz](../outputs/execution_jobs/job_e56720a4a1104d40855245a16365a0b3/research/initial_structures/CA_precatalyst_initial.xyz). The calculation set concerns only C_A, H2, the specified acylsilane/alcohol, CO, and the activation additive. C_B and its er were not substituted.

Two levels were used:

- **PBE0/def2-SVP/D4/SMD(toluene)** for small-molecule reference energies and attempted large-catalyst refinement; normal geometry convergence, explicit charge/spin.
- **GFN2-xTB/XTB2** for large-model screening, saddles, frequencies, IRC, NEB, and mode following. Most large-model xTB energies are gas phase and are explicitly labeled as electronic screening values. Optimization levels (loose or normal) are retained in the derived energy table.

Experimental conditions were 0.2 mmol substrate, 2 mol% C_A, 4 mol% trimethylamine N-oxide, 0.3 mL toluene, 30 atm H2, 353.15 K, 12 h, with 87% yield and unsigned 86:14 er. No 353.15 K thermochemical profile was calculated. Electronic energies below therefore carry no experimental-standard-state interpretation.

## 1. Chemical account and productive return

1. **Precatalyst activation.** The N-oxide is proposed to oxidize/remove coordinated CO, opening a coordination site and producing a dicarbonyl fragment. An end-state xTB comparison gives ΔE = −79.527 kcal mol−1 for tricarbonyl → dicarbonyl + CO: E(dicarbonyl)+E(CO)−E(tricarbonyl) = −145.934813064035 −6.121850167916 −(−151.929928660102) = −0.126734571849 Eh. Components are neutral singlets; the tricarbonyl/dicarbonyl optimizations were loose and CO normal, all gas-phase GFN2-xTB. This is a **reaction electronic energy**, not the barrier for oxidative CO removal. No activation-assisted CO-loss TS was found.
2. **H2 activation.** H2 binds at the open Fe site and is cleaved across Fe and the cyclopentadienone oxygen to generate a neutral Fe–H/ligand–OH pair. The optimized singlet pair is at −147.432704123952 Eh ([native optimization](../outputs/execution_jobs/job_2218243f389047ba9a2b2c2bcffa4787/outputs/optimize_geometry/xtb/4be284e6b4ee/stdout.log)). Relative to separately optimized dicarbonyl plus isolated H2, the xTB end-state difference is −323.296 kcal mol−1. This unusually large semiempirical stabilization is only a conditional model result; the very negative value warns against treating it as experimental thermochemistry. The original nominal H2-adduct optimization reached −147.022974889968 Eh but had H77–H78 = 2.759 Å, so it was already dissociated and is not an intact-H2 reference ([caveat record](../research/original_h2_adduct_caveat.json)).
3. **Substrate reduction.** The Fe–H is delivered to the carbonyl carbon and ligand O–H to oxygen. This can be concerted or asynchronous; the characterized original face-B saddle is specifically **late hydride transfer after substrate protonation**, not synchronous transfer from an intact Fe–H/OH pair. The acylsilane becomes PhCH(OH)SiMe3 without Si–C cleavage.
4. **Catalyst return.** Product dissociation leaves the unsaturated dicarbonyl state, and H2 binding/cleavage regenerates Fe–H/OH. This closure is chemically required by the proposed cycle but was not kinetically validated: intact-H2 NEB and H2 OptTS/relaxation did not converge, and product release was not assigned a TS.

The neutral singlet active pair lies **119.616 kcal mol−1 below** its separately optimized neutral triplet counterpart at GFN2-xTB (singlet −147.432704123952 Eh, triplet −147.242083788069 Eh; [managed derivation](../outputs/execution_jobs/job_fd3cf610503147af95f6446630d756af/research/spin_state_comparison.json)). This supports using the singlet as the lower conditional active-pair model. It is **not** a measured spin population, minimum-energy crossing point, or crossing rate. The precatalyst singlet was an input boundary, not a constraint imposed on every downstream species.

All component energies and classifications are in [derived_electronic_energies.json](../outputs/execution_jobs/job_9b583c8856584c59829b02fb39545e11/research/derived_electronic_energies.json).

## 2. Conditional turnover comparison

A numerical turnover-controlling step cannot be selected reliably. The candidates and their present status are:

| Candidate | What is established | What is missing |
|---|---|---|
| N-oxide-assisted CO loss | Downhill xTB end-state electronic energy (−79.527 kcal mol−1) | No activation-assisted saddle; additive byproducts and free energies not profiled |
| H2 binding/cleavage and return of active pair | Neutral-singlet Fe–H/OH pair is an accessible optimized model | No converged intact-H2 path or validated activation saddle; no regeneration rate |
| Substrate hydrogen transfer | One original face-B late-transfer saddle has appropriate frequency and IRC checks | No intact-pair A/B pair of productive saddles and no overall free-energy height |
| Alcohol release | Product-side complexes can be constructed; face A gives an alcohol complex | No validated dissociation saddle or concentration-dependent release free energy |

The original face-B late saddle has electronic energy −187.813316259330 Eh. Subtracting the separately optimized original precomplex energy (−187.705608061125 Eh) gives **−67.588 kcal mol−1**. This signed **local electronic energy height** is downhill for that particular precomplex; it is not a positive activation barrier and not an overall height from dicarbonyl + H2 + substrate. The precomplex and saddle also embody different proton/hydride organization.

Nonconverged hydride-transfer NEBs gave discrete highest-image estimates of 77.315 kcal mol−1 (face A) and 196.513 kcal mol−1 (opposite face), both after 118 iterations without climbing-image activation. They are retained in [neb_final_path_summary.json](../outputs/execution_jobs/job_d2f0b6c78ac04304a78eb430163be789/research/neb_final_path_summary.json), but **are not barriers and were not subtracted to obtain selectivity**. The separate rebuilt intact-H2 NEB `job_294f8dd0fe834f26ab399c95e3d43ab4` also stopped at iteration 118 with climbing off; its last logged image energies (−146.97736722 to −147.43270421 Eh) show a highest intermediate image 54.392 kcal mol−1 above its reactant image ([managed H2 NEB audit](../outputs/execution_jobs/job_f13619c9455044dfa7e734dc605a0f7b/research/rebuilt_h2_neb_audit.json)). This too is a nonconverged diagnostic, not an H2-activation barrier. Thus the defensible conditional conclusion is: **H2 activation/productive return remains an unresolved potential bottleneck; CO loss, transfer, and release cannot be ranked quantitatively against it.** No TOF or experimental-rate prediction is inferred.

## 3. Product structures and CIP assignments

The alcohol constitution is `OC(c1ccccc1)[Si](C)(C)C`. At its stereogenic carbon, CIP priority is **OH > SiMe3 > Ph > H**. Explicit all-atom structures were generated and independently labeled with RDKit `rdCIPLabeler`:

- **R alcohol:** [XYZ](../outputs/execution_jobs/job_f73d0bc7f50e45028d395273e7212f59/research/product_stereoisomers/alcohol_R.xyz), [SDF](../outputs/execution_jobs/job_f73d0bc7f50e45028d395273e7212f59/research/product_stereoisomers/alcohol_R.sdf); verified CIP R, determinant +9.746590951624205 Å3.
- **S alcohol:** [XYZ](../outputs/execution_jobs/job_f73d0bc7f50e45028d395273e7212f59/research/product_stereoisomers/alcohol_S.xyz), [SDF](../outputs/execution_jobs/job_f73d0bc7f50e45028d395273e7212f59/research/product_stereoisomers/alcohol_S.sdf); verified CIP S, determinant −9.811452902430963 Å3.

Both are C10H16OSi. The validation record is [product_cip_validation.json](../outputs/execution_jobs/job_f73d0bc7f50e45028d395273e7212f59/research/product_cip_validation.json).

### What the pathway structures actually establish

**Original face-B, R-forming late segment.** The converged 107-atom OptTS ([input.xyz](../outputs/execution_jobs/job_9160aca3c65f4a02a483170fbec5a061/input.xyz), [deck](../outputs/execution_jobs/job_9160aca3c65f4a02a483170fbec5a061/input.inp)) has exactly one significant imaginary frequency, **−829.05 cm−1**; the next listed modes are +13.87, +18.11, and +27.29 cm−1 ([native frequency output](../outputs/execution_jobs/job_9c058a44e5d5476c88ce2be456a9c6da/stdout.log), [frequency audit](../outputs/execution_jobs/job_516ebf0cf2bd40deaefaec8312f45f54/research/originalB_late_frequency_audit.json)). H79 dominates the imaginary displacement (norm 0.97114; C82 norm 0.14653). Both IRC directions converged ([trajectory](../outputs/execution_jobs/job_68ccbf56ff1941cb85e078ab65faa073/input_IRC_Full_trj.xyz), [connectivity audit](../outputs/execution_jobs/job_a9551552f3584e9ba5075579082faf31/research/originalB_irc_connectivity.json)). The backward alcohol-like endpoint has C82–H79 = 1.1205 Å and O81–H80 = 0.9675 Å and is independently **R** ([CIP record](../outputs/execution_jobs/job_c9f2b13a513b4822874eb02fb334b4e9/research/originalB_backward_cip.json)). The forward endpoint still has C82–H79 = 1.7993 Å; unconstrained relaxation increased it to 3.4588 Å. That dissociative endpoint is not a completed alcohol minimum ([forward relaxation CIP/metrics](../outputs/execution_jobs/job_181c6ec311c245d3bdee38bb45c71632/research/originalB_product_cip.json)). This validates an R-forming **late hydride-transfer segment**, not the complete catalytic path or R selectivity.

**Active-pair face A, S-forming product side.** Relaxation from the hydride-first face-A candidate gave a geometry-converged product-side structure at −181.79744487662 Eh ([native structure](../outputs/execution_jobs/job_20c875f3798f4cb1b80b62552fa7aed5/input.xyz), [log](../outputs/execution_jobs/job_20c875f3798f4cb1b80b62552fa7aed5/stdout.log)). Its C80–H77 = 1.09895 Å, O79–H78 = 0.96368 Å, and C80–O79 = 1.44554 Å; the alcohol fragment is independently **S** ([S fragment XYZ](../outputs/execution_jobs/job_796e2d691a8e4cdeb55780633490676f/research/faceA_product_cip/faceA_alcohol_fragment.xyz), [CIP record](../outputs/execution_jobs/job_796e2d691a8e4cdeb55780633490676f/research/faceA_product_cip.json)). No frequency calculation established a vibrational minimum for this large complex. This establishes a geometry-converged S alcohol product-side organization, **not an S-forming TS or kinetic preference**.

Consequently, no R/S energy difference, ΔΔG‡, or predicted er is reported. A single-conformer energy difference would not equal experimental er in any event; here even a valid like-for-like single-conformer selectivity gap is unavailable.

## 4. Catalyst organization and enantiomeric discrimination

The two S,S pyrrolidine centers and their N-sulfonyl-4-phenylphenyl arms create a chiral pocket around Fe and the cyclopentadienone oxygen. In the bifunctional model, selectivity would arise from **which acylsilane face fits that pocket while simultaneously maintaining Fe–H···C and ligand O–H···O contacts**. Reversing the face exchanges the spatial placement of Ph and SiMe3 relative to the aryl-sulfonyl walls. The original 107-atom precomplexes differ by only **2.550 kcal mol−1** (A−B electronic energy, both neutral singlets, loose gas-phase GFN2-xTB; [managed comparison](../outputs/execution_jobs/job_1acac464081e43a680398116c0fbc127/research/original_precomplex_comparison.json)). This single-conformer precomplex difference is **not** ΔΔG‡ and cannot predict the experimental er. The different A/B endpoint organizations are therefore chemically meaningful indicators of face selection, but they do not quantify it.

The apparent saddle searches illustrate why structural optimization alone is insufficient. A converged active-pair OptTS had a −456.43 cm−1 mode involving both transfer hydrogens ([frequency and rejection audit](../outputs/execution_jobs/job_664f70b3936542d4905e1c10a2ae9eb5/research/rejected_active_pair_ts_frequency.json)), but its extended IRC endpoints retained long C–H distances (1.9311 and 1.8964 Å; [IRC audit](../outputs/execution_jobs/job_215b7f3f27a6455fbce81b588adbb29b/research/rejected_active_pair_irc_metrics.json)); subsequent endpoint relaxation likewise did not establish the intended reactant/product pair, so it was rejected as productive hydrogen transfer. A pysisyphus-B candidate had only a 13.1904 cm−1 imaginary soft mode ([soft-mode summary](../research/pysis_B_soft_mode_summary.json)); both ±0.30 Å displacements relaxed to minima with C80–H77 still about 1.92 Å ([relaxed-mode audit](../outputs/execution_jobs/job_2dafb41990014deb8921fa85accd7512/research/pysis_B_mode_relaxed.json)). Pysisyphus-A remained nonconverged and approached hydride dissociation after substrate protonation. Thus optimizer convergence, by itself, did not establish enantiocontrol.

## 5. DFT refinement and stationary-point limitations

The dicarbonyl DFT geometry converged at −4341.201099027086 Eh, but its subsequent native ORCA frequency calculation showed **eleven imaginary vibrational modes after the six zero modes**: −269.92, −187.65, −183.83, −109.93, −93.75, −92.01, −70.22, −53.45, −34.42, −27.01, and −22.80 cm−1; the next mode was +4.01 cm−1. The native single-point energy in that Hessian job was −4341.201061024397 Eh. See the [native ORCA Hessian output](../outputs/execution_jobs/job_ded23f90101e4daab93158a9a0cd6f99/outputs/calculate_hessian/orca/50e5e78bdbbf/job.out) and [managed frequency audit](../outputs/execution_jobs/job_f7f808f372954adc91dae41d1d894916/research/dicarbonyl_frequency_audit.json). Therefore the DFT dicarbonyl is **not a validated minimum** and cannot support a minimum-based thermochemical cycle. A derived-vibrational-mode artifact gave a related but not numerically identical first value (292.7356 versus native −269.92 cm−1 in magnitude); the native ORCA block is used here.

Tricarbonyl and trans/lateral hydride DFT restarts remained nonconverged after long trajectories, with continuing energy changes. Their last snapshots are not stationary thermochemistry. The DFT work therefore does not repair the xTB selectivity or turnover gaps.

## 6. Failed and nonconverged work retained

All attempted inputs and logs remain at their original paths. Principal negative outcomes:

- **ScanTS:** A and B jobs `job_a193f1cc8c4c44648b2433a4940ea7bf` and `job_015c6cd1c3374c58bfa0e0696e7e5462` failed on scan syntax. Corrected decks then failed with `GSTEP: could not impose initial constraints` in `job_74de23422dd44a7184695653e0154a1c`, `job_bc7051f3219f456c898b31b0273d4dfc`, `job_820506d512b9432d9f62eea66e20d49c`, `job_44b6e0e44eeb49338991836a8005b20f`, `job_9929d47ce95140feb33365885e5dbe13`, and `job_7c2de43360f14233995cd0d45eb90258`. Example [input](../outputs/execution_jobs/job_9929d47ce95140feb33365885e5dbe13/input.inp) and [log](../outputs/execution_jobs/job_9929d47ce95140feb33365885e5dbe13/stdout.log). Cartesian constraints in `job_8828a19a53914108a72769ba204847a3` and `job_2da0023f1c56492f93c8822e9527de87` were rejected for COPT/L-OPT. No ScanTS energies are used.
- **Sella/TBLite:** `job_0f62d7b222c94f8ea043728d433e3869` and `job_6d5c6999ddc24425b8ae3814181f4f70` exceeded 8000 MB after 7548.85 and 14456.84 s; peak process-group RSS was about 35.1 and 21.4 GiB. Their [requests](../outputs/execution_jobs/job_0f62d7b222c94f8ea043728d433e3869/request.json) and [logs](../outputs/execution_jobs/job_0f62d7b222c94f8ea043728d433e3869/stderr.log) are retained. No Sella TS was obtained.
- **Pysisyphus:** A `job_42dbb06dd9654135a1052c2ed4ae3c45` and restart `job_a208d3272e5c466ea7ed2c548adeb229` were nonconverged; B `job_272938dea3df4b1dbc19557404b70901` converged geometrically but failed chemical TS checks. Native [B candidate](../outputs/execution_jobs/job_272938dea3df4b1dbc19557404b70901/outputs/locate_transition_state/pysisyphus/02030b4eff8c/ts_opt.xyz) and [log](../outputs/execution_jobs/job_272938dea3df4b1dbc19557404b70901/outputs/locate_transition_state/pysisyphus/02030b4eff8c/pysisyphus.log) are retained.
- **NEB:** face A `job_5b0b5839edf5431dbcd309a24d5f8335`, opposite face `job_48aeb96e7a454114b0ea20a31b7a7ff7`, and H2 `job_294f8dd0fe834f26ab399c95e3d43ab4` hit iteration limits. Inputs, trajectories, and logs remain under each job directory; image estimates are not barriers.
- **DFT Hessian resources:** `job_4fcb6658ad8f4befa3b239372f18d5c0` failed at 16 GB; retry `job_ded23f90101e4daab93158a9a0cd6f99` succeeded with 4 cores/64 GB.
- **Large DFT restarts:** nonconverged final jobs include `job_4b83670f3b3846a0970e1cec24db25b1`, `job_26d5f64877ed4698ab41339bea6d41be`, and `job_9d29fbd2f5364ece864e111f01e48ed1`. Their requests, trajectories, and logs are preserved.
- **Metadata correction:** the original transfer builder [manifest](../outputs/execution_jobs/job_13604fd7deb24658ba451261dfd20f5b/research/transfer_manifest.json) incorrectly inherited `charge: -1`. The actual original transfer calculations were executed as neutral singlets, as their native ORCA `* xyzfile 0 1 ...` decks and managed electronic-state records show. No anionic energies were used. The active-pair manifest correctly records charge 0, multiplicity 1.

## 7. Actual resource use

A managed ledger aggregates **20 selected resource-intensive or decisive jobs**, not every job in the run: [JSON summary](../outputs/execution_jobs/job_1f7c574e50f04b6f8f9ac65dda023f1f/research/resource_summary.json), [CSV ledger](../outputs/execution_jobs/job_1f7c574e50f04b6f8f9ac65dda023f1f/research/resource_ledger.csv). Wall times of concurrent jobs must not be added to obtain elapsed research time.

| Category | Jobs | Sum of job durations (s) | Recorded user+system CPU (s) | Maximum peak process-group RSS |
|---|---:|---:|---:|---:|
| Large DFT round 1 | 4 | 248,785.855 | 1,879,974.514 | 12,065.27 MB |
| Large DFT round 2 | 4 | 235,560.297 | 1,787,349.082 | 12,445.57 MB |
| Large DFT round 3 | 3 | 197,658.355 | 1,514,795.078 | 12,277.53 MB |
| Sella TS attempts | 2 | 22,005.689 | 65,352.460 | 35,941.69 MB |
| DFT Hessian attempts | 2 | 11,139.327 | 44,768.032 | 66,691.57 MB |
| Late-transfer OptTS/frequency/IRC | 3 | 385.208 | 1,272.181 | 1,935.99 MB |
| Active-pair reference | 1 | 232.481 | 462.799 | 397.51 MB |
| Original H2-adduct screening | 1 | 104.191 | 205.830 | 397.41 MB |

The new H2 and CO normal xTB optimizations each used 2 cores/2000 MB and ran 9.4075 and 9.5026 s. Final managed reporting analyses used 1 core and 1000–2000 MB each: electronic-energy derivation 0.9954 s, DFT reaction-energy derivation 1.0729 s, resource-ledger analysis 0.8194 s, spin-state comparison 0.9947 s, native-frequency audits 0.9991 and 0.9008 s, and H2 NEB audit 1.0016 s. Exact per-job resource provenance is retained in each `status.json`.

## 8. Submission integrity checks

Managed audits verified that every investigation/evidence cross-reference resolves, all required scientific caveats are present, and every report or research-document artifact reference is listed in `reproducibility.artifact_index`: [coverage audit](../outputs/execution_jobs/job_5a702913efea42dea93c34ad7bd9d268/research/submission_coverage_audit.json). A separate path audit confirmed that all indexed paths exist and contain no unsafe `..` components: [existence audit](../outputs/execution_jobs/job_63b892d2c1774d2ab60887ed6759aee1/research/submission_artifact_existence_audit.json). Original native paths visible on the host but not mounted into the isolated analysis sandbox were checked through an explicit host-observation ledger; the audit records one retained zero-byte Sella `stderr.log`, which is not treated as substantive evidence. These are format and provenance checks, not scientific validation.

## Final answers

- **Hydrogenation/return:** conditional outer-sphere bifunctional Fe–H/O–H chemistry after N-oxide-assisted CO loss; alcohol release plus H2 activation is the proposed productive return, but the full cycle is not validated.
- **Turnover:** H2 activation/regeneration is an unresolved potential bottleneck. No defensible numerical ranking against CO loss, transfer, or product release is possible from the available stationary points.
- **Absolute configuration:** **unassigned**. R is linked to a checked late-transfer segment; S is linked to a geometry-converged active-pair product-side structure that was not frequency characterized as a vibrational minimum. Neither establishes kinetic preference, and the 86:14 experimental er has no sign.
- **Catalyst organization:** the S,S pocket and aryl-sulfonyl arms can distinguish substrate faces through simultaneous steric organization and Fe–H/O–H positioning, but the corresponding enantiomeric discrimination was not quantified.
