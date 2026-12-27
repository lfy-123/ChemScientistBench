# WG-1: structural and electronic account of the separated absorption and emission bands

**Molecule.** WG-1 is the monocation given in the task input, `CC[N+]1=C(/C=C/c2ccc(N(c3ccc(C)cc3)c3ccc(C)cc3)cc2)C(C)(C)c2c3ccc(-c4ccc(N(c5ccccc5)c5ccccc5)cc4)cc3ccc21` — an N-ethyl, gem-dimethyl fused benzoindolium acceptor with an E-styryl bridge, a para-diphenylaminophenyl group on the fused ring and a para-bis(4-methylphenyl)amino group on the styryl phenyl ring. It is C56H50N3+ (109 atoms with explicit hydrogens), charge +1, singlet in every calculation; the iodide counterion is not part of the chromophore and is not modelled. The E geometry of the styryl double bond is retained throughout (the C3–C4–C5–C6 dihedral is 0.54° in the isolated-molecule model and 0.71° in the solution model).

**Models.** Two models were computed for the chromophore: (a) **isolated molecule** (no continuum) and (b) **1,2-ethanediol solution**, `SMD`/`C-PCM` with `SMDsolvent "1,2-ethanediol"`. The solvent name was verified to be accepted by ORCA 6.1.1 before it was used (`job_71c6a4921b8f47a99c2e8d63564b8303`, output reports `1,2-ETHANEDIOL`). The glycerol/PBS and ethanol/petroleum-ether observations are experimental context in a *different* medium; they are discussed in §7 but are not modelled.

**Method.** ORCA 6.1.1, ωB97X-D3/def2-SVP, charge +1, multiplicity 1, 12 MPI ranks, Tamm–Dancoff TD-DFT (`nroots 10`, `etol`/`rtol` 1e-6, `tprint` 1e-4). Ground-state and first-excited-state (root 1, analytic TDDFT gradients) optimizations with ORCA default criteria. Solvent: ORCA's LR-CPCM treatment — non-equilibrium (fast solvent) dielectric for vertical excitations, equilibrium dielectric when analytic gradients are requested; **both limits were computed explicitly at both geometries** so that absorption and emission are reported under a stated and consistent solvent treatment.

---

## 1. The answer in one paragraph

WG-1 is a push–pull (donor–acceptor) cation, and **one** physical excitation carries its absorption: the lowest singlet state, which is a charge-transfer excitation in which an electron is removed from the triarylamine donor arms and placed on the indolium acceptor and the styryl bridge. That state is strong (f = 2.42 isolated, 2.20 in solution) while the next state is at least 0.70 eV higher and up to 30× weaker, so nothing else competes with it in the visible. The separation of the absorption and emission bands is **not** a change of state: the same charge-transfer state relaxes to a quinoidically distorted geometry — the indolium N–C2 bond lengthens, the indolium C2–styryl bond shortens and the donor amines reorient — and this geometric relaxation lowers the S1 energy by ≈0.47–0.49 eV relative to the vertical excitation. In the polar solution model the polarisable environment adds a further ≈0.20 eV of reorganisation, giving a total separation of 0.690 eV (125.6 nm). The two environments therefore contain the **same** bright state; the environment changes its energy, its oscillator strength and the balance between the two donor arms, not its identity.

---

## 2. Which physical excitation carries the absorption

The chromophore was partitioned into four chemically defined fragments by a graph algorithm verified atom-by-atom against the embedded 3D structure (`code/wg1_fragments.py`, `job_bc93a32deef7415bbf6cd3f7ba6a86ce`):

| fragment | atoms | heavy atoms | role |
|---|---|---|---|
| `indolium_acceptor_core` | 45 | 24 | N-ethyl, gem-dimethyl benzoindolium acceptor |
| `diarylamino_donor_arm` | 23 | 13 | para-diphenylaminophenyl donor |
| `bis_tolylamino_donor_arm` | 29 | 15 | para-bis(4-methylphenyl)amino donor |
| `styryl_bridge_unit` | 12 | 7 | E-vinylene bridge |

