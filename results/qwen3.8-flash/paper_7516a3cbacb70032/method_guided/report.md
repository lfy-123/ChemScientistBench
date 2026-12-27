# Ir(III)-Catalyzed Atroposelective Annulation — Computational Reproduction Report

**Paper reproduction (method-guided mode).** Reaction: 3-(phenanthren-4-yl)-1H-indazole + diphenylacetylene,
[Cp*IrCl2]2-type precatalyst (Cp = 1-*tert*-butyl-2,3,4,5-tetramethylcyclopentadienyl), axially chiral
nitrile–phosphine-oxide ligand, AgOTf (2.5 equiv)/H2O (10 equiv), CH2Cl2, 50 °C →
(*M*)-5,6-diphenylindazolo[3,2-*a*]naphtho[2,1-*h*]isoquinoline (C35H22N2), **82% yield, 91% ee**.

All computations ran as managed jobs (xTB/ORCA/Sella/pysisyphus actions + analysis programs in the core
runtime). No scientific number below was produced outside the managed-execution trace; every artifact is a
workspace-relative path. Machine-readable claims with quantities are in `report/results.json`.

> **Revision notice.** An execution-time audit found that (i) the substrate N1–H (H58) was misplaced in the
> first-pass closure boxes and (ii) the first-pass S3/S4/TS2/TS3/S5 fold boxes were drifted/dissociated, so
> their fold splits (≤175 kJ/mol) and the ΔΔG‡(RE) = +308 kJ/mol headline were geometry artifacts. Sections
> 2–4 below report the **rebuilt (v5) manifold** and the supersession record
> (`outputs/core_ladder_v5_final.json → old_dsp_rel_S3_p_superseded`, `revision`).

---

## 1. Method summary (authorized plan, `research/model_design.md`)

**Balanced-box ladder.** 44 boxed species (`outputs/box_formulas.json`) covering two branches —
**L** (ligand branch) and **0** (controlled ligand-free branch, same total triflate/Ag count) — and both
substrate atropofolds: **fold p** (τ > 0, the **(M)-forming** channel) and **fold n** ((P)-forming).
Every compared pair is identical in summed formula and charge (24/24 pass the automated audit). Stage
sequence:

> A1 (Ir–indazolyl, CMD manifold) → TS1 → S2 (cyclometalated) → +alkyne → **S3 (η²-alkyne)**
> → TS2 (insertion) → S4 (vinyl–Ir) → **TS3 (C–N reductive elimination)** → S5 (cyclized)
> → released helicene + HOTf/Ag salts.

**v5 rebuild (proton-safe, mirror-exact).** `code/build_closure_v5.py` first moves H58 back onto N1
(1.02 Å along the exocyclic bisector; QC `outputs/v5/build5_report.json`), then constructs the closure
manifold by rigidly translating only the **intact 24-atom alkyne slice** (Ca–Cb 1.321 Å preserved — no
fragmentation, unlike the abandoned v4). The n-fold boxes are exact Cartesian mirrors (x → −x) of the p
boxes; a v6 rigid pair-anchor docking (`code/build_closure_v6.py`) re-builds S4/TS3 targets the same way.

**Electronic states.** All Ir(III) d6 boxes closed-shell singlet; every job declares charge and
multiplicity/unpaired electrons (strict electronic-state policy; v5 core and S2L are q = +1, m = 1).

**Free energies.** Three layers per stage (T = 323.15 K): **scr** — GFN2-xTB quasi-harmonic G(1 M)
(`code/xtb_thermo.py`, `code/xtb_thermo_v5.py`; validated on H2O vs native xTB RRHO); **dsp** — ORCA
r2SCAN-3c/SMD(DCM) single points (`outputs/dft_sp_ledger.json`); **hyb** — DFT SP + xTB G(1M) corrections.
Barriers ΔG‡ = G(TS) − G(local reactant).

