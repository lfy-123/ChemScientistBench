# Triplet-to-S1 connections in PIC emitters: an electronic-structure account across an aromatic-substitution series

**Paper:** `paper_b5c446c7067dd511` · **Date:** 2026-12-10 · **Scope:** isolated-molecule TD-DFT electronic evidence (no rates/kinetics/SOC numbers — declared out of scope)

---

## 1. Direct answer

**How can triplet excitation connect to S1?** In all four molecules the connection is **not** a direct T1 → S1 flip: T1 lies 0.87–1.30 eV below S1 (vertical) and 0.82–1.13 eV below S1 (adiabatic), so thermal T1 → S1 reverse intersystem crossing is endothermic by ~30–50 kT at 300 K. Instead, each molecule has a **PIC-core-localized higher triplet (T3–T5) essentially degenerate with S1**:

| molecule | nearest triplet to S1 | E(Tn) / eV | E(S1) / eV | \|S1−Tn\| / eV |
|---|---|---|---|---|
| Ph-mP | T4 | 3.380 | 3.447 | **0.068** |
| Na-mP | T5 | 3.479 | 3.400 | **0.079** |
| An-mP | T3 | 3.023 | 3.040 | **0.017** |
| Py-mP | T3 | 2.977 | 3.080 | **0.103** |

These near-degenerate triplets are compact PIC-core LE states while S1 has hole-on-PIC / delocalized-particle character; their energetic proximity (0.02–0.11 eV ≈ 1–4 kT) plus the spatial-character difference (El-Sayed-favorable in qualitative terms) makes a **hot-exciton-type Tn → S1 channel** the only electronically plausible triplet→singlet connection. The relaxed T1 cannot feed S1: at the T1 geometry the S1−T1 gap is even larger (1.1–1.5 eV).

**How does aromatic substitution affect this?** Appending larger acenes (phenyl → 1-naphthyl → 9-anthryl → 1-pyrenyl) acts mainly on the triplet side and on S1's character:
- T1 drops 2.567 → 2.533 → 1.738 → 2.018 eV and its electron (particle) migrates onto the appendage (aryl weight 0.09 → 0.73 → 0.98 → 0.95): the T1 character changes from PIC-core-delocalized (Ph) to appendage-localized (Na/An/Py).
- ΔE_ST(T1) consequently grows 0.880 → 0.867 → 1.303 → 1.062 eV (vertical).
- S1 descends 3.447 → 3.400 → 3.040 → 3.080 eV as its particle weight shifts onto the appendage (0.19 → 0.44 → 0.92 → 0.75): S1 becomes increasingly PIC→appendage charge-transfer-like, and An-mP loses most of its oscillator strength (f = 0.24 vs 0.70–0.85 for the others).
- **General trend vs fine ordering:** the trend (bigger acene ⇒ lower appendage-localized triplets, larger ΔE_ST, more CT-like S1, near-degenerate PIC-localized higher triplet preserved) is consistent across the series, but the ordering is **not strictly monotonic with acene size**: An-mP — not the larger Py-mP — has the lowest T1 and the largest ΔE_ST (anthracene's triplet is intrinsically lower than pyrene's), and Na-mP is nearly identical to Ph-mP because naphthyl- and PIC-localized triplets are near-degenerate there, giving Na-mP two low triplets (2.533 / 2.690 eV). The hot-exciton channel is most pronounced in An-mP (T3–S1 gap only 0.017 eV).

---

## 2. Objects

Four isolated molecules (charge 0, singlet S0 reference), sharing the PIC–(N-o-tolyl)2 scaffold with a C2-linked para-phenylene bearing the varied appended aryl:

| id | molecule | formula | appended aryl |
|---|---|---|---|
| obj_Ph | Ph-mP | C34H24N2 | phenyl |
| obj_Na | Na-mP | C38H26N2 | 1-naphthyl |
| obj_An | An-mP | C42H28N2 | 9-anthryl |
| obj_Py | Py-mP | C44H28N2 | 1-pyrenyl |

Fragment partition used for all spatial analysis (H-inclusive, 1-based atom ids from `data/*_identity.json`): **pic_core** (phenanthro[9,10-d]imidazole core) / **n_tolyl** (2× o-tolyl) / **phenylene** (para-phenylene bridge) / **aryl** (appended aryl). Verified to partition every atom exactly (`outputs/execution_jobs/job_54517c8ae2fb4338b75673d9dd07f26c/outputs/structures/fragments.json`).

## 3. Methods

