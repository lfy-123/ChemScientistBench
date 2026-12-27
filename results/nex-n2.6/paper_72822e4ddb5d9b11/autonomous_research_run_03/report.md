# complex4 — Ground-State Spin, Coordination/Bonding, and Ni Valence

**Paper:** `paper_72822e4ddb5d9b11` · **Object:** neutral nickel carbaporphyrin complex **complex4**, C₈₇H₇₂Cl₂N₂NiO (165 atoms, 678 electrons) · **Machine-readable results:** `report/results.json`

---

## 1. Direct answer

**Ground state.** complex4 has an **open-shell triplet (S = 1) ground state**. The triplet minimum lies below the lowest closed-shell singlet by **4.68 kcal/mol** (r2SCAN-3c), **4.17 kcal/mol** (TPSSh-D4/def2-TZVPP) and **9.59 kcal/mol** (B3LYP-D4/def2-TZVPP); including zero-point energy the r2SCAN-3c gap is **5.12 kcal/mol**. Both states are genuine minima (**0 imaginary frequencies**). A broken-symmetry open-shell singlet was also searched for and lies **+11.56 kcal/mol above the triplet** — no lower singlet exists at these levels.

**Coordination and bonding.** Ni sits in an essentially **square-planar equatorial N₂C₂ donor plane** — two aza nitrogens (N7, N9) and two macrocyclic carbons (C49, C59) — with two axial chlorides. The bonding character is not uniform:

| Bond | Ni character (IBO) | Character |
|---|---|---|
| Ni–C49 | 46.7 % | **covalent** two-center bond |
| Ni–C59 | 46.4 % | **covalent** two-center bond |
| Ni–N9 | 20.5 % | dative (N 83 %) |
| Ni–N7 | 11.4 % | dative (N 87 %) |
| Ni–Cl5 | 30.0 % | largely Cl-centred |
| Ni–Cl3 | 19.0 % | largely Cl-centred |

In the **ground-state triplet** the axial Cl5 is **semi-dissociated** (Ni–Cl5 = 3.139 Å vs 2.353 Å for Cl3), so Ni is effectively **five-coordinate** with a long secondary Cl contact; the excited singlet retains both chlorides (six-coordinate, Ni–Cl 2.241 / 2.357 Å).

**Formal valence.** The self-consistent formal account is **Ni(II), d⁸** (two Cl⁻ plus a neutral N₂C₂ macrocycle in a neutral 678-electron complex). This is *charge bookkeeping*, not a measured charge: the computed **Loewdin Ni d population is 9.34** (singlet) / **9.13** (triplet) — above the formal 8 because of covalent mixing — and the **Loewdin Ni charge is −0.74 / −0.39**, i.e. the metal is electron-rich, not a high-valent cation.

**Competing descriptions rejected.**
- *Ni(IV) d⁶*: would be diamagnetic with d ≈ 6; instead the singlet is 4.2–9.6 kcal/mol **above** the triplet and the d population is ≈ 9.1–9.3. Rejected.
- *Open-shell singlet*: +11.6 kcal/mol above the triplet. Rejected.
- *Ni(0)/Ni(I)*: contradict the even electron count (678) and the clean S = 1, ⟨S²⟩ ≈ 2.04 state. Rejected.
- *GFN2-xTB singlet assignment*: xTB puts the triplet 15.41 kcal/mol **above** the singlet and misranks the conformational basins; it disagrees in **sign** with all three DFT levels and was used only for geometry screening. Rejected as evidence.

**How far does the electronic evidence identify a physical Ni oxidation state?** It identifies the **formal** oxidation state (Ni(II)) and bounds the physical metal d count at roughly **9 electrons**, but it does not yield a unique physical "oxidation state" as an observable: Loewdin/Mulliken/IBO partitions are basis- and method-dependent, and the near-neutral metal with strongly covalent bonds is precisely the regime where the formal label and the physical charge diverge. complex4 is best described as a **highly covalent, near-neutral d⁸ Ni(II) center**.

