# Local N–N bond formation in [RuC22H16N5O4](+) with NH3 — computational evidence

**Paper:** paper_e2d9397dff2a3f0f · **Model:** Ru–bda–Py nitrogen inventory (+1), neutral NH3 · **Level:** GFN2-xTB (xTB 6.7.1), gas-phase cluster · **Date:** 2026-12-01

## 1. Direct answer

Within the investigated domain (intact RuC22H16N5O4⁺, + NH3, MeCN conditions, 298.15 K), the best-supported local N–N-forming mechanism is **intramolecular coupling of a terminal Ru-bound nitride to a hemilabile pyridyl nitrogen of the bda ligand** (a ligand-centred diazenido). **Direct N–N bond formation with intact NH3 is not productive in this electronic domain**: compressing the nitride···NH3 N–N distance is reversible, any pre-transferred proton returns to NH3, and the saddle-region candidate on that route lies 16.8 kcal/mol (electronic) above the encounter minimum. The bda ligand is an **active participant**: one of its pyridyl arms dissociates from Ru (Ru–N 3.77 Å) and *its* nitrogen is the actual N–N bond partner of the nitride.

All quantitative values in this report are **GFN2-xTB electronic energies** — no Gibbs thermal corrections, no 1 M standard-state concentration corrections, and no validated first-order saddle points. They are screening-grade, finite-model results.

## 2. Starting structure and electronic description (Required result 1)

The H16 inventory (bda contributes 6 H; two intact pyridines contribute 10 H) leaves the fifth N hydrogen-free, so the leading chemically admissible description is a **bare nitrido** (formal Ru(VI), d²). Four coordination isomers × two spin states were built and optimized (records `rec_screen_xtb_singlet/triplet`):

| isomer | singlet E (Ha) | triplet E (Ha) | connectivity outcome |
|---|---|---|---|
| S1 (nitride axial +z) | −88.750648 | −88.769414 | relaxes to intramolecular N47–N17 diazenido (1.331 Å, WBO 1.32) |
| **S2 (pyridines axial)** | **−88.766774** | −88.849063 | **intact 7-coordinate terminal nitrido** |
| S3 (octahedral, bda-N,N) | −88.835662 | −88.795452 | intact nitrido (Ru–N 1.746 Å, WBO 2.14) |
| S4 (bda tetradentate) | −88.907678 | −88.880373 | opened; Ru–O 2.27 Å |

Quantitative access evidence in the intact S2 singlet minimum (`outputs/screening_analysis.json`):

- d(Ru–N47) = **1.763 Å**, Wiberg bond order **1.72**, Mulliken q(N47) = **−0.27** → genuine terminal Ru≡N/nitrido character, not a physisorbed N atom.
- 7-coordinate: bda N(18) 2.027 Å, two axial pyridines N(28,39) 2.133/2.134 Å, nitride 1.763 Å; carboxylate O atoms non-coordinated (nearest Ru–O 3.53 Å).
- Triplet lies 51.6 kcal/mol lower *electronically* in this model (result `res_triplet_gap`); the ground-spin assignment is explicitly unresolved at this level.

## 3. Candidate local mechanisms and selection (Required result 2)

Three chemically distinct local routes were probed from the nitrido state + NH3:

**(A) Direct nitride···NH3 coupling (N47–N48).** Relaxed approach from the encounter minimum is flat (+2.4 kcal/mol at 2.52 Å; record `rec_scan_nh3`, partial 4/11 points — cycle limit). Compression to 1.30 Å on the proton-shuttled surface costs **+6.88 kcal/mol**, but the shuttled proton **returns to NH3** (N48–H51 1.040 Å; N47–H51 1.871 Å at the endpoint) — no proton transfer persists. The rsprfo saddle-region candidate (cycles exceeded, max force 1.3×10⁻³ Ha/bohr) sits at **+16.84 kcal/mol** above the encounter minimum (result `res_nh3_ts_candidate`).

**(B) Proton-assisted coupling ("H2 route").** Same compression with an NH3 proton pre-placed on the nitride: +0.6/+3.0/+6.9 kcal/mol at 1.40/1.35/1.30 Å, proton again returning to NH3. Coupling without a separately deprotonated N fragment is uphill and reversible.

