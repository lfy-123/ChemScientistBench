# Competition in the methanol functionalisation of siloxy cyclopropene S: C–O formation channels P1/P2/P3 and the relative Gibbs free energies of the three neutral products

**Case:** `case_03`
**Scope:** methanol functionalisation stage only, after S has been prepared (upstream photochemical preparation excluded, as required by the task scope).
**Comparison temperature:** 298.15 K (the experimental "room temperature" was reported without a numerical value).
**Solvent:** dichloromethane, throughout, at every level of theory.

---

## 1. Answer in brief

1. **Mechanistic picture.** All three isomers arise from the same elementary step: a neutral methanol molecule adds to one of the three sp² ring carbons of a common, identically protonated precursor — the ring-closed, 2π-aromatic **cyclopropenyl cation** (formal charge on C5, which bears CHF₂; phenyl on C9; the former vinylic H on C16). Attack at C5 gives **P2**, at C9 gives **P1**, at C16 gives **P3**. The proton inventory is identical in all three channels: cation (+1) + MeOH (0) → oxonium (+1); a second methanol then deprotonates the oxonium to give the neutral product + MeOH₂⁺.

2. **Activation requirement** (profile maximum − separated CATION + MeOH reference, r2SCAN-3c/SMD, kcal/mol):

   | channel | product | dE_act | difference (required) | value |
   |---|---|---|---|---|
   | C–O16 | P3 | **+2.067** | P2/P3 | **+0.993** |
   | C–O5  | P2 | **+3.060** | P2/P1 | **−8.843** |
   | C–O9  | P1 | **+11.903** | P1/P3 | **+9.836** |

3. **Neutral-product stability** (GoodVibes 4.3.0 on the r2SCAN-3c/SMD frequencies, 298.15 K, 1 M standard state):

   G(P1) = −699.7624319513267 Eh, G(P2) = −699.7747710932472 Eh, G(P3) = −699.771487456316 Eh
   **ordering (lowest → highest): P2 < P3 < P1**

   | difference | value (kcal/mol) | quasi-harmonic | with SMD-CDS shift |
   |---|---|---|---|
   | P2/P3 (P2 − P3) | **−2.0605** | −2.4230 | −1.8350 |
   | P1/P2 (P1 − P2) | **+7.7429** | +7.9572 | +8.0985 |
   | P1/P3 (P1 − P3) | **+5.6824** | +5.5342 | +6.2635 |

4. **Do the two criteria agree?** They **agree on P1**: the C–O9 channel needs ~9 kcal/mol more activation than the other two *and* P1 is the least stable neutral product (5.7–7.7 kcal/mol above the others). They **disagree on P2 vs P3**: the P3 channel has the *lowest* computed profile maximum (2.07 vs 3.06 kcal/mol), whereas P2 is the *more stable* neutral product (2.06 kcal/mol below P3; K(P2→P3) = 32.4). The energies therefore support redistribution **toward P2 and away from P1**, with a near-degenerate P2/P3 pair whose relative order is method-sensitive. No exchange rate, time course or equilibrium ratio was computed.

---

## 2. Provenance: what was supplied and what was computed

**Supplied (not computed, reproduced verbatim from `data/`):**
* `data/molecules.json`: SMILES, atom-mapped SMILES, atom/bond tables and stereochemical constraints for S, MeOH, TMSCl, P1, P2, P3.
* `data/facts_and_conditions.json`: solvent dichloromethane, MeOH 3.0 equiv, TMSCl 5 mol %, "room temperature" without a numerical value, acidic medium with unspecified acid concentration and proton activity, and the statement that P1/P2/P3 carry **no** priority ranking and that no experimental product ranking is supplied.
* `data/README.md`: molecular-identity quick reference.

Everything numerical below is either (a) a value parsed by the managed analysis program `code/stage6_analysis.py` from native program outputs, or (b) an arithmetic combination of such values computed inside that same managed program. No value was taken from literature, from the source paper, or from any non-computational source.

**Computed (all as observable managed jobs):**

| stage | what | tool |
|---|---|---|
| A | 3D models and conformers for 15 species, identity verification against the supplied graphs | `submit_analysis_program` (`code/build_geometries.py`, job `job_25ec99e1e0d74ab1822a63d7fc9d7b42`) |
| phase 1 | r2SCAN-3c/SMD optimisation + frequencies of 13 species (3 products, 3 oxoniums, cation, ring-opened cation, MeOH, MeOH₂⁺, TMSCl, TMSOMe, silanol) | 11 × `submit_native_job` (ORCA 6.1.1) + 2 replacement runs |
| phase 1 (replacement) | re-optimisation of S and SH without the frequency step, after the original two jobs were killed during their SCF-Hessian step: decks `outputs/orca_decks8/s_reopt.inp` and `outputs/orca_decks8/sh_reopt.inp`, jobs `job_9a02f0ee6aa24ca59f752915c1bad36b` (S) and `job_e95cf2498cef45dcad4c15544f9d43a4` (SH); stdout copies retained at `outputs/orca_outputs/s_reopt.out` / `sh_reopt.out`, geometries at `outputs/geometries/s_reopt.xyz` / `sh_reopt.xyz` | 2 × `submit_native_job` (ORCA 6.1.1) |
| phase 3 | GFN2-xTB/ALPB relaxed scans (19 points) for the three channels | `execute_action` `scan_reaction_coordinates` (pysisyphus/xtb 6.7.1) |
| phase 4 | connectivity/basin diagnosis of every scan frame | `submit_analysis_program` (`code/stage4_paths_and_decks.py`) |
| phase 5 | 21 × constrained-relaxation DFT profile points (7 per channel) | `submit_native_job` (ORCA 6.1.1) |
| phase 3b/4b | DFT single points on the relaxed paths with r2SCAN-3c and PBEh-3c | 8 × `submit_native_job` |
| thermochem | GoodVibes 4.3.0 Gibbs energies for the 3 products and the precursors | 2 × `submit_native_job` (GoodVibes) |
| stage 6 | parsing, unit conversion, differences, constants, tables | `submit_analysis_program` (`code/stage6_analysis.py`, job `job_6a51c8b985d14468b2a7186657b49b31`, submission key `stage6.final.analysis.v5`, `job_context_compliance: compliant`, exit code 0) |
| verification | independent re-derivation of all 55 reported numbers from the raw calculator outputs, plus atom-by-atom identity checks of all 70 referenced geometries | `submit_analysis_program` (`code/verify_results.py`, job `job_dc8c6327b8c14d7ab08b33d1f443d24b`, submission key `verify.results.v4attested`, `job_context_compliance: compliant`, exit code 0, `all_checks_passed = True`) |