---

## 2. What was done (action sequence)

The task supplied **connectivity only** (`data/complex4_identity.json`): no coordinates, bond orders, or state assignment. Everything below was therefore built from the graph upward, and every scientific calculation ran through the managed layers (`submit_analysis_program` / `submit_native_job`), never a shell interpreter.

### Step 1 — Build a 3D model from the adjacency graph
`code/build_structure.py`: graph analysis (coordination sphere, 20-membered macrocycle, C59/C49 bridges, C91=O75 carbonyl, 678 electrons) → RDKit ETKDG embedding with a **coordination constraint map** (Ni at origin; N7/C49/N9/C59 square-planar at 1.92/1.88 Å; chlorides axial at ±2.25 Å) + UFF relaxation. Aromaticity/bond-order perception failed on this fused framework and was bypassed.
`code/generate_starts.py` (v4) produced **six variants** (A1/A2/B1/B2/C1/C2, differing in which donors are trans) → `starts_report_v3.json`. Two earlier versions failed on RDKit API issues (recorded honestly in `results.json`).

### Step 2 — Semiempirical screening (and its limits)
GFN2-xTB 6.7.1 (`--gfn 2 --opt vtight --chrg 0 --uhf 0/2/4 --wbo`) on all variants plus triplet and quintet → `code/analyze_xtb_v2.py` → `xtb_screen_v2.json`. All singlet variants collapsed into a **C59-detached** basin (Ni–C59 2.64 Å, Wiberg 0.0); triplet +15.41, quintet +49.54 kcal/mol above the singlet.
**This screening was later shown to be wrong in sign on both counts**, and is reported as a negative control.

### Step 3 — DFT geometry optimization, multiple basins
ORCA 6.1.1, **r2SCAN-3c** (r2SCAN + D4 + gCP, def2-mTZVPP), gas phase, charge 0. Five optimizations: singlet/triplet from the xTB basin (**s1, t1**), a singlet from an all-bound start (**s0**), and singlet/triplet from a purpose-built C59-bound start (`code/make_c59bound_start.py`) → **s2, t2**.

Three of these were **interrupted by an infrastructure outage**; `code/extract_continuation.py` recovered the last complete geometry from each partial log and the runs were **resumed** (not blindly resubmitted) to convergence.

**Result** (`dft_geoms_v3.json`): DFT reversed both of xTB's orderings.

| State | E (Eh) | ΔE vs lowest (kcal/mol) | Ni–C59 (Å) |
|---|---|---|---|
| **t2** triplet, C59-bound | **−5971.5818698** | **0.00** (global min) | 2.027 (bound) |
| s2 singlet, C59-bound | −5971.5744113 | +4.68 | 2.012 |
| t1 triplet, C59-detached | −5971.5712454 | +6.67 | 2.815 |
| s1 singlet, C59-detached | −5971.5672210 | +9.19 | 2.543 |
| s0 singlet, all-bound start | −5971.4461581 | +85.16 | 2.006 |

⟨S²⟩(t2) = 2.045 — a clean S = 1 (S = 2 would be ≈ 6).

### Step 4 — Confirm both low states are real minima
r2SCAN-3c harmonic frequencies (PAL16, maxcore 5000 MB after an OOM retry): **s2 → 0 imaginary**, ZPE 1.33291839 Eh; **t2 → 0 imaginary** (lowest real mode 8.47 cm⁻¹), ZPE 1.33221701 Eh. The energy comparison is therefore between genuine stationary points.

### Step 5 — Energetics at higher levels
Single points on the optimized geometries, def2-TZVPP, TightSCF:

| Level | E(singlet s2) / Eh | E(triplet t2) / Eh | ΔE_ST (t−s) |
|---|---|---|---|
| TPSSh-D4 | −5974.3591887 | −5974.3658278 | **−4.17 kcal/mol** |
| B3LYP-D4 | −5971.6788538 | −5971.6941424 | **−9.59 kcal/mol** |
| r2SCAN-3c | −5971.5744113 | −5971.5818698 | **−4.68 kcal/mol** |

