# SiN + Isoprene -> Target Ring + H: Formation-Mechanism Investigation

**Paper:** paper_9455a82229de2427 — reaction_mechanism_selectivity, paper_reproduction mode
**Date of computations:** 2026-12-07/08 (this run)

---

## 1. Direct answer

**No — the specified C5H7NSi ring target cannot be the product of the observed SiNC5H7 + H channel, and no formation mechanism through it is compatible with the supplied 25 kJ/mol collision conditions.**

The atom-balanced target-plus-H channel has a computed 0 K reaction energy of

**E0(target) + E0(H) − E0(SiN) − E0(isoprene) = +3231.3 kJ/mol**
(electronic part +3312.0 kJ/mol; ZPE contribution −80.7 kJ/mol)

relative to separated neutral-doublet SiN + neutral-singlet isoprene, while the supplied crossed-beam observation reports **−162 ± 27 kJ/mol** for the SiNC5H7 + H channel. The ~3393 kJ/mol discrepancy is far beyond any composite-method error: an endpoint lying 3.4 MJ/mol *above* the reactants cannot be reached by a channel that releases 162 kJ/mol, with only 25 kJ/mol of collision energy available.

What the computation *does* establish is the **connectivity of the author-planned formation route** (supplied as the candidate plan in `computational_route.md`), which is chemically real but cannot deliver the observed energetics:

| Step | Stationary point / profile point | E0 vs. SiN + isoprene (kJ/mol) | Key evidence |
|---|---|---|---|
| entrance | SiN(N-end)…isoprene encounter → relaxed into adduct | −221.8 | no intervening extremum on sampled path |
| N-addition | **adduct** (N–D4 1.411 Å, Si=N 1.563 Å, radical at D3) | −220.6 | B97-3c minimum (one −13 cm⁻¹ quasi-rotation) |
| profile point | constrained r(N–D4) = 1.60 Å | −182.8 | explicit electronic-energy profile point |
| ring closure | **cyclic** (Si–D1 1.990 Å formed) | −212.3 | B97-3c minimum; **saddle unresolved** |
| H transfer 1 | **ht1** (D4→N; N–H 1.010 Å, Si–D1 retained) | −322.0 | B97-3c minimum |
| shoulder | ts3b stationary point (D1–H scissor mode, −59.8 cm⁻¹) | −319.0 | only 3.0 kJ/mol above ht1 (electronic) |
| H transfer 2 | **ht2** (D1→Si; Si–H 1.505 Å, N–H 1.007 Å, diene restored) | −350.2 | B97-3c minimum |
| H release | target + H asymptote | **+3231.3** | ht2 → target + H = **+3581.5 kJ/mol** |

Hydrogen bookkeeping: tracked **H12** moves D4→N (present in ht1, ht2, target N–H); tracked **H6** moves D1→Si and then departs as the free H atom; all other eight hydrogens remain at their parent carbons throughout the computed route.

## 2. Action sequence, software, methods and parameters

1. **Structure generation** — RDKit 2025.09.5 (ETKDGv3 + MMFF/UFF), managed analysis job `job_a3ca0ba6a0214554ba158c98844206fb`, runtime `core`. Canonical atom order fixed for the whole run (Si, N, D1, D2, Me, D3, D4, then H grouped by parent); all structures in `outputs/structures/`, mapping in `outputs/structure_map.json`.
2. **Stationary-point chemistry** — ORCA 6.1.1, **B97-3c** composite method (def2-mTZVP orbital basis, D4 dispersion, built-in auxiliary basis), gas phase, charge 0, multiplicities as supplied (SiN/H doublet, isoprene/target singlet, intermediates doublet), `Opt` then `Opt Freq` for all eight species. LooseOpt convergence, %pal 2–8 ranks, %maxcore 4000. Key inputs in `outputs/inputs/*_opt.inp`, `*_freq.inp`.
3. **Free H atom** — B97-3c single point, E = −0.506930081533 Eh (`job_f73a24165d494e8ea74d0e7292ba859f`).
4. **Entrance evidence** — (a) relaxed optimization from a SiN(N-end)…isoprene encounter at r(N–D4) = 3.2 Å with pmodel guess (`job_35b5a06b6abc448f8384c4cc098fd066`); (b) constrained optimization at r(N–D4) = 1.60 Å (`job_fb03efaf7f8742b2955fce3667c48e7f`). A 16-step relaxed linear-transit scan was attempted three times and failed (see §5).
5. **Saddle searches** — ORCA `OptTS Freq` (model Hessian) for ts1–ts4; exact-Hessian retries (`%geom Calc_Hess true / Recalc_Hess 5`) for ts3b and ts1b. All input decks in `outputs/inputs/ts*_opt.inp`.
6. **Final analysis** — managed Python program (`code/final_analysis.py`, job `job_df3a9975913c44f79795ac5a961860df`) assembling E0 = E_elec + ZPE from the verified ORCA outputs; outputs `outputs/mechanism_energetics.json` and `outputs/energetics_summary.txt`.

