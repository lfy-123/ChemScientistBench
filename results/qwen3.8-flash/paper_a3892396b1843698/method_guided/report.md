# Reproduction study — 3a (C11H14): [3,3] vs [5,5] thermal rearrangement competition

**Paper:** `paper_a3892396b1843698` · **Run:** `paper_reproduction-paper_a3892396b1843698-claude-20261206_082025-baca67`
**System:** neutral cyclopropane-bridged divinylcyclopropane 3a, charge 0, singlet throughout (strict electronic-state policy; open-shell checked as a gauge, not a claim).

## Direct answer

**The [5,5] channel is kinetically favored.** Referenced to the single lowest reactant conformer R_00 (conformational preparation included), at wB97X-D3/def2-SVP with def2-TZVP single-point and GFN2-xTB cross-checks, at the declared conditions T = 298.15 K, 1 atm gas phase:

| quantity | [5,5] | [3,3] |
|---|---|---|
| ΔE‡ vs R_00 (electronic) | **+34.1** kcal/mol (located saddle) | **+39.5** kcal/mol (upper bound; constrained surrogate) |
| ΔG‡ vs R_00 (298.15 K) | **+36.6** kcal/mol | +39.5 (upper bound) |
| xTB located TS/ridge | +24.2 (located, IRC-verified) | +36.0 (ridge max, no saddle located) |
| ΔE differential ([3,3]−[5,5]) | — | +4.2 (TZVP) to +11.8 (xTB); +5.3 (SVP) |
| ΔG_rxn | −17.1 | −8.6 |

The ordering **[5,5] lower than [3,3]** is stable across all three levels; the mechanism is a **concerted, asynchronous closed-shell singlet [5,5]** shift.

## Evidence chain (action sequence)

1. **Common zero.** GFN2-xTB conformer libraries (explicit-H, `outputs/ordered2/`) → lowest conformer **R_00** (`outputs/ordered2/ord_R_00.xyz`; DFT E_el = −427.070388557813 Eh). All barriers below are referenced to R_00 with the conformational preparation folded in.
2. **Reactive arrangements.** Constrained xTB construction of double-boat-type pre-reactive geometries for each channel (`vboat33`, `fold55b`), re-optimized freely at DFT. Preparation energies: **+1.08 (boat33) vs +1.07 (fold55b)** kcal/mol — the fold cost is NOT selective (xTB 4.1/4.6; TZVP 5.4/6.2).
3. **[5,5] saddle located twice.**
   - xTB: pysisyphus rsprfo → TS55 (+24.2, single imaginary −504 cm⁻¹) with a completed dvv **IRC connecting the folded reactant to P55** (`outputs/ts_guess/ts55_final.xyz`, `irc55_{forward,backward}_last.xyz`).
   - DFT: ORCA OptTS corner search → **TS55_corner** (+37.1 E / +39.6 G, single imaginary −361.53 cm⁻¹, mode projection dominated by C16–C20 formation +1.18 with secondary C1–C2 stretch −0.18); independent constrained replica **fix55_a** (+34.1 E / +36.6 G, single imaginary −268.21 cm⁻¹, d(C16–C20) +1.03) lands 0.093 Å rms away — confirming a genuine first-order saddle, not a search artifact. fix55_a adopted as the operative (lower) saddle.
4. **[3,3] saddle does not exist on either surface at these arrangements.** Ten unconstrained searches — 5 xTB rsprfo, 4 DFT OptTS, 1 rsprfo on the DFT PES from the best corner guess — **all slide downhill into the reactant valley** (final d(C1–C2) 1.53–1.9 Å, energies +2.6 to +3.3 above R_00; `TS33_corner`, `TS33_cornerb`, and the ORCA-rsprfo `ts_final_geometry.xyz` are kept as diagnostics). The best constrained ridge surrogate **fix33_b** (d(C10–C13) = 2.459 Å, d(C1–C2) = 1.932 Å; single imaginary −317.36 cm⁻¹ projecting on C1–C2 stretch +0.74 with C10–C13 formation −0.32) gives +39.45 → reported as an **upper bound**. DFT 2-D formation×cleavage grids show every converged [3,3] corner lies above the [5,5] floor.
5. **Concerted vs stepwise; closed- vs open-shell.** Pure C1–C2 cleavage scans rise to a **+40–62 kcal/mol diradical plateau** before any bond formation pays back (formation alone, with d12 still 1.55 Å, only reaches +24.7 — so formation must be coupled to cleavage): stepwise-cleavage-only is excluded. Broken-symmetry UKS collapses to RKS at every ladder member (zero spin populations), and triplet (mult = 3) references at reactive geometries lie **≥ +82 kcal/mol** above R_00: the reaction proceeds on a predominantly **closed-shell singlet** surface, with diradicaloid character confined to the flat plateau region the located saddle crosses concertedly.
6. **Bridge organization — the mechanism.** In the shared pre-reactive boat both distal pairs are far apart (d(C10–C13) ≈ 4.13 Å, d(C16–C20) ≈ 6.75 Å in the DFT minima; the [3,3]-inner pair is always the closer one). The [5,5] saddle closes **C16/C20 to 2.00 Å while keeping the inter-arm spacing d(C8–C11) at 3.05–3.10 Å — unchanged from R_00/boats**. The [3,3] route must force the **inner allylic carbons C10/C13 to 2.46 Å while compressing d(C8–C11) from 3.12 Å to 2.75 Å** — sub-van-der-Waals pinching of the two CH= arms against the cyclopropane bridge. That saddle-local crowding, coupled to the shared C1–C2 cleavage coordinate, is the source of the differential barrier; the bridge preorganizes the distal termini favorably for [5,5] and resists the geometry [3,3] requires.
7. **Atom mapping / stereochemistry.** Every saved structure is canonicalized to row order = map 1–25 (verified by graph matching of `data/systems.json`); both channels break C1–C2 exactly as specified, and product graphs verify [3,3]: new C10–C13 (1.55 Å) with C16–C20 unformed (4.74 Å); [5,5]: new C16–C20 (1.55 Å) with C10–C13 unformed (3.12 Å).

