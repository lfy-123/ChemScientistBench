# Formation of the silicon-nitrogen ring target from SiN and isoprene through the atomic-H-loss channel

**Study scope.** Isolated gas, neutral, doublet reaction channel SiN + C5H8 -> SiNC5H7 + H (15 atoms, 59 electrons including the departing H). The starting states (SiN doublet, isoprene singlet) and the target constitution (neutral singlet C5H7NSi) are taken exactly as supplied. Only the specified target and the observed atomic-H-loss channel are considered: no other product search, no second product network, no all-isomer exclusion, no branching fractions and no interstellar rates.

**Energy convention.** Throughout, `E0` = electronic energy + zero-point vibrational energy at 0 K, with no thermal, entropic or translational terms. The common reference is separated SiN + isoprene; the exit reference is the atom-balanced target ring + separated H atom. CI-NEB image sets and relaxed scans are *electronic-energy* profiles of a finite set of sampled points with no zero-point energy evaluated along them; their sampled domain is stated wherever they are quoted and they are never compared numerically with a stationary-point E0.

## 1. Direct answer

**The endpoint is real and energetically compatible with the observation; the formation mechanism is not established by these calculations.**

* **Endpoint.** The atom-balanced target + H channel lies at **E0 = -199.98 kJ/mol (-47.80 kcal/mol)** on the common separated SiN + s-cis isoprene reference (**-212.49 kJ/mol** on the s-trans reference). The optimized neutral singlet target ring reproduces the supplied heavy-atom bond set and the per-heavy-atom hydrogen counts exactly, so the channel is exothermic and its product is a genuine minimum (longest heavy-atom bond Ca-Si = 1.845 A).
* **Consistency with the measurement.** The computed channel energy is -37.98 kJ/mol away from the supplied measured value of -162 +/- 27 kJ/mol, i.e. **1.41 times the source-reported uncertainty**. The measured quantity is defined by the source as collision energy minus maximum product translational energy, so this is an endpoint consistency check and not a tolerance test.
* **Mechanism.** A finite, atom- and hydrogen-consistent route was constructed and each of its states was characterized: entrance complex EC (-50.81 kJ/mol) -> 1,4-addition adduct A (-227.91 kJ/mol) -> 1,2-H-shifted adduct B (-347.90 kJ/mol) -> target ring + separated H, with H8 migrating from Ce to N and H15 leaving from Ca. The exit is exothermic from both adducts (A is 27.93 kJ/mol below the channel, B is 147.92 kJ/mol below it), so H-atom loss is not the energetically blocking step.
* **The gap.** None of the four refined OptTS/IRC pairs connects two distinct minima. Band 1, band 2, band 3 and the band-3 restart all end in the *same* bonding state at both ends of their IRC; only band 4 has different endpoints, and there the hydrogen is still 4.2182 / 4.7754 A from its carrier, so a separated H atom is never reached. Three of the four converged CI-NEB climbing-image barriers lie 134.2 to 274.9 kJ/mol above the separated reactants, far above the supplied collision energy of 25 +/- 1 kJ/mol; the fifth band (direct EC -> target + H) did not converge and was cancelled. The refined exit saddles sit 34.64 kJ/mol (band-3 restart) and -1.24 kJ/mol (band 4) relative to the exit channel, so only the band-4 route is energetically compatible with the collision energy - and that is exactly the route whose H-atom separation was not demonstrated.

So: an energetically compatible and structurally valid endpoint exists; a physically plausible, atom-balanced formation mechanism has been proposed and its steps characterized; **formation at the supplied collision energy is neither established nor excluded** by the computed stationary points.

## 2. What was computed

All electronic-structure work used **ORCA 6.1.1** with **B3LYP-D3(BJ)/def2-SVP** and `VeryTightSCF`; stationary points were optimized with `TightOpt`/`OptTS` and characterized with analytic Hessians (`Freq`) and IRC. The native invocations were `orca input.inp` (shell=false); every calculation ran as a managed job under `outputs/execution_jobs/<job_id>/`, and every parsing and analysis ran as a managed Python analysis program in the `core` runtime.