**(C) Intramolecular nitride–bda-pyridyl coupling (N47–N18).** From the intact 7-coordinate S2 singlet, a 9-point relaxed scan of d(N47–N18), 2.890 → 1.330 Å, passes an electronic saddle region of **+25.5 kcal/mol at 2.11 Å** and ends **−25.2 kcal/mol** below the start with a full N–N bond (artifact `art_ec2776f239f44d7f943882dba398e591`). When one pyridyl arm is free to dissociate (S1/encounter relaxations), the coupling is effectively barrierless on this surface.

**Selection logic** (decision `dec_routes`): the two route families give *qualitatively different outcomes* — (C) produces a stable 1.30–1.33 Å N–N bond with WBO 1.3–1.5, while (A)/(B) compressions are reversible with the proton returning to NH3 and WBO(N47–N48) = 0.0 in the encounter minimum. In the optimized NH3 encounter complex the intramolecular diazenido is **already formed** (N47–N17 = 1.301 Å, WBO 1.49) while NH3 remains an unbonded spectator at 3.07 Å. This is a supported choice among the finite candidates investigated; **no universal ranking of all conceivable routes and no Gibbs barrier is claimed**.

**Reference state and arithmetic** (result `res_reference_energies`): E(S2 singlet) + E(NH3) = −88.766773960043 + (−4.426243986929) = **−93.193017986929 Ha**; the encounter minimum lies 1.93 kcal/mol below it. All differences are simple hartree differences × 627.5094740631.

## 4. Ligand role (Required result 3)

Atom-resolved evidence from the optimized encounter complex (`outputs/ligand_role_analysis.json`, native outputs of job_104e8b66fe284d54beb4c725a913dc11):

| atom pair | distance (Å) | WBO | meaning |
|---|---|---|---|
| N47–N17 (nitride–bda pyridyl) | **1.301** | **1.49** | full intramolecular diazenido bond |
| Ru–N47 | 3.154 | 0.14 | nitride released from Ru |
| Ru–N17 | 3.771 | — | the *same* pyridyl N dissociated from Ru — it is the bond partner |
| Ru–N39 (equatorial pyridine) | 2.974 | 0.43 | equatorial pyridine lability opens the site |
| N47–N48 (nitride···NH3) | 3.069 | 0.00 | NH3 does not couple |
| nearest Ru–O(carboxylate) | 2.26 | 0.36 | carboxylates hemilabile, mostly detached |

**Integration:** the bda ligand creates and supplies the N–N bond partner — nitride release requires pyridine/pyridyl-arm lability that only a hemilabile polypyridyl–carboxylate framework provides. A connected route does **not** prove global kinetic preference; whole-cycle N2 yield/TOF claims need their own evidence and are out of scope.

## 5. Action sequence, software and key parameters

1. `code/build_structures.py` (managed analysis, runtime `core`, RDKit 2025.09.5 + numpy 2.4.6) → candidate geometries (`outputs/candidate_structures/`, job_0df37821d64b46fbbe1280c196b2126c).
2. `optimize_geometry` Action, backend `xtb`, GFN2-xTB, charge +1, 0 or 2 unpaired, level `normal`, 2 cores — 8 screening jobs (batches `batch_d869180b48014dee90531d27e2c91571`, `batch_47be2f5f4ad54974bf2753cea5071abb`), 2 encounter jobs (`batch_524ddc86f85443e3801463e75fddbb6b`, `batch_64b7133160e745648077b73a04c28391`), 1 NH3 reference (`batch_2d5dfa14e79f4ed986cccffb5deda9a3`).
3. `scan_reaction_coordinates` Action, backend `pysisyphus`, calculator xtb/gfn2, relaxed bond scans (jobs job_885fdaf814eb4cc7a6e33326c98ea28b, job_fd03295059f442179fa2766e89ab512f, job_90c11321f9754471a76daa34d9a58110).
4. `locate_transition_state` Action, backend `pysisyphus`, rsprfo, xtb model Hessian (jobs job_97126fd507ef4e6d8f160521046740a2, job_95b8364092c44168b7646af6759c8413).
5. Managed analysis programs: `code/analyze_screening.py`, `code/build_h2route.py`, `code/analyze_ligand_role.py`, `code/build_mechanism_summary.py` (runtime `core`).

