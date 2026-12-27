# case_12 — Mechanistic origin of the bicyclo[5.1.0]octane product from methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate under thioxanthone / 395 nm / DMSO

## 1. Direct answer

**Skeletal pathway.** The substrate → product transformation is a *triplet Norrish-type-I α-cleavage* of the ketone C–C bond, followed by a *5-exo-trig acyl-radical addition* to the terminal alkene carbon, followed by *cyclopropane ring closure*. Under the audited atom mapping the overall change is exactly one heavy-atom bond broken (C5–C18, the ketone bond), two bonds formed (C18–C8, C5–C7) and one bond order changed (C7=C8 from double to single), with all 19 heavy atoms conserved and the ring set going from {5, 6} to {3, 6, 7}. That is the supplied bicyclo[5.1.0]octane connectivity, and the "ring expansion" in the question is the net effect of opening the five-membered ring and closing a seven-membered ring while a new three-membered ring is created — not a single pericyclic step.

**Relative configuration.** Conditional on the two diastereomeric 1,3-diradical precursors INT13(cis) and INT13(trans), each built from the supplied product graph and each relaxed and scanned identically, **the cis diastereomer is predicted to be favoured in formation**. The cis ring-closure profile is strictly monotone and releases 33.14 kcal/mol with no interior maximum; the trans profile is non-monotone, releases only 8.36 kcal/mol and has an interior constrained maximum of 1.23 kcal/mol. This is a *conditional formation comparison at an explicitly defined local precursor*, not a product-stability statement and not a complete photophysical selectivity model.

**Reactive-state access — and an honest problem.** 395 nm light (3.1388 eV) is 0.371 eV above thioxanthone's vertical T1 (2.768 eV), so the sensitizer is excitable and its vertical S1–T1 gap is 0.779 eV. But on the computed numbers the substrate's vertical T1 (3.600 eV) and adiabatic T1 (3.1657 eV) both lie **above** the corresponding thioxanthone values (2.768 and 2.5135 eV): a simple Dexter transfer TXO(T1) + S(S0) → TXO(S0) + S(T1) is uphill by 0.832 eV (vertical) or 0.652 eV (adiabatic). So the calculations do **not** substantiate a straightforward triplet sensitization, and this is reported as the central unresolved tension rather than smoothed over. What the calculations *do* establish is that the substrate's S1 is ketone-localised (4.191 eV, −0.052 eV from the cyclopentanone S1 reference of 4.243 eV) while its T1 is styrene-localised (3.600 eV, −0.003 eV from the styrene T1 reference of 3.603 eV), so the low-lying manifold is near-degenerate between two chromophores and cannot be assigned by vertical energy matching alone.

**Connection between the two.** The species at the end of the computed acyl-radical addition is the same 1,3-diradical whose two diastereomers were used for the closure comparison, established by atom mapping plus geometry: at the addition endpoint C18–C8 = 1.5500 Å (formed bond), C5–C7 = 2.4965 Å (not yet a bond), C7–C8 = 1.4971 Å (already single), and the two atoms that must combine to close the three-membered ring are exactly the C5/C7 pair scanned. The configurational label is carried end to end by a signed face descriptor (+1.5495 Å² at the cis closure endpoint vs +1.547 Å² for the optimised cis product; −1.6691 vs −1.6282 for trans).

**Product stability is a separate quantity.** At conformer-matched minima the cis product is more stable than trans by 25.09 kcal/mol (electronic) and 25.40 kcal/mol (Gibbs, 298.15 K, 1 M). Same sign as the formation preference, but it is a thermodynamic property of the isolated products and cannot substitute for the formation comparison.

---

## 2. What was actually run

All numbers in this report come from managed jobs in `outputs/execution_jobs/`. Each is referenced by an `ev_*` id in `report/results.json`.

### 2.1 Native ORCA jobs (software `orca` 6.1.1, invoked as `orca <name>.inp`)

| job id | deck | type | charge/mult | outcome |
|---|---|---|---|---|
| `job_b1440ffde03e4be0966de5062113b778` | `td_txo.inp` | TD-DFT pilot at the MMFF TXO geometry | 0 / 1 | normal termination, 200 s; superseded by the S0-minimum run below |
| `job_e79e9c4e619a470ba8a022c603f58c94` | `probe_scan_index.inp` | 1-point probe of ORCA 0-based scan indexing | 0 / 1 | success; established `B 4 17` = atoms 5/18 |
| `job_b62e58610b6243d588fb3f7364552d94` | `a_txo_s0.inp` | Opt Freq, RKS | 0 / 1 | 69 modes, 0 imaginary, lowest 32.59 cm⁻¹ |
| `job_3f4c12d421104ac18bbd7017c167195b` | `b_txo_t1.inp` | Opt Freq, UKS | 0 / 3 | 69 modes, 0 imaginary, lowest 32.95 cm⁻¹, ⟨S²⟩ 2.0058–2.0065 |
| `job_0615ccb8a2534b61af685cc171d8d312` | `s0_ket.inp` | Opt Freq, RKS | 0 / 1 | 111 modes, 0 imaginary, lowest 24.11 cm⁻¹ |
| `job_0f1b96d8f115478bac7cfa98cb5017e7` | `c_sub_t1.inp` | Opt Freq, UKS | 0 / 3 | 111 modes, 0 imaginary, lowest 24.14 cm⁻¹ |
| `job_0e67b58e1ff64087a2866e5aaace39cc` | `d_int14_t1.inp` | Opt Freq, UKS | 0 / 3 | 111 modes, 0 imaginary, lowest 14.76 cm⁻¹ |
| `job_444fa02b7fd44c058b67e432162cdbca` | `n_int14_bs_singlet.inp` | Opt Freq, UKS `BrokenSym 1,1` | 0 / 1 | 111 modes, 0 imaginary, lowest 15.11 cm⁻¹ |
| `job_51c2e53db00c449f9980d72362f47405` | `e_pcis_s0.inp` | Opt Freq, RKS | 0 / 1 | 111 modes, 0 imaginary, lowest 44.36 cm⁻¹, hessian cross-check complete |
| `job_fccc24a55f3d4feca9ecd403e6f7b557` | `f_ptrans_s0.inp` | Opt Freq, RKS | 0 / 1 | 111 modes, 0 imaginary, lowest 26.67 cm⁻¹ |
| `job_f7faa6a23fa34bef8d10ad2639d97a86` | `n2_cis_conf1_opt.inp` | Opt (no Freq), RKS | 0 / 1 | success, electronic energy only |
| `job_2d4f820672a848e09b20ae3e7cb714ad` | `n4_trans_conf0_opt.inp` | Opt (no Freq), RKS | 0 / 1 | success, electronic energy only |
| `job_a687da7bebe54bcfb8b20950672ded7b` | `q_trans_conf0_freq.inp` | Freq at the conf0 geometry | 0 / 1 | 0 imaginary; E_el reproduced to 8.6e-10 Ha |
| `job_5f5389b715aa4c92adbbe13aa0d086cc` | `k_td_txo_opt.inp` | TD-DFT at TXO S0 | 0 / 1 | 10 singlets + 10 triplets |
| `job_d47e11449d4b4a558b887a15515c0d5a` | `l_td_substrate_s0.inp` | TD-DFT at substrate S0 | 0 / 1 | 10 singlets + 10 triplets |
| `job_539102477a984ff59260365f3e55ccb2` | `o_td_styrene.inp` | TD-DFT, styrene reference | 0 / 1 | success |
| `job_d6e1d79ed00544c3a81d18c46e6541df` | `p_td_cyclopentanone.inp` | TD-DFT, cyclopentanone reference | 0 / 1 | success |
| `job_7a1e47e8dfd642859137a42c81af5deb` | `i_t1_cleavage.inp` | relaxed scan C5–C18, 1.56→3.10 Å, 9 pts | 0 / 3 | 9/9 converged |
| `job_7d80db916f244d68b2ea856bc679284f` | `m_acyl_addition_t1.inp` | relaxed scan C18–C8, 5.05→1.55 Å, 12 pts | 0 / 3 | 12/12 converged |
| `job_d254f9d945854a48a5fedad8fa492ca5` | `g_cis_closure.inp` | relaxed scan C5–C7, 2.60→1.56 Å, 8 pts, BS singlet | 0 / 1 | 8/8 converged |
| `job_2e921bc2ed814f39b933f6653e012336` | `h_trans_closure.inp` | relaxed scan C5–C7, 2.60→1.56 Å, 8 pts, BS singlet | 0 / 1 | 8/8 converged |

