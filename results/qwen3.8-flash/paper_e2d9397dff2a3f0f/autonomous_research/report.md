# N–N Bond Formation Between the Ru–bda Nitrene and NH₃: Local Mechanism and Ligand Role

**Paper:** `paper_e2d9397dff2a3f0f` · **Schema:** `batch4.open_research.v2`
**Scope:** intact inventory species [Ru(bda)(py)₂(=N)]⁺ (RuC₂₂H₁₆N₅O₄, +1) + one neutral NH₃, implicit MeCN, 298.15 K. All computations run as managed Chemistry MCP jobs (xtb 6.7.1 / ORCA 6.1.1 / sella / pysisyphus; 194 job records). Machine-readable results: `report/results.json`.

---

## 1. Answer in one paragraph

The best local mechanism is **direct nucleophilic attack of NH₃ on the terminal nitrogen of a closed-shell singlet equatorial Ru–imido (nitrene), with the bda carboxylate arm acting as a built-in proton relay that gates entry**. The activation demand is concentrated in the entrance channel: a first-order saddle whose imaginary mode is the transfer of one NH₃ proton to the pendant carboxylate oxygen (O3) lies **ΔG‡ = +2.8 kcal/mol above the actual reactant state (I + separated NH₃, 1 M, 298.15 K, implicit MeCN)**; once the relay proton moves, N–N contraction is barrierless and highly exergonic (**≈ −105 to −122 kcal/mol**) to a Ru–hydrazido/diazene product (N–N 1.254 Å, Mayer order 1.49). Alternative local channels are quantitatively worse: H-atom transfer without coupling (+16.4), inner-sphere coupling after pyridine loss (+11.0 prepayment, then a +16.6 in-cage ridge), a capped 7-coordinate adduct that collapses to pyridine cyclometalation (−109.7 below I; a decomposition sink), and the axial nitrene isomer (+3.5). The ligand is causally involved — **carboxylate** = proton relay/base (freezing the relay proton caps the descent at −15.1 vs −62.0 kcal/mol; the product tautomer with the proton on the carboxylate O is 8.9–29.5 kcal/mol more stable), **pyridines** = keep the nitrene equatorial and leave an open axial approach corridor (C–H···N contacts 2.6–2.9 Å); a **sulfonate** (bcs) analog still binds NH₃ but cannot pre-organize the relay (H···O ≥ 4.3 Å through the entrance region).

## 2. The starting state (required result 1)

| quantity | value | evidence |
|---|---|---|
| constitution / charge | RuC₂₂H₁₆N₅O₄⁺ + NH₃ (52 atoms) | fixed for every deck (`outputs/decks6/meta6.json`) |
| ground-state description | **singlet** equatorial Ru= N imido | `outputs/opt/I_typeN_singlet.xyz` (E = −88.91083 Ha) |
| Ru=N / Mayer order | 1.64 Å / 2.84 | `outputs/qa6.json` |
| S–T gap | singlet below triplet by **8.7 kcal/mol** (T = −88.89696 Ha) | `outputs/final_summary.json` S2 |
| axial nitrene isomer | +3.5 kcal/mol | `outputs/final_map.json` |
| hemilabile arm | one carboxylate O dissociated (Ru–O 3.33 Å); relay O3 sits 2.5–2.8 Å from N_nit | S3 |
| access to N site | axial corridor open; shortest py C–H···N_nit 2.6–2.9 Å | S14 |

Charge alone was not used to assign the state: singlet and triplet were optimized and compared, and the imido assignment rests on bond length + Mayer order (2.84 ≈ formal Ruᴵⱽ=N²⁻/Ruⱽⁱ=N²⁻ limit).

## 3. The mechanism and its activation demands (required result 2)

### 3.1 Route coordinates (GFN2-xTB, electronic energies vs **I + separated NH₃** = −93.337076 Ha)

```
I + NH3 ──(approach, barrierless on e-surface, best ridge −1.7)──► EC_relay −8.3 / docked EC −30.3
EC ──(TS_f8: NH3–H → O3 relay transfer; ΔG‡(solv,1M) = +2.8)──► H-bonded relay adduct
   └── N–N contraction: relay2d concerted scan −62.0 monotone (proton relayed)
        control: OH frozen 1.85 Å → saturates at −15.1
        norelay 1-D: −99.8 only after NH3 rotates to deliver H to the carboxylate
   └──► P  [Ru–NH–NH2]⁺  −122.0 (e) / −105.4 (RRHO 1 M)      Pa  −94.8   Pb  −85.9
```

