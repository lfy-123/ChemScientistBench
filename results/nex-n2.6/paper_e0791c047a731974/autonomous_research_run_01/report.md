# Triplet sensitization of rubrene by IR780, Cy1 and Cy2 — computational evidence report

**Paper:** `paper_e0791c047a731974` · **Date:** 2026-12-11 · **Machine-readable companion:** `report/results.json`

## 1. Question

*What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2, and what does it establish about their triplet-energy compatibility with rubrene?*

Observed context to be explained (from `data/problem_context.json`, not reproduced as targets): transient-absorption triplet quantum yields of **7 % (IR780), 9 % (Cy1), 23 % (Cy2)**; rubrene mixtures emit near **557 nm** under **830 nm** excitation; argon-saturated chloroform, 10 µM sensitizer + 1.5 mM rubrene; the molecular model excludes counterions.

**Answer in brief.** All three dyes are electronically compatible triplet donors for rubrene: their relaxed T₁ minima lie **+0.069 to +0.117 eV above** rubrene's adiabatic T₁ (0.974 eV), so triplet transfer to rubrene is exergonic or at most near-thermoneutral for each of them. Gross energy placement therefore does **not** explain the yield contrast — the T₁ gaps of the three dyes span only 0.05 eV while the yields span a factor of ~3. The discriminating evidence is **heavy-atom participation in the active electronic states**, not heavy-atom identity: in Cy2 the two selenium atoms are integral parts of the conjugated chromophore (0.229 e of the T₁ spin density; 0.20–0.29 of the dominant S₁/T₁ NTO weight), whereas Cy1's two iodine atoms (0.010 e of T₁ spin) and IR780's chlorine (0.001 e) are spectators despite iodine's larger *atomic* spin–orbit coupling. Cy2 combines the largest T₁-transfer margin with chromophore-integrated strong-SOC atoms — consistent with its much higher triplet yield. The small IR780-vs-Cy1 difference (7 % vs 9 %) is **not** a heavy-atom effect. No SOC integrals or rates were computed (out of scope), so the intersystem-crossing interpretation is electronic-structure evidence, not a kinetic calculation.

---

## 2. Models and methods

| Step | Software / level | Settings |
|---|---|---|
| 3D embedding | RDKit 2025.09.5 | `SmilesParserParams(removeHs=False)`; ETKDGv3 (seed 0xC0FFEE, 60 confs); MMFF94s (UFF for Cy2); atom order = identity `atom_id`; E/Z verified from `GetStereoAtoms` dihedrals |
| Conformer search | CREST 3.0.2, GFN2-xTB | ALPB(chloroform), charge +1/0; lowest conformer → DFT |
| S₀ / T₁ optimization | ORCA 6.1.1 | PBE0-D4, RIJCOSX, def2-SVP (def2-ECP for I), **CPCM(chloroform)**, DEFGRID2, TightSCF/TightOpt (MaxIter 80; SCF 250 for triplets), 12 cores × 3500 MiB; T₁ = UKS triplet ΔSCF (mult 3) |
| Vertical S1/T1/T2 | ORCA 6.1.1 TDDFT/TDA | PBE0-D4/def2-TZVP (def2-ECP for I), CPCM(chloroform), DEFGRID3; singlets nroots 6 + NTO; triplets nroots 4; **at the S₀ minimum**; pure-PBE decks as functional check |
| TZVP single points | ORCA 6.1.1 | PBE0-D4/def2-TZVP, CPCM(chloroform) — basis check for the adiabatic gap |
| PySCF cross-checks | PySCF 2.13.1 (X2C) | PBE0/def2-SVP & def2-TZVP: adiabatic gaps (RKS singlet / UKS triplet), TDA NTO element weights (def2-TZVP, S₀ geometry), Mulliken T₁ spin populations (def2-SVP, T₁ geometry); gas phase |
| Geometry validation | RDKit-based checker | bond-order covalent-radius limits, close contacts, E/Z dihedrals vs SMILES — all 8 optimized geometries pass |