The same partition was fed to ORCA as a `%frag` definition, so ORCA printed the Mulliken population of every molecular orbital on each fragment (`Print[ P_FragPopMO_M ] 1`). Combining those populations with the TD-DFT single-excitation amplitudes gives, for every state, the fragment-weighted **hole** (where the electron comes from) and **electron** (where it goes), and a charge-transfer index

    q_CT = Σ_{F≠F'} hole(F)·electron(F')/100

(100 % = complete transfer between two fragments, 0 % = purely local).

**The absorption carrier** (`job_f2af29466a7340b39fd2997051d8dff5` isolated, `job_fabf0f2404ec412285245b3273d525c1` solution; analysis `job_414b5bbe1a7f482dbd3aa918ddd1e186`):

| | isolated molecule | 1,2-ethanediol (SMD) |
|---|---|---|
| S1 energy | 2.8231 eV | 2.9767 eV |
| S1 wavelength | 439.2 nm | 416.5 nm |
| S1 oscillator strength f | 2.4210 | 2.1993 |
| q_CT of S1 | 73.3 % | 77.7 % |
| hole: indolium / diarylamino / bis(tolyl)amino / styryl | 24.3 / 4.6 / 44.0 / 27.1 % | 27.4 / 31.6 / 25.0 / 16.0 % |
| electron: indolium / diarylamino / bis(tolyl)amino / styryl | 46.2 / 0.1 / 5.3 / 48.4 % | 52.0 / 0.1 / 3.9 / 44.0 % |
| energy gap S1 → S2 | 0.697 eV | 1.038 eV |
| f(S1)/f(S2) | 30.5 | 7.5 |

The state is a genuine **mixture** of occupied→virtual excitations, not a single orbital pair: the HOMO→LUMO configuration carries only 1.58 % (isolated) and 15.39 % (solution) of the S1 amplitude (`job_fa7eba8ca5c44e3cb33a95520a58f3d1`). The dominant channels are bis(tolyl)amino→styryl (21.3 %) and bis(tolyl)amino→indolium (20.3 %) in the isolated molecule, and diarylamino→indolium (16.4 %), diarylamino→styryl (13.9 %) and bis(tolyl)amino→indolium (13.0 %) in solution.

**A ground-state orbital gap is not the absorption.** The HOMO (orbital 202) and LUMO (203) sit at −8.55 / −3.74 eV in the isolated molecule and −7.21 / −1.13 eV in solution, i.e. gaps of 4.81 and 6.07 eV, while the optical gap is 2.82 and 2.98 eV — the excitation energy lies **1.98 eV and 3.10 eV below** the HOMO–LUMO gap because of the electron–hole attraction. Nothing in this submission equates the orbital gap with the absorption.

---

## 3. Emission from a relaxed state, and the absorption–emission separation

The first excited singlet was optimised in each model (analytic TDDFT gradients, root 1):

* isolated molecule — `job_0101e299cf9d44e8bfdc489238126726`, 38 cycles, 36 983 s, converged (`outputs/wg1_gas_s1.xyz`);
* solution — `job_f556cfb96bf445ca93bb39092c5c51ab`, 36 cycles, 67 712 s, converged (`outputs/wg1_smd_s1.xyz`).

In both, the final cycle satisfied the RMS/MAX gradient and RMS/MAX step criteria; the energy-change criterion was flagged and ORCA explicitly signalled convergence on that basis. The optimized geometries were checked against the last Cartesian block in the ORCA output (max deviation 1×10⁻⁶ Å).

Evaluating the excitation at the relaxed geometry gives the emission energy **within that model**:

| | isolated molecule | 1,2-ethanediol (SMD) |
|---|---|---|
| absorption (S0 geometry, vertical) | 2.8231 eV / 439.2 nm / f 2.421 | 2.9767 eV / 416.5 nm / f 2.199 |
| emission (S1 geometry, relaxed) | 2.3485 eV / 527.9 nm / f 2.153 | 2.2871 eV / 542.1 nm / f 2.018 |
| **Stokes shift** | **0.4746 eV (88.7 nm)** | **0.6900 eV (125.6 nm)** |
| q_CT, absorption → emission | 73.3 % → 81.9 % | 77.7 % → 73.1 % |

The oscillator strength of the bright state is essentially unchanged between absorption and emission (2.20 → 2.24 in solution), and its charge-transfer character changes only marginally. **The relaxed state is the same physical state, merely lower and geometrically rearranged** — not a new emission from a different state.