### 2.2 Managed analysis programs (runtime `general-modern-openmpi5`, all via `submit_analysis_program`)

| job id | script | output |
|---|---|---|
| `job_c60d65972e9a4d4484b998285c91d5d2` | `code/build_structures.py` | structure xyz files |
| `job_aa8d7c83e3b24adcb7a4e6486b3b9a7c` | `code/build_product_conformers.py` | MMFF conformers of both diastereomers |
| `job_663d2c1d983d45f19c6607fa7b98df35` | `code/build_fragment_models.py` | styrene / cyclopentanone geometries |
| `job_7354e17890cd40708eae44ae18514bf2` | `code/diagnose_failed_opts.py` | diagnosis of the two exit-64 optimisations |
| `job_8347e3e3543946538c9487c5d509c01b` | `code/audit_states.py` | `state_audit.json` — every log audited for termination, convergence, charge/multiplicity, frequency counts |
| `job_2e6f070b9b084b72a2b8e0337bba7788` | `code/extract_td_fragments.py` | vertical S1/T1 energies of TXO, substrate, styrene, cyclopentanone |
| `job_9f7b0dafaf15405c89fed7e5aefa692a` | `code/extract_energies_stage1.py` | stage-1 energies (TXO S0/T1) |
| `job_9a03bac70c5e4c7594896ba2d8d3150d` | `code/extract_energies_stage2.py` | stage-2 energies |
| `job_faf842185a8147ceb925c4ca06915cfb` | `code/extract_energies_stage2d.py` | stage-2d energies (substrate T1, INT14 T1) |
| `job_6cb6754352694d9dab751d64fe57009e` | `code/extract_energies_stage3.py` | 5 logs + 4 scan `.dat` files parsed |
| `job_8ff9ce13fdd94db8a7ae09075b1aa220`, `job_9ffbbce8da5d481fac9c056a74c7d413`, `job_e5c9a357041a4363b6bb3f2be6cafc09` | `code/extract_conformer_check*.py` | matched cis/trans conformer comparison (v1 faithful, v2 extended, v3 with Gibbs) |
| `job_c21262e6d2ef44d49c4ddeb3053ffa0e`, `job_6ac218aa99174baeae34b3976d6a8390`, `job_b675c182158848a3911f769d314209b6` | `code/geometry_diagnostics.py` (v1→v3) | bond distances, dihedral, signed face descriptors for 15 geometries |
| `job_f05d32c7ba2b48f088f16bde17866baf` | `code/aggregate_metrics.py` | `outputs/metrics.json` — all 64 reported metrics |
| `job_46aa41cc4bf340869816489c4a12e3fe`, `job_0bbb2d55e61e451580d94de5fe8aba71` | `code/check_consistency.py` (v1→v2) | referential-integrity audit of `report/results.json`: id uniqueness, dangling claim→metric / claim→evidence / metric→evidence / state→evidence links, and schema-shape checks |

Of the 47 managed jobs in total, **26 are native ORCA runs (21 successful, 5 failed) and 21 are analysis programs (19 successful, 2 failed)**; the 7 failures are retained in §9. The `v1`/`v2`/`v3` rows are successive refinements of the same extraction, retained rather than overwritten; the report quotes only the final (`v3`) results. All analysis programs declared their inputs through `JobContext`; the ones inspected in detail report `job_context_compliance.status == "compliant"`.

### 2.3 Methods

- **Geometry, frequencies, thermochemistry, all scan points:** r2SCAN-3c composite (ORCA 6.1.1) with CPCM(DMSO), `TightSCF`, `Opt TightOpt`, `Opt Freq` where thermochemistry is needed. Closed-shell singlets RKS; triplets UKS multiplicity 3; diradical singlets UKS multiplicity 1 with `%scf BrokenSym 1,1`. `%pal nprocs 6`, `%maxcore 2400` (the substrate S0 pilot used 4 procs / 4000 MB).
- **Thermochemistry:** 298.15 K, ideal gas at 1 atm with 1 M standard state, Grimme QRRHO entropy with a 100 cm⁻¹ reference frequency. All Gibbs values include zero-point energy; all "electronic" values do not.
- **Electronic states:** vertical linear-response TD-DFT, PBE0/def2-TZVP, CPCM(DMSO), `%tddft NRoots 10 / Triplets true`, evaluated at the r2SCAN-3c S0 minimum of each species. T1 is state 11 in the interleaved block.
- **Paths:** relaxed (constrained) scans at fixed interatomic distance using ORCA `%geom Scan B i j`, where **the atom indices are 0-based**: `B 4 17` = atoms 5/18 = C5–C18; `B 17 7` = atoms 18/8 = C18–C8; `B 4 11` = atoms 5/12 = C5–C7. Every other coordinate was relaxed at each point.
- **Two atom orderings, never mixed.** "S" (substrate) ordering is used for `s0_ket`, `c_sub_t1`, `d_int14_t1`, `n_int14_bs_singlet` and the addition scan. "P" (product) ordering is used for every product optimisation and both INT13 closure scans. The mapping is `{1:1, 2:2, 3:3, 4:4, 5:5, 6:19, 7:12, 8:11, 9:13, 10:14, 11:15, 12:16, 13:17, 14:18, 15:6, 16:7, 17:8, 18:9, 19:10}` and is applied explicitly in `code/geometry_diagnostics.py`.
- **Units:** 1 Ha = 627.5094740631 kcal/mol = 27.211386245988 eV.

### 2.4 Declared simplifications

