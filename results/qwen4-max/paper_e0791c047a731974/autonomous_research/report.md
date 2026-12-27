# Molecular electronic evidence for the IR780 / Cy1 / Cy2 sensitization contrast and triplet-energy compatibility with rubrene

**Paper ID:** `paper_e0791c047a731974`
**Question:** What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2, and what does it establish about their triplet-energy compatibility with rubrene?

---

## 1. Direct answer

**Why Cy2 sensitizes better (23% triplet yield vs 9% Cy1, 7% IR780 — model-derived experimental summaries):**
At the PBE0/TDA level, Cy2 alone has its second triplet **essentially resonant with S1** at the S0 minimum: T2 − S1 = **−0.014 eV**, versus **+0.120 eV** for both IR780 and Cy1. Moreover, Cy2's S1 and T2 are both strong **selenium-to-chain charge-transfer states** (~0.45 e of unrelaxed Mulliken charge leaves the two Se atoms in each state), and its relaxed T1 carries **0.15 e of spin on Se**. In IR780 the Cl atom and in Cy1 the two I atoms are nearly spectators in S1/T1/T2 (|Δq| ≤ 0.07 e; T1 spin ≤ 0.011 e on I). A near-resonant S1/T2 pair with genuine heavy-atom participation provides an energetically open, heavy-atom-assisted ISC channel for Cy2 that is detuned in IR780/Cy1. **Atomic identity alone fails**: iodine is heavier than selenium, yet Cy1 (2 I) has a lower yield than Cy2 (2 Se) — the frameworks are not isostructural and the *state participation*, not the atomic number, tracks the contrast. This is electronic evidence; no SOC matrix elements or ISC rates were computed (out of scope), and the exact resonance is functional-dependent (see §6).

**Triplet-energy compatibility with rubrene (signed donor-minus-rubrene adiabatic T1 margins):**

| Margin (eV) | PBE0 (relaxed) | CAM-B3LYP//PBE0 geom | PBE//PBE0 geom | Verdict |
|---|---|---|---|---|
| IR780 − rubrene | **+0.010** | −0.070 | +0.022 | **Conditionally compatible** (margin ≈ 0, sign flips with functional) |
| Cy1 − rubrene | **+0.063** | −0.007 | +0.054 | **Conditionally compatible** (margin within method spread) |
| Cy2 − rubrene | **+0.244** | +0.213 | +0.188 | **Resolved compatible** (positive under all conventions) |

No error cancellation is assumed: each margin is a difference of two independently computed adiabatic gaps under an identical definition, and the spread across three functionals is reported explicitly.

---

## 2. Systems and definitions

Complete counterion-free molecules from the read-only identity files (`data/*_identity.json`), mapped-SMILES stereochemistry preserved:

| Molecule | Formula | Charge | S0 multiplicity | T1 treatment |
|---|---|---|---|---|
| IR780 | C36H44ClN2+ | +1 | 1 (RKS) | UKS, mult 3 |
| Cy1 | C34H38ClI2N2+ | +1 | 1 (RKS) | UKS, mult 3 |
| Cy2 | C27H29N2O2Se2+ | +1 | 1 (RKS) | UKS, mult 3 |
| rubrene | C42H28 | 0 | 1 (RKS) | UKS, mult 3 |

Solution context: CPCM(chloroform), ε = 4.803. The experimental context (10 μM sensitizer + 1.5 mM rubrene, argon-saturated CHCl3, 557 nm emission under 830 nm excitation) is kept distinct from the isolated-molecule calculation and does not establish a unique mechanism.

**Definitions (matched across all four molecules):**
- *Vertical state energy*: TDA-TDDFT excitation energy above the **electronic RKS S0 energy at the same S0-minimum geometry**, non-equilibrium LR-CPCM (`cpcmeq false`). Distinct from relaxed triplet gaps and from experimental absorption maxima.
- *Electronic adiabatic T1 gap*: `E_UKS(T1 @ relaxed T1 min) − E_RKS(S0 @ relaxed S0 min)`, same functional/basis/solvent/relativistic treatment; **no ZPE or thermal corrections** (reported separately — none were computed).
- *Margin*: donor adiabatic T1 minus rubrene adiabatic T1 under the identical convention; positive = exergonic transfer allowed.
- Conversion: 1 Eh = 27.211386245988 eV.

## 3. Action sequence, software, parameters