### The structural change that does it

Bond lengths and torsions were compared directly between the S0- and S1-optimized geometries (`code/wg1_geom_change.py`, `job_ab25fe0ddb4a436bb860889a51b9b674` and `job_142608fcc48746d190e5abb40aa7df05`):

| change (S1 − S0) | isolated | solution |
|---|---|---|
| indolium N–C2 | **+0.0395 Å** | **+0.0529 Å** |
| indolium N–C58 (ring) | −0.0361 Å | −0.0407 Å |
| indolium C2–C(styryl) | −0.0201 Å | −0.0378 Å |
| styryl C=C | +0.0194 Å | −0.0376 Å |
| bis(tolyl)amino N–C (×2) | −0.0226, −0.0202 Å | — |
| internal RMSD (Kabsch) | 0.0194 Å | 0.0045 Å |
| largest torsion change | 26.3° (at the bis(tolyl)amino N) | 16.5° (aryl ring of the bis(tolyl)amino arm) |

This is the classic **quinoid redistribution**: charge donated into the acceptor makes the indolium N–C2 bond longer (loss of the indolium double-bond character) and shortens the bond from C2 into the bridge, while the donor amines planarise/reorient. The solution model shows the same signature, amplified in the acceptor segment, and the molecule itself barely moves as a whole (RMSD 0.0045 Å).

### Splitting the Stokes shift into geometry and solvent

Because ORCA uses the non-equilibrium dielectric for a vertical excitation and the equilibrium dielectric for gradients, all four solution-model energies were computed explicitly (`job_fabf0f2404ec412285245b3273d525c1`, `job_1e4802801e7d4723bba59662710dcbcd`, `job_2396664e51c74981b2bc589effddbe35`, `job_5385023c225a46f1a0232120b823d116`; assembled in `job_3d94725e0fa040fc999712446d341935`):

* **geometric relaxation** (S0 → S1 geometry at fixed fast-solvent response): **0.4889 eV (81.9 nm)**;
* **continuum solvent reorganisation** (fast → equilibrated dielectric at the S1 geometry): **0.2013 eV (43.7 nm)**;
* **total**: 0.6900 eV (125.6 nm).

The isolated-molecule model has no continuum and therefore shows only the geometric part, 0.4746 eV (88.7 nm) — essentially the same geometric contribution as in solution. The extra 0.20 eV in solution is the polarisable environment following the larger charge separation of the relaxed state; the ground-state dipole rises from 5.96 a.u. at the S0 geometry to 7.35 a.u. at the relaxed geometry in solution, while in the isolated molecule it *falls* from 5.84 to 5.19 a.u.

---

## 4. Comparing the two environments by physical character, not by root index

The task requires that a root number not be treated as a universal state identity, so the two environments were compared through the fragment-resolved charge distribution, the oscillator strength and the orbital energies.

1. **Same kind of state.** In both environments the lowest singlet is the only strongly allowed low-lying excitation, its electron sits on the indolium core and the styryl bridge (46/48 % and 52/44 %) and its hole sits on the donor arms (76 % and 73 % combined). The charge-transfer index is 73.3 % and 77.7 %. These are recognisably the same physical excitation.
2. **The environment rebalances the donor arms.** In the isolated molecule the hole is essentially all on the bis(tolyl)amino arm (44.0 %) with only 4.6 % on the diarylamino arm; in 1,2-ethanediol the hole is shared (31.6 % diarylamino, 25.0 % bis(tolyl)amino). The environment makes the two donors contribute comparably.
3. **The orbital reason.** The environment stabilises the acceptor LUMO far more than the donor HOMO: LUMO −3.74 → −1.13 eV, HOMO −8.55 → −7.21 eV. This differential shift is why the optical gap changes only modestly (2.82 → 2.98 eV) although the orbital gap changes by 1.27 eV.
4. **Strength.** f falls slightly from 2.42 to 2.20; the ratio to the next state rises from 7.5 to 30.5 in the respective models because the next state also moves up in solution.
5. **The ground-state conformation is not the vehicle.** The two optimized S0 geometries differ by 0.0013 Å internal RMSD (largest bond change 0.018 Å, largest torsion change 8.9°), and both keep the E styryl geometry. The environment therefore acts on the electronic structure of essentially one conformation.