All Python that parses or post-processes scientific data was executed through `submit_analysis_program` with declared named inputs/outputs and `JobContext` helpers; no interpreter was launched through a shell. (Workspace counters at the end of the run: `unmanaged_python_shell_call_count = 0`, `unmanaged_interpreter_shell_call_count = 0`, `unmanaged_other_interpreter_shell_call_count = 0`, `policy_rejection_count = 0`.)

**Independent verification of the report.** After the report was written, the complete set of raw calculator outputs was re-processed by a separate managed program (`code/verify_results.py`, job `job_dc8c6327b8c14d7ab08b33d1f443d24b`, `all_checks_passed = True`). One managed analysis job may declare at most 100 named inputs, so the 184 raw evidence files (70 referenced geometries, 39 native ORCA stdout logs, 72 stage-6 staging files, 3 retained logs of the killed phase-1 jobs) were staged as **one archive** (`outputs/verification_bundle/verification_bundle.tar.gz`) plus a SHA-256 manifest and a checksum list, and extracted inside the job, exactly as `INSTRUCTIONS.md` prescribes for datasets that exceed the input limit. Inside the job:

* all **55** reported numbers (activation energies and differences, barriers, well depths, Gibbs energies and differences, redistribution constants, overall-reaction energies, oxonium well offsets, single-point and xTB cross-checks) were **recomputed from the raw calculator outputs** and compared with `report/results.json` and with the stage-6 payload — 0 mismatches;
* the archive members were digest-checked against both the manifest and the checksum list — **184/184** match;
* all **70** referenced geometries were staged and confirmed present; the **39** that are the final geometry of a native ORCA job were compared atom by atom with the `CARTESIAN COORDINATES (ANGSTROEM)` block of that job's own stdout log (maximum deviation ≤ 8.2 × 10⁻⁷ Å);
* **37** staged analysis copies were confirmed byte-identical to the stdout logs and final geometries of the native jobs they were derived from;
* the two replacement phase-1 runs were confirmed to converge and to reproduce the killed runs to **7.4 × 10⁻⁷ Å**;
* all 21 profile points were confirmed to hold the frozen C–O distance (≤ 0.0007 Å error) and to keep the cyclopropane ring intact, and the two points that did not reach the ORCA convergence criterion are exactly the two disclosed in §9.

The verification report and summary are retained at `outputs/verification_report.json` and `outputs/verification_summary.txt`.

---

## 3. Molecular models, numbering and identity

The supplied JSON `atom_id` labels are *local to each molecule* and are not automatically shared. One explicit mapping was established and used throughout: **the S atom_id labelling is retained for every derived species**, and the methoxy group of the products carries a new methyl carbon `atom_id 23` while reusing the siloxy oxygen `O4` as the ether/oxonium oxygen.

| species | ring carbons (S numbering) | O–C connectivity | residual ring C=C |
|---|---|---|---|
| **P1** | C5 (CHF₂), C9 (Ph), C16 (CH) | **O–C9** (phenyl-bearing carbon) | C5=C16 |
| **P2** | " | **O–C5** (CHF₂-bearing carbon) | C9=C16 |
| **P3** | " | **O–C16** (former vinylic CH) | C9=C5 |
| **CATION** | formal + on **C5**; Ph on C9; H on C16 | — | ring closed, equalised bonds |
| **P1H/P2H/P3H** | as P1/P2/P3 | O–C9 / O–C5 / O–C16 (intended) | oxonium |

Identity was verified rather than assumed: the derived SMILES rebuilt from the S labelling were compared with the supplied molecular graphs by canonical SMILES, and all three are identical (`P1_derived_vs_supplied_graph`, `P2_…`, `P3_…` in `outputs/geometry_manifest.json`). The optimised product geometries then confirm the assignment independently:

* P1: O–C9 = 1.4132 Å, O–C5 = 2.4588 Å, O–C16 = 2.4987 Å; ring bonds 1.4836 / 1.4944 / **C5=C16 1.2969 Å**
* P2: O–C5 = 1.4180 Å, O–C9 = 2.4989 Å, O–C16 = 2.5324 Å; ring bonds 1.4823 / 1.4824 / **C9=C16 1.3068 Å**
* P3: O–C16 = 1.4169 Å, O–C9 = 2.5121 Å, O–C5 = 2.4639 Å; ring bonds 1.4899 / 1.4707 / **C9=C5 1.3108 Å**

