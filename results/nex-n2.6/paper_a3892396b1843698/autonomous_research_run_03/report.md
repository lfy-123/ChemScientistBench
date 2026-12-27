# Kinetically favored rearrangement of dibutadienylcyclopropane **3a** — final report

**Paper:** `paper_a3892396b1843698` · **Schema:** `batch4.open_research.v2` · **Date:** 2026-12-10
**System:** cis-1,2-bis[(1*E*,3*E*)-buta-1,3-dien-1-yl]cyclopropane (**3a**, C₁₁H₁₄, neutral singlet, map_id 1…25)

---

## 1. Direct answer

**The Cope [3,3]-sigmatropic ring expansion is the kinetically favored rearrangement of 3a.**
It converts the cis-divinylcyclopropane core into **6,7-divinylcyclohepta-1,4-diene (P1)** over a forward
barrier of **ΔG‡ ≈ 20.5 kcal/mol** at 298 K (composite: DLPNO-CCSD(T)/def2-TZVP electronic barrier
**18.7 kcal/mol** on B3LYP-D3(BJ)/def2-SVP geometries + SVP Gibbs thermal-correction difference **+1.9 kcal/mol**).

The competing **[1,3]-shift** to 3-vinyl-4-butadienylcyclopent-1-ene (**P2**) was explored independently
(xTB NEB → DFT TS optimization → frequency verification). Its lowest transition state is **ring-opened**
(C1–C2 = 2.484 Å already broken; C2···C10 = 3.075 Å forming) and lies at **ΔG‡ = 33.3 kcal/mol**
(B3LYP-D3(BJ)/def2-SVP Gibbs) and **ΔG‡ = 37.7 kcal/mol** in the composite CCSD(T)+thermal protocol
(electronic barrier **39.2 kcal/mol**, T1 = 0.012) — **17–20 kcal/mol above the Cope TS at every level**.
Although P2 is the *most exergonic* product (CCSD(T) ΔE = **−18.5 kcal/mol** vs −12.0/−11.5 for P1), it is
**kinetically inaccessible**: the reaction arithmetic is

| species | ΔEₑₗ SVP | ΔG SVP | ΔEₑₗ TZVP | ΔEₑₗ CCSD(T) | ΔG‡ CCSD(T)+thermal |
|---|---|---|---|---|---|
| **3a conf01** (reference) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| **Cope TS** | +14.26 | +16.14 | +14.51 | **+18.66** | **+20.54** |
| **[1,3] TS** (ring-opened) | +34.82 | **+33.33** | — | **+39.19** | **+37.71** |
| P1_cis (Cope product) | −8.38 | −5.91 | −7.41 | −11.95 | −9.48 |
| P1_trans (Cope product) | −8.72 | −5.93 | −7.59 | −11.47 | −8.68 |
| P2 ([1,3] product) | −14.18 | −12.69 | −14.12 | −18.50 | −17.00 |

*All values in kcal/mol, referenced to the lowest reactant conformer conf01 (gas phase, 298.15 K, 1 atm).
Forward barriers are referenced to the reactant — TS-above-product differences are never used as barriers.*

## 2. Mechanism and electronic character (from evidence, not the spin label)

* **Concerted but asynchronous.** The Cope TS has exactly **one imaginary frequency (−260.99 cm⁻¹)**.
  Its eigenvector decomposes as (max-normalized bond projections): **C10···C13 +1.00** (forming bond),
  **C1–C2 −0.26** (breaking ring bond), C2···C10 +0.23, C1=C8/C2=C11 ±0.06 — the classic [3,3] pattern
  (two σ bonds swap while the two π bonds shift). At the TS, C1=C8 and C2=C11 are already nearly formed
  (1.361 Å vs 1.34 Å in P1) while the new σ bond is still 2.230 Å (1.559 Å in P1) — **asynchronous**.
* **Predominantly closed-shell.** CASSCF(2,2) active-orbital occupations rise only from
  **[1.987, 0.013]** (reactant) to **[1.909, 0.091]** (TS) — ~9% diradical character. Broken-symmetry
  UKS (triplet-seeded) **collapses to the restricted solution** at every geometry (ΔE ~ 10⁻⁷ kcal/mol,
  ⟨S²⟩ ~ 10⁻¹⁰). The singlet label is therefore mechanistically meaningful: this is the *allowed*
  suprafacial–suprafacial [3,3] pathway, not a hidden diradical.
* **Stepwise [1,3] alternative.** The [1,3] TS retains one imaginary mode (−101.93 cm⁻¹) whose character is
  C2···C10 radical-pair closure *after* ring opening — the stepwise (diradicaloid) route expected because the
  concerted thermal suprafacial [1,3] shift is symmetry-forbidden. Its high barrier (≥ 33 kcal/mol) matches
  the classic vinylcyclopropane→cyclopentene activation (~32–33 kcal/mol).

## 3. How the bridge-connected organization enables the reaction

* The **cis** cyclopropane fixes both butadienyl arms on the same face (dihedral C8–C1–C2–C11 = 0.0° in conf01) —
  the trans diastereomer would never bring the termini together.
