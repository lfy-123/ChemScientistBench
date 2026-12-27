# Dye 2a — acid–base optical and NMR response: computational investigation

**Paper:** paper_988bc12ae3768679 · **All computations** executed as managed Chemistry
MCP jobs (ORCA 6.1.1 native jobs, xTB/RDKit/analysis programs on the programmable layer).
No local Python was used for scientific analysis; 110 engine starts, ≈186 core-hours.

## Direct answer

The combined switch (water UV–vis 350 nm pH 2 → 440 nm pH 14; DMSO ¹H NMR ortho-H
6.95 → 6.80 → 6.10 ppm vs TMS) is explained by **two coupled molecular changes**:

1. **Net change of proton inventory** (20 H parent inventory → 21 H cations → 19/18 H anions):
   - *Base side:* double dephenolization (M2, and its bonding isomer TM2) gives the largest
     **uniform** ortho-H upfield shift, computed mean −0.90 ppm vs neutral (observed base−neutral
     = −0.70 ppm), spread 0.76/0.67 ppm; first deprotonation pKa ≈ 9.2 at **O58** (site preference
     M1 over M1b by ~8 kcal/mol; single phenolates are strongly *asymmetric*, spread 1.1–2.0 ppm —
     they cannot give one uniform shifted line). Bands 481–482 nm (f = 3.1–3.2).
   - *Acid side:* mono-protonation at azo N gives downfield ortho-H shifts
     (A_N34 +0.26, A_N35 +0.22, A_N33 +0.14, A_N36 +0.11 ppm; observed acid−neutral = +0.15 ppm)
     — correct direction, A_N33 essentially exact (+0.14 vs +0.15). Optically, however,
     **no 21-H model reaches 350 nm** (best cation band 364.5 nm, f = 1.20, A_N33; A_N34 449.3 nm,
     A_N35 479.3 nm, A_N36 507.8 nm): the computed acid side red-shifts instead of blue-shifting.
     This mismatch is retained, not fitted away.
2. **Internal proton/bonding rearrangement within the *unchanged* 20-H inventory**:
   azo → **bis-hydrazone tautomerization (T2)** alone reproduces the principal base-like switch:
   strongest band **442.8 nm, f = 3.88** (2.8 nm from the observed 440 nm band — the closest of
   all 22 species), NTO pattern H136→L137 (weight 0.77, π→π* across the full quinoid
   N–N=C–ring bridge), and a **uniform** four-proton ortho-H upfield shift
   (6.44–6.49 ppm, mean −0.637 ppm vs N, spread 0.75 ppm).
   By contrast the mono-hydrazones (T1/T1r) switch only *one* ring (−0.75 ppm on the hydrazone
   side, +0.1 on the azo side; spread 0.94–1.51 ppm) and the internal H-transfer zwitterion
   Z1 (N12–H → N34) fails both observables (weak 540.6/499.7 nm bands; ortho mean −0.07 ppm).

**What the evidence distinguishes:** within the model space computed, *yes* — redistribution
at constant proton count can carry the 440 nm + uniform-upfield base signature (T2), so a
single matching band/line does **not** prove net proton exchange. What *cannot* be replicated
without inventory change: (i) the observed acid-side downfield NMR direction with a blue
optical band (no model, neutral or cationic, gives 350 nm; the closest joint acid candidates
are N itself, B_N, A_N33 — all with explicit residuals), and (ii) the *reversibility across
three distinct levels* on the observed pH scale, which the balanced-proton thermodynamics
reproduces as pool transitions: pH 2 = 21-H azo-N cation pool (A_N34 91%, A_N35 9%);
pH 14 = 20-H hydrazone pool (T1r 48%, T1 35%, T2 17%) with 18-H dianions <0.2%. Because the
computed neutral-pool energetics put T2 *below* N by ~9 kcal/mol (r2SCAN-3c/SMD, no ZPE),
the model over-stabilizes hydrazones; conclusions are therefore *mechanistic* (what the
rearrangement does to the observables) rather than absolute-population claims.