1. One explicit conformer per state; the substrate comes from a single MMFF conformer; no Boltzmann averaging. Only the two products got a (one-alternative-each) conformer screen.
2. Implicit CPCM(DMSO) only — no explicit DMSO, no counterions, no concentration effects beyond the 1 M standard state.
3. No true transition state was located anywhere. Every "barrier" is the highest constrained-optimisation energy on a one-coordinate scan, quoted relative to min(first point, lowest point). A monotone descent therefore yields 0.0 kcal/mol *by construction*, and that value is a lower bound on any true barrier.
4. The α-cleavage scan started from the substrate **S0 geometry placed on the triplet surface**, so its absolute energies are offset; only the shape of the profile is used, plus the clean relaxed-minimum comparison INT14(T1) vs substrate(T1).
5. Broken-symmetry singlets are not spin eigenfunctions; ⟨S²⟩ is reported and no spin projection or correction is applied.
6. No spin–orbit coupling, no ISC rate, no TTET rate, no excited-state dynamics, no surface hopping.
7. TD-DFT is vertical only; no substrate S1/T1 geometry relaxation.
8. r2SCAN-3c for energetics (a composite meta-GGA with a double-zeta basis); PBE0 for excitations. No basis extrapolation, no multireference treatment, no functional screening.
9. Alternative mechanisms (6-endo-trig addition, H-atom transfer, Paternò–Büchi oxetane, intermolecular coupling, ionic routes) were excluded only on the basis of the supplied product connectivity, not by computed competing profiles.

---

## 3. Result 1 — Access to the reactive state under thioxanthone / 395 nm

### 3.1 Definitions used

Two distinct kinds of "electronic-state energy" appear here and they are never mixed:

- **Vertical** excitation energy: E(state at the S0 equilibrium geometry) − E(S0 at that geometry), from linear-response TD-DFT at the r2SCAN-3c S0 minimum. This is a Franck–Condon quantity and is systematically above the relaxed value.
- **Adiabatic** energy: E_el(relaxed minimum of the state) − E_el(relaxed S0 minimum), from two separate r2SCAN-3c geometry optimisations. No zero-point correction.

### 3.2 The arithmetic

Photon: λ = 395 nm ⇒ E = hc/λ = 1239.84198 eV·nm / 395 nm = **3.1388 eV**.

Thioxanthone:

- vertical T1 = **2.768 eV** (state 11, f = 0.1017, 22322.8 cm⁻¹ = 447.97 nm)
- vertical S1 = **3.547 eV** (root 1, f = 0.1303, 28608.1 cm⁻¹ = 349.55 nm)
- vertical S1 − T1 gap = 3.547 − 2.768 = **0.779 eV** — the separation ISC must bridge
- adiabatic T1 = [−973.414353688438 − (−973.506723892596)] Ha × 627.5094740631 = 57.9632 kcal/mol = **2.5135 eV**
- photon − vertical T1 = 2.768 − 3.1388 = **−0.3708 eV**: the 395 nm photon carries 0.371 eV more than the vertical T1 energy, so T1 is reachable and the excess is dissipated.

Substrate:

- vertical T1 = **3.600 eV** (state 11, f = 0.1323, 29035.3 cm⁻¹ = 344.41 nm)
- vertical S1 = **4.191 eV** (root 1, f = 0.1540, 33800.9 cm⁻¹ = 295.85 nm)
- vertical S1 − T1 = **0.591 eV**
- adiabatic T1 = [−845.936352782579 − (−846.052691831926)] Ha × 627.5094740631 = 73.0039 kcal/mol = **3.1657 eV**

Triplet–triplet transfer driving force, defined as E(T1, substrate) − E(T1, TXO):

- adiabatic: 3.1657 − 2.5135 = **−0.6522 eV**
- vertical: 3.600 − 2.768 = **−0.8320 eV**

Both are negative, i.e. the substrate triplet sits **above** the sensitizer triplet, so Dexter transfer from TXO(T1) is uphill by 0.65–0.83 eV.

### 3.3 State character by fragment reference

Two fragment models were computed with the identical TD-DFT protocol:

| reference | S1 (eV) | T1 (eV) |
|---|---|---|
| styrene `CC(=C)c1ccccc1` (phenyl/alkene) | 5.119 | 3.603 |
| cyclopentanone `O=C1CCCC1` (ketone) | 4.243 | 3.681 |
| **substrate** | **4.191** | **3.600** |

Differences (substrate minus reference):

- T1 − styrene T1 = 3.600 − 3.603 = **−0.003 eV**
- T1 − cyclopentanone T1 = 3.600 − 3.681 = **−0.081 eV**
- S1 − cyclopentanone S1 = 4.191 − 4.243 = **−0.052 eV**
- S1 − styrene S1 = 4.191 − 5.119 = **−0.928 eV**

Reading: the substrate **S1 is ketone-localised** (match to cyclopentanone within 0.05 eV; 0.93 eV away from the styrene S1), while the substrate **T1 matches both T1 references almost equally** (−0.003 and −0.081 eV). The T1 assignment is therefore *not resolved* by energy matching — the two chromophores give near-degenerate T1 energies in this molecule, and a 0.2–0.3 eV functional uncertainty spans the whole difference.

### 3.4 What this does and does not establish

**Established:** the sensitizer absorbs 395 nm, has a 0.78 eV S1–T1 gap, and its T1 is 0.37 eV below the photon energy. The substrate has a low-lying ketone-localised S1 and a near-degenerate T1 region.

**Not established:** that TXO(T1) actually transfers triplet energy to the substrate. On these numbers the transfer is uphill. Three readings are compatible with the data and none is decided here: (i) the computed T1 ordering is wrong at the 0.6–0.8 eV level, which is larger than the expected functional error but not impossible for a styrene-like triplet; (ii) the operative channel is not Dexter TTET from relaxed TXO(T1) but something else — an exciplex, singlet quenching, or transfer from a vibrationally hot TXO(T1); (iii) the substrate's *vertical* triplet region at the TXO geometry differs from the vertical value at its own S0 minimum. **No spin–orbit coupling, ISC rate or transfer rate was computed**, so this report claims only the energy gaps, as required, and flags the tension in `unresolved`.

**Supporting evidence:** `ev_td_txo`, `ev_td_sub`, `ev_td_styrene`, `ev_td_cyclopentanone`, `ev_td_frag`, `ev_txo_s0`, `ev_txo_t1`, `ev_sub_s0`, `ev_sub_t1`, `ev_metrics_aggregate`.

---

## 4. Result 2 — Bond formation, cleavage and ring expansion

### 4.1 The connectivity change, audited

Comparing the supplied substrate connectivity with the supplied product connectivity under the audited atom mapping (RDKit, `ev_state_audit`):

- bonds broken: **1** — C5–C18, the ketone C–C bond
- bonds formed: **2** — C18–C8 (acyl carbon to the terminal CH₂ of the 2-phenylallyl arm) and C5–C7 (the cyclopropane-closing bond)
- bond orders changed: **1** — C7=C8 from 2 to 1
- heavy atoms conserved: **19**
- rings: {5-membered, phenyl} → {3-membered C5–C6–C7, phenyl, 7-membered C5–C15–C16–C17–C18–C8–C7}; ring count +1