| stage | program | level / settings |
|---|---|---|
| structure prep | RDKit (ETKDG seed 42 + MMFF94) | from identity JSONs; formula/connectivity/partition asserted |
| conformer check | CREST GFN2-xTB (`--quick`) | supplied geometries in global-minimum basin |
| S0 geometry (common reference) | ORCA 6.1.1 | B3LYP-D3BJ/def2-SVP, TightOpt/RIJCOSX, all converged |
| T1 geometry | ORCA 6.1.1 | UKS triplet, B3LYP-D3BJ/def2-SVP, TightOpt, all converged |
| S1 geometry | ORCA 6.1.1 (LibXC) | TDDFT B3LYP/def2-SVP **no D3** (D3BJ incompatible with the TDDFT-gradient module), NRoots 5, IRoot 1, FollowIRoot, all converged |
| vertical states | PySCF 2.13.1 | DF-TDDFT B3LYP/def2-SVP, 8 singlet + 8 triplet roots, SCF conv_tol 1e-9; NTOs via SVD of X+Y; Mulliken fragment weights of hole/particle; normalized fragment-pair matrices; CAM-B3LYP cross-check |
| adiabatic set | ORCA 6.1.1 (LibXC) | noD3 B3LYP/def2-SVP single points at S0 and T1 geometries + S1 optimized energies (dispersion-consistent) |

Hartree→eV: 27.211386245988. All numbers below are eV unless stated.

## 4. Vertical state ladders at the common S0 geometry (B3LYP DF-TDDFT)

| molecule | S1 (f) | T1 | T2 | T3 | T4 | T5 | ΔE_ST(S1−T1) |
|---|---|---|---|---|---|---|---|
| Ph-mP | 3.447 (0.853) | 2.567 | 2.951 | 3.273 | 3.380 | 3.564 | 0.880 |
| Na-mP | 3.400 (0.701) | 2.533 | 2.690 | 3.037 | 3.281 | 3.479 | 0.867 |
| An-mP | 3.040 (0.239) | 1.738 | 2.660 | 3.023 | 3.190 | 3.252 | 1.303 |
| Py-mP | 3.080 (0.681) | 2.018 | 2.609 | 2.977 | 3.278 | 3.321 | 1.062 |

**Excitation character (NTO hole → particle, Mulliken fragment weights):**

- **Ph-mP** — S1: hole PIC 0.81 → particle spread over PIC 0.39 / phenylene 0.40 / aryl 0.19 (bright, delocalized ππ*). T1: PIC/phenylene-delocalized (hole PIC 0.68, particle PIC 0.54). T4 (3.380, nearest to S1): PIC-localized (hole 0.73, particle 0.60).
- **Na-mP** — S1: hole PIC 0.75 → particle naphthyl 0.44 (+phenylene 0.29, PIC 0.24). T1: **naphthyl-localized** (0.70/0.73); T2 (2.690): PIC-localized (0.88/0.79) — two low triplets. T5 (3.479, nearest): PIC-localized (0.98/0.93).
- **An-mP** — S1: hole PIC 0.45/aryl 0.39 → particle **anthryl 0.92** (PIC→anthracene CT-like; f drops to 0.24). T1: **pure anthryl** (0.98/0.98). T3 (3.023, nearest, Δ 0.017!): PIC-localized (0.75/0.40); T4 (3.190): hole PIC → particle anthryl (0.80), same CT family as S1.
- **Py-mP** — S1: hole PIC 0.64 → particle pyrenyl 0.75. T1: **pyrenyl-localized** (0.95/0.95). T3 (2.977, nearest): PIC-localized (0.78/0.58); T4 (3.278): PIC (0.91/0.96).

## 5. Relaxed-state (adiabatic) evidence

| molecule | T1 adia | S1 adia | ΔE_ST adia | S1 at T1-geom | T1 at T1-geom |
|---|---|---|---|---|---|
| Ph-mP | 2.410 | 3.321 | 0.912 | 2.849 | 1.736 |
| Na-mP | 2.379 | 3.197 | 0.818 | 2.648 | 1.484 |
| An-mP | 1.733 | 2.863 | 1.130 | 2.539 | 1.077 |
| Py-mP | 1.968 | 2.902 | 0.934 | 2.626 | 1.373 |

Adiabatic set is dispersion-consistent (noD3 LibXC B3LYP/def2-SVP: S0/T1 single points + S1 optimized energies); a D3BJ optimization cross-check reproduces T1 adia within 0.02 eV (2.399/2.371/1.730/1.965). The emission-side S1−T1 gap at the T1 geometry (1.11/1.16/1.46/1.25 eV) confirms that relaxed T1 population cannot feed S1 thermally.

**CAM-B3LYP cross-check (vertical):** S1 3.935/3.955/3.463/3.663; T1 2.499/2.392/1.486/1.783; ΔE_ST 1.436/1.564/1.976/1.880. Ordering preserved; gaps larger as expected. Caveat: An-mP S1 becomes an anthracene-localized LE state at CAM-B3LYP (3.463 eV) rather than the B3LYP PIC→anthryl CT state — recorded as an unresolved functional-sensitivity question (hypothesis h_func, claim c6 withdrawn).

## 6. Per-molecule T→S1 account