- **Entrance ridge.** Approach ladders from NN = 3.2 Å (relay8/norelay8) are essentially flat to NN ≈ 2.88 Å (−0.6), rise to a maximum at **NN = 2.35 Å that is 1.7 kcal/mol *below* the separated-reagent asymptote** and 6.6 kcal/mol above the loose encounter minimum (S4a/S4b). So on the bare electronic surface there is no positive entrance barrier from solution-separated reagents; the barrier appears only after free-energy (entropy + solvation + 1 M) bookkeeping around the located saddle.
- **The saddle.** Sella (xTB calculator) converged from the ridge frame to **TS_f8** (NN = 2.96 Å, Nn–H = 2.52 Å, O3–Ru = 2.19 Å): analytic Hessian gives **exactly one imaginary frequency, −130.25 cm⁻¹**; mass-weighted mode projections are **N–H 0.567, H···O3 0.257, N–N 0.002, Ru–N 0.001** — the motion is *relay proton transfer*, not N–N stretching (S5). A second candidate saddle from a grid guess was **rejected** (its imaginary mode corresponded to NN 3.68 Å artefact geometry; −42.0 cm⁻¹).
- **Elementary Gibbs activation energy (finite electronic path distinguished from ΔG‡):**
  - native RRHO (1 atm, gas): **+4.9**
  - ALPB-MeCN differential: **−0.1**
  - 1 atm → 1 M standard state (−RT ln 24.465 per association): **−1.9**
  - **ΔG‡(solution, 1 M, 298.15 K) = +2.8 kcal/mol vs I + NH₃**; independent PBEh-3c/CPCM(acetonitrile) electronic value at the same geometry: **+0.9**. Honest reading: *small barrier (≤ 7), relay-proton-transfer in character* (S6; uncertainty §6).
- **N–N formation itself:** past the relay transfer no separate maximum exists — the concerted 2-D scan descends **−62.0 kcal/mol monotonically**; freezing the relay proton (hold-OH control) saturates the same coordinate at **−15.1** (S12). Product P: NN 1.254 Å, MBO 1.49, **−122.0 (electronic) / −105.4 (RRHO) / −113.6 (PBEh-3c)** (S8). Proton ends up on the **carboxylate O** (Pa below Pb by 8.9 xTB / 29.5 DFT kcal/mol) (S9a/S9b).

### 3.2 Competing local channels, same reference (all rejected)

| channel | activation / demand | vs selected route | evidence |
|---|---|---|---|
| HAT to nitrene, no coupling (NN frozen 2.9 Å) | max **+16.4** vs I+NH₃ (+34.6 from its anchor) | +13.6 worse than saddle | `outputs/scan6/hat6_scan.log` (S10) |
| inner-sphere (py dissociation + NH₃ at Ru) | +11.0 (IS6+py) **then** +16.6 in-cage N–N ridge with Ru–NH₃ rupture → ≈ **+27.6** | ≫ +2.8 | `outputs/opt6/IS6.xyz`, `outputs/scan6/is6_scan.log` (S11a/S11b) |
| axial-nitrene attack | isomer **+3.5** uphill before any coupling | disfavored pre-equilibrium | `outputs/final_map.json` (S2a/S2b) |
| 7-coordinate capped adduct | collapses to cyclometalated isomer **−109.7** below I | decomposition sink, not coupling | A7 record (S15) |
| triplet surface | EC triplet +21 (docked geometry); no own saddle searched | not competitive | S2 / uncertainty |

### 3.3 Connectivity checks

NEB (7 images, ridge → Pa) is monotone downhill; unconstrained relaxation of the saddle falls toward the encounter/product ends as expected; the IRC from TS_f8 traced only **2 steps** before terminating in the shallow entrance region — treated as a limitation, with connectivity instead triangulated by relaxations + scans + grid (validity check V2).

## 4. Role of the ligand environment (required result 3) — atom-resolved