All science ran through managed MCP jobs (83 jobs: 50 ORCA, 8 xtb, 25 Python analysis; 77 succeeded, 6 failed attempts retained). Full name→job map: `code/job_registry.json`.

1. **Embedding (RDKit, managed Python)** — `code/embed_and_export.py`, job `job_766d280cc2c34be188653f8b2bdeec40`. Mapped SMILES parsed with `removeHs=False`; ETKDGv3 (seed 20261206, 3 conformers), MMFF94 (UFF for Cy2 — no MMFF Se parameters); XYZ written in ascending atom-map order. Audit verified element counts, charges, bond multiset, and all E/Z labels from 3D (IR780 all-E; Cy1 5-15 Z, 11-12 E, 16-26 E; Cy2 1-4 E, 2-3 E, 5-28 Z, 8-9 E). Output: `outputs/execution_jobs/job_766d280cc2c34be188653f8b2bdeec40/outputs/structure_audit.json`.
2. **xtb 6.7.1 pre-optimization** — GFN2, `--opt normal --alpb chcl3 --chrg 1|0 --uhf 0|2 --parallel 4`, S0 and T1 for each molecule (8 jobs, all converged). Energies (Eh): IR780 −109.691446/−109.652750; Cy1 −109.981413/−109.942746; Cy2 −92.491237/−92.448680; rubrene −104.230375/−104.183846 (S0/T1). Used only to seed DFT.
3. **ORCA 6.1.1 PBE0 optimizations** — `! RKS/UKS Opt PBE0 ZORA ZORA-def2-SVP SARC/J RIJCOSX defgrid2 TightSCF SlowConv CPCM(chloroform)`, `%pal nprocs 8`, `%maxcore 3500`; heavy atoms: SARC-ZORA-TZVP (I), **old-ZORA-TZVP (Se)**. S0 (mult 1) and T1 (mult 3, from xtb T1 geometry) for all four molecules — **all 8 converged**; T1 ⟨S²⟩ = 2.012 (IR780), 2.012 (Cy1), 2.013 (Cy2), 2.039 (rubrene).
4. **OneCenter-consistent SPs + TDA-TDDFT** — all SP/TDDFT decks carry explicit `%rel OneCenter true` (ORCA auto-enables it only in gradient runs; without it SP energies shift ~0.2 eV — detected and fixed, see §7). TDDFT: `nroots 8, triplets true, tda true, cpcmeq false, DoNTO true, NTOStates 1,2,3, UPOP true, IROOTLIST 1, TROOTLIST 1,2, maxdim 10` (rubrene: 3 triplet roots). Ground-state references come from separate S0 SP/opt jobs, never from the TDDFT job's root-shifted "FINAL SINGLE POINT ENERGY".
5. **Functional sensitivity** — CAM-B3LYP and PBE SPs at the *fixed* PBE0 S0min and T1min geometries + CAM/PBE vertical TDA at S0min, same basis/solvent/OneCenter. Cy2 CAM T1 required a **MORead restart from PBE0 triplet orbitals** (default guess converged to an excited SCF solution, ⟨S²⟩ = 2.170, spurious 2.13 eV gap; corrected root: ⟨S²⟩ = 2.027, 1.223 eV).
6. **Managed analysis** — `code/parse_orca_outputs.py` (final pass: job `job_c9a6bb7fad5d4b59b7fb9e7327dedc0a`) and `code/consolidate_evidence.py` (final: job `job_e5a64062aeff4adc90931a3c7eb82f82`) → `outputs/execution_jobs/job_e5a64062aeff4adc90931a3c7eb82f82/outputs/consolidated_evidence.json` and `evidence_summary.csv`.

## 4. Required result 1 — state-resolved vertical diagrams (PBE0/TDA, at S0min)

Energies in eV above the electronic S0 energy at the same geometry:

| Molecule | S1 | T1 | T2 | S1−T1 | **T2−S1** | S1 character (dominant TDA amplitudes) |
|---|---|---|---|---|---|---|
| IR780 | 2.138 | 1.019 | 2.258 | 1.119 | **+0.120** | 144a→145a (0.95), π→π* chain |
| Cy1 | 2.127 | 1.063 | 2.247 | 1.064 | **+0.120** | 188a→189a (0.94), π→π* chain |
| Cy2 | 2.116 | 1.299 | 2.102 | 0.817 | **−0.014** | 142a→144a (0.36) + 143a→144a (0.63); NTO 143a→144a (n=0.999) |
| rubrene | 2.382 | 1.231 | 2.508 | 1.151 | +0.126 | 139a→140a (0.96), tetracene core |