**Absolute helicity anchor** (`outputs/anchor_check.json`, `outputs/fold_bridge.json`, re-checked on v5 in
`outputs/b5opt_qc.json`). Canonical right-handed helix calibrates **s > 0 ⇔ P**; builder seed tags proved
unreliable, so all fold labels derive from the anchor. On the rebuilt boxes τ(C3–Cb–Ca–N2) = **+72.55°
(fold p) / −72.55° (fold n)** — exactly antisymmetric, re-anchoring fold p as the (M)-forming channel.

---

## 2. The corrected closure manifold (v5)

### 2.1 The free core is helicity-blind (rigorous)

GFN2 tight optimizations + fresh Hessians + ORCA SPs on both mirror folds:

| stage | fold split (n − p), dsp | fold split, scr | imag modes |
|---|---|---|---|
| S3 (η²-alkyne) | **−0.0002 kJ/mol** | −0.0001 | 0 / 0 |
| S4 (vinyl target) | **+0.0071 kJ/mol** | −0.0001 | 0 / 0 |
| S5 (cyclized) | **+0.0003 kJ/mol** | 0.0000 | 1 (−6.6) / 1 |

Because the +1 core [CpIr(C,N)(alkyne)]⁺ boxes are *constructed* as Cartesian mirror images, their
energies are identical to numerical noise (< 0.01 kJ/mol at both layers). **No fold preference of the free
catalyst core exists or can exist** — all atroposelection must come from ligand-bound (diastereomeric)
boxes. This supersedes the first-pass fold-split table (−175.5/+155.9 kJ/mol: artifact of drifted boxes).

### 2.2 Saddle identification on v5: honest failure, scan bounds instead

Sella refinements of TS2/TS3 on v5 seeds give first-order saddles whose **imaginary modes are not the
reactive coordinates**: TS2 (−48.0 cm⁻¹) projects −3.6/1000 on C3–Cb but +158/+242 on Ir–Cb/Ir–C3
(alkyne *migration*); TS3 (−192.3 cm⁻¹) projects −670/+411 on C3–Cb/Ca–Cb (alkyne *rotation*), only
−9.7 on N2–Ca (`outputs/ts_modes_v5.json`). The CMD TS1_0 Sella candidates have 0 imaginaries. A 9-image
NEB (S3→S5) crashed the xTB SCC at image 7; the RE-opening scan from the S5 seed aborted at point 0
(internal-coordinate rebuild instability). **Therefore the two product-forming barriers are reported as
relaxed-scan upper bounds**, not located saddles:

| coordinate (from v5-S3_p) | profile | scan bound | endpoint |
|---|---|---|---|
| **C–N closure N2–Ca** 2.40 → 1.50 Å | monotone rise then descent to a minimum | **48.9 kJ/mol** (max at 1.90 Å) | **−59.6 kJ/mol** |
| **insertion C3–Cb** 2.51 → 1.55 Å | maximum at 1.74 Å, no minimum at target | **254.2 kJ/mol** | **+209.7 kJ/mol** |

(`outputs/v5/scan_cn_p.json`, `outputs/v5/scan_ins_p.json`, consolidated in
`outputs/core_ladder_v5_final.json`; scans are fold-symmetric, so p/n bounds coincide.)
Corroborating geometry QC (`outputs/b5opt_qc.json`, `outputs/s2l_qc3.json`): the C–N-closed S5 retains
N2–Ca = **1.432 Å** after full GFN2 optimization while C3–Cb reverts to 2.479 Å; the designed 1.55 Å S4
vinyl target reverts entirely to an η²-alkyne rotamer (C3···Cb 4.47 Å). The insertion geometry — not the
closure — is what the semiempirical surface refuses to hold, identifying insertion as the difficult step.

### 2.3 Diastereomeric ligand-bound complexes S2L (the only legitimate helicity filter)