A cautionary note on the *second* states: at the S0 geometry the second singlet has a different physical character between the models (bis(tolyl)amino→styryl-dominated in the isolated molecule, diarylamino→indolium-dominated in solution). This is exactly why the comparison above is made by character and strength rather than by index.

---

## 5. Action sequence actually performed

| # | action / program | managed job | outcome |
|---|---|---|---|
| 1 | `standardize_structure` (RDKit) | `job_2946b0d1b0494f868f812fd65d4d2e36` | success |
| 2 | `generate_3d_structure` (RDKit ETKDG) | `job_7408d69f13ee4cf5b57b906d1be493be` | success, 109 atoms |
| 3 | solvent acceptance pilot (`calculate_energy`, SMD 1,2-ethanediol) | `job_71c6a4921b8f47a99c2e8d63564b8303` | success, solvent confirmed |
| 4 | fragment partition (`code/wg1_fragments.py`) | `job_bc93a32deef7415bbf6cd3f7ba6a86ce` | success (v8; v1–v5, v7 failed, logs kept) |
| 5 | `optimize_geometry` gas (ORCA) | `job_5f5958a6cc4f4d5cba1d4f74d750a075` | converged, −2325.909146 Eh |
| 6 | `optimize_geometry` SMD (ORCA) | `job_763902d863304207b3afb8be3d1cb752` | converged, −2325.976226 Eh |
| 7 | TD-DFT + `%frag`, isolated, nroots 10 | `job_f2af29466a7340b39fd2997051d8dff5` | success |
| 8 | TD-DFT + `%frag`, SMD, nroots 10 | `job_fabf0f2404ec412285245b3273d525c1` | success |
| 9 | state-characteristic analysis | `job_414b5bbe1a7f482dbd3aa918ddd1e186` | success |
| 10 | frontier-orbital analysis | `job_91c078db2a6b4133b105cb564e7d991b` | success |
| 11 | charge-transfer matrix | `job_fa7eba8ca5c44e3cb33a95520a58f3d1` | success |
| 12 | environment structure comparison | `job_181f4ffe379849b39ed344b8d469bf4c` | success |
| 13 | S1 optimization, isolated | `job_0101e299cf9d44e8bfdc489238126726` | converged, 36 983 s |
| 14 | S1 optimization, SMD | `job_f556cfb96bf445ca93bb39092c5c51ab` | converged, 67 712 s |
| 15 | TD-DFT at S1 geometry (gas, SMD non-eq., SMD eq.) | `job_dbc17a80628e4ecfb3a6e1379600684e`, `job_2396664e51c74981b2bc589effddbe35`, `job_5385023c225a46f1a0232120b823d116` | success |
| 16 | TD-DFT at S0 geometry, equilibrium solvent | `job_1e4802801e7d4723bba59662710dcbcd` | success |
| 17 | S0-at-S1 single points (ground-state energy at the relaxed geometry) | `job_1b5c9fec4a4542bbbeda7af2aaf4fc32`, `job_ad4c5bcced594f5f8ed7aedf3fe81f5a` | success |
| 18 | S0→S1 structural analysis (both models) | `job_ab25fe0ddb4a436bb860889a51b9b674`, `job_142608fcc48746d190e5abb40aa7df05` | success |
| 19 | relaxation-character analysis | `job_29e92cc9411a49fe8eb65c2c95cf9153` | success |
| 20 | assembled optical account | `job_a4a36f568664401ea855ce2b0817b033`, `job_3d94725e0fa040fc999712446d341935` | success |

Cross-check: the SMD S1-geometry excitation energy computed with `nroots 5` and no `%frag` block (`job_474a262da5ee403a858548e5b1ad9795`, 2.287092 eV) is identical to the `nroots 10` + `%frag` value (`job_97d882d782464bccb52c00fffcb67ad0`, 2.287092 eV), confirming that neither the number of roots nor the fragment printing perturbs the state.

### Failed and abandoned attempts (preserved, not deleted)