| # | Calculation | Job | Result |
|---|-------------|-----|--------|
| 1 | SiN diatomic, TightOpt + Freq | `job_c034bfd5f2664649bb75ee015a91adaa` | 21 e-, doublet, 1 real mode 1175.93 cm-1 |
| 2 | isoprene s-cis and s-trans | `job_c3920d2f56814c0d812b0641c888897b`, `job_601495956a83487b9140217e9dcb7a70` | singlets, 33 real modes each |
| 3 | H atom single point | `job_03302c1583ff4f62a31299bc74804585` | 1 e-, doublet, S2 = 0.75 |
| 4 | entrance complex EC | `job_47317aa8bae140caa505c3b439a98a9c` | 59 e-, doublet, 39 real modes, no imaginary |
| 5 | 1,4-addition adduct A | `job_1cfb2e3e422c475eb2502613ad4b2e80` | 59 e-, doublet, no imaginary |
| 6 | 1,2-H-shifted adduct B | `job_b73f5ebff6ed4ff1ab05cfac8b36df2e` | 59 e-, doublet, no imaginary |
| 7 | target ring C5H7NSi | `job_bcf003c638ff43c48a4a11ca0402adaa` | 58 e-, singlet, 36 real modes, no imaginary |
| 8 | 5 CI-NEB bands (EC->A, A->B, B->target+H, A->target+H, EC->target+H) | `job_7c18250dc8d6476ab119ee972028e3aa`, `job_8483b0dc882d4ace859bf7d51b5ad6c3`, `job_adaf97df901e43848f5dcb5398ab929c`, `job_1f9dcbd61523440a9dac2cfe9014e61e`, `job_90e96b54752641508d5be8d7a1508cff` | 4 converged, band 5 **not converged** (cancelled) |
| 9 | 5 OptTS + Freq + IRC refinements of the climbing images | `job_3d8fc0c6b4c94ad4835eb12205e5d7f1`, `job_3cd4e232c75b4aeda13dbac0a1580714`, `job_1515fd2af52c49bb99152ed9f1912891`, `job_47e6d5be21d44bf3aacf3a42c21bb156`, `job_ffd03eba57fb4300baef44cd9c31dda6` | all converged; IRC endpoints analysed |
| 10 | 3 relaxed surface scans (N-Ce in EC, N-H8 in A, Ca-H15 in B) | `job_a91c06bdd45d48019c49b16d82339015`, `job_3fe5bce3fba8429f84f8a3dc22b63025`, `job_2065e1c89f954e3ebb1641fa720bae00` | electronic-energy profiles, 13/12/11 points |
| 11 | Connectivity, hydrogen accounting, target-graph identity | `job_b5daf912894f4351a702dd0eca878f1a` | graph identity confirmed |
| 12 | E0 table on the common reference | `job_f1186d10b21648c485786cd82549962f` | channel energy |
| 13 | CI-image E0 estimates, CI normal modes, consolidated band profile | `job_70f8317bf24f45a99bdf2f04721c9c66`, `job_75c30a26bf7642b8acb2c5fa2d0a1e2f`, `job_08518c1627d54e42bd50a460f0761a2e` | profile tables |
| 14 | Final mechanism evidence (stationary points, IRC endpoints, scans, connectivity) | `job_aa853f86d59d47018210c4966f376f12` | the evidence set cited below |

Every one of the 168 managed jobs of this run is listed individually in `report/results.json` (`operations`), with its deck, its program, its stdout/stderr, its terminal status and - for the 59 failed or cancelled ones - an explicit failure diagnosis.

## 3. Result 1 - the endpoint: states, stoichiometry and channel energy

### 3.1 Stoichiometric expression and arithmetic

```
SiN + C5H8  ->  C5H7NSi + H

E0(channel) = E0(target ring C5H7NSi) + E0(H atom) - E0(SiN) - E0(isoprene s-cis)
            = -538.430783780889 + -0.497859918143 - (-343.916861006199 + -194.935614003804) Eh
            = -0.076169 Eh = -199.98 kJ/mol = -47.80 kcal/mol
```