The 129-atom S2L boxes (C67H56IrN3OP, q = +1) were built by rigid 6-pose docking of the ligand frame onto
the v5 mirror-fold core pair (`code/dock_ligand.py`; formula-exact), then H58-repaired
(`code/repair_h58.py`; 4 of 11 boxes had drifted protons, worst 5.06 Å), GFN2-tight re-optimized, and
spicked at DFT level:

| comparison (n-best − p-best) | value | notes |
|---|---|---|
| **dsp (r2SCAN-3c/SMD)** | **+89.0 kJ/mol** | p_0 (−3271.27310 Eh) global diastereomer minimum → **(M)-fold favoured** |
| dsp, earlier unrepaired set | +70.4 kJ/mol | same sign, same scale |
| scr (GFN2-xTB) | −50.2 kJ/mol | sign flips — magnitude method-limited |

All four fold-best poses are verified minima (fresh GFN2 Hessians: 0 imaginary, softest 8.5–12.3 cm⁻¹;
`outputs/s2l_hess_summary.json`). Caveat retained: the DFT fold-best poses are *coordination isomers*
(Ir–C3 dissociated, nitrile N or Cp-C bound); the designed C,N-chelate pose pair (p_3/n_3) produced one
SCF failure and one 21 200 kJ/mol electronic-state collapse and was discarded. So the **direction** of the
ligand-controlled diastereoselection supports (M); the magnitude is not calibrated.

---

## 3. Results vs the four required questions (corrected)

### 3.1 Energetic + molecular account of helicene-skeleton formation

Connected ladder on the rebuilt manifold (dsp rel S3_p: S4 −20.0, S5 −17.4 kJ/mol; Sella candidates
+11.3 / +236.5 recorded but non-reactive): after CMD cyclometalation the alkyne binds as a true η²
π-complex (S3: Ir–Ca 2.124 Å, N2···Ca 2.444 Å; 0 imaginary, single component). The C–C bond of the new
ring must come from **migratory insertion**, which the surface treats as the bottleneck: ≥254 kJ/mol scan
bound, endergonic, geometry-unstable (S4/S5-seeds revert to η²-rotamers). The indazolo-fused ring is then
closed by **C–N reductive elimination** — facile (48.9 kJ/mol bound, −59.6 exergonic) and its product
geometry (N2–Ca 1.432 Å) survives optimization. The released (M)/(P) helicene enantiomers are exactly
degenerate (0.0 kJ/mol), so helicity is a kinetic outcome (§3.3). CMD itself is not the bottleneck
(219.9 kJ/mol on the clean fold; ligand penalty only +12.4).

### 3.2 Ligand effect on activation difficulty vs the controlled ligand-free comparison

Two distinct, separately measured effects:

1. **CMD electronic effect**: ligand *raises* the barrier by **+12.4 kJ/mol** (219.9 vs 207.5, fold n,
   dsp; the p-fold pair remains excluded as distorted). The phosphine-oxide arm is not an electronic CMD
   accelerator in this model.
2. **Diastereoselective binding effect (the decisive one)**: because the free core's fold split is a
   symmetry zero (§2.1), the entire ligand effect on *which fold reacts* lives in the S2L manifold:
   **+89.0 kJ/mol (M)-fold preference at the trusted DFT layer** (§2.3). A ligand-free ladder can, by
   construction, show no such selection.

### 3.3 Computed origin of the observed (M)-helicity

- **Proof of where selection cannot come from**: exact mirror construction of the free +1 core → fold
  splits ≤0.007 kJ/mol (ev-03). The old ΔΔG‡(RE) = +308 kJ/mol claim is withdrawn (drifted-geometry
  artifact; supersession record in `outputs/core_ladder_v5_final.json`).
- **Proof of where it does come from**: the ligand-bound cyclometalated complex is diastereomeric; its
  DFT-layer global minimum is on the (M)-forming fold by 89 kJ/mol (+70 on the independent earlier set),
  and the (M)-fold geometry is the one whose bridge dihedral (τ = +72.55) leads to the anchor-assigned
  (M) product family. The downstream closure on that fold is facile (48.9 kJ/mol), so folding selection at
  the cyclometalated stage is kinetically competent (Curtin–Hammett-type funnel).