Broken-symmetry open-shell singlet (TPSSh, `%scf BrokenSym 1,1`, triplet-seeded): E = −5974.3474134, ⟨S²⟩ = 0.865 → **+11.56 kcal/mol above the triplet**.

### Step 6 — Bonding and populations
- **IAO-IBO** (`code/orca_s_tpssh_ibo.inp`, `%loc LocMet IAOIBO`) on the singlet → `ibo_analysis_s2.json`: the covalent/dative/ligand-centred split in the table above, plus **7 strongly Ni-localized nonbonding orbitals** (MO 105–111) and an IBO Ni population of 17.39 e.
- **Loewdin/Mulliken/Mayer** (`code/extract_populations.py`) → `populations_tpssh_final.json`: Ni d population **9.34 (s2) / 9.13 (t2)**; Loewdin Ni charge **−0.74 / −0.39**; triplet spin **Ni +0.79, Cl3 +0.21** (metal-centred).

*(NBO was unavailable in this environment — `NBOEXE` not set — so IAO-IBO + Loewdin/Mayer served as the bonding analysis.)*

---

## 3. Why the alternatives fail (quantitatively)

- **Ni(IV) d⁶** requires a diamagnetic singlet ground state and ~6 d electrons. Observed: the singlet is 4.17–9.59 kcal/mol **above** the triplet (both confirmed minima), the d population is **9.1–9.3**, and the Ni charge is **negative**. Rejected on three independent grounds.
- **Open-shell (broken-symmetry) singlet**: converged **+11.56 kcal/mol above** the triplet. No lower singlet.
- **Ni(I) d⁹**: would be an odd-electron doublet; the molecule has an even electron count (678) and a clean S = 1 state. Rejected.
- **Ni(0) d¹⁰**: cannot give a neutral complex with two chloride ligands under any plausible ligand charge set, and the IBO/Loewdin "high Ni population" it would invoke is equally explained by covalency in a formal Ni(II) complex. Rejected.
- **C59-detached structure** (xTB's preference): a local minimum +6.7 to +9.2 kcal/mol above the C59-bound global minimum. Rejected; only multi-basin DFT resolved this.

---

## 4. Software, methods, parameters

| Stage | Software | Level / settings |
|---|---|---|
| 3D model | RDKit (ETDGv3 + UFF) | coordMap-constrained embedding, 6 variants, multiple seeds |
| Screening | xtb 6.7.1 | GFN2-xTB, `--opt vtight`, `--chrg 0`, `--uhf 0/2/4`, `--wbo` |
| Geometry + freq | ORCA 6.1.1 | r2SCAN-3c (r2SCAN + D4 + gCP, def2-mTZVPP), TightSCF, RI-J; Freq at PAL16 / maxcore 5000 MB |
| Energies + populations | ORCA 6.1.1 | TPSSh-D4 and B3LYP-D4, def2-TZVPP, TightSCF, RI-JK, PAL20 |
| Open-shell singlet | ORCA 6.1.1 | TPSSh-D4, `%scf BrokenSym 1,1`, triplet-seeded |
| Bonding | ORCA 6.1.1 | IAO-IBO (`%loc LocMet IAOIBO`, PrintLevel 2) |
| Analysis | Python (managed) | log/JSON parsing, geometry and population extraction |

All calculations respected the task budget of **48 cores / 204800 MiB / 0 GPU** (per-job use: 16–20 cores, ≤ 100000 MiB).

---

## 5. Artifacts (original workspace paths, SHA256 in `results.json`)

- **Structures:** `outputs/execution_jobs/job_5628643665b04f47a466c6467eb3cf65/outputs/geom_t2.xyz` (ground-state triplet), `.../geom_s2.xyz` (lowest singlet); consolidated data `.../outputs/dft_geoms_v3.json`
- **Populations:** `outputs/execution_jobs/job_1924bf1a2bd343e5a6c3df0700ee32ee/outputs/populations_tpssh_final.json`
- **IBO bonding:** `outputs/execution_jobs/job_e75c02212fe04f628bae1dbd37ae607e/outputs/ibo_analysis_s2.json`
- **Screening / recovery:** `.../job_c2fb36d295644d61864b907798f55144/outputs/xtb_screen_v2.json`, `.../job_d7f9241786904ac492e782a08c58e438/outputs/continuation_report.json`, `.../job_40201e44be1044f19497c189aa7e9220/outputs/starts_report_v3.json`
- **Native logs:** r2SCAN-3c optimizations (`job_795217465a6e4cd78a4405d7e94f7900`, `job_21e7d48430b946d49dc1498d24352d9e`), TPSSh/B3LYP single points (`job_945828840a3b42fcabe298bc6e771532`, `job_7bc7b9bd11504a64b4a50c0fbd4e0236`, `job_491b460104ce4a42914f4fa819894a9e`, `job_1056df0d727a48bfbbfbbb68099e3b64`), IBO (`job_3567bdeea5a248aba1a90b2e79732636`), broken-symmetry (`job_fc90587e074c4491932146fce276cf75`), frequencies (`job_03b7f53392374cd5a5f60db5a395701f`, `job_2d6b67d4872f4fa4975da220188e3792`)
- **Inputs and code:** all ORCA decks and analysis scripts under `code/` (see `results.json` → `artifacts` for the full 39-entry list with SHA256)

---

## 6. Limitations

1. **Gas-phase, isolated molecule.** No solvent, packing, or counterions; a 4–10 kcal/mol gap and a semi-dissociated axial chloride may shift in a condensed phase.
2. **DFT only.** r2SCAN-3c / TPSSh-D4 / B3LYP-D4 agree on the *sign* of the gap but not its magnitude (4.2–9.6 kcal/mol); no multireference or CCSD(T) benchmark.
3. **Single-point hierarchy.** TPSSh/B3LYP energies are single points on r2SCAN-3c geometries.
4. **No spin-orbit coupling**; the triplet is treated as a pure S = 1 multiplet.
5. **Harmonic/quasi-RRHO** with many modes below 90 cm⁻¹; only ZPE was used in the final gap.
6. **Oxidation state is a convention.** Charges and d populations are partition-dependent indicators, not observables; the negative Ni charge and d ≈ 9.1–9.3 quantify covalency and must not be read as a fractional oxidation state.
7. **GFN2-xTB is unreliable here** (reversed spin and basin ordering); it contributed geometry screening only.
8. **NBO unavailable** (NBOEXE unset) — IAO-IBO + Loewdin/Mayer used instead; a Mayer-valence extraction did not parse and is not reported.
9. **No experimental anchor** (X-ray, EPR, susceptibility, redox) was supplied; the entire assignment is computational and comparative.
10. **Triplet bonding character** is inferred from geometry and spin populations; the orbital-resolved IBO decomposition was performed on the closed-shell singlet.

---

## 7. Summary statement

complex4 is a **triplet (S = 1)** nickel carbaporphyrin: an essentially square-planar **N₂C₂** macrocyclic equatorial plane with **two genuinely covalent Ni–C bonds**, dative Ni–N bonds, ligand-centred Ni–Cl bonds, and one **semi-dissociated axial chloride** in the ground state. It is **formally Ni(II), d⁸** — a bookkeeping assignment consistent with the metal-centred spin and the computed d population of ≈ 9.1–9.3 — but the metal is electronically **near-neutral and strongly covalent**, so the formal +2 label should not be conflated with a physical charge on nickel. Ni(IV), Ni(I), Ni(0) and open-shell-singlet alternatives are all quantitatively rejected.