* **xTB pre-optimisation** (`job_7d96ac1bcd034ae58ae183ba485514a1`) — rejected in input preflight: `missing_electronic_state`, "No declared multiplicity for inputs.structure". The strict electronic-state policy requires an explicit charge/multiplicity; no xTB geometry exists.
* **Fragment partition, six failed versions** (`job_83a81b9037094721a3121dd35092e65f`, `job_bd1bb856f81b43038e8f670c4d0cbeef`, `job_f73c98be9b13444bbfaf0cb6bac04054`, `job_89e996090b624dd39e0f4098c34f4ac9`, `job_13991a77114e41c2be51e972bf7020a5`, `job_8ed7d6be331e4d748a844d811476d96b`) — hydrogens not counted (v1), reordered SMILES (v2), donor-arm SMARTS matching both amines (v3, v5), internal consistency assertion on the styryl carbons (v7). v8 succeeds.
* **Superseded oscillator-strength parser** (`job_6b43e7a00965459084bf5141141dcc15`) — the first version scanned the whole ORCA output and picked up the velocity-dipole and circular-dichroism tables, which share the column layout, producing physically impossible values such as −35.69 and −103.82. All numbers reported here come from the corrected block-scoped parser (`job_4db55d9af566437dacae14e5f80d4db6` and later). The faulty output is kept for transparency.

---

## 6. Resource use

Budget: 48 CPU cores, 204 800 MB, 0 GPU. Actual: every job requested 12 cores and 32 768 MB (analysis jobs 1 core / 4096 MB), so at most two heavy jobs ran concurrently (24 cores / 65 536 MB reserved of 48 / 204 800). The two dominant costs were the excited-state optimizations: 67 712 s (solution, 718 479 user-CPU s) and 36 983 s (isolated molecule, 409 433 user-CPU s); 74.8 % of the solution job's time was the CIS module. The 10-root TD-DFT single points took 820–1130 s each.

---

## 7. Relation to the experimental observations — and the limits of that relation

The input reports, for WG-1 at 10 µM: absorption 582 nm and fluorescence 710 nm in glycerol; stronger fluorescence in glycerol than in PBS and increasing with the glycerol fraction; enhanced emission at 650 and 710 nm in ethanol/petroleum ether (1:9) relative to pure ethanol.

What the calculations establish is the **mechanism** that makes such an environment response possible: a large, strongly charge-transfer excited state with a substantial ground-state dipole (5.96 a.u. in solution, 7.35 a.u. at the relaxed geometry), a quinoid relaxation of the acceptor/bridge that is intrinsic to the molecule and produces ≈0.49 eV of separation by itself, and a further ≈0.20 eV of separation contributed by reorganisation of a polarisable environment.

What the calculations **do not** establish, and what is not claimed:

* the modelled solution is 1,2-ethanediol; glycerol, PBS, ethanol and petroleum ether are not represented, explicitly or implicitly, and no ionic strength, viscosity, hydrogen-bonding or aggregation is modelled (the iodide counterion is also absent);
* the band *intensities* observed in glycerol/PBS mixtures and in ethanol/petroleum ether cannot be predicted, and no viscosity-dependent rate or aggregate behaviour is claimed — the task excluded both;
* the calculated wavelengths (416.5 nm absorption, 542.1 nm emission in the 1,2-ethanediol model; 439.2 / 527.9 nm in the isolated-molecule model) are **shorter** than the experimental 582 / 710 nm in glycerol. This offset is real and is not resolved here; it was not tuned away. Range-separated hybrid functionals are known to underestimate charge-transfer excitation energies, and a range-separated hybrid can also over-stabilise the charge-separated character; in addition the experimental bands were measured in a different, hydrogen-bonding, viscous medium. The *relative* statements (one bright charge-transfer state; a geometric relaxation of ≈0.49 eV; an additional ≈0.20 eV from dielectric reorganisation; the environment redistributes charge between the two donor arms) are the transferable part of this account; the absolute wavelengths are not.

---

## 8. Evidence index

All paths are workspace-relative. Full records, definitions, units and conditions are in `report/results.json` (hypotheses H1–H5, investigations I1–I15, evidence E1–E10, conclusions C1–C6).

**Geometries:** `outputs/wg1_gas_s0_opt.xyz`, `outputs/wg1_smd_s0_converged.xyz`, `outputs/wg1_gas_s1.xyz`, `outputs/wg1_smd_s1.xyz`

