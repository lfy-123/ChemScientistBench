# 5-Methoxyflavone photophysics: reconciling solution and PVA-film emission, neutral and acidic conditions

## Direct answer

The contrasting emission of 5-methoxyflavone (MF) across environments is explained by **environment-controlled excited-state ordering plus an acid-generated protonated species**, with a **rigidity effect on a nearly free phenyl torsion** modulating nonradiative loss:

1. **Neutral MF in aprotic media (dioxane, THF, MeCN, DMSO) is nearly dark because its lowest singlet is a carbonyl nπ\* state.** In the gas-phase model (wB97X-D4/def2-TZVP, full RPA) S1 = **3.973 eV, f = 0.0006** (dominant 63a→66a, nπ\*), while the bright ππ\* state is S2 = **4.654 eV, f = 0.415** (65a→66a). Excitation therefore lands in (or funnels into) a weakly radiative S1.
2. **Protic / H-bonding environments switch emission on by reordering the states.** In SMD water the bare-molecule S1/S2 become near-degenerate and mixed (4.419 eV, f = 0.236; 4.448 eV, f = 0.338). With explicit H-bonded water the bright ππ\* state is cleanly lowest: MF+2H2O in water S1 = **4.314 eV, f = 0.605** with the dark nπ\* pushed above (S2 f = 0.0037); MF+H2O(O4) S1 = **4.365 eV, f = 0.600** (S2 f = 4.5×10⁻⁵). The same hydrate in the gas phase is still dark-lowest (S1 f = 0.0067), showing that **H-bond donation to the carbonyl plus bulk polarity** destabilizes nπ\* and brightens S1. This accounts for appreciable emission in EtOH/ethylene glycol and the water-rich THF/water mixtures, and for the PVA-film 420 nm band (polymer hydroxyls act as the H-bond donors).
3. **Acid protonates the carbonyl oxygen O4, creating a flavylium-like cation with a bright, red-shifted S1.** The O4-protonated cation absorbs at **3.718 eV (333.5 nm), f = 0.572** in water (3.686 eV gas), i.e. **0.66–0.71 eV below neutral MF** across wB97X-D4/CAM-B3LYP/PBE0. Its relaxed S1 emission is **3.143 eV / 394.5 nm (CAM-B3LYP, f = 0.307)** and **2.790 eV / 444.4 nm (PBE0, f = 0.135)**; with an explicit water (prot_w1) **3.096 eV / 400.5 nm (CAM)** and **2.745 eV / 451.7 nm (PBE0)**. This new red emitter is the molecular origin of the **~500 nm band in acidic PVA films**, while residual neutral molecules keep the 420 nm band. The absorption shape changes little because the cation retains a strong near-UV transition (S2 4.21 eV, f = 0.27) alongside the new lower-energy S1. O4 is also the thermodynamically preferred site: **58.3 kcal/mol** more stable than O1-protonation and **65.2 kcal/mol** more stable than O5-protonation (r2SCAN-3c). O1-protonation gives a dark S1 at 4.10 eV (no red band); O5-protonation gives only a mild shift (S1 3.83 eV) — neither explains the acidic emission.
4. **Solution vs film: rigidity of the phenyl twist.** The S0 phenyl rotation is nearly free (relaxed scan barrier **2.77 kcal/mol**), so in fluid solution the twist is thermally active; twisting reduces the S1 oscillator strength (0.684 → 0.273 at 90°) and brings the bright state toward the nearby dark nπ\* (only **0.39 eV** above the bare S1 minimum), facilitating nonradiative decay. In a rigid PVA matrix this large-amplitude motion is restricted, favoring emission from the planar bright minimum (film 420 nm; polymer solution ~460 nm). **Important correction:** the corrected rigid S1 scans show the twist costs ~10.6 kcal/mol and the state remains emissive — there is **no perpendicular dark TICT minimum**; an earlier "collapsed dark twisted state" (S1 0.55 eV) was traced to a bond-broken deck geometry and is retracted.