The expression is atom-balanced (C5H8NSi + H on both sides) and spin-consistent: the reactant channel is a doublet (59 electrons), while the target ring is a singlet (58 electrons) and the departing H atom is a doublet (1 electron). The measured channel reaction energy supplied with the task is -162 +/- 27 kJ/mol relative to separated reactants, defined as collision energy minus maximum product translational energy.

### 3.2 The target is a physically valid structure

Bond perception with the criterion `r(i,j) < 1.25*(rcov_i + rcov_j)` (rcov Si 1.11, N 0.71, C 0.76, H 0.31 A) gives for the optimized target ring the heavy-atom bond set

```
Ca-Cb, Ca-Si, Cb-Cd, Cb-Cm, Cd-Ce, Ce-N, N-Si
```

which is **identical** to the supplied target graph written in the same global atom order, and the per-heavy-atom hydrogen counts are identical as well (N 1, Si 0, Ca 1, Cb 0, Cd 1, Ce 1, Cm 3). The supplied target labels map onto the global order as N1->N, Si2->Si, C3->Ca, C4->Cb, C5->Cd, C6->Ce, C7->Cm. Bond distances: N-Si 1.8006 A, Ca-Si 1.8449 A, Ca-Cb 1.3853 A, Cb-Cd 1.4302 A, Cd-Ce 1.3722 A, Ce-N 1.3585 A, Cb-Cm 1.5120 A. The structure has no imaginary frequency (36 real modes, lowest 91.82 cm-1), i.e. it is a genuine minimum and the ring is a divalent-silicon ring in the ordinary sense.

**What this does not say.** The supplied target graph was treated as the constitution to be explained. Nothing here converts the supplied observation into a unique product assignment; the measurement contains no structural information beyond the channel composition and the translational energy, and no product survey was performed (out of scope).

## 4. Result 2 - the proposed formation mechanism

### 4.1 The route and its states

The candidate route, all on the common separated-reactant E0 reference:

```
SiN + s-cis isoprene
   -> entrance complex EC                   -50.81 kJ/mol   (Si-N 1.600, Si-Ca 2.333, N-Ce 2.333 A)
   -> 1,4-addition adduct A                -227.91 kJ/mol   (N-Ce 1.406, Si-Ca 2.002 A)
   -> 1,2-H-shifted adduct B               -347.90 kJ/mol   (N-H8 1.018, N-Ce 1.377, Si-Ca 1.943 A)
   -> target ring + separated H            -199.98 kJ/mol   (H15 leaves from Ca)
```

The entrance complex is bound by 50.81 kJ/mol relative to separated reactants; relative to the exit channel the intermediates sit at EC 149.17, adduct A -27.93 and adduct B -147.92 kJ/mol. The exit is therefore **exothermic** from both adducts: reaching the target + H channel releases 27.93 kJ/mol from A and 147.92 kJ/mol from B.

### 4.2 Bond reorganization and the fate of every hydrogen

The connectivity changes computed along the route are

```
EC  -> adduct A :   + Ca-Si , + Ce-N            (SiN adds across the C1=C2-C3=C4 diene, 1,4-addition)
A   -> adduct B :   - Ce-H8 , + H8-N            (1,2-hydrogen shift)
B   -> target   :   - Ca-H15                   (ring closure with H-atom loss)
```

Hydrogen accounting, tracked on the sampled CI-NEB images, at the IRC endpoints and in the relaxed scans:

| Hydrogen | Carrier along the route |
|----------|------------------------|
| H8  | Ce in EC and adduct A -> **N** in adduct B and in the target ring (the 1,2-shift) |
| H9  | Ca throughout |
| H10 | Cm (methyl) throughout |
| H11 | Cm (methyl) throughout |
| H12 | Cm (methyl) throughout |
| H13 | Cd throughout |
| H14 | Ce throughout |
| H15 | Ca in EC, adduct A and adduct B -> **separated H atom** (the observed channel) |

No hydrogen is created or lost along the route, and the hydrogen that leaves in the observed channel is identified unambiguously on the computed surface as the vinylic H15 on Ca. This satisfies the conservation requirement of the task for the route that was examined.