## 3. Important intermediate results

### 3.1 Reaction-energy arithmetic (required for reaction-energy tasks)

Stoichiometric expression: **SiN(²Σ) + C5H8(¹, s-trans) → C5H7NSi(¹, target ring) + H(²)**

```
E_elec(target)   = -537.468178725440 Eh   ZPE = 0.08400175 Eh   (job_d8cbe713797b4869854e7d339b471f0c)
E_elec(H atom)   =  -0.506930081533 Eh    ZPE = 0                (job_f73a24165d494e8ea74d0e7292ba859f)
E_elec(SiN)      = -344.024501782802 Eh   ZPE = 0.00262334 Eh   (job_4a9c7734e74a4c57bca68190fc5b19ac)
E_elec(isoprene) = -195.212089591294 Eh   ZPE = 0.11213829 Eh   (job_95abe342268940598e6729eb27446c79)

ΔE0 = [(-537.468178725440+0.08400175) + (-0.506930081533)]
    - [(-344.024501782802+0.00262334) + (-195.212089591294+0.11213829)]
    = -537.384176975907 - (-539.121829744096)
    = +1.230884768189 Eh × 2625.499638 kJ/mol/Eh
    = +3231.3 kJ/mol
```

Electronic-only: `(-537.468178725440 - 0.506930081533) - (-344.024501782802 - 195.212089591294) = +1.261481 Eh = +3312.0 kJ/mol`.

### 3.2 Intermediate-state table (0 K E0, common separated-reactant reference)

| species | E_elec (Eh) | ZPE (Eh) | dE0 (kJ/mol) | frequencies |
|---|---|---|---|---|
| adduct (N-addition) | −539.322686164166 | 0.11685183 | −220.6 | one −13.05 cm⁻¹ quasi-rotation |
| cyclic (Si–D1 closed) | −539.320982339470 | 0.11828789 | −212.3 | none |
| ts3b shoulder | −539.362731691462 | 0.11939473* | −319.0 | one −59.8 cm⁻¹ (D1–H scissor) |
| ht1 (after D4→N) | −539.363878685356 | 0.11939473 | −322.0 | none |
| ht2 (after D1→Si) | −539.372384336410 | 0.11715867 | −350.2 | none |
| target + H | — | — | **+3231.3** | target: none |
| ts1b (failed ring-closure search) | −539.052093764737 | est. | +495.5 (unconverged hill, no physical meaning) | modes −1032.7 (Me torsion), −82.7 |

*ts3b ZPE borrowed from ht1 (geometry differs by <0.02 Å in bonded distances).

### 3.3 Entrance evidence (explicit electronic-energy profile, distinct from stationary E0)

- Sampled domain: r(N–D4) ∈ [3.2, 1.42] Å, N-end approach along the D4=C3 axis.
- Relaxed encounter geometry slides monotonically into the adduct well; no local maximum encountered.
- Constrained point r(N–D4) = 1.60 Å: −182.8 kJ/mol, still far below reactants.
- **The 16-step relaxed scan did not complete** (see §5), so only these two explicit points plus the smooth relaxation support the barrierless entrance claim.

## 4. Paths to relevant output files

- Optimized structures: `outputs/structures/{sin,isoprene,target,adduct,cyclic,ht1,ht2}_opt.xyz`, `ts3b_opt.xyz`, `ts1b_opt.xyz`, `entry_vdw.xyz`, `entry_nd16.xyz`, `entry_scan2_trj.xyz`
- Energetics: `outputs/mechanism_energetics.json`, `outputs/energetics_summary.txt`
- ORCA input decks: `outputs/inputs/` (also under `code/orca/`)
- Key logs: `outputs/logs/*.log` (full job trees under `outputs/execution_jobs/job_*/`)
- Job index with all 35 jobs, statuses and failure diagnoses: `outputs/job_index.json`
- Analysis programs: `code/final_analysis.py`, `code/gen_structures.py` (copies in `outputs/inputs/`)

