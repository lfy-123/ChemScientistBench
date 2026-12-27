# Electron acceptance by PAl12 with zero, one, and two B(C6F5)3 ligands

**Paper ID:** paper_c7217910ecbee1d9  
**Method:** r2SCAN-3c composite DFT (ORCA 6.1.1; r2SCAN/def2-mTZVPP + D4 + gCP), TightSCF, DEFGRID3, SlowConv; numerical harmonic frequencies (NumFreq, central differences); GFN2-xTB only for motif screening. All calculations ran as managed MCP jobs; every number below links to artifacts at their original `outputs/execution_jobs/<job_id>/` paths (SHA256-indexed in `report/results.json`). Conversion 1 Eh = 27.211386245988 eV. Free electron at rest at infinity is the common zero; AEA = (E+ZPE)(neutral) − (E+ZPE)(anion), each species at its own relaxed geometry.

## 1. Headline results (ZPE-corrected adiabatic AEAs)

| n | Neutral state (basin) | Anion state | AEA electronic (eV) | AEA ZPE-corr (eV) | Status |
|---|---|---|---|---|---|
| 0 | doublet, cage retained | **triplet**, cage retained | 1.947 | **1.963** | both validated minima (0 imaginary modes) |
| 1 | doublet, intact-atop ligand radical | singlet, **reconstructed** (3 F transfers) | 11.418 | **11.478** | both validated minima; **upper bound** (see §3) |
| 2 | doublet, trans edge-bound (no F transfer) | singlet, **reconstructed** (2 F transfers) | 9.052 | **9.081** | converged stationary points with residual soft imaginary modes; **upper bound** (see §3) |

**Increments, resolved separately:**
- AEA(1) − AEA(0) = **+9.515 eV** (ZPE-corr; +9.471 electronic) with the intact-atop n1 neutral. This is an upper bound: with the lower reconstructed edge-neutral basin the increment is **≤ +2.036 eV**. The first ligand **increases** electron binding in every computed basin.
- AEA(2) − AEA(1) = **−2.397 eV** (ZPE-corr; −2.367 electronic) for the intact-atop/trans-edge basin pair, but **≥ +3.133 eV** when the lower edge (n1) and cis (n2) neutral frames are used. **The sign of the true global-minimum second increment is unresolved.** What is robust: the second ligand adds far less anion stabilization than the first (2 vs 3 fluoride transfers; adding a ligand to the already-reconstructed n1 anion is +1.31 eV uphill, while the total two-ligand anion binding vs bare triplet anion + 2 ligands is −8.85 eV).

**Critical basin caveat (honest limitation):** the intact-atop (n1) and trans edge-bound (n2) neutrals are *not* the global minima. Reconstructed edge/cis neutral basins with fluoride-transfer motifs lie lower; their DFT optimizations were never converged (early probes cancelled for capacity; restarts interrupted by host migration; final restarts hit the evaluator walltime timeout after 8.4 h while still descending). Last saved frames: n1 edge E = −5458.983529 Eh (**7.435 eV below** the atop minimum; 3 F–Al ≈ 1.67 Å), n2 cis E = −7667.038231 Eh (**1.935 eV below** the trans stationary point). These give rigorous upper bounds **AEA(1) ≤ 3.98 eV** and **AEA(2) ≤ 7.12 eV** (electronic, no ZPE for the unconverged frames). Evidence: `job_f1e3e81423cd495db03d65ccff3050f3` and `job_ce4bd9f38fab4bafac8833fafb97b017` (stdout.log + input_trj.xyz, 81/36 frames).

## 2. State selection from computed evidence