In each product the nearest O–H distance is ≈ 2.04 Å, i.e. **no O–H bond: the optimised products are the neutral ethers**, as required for the neutral-product comparison.

**Stereochemistry.** Each neutral product carries exactly one undefined stereocentre (the OMe-bearing ring carbon). The enantiomeric pair is isoenergetic in the achiral solvent, so the product stability ordering does not depend on the unassigned configuration; no stereochemistry was invented.

**Electronic states.** Every charged species was treated as a closed-shell singlet (charge +1, multiplicity 1), every neutral species as a singlet. The cation's charge distribution is carried by the ring (equalised ring bonds 1.3430 / 1.3781 / 1.3802 Å, i.e. a 2π-aromatic cyclopropenyl cation), consistent with the nucleophilic-addition picture.

---

## 4. Methods

### 4.1 Electronic structure

* **Primary level:** r2SCAN-3c (r2SCAN/def2-mTZVPP + D4 + gCP) with **SMD** solvation for dichloromethane, ORCA 6.1.1, `%pal nprocs 6 end`, `%maxcore 2500`.
* Energies are taken from the `Total Energy after SMD CDS correction` line of the ORCA output (the SMD-CDS-corrected total energy); the uncorrected `FINAL SINGLE POINT ENERGY` is retained separately and never mixed with it. Conversion: **1 Hartree = 627.5094740631 kcal/mol**.
* **Alternative functional (method-sensitivity probe):** PBEh-3c/SMD, evaluated as single points on the *same* relaxed path geometries, so that the separated reference cancels and only the profile maxima are compared.

### 4.2 Semi-empirical path generation

GFN2-xTB with ALPB solvation (ch2cl2), charge +1, multiplicity 1, relaxed (RFO) scans of the forming C–O distance over 19 points from 3.2 Å to 1.4 Å, run through pysisyphus (xtb 6.7.1). These paths supply (i) the relaxed geometries used as seeds for the DFT profile points and (ii) an independent frame-by-frame connectivity diagnosis. xTB energies are **not** comparable with the DFT reference and are used only for path geometry, basin diagnostics and profile shape.

### 4.3 Activation model (explicit definition)

> **Reaction coordinate:** the forming C–O distance `d(O, C_attacked)` is frozen; **all other degrees of freedom are relaxed** at r2SCAN-3c/SMD(DCM), charge +1, multiplicity 1, ORCA `NormalOpt` with TolE 5e-6 Eh, TolRMSg 1e-4 Eh/bohr, TolMAXg 3e-4 Eh/bohr, MaxIter 60.
> **Grid (Å):** 3.2, 2.9, 2.6, 2.3, 2.0, 1.7, 1.4 (identical for all three channels).
> **Common reference:** `E(CATION) + E(MeOH)`, the separated, individually optimised fragments at the same level of theory = −584.615091591 + (−115.706033095) = **−700.321124686 Eh**.
> **Activation requirement:** `dE_act(X) = max_d E(X, d) − E(CATION + MeOH)`. **Subtraction order: profile maximum MINUS the separated precursor sum.**
> **Window-relative barrier:** `max_d E(X,d) − E(X, 3.2 Å)`, where the 3.2 Å point is the longest scanned distance and the closest approach to the separated fragments.
> **No transition state was located.** The reported activation energies are maxima of computed DFT relaxed profiles, not Eyring barriers. Because the maximum of every channel lies at the innermost scanned distance (1.4 Å), the true transition states are at shorter distance and all three absolute values are **lower bounds**; the channel *differences* are computed on a common grid and are the more robust quantity.

**Proton inventory (identical in all channels):** cation (+1) + MeOH (0) → oxonium (+1); a second MeOH deprotonates the oxonium → neutral product + MeOH₂⁺. The proton inventory is therefore not a variable that distinguishes the channels, and the neutral-product quantities are computed for separate, explicitly neutral species.

### 4.4 Thermochemistry (neutral products)

GoodVibes 4.3.0 on the r2SCAN-3c/SMD analytical frequencies:

```
goodvibes p1.out p2.out p3.out --temp 298.15 --conc 1.0 --qs grimme --fs 100 --bav global -v 0.99 --zpe-vscal 0.98 --symm --json result.json
```

* **T = 298.15 K**, **1 M solution standard state** (`--conc 1.0`).
* **Low-frequency treatment:** Grimme quasi-RRHO, cutoff **100 cm⁻¹**, frequency scaling **0.99**; `--symm` with global rotational inertia.
* GoodVibes reports `solvation_model = SMD,DICHLOROMETHANE` for all three products, i.e. the solvent is carried through consistently.
* The 1 M standard state is identical for the three isomers (same formula), so it cancels in the P2/P3, P1/P2 and P1/P3 differences.

### 4.5 Energy types, clearly separated

| quantity | type | where used |
|---|---|---|
| `dE_act`, profile energies, `E(CATION)+E(MeOH)` | **electronic energy** (SMD-CDS-corrected total energy) | activation comparison only |
| `G(P1/P2/P3)`, `dG` differences, `K` | **Gibbs free energy** (298.15 K, 1 M) | neutral-product comparison only |
| `dE_overall`, `dG_overall` | electronic and Gibbs energies of `CATION + 2 MeOH → P + MeOH₂⁺` | stoichiometry check, reported separately |