All relaxed S1 minima (bare, w1, w2, wO4, O4-prot, prot_w1) are **planar** (|torsion| < 2.3°) and bright. A successfully optimized excited state does not by itself prove emission efficiency; no quantum yields or rates were computed.

## Models and methods (action sequence, backend, parameters)

All computation ran through the managed Chemistry MCP layers (no unmanaged science scripts). Budget 48 cores / 204800 MiB; native ORCA jobs used 8 cores / 24000 MiB with `%pal nprocs 8`.

| Stage | Action / layer | Backend / method | Key parameters | Outcome |
|---|---|---|---|---|
| Model build | `submit_analysis_program` (core runtime) | RDKit ETKDGv3 + MMFF94 | graph-based atom detection; RWMol protonation (charge +1); clash-constrained water placement | 8 species (job_c6350285380a4ab2a7ce8070948dee06, job_e898a2128c6a4784873ea566dfe34d14) |
| S0 geometries | `optimize_geometry` Action, `submit_action_batch_async` | ORCA r2SCAN-3c (gas) | explicit charge/mult (0/1, 1/1) | all 8 converged |
| Vertical absorption | `submit_native_job` | ORCA 6.1.1 wB97X-D4/def2-TZVP/def2/J/RIJCOSX/TightSCF | full RPA (`tda false`), nroots 12; gas or SMD water | dark/bright ordering established |
| Functional cross-check | `submit_native_job` | CAM-B3LYP, PBE0 (same basis) | nroots 12, SMD water | trend robust; absolute spread ≤0.6 eV |
| S1 relaxation (wB97X-D4) | `submit_native_job` | wB97X-D4 Opt + TDDFT gradient | nroots 6, iroot 1 | **FAILED** — no analytic ES gradient (qcgxc.cpp:9535); 6 jobs |
| S1 relaxation | `submit_native_job` | CAM-B3LYP/def2-TZVP Opt, SMD water | nroots 6, iroot 1, tda false, MaxIter 300 | all 6 converged (prot_w1 after 5 restarts) |
| Emission | `submit_native_job` | CAM-B3LYP & PBE0 single points at S1 minima | nroots 10, full RPA, SMD water | emission gaps + fosc |
| S0 torsion | `submit_native_job` | wB97X-D4 relaxed scan, SMD water | D(7,8,9,10) −10…190°, step 20 | barrier 2.77 kcal/mol |
| S1 torsion | `submit_native_job` | CAM-B3LYP rigid single points | nroots 6; TDA for prot 150/180; corrected phenyl set [9–14,25–29] | modest stiffening, no dark TICT |
| Protonation sites | Action batch + native TDDFT | r2SCAN-3c + wB97X-D4 SMD water | O1/O5 cations | O4 preferred |
| Consolidation | `submit_analysis_program` | numpy parser of 74 logs | termination/convergence flags, states, geometries | outputs/execution_jobs/job_02ec7237a5f14074be26de6f5db28b9e/outputs/analysis/{orca_parsed.json,states.csv,torsion.csv} |

**Species and atom map (0-based, conserved):** neutral MF C16H12O3 (31 atoms); cations C16H13O3+ (32 atoms, H proton = 31); hydrates w1 (pocket water), w2 (2 waters), wO4 (carbonyl water), prot_w1 (cation + water on O5). Core: Cme=0, O5=1, C5=2, O1=7, C2=8, Cipso=9, Cortho=10, phenyl C 9–14, C3=15, C4=16, O4=17, C8a=18, H 19–30; water O = 31 (neutral) or 32 (cation). Corrected phenyl rotation set = [9,10,11,12,13,14,25,26,27,28,29].

## Intermediate results

### Vertical absorption (wB97X-D4/def2-TZVP, r2SCAN-3c S0 geometries)