* Conformer analysis (21 CREST frames → 6 DFT-refined): the global minimum conf01 has C10···C13 = **5.322 Å**,
  but a **folded conformer (conf06) at only +1.85 kcal/mol** reaches **C10···C13 = 3.404 Å** — the six-atom
  cyclic array needed for [3,3] is pre-assembled at negligible cost (full spread ≤ 3.12 kcal/mol).
* In the Cope TS the cyclopropane C8···C11 bridge distance stays ~3.08 Å while the reacting termini close to
  2.23 Å: the rigid bridge holds the arms in the "cisoid" arrangement that the acyclic analogue would pay
  entropically. This preorganization is why the whole rearrangement costs only ~20.5 kcal/mol.

## 4. Methods (all computations via managed MCP layers)

| stage | engine | level / settings |
|---|---|---|
| build | RDKit (toolbox runtime) | mapped SMILES, explicit H, E/cis stereochemistry (`code/build_3a.py`) |
| conformers | CREST / GFN2-xTB | 12 kcal/mol window, 21 frames, 18 selected (`code/crest_settings.json`) |
| opt+freq | ORCA 6.1.1 | B3LYP-D3(BJ)/def2-SVP, TightOpt+Freq, 8 cores (`code/orca/*_optfreq.inp`) |
| TS search | pysisyphus + xTB/ORCA | relaxed scans, NEB (reactant→P2), rsprfo TS-opt with xTB Hessian init (`code/pysis/*.yaml`) |
| refinement | ORCA 6.1.1 | B3LYP-D3(BJ)/def2-TZVP and DLPNO-CCSD(T)/def2-TZVP TightPNO (+def2-TZVP/C) single points (`code/orca/sp_*.inp`) |
| diagnostics | PySCF | CASSCF(2,2) + BS-UKS B3LYP/def2-SVP (`code/diradical_diag.py`) |
| assembly | Python/numpy | `code/final_analysis.py` → `outputs/analysis/energies.json`, `barriers.csv` |

Every reported stationary point is frequency-verified: **0 imaginary** for all 6 conformers and 3 products,
**exactly 1 imaginary** for both transition states. T1 ≤ 0.011 for the closed-shell CCSD(T) points and
0.0124 for the diradicaloid [1,3] TS (all < 0.02).

## 5. Failed / withdrawn exploratory work (kept distinct from the answer)

* RDKit build v1/v2 and product-builder v1 failed (import, H-stripping, valence) — fixed; final builders verified.
* Four early xTB scans failed on input-format issues (Å-vs-Bohr, primitive definitions) — superseded.
* Five def2-TZVP SPs failed (invalid ORCA 6 `%output` block) and five CCSD(T) SPs failed (missing aux basis)
  before the corrected decks produced all reported numbers; one CCSD(T) TS job was rerun at 49 GB.
* ORCA IRC from the Cope TS was **cancelled** (negligible descent after ~2 h); an xTB IRC from the DFT TS was
  non-informative. Connectivity is instead evidenced by the scan/NEB crossings and the mode decomposition —
  flagged as `vc_connectivity = unresolved`, not claimed as IRC-confirmed.
* The "concerted [1,3]-shift" hypothesis is recorded as **withdrawn** (`cl_concerted_13_hypothesis`).

## 6. Uncertainty and limitations (decisive ones)

* The **17.2–20.5 kcal/mol kinetic gap** dwarfs all method uncertainties (DFT barriers ~3–5, CCSD(T)/def2-TZVP
  ~2–3, observed SVP→TZVP shift ~0.3 kcal/mol): the ranking cannot plausibly reverse.
* No full DFT IRC (cost) — connectivity inferred from scans/NEB/mode composition.
* Diradical-intermediate minimum on the [1,3] path not established at DFT level; the [1,3] TS carries slightly
  more multireference character (T1 = 0.0124), so its CCSD(T) barrier (39.2/37.7 kcal/mol) is an **upper bound** —
  a conservative direction for the conclusion.
* Gas-phase harmonic thermochemistry; finite conformer ensemble; only the two task-specified mechanisms compared.

## 7. Artifacts

* Structured results: `report/results.json` (this directory)
* Evidence tables: `outputs/execution_jobs/job_f7bb351847524de5902ad2c5925b1f3f/outputs/analysis/energies.json`, `.../barriers.csv`
* Diradical diagnostics: `outputs/execution_jobs/job_27630bbde26642459d24babbbc033bca/outputs/analysis/diradical_diagnostics.json`
* Key geometries: Cope TS `outputs/execution_jobs/job_68aa88ab6bf6469ca6a7c46d750c9fbd/ts_final_geometry.xyz`;
  [1,3] TS `outputs/execution_jobs/job_02cf0c7c881a481e9183a593f08855a8/ts_final_geometry.xyz`;
  reference conformer `outputs/execution_jobs/job_22b2112087f849b4922dda6145911083/3a_conf01_optfreq.xyz`
* TS Hessians/logs: `outputs/execution_jobs/job_812a95dc67404e7597f4690224765b17/` (Cope TS),
  `outputs/execution_jobs/job_4c30ad287fcd44e4b6a4cb0e9939f786/` ([1,3] TS)
* Full sha256 manifest: see `artifact_manifest` in `report/results.json` (46 job records traceable to managed job ids).