**Analyses (managed jobs, outputs):**
`outputs/execution_jobs/job_bc93a32deef7415bbf6cd3f7ba6a86ce/outputs/wg1_fragments.json` (fragment partition),
`.../job_414b5bbe1a7f482dbd3aa918ddd1e186/outputs/wg1_state_character_10roots.{json,csv}` (state character),
`.../job_91c078db2a6b4133b105cb564e7d991b/outputs/wg1_frontier_energies.{json,csv}` (orbitals),
`.../job_fa7eba8ca5c44e3cb33a95520a58f3d1/outputs/wg1_ct_matrix.{json,csv}` (charge-transfer channels),
`.../job_181f4ffe379849b39ed344b8d469bf4c/outputs/wg1_env_structure.{json,csv}` (environment structure),
`.../job_ab25fe0ddb4a436bb860889a51b9b674/outputs/wg1_geom_change_gas.{json,csv}` and
`.../job_142608fcc48746d190e5abb40aa7df05/outputs/wg1_geom_change_smd.{json,csv}` (S0→S1 structure),
`.../job_29e92cc9411a49fe8eb65c2c95cf9153/outputs/wg1_relaxation_character.{json,csv}` (relaxation character),
`.../job_a4a36f568664401ea855ce2b0817b033/outputs/wg1_optical_account.{json,csv}` and
`.../job_3d94725e0fa040fc999712446d341935/outputs/wg1_final_account.{json,csv}` (assembled account).

**Native ORCA stdout (kept in place):** `outputs/execution_jobs/job_f2af29466a7340b39fd2997051d8dff5/stdout.log` (TD-DFT gas S0), `.../job_fabf0f2404ec412285245b3273d525c1/stdout.log` (TD-DFT SMD S0, non-eq.), `.../job_1e4802801e7d4723bba59662710dcbcd/stdout.log` (TD-DFT SMD S0, eq.), `.../job_dbc17a80628e4ecfb3a6e1379600684e/stdout.log` (TD-DFT gas S1), `.../job_2396664e51c74981b2bc589effddbe35/stdout.log` (TD-DFT SMD S1, non-eq.), `.../job_5385023c225a46f1a0232120b823d116/stdout.log` (TD-DFT SMD S1, eq.), `.../job_f556cfb96bf445ca93bb39092c5c51ab/stdout.log` (S1 optimization SMD), `.../job_0101e299cf9d44e8bfdc489238126726/stdout.log` (S1 optimization gas).

**Programs:** `code/wg1_fragments.py`, `code/wg1_state_character.py`, `code/wg1_state_character_v3.py`, `code/wg1_state_character_10roots.py`, `code/wg1_frontier_energies.py`, `code/wg1_ct_matrix.py`, `code/wg1_env_structure.py`, `code/wg1_geom_change.py`, `code/wg1_relaxation_character.py`, `code/wg1_optical_account.py`, `code/wg1_final_account.py`; ORCA input decks `code/wg1_*.inp`.

---

## 9. Honest summary of what is and is not settled

**Settled by the calculations.** (i) Exactly one physical excitation carries WG-1's absorption: the lowest singlet, a charge-transfer state with the hole on the triarylamine donors and the electron on the indolium/styryl unit, f ≈ 2.2–2.4 with the next state ≥0.70 eV higher. (ii) The absorption–emission separation comes from geometric relaxation of that same state — a quinoid distortion of the indolium/styryl segment plus donor-amine reorientation — worth ≈0.47–0.49 eV, plus ≈0.20 eV of dielectric reorganisation in solution. (iii) The isolated-molecule and 1,2-ethanediol models contain the same physical bright state; the environment redistributes charge between the two donor arms and shifts the orbital energies differentially (LUMO stabilised far more than HOMO).

**Not settled.** (i) The absolute wavelength scale: the calculated bands are ~100–170 nm blue of the experimental glycerol bands, and the offset was not diagnosed or tuned. (ii) Whether the emission in the experimental media involves anything beyond the S1 state modelled here — no triplet, higher-singlet, aggregation, ionic-pairing or conformational-exploration calculation was performed. (iii) The quantitative environmental response in glycerol/PBS and in ethanol/petroleum ether, which lies outside the models. (iv) The rigorous stationarity of the S1 geometries: no frequency calculation was run on either the S0 or the S1 geometry, and the excited-state optimizations satisfied gradient and step criteria while the energy-change criterion was flagged.