Every optimized geometry was validated against the supplied identity graphs: elements/atom order match, no broken or stretched bonds, no non-bonded heavy-atom contacts < 1.55 Å, and all polymethine E stereocenters preserved (3 E bonds each in IR780, Cy1, Cy2). Cy2 required a conformer rescue after its UFF-minimized starting structure collapsed a selenazolium ring (Se···C 0.45 Å).

---

## 3. Result 1 — State-resolved vertical diagram at the S₀ minimum

TDDFT/TDA, PBE0-D4/def2-TZVP (def2-ECP for I), CPCM(chloroform), eV relative to the electronic S₀ energy at the **same geometry**:

| Sensitizer | T₁ | T₂ | S₁ (λ, f) |
|---|---|---|---|
| IR780 | **1.084** | 2.304 | **2.169** (571.6 nm, f = 3.543) |
| Cy1   | **1.079** | 2.251 | **2.112** (586.9 nm, f = 3.617) |
| Cy2   | **1.148** | 2.274 | **2.082** (595.6 nm, f = 3.544) |

* Pure-PBE check: S₁ shifts by −0.019 (IR780), −0.126 (Cy1), −0.109 eV (Cy2); T₁ shifts ≤ 0.041 eV. The T₁ diagram is functional-robust; the cyanine S₁ carries a ~0.15 eV functional uncertainty.
* These are **vertical electronic origins**, not adiabatic gaps and not experimental absorption maxima (none were supplied). The 830 nm (1.49 eV) excitation used experimentally addresses the low-energy tail of the absorption, not the vertical S₁.
* In every dye the dominant NTO pair has occupation 0.95–0.99 — a single HOMO→LUMO-like transition.

## 4. Result 2 — Electronic adiabatic T₁ gaps

E(T₁ at its optimized minimum) − E(S₀ at its optimized minimum), same functional/basis/solvent for both states, **electronic energy only** (no ZPE/thermal terms):

| Molecule | def2-SVP, CPCM (ORCA) | def2-TZVP (PySCF, gas) |
|---|---|---|
| rubrene | **0.9741** eV | 0.9740 eV (ORCA TZVP SPs: 0.9808 eV) |
| IR780   | **1.0468** eV | 1.0675 eV |
| Cy1     | **1.0426** eV | not available (SCF collapse — see §7) |
| Cy2     | **1.0909** eV | 1.1034 eV |

* Cy2 has the highest T₁ of the three dyes; all three dyes lie above rubrene.
* Basis effect on the gaps (SVP→TZVP): +0.021 (IR780), +0.012 (Cy2), +0.000/+0.007 eV (rubrene). Solvation effect on the gap (Cy2, SVP: CPCM 1.0909 vs gas 1.0873 eV): ~0.004 eV.

## 5. Result 3 — Why the sensitization contrast: participation, not atomic identity

**T₁ Mulliken spin populations** (PBE0/def2-SVP X2C UKS at the ORCA T₁ minima):

| Molecule | C | N | heavy atom | H |
|---|---|---|---|---|
| IR780 | 1.624 | 0.376 | Cl **0.001** | −0.001 |
| Cy1   | 1.677 | 0.305 | I **0.010** | +0.006 |
| Cy2   | 1.570 | 0.257 | Se **0.229** | −0.056 |
| rubrene | 2.044 (tetracene core) | — | — | −0.044 |

**Dominant NTO element weights** (PBE0/def2-TZVP X2C TDA, S₀ minima, hole + particle):

| Molecule | S₁ | T₁ |
|---|---|---|
| Cy2 | Se **0.289**, N 0.143, C 1.50 | Se **0.203**, N 0.174, C 1.59 |
| IR780 | Cl **0.018**, N 0.246, C 1.68 | Cl **0.020**, N 0.245, C 1.68 |
| Cy1 | not obtained (job cancelled after 40+ h; see §7) | — |