- **Ph-mP:** T1 (2.567) is a PIC/phenylene-delocalized triplet, 0.88 eV below S1. The nearest triplet, T4 (3.380, Δ 0.068 eV), is PIC-localized; S1 is a bright delocalized ππ*. Connection: hot PIC-localized triplets (T3/T4) ↔ S1.
- **Na-mP:** two low triplets — naphthyl-localized T1 (2.533) and PIC-localized T2 (2.690); both ~0.7–0.9 eV below S1. T5 (3.479) sits 0.079 eV above S1 with PIC character — the hot channel. Borderline case: T1 character swap (PIC ↔ naphthyl) is nearly degenerate.
- **An-mP:** the clearest case. T1 is pure anthryl (1.738) — 1.30 eV below S1; the PIC-localized T3 (3.023) is only 0.017 eV from S1, and T4 (3.190) shares S1's PIC→anthryl CT character. Hot-exciton channel most favorable here.
- **Py-mP:** pyrenyl-localized T1 (2.018), 1.06 eV below S1; PIC-localized T3 (2.977) 0.103 eV below S1 provides the hot channel; S1 keeps high oscillator strength (0.681) despite 75% pyrenyl particle weight.

## 7. Failed / withdrawn attempts (kept distinct)

- `rec_prep_fail` — first structure-prep job failed (fragment partition omitted H atoms) → fixed and rerun (`outputs/execution_jobs/job_b52772083e2645fe93081f4e60d724e5/stderr.log`).
- `rec_tddft_pilot_fail` — two PySCF pilot failures (XYZ parsed as z-matrix; incomplete analysis code) → fixed (`.../job_5bb8b842180b4cbda14d4592f8b3c528/stderr.log`, `.../job_0aa5b3b41a194933878991660ad1fa85/stderr.log`).
- `rec_s1_deck_fail` — three ORCA S1-opt deck failures: `TDDFT`/`LIBXC` simple keywords invalid in ORCA 6.1.1; LibXC B3LYP third-derivative error → fixed with `%method Method DFT / Functional hyb_gga_xc_b3lyp` and no D3BJ (`.../job_d3289839b9f7464b8b6686473d977c96/stdout.log`, `.../job_efe9610e47644ec38b957777f6eb8baf/stdout.log`, `.../job_ce756b87c7bb40eb986500527cd5bde4/stdout.log`).
- Claim **c6** ("An-mP S1 is a PIC→anthryl CT state") **withdrawn** — supported at B3LYP but reversed at CAM-B3LYP; hypothesis **h_tadf** (TADF-type T1/S1 near-degeneracy) **rejected** by the computed gaps.

## 8. Limitations

Single-reference TD-DFT at def2-SVP (absolute energies carry ~±0.1–0.3 eV method error; trends are internally consistent); An-mP S1 CT/LE assignment is functional-sensitive; adiabatic S1 energies exclude dispersion (module incompatibility; consistent noD3 set used, D3BJ cross-check <0.02 eV); Mulliken-based fragment weights reliable to ~0.05; 8 roots per manifold; isolated-molecule limit (no environment/conformational ensemble beyond GFN2-xTB quick check); no SOC/rates/dynamics (out of scope).

## 9. Resources

55 engine starts (49 succeeded, 6 failed); Σ per-job wall time 393,111 s; Σ wall×cores ≈ 1,310 core-hours (12 cores per ORCA job, 2 per PySCF/analysis job). Source: `outputs/execution_jobs/*/status.json`.

## 10. Key artifacts

| artifact | path |
|---|---|
| compiled summary | `outputs/execution_jobs/job_070cc812dc874cf9a478a927479d5351/outputs/analysis/summary.json` |
| state table (96 states, energies + f + fragment weights) | `outputs/execution_jobs/job_070cc812dc874cf9a478a927479d5351/outputs/analysis/state_table.csv` |
| gap table | `outputs/execution_jobs/job_070cc812dc874cf9a478a927479d5351/outputs/analysis/gap_table.csv` |
| TDDFT result JSONs (12: S0 / T1-geom / CAM × 4 molecules) | `outputs/execution_jobs/job_768cecb4f69b49bd9e6ae11aca746f4c/outputs/tddft/Ph-mP_S0_result.json` … (full list with sha256 in `report/results.json`) |
| ORCA S0/T1 opt outputs (8) | `outputs/execution_jobs/job_849217b4e9b44770ad43943a0ff76d58/outputs/optimize_geometry/orca/38088ccd839a/job.out` … |
| ORCA S1-optimized geometries (4) | `outputs/execution_jobs/job_179daf9409dd4b29bea48fb77465e54a/S1opt_Ph-mP.xyz` … |
| noD3 single points (8) | `outputs/execution_jobs/job_4e9d1d0376e54612895975325881712b/stdout.log` … |
| analysis code | `code/prep_structures.py`, `code/tddft_analysis.py`, `code/prep_s1opt_inputs.py`, `code/prep_sp_inputs.py`, `code/compile_results.py` |

All 51 artifacts with SHA-256 hashes are enumerated in `report/results.json`.