Conditions: gas-phase cluster; charge +1 (complex) / 0 (NH3); singlet/triplet as declared per job; xTB optimization levels `normal`/`tight`; scans gau/gau_loose with xtb model Hessian. **No temperature, entropy, or solvation model entered the energies**; 298.15 K and MeCN belong to the task framing, and the 0.50 V vs Fc⁺/0 / pH-15.1 redox references were deliberately not mixed into the activation quantities.

## 6. Key intermediate results (all traceable)

| quantity | value | source artifact |
|---|---|---|
| Ru≡N in S2 singlet | 1.763 Å, WBO 1.72, q −0.27 | `outputs/screening_analysis.json` |
| triplet–singlet gap (S2) | −51.6 kcal/mol (electronic) | `outputs/mechanism_summary.json` |
| intramolecular scan saddle region | +25.5 kcal/mol at 2.11 Å | `art_ec2776f239f44d7f943882dba398e591.json` |
| intramolecular scan endpoint | −25.2 kcal/mol at 1.330 Å | same |
| encounter minimum diazenido | N–N 1.301 Å, WBO 1.49 | `outputs/ligand_role_analysis.json` |
| direct-route compression at 1.30 Å | +6.88 kcal/mol, proton returns to NH3 | `art_bfd712500d3948deb8438a65428790d6.json` |
| direct-route saddle-region candidate | +16.84 kcal/mol (non-converged) | job_95b8364092c44168b7646af6759c8413 `ts_final_geometry.xyz` |
| separated reference | −93.193017986929 Ha | `outputs/mechanism_summary.json` |

## 7. Failures, unresolved items and honest scope

- **Direct-route scan incomplete:** 4/11 points (optimizer cycle limit) — log at `outputs/execution_jobs/job_fd03295059f442179fa2766e89ab512f/outputs/scan_reaction_coordinates/pysisyphus/f761f92626e9/stdout.log`. The bond-forming region was instead characterized by the H2-route scan and the incomplete TS search.
- **No validated saddle:** both TS searches hit cycle limits (max forces 1.3–2.2 ×10⁻³ Ha/bohr); no Hessian/frequency or IRC verification was performed, so **no Gibbs activation energy is claimed anywhere**.
- **Spin assignment unresolved:** xTB puts the triplet 51.6 kcal/mol lower; this is not trusted for the physical ground state.
- **Infrastructure failures absorbed:** four analysis-program attempts failed on job-sandbox file visibility (repaired by declaring native outputs as managed inputs), one xTB SCF non-convergence on the first encounter start (repaired by rebuilding from the optimized S1 minimum), one RDKit API error (repaired). Full account in `failure_report` of `report/results.json`.
- **Not computed:** Gibbs corrections, bcs analogue, explicit deprotonation/oxidation steps for NH3-derived N, complete electrocatalytic cycle.

The experimental N2 yields (obs_01) are consistent with a nitrido/diazenido-type account in which NH3 must first lose H/e⁻ to enter the N-coupled pool, but that consistency is not an independent computational demonstration.

## 8. Artifact index

- Evidence tables: `outputs/screening_analysis.json`, `outputs/ligand_role_analysis.json`, `outputs/mechanism_summary.json`, `outputs/structures_meta.json`
- Structures: `outputs/candidate_structures/` (candidates, encounter start/opt, scan starts, TS guesses)
- Native raw outputs: `outputs/execution_jobs/job_*/outputs/optimize_geometry/xtb/*/`, `outputs/execution_jobs/job_*/outputs/{scan_reaction_coordinates,locate_transition_state}/pysisyphus/*/`, scan artifacts `outputs/execution_jobs/job_*/_tool_artifacts/objects/art_*.json`
- Analysis code: `code/build_structures.py`, `code/analyze_screening.py`, `code/build_h2route.py`, `code/analyze_ligand_role.py`, `code/build_mechanism_summary.py`
- Structured record: `report/results.json`