These counts are `m_n_scissions_per_turnover` = 1.0, `m_n_formations_per_turnover` = 2.0, `m_n_ring_count_change` = 1.0. The "ring expansion" is therefore the *net* result: the five-membered ring is opened at C5–C18 and a seven-membered ring is closed through the new C18–C8 bond, while a new three-membered ring forms on C5/C6/C7.

### 4.2 Proposed sequence, step by step, with numbers

**Step 1 — triplet α-cleavage (Norrish type I).**

C5–C18 goes from **1.5547 Å** in the substrate S0 minimum to **3.1914 Å** in the relaxed INT14 triplet minimum. INT14 is an acyl/alkyl 1,4-diradical: the acyl radical sits on C18, the carbon radical on C5.

- `m_INT14_T1_vs_sub_T1` = [−845.951290919158 − (−845.936352782579)] × 627.5094740631 = **−9.3738 kcal/mol** — the relaxed diradical lies 9.37 kcal/mol *below* the relaxed substrate T1 it forms from, so once the triplet is on the substrate, α-cleavage is thermodynamically downhill.
- The constrained scan along C5–C18 (1.560 → 3.100 Å, 9 points, all converged) rises monotonically to +44.17 kcal/mol at 2.5225 Å and then falls back to +26.82 kcal/mol at 3.100 Å (`m_cleavage_net_rise` = +26.8226, `m_cleavage_monotone_rising` = 1, `m_cleavage_barrier_lower_bound` = 16.1297 measured across the interior maximum). **This scan was launched from the S0 geometry on the T1 surface**, so its absolute energies carry an S0→T1 offset; the interior maximum is a *shape descriptor of the scanned coordinate*, not a rate-determining barrier. The meaningful thermodynamic statement is the −9.37 kcal/mol relaxed comparison.
- Spin state at INT14: the broken-symmetry open-shell singlet at the same geometry lies **+0.1187 kcal/mol (0.0051 eV)** above the triplet (`m_INT14_S1_minus_T1`). The two are essentially degenerate, so after the triplet has done the bond-breaking work, the downstream chemistry can proceed on the singlet surface without a further spin change. `m_INT14_G_hartree` = −845.6967 Ha and `m_INT14_S0_G_vs_S` = **+59.5032 kcal/mol**: the diradical is 59.5 kcal/mol above the closed-shell substrate in Gibbs energy, i.e. thermally inaccessible — the photochemical step is mandatory.

**Step 2 — 5-exo-trig acyl-radical addition.**

The acyl radical at C18 attacks the terminal alkene carbon C8; C18–C8 goes from 5.0188 Å in INT14 to **1.5500 Å** at the scan endpoint (12 points, all converged).

- `m_addition_net_drop` = +28.8739 kcal/mol released. Full trace (relative to the first point): 0, −0.04, −0.18, −0.38, −0.72, −1.09, −1.51, −2.17, −2.84, +1.23, +15.43, +28.87.
- `m_addition_interior_barrier` = **4.0627 kcal/mol**, measured across the interior maximum at C18–C8 = 2.5045 Å; `m_addition_first_half_cost` = 2.8351 kcal/mol is the highest point on the whole profile relative to the first point. The step is therefore cheap on the triplet surface — the two radical centres attract over the whole range — and strongly exothermic.
- At the endpoint: C18–C8 = 1.5500 Å (bonded), **C5–C7 = 2.4965 Å (not bonded)**, C7–C8 = 1.4971 Å (already a single bond). That is a 1,3-diradical with the radical centres at C5 and C7 — INT13.

**Step 3 — cyclopropane closure.**

C5–C7 goes from 2.60 Å to 1.56 Å on the broken-symmetry singlet surface; see §5 for the two diastereomeric profiles. In the optimised cis product the closed bond is **C5–C7 = 1.5393 Å** and the former double bond is **C7–C8 = 1.5366 Å** (from 1.3386 Å in the substrate), confirming the 2 → 1 bond-order change geometrically as well as topologically.

### 4.3 Electronic states along the sequence

The whole skeletal sequence runs on the **triplet** surface through steps 1 and 2 (both scans were UKS multiplicity 3), and the closure was run on the **broken-symmetry singlet**. The justification for switching surfaces without penalty is `m_INT14_S1_minus_T1` = 0.12 kcal/mol at the INT14 geometry: the triplet and open-shell singlet are degenerate there. No crossing point between the two surfaces was located, so the *location* of the surface change is not computed — only its energetic plausibility.

### 4.4 Barrierless/cheap assignments and their references

Two steps are described as effectively unactivated, and both are supported by an explicit computed profile rather than asserted:

- The addition barrier of 4.06 kcal/mol is the largest interior maximum of the 12-point C18–C8 profile, referenced to the INT14 relaxed minimum (first scan point, C18–C8 = 5.05 Å).
- The cis closure barrier is 0.0 kcal/mol, but this is a *monotone-scan lower bound* by construction, referenced to the first cis scan point at C5–C7 = 2.60 Å. It is not a claim that the true barrier vanishes; the trans profile on the same protocol does show a 1.23 kcal/mol interior maximum, which demonstrates that the protocol *can* resolve a barrier when one exists.

### 4.5 Method sensitivity and near-degeneracies

- The T1 region of the substrate is near-degenerate between ketone and styrene localisation (0.003 vs 0.081 eV from the two references). Any conclusion that depends on which chromophore carries T1 is method-sensitive at the 0.2–0.3 eV level of hybrid-functional state ordering.
- The S1–T1 gaps (0.779 eV for TXO, 0.591 eV for the substrate) are large enough to be robust to functional choice, but the *absolute* triplet energies feeding the transfer argument are not.
- The INT14 singlet–triplet gap of 0.12 kcal/mol is far below any DFT error bar, so the correct statement is "degenerate within the method", not "the singlet is 0.12 kcal/mol higher". No spin projection was applied to the broken-symmetry solution.

**Supporting evidence:** `ev_state_audit`, `ev_int14_t1`, `ev_int14_bs`, `ev_cleavage_scan`, `ev_addition_scan`, `ev_geom_diag`, `ev_sub_s0`, `ev_sub_t1`, `ev_metrics_aggregate`.

---

## 5. Result 3 — cis versus trans: the conditional formation comparison

### 5.1 The comparison is explicitly defined

The quantity compared is **ring closure of a 1,3-diradical (INT13) to the cyclopropane**, for each of the two diastereomeric INT13 configurations:

- defined local precursor, cis: the 1,3-diradical in product (P) atom ordering with the ester and phenyl substituents on the **same** face of the C5/C6/C7 plane (plane-signed ester −1.230 Å, phenyl −1.138 Å at the first scan point)
- defined local precursor, trans: the same diradical with the substituents on **opposite** faces (ester +0.980 Å, phenyl −1.101 Å)
- identical protocol: r2SCAN-3c/CPCM(DMSO), UKS multiplicity 1 with `%scf BrokenSym 1,1`, `%geom Scan B 4 11 = 2.60, 1.56, 8` — the same coordinate, the same 8-point grid, the same direction, both 8/8 converged.