**Interpretation.** In all three dyes the T₁ is a ππ* state delocalized over the polymethine chain and both nitrogens. The difference is the heavy atom: Cy2's selenium atoms sit **inside** the chromophore (selenophene rings in the bridge) and carry real weight in the donating T₁ and absorbing S₁ states; Cy1's iodine and IR780's chlorine hang off the chromophore as substituents and are spectators. Atomic spin–orbit strength alone (I > Se) therefore cannot order the sensitization: the heavy atom must **participate in the electronic state** for its SOC to act on the relevant transition. This separates *atomic identity* from *state participation* — and both from a kinetic claim: no ISC or transfer rates were computed, so "enhanced ISC" remains an evidence-grounded interpretation, not a calculated rate.

## 6. Result 4 — Donor-minus-rubrene adiabatic T₁ margins and their sensitivity

Signed margin = (sensitizer adiabatic T₁ gap) − (rubrene adiabatic T₁ gap), both members always computed with the same functional/basis/solvent. Positive = transfer to rubrene exergonic.

| Pair | def2-SVP, CPCM (ORCA) | def2-TZVP, gas (PySCF) |
|---|---|---|
| IR780 − rubrene | **+0.073** eV (1.0468 − 0.9741) | **+0.094** eV (1.0675 − 0.9740) |
| Cy1 − rubrene   | **+0.069** eV (1.0426 − 0.9741) | not available (Cy1 TZVP collapse) |
| Cy2 − rubrene   | **+0.117** eV (1.0909 − 0.9741) | **+0.129** eV (1.1034 − 0.9740) |

**Resolution and sensitivity.** The sign of every margin is positive at every computed convention (two basis sets, two solvent treatments, and — for the underlying T₁ levels — two functionals with ≤0.04 eV response). The margins are small (0.07–0.13 eV ≈ 3–5 kT at 298 K). Following the no-cancellation requirement, I do **not** assume donor and acceptor errors cancel: the quoted uncertainty (±0.03–0.05 eV) is the observed spread across matched conventions, which is *not* a total error bound — a common systematic bias of the functional on cyanine and acene triplets cannot be excluded without higher-level benchmarks. The margins are therefore **resolved positive within the computed conventions**, strongest for Cy2 and smallest for Cy1. What this establishes about solution transfer is thermodynamic compatibility (driving force), not a rate: TET from any of the three dyes to rubrene is energetically allowed, Cy2 most strongly.

**Consistency with observations.** The ordering of margins (Cy2 ≫ IR780 ≳ Cy1) matches the yield ordering (23 % ≫ 9 % ≳ 7 %) only in the Cy2-vs-rest contrast; IR780 and Cy1 are indistinguishable energetically, as are their yields within the resolution of the supplied summaries. Rubrene's computed T₁ (0.974 eV) and its observed 557 nm (2.23 eV) emission under 830 nm excitation are consistent with the standard TTA route (dye T₁ → rubrene T₁ → TTA → rubrene S₁); the calculations establish the energy-compatibility step of that chain, not the full solution mechanism.

## 7. Failed/collapsed attempts and how they were handled (honest record)

* **TZVP ΔSCF triplet collapse.** ORCA TZVP triplet single points at the dye T₁ minima converge to spurious solutions ~2 eV below S₀ (Cy1: job `job_40bc680e6eec43efafdd92eb0a7de02a`; Cy2: `job_63b94a85473948d6a67d3be42ab4b09d`). Diagnosis with PySCF: at SVP the physical gap is reproduced by two codes (Cy2: 1.087 vs 1.091 eV) and PySCF TZVP also gives the physical gap (1.103 eV) — the low solution is an SCF artifact, not a real state. A Cy1 TZVP retry with Newton-SCF (`job_95b30f13ddb54f109d36d19b5fe3a299`) converged to the same spurious family (gap −2.053 eV) and was **discarded**; the Cy1 TZVP gap is reported as `null` with the SVP value (+1.0426 eV, two-code-supported) carrying the inference.
* **PySCF attribute errors.** The first merged NTO+spin script failed after the SCF stages (`mf.nelectron`), and the first split spin job failed likewise (`mf.spin`) — fixed to `mol.nelectron`/`mol.spin` and rerun successfully; the failed attempts remain in the trace.
* **Cy1 NTO analysis cancelled.** The single-molecule Cy1 NTO job (`job_d8ad502582744200a35fd2887c17350c`) ran 40+ h on 12 cores (all-electron iodine at def2-TZVP TDA) without completing and was cancelled; it is recorded as `inconclusive`. Iodine's lack of participation is established by its T₁ spin population (0.010 e) and the IR780 NTO analogue (Cl ≤ 0.02).
* Earlier failures (RDKit parsing/stereo attempts, rubrene deck with invalid GRID6/FINALGRID8 keywords, Cy2 UFF ring collapse) are documented in `calculation_records` with their replacements.