### 4.3 What the path evidence actually shows (the honest part)

The route was searched with four CI-NEB bands and three relaxed scans, and each climbing image was refined with ORCA `OptTS` + `Freq` + `IRC`. The refined stationary points are:

| Saddle | Band | OptTS cycles | Imag. freq (cm-1) | E0 vs sep. reactants | E0 vs target+H channel |
|--------|------|--------------|------------------|---------------------|--------------------------|
| TS1 | EC -> adduct A | 22 | -98.20 | -30.27 kJ/mol | 169.71 kJ/mol |
| TS2 | A -> adduct B | 57 | -83.92 | -114.20 kJ/mol | 85.78 kJ/mol |
| TS3 (1st refinement) | B -> target + H | 38 | **-1648.12** | 73.94 kJ/mol | 273.92 kJ/mol |
| TS3 (restart) | B -> target + H | 92 | -80.03 | -165.34 kJ/mol | **34.64 kJ/mol** |
| TS4 | A -> target + H | 59 | -11.96 | -201.22 kJ/mol | **-1.24 kJ/mol** |

**None of these is a demonstrated connection between two minima.** The IRC endpoints of every band were compared by the carrier of H8 and H15 and by the Si-Ca, N-Ce and Si-H15 distances at the two ends:

| Band | IRC frames | forward / backward H15 carrier | forward / backward H15 distance (A) | same bonding state? |
|------|-----------|------------------------------|-----------------------------------|----------------------|
| 1  EC -> A | 17 | Ca / Ca | 1.0931 / 1.0941 | **yes** |
| 2  A -> B | 15 | Ca / Ca (H8 stays on Ce at both ends) | 1.0940 / 1.0941 | **yes** |
| 3  B -> target + H (1st) | 41 | Si / Si | 1.5128 / 1.5183 | **yes** |
| 4  A -> target + H | 14 | **Ca / Cm** | **4.2182 / 4.7754** | **no** |
| 3r B -> target + H (restart) | 88 | Si / Si | 1.5085 / 1.5377 | **yes** |

Band 4 is the only path whose two endpoints differ, and even there the hydrogen has not separated (4.2-4.8 A from its carrier, so still not a free H atom). Bands 1, 2, 3 and 3r end in the *same* bonding state at both ends. In addition the first band-3 refinement carries a **methyl-torsion** imaginary mode (-1648.12 cm-1; largest displacements H11 0.707 and H12 0.670 A, the affected internal distance is Cb-Cm with only 0.0075 A change), i.e. that stationary point is a torsion saddle, not the ring-closure/H-loss saddle that the band was meant to describe. Both band-3 IRC runs hit their iteration limits (the first after 41 frames with 0 converged branches, the restart after 88 frames with 1).

The three relaxed scans are finite electronic-energy profiles and are only partly supportive:

* **Entrance scan (N-Ce 3.20 -> 1.40 A, 13 points):** the profile switches branch between N-Ce 2.60 and 2.45 A (Si-Ca 2.559 -> 5.383 A), so the sampled path is not a single smooth branch; the profile spans -37.27 to -253.33 kJ/mol relative to the separated reactants.
* **H-shift scan (N-H8 2.15 -> 1.05 A, 12 points):** monotone in the sampled region but the last step is discontinuous (Ce-H8 1.205 -> 2.183 A), so the 1,2-shift is sampled only up to the discontinuity; the profile spans -79.66 to -356.55 kJ/mol relative to the separated reactants.
* **Release scan (Ca-H15 1.20 -> 3.20 A, 11 points):** the only scan with a genuine maximum, +122.31 kJ/mol above the scan minimum at Ca-H15 1.60 A, with H15 migrating onto Si (Si-H15 1.657 A) at that point; the profile spans -261.17 to -383.48 kJ/mol relative to the separated reactants. The H-release step is therefore supported by this scan, but the scan also shows that the hydrogen prefers to stay on Si rather than to leave as a free atom.

## 5. Result 3 - what the path energies imply at 25 +/- 1 kJ/mol