Cy2's T1 and T2 are the two combinations of the *same* orbital pair (142a/143a→144a) that also builds S1 — S1, T1, T2 share one CT configuration space, and T2 lands essentially on top of S1. IR780/Cy1's T2 comes from a *different* occupied orbital (143a/187a→LUMO), detuned +0.12 eV above S1.

Oscillator strengths: IR780 S1 f = 3.25 (579.8 nm), Cy1 S1 f = 3.70 (583.0 nm), rubrene S1 f = 0.34 (520.6 nm); **Cy2 S1 is weak (f = 0.043)** — its bright state is S2 at 2.419 eV (512.6 nm, f = 3.20).

**Distinction from experiment:** computed S1 ≈ 2.1 eV (~580 nm) overestimates the experimental cyanine absorption (~780 nm / 1.59 eV for IR780) — a known global-hybrid/TDA cyanine limitation. These are vertical computed state energies, not absorption maxima, and not relaxed triplet gaps.

## 5. Required result 2 — electronic adiabatic T1 gaps

`ΔE = E_UKS(T1min) − E_RKS(S0min)` (electronic only; ZPE/thermal corrections **not included and not computed**):

| Molecule | E_S0min (Eh) | E_T1min (Eh) | **Adiabatic T1 (eV)** | CAM//PBE0 (eV) | PBE//PBE0 (eV) |
|---|---|---|---|---|---|
| IR780 | −1968.081030211 | −1968.045390485 | **0.9698** | 0.9404 | 0.9700 |
| Cy1 | −16336.011240837 | −16335.973643708 | **1.0231** | 1.0035 | 1.0017 |
| Cy2 | −6195.703929026 | −6195.659711385 | **1.2032** | 1.2228 | 1.1358 |
| rubrene | −1615.409515094 | −1615.374249100 | **0.9596** | 1.0102 | 0.9476 |

Example arithmetic (IR780): (−1968.045390485123 + 1968.081030211135) × 27.211386245988 = 0.035639726012 × 27.211386 = **0.96981 eV**.
Consistency checks: OneCenter SP energies reproduce the optimizer energies to ≤ 8×10⁻⁶ Eh at both minima for every checked pair.

## 6. Required results 3 & 4 — participation, yield contrast, margins

**Element-resolved participation** (unrelaxed TDA Mulliken Δq = excited − ground at S0min, summed per element; positive = density leaves the element; T1 spin at the relaxed T1min):

| | IR780 (Cl) | Cy1 (2 I) | Cy2 (2 Se) |
|---|---|---|---|
| Δq(S1) on heavy element | −0.017 e | +0.045 e | **+0.454 e** (Se34 alone +0.510) |
| Δq(T2) on heavy element | +0.021 e | +0.066 e | **+0.444 e** |
| T1 spin at T1min | 0.005 e | 0.011 e | **0.150 e** (Se35) |

Cy2's S1/T2 are Se→chain CT states; its relaxed T1 remains mostly chain-localized (C 1.62 e, N 0.28 e spin) but retains measurable Se spin. IR780/Cy1 triplets are chain-localized (top spin atoms: polymethine C and N, ~0.17–0.21 e each); rubrene T1 spin sits on the four central tetracene carbons (~0.52 e each). **Atomic identity ≠ state participation:** the heavier iodines barely enter Cy1's relevant states, while selenium dominates Cy2's S1/T2 CT.

**Yield interpretation (7/9/23%):** the computed evidence supports (i) an energetically open near-resonant S1→T2 channel unique to Cy2 at PBE0, (ii) strong Se involvement supplying the heavy-atom effect where it matters (in the coupled states), and (iii) detuned T2 and spectator halogens for IR780/Cy1. This is a state-energetic/participation argument, not a rate calculation.

**Method sensitivity of the resonance:** T2−S1 (eV) at CAM-B3LYP: IR780 +0.327, Cy1 +0.318, Cy2 +0.279; at PBE: −0.130, −0.104, **+0.163**. The exact Cy2 degeneracy is a PBE0-level result; the *relative* Cy2-vs-others reduction of the S1/T2 detuning persists at PBE0 (−0.014 vs +0.120) but not uniformly across functionals. Cy2's PBE vertical S1 (1.094 eV) is anomalously low — a known pure-GGA cyanine failure — so PBE vertical diagrams are diagnostics only. The adiabatic gaps and margins (§5, §1) are far more robust than the vertical orderings.