1. **Carboxylate arm = proton relay/base (decisive).**
   - The saddle's imaginary mode is the NH₃→**O3** proton transfer (projection 0.257 on H···O3; S5).
   - Docking advantage: relay-docked EC −30.3 (electronic; PBEh-3c on a representative relay geometry −56.2) vs loose rotamer −8.3 (S7a/S7b).
   - Protocol triangulation (V4): concerted relay scan −62.0; **frozen-proton control −15.1**; free-proton docked channel tracks **OH 2.15 → 1.63 Å** while NN contracts 3.45 → 1.50 Å (S12).
   - NN×OH grid (20 points): at fixed NN all relay separations 1.75–2.30 Å lie within **1.4 kcal/mol**, minimum near 2.1 Å — a low-barrier **shared-proton** valley, i.e. no second barrier for the proton after entry (`outputs/grid_opt.json`).
   - Product side: carboxylate-protonated **Pa** is the preferred tautomer (S9a/S9b) — the arm stores the proton.
2. **Pyridines = geometry and access control.** Both N donors stay bound (Ru–N 2.10–2.20 Å); they force the imido equatorial (axial isomer +3.5) and leave the axial approach corridor open (2.6–2.9 Å C–H···N contacts; S1a/S1b, S14). Removing one costs +11.0 and forces the inferior inner-sphere channel (S11a/S11b).
3. **Ligand identity matters (contrast test).** The **bcs sulfonate** analog still binds NH₃ (−19.4 kcal/mol) but never pre-presents a relay acceptor (H···O ≥ 4.3 Å through NN 2.60→2.50 Å); coupling is committed only when the arm swings in at NN ≤ 2.4 Å (S13a/S13b). The relay function is thus carboxylate-specific within this ligand family (claim C4, with its recorded caveat).

## 5. Actions / backends / parameters actually used

| stage | engine & settings | records |
|---|---|---|
| structure/deck construction, scans, Hessians, ALPB | native `xtb 6.7.1`: `--gfn 2 --chrg 1 --uhf 0|2`, `--opt`, `--hess`, `--alpb acetonitrile --sp`, in-file `$constrain`/`$scan` (`mode=concerted` for 2-D; force 4.0–5.0) | R1–R5, R7, R8, R11 |
| saddle search | typed Action `locate_transition_state` (backend **sella**, component calculator xtb/GFN2; charge 1, multiplicity 1) | R6 |
| NEB / IRC | typed Actions `search_reaction_path`, `trace_intrinsic_reaction_coordinate` (backend **pysisyphus**, integrator `eulerpc`, hessian_init `xtb`) | R10 |
| DFT check | typed Action `calculate_energy` (backend **orca**, **PBEh-3c**, D3BJ, CPCM acetonitrile, single points) | R9 |
| thermochemistry / mode analysis / aggregation | managed `submit_analysis_program` (runtime `core`): quasi-RRHO table, mass-weighted Hessian projections, final summary + hashing | R7, R12 |

Electonic states: every job declared charge + multiplicity/unpaired electrons; strict electron-parity validation passed after one correction (neutral NH₃ at charge 0).

## 6. Uncertainty and limitations

- GFN2-xTB working surface: ±2–3 kcal/mol on barrier entries. The cluster {+2.8 ΔG‡, +0.9 DFT electronic, −1.7 electronic ridge} supports "**small, relay-gated entrance barrier**" rather than a point value; channel separations ≥10 kcal/mol (HAT, inner-sphere, cyclometalation, product depth) are robust.
- PBEh-3c = single points on xTB geometries; no full DFT optimizations/frequencies (budget).
- One NH₃, implicit solvent, no counterion/explicit bulk base; beyond-first-N–N steps and electrochemical bookkeeping out of scope.
- IRC short (2 steps); triplet encounter saddle not searched; bcs contrast geometric (no saddle located).
- Finite-model statement: conclusions are about *this* admissible inventory in *this* solvation model; they constrain but do not prove behavior of the experimental catalyst under turnover.

## 7. Deliverables and provenance

- `report/results.json` — full structured document (objects, methods, 13 records with job ids, 15 results, 4 claims, 4 validity checks, decision log, 45-entry SHA-256 artifact manifest, resource usage: ≈205.9 core-hours over 194 managed jobs).
- Key artifacts: `outputs/final_summary.json` (energetics table), `outputs/structures/TS_f8_clean.xyz` + `outputs/tsf8_mode.json` + `outputs/hess/TSf8.vibspectrum` (saddle & character), `outputs/scan6/*.log` (all channels), `outputs/grid_opt.json` (relay valley), `outputs/qa6.json` (atom-resolved QA), `outputs/alpb.json`, `outputs/orca_pbe3c.json`, `outputs/thermo.json`.
- Submission receipts kept (e.g. `assemble-results-v3/v4`: job_f50432f9…, job_6efc52c8…); failed/rejected attempts are recorded with `failure_reason` in R2–R11.