Charged formation states (P1H/P2H/P3H, cation, MeOH₂⁺) are reported in their own block and are never combined with the neutral-product block.

---

## 5. Formation of each isomer: the actual computed evidence

### 5.1 Common precursor and the neutral products

The precursor is the **ring-closed cyclopropenyl cation**, computed as an optimised minimum: 40 optimisation cycles, converged, 0 imaginary modes, E(SMD-CDS) = −584.615091591 Eh, ORCA G = −584.51089594 Eh, ring bonds 1.3781 / 1.3430 / 1.3802 Å. It is *not* assumed: the ring-opened allylic cation OPEN_C was computed as an alternative ionisation product and lies 0.034 kcal/mol **higher** (E = −584.615125946 Eh), so the ring-closed form is the reference.

### 5.2 The three channels — profile data

All values are SMD-CDS-corrected total energies; `ΔE` is relative to E(CATION) + MeOH = −700.321124686 Eh. Full table: `outputs/stage6_profile_table.csv`.

**C–O5 channel (attack on C5 → P2)** — job ids `job_42dfca2f…`, `job_7d885985…`, `job_f537978f…`, `job_45a8f8d9…`, `job_d2586ed7…`, `job_4bf497b6…`, `job_b2dd0560…`

| d(O,C5) / Å | 3.2 | 2.9 | 2.6 | 2.3 | 2.0 | 1.7 | 1.4 |
|---|---|---|---|---|---|---|---|
| E / Eh | −700.326621 | −700.327391 | −700.328747 | −700.328926 | −700.327819 | −700.326939 | −700.316249 |
| ΔE / kcal | −3.449 | −3.932 | −4.783 | **−4.895** | −4.201 | −3.648 | **+3.060** |
| converged | yes | yes | yes | yes | yes | yes | yes |
| basin | C5/P2 | C5/P2 | C5/P2 | C5/P2 | C5/P2 | C5/P2 | C5/P2 |

* **dE_act(P2) = +3.060 kcal/mol**, maximum at 1.4 Å; interior minimum at 2.3 Å; barrier above the 3.2 Å entrance point = 6.509 kcal/mol.
* All 7 points converged (final RMS gradients 2.06e-5 … 6.81e-5 Eh/bohr against a 1e-4 tolerance; maximum constraint error 0.0007 Å).
* **All 7 points keep the methanol oxygen closest to C5** and an intact three-membered ring: this is a clean P2 channel.

**C–O9 channel (attack on C9 → P1)** — job ids `job_84be48ad…`, `job_4484c6e6…`, `job_6b685e73…`, `job_d6ddaa9f…`, `job_9bcc98dc…`, `job_455f7bc2…`, `job_02dbef90…`

| d(O,C9) / Å | 3.2 | 2.9 | 2.6 | 2.3 | 2.0 | 1.7 | 1.4 |
|---|---|---|---|---|---|---|---|
| E / Eh | −700.327853 | −700.327038 | −700.325083 | −700.321873 | −700.316445 | −700.313086 | −700.302155 |
| ΔE / kcal | −4.222 | −3.711 | −2.484 | −0.470 | +2.936 | +5.044 | **+11.903** |
| converged | **no** | yes | yes | yes | yes | yes | yes |
| basin | C5/P2 | C5/P2 | C9/P1 | C9/P1 | C9/P1 | C9/P1 | C9/P1 |

* **dE_act(P1) = +11.903 kcal/mol**, maximum at 1.4 Å; barrier above the entrance point = 16.126 kcal/mol.
* The profile decreases monotonically inwards — there is **no interior well** on this channel; the C9 connectivity is reached only by pushing the methanol all the way in against the phenyl-bearing carbon.
* The 3.2 Å point did not converge (60 cycles, RMS gradient 1.4624e-4 Eh/bohr, energy change −3.93e-5 Eh). Its energy was retained and used, because it lies in the flat long-distance part of the profile; it is nevertheless the least converged value in the study.

**C–O16 channel (attack on C16 → P3)** — job ids `job_6879653e…`, `job_16fb6dd4…`, `job_3e5ebfe6…`, `job_2632144b…`, `job_2a010204…`, `job_bc4b0ba9…`, `job_c1c017d4…`

| d(O,C16) / Å | 3.2 | 2.9 | 2.6 | 2.3 | 2.0 | 1.7 | 1.4 |
|---|---|---|---|---|---|---|---|
| E / Eh | −700.328435 | −700.328533 | −700.327010 | −700.326921 | −700.326104 | −700.326351 | −700.317830 |
| ΔE / kcal | −4.588 | −4.649 | −3.693 | −3.637 | −3.125 | −3.280 | **+2.067** |
| converged | yes | **no** | yes | yes | yes | yes | yes |
| basin | C5/P2 | C5/P2 | C16/P3 | C16/P3 | C16/P3 | C16/P3 | C16/P3 |

* **dE_act(P3) = +2.067 kcal/mol**, maximum at 1.4 Å; interior minimum at 2.9 Å; barrier above the entrance point = 6.655 kcal/mol.
* The 2.9 Å point did not converge (60 cycles, RMS gradient 3.1863e-5 Eh/bohr); retained and used for the same reason as above.

### 5.3 Path evidence: how the connectivity is selected (basin diagnosis)

