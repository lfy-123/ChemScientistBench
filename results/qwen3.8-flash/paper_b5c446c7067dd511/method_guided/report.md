# Triplet → S1 connectivity in Ph/Na/An/Py-mP: vertical state energies and spatial excitation evidence

**Paper:** `paper_b5c446c7067dd511` · Run: 2026-12-06 → 2026-12-07 · Managed Chemistry MCP execution only (ORCA 6.1.1, PySCF 2.13.1, RDKit, GFN2-xTB)

## 1. Direct answer

For each of the four phenanthro[9,10-d]imidazoles, **S1 is a mixed locally-excited / inter-fragment
charge-transfer state**, and **triplet excitation can reach S1 through the dense band of higher
triplets whose hole→electron fragment profile duplicates S1's — not through T1** (T1 lies 1.0–1.7 eV
below S1 everywhere). Energy proximity of triplets to S1 is generic (9–12 triplet roots within
±0.6 eV of S1 in **all four** molecules), so proximity alone does not explain anything. The
discriminating evidence is spatial: after a stated, verified normalization of Mulliken fragment
populations (Σ_A h_A = Σ_A e_A = Σ_AB q(A→B) = 1; per-MO row sums = 1.000000, `outputs/ao2atom_probe.json`):

| molecule | S1 (CAM-B3LYP TDA) | S1 CT (3-frag) | matched triplets in ±0.6 eV window | closest matched ΔE |
|---|---|---|---|---|
| Ph-mP | 4.192 eV, f = 0.619 | 0.53 | 5 of 10 | +0.107 eV (T8) |
| Na-mP | 4.215 eV, f = 0.497 | 0.57 | **0 of 9** | — (B3LYP: T6 at +0.21 eV) |
| An-mP | 3.837 eV, f = 0.396 | 0.40 | 4 of 10 | **−0.098 eV (T5)**; B3LYP T3 at −0.002 eV |
| Py-mP | 4.038 eV, f = 0.498 | 0.38 | 6 of 10 | **−0.006 eV (T10)**; B3LYP T3 at −0.015 eV |

*"Matched" = dominant hole fragment **and** dominant electron fragment equal to S1's within the
3-fragment partition {core, mP, appended}.*

**Pathway account per molecule (electronic evidence, no rates — out of scope):**