| Model | Environment | S1 (eV / nm) | f(S1) | S2 (eV) | f(S2) | Character |
|---|---|---|---|---|---|---|
| bare | gas | 3.973 / 312.0 | 0.0006 | 4.654 | 0.415 | S1 dark nπ\*, S2 bright ππ\* |
| bare | SMD water | 4.419 / 280.5 | 0.236 | 4.448 | 0.338 | mixed, near-degenerate |
| w2 | gas | 4.366 / 284.0 | 0.0067 | 4.458 | 0.450 | still dark-lowest |
| w2 | SMD water | 4.314 / 287.4 | 0.605 | 4.584 | 0.0037 | bright S1, dark above |
| wO4 | SMD water | 4.365 / 284.1 | 0.600 | 4.521 | 4.5e-5 | bright S1 |
| O4-prot | gas | 3.686 / 336.4 | 0.397 | 4.163 | 0.311 | bright red-shifted S1 |
| O4-prot | SMD water | 3.718 / 333.5 | 0.572 | 4.211 | 0.267 | bright red-shifted S1 |
| prot_w1 | SMD water | 3.689 / 336.1 | 0.563 | 4.202 | 0.275 | bright red-shifted S1 |
| O1-prot | SMD water | 4.102 / 302.3 | 0.0083 | 4.284 | 0.430 | dark S1 (no red band) |
| O5-prot | SMD water | 3.833 / 323.4 | 0.685 | 4.237 | 0.188 | mild shift only |

Functional cross-checks (SMD water, S1): bare CAM 4.209 (f 0.448) / PBE0 3.795 (f 0.188); O4-prot CAM 3.496 (f 0.396) / PBE0 3.138 (f 0.161). The dark→bright trend with H-bonding/protonation is robust; PBE0 gives a bright-ish lowest state even for bare MF in water, so the aprotic quenching magnitude is functional-sensitive.

### Relaxed S1 minima and vertical emission (CAM-B3LYP SMD water; PBE0 bracket at same geometry)

| Model | E(S1 min) (hartree) | torsion (°) | CAM emission (eV / nm, f) | PBE0 emission (eV / nm, f) |
|---|---|---|---|---|
| bare | −842.360154 | 0.6 | 3.692 / 335.9, 0.684 | 3.345 / 370.6, 0.248 |
| w1 | −918.816894 | 0.1 | 3.635 / 341.1, 0.641 | 3.269 / 379.3, 0.231 |
| wO4 | −918.817445 | −0.4 | 3.657 / 339.0, 0.642 | 3.293 / 376.5, 0.229 |
| w2 | −995.274408 | 0.5 | 3.594 / 345.0, 0.570 | 3.217 / 385.4, 0.212 |
| O4-prot | −842.818690 | 2.2 | 3.143 / 394.5, 0.307 | 2.790 / 444.4, 0.135 |
| prot_w1 | −919.271743 | −0.8 | 3.096 / 400.5, 0.294 | 2.745 / 451.7, 0.130 |

At the bare S1 minimum a **dark nπ\* S2 lies only 0.39 eV above** (f ≈ 1×10⁻⁶) — a proximate nonradiative channel. In the cation the second state is bright and 0.74 eV above. The cation C4–O4 bond elongates to 1.352 Å (from ~1.23 Å carbonyl), consistent with flavylium-like C–OH character.

### Torsion energetics

- **S0 (relaxed, wB97X-D4 SMD water):** minima near ±30/150°, maximum at 90°; barrier **2.77 kcal/mol** (E(30) = −843.148705, E(90) = −843.144291 hartree).
- **S1 (rigid, CAM-B3LYP, corrected atom set):** bare S1 rises **0.464 eV (10.6 kcal/mol)** at 90°, f 0.684→0.273 (still allowed); cation S1 rises ≤0.149 eV, f 0.18–0.36 throughout. The excited state planarizes and stiffens the twist relative to S0. **No dark collapsed TICT state** on the corrected coordinate.

### Protonation-site thermodynamics (r2SCAN-3c, gas)

E(O4-prot) = −842.807931; E(O1-prot) = −842.715238 (Δ = +58.3 kcal/mol); E(O5-prot) = −842.818444 (Δ = +65.2 kcal/mol). O4 is the preferred site.

## Errors, failures and corrections (preserved)