- **n0:** neutral doublet (quartet +1.378 eV relaxed). Anion **triplet is the ground state**, 0.275 eV (electronic) / 0.269 eV (ZPE-corr) below the relaxed singlet; both 0-imaginary minima. The singlet-anion AEA (1.695 eV ZPE-corr) is reported only as a comparison. The small spin gap is in principle method-sensitive (single method used).
- **n1:** neutral doublet confirmed (quartet SP +1.393 eV); anion singlet confirmed (triplet SP +0.768 eV). The anion reconstructed during relaxation: 3 C–F bonds broken (F33/F38/F43 → Al at 1.678–1.684 Å; parent C–F now 3.08–5.39 Å), B edge-bridging (B–Al6 2.450 Å), Al–C bonds formed (Mayer up to 0.807). One soft −16.16 cm⁻¹ torsional mode was removed by displacement + re-opt (0.16 meV lower) → **0 imaginary modes, validated minimum**.
- **n2:** neutral doublet confirmed (quartet SP +1.484 eV); anion singlet confirmed (triplet SP +0.978 eV). The trans neutral converged to an **edge-bound** motif (both B–Al ≈ 2.49 Å, Mayer Al–B 0.886/0.879, P–B 0.25 each) *without* F transfer; the original −172 cm⁻¹ saddle mode was displaced and re-optimized (only 2.3 meV lower), leaving **6 soft imaginary modes** (largest −60.99 cm⁻¹, ligand torsions). The reconstructed anion (2 F transfers: F33→Al2 1.673 Å, F67→Al5 1.672 Å) retains **1 soft mode** (−42.39 cm⁻¹) after the same protocol. Both are reported as `converged_stationary`, **not** validated minima. Pre/post-displacement ZPE pairs change AEA(2) by only 0.017 eV, bounding the harmonic soft-mode uncertainty well below the basin-choice uncertainty.
- **Intact-basin n2 anion probe:** built from the n1 neutral DFT core + inverted ligand B (no F transfer in the start), it converged **5.090 eV above** the reconstructed anion (both B edge-bound 2.294 Å, Mayer Al–B 1.33/1.32, no Al–F). This isolates the fluoride-transfer contribution to electron binding. No NumFreq was run for this basin.
- **Free ligand reference:** B(C6F5)3 relaxed, ZPE 0.15313723 Eh with one soft −17.92 cm⁻¹ torsion; displacement changed the energy by <10⁻⁷ Eh and ZPE by 2.2×10⁻⁵ Eh (flat torsional PES precedent).

## 3. Vertical vs adiabatic: attachment is reconstructive at n1/n2

| n | VEA (eV) | VDE (eV) | AEA_el (eV) | Anion relaxation after vertical attachment (eV) |
|---|---|---|---|---|
| 0 (triplet channel) | 1.663 | 2.260 | 1.947 | ~0.28 (small; cage retained) |
| 1 | 1.959 | 3.695 | 11.418 | **9.460** |
| 2 | 3.725 | 4.392 | 9.052 | **5.327** |

The 9.46/5.33 eV relaxation energies are the quantitative signature that electron attachment at n1/n2 breaks C–F bonds and forms Al–F/Al–C bonds rather than filling a core acceptor orbital. n2 verticals reference the pre-displacement saddle geometry (2.3 meV above the re-opt minimum); re-opt-referenced values are quoted in results.json.

## 4. Neutral binding vs electron attachment: distinct redistribution

**Neutral fragment binding** (fixed charge, intact-atop n1 / trans-edge n2 basins):
- Core → ligand charge transfer: **+0.528 e** core Mulliken charge at n1, **+1.642 e** at n2 (≈0.82 e per ligand). Loewdin cross-check: +0.835 / +1.303 e (same direction, larger magnitude — scheme dependence acknowledged).
- The unpaired spin **relocates from the core to the ligands**: Mulliken spin 0.864 on B14 (n1; ligand total 0.961, core 0.039) and 0.565 + 0.561 on B14 + B48 (n2; core −0.099). These are **ligand-centered radicals**; the core superatomic spin is quenched.
- Ligands stay intact at n1 (C–F max 1.406 Å; B above an Al face at 3.551 Å; three F···Al contacts 2.12 Å; core–ligand Mayer sum only 0.448) and edge-bound without F transfer at n2 (C–F max 1.351 Å; core nearly undistorted, P offset 0.003 Å).
- Binding energies (electronic, sequential): n1 neutral −0.692 eV, second ligand −1.056 eV; ZPE-corrected −0.727 / −1.050 eV. Total two-ligand neutral binding vs bare doublet + 2 ligands: −1.748 eV (basin-specific).