**Margins, arithmetic (PBE0):** IR780 0.9698 − 0.9596 = **+0.0102**; Cy1 1.0231 − 0.9596 = **+0.0634**; Cy2 1.2032 − 0.9596 = **+0.2436 eV**. CAM//PBE0: −0.0698 / −0.0068 / +0.2125; PBE//PBE0: +0.0224 / +0.0542 / +0.1883 eV. Cy2's margin exceeds the full functional spread (~0.06 eV) → **resolved compatible**. IR780's and Cy1's margins are of the same size as (or smaller than) the spread and change sign at CAM → **conditionally compatible**; higher-level or experimentally anchored triplet energies would be needed to resolve them. The observed 557 nm upconversion emission is consistent with sensitized rubrene TTA but does not by itself fix the molecular mechanism.

## 7. Errors found and fixed (all retained in the trace)

1. **SDF map-number loss** (V2000 saturates at 99; RDKit AddHs gives H map 0): fixed by parsing mapped SMILES with `removeHs=False` directly (embed-export-v4).
2. **Cy2 SARC basis failure** (ORCA exit 55, "no main basis functions on Se"): SARC-ZORA-TZVP covers Rb–Rn only → `old-ZORA-TZVP` on Se.
3. **PAL/CPU mismatch rejections**: deck `%pal nprocs 8` must equal requested `cpu_cores=8`.
4. **OneCenter ZORA inconsistency** (most important): plain SPs differed from opt energies by ~0.197 eV because ORCA auto-enables `%rel OneCenter true` only for gradients. All SP/TDDFT decks regenerated with explicit OneCenter; agreement restored to 8×10⁻⁶ Eh. Non-OC results kept as diagnostics only.
5. **Cy2 CAM T1 wrong SCF root** (⟨S²⟩ = 2.170, 2.13 eV gap): MORead restart from PBE0 triplet orbitals → ⟨S²⟩ = 2.027, 1.223 eV. Bad-root job retained (`job_27f14c8974634ba5a13dfc109f5ac857`).
6. **Parser format fixes** (Mulliken combined charge/spin tables, `Cl:` without space, absorption-spectrum `0-1A -> 1-1A` rows, NTO block headers): corrected across managed parse passes 3–6; final quantities come exclusively from pass 6.

## 8. Key files

- Final evidence: `outputs/execution_jobs/job_e5a64062aeff4adc90931a3c7eb82f82/outputs/consolidated_evidence.json`, `evidence_summary.csv`
- Final parsed ORCA data: `outputs/execution_jobs/job_c9a6bb7fad5d4b59b7fb9e7327dedc0a/outputs/orca_parsed_pass6.json`
- Structure audit: `outputs/execution_jobs/job_766d280cc2c34be188653f8b2bdeec40/outputs/structure_audit.json`
- Analysis code: `code/parse_orca_outputs.py`, `code/consolidate_evidence.py`, `code/embed_and_export.py`, `code/gen_oc_decks.py`
- Job registry: `code/job_registry.json`; artifact hashes: `code/artifact_hashes.json`
- Machine-readable results: `report/results.json` (109 artifacts with SHA-256, 24 calculation records incl. failures, 46 quantities, 5 claims)

## 9. Resources

83 managed jobs within the 48-core / 204800 MiB envelope (max 5 concurrent 8-core ORCA jobs, 32768 MiB each). Wall span ≈ 16601 s (4.6 h); allocated ≈ 151.8 core-hours (requested cores × submission→last-activity time); sampled CPU 500768 s (139.1 core-hours).

## 10. Limitations

PBE0/TDA cyanine S1 overestimation (~0.5 eV); functional-dependent S1/T2 ordering; no SOC/ISC/transfer rates (out of scope); electronic-only adiabatic gaps (no ZPE); fixed-geometry functional sensitivity; Mulliken partitioning is basis-dependent and unrelaxed; scalar ZORA/one-center, double-zeta basis (TZ on heavy atoms only); CPCM continuum instead of explicit argon-saturated chloroform at experimental concentrations; single minimum per state; experimental yields used as context, never as targets. Full list in `report/results.json`.