The semi-empirical relaxed scans and the DFT points agree that the incoming methanol approaches the ring from the **C5** side and that the connectivity is fixed late:

* C5 scan: **19 of 19 frames** in the P2 basin — a clean P2 path.
* C9 scan: **14 of 19 frames** in the P1 basin; the five long-distance frames (3.2 → 2.8 Å) are still on C5, i.e. the methanol has to migrate around the ring to reach the phenyl-bearing carbon.
* C16 **forward** scan is contaminated: the methanol slides C16 → C9 between 3.0 and 2.9 Å and back onto C16 below 1.8 Å, so the forward single-point profile mixes the P2, P1 and P3 basins and its maximum is **not** a P3 quantity. The **reverse** scan (15 of 19 frames in the P3 basin) is the one used for the P3 channel; the contaminated forward profile is reported separately in `outputs/stage6_analysis.json` under `dft_single_point_forward_c16_contaminated` and excluded from the comparison.
* The DFT profiles show the same late switching: the 3.2 Å points of the C9 and C16 channels are still P2-basin geometries, and the basins switch only at 2.6 Å.

### 5.4 Cross-check: DFT single points on the relaxed paths

Because the separated reference cancels in a difference of profile maxima, these single points give an independent measure of the channel differences at a second functional and on independently relaxed geometries (r2SCAN-3c on GFN2-xTB/ALPB path geometries; 19 points per channel):

| comparison | relaxed r2SCAN-3c profiles | r2SCAN-3c single points | PBEh-3c single points |
|---|---|---|---|
| P2/P3 | **+0.993** | +0.812 | **+0.100** |
| P2/P1 | **−8.843** | −9.092 | **−7.632** |
| P1/P3 | +9.836 | +9.904 | +7.732 |

The large discrimination against the C–O9 (P1) connectivity survives both the change of computational route and the change of functional (7.6–9.1 kcal/mol). The P2/P3 gap does **not**: it ranges from 0.10 to 0.99 kcal/mol, i.e. the model cannot resolve the P2-versus-P3 activation ordering at the 1 kcal/mol level.

### 5.5 Is any channel barrierless? No.

For **every** channel the profile maximum lies **above** the separated CATION + MeOH reference (P2 +3.060, P3 +2.067, P1 +11.903 kcal/mol), so the computed profiles do **not** support a barrierless assignment for any C–O connectivity. The supporting profile is the complete 7-point table above, referenced to the defined common reference E(CATION) + E(MeOH) = −700.321124686 Eh. (Caveat in §8: the profiles are truncated at 1.4 Å, and the entrance-complex reference could not be converged.)

### 5.6 The charged formation states (reported separately from the neutral products)

Optimisation of the protonated methoxy adducts gave a chemically important and non-obvious result:

| oxonium | converged | n imag | O–C distances / Å | G / Eh | outcome |
|---|---|---|---|---|---|
| **P1H** (C–O9) | **no** (75 cycles, RMS grad 1.2156e-4) | – (no frequency block) | O–C9 **3.071**, O–C5 2.445, O–C16 3.079 | **none** | C–O bond lost; relaxes back to the cation + MeOH |
| **P2H** (C–O5) | yes (39 cycles) | 1 (−29.98 cm⁻¹) | O–C5 **2.495**, O–C9 3.079, O–C16 3.037 | −700.1749179396728 | C–O bond lost; relaxes back to the cation + MeOH |
| **P3H** (C–O16) | yes (32 cycles) | 1 (−1.61 cm⁻¹) | O–C16 **1.619**, O–C9 2.594, O–C5 2.605 | −700.1678270977677 | **C–O bond retained**, ring C9=C5 shortened to 1.3235 Å |

Cross-check against the profile wells: E(P2H) − E(min of C5 profile) = **+0.090 kcal/mol**; E(P3H) − E(min of C16 profile) = **+1.187 kcal/mol**; E(P1H) − E(min of C9 profile) = **−0.767 kcal/mol** (a dissociation energy, since P1H lost its bond). The agreement of P2H with the 2.3 Å profile point confirms that the C5 profile minimum is the P2 oxonium well.

Consequence for the required results: **only the C–O16 connectivity gives a bound C–O oxonium minimum at this level of theory**; the P2 and P1 oxoniums are not minima on the bound surface. This is a computed property of the model, and it is *not* used to override the neutral-product ordering, which is computed for separate neutral species.

---

## 6. Neutral product stability (required comparison)

### 6.1 Individual Gibbs free energies

GoodVibes 4.3.0, 298.15 K, 1 M, Grimme quasi-RRHO (100 cm⁻¹ cutoff, 0.99 scaling), on r2SCAN-3c/SMD frequencies. Each product optimisation converged with **0 imaginary modes**, point group C1, solvation model SMD/DICHLOROMETHANE.

| | SCF energy / Eh | ZPE / Eh | H / Eh | S / (Eh·K⁻¹) | **G / Eh** | qh-G / Eh |
|---|---|---|---|---|---|---|
| P1 | −699.903589617461 | 0.178065531280 | −699.709642487376 | 1.77057e-4 | **−699.7624319513267** | −699.7599237946812 |
| P2 | −699.916764306545 | 0.178198840066 | −699.722709138806 | 1.74617e-4 | **−699.7747710932472** | −699.7726043794316 |
| P3 | −699.912875650722 | 0.178903048027 | −699.717899180738 | 1.79736e-4 | **−699.771487456316** | −699.7687430826712 |

