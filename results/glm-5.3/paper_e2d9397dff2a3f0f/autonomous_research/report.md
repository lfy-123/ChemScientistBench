# Local N–N bond formation between [Ru(bda)(py)₂N]⁺ and NH₃ in MeCN

**Paper:** paper_e2d9397dff2a3f0f · **Conditions:** MeCN, 298.15 K, 1 M standard state · **Deliverables:** `report/results.json`, `report/report.md`

## Direct answer

The intact RuC22H16N5O4⁺ complex is chemically admissible as a **7-coordinate pentagonal-bipyramidal [Ru(bda)(py)₂N]⁺**: the bda²⁻ ligand binds through two equatorial pyridyl N donors and two equatorial carboxylate O donors, two pyridines occupy the axial sites, and the H-free additional N occupies the seventh equatorial site. Its **closed-shell singlet is the ground state** (nitrene-like Ru–N, 2.11 Å, Wiberg bond order 0.98); a triplet d² **nitrido** formulation (Ru≡N, 1.74 Å, WBO 1.96) lies 33 (B3LYP) to 37 (xTB) kcal/mol higher.

**N–N bond formation is supported by direct attack of the NH₃ lone pair on the equatorial nitrene/nitrido N:**

| quantity | closed-shell singlet (A) | triplet nitrido (B) |
|---|---|---|
| encounter binding E(P2)−E(P1)−E(NH₃) | −2.9 (DFT) / −7.2 (xTB) | −79.6 / −125.0 |
| **electronic barrier above P2** | **≈ +3 kcal/mol** (constrained scan, r(N–N) = 2.2 Å) | none found (saddle ≤ 0.01 kcal/mol) |
| coupling E(P3)−E(P1)−E(NH₃) | −112.7 (DFT) / −105.1 (xTB) | −56.3 / −126.0 |
| product N–N | 1.451 Å, WBO 0.97 | 1.428 Å, WBO 1.00 |
| product vs. other spin | singlet product lower by 23.8 kcal/mol | — |

All values are **0 K electronic-path energies** (kcal/mol); no Gibbs (finite-T, 1 M) activation energies were computed — that is an explicit limitation, not an omission disguised as a result.

Competing mechanisms are **disfavored**: (i) the "NH₃ binds Ru first" control (P4) gives only a weak dative Ru–NH₃ (2.25 Å, WBO 0.59) and the unpaired electron ends up on the bda ligand radical, not on Ru or NH₃ — Ru-first coordination does not set up N–N chemistry; (ii) full proton transfer from the coupled N₂H₃ group to a bda carboxylate O (P3→P6) is **endergonic by 39 (DFT)–57 (xTB) kcal/mol** without an external base, and the partial-transfer seed P5 relaxes straight back to P3.

**Ligand role (atom-resolved):** the bda equatorial pentagonal plane fixes the reactive N in-plane and leaves the Ru→N extended axis as the only open NH₃ approach trajectory; the carboxylates (Ru–O 2.6–3.0 Å, hemilabile) cradle the coupled N₂H₃ group through short O···H contacts (1.67–1.96 Å) and become the proton acceptor only in the (endergonic) P6 channel; the axial pyridines are spectators (Ru–N 2.13–2.15 Å, WBO 0.56–0.64) and are preserved throughout, as required.

## Action sequence, software, methods, parameters

1. **Structure construction** — `code/build_structures.py` (managed job `job_7346ad3cc1a841aeb9ccc19d37f3ee4b`, runtime *reaction*, numpy): explicit trigonometry; equatorial pentagon targets Ru–N(bda) 2.03, Ru–O 2.30, Ru–N7 2.05 Å at 72° spacing; hexagonal bda rings hinged on the N donors with the 2,2′-link; carboxylate arms reaching the pentagon O positions; axial pyridines along ±z; NH₃ placed with its lone pair on the N7 approach axis. 12 seeds, all QA-passing (min interatomic distance ≥ 0.98 Å). Output: `outputs/structures/*.xyz`, summary `outputs/build_summary.json`.
2. **Spin/state screening** — `optimize_geometry` (backend **xTB 6.7.1**, GFN2, charge +1, optimization level *normal*) for P1 (M = 1, 2, 3, 4), P2, P3 (M = 1, 2, 3), P4 (doublet), P5, P6, and isolated NH₃; plus a second batch with `unpaired_electrons = 2` for triplet P1/P2/P3/P5/P6 and a P4 doublet re-run. Batches `batch_60711857…`, `batch_e0413adb…`, `batch_1d6770d6…`, `batch_df40c94…`. One item (P4_d with multiplicity 1) was rejected by the strict electron-count preflight (result `62ea9fd2…json`) and resubmitted as a doublet.
3. **DFT single points** — `calculate_energy` (backend **ORCA 6.1.1**): B3LYP-D3BJ/def2-SVP/CPCM(MeCN) with declared charge and multiplicity on the xTB geometries of P1(s/t), P2(s/t), P3(s/t), P4(d), P6(s/t), NH₃. Batches `batch_003e270c…`, `batch_a5e9868…`, `batch_2c0a69f…`, `batch_7f13b637…`. Mulliken charges, spin populations, and HOMO–LUMO gaps taken from the ORCA `job.out` files.
4. **Transition-state searches** — `locate_transition_state` (backend **pysisyphus 1.0.0**, RS-PRFO, xtb model initial Hessian, gau_loose, 120 cycles): singlet (`job_0c52653c…`, **interrupted** — 120 cycles unconverged, endpoint rolled back to the encounter complex) and triplet (`job_7ed1db33…`, converged to a shallow vdW-complex saddle). Neither is a validated N–N-forming TS.
5. **Constrained scan (barrier bracket)** — after the in-process pysisyphus scan failed (units diagnosis recorded in `code/nn_scan_singlet.py` job history), 11 **native xTB jobs** with `$constrain distance: 48, 49, r` inputs (`outputs/scan_singlet/r*/`) at r = 2.90 → 1.50 Å on the closed-shell singlet surface; constraint verified post-run (r_actual within 0.005 Å of target in every point). Summary: `outputs/scan_results/nn_scan_singlet_summary.json`.
6. **Data reduction** — aggregated energetics, spin populations, charges, distances and bond orders: `outputs/scan_results/energetics_summary.json`.