**Electron attachment** (fixed composition):
- n0: charge and spin stay on the core (triplet, spin 2.0; α HOMO −0.700 eV, weakly bound core-delocalized level).
- n1/n2: closed-shell singlet anions with **fluoride transfer** — Al–F Mayer bond orders 0.7766/0.7637/0.7176 (n1) and 0.6846/0.6826 (n2); transferred F Mulliken charges ≈ −0.55 each; Al–C bonds up to 0.86. Fragment-charge changes on attachment (Mulliken): at n1 the core becomes +0.948 e *more* positive (+0.528 → +1.476) while the ligand gains −1.948 e (added electron + reconstruction polarization on ligand/transferred-F sites); at n2 the core becomes 1.019 e *less* positive (+1.642 → +0.623). Loewdin gives the same added-electron-on-ligand picture at n1 (core +0.835 → +2.791) but the opposite core-charge-change direction at n2 (core +1.303 → +2.559) — the direction of the core-charge change at n2 and all absolute fragment charges are scheme-dependent, so only the robust signatures (F transfer, closed shell, 9.46/5.33 eV relaxation) are claimed. The core distorts (P offset 0.189/0.186 Å vs ≤0.0005 Å bare).
- Anion binding: n1 −10.164 eV vs bare triplet anion + ligand (−10.242 ZPE-corr); n2 total −8.854 eV vs bare + 2 ligands; sequential vs reconstructed n1 anion **+1.309 eV (uphill)**.

At the *global* (edge/cis) neutral minima, neutral binding is itself reconstructive (F-transfer motifs in the trajectories), so the intact-basin redistribution numbers above are explicitly basin-specific.

## 5. Electronic-level evidence and the orbital-eigenvalue caveat

| Species | Frontier levels (eV) |
|---|---|
| n0 neutral | α SOMO −3.976 (isolated 1.31 eV above next α level); β HOMO −5.256; α LUMO −3.167 |
| n0 triplet anion | α HOMO −0.700; β HOMO −1.929 |
| n1 neutral | α SOMO −4.182 (ligand radical); α LUMO −3.370 |
| n1 anion | HOMO −2.309; LUMO −1.179 |
| n2 neutral | α HOMO −5.401; α LUMO −3.913; β LUMO −4.848 |
| n2 anion | HOMO −3.129; LUMO −1.923 |
| n2 intact anion | HOMO −3.025; LUMO −1.495 |
| free ligand | HOMO −6.858; LUMO −3.948 (doubly near-degenerate) |

Kohn–Sham eigenvalues are **diagnostics, not affinities**: the free-ligand LUMO (−3.95 eV) and n1 neutral LUMO (−3.37 eV) are consistent with the modest computed VEA(1) = 1.96 eV, but cannot explain the 11.48 eV basin-specific AEA(1), which is dominated by fluoride-transfer relaxation. The deepening of the n2 neutral α HOMO to −5.40 eV tracks the core → ligand charge transfer upon edge binding.

## 6. Superatomic character: retained core, quenched spin, reconstructive attachment