Both diastereomers of INT13 were built from the supplied product graph, so this is a *conditional* comparison: "if the system is in INT13(cis) versus INT13(trans), which closes more easily and to what?"

### 5.2 The two profiles

Energies relative to each profile's own first point (C5–C7 = 2.60 Å), in kcal/mol:

| C5–C7 (Å) | cis E − E_start | trans E − E_start |
|---|---|---|
| 2.6000 | 0.00 | 0.00 |
| 2.4514 | −3.17 | −1.93 |
| 2.3029 | −5.46 | −1.49 |
| 2.1543 | −8.90 | **−0.27** ← interior maximum |
| 2.0057 | −13.07 | −1.20 |
| 1.8571 | −20.85 | −3.38 |
| 1.7086 | −28.47 | −6.69 |
| 1.5600 | **−33.14** | **−8.36** |

Derived quantities:

- `m_cis_closure_net_drop` = **+33.1429 kcal/mol** released; `m_cis_closure_interior_barrier` = **0.0** (strictly monotone non-increasing, 0 interior maxima).
- `m_trans_closure_net_drop` = **+8.3593 kcal/mol** released; `m_trans_closure_interior_barrier` = **1.2276 kcal/mol**, computed as −0.2664 − (−1.4940), i.e. the local maximum at 2.1543 Å measured above its lower neighbour at 2.3029 Å.
- `m_closure_barrier_trans_minus_cis` = 1.2276 − 0.0 = **1.2276 kcal/mol**. Because the cis value is a monotone-scan lower bound, this is a **lower bound** on the kinetic preference for cis.
- `m_cis_closure_endpoint_vs_Pcis` = E(cis endpoint) − E(optimised P_cis) = [−846.0469020545 − (−846.047055879556)] × 627.5095 = **+0.0965 kcal/mol**: the cis closure terminates essentially *at* the cis product minimum.
- `m_trans_closure_endpoint_vs_Ptrans` = E(trans endpoint) − E(reported P_trans) = [−846.01016386 − (−846.00303348869)] × 627.5095 = **−4.4744 kcal/mol**: the trans closure terminates 4.47 kcal/mol *below* the trans structure that was originally optimised, i.e. it finds a lower-lying trans conformer.

### 5.3 Prediction: **cis is favoured in formation**

Three independent features of the same matched protocol point the same way:

1. **Kinetics along the scanned coordinate.** The cis closure is barrier-free along C5–C7 and monotone; the trans closure must pass an interior maximum of 1.2276 kcal/mol. Difference ≥ 1.23 kcal/mol in favour of cis. (Caveat: that trans maximum still lies 0.27 kcal/mol *below* the trans starting point, so neither profile is blocked relative to its own precursor; the difference is a shape difference, not a switch between allowed and forbidden.)
2. **Exothermicity of the closure step.** 33.14 vs 8.36 kcal/mol released — a 24.78 kcal/mol larger driving force for cis.
3. **Where each channel deposits the system.** The trans endpoint lies 23.05 kcal/mol above the cis endpoint, obtained as `m_Ptrans_int13_trans_end_minus_Pcis_el` − `m_cis_closure_endpoint_vs_Pcis` = 23.1501 − 0.0965. This third point is partly *thermodynamic*, and is reported as consistency, not as the formation criterion.

A useful arithmetic identity checks the whole set: the trans first point is 1.73 kcal/mol **below** the cis first point ([−845.99684250 − (−845.99408542)] Ha = −1.7299 kcal/mol), so
−1.7299 + 33.1429 − 8.3593 = **+23.0537 kcal/mol**, the endpoint difference above. The trans precursor is the *more* stable of the two diradicals, and cis still wins on closure — the preference is decided by the closure energetics, not by the precursor energies.

### 5.4 What this prediction is not

- It is **not** a product-stability statement (see §6, which is a separate, larger number of the same sign).
- It is **not** a rate ratio or a diastereomeric excess. No barrier was located, no rate constant computed, no Eyring analysis performed.
- It is **not** a complete photophysical selectivity model: it starts at INT13 and says nothing about the photon, the sensitizer, or the branching that produced INT13.
- It is conditional on the INT13 configuration. The factors that decide *which* INT13 forms are outside this comparison — see §7.2, where the computed addition trajectory actually lands on a **trans-like** INT13 geometry.

**Supporting evidence:** `ev_cis_closure_scan`, `ev_trans_closure_scan`, `ev_p_cis`, `ev_p_trans`, `ev_geom_diag`, `ev_metrics_aggregate`.

---

## 6. Product stability — a separate, explicitly not-substituted quantity

All values are r2SCAN-3c/CPCM(DMSO), trans minus cis, against the single cis reference `st_p_cis_s0` (E_el = −846.047055879556 Ha).

| trans structure | E_el (Ha) | ΔE_el vs P_cis (kcal/mol) |
|---|---|---|
| `st_p_trans_s0` (originally optimised) | −846.00303348869 | **+27.6245** |
| `st_p_int13_trans_end` (closure endpoint) | −846.010163858135 | **+23.1501** |
| `st_p_trans_conf0` (alternative MMFF conformer) | −846.007072429781 | **+25.09** |

- `m_Ptrans_trans_spread_el` = 27.6245 − 23.1501 = **+4.4744 kcal/mol** spread over the three trans structures.
- Conformer screening: the cis alternative `st_p_cis_conf1` lies **+3.0315 kcal/mol** above the reported cis (so the reported cis is the lower screened cis), while `st_p_trans_conf0` lies **−2.5345 kcal/mol** below the reported trans (so the reported trans was *not* the lowest screened trans).
- `m_Ptrans_minus_Pcis_el_matched` = **+25.09 kcal/mol** (electronic) and `m_Ptrans_minus_Pcis_G_matched` = [−845.74237275 − (−845.78285505)] × 627.5095 = **+25.403 kcal/mol** (Gibbs, 298.15 K, 1 M, QRRHO with 100 cm⁻¹ reference). The Gibbs and electronic values differ by only 0.31 kcal/mol, so the preference is neither a thermal nor an entropic artefact.
- Audit chain: `m_Ptrans_minus_Pcis_el_reported` = +27.6245 and `m_Ptrans_minus_Pcis_G_reported` = [−845.73906087 − (−845.78285505)] × 627.5095 = **+27.4813 kcal/mol** — the single-conformer numbers, retained even though superseded.
- Validity check: `m_El_consistency_conf0_vs_freq` = −846.007072430646 − (−846.007072429781) = **−8.65 × 10⁻¹⁰ Ha**, i.e. the frequency job ran at exactly the conf0 geometry, which validates attaching its Gibbs energy to that conformer.

**Meaning.** cis is thermodynamically more stable than trans by ~25 kcal/mol. This is the same sign as the formation prediction, which is reassuring but *not* evidence for it: product stability describes the isolated products after the reaction is over, whereas the formation comparison of §5 describes which closure is easier starting from INT13. Neither can stand in for the other, and the fact that they agree must not be presented as one confirming the other.