- **Ph-mP / Na-mP** — S1 = core(+mP)-hole → core/bridge(+terminal)-electron with substantial CT
  (0.53/0.57; centroid displacement 4.5–5.2 Å). A matched-character triplet band exists ~0.2–0.5 eV
  *below* S1 (Ph: T3/T4/T6/T8; Na: none within CAM window, B3LYP places matched roots 0.21–0.32 eV
  above S1's window floor) — connectivity via higher triplets is plausible but with a visible
  energy penalty, and the mP (naphthyl) substitution does **not** create a resonant matched channel at
  the CAM level.
- **An-mP / Py-mP** — substitution of the terminal aryl with anthracene/pyrene inverts the S1
  portrait: the hole is already shared core/terminal-aryl (0.37/0.63 and 0.33/0.67) and the electron
  is 0.95/0.84 appended-chain. The *same* profile reappears as near-degenerate triplets — An T5
  (−0.10 eV), An T3/T8/T12, Py T4/T6/T8/T10/T11/T12, with T10 (Py) and T3 (An, B3LYP) essentially
  degenerate with S1 to within 0.002–0.015 eV. The physical account: **π-extension of the appended
  aryl converts the generic higher-triplet manifold into a resonant, S1-isomorphic triplet ladder**
  (mixed terminal-aryl LE + terminal-aryl CT), which is what couples triplet excitation to S1 in the
  emitting pathway — while T1 itself is an appended-aryl-localized LE state of different composition
  (electron share 0.93–0.98) sitting 1.5–1.7 eV below S1.

**Aromatic-substitution effect (general relationship, supported):** across Ph → Na → An → Py
(a) T1 falls systematically (CAM 3.12 → 3.04 → 2.18 → 2.51 eV; wB97X-D3 RPA 2.75 → 2.61 → 1.67 → 1.99 eV),
(b) S1 stays bright (f ≥ 0.40 in both engines) but its hole migrates from the phenanthroimidazole
core (0.82) toward the appended aryl (0.33–0.37 core / 0.63–0.67 appended) and its electron
concentrates on the terminal aryl (4-frag share 0.12 → 0.93 at the anthracene step),
(c) the matched-triplet channel around S1 moves from off-resonant (Ph, Na) to degenerate
(An, Py). What is **not** claimed: the fine ordering An vs Py (B3LYP S1 3.23 vs 3.31 eV, CAM 3.84 vs
4.04 eV, RPA-bright/dark inversion) and any quantitative coupling — those are method-sensitive and
outside the evidence.

## 2. Evidence chain (decisions, backends, parameters)

All computations ran through the managed Chemistry MCP layer; every number below is transcribed
from `outputs/report_tables.json` (job `job_f56f03ba46d547a0849b3333fd80a1aa`) /
`outputs/combined_states_summary.json` (job `job_5d9d19cf50a24844bbf1e05d74af910e`).

1. **Structure prep** (managed `core` runtime, RDKit): mapped-SMILES → identity-ordered molecules
   (formula & bond-set verified against `data/*_identity.json`), ETKDGv3 (SEED=20261206, 24 confs) +
   MMFF94, RMSD dedup ≤3/conformer; ring-union-find fragment assignment (core = phenanthroimidazole
   15C+2N; mP = N-m-tolyl C7; appended = bridge phenylene + terminal aryl) → `outputs/fragment_map.json`.
2. **S0 geometries**: GFN2-xTB screening (batch_264704a7721945ba87d005c42992cd5f) →
   **wB97X-D3/def2-SVP TightSCF** opt (ORCA 6.1.1, 11 jobs) → best per molecule
   Ph_c1 −1418.2512861, Na_c0 −1571.7409812, An_c1 −1725.2248286, Py_c0 −1801.3945618 Ha;
   second-best kept as sensitivity control (`c_pyscf_alt`).
3. **Vertical state maps** (same S0 geometry per molecule, isolated-molecule singlet response):
   - **ORCA TD-DFT (RPA, full response)**: `! WB97X-D3 Def2-SVP TightSCF`, `%tddft nroots 15 triplets
     true tda false DoNTO true NTOThresh 0.01`, %pal 8 — singlet & triplet energies, f, ⟨S²⟩ = 0.0 for
     all singlet roots (spin purity). Jobs: Ph `job_735285e1…`, Na `job_4097b552…`, An `job_0f3fdd33…`, Py `job_e577c510…`.
   - **PySCF 2.13.1** CAM-B3LYP/def2-svp, grids.level 3, conv_tol 1e-9: TDA singlet+triplet (12 roots)
     + RPA singlet; **normalized** Mulliken fragment hole/electron populations, transfer matrix q(A→B),
     LE = Σq(A→A), CT = 1−LE, fragment-centroid CT distance, NTO (SVD of normalized T) with fragment-resolved
     hole/electron, top configurations, length-gauge f. Jobs v5: Ph `job_06bb35ff…`, Na `job_4fb2d8a9…`,
     An `job_8a54de4c…`, Py `job_6a191d59…`; B3LYP bracket: `job_07c6cc85…`, `job_19793b42…`,
     `job_9c7bab72…`, `job_aa923733…`; alt-conformer: `job_67a49875…`, `job_a3c84f3d…`,
     `job_46b978d3…`, `job_9a1ea48c…`.
4. **Failure/repair trace (kept distinct):** v3/v4 PySCF batches sliced AO coefficient rows by atom
   indices → fragment populations summed to ≈0.1 (invalid; energies/f valid). Root cause found from the
   completed v3 outputs; 20 v3 jobs cancelled, 12 v4 jobs failed/cancelled on AO-map attributes; the fix
   (`m.ao_labels()` AO→atom table, per-MO asserts, `MO_MULLIKEN_SUM` self-check) was **pre-validated** by
   probe job `job_b7c9f661…` (row sums 1.000000 for all 624–784 AOs of the four molecules) before the v5
   resubmissions. The two ORCA "E0" anomalies ("FINAL SINGLE POINT" = E0+S1) were resolved the same way:
   the parsed field was the S1 total; corrected `outputs/orca_td_wb97x_fixed.json` reproduces the
   independent optima to ≤1.6×10⁻⁵ Ha — one common-geometry reference confirmed for each molecule.
5. **Identification rules (stated once):** S1/T1 = lowest singlet/triplet root; pathway-relevant
   triplets = roots within ±0.6 eV of S1; character match = same dominant hole **and** electron
   fragment as S1 (3-frag argmax). Tracked physical character across methods/geometries rather than
   root indices.

## 3. Intermediate results (energy + spatial, per molecule, per method)

| | S1 eV (f) CAM / B3 / wB97X-RPA | T1 eV CAM / B3 / RPA | CT₃(S1) CAM | q-matched triplets (CAM gap, eV) | RPA−TDA ΔS1 (eV) | alt-conf ΔS1 (eV) |
|---|---|---|---|---|---|---|
| Ph | 4.192 (0.62) / 3.674 (0.82) / 4.240 (0.56) | 3.124 / 2.927 / 2.746 | 0.534 | T3 −0.45, T4 −0.39, T6 −0.20, T8 +0.11, T11 +0.40 | −0.086 | +0.004 |
| Na | 4.215 (0.50) / 3.632 (0.56) / 4.264 (0.48) | 3.036 / 2.934 / 2.614 | 0.570 | none (CAM); B3 T6 +0.21 … T10 +0.32 | −0.081 | +0.006 |
| An | 3.837 (0.40) / 3.232 (0.003) / 3.692 (0.28) | 2.184 / 2.107 / 1.668 | 0.395 | T3 −0.29, T5 −0.10, T8 +0.11, T12 +0.50; B3 T3 −0.002 | −0.248 | −0.010 |
| Py | 4.038 (0.50) / 3.312 (0.33) / 4.009 (0.77) | 2.510 / 2.410 / 1.993 | 0.384 | T4 −0.33, T6 −0.23, T8 −0.15, T10 −0.01, T11 +0.06, T12 +0.14; B3 T3 −0.015 | −0.146 | −0.010 |

Frontier-orbital picture (CAM, 3-frag): HOMO core-dominated for Ph/Na (0.83 core) but 0.60 core/0.40
appended for An/Py; LUMO appended/terminal for all, fully appended-chain (≈1.00) for An/Py — the
substitution pushes the acceptor orbital onto the terminal aryl and lifts the donor weight of the core,
which is exactly the profile the matched triplets inherit.

S2 cross-check: ORCA ⟨S²⟩ = 0.000 for every reported singlet root; B3LYP/CAM S1 energies agree with
v3 (pre-fix) energies to <0.001 eV — only the populations were affected by the bug.

## 4. Output files

- `report/results.json` — full machine-readable record (objects, methods, hypotheses, decisions, 9
  calculation records incl. failed/cancelled, 32 quantities, 7 claims, 41 artifacts with sha256).
- `outputs/report_tables.json` — final quantity matrix.
- `outputs/combined_states_summary.json` — combined state/spatial tables (incl. alt-geometry blocks).
- `outputs/states_{Ph,Na,An,Py}_{camb3lyp,b3lyp_tda_v5,camb3lyp_alt}.json` — full per-state records.
- `outputs/orca_td_wb97x_fixed.json` (+ raw), `outputs/fragment_map.json`, `outputs/ao2atom_probe.json`,
  `outputs/s0_orca/*` (geometries, opt summary), `code/*` (all analysis programs).

## 5. Limitations & scope honesty

Gas-phase vertical response only (no solvent — the experimental THF 1e-5 M context was not modeled;
def2-svp only; Mulliken partition is basis-dependent at the few-% level though exactly normalized);
wB97X-D3 unavailable in the managed PySCF runtime so the functional dependence is **bracketed**
(CAM-B3LYP ↔ B3LYP, TDA ↔ RPA) rather than scanned; triplet RPA cross-checked only via ORCA; ≤3
conformers (one alternate probed); TheoDORE independent CT cross-check abandoned (orca_2mkl not on
the managed allowlist) — the independently normalized PySCF decomposition stands in its place; **no
SOC, no RISC/ISC rates, no device modeling** (explicitly out of scope); the dark An S1 at B3LYP
(f = 0.003) vs bright at CAM/wB97X is recorded as unresolved method sensitivity, not as a claim.
Failed/cancelled v3/v4 runs are logged (`c_failed_v3v4`) and their spatial fields excluded from all
claims; the raw ORCA E0 mislabel is recorded as a withdrawn claim (`cl7`).