**Complete stability ordering (lowest → highest): P2 < P3 < P1.**

### 6.2 The three required differences

| difference | definition (subtraction order) | value / kcal mol⁻¹ | qh-G | with SMD-CDS shift |
|---|---|---|---|---|
| **P2/P3** | G(P2) − G(P3) | **−2.0605** | −2.4230 | −1.8350 |
| **P1/P2** | G(P1) − G(P2) | **+7.7429** | +7.9572 | +8.0985 |
| **P1/P3** | G(P1) − G(P3) | **+5.6824** | +5.5342 | +6.2635 |

Arithmetic (Hartree → kcal/mol, factor 627.5094740631):
P2/P3: (−699.7747710932472 − (−699.771487456316)) Eh = −0.0032836369 Eh × 627.5094740631 = **−2.0605 kcal/mol**;
P1/P2: (+0.0123391419 Eh) → **+7.7429**; P1/P3: (+0.0090555050 Eh) → **+5.6824**.

### 6.3 Robustness of the ordering

* **Quasi-harmonic (Grimme) treatment:** ordering unchanged, gaps −2.4230 / +7.9572 / +5.5342 kcal/mol.
* **Adding the SMD-CDS shift** to the GoodVibes G values (an alternative continuum treatment of the same energies): ordering unchanged, gaps −1.8350 / +8.0985 / +6.2635 kcal/mol.
* **ORCA's own thermochemistry block instead of GoodVibes:** G(ORCA) = −699.7610428 / −699.77372278 / −699.7698564 Eh → ordering still P2 < P3 < P1. GoodVibes − ORCA offsets are −0.8717 (P1), −0.6578 (P2), −1.0235 (P3) kcal/mol.
* The three gaps are therefore robust in *sign* and in the *P1 ≫ P2 ≈ P3* pattern; only the size of the P2/P3 gap (2.06 kcal/mol) is of the same order as the treatment-to-treatment spread (up to ~0.9 kcal/mol).

### 6.4 Balanced stoichiometry (component inventory)

`CATION + 2 MeOH → P + MeOH₂⁺` (reactants: one cyclopropenyl cation + two neutral methanol; products: one neutral isomer + one methyloxonium; the third methanol of the reaction mixture is not part of the balanced stoichiometry):

| | ΔE (electronic) / kcal/mol | ΔG (298.15 K, 1 M) / kcal/mol |
|---|---|---|
| → P1 | +8.959 | +20.744 |
| → P2 | **+0.336** | **+13.001** |
| → P3 | +2.551 | +15.061 |

Reactant sums: E = −816.0271577810 Eh, G = −815.8539309781 Eh. Product sums: P1 −816.0128803260 Eh / −815.8208735341 Eh; P2 −816.0266216080 Eh / −815.8332126760 Eh; P3 −816.0230923250 Eh / −815.8299290391 Eh. All three channels are endergonic as written, because the methyloxonium is charged and the acidic medium is not modelled; the *relative* ordering P2 < P3 < P1 is the transferable result.

---

## 7. Does formation preference match product stability? What redistribution is supported?

### 7.1 The two comparisons side by side

| | P1 | P2 | P3 |
|---|---|---|---|
| activation requirement (ΔE vs CATION + MeOH) | **+11.903** (worst) | +3.060 | **+2.067** (best) |
| neutral-product Gibbs energy relative to P2 | **+7.7429** (worst) | 0 | −2.0605 (best) |

* **P1 vs the rest — the two criteria agree.** P1 is simultaneously the hardest to form (8.84 kcal/mol above the P2 channel, 9.84 above the P3 channel) and the least stable neutral product (7.74 kcal/mol above P2, 5.68 above P3). Both considerations disfavour P1.
* **P2 vs P3 — the two criteria disagree.** The C–O16 channel that leads to P3 has the *lowest* computed profile maximum (2.067 vs 3.060 kcal/mol), but the neutral product P2 is the *more stable* one (2.06 kcal/mol below P3). The kinetic criterion points at P3; the thermodynamic criterion points at P2. Neither can be claimed to select between them at the confidence the model supports (the kinetic gap is 0.10–0.99 kcal/mol depending on the computational route/functional; the thermodynamic gap is 2.06 kcal/mol but is comparable to the thermochemical-treatment spread).

### 7.2 Direction of redistribution supported by the energies

The Gibbs energies fix the *direction* unambiguously:

* **P2 is the global minimum** of the three neutral products (P2 < P3 < P1).
* **P1 is the global maximum**, i.e. the least stable.
* Redistribution constants from the Gibbs energies at 298.15 K (RT = 0.00198720425864083 × 298.15 = **0.592485 kcal/mol**):

  | direction | ΔG / kcal/mol | K = exp(−ΔG/RT) | meaning |
  |---|---|---|---|
  | P2 → P3 | −2.0605 | **32.386** | the P2 side is favoured; P3 is the minor partner |
  | P1 → P2 | +7.7429 | **2.0 × 10⁻⁶** | P1 → P2 is strongly favoured |
  | P1 → P3 | +5.6824 | **6.8 × 10⁻⁵** | P1 → P3 is strongly favoured |

  An equilibrium of the three neutral isomers would therefore consist of **P2 with a minor P3 component and essentially no P1**.
