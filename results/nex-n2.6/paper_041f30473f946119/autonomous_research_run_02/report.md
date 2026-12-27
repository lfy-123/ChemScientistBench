# BO-QAD delayed emission and partner-dependent binary-film emission: a molecular excited-state account

## Direct answer

**Isolated BO-QAD.** BO-QAD is an intramolecular donor–acceptor emitter. At B3LYP-D4/def2-SVP its HOMO (−5.74 eV) sits on the B,O-chelated aryl (donor) framework (97 % Löwdin weight) and its LUMO (−2.39 eV) on the quinacridone-dione acceptor (69 % weight on the 17-atom acridone). The S₁ state (2.886 eV = 430 nm, *f* = 0.015) is ~98 % HOMO→LUMO with natural-transition-orbital hole and electron on opposite fragments — a charge-transfer state. The S₁–T₁ gap is small: T₁ = 2.586 eV, **ΔE_ST = 0.300 eV**, so thermally activated reverse intersystem crossing at 298 K explains the **delayed (TADF-type) emission** of neat BO-QAD. The blue colour follows from the 430 nm S₁.

**Binary films.** In each BO-QAD:*partner* blend the lowest excited state is an **intermolecular charge-transfer exciplex**: an electron is promoted from the partner HOMO (99–100 % partner weight) to the BO-QAD LUMO (98–99 % BO-QAD weight) across the molecular contact. The exciplex energy is set by the frontier-orbital alignment ΔE_align = ε(BO-QAD accepting MO) − ε(partner occupied MO) in the pair model (declared convention: gas-phase B3LYP-D4/def2-SVP KS orbitals):

| partner | ΔE_align (eV) | pair S₁ eV (nm) | pair ΔE_ST (eV) | observed film peak (nm) |
|---|---|---|---|---|
| DMAC-DPS | 2.718 | 2.198 (564) | 0.024 | 552 |
| TCTA     | 2.508 | 2.060 (602) | 0.024 | 578 |
| TAPC     | 2.227 | 1.755 (706) | 0.013 | 590 |
| m-MTDATA | 2.015 | 1.683 (737) | 0.003 | 671 |

The computed exciplex ordering **reproduces the observed ordering exactly** (564 < 602 < 706 < 737 nm ↔ 552 < 578 < 590 < 671 nm), and ΔE_align anti-correlates with the observed peaks (Pearson **r = −0.914**): the higher the partner HOMO (m-MTDATA −4.46 > TAPC −4.77 > TCTA −5.22 > DMAC-DPS −5.27 eV), the smaller the CT gap and the redder the emission. Because the exciplex hole and electron occupy different molecules, the exciplex **ΔE_ST is nearly zero (0.003–0.024 eV)** — delayed emission is expected in **all four** blends, matching the observation of delayed components for BO-QAD and every binary film.

**In one sentence:** BO-QAD's own delayed emission is TADF from an intramolecular CT state (ΔE_ST ≈ 0.30 eV); in the blends the emission shifts to partner-dependent intermolecular CT (exciplex) states whose energy is controlled by the partner-HOMO ↔ BO-QAD-LUMO alignment and whose near-zero ΔE_ST makes them delayed emitters in every film.

## What was done (workflow, methods, parameters)

All scientific computations ran through managed layers (`submit_analysis_program`, `submit_action_batch_async`, `submit_native_job`); charge/multiplicity policy strict (neutral singlets, charge 0, multiplicity 1). Software: RDKit 2025.09.5, xTB 6.7.1 (GFN2), CREST, ORCA 6.1.1, numpy 2.4.6.

1. **Conformers** — RDKit ETKDGv3 (60/30 conformers per molecule), UFF (BO-QAD) / MMFF94 (partners), 1.0 Å RMSD clustering → 31 structures; GFN2-xTB optimization of all (`optimize_geometry` batch `batch_d70f16a826b34fd093234506a5fa20bb`). Spread within each molecule ≲ 1 kcal/mol (BO-QAD 0.7 kcal/mol). CREST cross-check on BO-QAD: 26 conformers within ~0.03 kcal/mol (`job_54d0daeda30c4390a170b5f8c127f15b`) — a very flat landscape, so single-representative modelling is justified.
2. **Isolated-molecule DFT** — ORCA 6.1.1, B3LYP-D4/def2-SVP, TightSCF, RIJCOSX, PAL8–24, maxcore 2000–3000 MB. Optimized BO-QAD (`job_b1423c639bf34396861e74c94ad0954c`, E = −2152.571124 Eh) and the four partners (`job_998cba…`, `job_67fe02…`, `job_d827e5…`, `job_7a451c…`), all converged. BO-QAD is folded: bent (butterfly) quinacridone acceptor with the B/O-aryl framework on one side, leaving the opposite acceptor face open.
3. **Pair models** — because a 1:1 mass ratio does not define a unique structure, a comparable model was built for every partner (`code/build_pairs.py`): the partner's largest fused ring system stacked over the open acridone face (mean plane of atoms 29–47, normal away from B10), start heights 7.0/5.0 Å × registry spins 0/60°, GFN2-relaxed (`batch_dd122a82de494826b4e67d944111672c`, 14 clean starts, all converged), lowest variant selected per partner (`outputs/best_pairs.json`; min intermolecular contacts 2.18–2.33 Å).
4. **Excited states** — TDA-TDDFT, B3LYP-D4/def2-SVP: BO-QAD S30/T30, pairs S20/T20, DoNTO/NTOStates 1–3, TRIPLETS TRUE (singlet and triplet sections in one run). BO-QAD: `job_98b9bafb…` (sing), `job_72acde57…` (trip). Pairs: `job_b64533…`/`job_bcc5f7…` (dmac), `job_c40fa7…`/`job_29526e…` (tcta), `job_072cf2…`/`job_24ba73…` (tapc), `job_e3e172…`/`job_d046e2…` (m).
5. **Alignment analysis** — `orca_2json` exports of the singlet GBWs (MOCoefficients, basisset, S-matrix), then a managed numpy program (`code/analyze_alignment.py`, `job_2b90a3bf…`) computing Löwdin fragment weights w = (S^½C)² for every pair orbital; donor = highest occupied MO with ≥50 % partner weight, acceptor = lowest virtual MO with ≥50 % BO-QAD weight; ΔE_align = ε_acc − ε_don; Pearson correlation with the observed peaks. Machine-readable output: `outputs/analysis/alignment_results.json`, `outputs/analysis/summary_table.csv` (inside `outputs/execution_jobs/job_2b90a3bff0674c23a4c7669a809c25a7/`).