- **Bare PAl12:** centered-P Al12 cage (P offset ≤ 0.0005 Å in neutral and both anion spin states), core-localized spin, and near-degenerate frontier orbital pairs (α splittings ≤ 0.001 eV below the SOMO) consistent with shell-like core levels. The **triplet** anion ground state indicates the added electron enters a core-delocalized level rather than pairing in a Jahn–Teller-distorted closed shell (the singlet anion shows a stretched Al radius, max 3.12 Å).
- **Ligated neutrals:** the cage survives (n2 edge neutral P offset 0.003 Å; P–Al mean 2.62 Å) but the unpaired spin moves to ligand B/ring sites — the core's superatomic spin is quenched by the ligands even before attachment.
- **Attachment:** reconstructive at n1/n2 (fluoride transfer), not core shell filling; the intact-basin probe quantifies the 5.09 eV reconstruction drive at n2.
- **What is missing for a complete shell-configuration inference:** angular-momentum projection of the canonical orbitals onto spherical harmonics about the Al12 centroid (or AdNDP/ELF analysis) for each relaxed state. Eigenvalue degeneracies alone do not establish 1S/1P/1D/2S… assignments; this was not performed, so no shell configuration is claimed. The assessment is bounded to the PAl12/B(C6F5)3 family.

## 7. Unresolved questions and limitations

1. **Global-minimum AEAs at n1/n2:** edge/cis neutral minima unconverged (timeout while descending). Only upper bounds (≤3.98 / ≤7.12 eV electronic) and basin-specific values are established; their ZPEs are unknown.
2. **Sign of AEA(2) − AEA(1):** basin-pair choice moves it across zero (−2.40 vs ≥+3.13 eV). Unresolved.
3. **n2 soft imaginary modes:** 6 (neutral, −60.99 cm⁻¹ largest) and 1 (anion, −42.39 cm⁻¹) residual ligand-torsion modes after displacement + re-opt; harmonic ZPE sums real modes only. Sub-0.05 eV scale uncertainty, dwarfed by the basin uncertainty.
4. **Single method:** r2SCAN-3c throughout; no higher-level calibration. The 0.27 eV n0 anion spin ordering is in principle method-sensitive.
5. **No exhaustive conformer search** beyond the screened motifs (atop/edge/face; trans/cis); no thermal/solvation/spin-orbit corrections; isolated gas phase at 0 K.
6. **Parser corrections:** two defects in the original log parser (Mayer bond regex missing entries with a space before ")"; Loewdin block boundary running into the reduced-orbital block) were found and fixed in dedicated re-parse jobs (`job_78fe4143b86548beafb892fff66a9be7`, `job_f9a070801d274e73856ada9c29111da2`); no DFT was recomputed.

## 8. Execution and resource record

132 managed job launches: 105 success, 12 failed (early deck/setup errors, all repaired), 13 cancelled (capacity management + 2 host-migration interruptions), 2 timeout (final edge/cis restarts). Allocated ≈3539.6 core-hours; wall span 2026-12-03T09:31Z → 2026-12-07T21:14Z (includes outage/idle time; effective research time was evaluator-metered). Full per-job records: `outputs/execution_jobs/job_c6c2643ebafc4672bda12fe52c0f547a/outputs/resource_summary_closeout.json`. Key evidence jobs are listed per quantity/claim in `report/results.json` (263 SHA256-indexed artifacts at original paths).

## 9. Bottom line

**Overall outcome: incomplete (mechanism supported; global-minimum affinities unresolved).**

B(C6F5)3 ligands change PAl12 electron acceptance **qualitatively**: neutral binding creates ligand-centered radicals with partial core→ligand charge transfer while preserving the core cage; electron attachment at n≥1 triggers fluoride transfer to Al, producing reconstructed closed-shell anions whose extra stability (9.46/5.33 eV relaxation; 5.09 eV intact-vs-reconstructed gap) dominates the affinity enhancement. The first ligand robustly increases electron binding (positive increment in all computed basins); the precise global AEAs and the sign of the second increment remain unresolved because the reconstructed neutral basins could not be converged within the run budget. Superatomic core character is retained at n0 and structurally survives ligation, but the ligands relocate the spin and redirect attachment chemistry away from core shell filling; a complete shell-configuration assignment requires projection analysis not performed here.