- **Honesty flags**: the semiempirical layer reverses the sign (−50.2); fold-best poses are coordination
  isomers rather than the designed chelate; and no ligand-bound closure saddle was located. The claim is
  therefore *direction only* — consistent with 91% ee (8.2 kJ/mol equivalent) in sign, not in scale.

### 3.4 Hardest tested product-forming step — does it coincide with helicity setting?

**No.** The hardest tested product-forming transformation is the **alkyne migratory insertion**
(≥254.2 kJ/mol bound, endergonic +209.7, unreproducible geometry), which merely *gates the flux*. The
helicity-setting stage is elsewhere: fold selection happens at **ligand binding to the cyclometalated
core** (S2L diastereomer preference, 89 kJ/mol DFT), and the helix is *locked* later by the much easier
**C–N reductive elimination** (48.9 kJ/mol). Neither coincides with insertion; the first-pass answer
("insertion hardest, RE sets helicity") survives only in its first half — the RE-saddle attribution is
replaced by ligand diastereoselection because the free-core RE saddle is helicity-blind by symmetry.

---

## 4. Deviations and quality flags (full list in `report/results.json → limitations`)

1. **No verified reactive saddle on the rebuilt manifold** — TS candidates fail mode-projection; NEB
   crashed (SCC); closure barriers are relaxed-scan upper bounds at GFN2 quality, with no DFT point-wise
   correction along the scan.
2. First-pass fold-split/ΔΔG‡ numbers superseded (retained as revision record); the unaffected first-pass
   CMD fold-n pair and released-product degeneracy carry forward.
3. S2L magnitudes sign-inconsistent across layers; designed-chelate SPs invalid (discarded); fold-best
   poses are coordination isomers.
4. Absolute heights overestimate the 50 °C system (soft counterion-clad surface); only same-layer
   comparisons used; observed ee quoted via its 8.2 kJ/mol two-channel equivalent, never "reproduced".
5. xTB quasi-harmonic thermo (H2O-validated program) instead of DFT frequencies; SMD(DCM) at SP level;
   AgOTf/H2O reduced to the balanced triflate inventory; p-fold CMD set remains excluded.

## 5. Evidence index (primary)

Corrected consolidation `outputs/core_ladder_v5_final.json` (job_cd0c7d9de74a4c85a47dea93ca052280) ·
v5 QC `outputs/b5opt_qc.json` (job_159db511506a46fb8c3c1260c0d1269a), `outputs/b5hess_summary.json`
(job_4b2d51d7e4124e03b6cfc4fec322bb79) · modes `outputs/ts_modes_v5.json` (job_5db95817c9ee43d7876eb63c150167b7) ·
scans `outputs/v5/scan_ins_p.json` (job_d5ec42f18f614e0e96f47f758b7b938b), `outputs/v5/scan_cn_p.json`
(job_98fcf0ad82994351995d626c22059b80) · S2L `outputs/s2l_qc3.json` (job_fc97e5662ec64bb29ccc043648046f38),
`outputs/s2l_hess_summary.json` (job_6129214b1fc5473ab10171d6cc3c717c), `outputs/dft_sp_ledger.json` ·
thermo `outputs/xtb_thermo_v5.json` (job_03454526d3c74133a82076bf0212968d) · anchor `outputs/anchor_check.json`,
`outputs/fold_bridge.json` · superseded record `outputs/fold_split.json`, `outputs/free_energy_analysis.json` ·
geometries `outputs/build5/`, `outputs/build5_opt/`, `outputs/build6/`, `outputs/dock2/`, `outputs/s2l_rep/`,
`outputs/s2l_ro/`, `outputs/xtb_opt/`, `outputs/xtb_fix/`, `outputs/xtb_sella/` · complete job trace
`outputs/execution_jobs/`, `outputs/action_batches/`, `outputs/tool_responses/`.