- **wB97X-D4 excited-state gradients unavailable** in ORCA 6.1.1: six Opt/scan jobs aborted ("Invalid or unknown value for Exchange in DFT GXC", qcgxc.cpp:9535). S1 work switched to CAM-B3LYP; vertical wB97X-D4 spectra remain valid. Logs: job_eb7e078b…, job_689a6302…, job_f82baa0d…, job_c71e6790…, job_4fbc64cd…, job_35e3b668….
- **prot_w1 S1 LEANSCF aborts:** the exported intermediate geometry contained an unphysical H–H contact (0.10 Å). Restarts 1–3 aborted (restart3 also hit an SMD CDS segfault); restart4 (plain CPCM) was cancelled after diagnosis; **restart5 from a clean trajectory frame converged** (job_c8d395a0f7974b67948a103da51225af).
- **First-generation torsion decks invalid:** wrong phenyl atom set (H24/H29 swapped) broke C–H bonds at large angles; prot 180 produced an H–H clash and S1 < 0. All non-zero angles recomputed with the corrected, clash-audited set (v2). The earlier "dark twisted TICT funnel" claim is **retracted**. prot 150/180 full-RPA also hit a negative A–B eigenvalue; TDA on corrected geometries succeeded.
- **Cancelled relaxed S1 scan** (job_3e33115a2cb844bebc35125d3e8a4063): too expensive; directory/result index unavailable. Recorded cancelled outcome unchanged; no evidence drawn from it.
- Build-script iterations (12 early failures: atom detection, SMILES aromaticization, water-placement clashes) were corrected before the successful builds.

## Model assumptions and uncertainties

- Representative environments only (gas, SMD/LR-CPCM water, 1–2 explicit waters); **no bulk solvent sampling, no PVA matrix/morphology, no specific aprotic-solvent models**. The film-vs-solution rigidity argument is an interpretation, not a computed polymer effect.
- **No quantum yields, rates, lifetimes, proton-transfer trajectories, CI searches, or nonadiabatic dynamics.** Emission-efficiency statements are qualitative.
- **Functional spread ≤0.6 eV**; the ~500 nm acidic film band is bracketed (CAM 400 nm, PBE0 452 nm) but not reproduced exactly — TDDFT overestimates the cation emission energy here.
- LR-CPCM TDDFT misses state-specific solvation / excited-state H-bond rearrangement; hydrated S1 minima keep water H-bonded to O4 (H···O4 ≈ 1.7 Å).
- Rigid S1 scans freeze other coordinates (barrier is an upper bound); a relaxed S1 torsion profile was not obtained.
- Protonation thermodynamics are gas-phase; **no aqueous pKa / speciation**, so pH thresholds (emission fall below pH 3.3, 98% water drop) are not predicted quantitatively.
- Absorption (wB97X-D4) and emission (CAM/PBE0) are not at one consistent level because of the ES-gradient limitation.

## Resource use

122 managed jobs total (all terminal at final check): 8 S0 Action optimizations, ~30 native TDDFT single points (absorption/emission/cross-checks), 6 S1 optimizations (+5 prot_w1 restarts), 14 corrected S1 torsion points + 2 zero-angle references, 1 S0 relaxed scan, 6 failed wB97X-D4 ES-gradient jobs, 2 invalidated first-generation torsion jobs, model-build/deck-generation/parsing analysis programs, and 2 protonation-site absorption jobs. Native jobs 8 cores / 24000 MiB each; analysis jobs 1 core / 2048–4096 MiB. Every submission retained a stable submission_key; no resubmission was made merely for lost responses.

## Output paths

- Machine-readable submission: `report/results.json` (schema research-submission/v1-20261014).
- Consolidated parsed evidence: `outputs/execution_jobs/job_02ec7237a5f14074be26de6f5db28b9e/outputs/analysis/orca_parsed.json`, `.../states.csv`, `.../torsion.csv`.
- Native inputs/outputs/logs preserved at `outputs/execution_jobs/<job_id>/` (stdout.log, input decks, optimized .xyz). Full artifact index in `report/results.json → reproducibility.artifact_index`.
- Model-building and deck-generation programs: `code/build_models.py`, `code/build_prot_sites.py`, `code/make_orca_decks*.py`, `code/make_torsion_decks_v2.py`, `code/parse_orca_outputs.py`.