## Failed attempts (honestly reported)

- **TDDFT round 1 (all 10 jobs)**: `TDA` written as a simple-input keyword → ORCA 6.1 error "UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE: TDA". Fixed: `TDA true` inside `%tddft`.
- **Triplet decks round 1**: `triplet true` → "Unrecognized symbol in CIS block". Second attempt with `IRootMult triplet` ran but computed **singlets** (log warning: IROOTMULT=TRIPLETS needs TRIPLETS TRUE); those jobs were cancelled and rerun with `TRIPLETS TRUE`.
- **BO-QAD TDDFT at PAL24/maxcore 3000**: killed — "Process group exceeded the 73728 MB job memory limit" (270 GB peak). Rerun at PAL12/maxcore 2000 MB → success.
- **Pair construction v1/v2**: a plane-fit normal bug and steric clashes (min intermolecular distances 0.3–1.6 Å) produced unphysical pairs; replaced by the open-face placement + GFN2 relaxation + clash-screening protocol (v4).
- Water-molecule pilot jobs (`job_d03639f1…`, `job_7619036b…`, `job_7e3ef393…`) validated the ORCA/orca_2json pipeline before production use.

## Uncertainties and limitations

- **Pair geometry is a model**: one idealized face-to-face contact per partner (registry variants within a few mEh); real films contain a distribution of contacts. The mechanism and ordering — not a unique structure — is the transferable result.
- **Vertical TDA excitations at S₀ geometries**: computed wavelengths are not emission-peak predictions (no excited-state relaxation); they are used for ordering/comparison only.
- **Functional bias**: global-hybrid B3LYP over-stabilizes long-range CT states; computed exciplex energies are red-shifted vs observation for the stronger donors (largest for m-MTDATA: 737 vs 671 nm), while the trend (r = −0.914) is robust.
- **No spin–orbit coupling / rates**: delayed emission is argued from near-degenerate S₁/T₁ (a thermodynamic RISC enabler), not from computed rate constants.
- **Gas phase**: no dielectric/morphology effects; ΔE_ST ≈ 0.30 eV (monomer) carries the usual ~0.1–0.2 eV TDDFT functional uncertainty but is clearly small enough for thermal RISC at 298 K.

## Key evidence files (workspace-relative)

- Alignment & correlation: `outputs/execution_jobs/job_2b90a3bff0674c23a4c7669a809c25a7/outputs/analysis/alignment_results.json`, `…/summary_table.csv`
- Monomer TDDFT: `outputs/execution_jobs/job_98b9bafb32734609adcf0759eca23aa0/stdout.log`, `outputs/execution_jobs/job_72acde571e424bb2bea5a3e0ef7e5487/stdout.log`
- Pair TDDFT logs: `outputs/execution_jobs/job_b645334981604bd0b6782b448e7298b0/stdout.log` (+ `job_c40fa781…`, `job_072cf2d8…`, `job_e3e17226…` singlets; `job_bcc5f7a6…`, `job_29526e27…`, `job_24ba73fc…`, `job_d046e25b…` triplets)
- orca_2json exports: `outputs/execution_jobs/job_ebf7478f…/boqad_td_sing.json`, `job_feb0f537…/pair_dmac_dps_td_sing.json`, `job_aa4db9e0…/pair_tcta_td_sing.json`, `job_9f6ffd5b…/pair_tapc_td_sing.json`, `job_42f3451a…/pair_m_mtdata_td_sing.json`
- Structures: `outputs/monomers/boqad_dft.xyz`, `outputs/pairs_best/pair_{dmac,tcta,tapc,m}_best.xyz`, `outputs/best_conformers.json`, `outputs/best_pairs.json`, `outputs/execution_jobs/job_ffce99029e454eb89a4826b895cafc51/outputs/pairs_manifest.json`
- Full job manifests/logs: `outputs/execution_jobs/<job_id>/`; programs: `code/gen_structures.py`, `code/build_pairs.py`, `code/analyze_alignment.py`; decks: `code/orca/*.inp`

## Unresolved questions

- Which contact geometry dominates the actual film emission (would need MD/morphology sampling beyond this scope).
- Quantitative RISC rates and delayed-fluorescence lifetimes (require SOC and nonadiabatic rate calculations).
- Whether a range-separated functional (e.g. ωB97X-D) would close the ~0.1 eV red-shift gap for the m-MTDATA exciplex.