**Species assignments (joint optical + NMR, per solvent):**
- Acid-responsive (water optics + DMSO NMR direction): azo-N protonated cations, best **A_N33**
  (λ 364.5 nm f 1.20; Δδ +0.14 ppm) — retained mismatch: band still 14 nm red of 350 nm and
  the other mapped protons spread 1.26 ppm.
- Base-responsive: **M2/TM2** if net 2H-inventory change (uniform −0.90 ppm, 481–482 nm), or
  **T2** if the inventory is conserved (−0.64 ppm uniform, 442.8 nm f 3.88). The single
  observed 6.10 ppm line does not separate them; the 440 nm intensity profile favors T2
  (largest f of any species), the shift magnitude favors M2/TM2. A single matching peak cannot
  establish a unique site — the joint scoring (nm/40 + ppm/0.2) gives base-side ranking
  M2 1.53, TM2 1.56, T2 1.89, and neutral-inventory-only ranking T2 1.89 ≫ T1 3.85, Z1 6.16.

## Action sequence (all managed jobs)

| Stage | Tool | Jobs |
|---|---|---|
| Species construction (17 mapped species) | submit_analysis_program (RDKit, runtime core) | job_ca031714be3b45d283ee53b8ab35e5a5 (keys build-species-2a-v1/v2 failed → v3) |
| Extra cations C_Q57, C_N34H2, C_T1N33 | submit_analysis_program | job_db4ac68d67904a4e9a9690289e3c605c |
| xTB GFN2 screening, per-charge batches (declared charge, unpaired_electrons) | submit_action_batch_async | batch …-v2 series |
| Chained r2SCAN-3c Opt SMD Water→SMD DMSO (22 species) | submit_native_job orca | e.g. N job_f1833e80…, T2 job_d1eaded7…, M2 job_09c0f444…, TM1 job_808c5be9… |
| TD-DFT CAM-B3LYP/def2-SVP SMD water nroots 15 DoNTO (20 species) | submit_native_job | job_map + outputs/evidence/job_registry.json |
| GIAO TPSS/pcSseg-1 SMD DMSO + TMS reference (21 sets) | submit_native_job | v1 decks rejected (keyword order) → v2 succeeded |
| Evidence parsing / thermo / joint scoring / per-proton diffs | submit_analysis_program | job_5a2b69f1…, job_be827a6a…, job_e239ffa6…, job_64736589… |

## Methods and parameters (fixed conventions)

- **Electronic-state policy:** singlet (multiplicity 1), electrons = 274 − charge, charge
  declared in every action `method_spec` and native deck (`xyzfile q m`).
- **Geometry:** ORCA 6.1.1 `! r2SCAN-3c Opt`, chained `$new_job` SMD **Water** (optics
  pipeline) → SMD **DMSO** (NMR pipeline); `%pal nprocs 4` = cpu_cores 4, `%maxcore 2400`.
- **Optics:** one consistent convention: `! CAM-B3LYP def2-SVP VeryTightSCF`,
  `%tddft nroots 15 DoNTO true NTOThresh 1e-3`, **SMD water**, on water-optimized geometries.
  Transitions from the electric-dipole fosc(D2) table.
- **NMR:** `! TPSS pcSseg-1 NMR VeryTightSCF`, SMD DMSO, `%eprnmr Nuclei = all H { Shift }`,
  δ = σ(TMS) − σ(H), σ_TMS = mean of 12 equivalent H = 31.5977 ppm (same level/solvent).
  Averaging convention: unweighted mean of the four mapped ortho-H adjacent to the phenolic
  groups (parent ids H45, H46, H55, H56); per-proton values and spread reported alongside.
- **Thermodynamics (balanced proton reference):** G_s(pH) = E(r2SCAN-3c/SMD) − n_H·μ_H,
  μ_H = −265.9 kcal/mol − 1.3644·pH (T = 298.15 K); Boltzmann grand populations over all
  pools (18/19/20/21 H); electronic-only (no ZPE) — stated limitation.