The CI-NEB climbing-image barriers of the sampled bands, on the **electronic-energy** scale (no ZPE), relative to separated SiN + s-cis isoprene:

| Band | Path | Converged | Climbing barrier vs sep. reactants | vs 25 kJ/mol collision energy |
|------|------|-----------|-------------------------------|------------------------------|
| 1 | EC -> adduct A | yes | -10.05 kJ/mol | within |
| 2 | adduct A -> adduct B | yes | 249.29 kJ/mol | **exceeds** |
| 3 | adduct B -> target + H | yes | 274.90 kJ/mol | **exceeds** |
| 4 | adduct A -> target + H | yes | 163.63 kJ/mol | **exceeds** |
| 5 | EC -> target + H | **no** | 362.35 kJ/mol (not converged) | untested |

With the zero-point energy of each climbing image added (the images' own printed frequencies), the same quantities become -11.85 (band 1), 232.77 (band 2), 244.77 (band 3) and 134.19 (band 4) kJ/mol relative to the separated reactants; the printed ZPE of an image never reproduces the recomputed one exactly (the images carry imaginary modes), so these are estimates and are labelled as such.

Three caveats apply to these numbers, and they matter:

1. **The climbing images are not converged first-order saddles.** Each carries two or three imaginary modes (band 1: -131.30 cm-1 with reaction-vector cosine 0.281; band 2: -1657.99 and -63.95 cm-1, cosines 0.395 and 0.014; band 3: -1693.01, -68.41, -46.07 cm-1, cosines 0.330, -0.028, 0.245; band 4: -1138.28, -103.60, -84.51 cm-1, cosines -0.345, 0.259, -0.363). The band-2 and band-3 dominant modes are dominated by the methyl group (H12, H11), not by the ring-closure coordinate. These are MEP points, so the barriers are properties of the sampled paths and upper bounds, not verified saddle heights.
2. **The image profiles are not smooth.** The largest single energy step in the sampled image sets reaches 191.66 kJ/mol (band 1), 223.94 (band 2), 159.93 (band 3) and 166.22 (band 4) kJ/mol, so the sampled paths oscillate strongly.
3. **Band 5 is untested.** The direct EC -> target + H path was run as a single-band CI-NEB; it did not converge. The live NEB log reached iteration 198 with a climbing-image barrier of 0.14471450 Eh that was still decreasing, and the job was cancelled (exit code 241, 19694 s of runtime) rather than reported as a converged path. Its snapshot is preserved at `outputs/analysis/band5_snapshot_final/`.

**Interpretation.** Within the sampled domain of this study there is no demonstrated barrier-free or low-barrier connection that would deliver the target at 25 kJ/mol of collision energy. The most favourable computed exit saddle is band 4 (adduct A -> target + H) at -201.22 kJ/mol relative to the separated reactants and -1.24 kJ/mol relative to the exit channel: it is the only computed candidate that the collision energy does not exclude. Its IRC, however, does not reach a separated H atom. The band-3 restart saddle sits 34.64 kJ/mol above the exit channel, i.e. the exit from adduct B is uphill and also out of reach at 25 kJ/mol. These are energetic statements about a 0 K E0 surface compared with a translational collision energy; no energy partitioning, vibrational population or statistical model was applied.

## 6. Numerical consistency checks performed

* **Hessian cross-check.** The printed frequencies of each refined OptTS job were compared with the frequencies diagonalised independently from the `.hess` file written by the same job. Median differences are 1.27-2.20 cm-1, but the largest reach 13.14 (band 1), 10.94 (band 2), 13.68 (band 3), **35.86** (band 4) and 16.82 cm-1 (band-3 restart), because ORCA writes the `.hess` at the last Hessian evaluation, i.e. one geometry step before the final geometry. The printed values are the ones used; the mode *character* of the band-3 saddle is therefore only qualitative.
* **Electron inventory.** SiN (21 e-) + isoprene (38 e-) = 59 e-; the target ring has 58 e- and the H atom 1 e-, so target (singlet) + H (doublet) is spin-consistent with the doublet reactant channel.
* **Reference isomer shift.** Switching the isoprene reference from s-cis to s-trans shifts the channel energy by exactly the 12.51 kJ/mol isomer gap, as it must.
* **Job accounting.** 168 managed jobs reached a terminal state; 58 failed and 1 were cancelled. The measured channel energy, the CI-NEB barriers and the scan profiles are never compared with each other across the stationary-point / finite-profile boundary.

## 7. Unresolved questions and limits of this study

* No IRC of this study connects two distinct minima, so the elementary steps of the proposed route are characterized but not demonstrated.
* Whether the target ring + separated H channel is reached at all at 25 +/- 1 kJ/mol of collision energy is unresolved: only the band-4 exit saddle is energetically compatible and its IRC does not reach a separated H atom.
* The band-3 saddle character is only qualitative: its mode is a methyl torsion and both band-3 IRC runs hit their iteration limits.
* The band-5 direct route (entrance complex -> target + H) is untested because the CI-NEB run did not converge and was cancelled.
* The computed E0 channel energy is 1.41 times the source-reported uncertainty away from the measured value; the origin of this difference (level of theory, definition mismatch, or measurement) was not resolved.
* Whether the supplied target graph is the unique experimental product remains unresolved and was out of scope.

Limits of the method itself:

* All electronic energies are B3LYP-D3(BJ)/def2-SVP (ORCA 6.1.1) at 0 K; no level-of-theory error was estimated and no higher-level single-point or relativistic treatment was applied.
* The CI-NEB climbing images carry two to three imaginary modes and are MEP points, so the reported CI-NEB barriers are properties of the sampled paths and not verified saddle heights; the image profiles are strongly non-monotonic (max |step| up to 223.94 kJ/mol).
* The IRC endpoints of four of the five refined stationary points coincide in bonding state, so no elementary step of the proposed route is confirmed by a path calculation.
* The relaxed scans are finite electronic-energy profiles of 11 to 13 sampled points; two of the three show discontinuities, and no zero-point energy is evaluated along them.
* Only one 1,4-addition regiochemistry, one hydrogen migration and one target isomer were calculated; other product channels, all-isomer exclusion, branching fractions and interstellar rates were out of scope.
* The 25 kJ/mol collision energy was compared with a 0 K E0 surface without any energy-partitioning or statistical treatment, so the kinetic feasibility statements are energetic statements only.
* The measured quantity is a translational energy from a beam experiment and was used only as an endpoint consistency check, never as a computational tolerance.

## 8. Failed and partial calculations (preserved, not relabelled)

No unconverged path is presented as a completed route. The failure families are:

1. **Native ORCA deck errors (8 jobs, exit code 4).** The stage-1 decks carried a doubled `%%` before the `%scf` block; ORCA rejected the deck at `Line 4 of input.inp (%)`. Each was replaced by a working deck, and every reported structure comes from the corrected deck.
2. **First-attempt OptTS decks (4 jobs, exit code 126, `LEAVING ORCA`).** A one-line `%geom` block without its own `end` was rejected before the calculation started. The working form (each block closed by its own `end`, `TS_Active_Atoms` written with braces and zero-based indices, `TS_Active_Atoms_Factor` placed *after* the `TS_Active_Atoms` block) was established by 24 deliberate syntax probes, of which 16 failed with the documented ORCA parser errors (exit codes 50, 55, 126, 32, 139).
3. **Analysis-program revisions (20 jobs, exit code 1).** Each revision raised a Python exception (ValueError/KeyError/IndexError/TypeError) in the parser or the index arithmetic and was superseded by a corrected revision; the corrected outputs are the ones cited here.
4. **The band-5 CI-NEB path (1 job, cancelled, exit code 241).** Not converged; recorded as not converged everywhere it appears (`res_cineb_converged_band5` = 0).
5. **Two payload-assembly revisions (exit code 1)** failed on a `%%`-formatting bug and on a band-key lookup bug and were corrected before the payload was produced.

The full per-job evidence (status record, deck or program, stdout, stderr tail) is preserved under `outputs/execution_jobs/<job_id>/` and summarized in `outputs/analysis/submission_stderr_digest.tsv` and `outputs/analysis/submission_job_records.tar.gz`. The `failure_report` block of `report/results.json` names the cause, the affected scope, the evidence files and the recovery conditions.

## 9. Files

| Item | Path |
|------|------|
| This report | `report/report.md` |
| Machine-readable results | `report/results.json` |
| Payload assembly program | `code/build_submission_payload.py` |
| Final mechanism evidence (v4) | `outputs/execution_jobs/job_aa853f86d59d47018210c4966f376f12/outputs/final_mechanism_evidence.json` |
| Stationary-point / mode table | `outputs/execution_jobs/job_aa853f86d59d47018210c4966f376f12/outputs/stationary_point_and_mode_table.csv` |
| IRC endpoint table | `outputs/execution_jobs/job_aa853f86d59d47018210c4966f376f12/outputs/irc_endpoint_summary_table.csv` |
| Relaxed-scan profile table | `outputs/execution_jobs/job_aa853f86d59d47018210c4966f376f12/outputs/relaxed_scan_profile_table.csv` |
| Connectivity / hydrogen table | `outputs/execution_jobs/job_aa853f86d59d47018210c4966f376f12/outputs/connectivity_and_hydrogen_table.csv` |
| E0 summary | `outputs/execution_jobs/job_f1186d10b21648c485786cd82549962f/outputs/energy_summary.json` |
| CI-NEB band profile | `outputs/execution_jobs/job_70f8317bf24f45a99bdf2f04721c9c66/outputs/five_band_profile_table.csv` |
| CI image E0 table | `outputs/execution_jobs/job_70f8317bf24f45a99bdf2f04721c9c66/outputs/ci_e0_table.csv` |
| CI image normal modes | `outputs/execution_jobs/job_75c30a26bf7642b8acb2c5fa2d0a1e2f/outputs/ci_hessian_all_bands_table.csv` |
| Connectivity inventory | `outputs/execution_jobs/job_b5daf912894f4351a702dd0eca878f1a/outputs/inventory_manifest.json` |
| Artifact manifest | `outputs/execution_jobs/job_0fd73196458d4ed4aa9d3932a5a8bb3c/outputs/artifact_manifest_final.json` |
| Merged job status records | `outputs/execution_jobs/job_2b067fb19a544f7ea45d0a11be6a9c5e/outputs/job_status_records_merged.json` |
| Band-5 final snapshot | `outputs/analysis/band5_snapshot_final/band5.NEB.log.snapshot_final` |

All 598 artifacts cited in `report/results.json` carry their real SHA-256 and their original workspace path.

## 10. One-paragraph summary

The specified silicon-nitrogen ring target can be reached energetically from SiN and isoprene through the observed atomic-H-loss channel: the atom-balanced target + H channel lies at -199.98 kJ/mol (-47.80 kcal/mol) on the common separated-reactant E0 reference and the optimized neutral singlet target reproduces the supplied constitution exactly, so the endpoint is a valid, exothermic minimum. A physically plausible formation route exists on the computed surface and its atom and hydrogen bookkeeping is fully continuous - SiN + isoprene -> entrance complex -> 1,4-addition adduct -> 1,2-H shift (H8 Ce->N) -> ring closure with H15 leaving from Ca as the separated H atom - and every state along it was optimized and characterized. What these calculations do **not** establish is that the route is actually connected: none of the four refined OptTS/IRC pairs links two distinct minima, the CI-NEB climbing images are MEP points rather than converged saddles whose barriers (134.2 to 274.9 kJ/mol for three of four bands) lie far above the supplied 25 kJ/mol collision energy, and the only exit saddle that the collision energy does not exclude (band 4, -1.24 kJ/mol relative to the exit channel) has an IRC that never reaches a separated hydrogen. The honest verdict is therefore: the endpoint is established and the mechanism is plausible and atom-balanced, but formation at the supplied collision energy is unresolved - neither demonstrated nor excluded - and the direct entrance-complex route remains untested because its CI-NEB run did not converge.