**Supporting evidence:** `ev_p_cis`, `ev_p_trans`, `ev_p_cis_conf1`, `ev_p_trans_conf0`, `ev_p_trans_conf0_freq`, `ev_conformer_check`, `ev_geom_diag`, `ev_metrics_aggregate`.

---

## 7. Result 4 — Connecting the selectivity precursor to the skeletal pathway, and the contraries

### 7.1 The connection, established by atom mapping and geometry

The two computations live in different halves of the pathway and in different atom orderings, so the connection cannot be an unbroken trajectory. It is established on three independent grounds:

**(a) Atom identity.** The addition scan was run in the substrate (S) ordering and ends at a structure in which C18–C8 is formed, C5–C7 is not, and C7–C8 is a single bond — the 1,3-diradical INT13. The closure scans were run in the product (P) ordering, starting from geometries built from the supplied product graph. The S→P map `{5:5, 6:19, 7:12, 8:11, 9:13, …}` maps the three atoms that define the ring (C5, C7, C8) and the two substituent-defining atoms (ester carbonyl C3, phenyl ipso C9) onto the same physical atoms in both files; `code/geometry_diagnostics.py` applies this map explicitly and reports both orderings side by side (`ev_geom_diag`).

**(b) The two centres that must combine are the ones scanned.** At the addition endpoint, C5–C7 = **2.4965 Å** — not a bond, and exactly the pair whose distance is the closure scan coordinate (2.60 → 1.56 Å). The closure scan therefore starts where the addition leaves off, within 0.10 Å of the addition endpoint's C5–C7 separation.

**(c) The configuration is carried by a consistent descriptor.** The signed face descriptor (product of the signed out-of-plane distances of C3 and C9 from the C5/C6/C7 plane; positive = same face = cis, negative = opposite = trans) is stable end to end:

| structure | descriptor (Å²) | label |
|---|---|---|
| cis closure endpoint (`st_int13_cis_end`) | **+1.5495** (−1.268 × −1.222) | cis |
| optimised cis product (`st_p_cis_s0`) | **+1.5470** (−1.268 × −1.220) | cis |
| trans closure endpoint (`st_int13_trans_end`) | **−1.6691** (+1.281 × −1.303) | trans |
| optimised trans product (`st_p_trans_s0`) | **−1.6282** (+1.312 × −1.241) | trans |

The closure trajectories land on descriptors matching their product, to within 0.04 Å². The descriptor is also the independent geometric proof that the two supplied candidate structures really *are* the two requested diastereomers, rather than two conformers of one.

### 7.2 Contrary evidence, stated rather than suppressed

**(i) The computed addition trajectory does not deliver the cis precursor.** The addition endpoint reached from the S-ordered INT14 diradical has plane-signed distances of **+0.955 Å (ester)** and **−1.099 Å (phenyl)** — opposite signs, i.e. a **trans-like** INT13. Taken at face value, the single addition trajectory computed here produces the precursor that closes to the *minor* diastereomer. This is a genuine contradiction with the naive expectation that "cis precursor → cis product → cis is favoured", and it is not resolved by any calculation performed here.

The reconciliation offered is structural, not numerical: the configurational label of INT13 is *not* determined at the moment C18–C8 forms, because the newly formed C7–C8 single bond can rotate, and the C18–C8 bond can rotate too. The two INT13 diastereomers are conformers of one diradical, interconvertible by torsion about C7–C18 / C8–C18. **That torsional interconversion was never scanned**, so the branching ratio between the two INT13 configurations is unknown. What *is* quantified is the downstream consequence: *given* a configuration, cis closes more easily by ≥1.23 kcal/mol and releases 24.78 kcal/mol more energy. So the defensible claim is layered: the closure step favours cis, and the configuration-setting step (torsion, or the face selectivity of the addition itself) is where the real selectivity decision lies and is not computed.

**(ii) The triplet transfer is uphill.** §3.2 gives −0.65 to −0.83 eV. This is contrary to a simple Dexter picture and is left in `unresolved`.

**(iii) The trans reference energy is not settled.** The trans closure finds a structure 4.47 kcal/mol below the originally optimised trans minimum (§5.2, §6), so trans-side absolute numbers carry a few kcal/mol of conformer uncertainty. No choice of trans reference within that spread changes any sign in this report.

**(iv) The trans precursor is the more stable diradical.** The trans INT13 first point lies 1.73 kcal/mol below the cis one. So the cis preference is *not* inherited from precursor stability; it comes entirely from the closure energetics. This is a contrary observation in the sense that a simple "more stable intermediate → more product" heuristic would predict trans.

### 7.3 The layered answer, and what each layer is allowed to claim

| layer | quantity | computed? | claim |
|---|---|---|---|
| photon absorption by TXO | 3.1388 vs 2.768 eV vertical T1 | yes | TXO T1 is reachable; 0.371 eV excess |
| triplet transfer TXO→S | −0.652 (adiab) / −0.832 (vert) eV | yes | **uphill; not demonstrated** |
| reactive excited state of S | S1 4.191 vs cyclopentanone 4.243 eV | yes | ketone-localised S1; T1 ambiguous |
| α-cleavage S(T1)→INT14 | −9.3738 kcal/mol relaxed | yes | downhill once the triplet is on S |
| acyl-radical addition INT14→INT13 | −28.8739 kcal/mol, 4.06 interior max | yes | cheap, strongly exothermic |
| which INT13 configuration forms | — | **no** | **undetermined** |
| closure INT13→product | cis −33.14 vs trans −8.36; barrier diff ≥1.23 | yes | **cis favoured for a given configuration** |
| product stability | trans +25.09 (el) / +25.40 (G) vs cis | yes | cis more stable; separate quantity |

### 7.4 Declared scope boundary

A complete photophysical network — absorption cross-section, ISC quantum yield, TTET rate with diffusion and spin statistics, triplet lifetime and quenching, cage escape, and the torsional dynamics that set the INT13 configuration — is **out of scope** and was not attempted. What is delivered is: the computed state energies and gaps, a geometry-verified skeletal mechanism with computed intermediate and profile energies, a matched conditional cis/trans formation comparison, and an explicit statement of where that comparison stops being predictive.

**Supporting evidence:** `ev_addition_scan`, `ev_cis_closure_scan`, `ev_trans_closure_scan`, `ev_geom_diag`, `ev_p_cis`, `ev_p_trans`, `ev_p_trans_conf0`, `ev_state_audit`, `ev_td_txo`, `ev_td_sub`, `ev_metrics_aggregate`.

---

## 8. Validation evidence

### 8.1 Minima

Every species quoted as a minimum was geometry-optimised with `Opt TightOpt` and then characterised by numerical frequencies at the same level:

| species | job | modes | imaginary | lowest real mode |
|---|---|---|---|---|
| TXO S0 | `job_b62e58610b6243d588fb3f7364552d94` | 69 | 0 | 32.59 cm⁻¹ |
| TXO T1 | `job_3f4c12d421104ac18bbd7017c167195b` | 69 | 0 | 32.95 cm⁻¹ |
| substrate S0 | `job_0615ccb8a2534b61af685cc171d8d312` | 111 | 0 | 24.11 cm⁻¹ |
| substrate T1 | `job_0f1b96d8f115478bac7cfa98cb5017e7` | 111 | 0 | 24.14 cm⁻¹ |
| INT14 T1 | `job_0e67b58e1ff64087a2866e5aaace39cc` | 111 | 0 | 14.76 cm⁻¹ |
| INT14 BS singlet | `job_444fa02b7fd44c058b67e432162cdbca` | 111 | 0 | 15.11 cm⁻¹ |
| P_cis | `job_51c2e53db00c449f9980d72362f47405` | 111 | 0 | 44.36 cm⁻¹ |
| P_trans (reported) | `job_fccc24a55f3d4feca9ecd403e6f7b557` | 111 | 0 | 26.67 cm⁻¹ |

All eight terminated normally with all SCF and geometry cycles converged. Mode counts match 3N−6 for the atom counts (23 atoms → 69; 37 atoms → 111). P_cis additionally passed an automatic hessian cross-check (111 modes matched against `e_pcis_s0.hess`, complete, tolerance 0.0051 cm⁻¹). The two lowest modes (14.76 and 15.11 cm⁻¹ for the diradicals) are soft torsions of the open chain, consistent with their being floppy diradicals rather than strained structures. `job_f7faa6a23fa34bef8d10ad2639d97a86` and `job_2d4f820672a848e09b20ae3e7cb714ad` were optimised **without** frequencies and are used only for electronic-energy bounds, as declared. `job_a687da7bebe54bcfb8b20950672ded7b` supplies the missing thermochemistry for conf0 and reproduces the conf0 electronic energy to 8.6 × 10⁻¹⁰ Ha.

**Chemical-assignment evidence** (that each structure is the species claimed): bond distances. C5–C18 = 1.5547 Å (substrate, a real C–C bond) → 3.1914 Å (INT14, broken). C18–C8 = 5.0188 Å (INT14) → 1.5500 Å (addition endpoint, a real C–C bond). C7–C8 = 1.3386 Å (substrate, C=C) → 1.5366 Å (product, C–C). C5–C7 = 2.5448 Å (substrate, no bond) → 1.5393 Å (product, cyclopropane bond). Every distance was measured from the actual optimised Cartesian coordinates in `code/geometry_diagnostics.py`, not asserted.

### 8.2 Transition states — none claimed

**No transition state was located for any step.** No imaginary frequency is reported anywhere, and no IRC was run. Every barrier in this report is the maximum of a series of constrained optimisations at fixed interatomic distance. The convention is stated in `code/extract_energies_stage3.py` and `code/aggregate_metrics.py`: the barrier is the highest constrained-optimisation energy relative to min(first scan point, lowest scan point), so a monotone descent gives 0.0 kcal/mol *by definition* — a lower bound, not a measurement of zero. The trans closure profile, which resolves a 1.2276 kcal/mol interior maximum under the identical protocol, is the internal control showing that the protocol does resolve barriers when they exist.

### 8.3 Pathways

Pathway validation is by reaction mode, endpoints and connectivity rather than by a saddle search:

- **Reaction mode.** Each scan varies exactly one internal coordinate and relaxes everything else; the coordinate is the bond being made or broken, chosen from the audited connectivity change.
- **Endpoints.** All scan endpoints were checked against the intended target distance: addition reached 1.5500 Å against a 1.55 Å target; both closures reached 1.560 Å against a 1.56 Å target; cleavage reached 3.100 Å against a 3.10 Å target. No scan stalled.
- **Connectivity.** The S→P connectivity change was computed independently (RDKit, `ev_state_audit`) and agrees with the geometric distance evidence in both directions: 1 broken, 2 formed, 1 order changed, 19 heavy atoms conserved.
- **Continuity caveat.** The four scans form a chain in chemical logic but not in one job: cleavage → addition share the triplet surface and the S ordering and ARE continuous (the addition scan starts from `d_int14_t1.xyz`); addition → closure crosses the S/P ordering boundary and was NOT run as one trajectory. This is stated in §7.1 and in `unresolved`.

### 8.4 Energy definitions — every reported number

Each metric in `report/results.json` carries a `definition` that names (i) the two states subtracted and the **subtraction order**, (ii) whether it is electronic or Gibbs, (iii) the method and solvent, and where relevant (iv) the temperature, standard state and low-frequency treatment. Common conventions:

- Electronic energies: r2SCAN-3c/CPCM(DMSO) `E_el` from the ORCA final energy line, **no** ZPE, no thermal correction.
- Gibbs energies: same level, 298.15 K, 1 M, QRRHO entropy with 100 cm⁻¹ reference frequency, ZPE included.
- All kcal/mol conversions use 1 Ha = 627.5094740631 kcal/mol; all eV conversions use 1 Ha = 27.211386245988 eV.
- Common reference for each family is stated per metric (e.g. every trans structure is quoted against the single P_cis reference so the trans-reference choice cannot flip a sign).
- Component inventory: all species are neutral C16H18O3 (or C13H8OS for TXO), so no stoichiometric imbalance exists in any subtraction; `m_INT14_S0_G_vs_S` and `m_INT14_G_hartree` are the only absolute (non-difference-referenced) values and are used only as differences.

### 8.5 Barrierless assignments

Two steps are described as effectively unactivated, and each is backed by a computed profile with a defined reference rather than asserted:

- **Acyl-radical addition**, 4.0627 kcal/mol interior maximum over a 12-point C18–C8 profile, referenced to the INT14 relaxed T1 minimum at C18–C8 = 5.05 Å, on a profile that releases 28.87 kcal/mol.
- **cis ring closure**, 0.0 kcal/mol over an 8-point C5–C7 profile, referenced to the cis INT13 first point at 2.60 Å, with full per-point trace retained. Explicitly labelled a lower bound.

### 8.6 Method-sensitive and near-degenerate results

| result | value | why it is flagged |
|---|---|---|
| substrate T1 assignment | −0.003 eV from styrene T1, −0.081 eV from cyclopentanone T1 | near-degenerate; both references fit within hybrid-functional error; no orbital analysis |
| INT14 singlet–triplet gap | +0.1187 kcal/mol | far below DFT error; "degenerate within the method" is the correct statement; no spin projection |
| trans-conformer reference | 4.4744 kcal/mol spread over 3 structures | the highest trans structure is likely not the minimum; trans-side absolutes carry few-kcal uncertainty |
| TTET driving force | −0.65 / −0.83 eV | sign may be within combined error; conclusion is "not demonstrated", not "excluded" |
| cis/trans closure difference | ≥1.2276 kcal/mol | lower bound from a monotone cis scan; not a rate ratio |

---

## 9. Retained failed attempts

Seven jobs failed and are retained in `outputs/execution_jobs/`. Each is listed with the actual error, not a reconstruction.