## Key intermediate results

Stationary energies: `outputs/evidence/opt_energies.json` (water/DMSO, 22 species).
Full TD tables + NTOs + shieldings (mapped): `outputs/evidence/parsed_evidence_all.json`.
Joint residuals vs observations: `outputs/evidence/joint_summary_all.json`.
Per-proton differential shifts: `outputs/evidence/diff_nmr_table.json`.
Populations & pKa: `outputs/evidence/thermo_all.json`.

Headline bands (SMD water, strongest-f): N 385.9 nm f 1.97 · T1 437.0 f 1.74 ·
T1r 436.9 f 1.93 · **T2 442.8 f 3.88** · Z1 499.7 f 0.75 (weak) · A_N33 364.5 f 1.20 / 466.0 f 1.16 ·
A_N34 449.3 f 2.56 · A_N35 479.3 f 2.87 · A_N36 507.8 f 1.20 · A_O9 436.8 f 1.65 ·
A_O10 420.2 f 0.85 · AT 499.0 f 2.79 · C_Q57 468.0 f 1.84 · C_N34H2 437.5 f 1.50 ·
C_T1N33 466.2 f 1.85 · M1 474.1 f 1.73 · M1b 403.4 f 1.00 · B_N 381.7 f 2.24 ·
**M2 481.2 f 3.20** · **TM2 482.2 f 3.14** · TM1 472.4 f 2.50.

Ortho-H means δ (DMSO, TMS): N 7.101 · T2 6.464 · T1 6.855 · T1r 6.861 · Z1 7.033 ·
A_N33 7.237 · A_N34 7.358 · A_N35 7.316 · A_N36 7.209 · A_O9 7.287 · A_O10 7.161 · AT 6.570 ·
C_Q57 6.838 · C_N34H2 6.616 · C_T1N33 6.844 · M1 6.729 · M1b 6.583 · B_N 7.070 · TM1 6.337 ·
M2 6.200 · TM2 6.201 (observed: 6.95 / 6.80 / 6.10).

pKa (electronic + SMD, water, ±2–4): O58 phenol 9.2; O57 phenol 17.2; hydrazone N–H (T2→TM1)
16.4; second deprotonation ~16.6–17; conj-acid A_N33→N 9.2, A_N36→N 8.5, A_N34→N 16.3.

## Outputs

- `report/results.json` — schema-conformant evidence graph (22 objects, 7 methods,
  5 hypotheses, 4 decisions, 10 calculation records, 28 quantities, 5 claims, 41 artifacts
  with SHA-256, partial conclusion).
- Geometries `outputs/structures_orca/*.xyz`, `outputs/structures_opt/`, `outputs/structures_hy/`.
- Input decks `code/orca/`, `code/orca_tddft/`, `code/orca_nmr/`; programs `code/*.py`.
- Job logs indexed in `outputs/evidence/job_registry.json`.

## Honest failures / caveats

1. First NMR deck generation failed (EPRNMR-before-coordinates) — corrected v2 decks; early
   job ids superseded, all corrected runs converged normally.
2. One xTB batch wave rejected under the strict electronic-state policy (missing declared
   charge) — resubmitted per-charge; no results substituted.
3. **Acid-side 350 nm band is not reproduced by any computed species** (cations red-shift);
   reported as the central unresolved quantitative mismatch.
4. Computed T2 below N in the neutral pool contradicts the observed stability of the neutral
   azo-like form at intermediate conditions — absolute tautomer energetics are not calibrated
   (no ZPE/explicit water); used only mechanistically.
5. Water optics vs DMSO NMR treated as distinct solvent contexts; dominant microspecies need
   not coincide, and are reported per solvent.
6. Single reported NMR line per condition: comparisons use the 4-proton mean; per-proton
   residuals and uniformity spreads are given so alternative averages can be inspected.