* The same direction appears in the overall functionalisation energetics: the P2 channel is the least endothermic (ΔE = +0.336) and least endergonic (ΔG = +13.001) of the three.

**Therefore: the computed energies support redistribution of the neutral product mixture toward P2 and away from P1.**

### 7.3 What is *not* claimed

The redistribution constants above are **thermodynamic relations between the three neutral products**, computed from their Gibbs energies in the 1 M standard state. They are **not** exchange rates, **not** time courses, and **not** measured or computed equilibrium ratios of the reaction mixture. No isomerisation pathway between P1, P2 and P3 was computed, so the kinetic comparison in §7.1 describes *formation* competition, not redistribution kinetics. The acid concentration and proton activity of the MeOH/TMSCl medium are unspecified and are not modelled, so the populations of the charged states are conditional on the fixed proton inventory used here.

---

## 8. Validation summary

**Claimed minima** (convergence + vibrational + chemical-assignment evidence):

| state | converged | n imag | assignment verified by |
|---|---|---|---|
| P1 | yes (37 cycles) | 0 | O–C9 1.4132 Å, C5=C16 1.2969 Å, no O–H (nearest 2.04 Å) |
| P2 | yes (15 cycles) | 0 | O–C5 1.4180 Å, C9=C16 1.3068 Å, no O–H |
| P3 | yes (19 cycles) | 0 | O–C16 1.4169 Å, C9=C5 1.3108 Å, no O–H |
| CATION | yes (40 cycles) | 0 | ring closed, bonds 1.343/1.378/1.380 Å |
| OPEN_C | yes (43 cycles) | 0 | ring-opened allylic cation, 0.034 kcal/mol above CATION |
| MeOH, MeOH₂⁺, TMSCl, TMSOMe, silanol | yes | 0 | separate neutral/ionic minima |
| P2H | yes (39 cycles) | 1 (−29.98 cm⁻¹) | soft mode; C–O bond lost on relaxation |
| P3H | yes (32 cycles) | 1 (−1.61 cm⁻¹) | soft mode; C–O16 bond retained (1.619 Å) |
| **P1H** | **no** (75 cycles) | – | **no frequency block, no G**; C–O9 lost (3.071 Å) |

**Claimed pathways:** no transition state was located for any channel (see §4.3 and §9). The pathway claim is therefore supported by *relaxed-profile* evidence (complete 7-point profiles per channel with per-point convergence tables and constraint errors) and by *connectivity* evidence (per-point and per-frame assignment of which ring carbon the methanol oxygen binds to, plus the optimised-oxonium cross-checks of §5.6). The endpoints of the three channels were verified independently: the C5 profile minimum coincides with the optimised P2H oxonium to 0.09 kcal/mol, and the C16 profile minimum sits 1.19 kcal/mol below the optimised P3H oxonium with the bond retained.

**Retained failed attempts** (kept as evidence, not hidden):

| attempt | failure | consequence |
|---|---|---|
| 6 × stage-2 DFT scans (v1/v2) | ORCA `qcscan1.cpp` "Unknown error in GEOM block - check syntax!", exit 126 | DFT path stage replaced by the semi-empirical path stage |
| 3 × stage-2 DFT scans (v3) | `ERROR (SHARK): Failed to read input file (input.SHARKINP.tmp)`, "ORCA finished by error termination in PROPERTIES" | as above |
| `stage2_complex_c16_optfreq` | "ORCA finished by error termination in Startup", exit 1, 3 cycles | no C16 entrance-complex reference |
| stage-3 path builder | `missing_mapping_key 'd_O_CC5'` | fixed and resubmitted |
| stage-5 deck builder | `KeyError 'channels'` | fixed and resubmitted |
| stage-6 analysis v1 | `IndexError: list index out of range` — the ORCA `xyzscf.dat` frame counter is 1-based while the path frame list is 0-based | fixed with `frames[idx - 1]`; v5 is the job whose outputs are reported |
| one malformed submission | rejected by the toolbox before execution (`invalid_request`) | resubmitted with a corrected contract |
| S and SH frequency calculations | ORCA processes killed 2026-11-11 14:33 during the SCF-Hessian step; the job records still read "running" | no thermochemistry for S or SH; **both species were re-optimised without the frequency step** (`job_9a02f0ee6aa24ca59f752915c1bad36b`, `job_e95cf2498cef45dcad4c15544f9d43a4`), reproducing the same stationary points to 7.4 × 10⁻⁷ Å |

**Independent verification pass** (`code/verify_results.py`, job `job_dc8c6327b8c14d7ab08b33d1f443d24b`, `all_checks_passed = True`):

| check | result |
|---|---|
| reported numbers re-derived from the raw calculator outputs | 55 / 55, **0 mismatches** |
| staged archive members digest-verified (manifest + checksum list) | 184 / 184 |
| referenced geometries staged and present | 70 / 70 |
| geometries compared atom by atom with the producing ORCA log | 39 / 39 (max deviation ≤ 8.2 × 10⁻⁷ Å) |
| staged analysis copies byte-identical to the native job outputs | 37 / 37 |
| phase-1 replacement runs reproduce the killed runs | 2 / 2 (ΔE = 0.000 kcal/mol, Δgeometry ≤ 7.4 × 10⁻⁷ Å) |
| profile points holding the frozen distance and an intact ring | 21 / 21 (max constraint error 0.0007 Å) |
| non-converged profile points identified and disclosed | 2 / 2 (`c9_3_2`, `c16_2_9`) |
| schema shape and referential integrity (no dangling or unreferenced ids) | clean |