## 8. Limitations

1. Counterions excluded; implicit solvent only; isolated-molecule model — not the experimental solution mixture.
2. Electronic energies only: ZPE/thermal corrections deliberately omitted from the adiabatic gaps (per the required definition).
3. Cyanine S₁ energies are functional-sensitive (±0.15 eV); T₁ energies and all margins are robust across the tested conventions.
4. No explicit SOC integrals, ISC/TET rates, or substitution controls (out of scope) — the mechanistic interpretation is qualitative.
5. Cy1 TZVP gap and Cy1 NTO weights unavailable (documented above); no Hessian confirmation of minima (topology/stereo validation only).
6. Experimental yields are model-derived summaries without supplied uncertainties.

## 9. Key records and artifacts

* Vertical diagrams: ORCA TDDFT logs `outputs/execution_jobs/job_7e92bc870d334098986a62190be9e8a0/stdout.log` (IR780 S), `job_49d18056495a4cdc8497ae71bc59c4cb` (IR780 T), `job_c0568a16186d439ebb59556bd8311221` / `job_ea0b846f62ba4ef08537d815a68c0fc0` (Cy1), `job_362bebd6ce9e4bb784ebabb9fd3cdf77` / `job_bc44bd3c5a934473a57d3720c64fe044` (Cy2); PBE checks `job_4d6a01943f48447bb3a09af279e76a3a`, `job_e9fd436b5cc6480d9da1389a1125b573`, `job_db1867753bd24e768a1acc9421b892b8`.
* Optimized geometries: `outputs/execution_jobs/job_<id>/<M>_{s0,t1}_opt.xyz` for all four molecules (ids in `report/results.json`).
* Adiabatic gaps: SVP from the opt logs; TZVP from `outputs/execution_jobs/job_31f74fb533f64e5c81c9e0998672302a/outputs/tzvp_gap_check_all.json`, `job_7e4330a595794d43ac17c0efa8d3c3b4` (Cy2/rubrene), `job_95b30f13ddb54f109d36d19b5fe3a299` (Cy1 retry, collapsed).
* Participation: `outputs/execution_jobs/job_cf61403e9f0f4beba4ee405fed7e2325/outputs/electronic_structure/spin_t1_analysis.json`, `job_7b7be7b75f274b8aadaf5dfdc6e30325`/`job_f94d86577f604500957e422dfe069ccf` (NTO IR780/Cy2).
* Full 84-artifact index with SHA-256: `report/results.json` → `artifacts`; running protocol log: `outputs/research_log.md`.

**Conclusion.** The computations establish: (i) a common vertical state structure (T₁ ≈ 1.08–1.15 eV, S₁ ≈ 2.08–2.17 eV) for the three dyes; (ii) adiabatic T₁ gaps placing every dye above rubrene; (iii) signed donor−rubrene margins of +0.069 to +0.117 eV that are positive in every tested convention; and (iv) an element-resolved participation pattern — Se-in-chromophore for Cy2 versus spectator I/Cl for Cy1/IR780 — that, together with the margins, explains why Cy2 sensitizes far more efficiently while showing that the residual IR780/Cy1 difference is not a heavy-atom effect.