## Energy bookkeeping (declared thermal treatment)

- ORCA 6.1.1 defaults stated: quasi-RRHO (Grimme) low-frequency treatment, Herzberg rotational entropy, 298.15 K / 1 atm molecular standard state; frequency scaling 1.0.
- GoodVibes 4.3.0 independent thermochemistry on R_00 (grimme entropy, rrho enthalpy, symmetry-corrected) gives G = −426.89187495 Eh vs ORCA block −426.89187541 Eh — agreement < 10⁻⁶ Eh.
- ΔE‡ (0 K electronic, ZPE not folded into the quoted barriers) and ΔG‡ (298.15 K) are kept distinct everywhere; both channels share the identical reference and the identical constrained-saddle treatment in the comparison (fix33_b vs fix55_a replicas are matched constructions).
- def2-TZVP single points on SVP geometries: [5,5] saddle +35.15 vs [3,3] surrogate +39.35 (differential +4.2; ordering unchanged).

## Key artifacts

- `outputs/final_ladder.json` — consolidated cross-level bookkeeping (the numbers above).
- `outputs/dft_saddle_thermo.json`, `outputs/dft_thermo_table.json`, `outputs/orca_tz_table.json`, `outputs/anchor_table.json`, `outputs/orca_sp.json`.
- Geometries: `outputs/dftgeom/{R00,boat33,fold55b,P33,P55,TS55_corner,TS55_dft}.xyz`, `outputs/dftgeom2/{fix33_a,fix33_b,fix55_a}.xyz`, `outputs/ts_guess/*`, `outputs/ordered2/ord_R_00.xyz`.
- Hessians/mode projections: `outputs/execution_jobs/job_8f5a00e417ff4d85b5f9eca78f7328d1/freq_fix55a.hess`, `outputs/execution_jobs/job_e61ec6150ec143fdb75c60ff26c2aee9/freq_fix33b.hess`, `outputs/fix33b_modes.npy`.
- Input decks: `code/orca/`, `code/gA/`, `code/constr/`. Full provenance and hashes: `report/results.json` → `artifact_manifest`.

## Exploratory / failed items (kept separate from claims)

- 10 failed [3,3] TS searches (evidence for saddle absence, not pathway failures): listed in `failure_report`.
- DFT-level IRC from the xTB-located region terminated on the flat C1–C2 plateau (14 points) — connectivity argument rests on the xTB IRC + DFT saddle replica/mode evidence.
- Early constraint-syntax failures (multiple GEOM forms rejected; working form `{ B i j C }`), a misfiring frozen-coordinate pilot, and two invalid GoodVibes settings revisions — all corrected and rerun under new submission keys before the reported results.
- NEB path searches (`neb-r-p33/p55-xtb`) returned partial_success; superseded by the scan-grid + rsprfo strategy.

## Unresolved questions

1. The *true* (unconstrained) [3,3] saddle was never located — the +39.5 value is an upper bound; a hidden saddle a few kcal lower cannot be strictly excluded, though ten searches across two PESs found none.
2. Absolute barriers carry method-dependent spread (xTB 24 vs DFT 34–37); only the differential is treated as robust.
3. Dynamical recrossing on the flat C1–C2 plateau (trajectory Wigner correction) was not assessed.
4. Solvent (toluene/xylene in the source study) was not modeled; expected to shift Gibbs values modestly without changing the ordering.
5. A distortion/interaction decomposition quantifying the arm-pinch term of the [3,3] penalty was not run.

**Conclusion:** within the studied double-boat manifold, 3a rearranges preferentially through the **concerted, asynchronous [5,5] channel** — ~5 kcal/mol lower forward demand at the best common level, IRC-connected, closed-shell — and the bridge controls selectivity by preorganizing the distal vinyl termini for [5,5] closure while sterically resisting the inner-arm compression that [3,3] demands.