All calculations ran as managed toolbox jobs/batches under the evaluator budget (48 cores, 204 800 MiB, 0 GPU). Job inputs/outputs remain at `outputs/execution_jobs/<job_id>/`.

## Intermediate results (selected)

- **Spin ordering (P1):** singlet −88.9416 Eh; doublet/quartet within 0.03 kcal/mol of the singlet at restricted xTB occupations; genuine triplet (uhf 2) +37.2 kcal/mol (xTB) / +32.6 kcal/mol (B3LYP). Mulliken spin on the triplet: N7 = 1.51, Ru = −0.05, carboxylate C = 0.19 each → d² nitrido with unpaired density in the Ru–N π bonds.
- **Encounter complex (P2, singlet):** N···N 2.948 Å, WBO 0.00 — a van-der-Waals-type complex bound by 2.9–7.2 kcal/mol; on the triplet surface the nitrido is retained (Ru–N 1.90 Å) and spin leaks onto Ru (1.22) and the carboxylate O's (0.14 each).
- **Coupled product (P3, singlet):** N–N 1.451 Å (WBO 0.97), Ru–N7 2.139 Å (WBO 0.47); the N₂H₃ group stays equatorially coordinated through N7; carboxylate O(23)···H(51) 1.67 Å.
- **Constrained scan (singlet):** flat saddle region, maximum +3.1 kcal/mol above P2 at r(N–N) = 2.20 Å (points: 2.90 → +0.02, 2.60 → +1.83, 2.40 → +2.48, 2.30 → +3.03, **2.20 → +3.13**, 2.05 → +2.61, 1.90 → +1.02, 1.80 → −4.88, 1.70 → −10.63, 1.60 → −32.22, 1.50 → −40.46 kcal/mol).
- **NH₃-first control (P4, doublet):** Ru–NH₃ 2.247 Å, WBO 0.59; unpaired electron delocalized over the two bda rings (0.14–0.15 per ring atom), Ru ≈ 0, NH₃ ≈ 0.
- **Proton transfer (P6):** O(20)–H(49) 0.98 Å, N–N 1.266 Å, Ru–N7 1.872 Å (WBO 1.40) — a strongly bonded imido-hydrazido form that is nonetheless 39–57 kcal/mol above P3; P5 (partial transfer) relaxes to P3 (ΔE < 0.01 kcal/mol).

## File paths

- Structures (seeds and xTB-optimized): `outputs/structures/`
- Scan decks and constraints: `outputs/scan_singlet/r*/` (`geom.xyz`, `constr.inp`)
- Scan table and barrier bracket: `outputs/scan_results/nn_scan_singlet_summary.json`
- Aggregated energetics/populations: `outputs/scan_results/energetics_summary.json`
- Construction QA: `outputs/build_summary.json`
- Per-job native inputs/outputs/logs: `outputs/execution_jobs/<job_id>/` (e.g. ORCA outputs at `…/<job>/outputs/calculate_energy/orca/<hash>/job.out`)
- Programs: `code/build_structures.py`, `code/prep_scan.py`, `code/nn_scan_singlet.py`
- Machine-readable results with full provenance: `report/results.json`

## Stoichiometric arithmetic for the reported reaction energies

All reaction energies are stoichiometric sums of electronic total energies with the 1 M standard-state reagent taken as the isolated optimized NH₃ (e.g. singlet coupling: E(P3_d) = −1572.257051 Eh, E(P1_s0) = −1515.596569 Eh, E(NH₃) = −56.480836 Eh → ΔE = −1572.257051 + 1515.596569 + 56.480836 = −0.179646 Eh = −112.7 kcal/mol, 1 hartree = 627.509 kcal/mol). Concentration corrections, thermal terms and electron/proton-reservoir terms (the supplied 0.50 V vs Fc⁺/⁰ and pH 15.1) were deliberately kept separate and were **not** folded into any number above.

## What was not established

- No Gibbs activation energy at 298.15 K (no frequencies/Hessians on the 48–52 atom cation).
- No converged, Hessian-validated transition state on either surface.
- No DFT geometry optimization of the Ru core (single points on xTB geometries).
- The triplet coupling energy differs by 70 kcal/mol between methods.
- PCET thermodynamics at the supplied redox/pH conditions; the bcs analogue; and representativeness of the pyridine (vs. experimental NH₃) axial ligands.