---

## 9. Unresolved / out of scope

1. **No transition states.** The reported activation energies are profile maxima; all three maxima sit at the innermost scanned distance (1.4 Å), so the absolute values are lower bounds on the Eyring barriers and the true TS lies at shorter C–O distance. Differences are computed on a common grid and are the more robust quantity.
2. **P2/P3 activation ordering is not resolved.** +0.993 (relaxed r2SCAN-3c), +0.812 (r2SCAN-3c single points), +0.100 kcal/mol (PBEh-3c single points).
3. **The P2/P3 product gap of 2.06 kcal/mol** is supported in sign by every treatment tested (GoodVibes, quasi-harmonic, SMD-CDS-shifted, ORCA thermochemistry) but is comparable to the ~0.9 kcal/mol treatment spread.
4. **P1H has no thermochemistry** (unconverged optimisation, no frequency block), so the three oxonium states cannot be compared on a common Gibbs-energy footing.
5. **Only P3H is a bound C–O oxonium** on this model; P1H and P2H dissociate to cation + MeOH. Whether this is real or a model artefact was not tested at a higher level or with a constrained search.
6. **The entrance complexes could not serve as an alternative reference** — C5 and C9 did not converge in 75 cycles (C5 E = −700.325417551 Eh, RMS grad 7.86e-5; C9 E = −700.327161731 Eh, RMS grad 1.10e-4), and the C16 complex aborted at ORCA startup, so its quoted energy (−700.208296011 Eh) is the unrelaxed seed and is not a physical quantity.
7. **Two profile points did not converge** (C9 at 3.2 Å; C16 at 2.9 Å); both were retained and used because they lie in the flat long-distance region, but they are the least converged values reported.
8. **The forward C16 semi-empirical path is contaminated** by basin switching; the reverse scan represents the P3 channel, and the contaminated forward profile is reported separately and excluded.
9. **No thermochemistry for S or SH** (the original frequency jobs were killed after their geometry optimisations converged), so the energetics of the ionisation of S to the cation are not quantified here. The scope of the study begins after S is prepared. Both species were re-optimised without the frequency step, so their optimised geometries and electronic energies are available and were confirmed to reproduce the killed runs to 7.4 × 10⁻⁷ Å, but they still have no thermochemistry.
10. **Acid concentration and proton activity are unspecified** in the inputs and are not modelled; the proton inventory is fixed by construction to cation + one MeOH.
11. **No interconversion pathway between P1, P2 and P3 was computed.** The redistribution constants are thermodynamic relations only — not exchange rates, not time courses, not equilibrium ratios.
12. **Conformers.** One MMFF94s-ranked conformer per isomer was optimised for the product free energies; no Boltzmann-weighted ensemble was applied. Products are treated as neutral monomers with continuum solvent only.
13. **Scope of the mechanism.** One acid-derived precursor (the ring-closed cyclopropenyl cation) was followed through the full path; OPEN_C was computed as an alternative (0.034 kcal/mol higher) but not propagated into a separate set of profiles, and no concerted siloxy-substitution mechanism without a free cation was explored. The pathway described is therefore an admissible model, not an established mechanism.

---

## 10. File index

| path | content |
|---|---|
| `report/results.json` | machine-readable results: models, states, metrics, claims, evidence, unresolved |
| `outputs/stage6_analysis.json` | full managed analysis payload (160 kB): profiles, connectivity, thermochemistry, constants |
| `outputs/stage6_profile_table.csv` | the 21 relaxed-profile points with energies, convergence, basin assignment |
| `outputs/stage6_activation_table.csv` | one row per channel: dE_act, barrier, well, xTB and single-point cross-checks |
| `outputs/geometry_manifest.json` | species models, atom mappings, identity verification against the supplied graphs |
| `outputs/stage4_connectivity.json` | per-frame basin diagnosis of all xTB scans |
| `outputs/stage5_job_map.json` | mapping of the 21 stage-5 jobs to (channel, frozen distance) |
| `outputs/goodvibes/*.json`, `*.dat` | GoodVibes thermochemistry for products and precursors |
| `outputs/execution_jobs/<job_id>/` | every native input, stdout, stderr and final geometry, one directory per managed job |
| `outputs/orca_decks8/`, `outputs/orca_outputs/s_reopt.out`, `sh_reopt.out`, `outputs/geometries/s_reopt.xyz`, `sh_reopt.xyz` | the two replacement phase-1 runs for S and SH |
| `outputs/verification_bundle/` | the staged evidence bundle: `verification_bundle.tar.gz` (184 raw files), `bundle_manifest.json` (per-file SHA-256 and size), `verification_bundle.sha256`, `inputs_manifest.json` |
| `outputs/verification_report.json`, `outputs/verification_summary.txt` | the independent verification output (`all_checks_passed = True`) |
| `code/stage6_analysis.py` | the managed analysis program that produced the tables and the payload |
| `code/verify_results.py` | the managed verification program that re-derived every reported number from the raw outputs |
| `code/build_verification_bundle.sh` | the file-management script that assembled the staged evidence bundle (no interpreter, no computation) |

Job ids for the 21 profile points, the 13 phase-1 species, the 3 entrance complexes, the 4 xTB scans, the 2 xTB references, the 8 single-point jobs and the 2 GoodVibes runs are listed in `report/results.json` under `evidence[]`.