| job id | submission key | exit | cause | resolution |
|---|---|---|---|---|
| `job_e2d381af7f6f46d3a8d70f71d57d6822` | `td-substrate-s0-v1` | 11 | ORCA rejects the `%tddft` keyword `Singlets true` — the singlet block is printed by default and only `Triplets true` is a valid request | removed the keyword; rerun as `td-substrate-s0-v2` (`job_d47e11449d4b4a558b887a15515c0d5a`) |
| `job_8d20939678284fde9877dc34fe71721a` | `td-txo-optgeom-v1` | 11 | same invalid `Singlets true` keyword | rerun as `td-txo-optgeom-v2` (`job_5f5389b715aa4c92adbbe13aa0d086cc`) |
| `job_38c62988935c4c0d95367805433f3c2d` | `extract-stage2-v1` | 1 | `IndexError` in the ORCA log parser: the thermochemistry lines print **without colons**, so a `line.split(":")[1]` access failed | rewrote the parser to regex the numeric tail (`-?\d+\.\d{6,}`) instead of splitting on colons; rerun as `extract-stage2-v2` (`job_9a03bac70c5e4c7594896ba2d8d3150d`) |
| `job_c7b0df07ddff4fc49095f8ba177a4959` | `p-cis-conf1-reopt-v1` | 64 | ORCA input truncated: a `*xyzfile` deck must end with a trailing blank line, which was missing, so the coordinate block was unterminated | added the trailing newline; rerun as `p-cis-conf1-reopt-v2` (`job_f7faa6a23fa34bef8d10ad2639d97a86`) |
| `job_5bf634a48a0d4ead8a319d1544d4864e` | `p-trans-conf0-reopt-v1` | 64 | same missing trailing blank line | rerun as `p-trans-conf0-reopt-v2` (`job_2d4f820672a848e09b20ae3e7cb714ad`) |
| `job_621502cd66d4448ca59c7b8d8b211dd2` | `t1-acyl-addition-scan-v1` | 64 | same missing trailing blank line in the scan deck; ORCA printed `FATAL ERROR ENCOUNTERED` and stopped in 0.24 s having consumed no CPU time | added the trailing newline; rerun as `t1-acyl-addition-scan-v2` (`job_7d80db916f244d68b2ea856bc679284f`), 12/12 points converged |
| `job_12594f625c314d6fa207d9f6f6465f31` | `metrics-aggregate-v1` | 1 | `missing_mapping_key` — a metric looked up a species key that had not been registered in the aggregation table | added the missing key and reran as `metrics-aggregate-v2` (`job_f05d32c7ba2b48f088f16bde17866baf`), 64 metrics written |

No failed job contributes a number to this report. The successful reruns listed in the right-hand column are the sources.

One non-fatal issue is also retained: `e_pcis_s0.inp` (and its twin `f_ptrans_s0.inp`) triggers a cosmetic input-lint warning `line 4: coordinate syntax '0' not covered` on the `*xyzfile 0 1` line. The jobs ran to normal termination with converged geometries and complete frequency analyses, so the warning is recorded and the results used.

---

## 10. Output files

| content | path |
|---|---|
| all reported metrics and the aggregation logic | `outputs/execution_jobs/job_f05d32c7ba2b48f088f16bde17866baf/outputs/metrics.json` |
| per-log audit (termination, convergence, charge/multiplicity, mode counts) | `outputs/execution_jobs/job_8347e3e3543946538c9487c5d509c01b/outputs/state_audit.json` |
| 15-geometry distance / dihedral / face-descriptor table | `outputs/execution_jobs/job_b675c182158848a3911f769d314209b6/outputs/geometry_diagnostics.json` |
| matched cis/trans conformer comparison | `outputs/execution_jobs/job_e5c9a357041a4363b6bb3f2be6cafc09/outputs/conformer_check_summary.json` |
| vertical TD-DFT energies of the four species | `outputs/execution_jobs/job_2e6f070b9b084b72a2b8e0337bba7788/outputs/td_fragment_summary.json` |
| α-cleavage profile (raw ORCA scan data) | `outputs/execution_jobs/job_7a1e47e8dfd642859137a42c81af5deb/i_t1_cleavage.relaxscanact.dat` |
| acyl-addition profile (raw) | `outputs/execution_jobs/job_7d80db916f244d68b2ea856bc679284f/m_acyl_addition_t1.relaxscanact.dat` |
| cis closure profile (raw) | `outputs/execution_jobs/job_d254f9d945854a48a5fedad8fa492ca5/g_cis_closure.relaxscanact.dat` |
| trans closure profile (raw) | `outputs/execution_jobs/job_2e921bc2ed814f39b933f6653e012336/h_trans_closure.relaxscanact.dat` |
| key geometries | `.../s0_ket.xyz`, `.../c_sub_t1.xyz`, `.../d_int14_t1.xyz`, `.../n_int14_bs_singlet.xyz`, `.../m_acyl_addition_t1.xyz`, `.../g_cis_closure.008.xyz`, `.../h_trans_closure.008.xyz`, `.../e_pcis_s0.xyz`, `.../f_ptrans_s0.xyz`, `.../n4_trans_conf0_opt.xyz` (all under their own `outputs/execution_jobs/<job_id>/`) |
| input decks | `code/orca/*.inp` |
| analysis programs | `code/*.py` |

The complete provenance chain — native input deck, stdout log, geometry files, calculation type, verbatim settings and validation results for every job — is in the `evidence` array of `report/results.json` (25 entries, ids `ev_build` … `ev_metrics_aggregate`).

---

## 11. Unresolved

The full list is in `unresolved` in `report/results.json`. The load-bearing items:

1. **Sensitization is uphill on the computed energies.** Substrate T1 sits 0.65 (adiabatic) to 0.83 (vertical) eV above TXO T1. No transfer rate, no SOC, no exciplex energy was computed, so the actual access route to the substrate triplet is not established. Either the computed T1 ordering is wrong at a larger-than-expected level, or the operative channel is not simple Dexter TTET.
2. **The reactive excited state is not uniquely characterised.** S1 is ketone-localised; T1 matches both styrene and cyclopentanone references to within 0.08 eV. No NTO analysis, no excited-state geometry optimisation, no SOC.
3. **The INT13 configuration is not determined.** The torsional interconversion between the two INT13 diastereomers was never computed, so the branching ratio that partitions them is unknown. The cis preference in §5 is strictly conditional on the configuration.
4. **The single computed addition trajectory lands on a trans-like INT13** (+0.955 / −1.099 Å descriptors), contradicting the naive expectation. Stated, not resolved.
5. **The trans product reference is not settled**: a 4.47 kcal/mol spread across three trans structures, with the closure endpoint lowest.
6. **No true TS anywhere.** All barriers are constrained-scan maxima and lower bounds; the α-cleavage profile is additionally offset by starting from the S0 geometry.
7. **Alternative mechanisms untested** (6-endo-trig, HAT, Paternò–Büchi, intermolecular, ionic) — excluded on product connectivity only.
8. **Single conformer per reactive species**; implicit solvent only; electronic energies only for all profile points and both alternative product conformers.
9. **The cis/trans result is a conditional formation comparison**, not a rate ratio, not a product ratio, and not a complete photophysical network.