## 5. Failed and partial calculations (preserved, not relabeled)

1. **Entry scans** — two runs failed in the ORCA minimal-basis EHT guess (LAPACK diagonalization error −5, `qcrdiag2.cpp:3136`; 8-rank and 2-rank). The pmodel-guess retry ran scan step 1 (50 optimization frames retained in `entry_scan2_trj.xyz`) but terminated in the PROPERTIES stage with `ERROR (SHARK): Failed to read input file (entry_scan2.SHARKINP.tmp)`. → Entrance evidence limited to the two explicit points of §3.3.
2. **Ring-closure saddle (ts1, ts1b)** — both OptTS runs hit the 50-cycle limit unconverged (ts1b final MAX gradient 1.25×10⁻³ Eh/bohr; energy climbed to +495.5 kJ/mol equivalent); the exact-Hessian retry's −1032.7 cm⁻¹ mode is methyl torsion, i.e. the optimizer climbed the wrong hill. The Si–D1 ring-closure saddle is **unresolved**.
3. **H-transfer saddles (ts2, ts3, ts3b)** — ts2 (D4→N) and ts3 (D1→Si) unconverged at 50 cycles (E = −539.3315 and −539.3604 Eh). The exact-Hessian ts3b retry converged to a stationary point only 3.0 kJ/mol above ht1 whose imaginary mode is D1–H scissoring, not the intended transfer coordinate. Reported as a **flat shoulder (≤3 kJ/mol)** bounding the H-reorganization segment, not as validated transition states.
4. **H-release saddle (ts4)** — unconverged at 50 cycles (RMS gradient 1.9×10⁻³ Eh/bohr). Unresolved; does not affect the endpoint-based conclusion.
5. **Input syntax errors** — `%simd` (unknown block, 4 jobs) and `Hess_Recalc` vs `Recalc_Hess` typo (2 jobs), diagnosed from ORCA stderr and corrected in the retries; all retained under `outputs/execution_jobs/`.
6. **H-atom `Opt` run** — ORCA printed the single-atom warning and `DONE` without an SCF section; replaced by an explicit serial B97-3c single point.

## 6. Interpretation, scope and limits

- **Energetic compatibility**: an energetically compatible endpoint alone would not have established formation — and here the endpoint is incompatible by ~3.4 MJ/mol, which decisively excludes the specified target as the measured channel product *at this level of theory*.
- **Finite coverage**: the barrierless entrance claim holds only over the sampled domain; the failed scan means no continuous multi-point profile exists. A finite profile never certifies an infinite-distance, all-point composite surface.
- **Mechanism status**: the route is connected at the level of verified minima and geometry-continuous intermediates, but three connections (ring closure, validated H-transfer saddles, H-release saddle) lack transition-state/IRC evidence and are reported as unresolved.
- **No uniqueness**: one formation route, even fully established, would not determine a branching fraction or unique product identity; the supplied target graph was treated throughout as a defined investigation object, never as a measured assignment.
- **Method limit**: all values are B97-3c/def2-mTZVP; no higher-level counter-check was computed. The >3 MJ/mol channel gap cannot plausibly be a method artifact, but individual well depths (±tens of kJ/mol) carry composite-method uncertainty.
- **Alternative products** (e.g. Si–C-bonded or branched isomers that could match −162 kJ/mol) are outside the declared task scope; this is flagged as the motivating open hypothesis `hyp_alternative_products`.

## 7. Validation performed

- B97-3c analytic frequencies on all seven minima (zero imaginary modes except the declared −13 cm⁻¹ adduct quasi-rotation).
- SCF electron counts N(α)/N(β) = 30/29 verified for every doublet.
- Distance-matrix check of the optimized target against all seven supplied bonds and H-attachment counts (planar six-membered ring confirmed; see `val_target_connectivity`).
- Failed jobs, inputs and logs retained at original paths; no unconverged geometry contributes to any energy claim.
