# BDD → 3T-CN substitution in a PM6-derived donor backbone: unit-intrinsic vs incorporation effects

## Direct answer

Replacing the terminal BDD unit of the matched PM6-type tetramer BDT-F–BDD–BDT-F–BDD (`t_ref`) with 3T-CN attached through its 5″ end (`t_cn`, BDT-F–BDD–BDT-F–3T-CN) makes **almost no change to the donor's frontier electronic structure once the comparison is made at matched backbone conformation**, while it **adds a large, unit-intrinsic local dipole** and **slightly softens the inter-ring torsional potential at the substituted junction**. The molecular explanation that connects the substitution to donor behavior and aggregation tendency is therefore:

1. **Unit-intrinsic effects (present in the isolated, H-capped, methyl-side-chain units).** BDD and 3T-CN have nearly identical isolated HOMOs (GFN2: −10.066 vs −10.075 eV; B3LYP-D4/def2-SVP: −5.428 vs −5.472 eV), so 3T-CN is *not* a deeper-HOMO unit. Its isolated LUMO is *shallower* than BDD's by 0.21 eV (GFN2) / 0.10 eV (B3LYP), its vertical EA is 0.37 eV smaller, and its vertical IP is 0.16 eV larger. The nitrile creates a permanent unit dipole of 6.01 D (GFN2) / 5.29 D (B3LYP) versus 0.17 D for BDD. These are properties of the 3T-CN unit itself, independent of the backbone.
2. **Backbone-incorporation effects (appear only when the unit is wired into the conjugated chain).** In the tetramer, the HOMO stays delocalized over the BDT-F/BDD backbone (3T-CN carries only 16% of the HOMO density) and the LUMO stays on the *internal* BDD (60%), **not** on the terminal 3T-CN (11%): the chain does not adopt the isolated-unit level ordering, because conjugation with the electron-rich BDT-F units and the internal BDD acceptor dominates the frontier orbitals. At matched anti-planar junction conformation the B3LYP HOMO/LUMO shifts are +0.024/+0.005 eV (gap −0.018 eV) — i.e. within method noise of zero. The apparent small frontier deepening seen at each molecule's own relaxed minimum (HOMO −0.057 eV, LUMO −0.027 eV B3LYP; vertical IP +0.045 eV, EA −0.045 eV GFN2) is largely a *conformational* effect: the t_cn conformer search landed on a near-syn terminal junction (~20°) that is ~1.9 kcal/mol above the anti minimum, and syn twisting itself deepens the HOMO. The optical gap is essentially unchanged (CAM-B3LYP TDA S1: 2.512 → 2.538 eV, +0.026 eV; oscillator strength 3.49 → 3.13).
3. **Aggregation tendency.** The calculated torsional profiles show both junctions prefer anti-planar (~180°) with similar stiffness: GFN2 90° barriers 6.70 (t_ref) vs 6.10 (t_cn) kcal/mol; B3LYP model-junction barriers 3.08 (bithiophene) vs 2.02 (3′-methylbithiophene) kcal/mol; syn-planar penalties 1.63 vs 2.14 (GFN2 tetramer) and 0.81 vs 1.07 (B3LYP models). The CN junction is thus *not* more planarity-locking; if anything it is slightly floppier at 90° but pays a slightly higher syn-planar penalty. The inter-ring bond order is essentially unchanged (Wiberg 1.174 → 1.160). What 3T-CN adds for aggregation is (a) the strong local C≡N dipole (unit-intrinsic), which can support dipole–dipole and dipole–backbone interchain interactions, and (b) a flatter, less sterically encumbered terthiophene face compared with the fused, carbonyl-flanked BDD. **These are proposed bulk implications, not computed solid-state results**: no crystal/aggregate calculation was performed, so the sign and magnitude of the net aggregation change cannot be established from this model.

In short: the substitution is electronically almost silent at the frontier-orbital level of the donor chain (the backbone, not the terminal unit, sets HOMO/LUMO), and its main molecular-level consequences are a large intrinsic local dipole and a modestly softer, slightly more syn-averse junction torsion — the ingredients that would modulate interchain packing rather than intrachain donor energetics.

## Model and conventions

- Residue identities taken from `data/inputs/system.json` (graph-explicit BDD; BDT-F = 2,6-connected benzo[1,2-b:4,5-b′]dithiophene with 4-F-5-alkyl pendant thiophenes; 3T-CN = 4,4″-dioctyl-terthiophene-3′-carbonitrile).
- All long alkyl side chains → methyl; all free backbone valences → H. Conjugated skeleton and F substituents preserved. Neutral singlets throughout.
- Matched finite chains: `t_ref` = BDT-F–BDD–BDT-F–BDD (C80H42F4O4S16, 146 atoms), `t_cn` = BDT-F–BDD–BDT-F–3T-CN (C75H41F4NO2S15, 138 atoms). In `t_cn` the third BDT-F bonds to the 5″ end of 3T-CN (outer ring attached at central 5′, farther from the 3′-CN); the unprimed 5 end is H-capped. Orientation verified programmatically: junction anchor → nitrile carbon shortest path = 6 bonds (PASS, `outputs/structures/atom_maps.json`).
- Supporting objects: isolated units `u_bdtf`, `u_bdd`, `u_3tcn`; dyads `d_bdtf_bdd`, `d_bdtf_3tcn`; minimal junction models `j_bdd_model` (2,2′-bithiophene, C8H6S2) and `j_cn_model` (3′-methyl-2,2′-bithiophene, C9H8S2). The methyl in `j_cn_model` mimics the steric position of the 3′-CN without its electronics; the models isolate *torsional* unit effects from full-chain conjugation.
- Structures built with RDKit ETKDGv3 + MMFF94s (managed analysis job `job_9dd5575bfac646278f082ee947d29024`), 42 conformers total; all formula checks PASS.

## Methods and parameters

| Level | Software | Settings | Use |
|---|---|---|---|
| GFN2-xTB | xtb 6.7.1 | normal opt, neutral singlet | 42-conformer optimization batch; relaxed dihedral scans ($constrain/$scan, force constant 1.0, 25 points 0–360°, maxcycle 300); charged single points (±1) |
| B3LYP-D4/def2-SVP | ORCA 6.1.1 | RIJCOSX, def2/J, TightSCF | orbital calculations + MO exports (orca_2json) on 5 molecules; single points on refined/anti geometries; model-junction relaxed scans (%geom Scan, MaxIter 300) |
| CAM-B3LYP-D4/def2-SVP TDA | ORCA 6.1.1 | 6 singlet roots | S1 energies/oscillator strengths of both tetramers |
| r2SCAN-3c | ORCA 6.1.1 | TightSCF Opt | independent geometry refinement of both tetramers |

Frontier-orbital unit decomposition: coefficient-square AO populations mapped AO→atom→residue unit (H assigned to nearest labeled heavy atom). Vertical IP = E(N−1)−E(N), vertical EA = E(N)−E(N+1) at the neutral GFN2 geometry; hole/electron localization from CM5 charge differences partitioned per unit. xTB charge sign convention was verified from printed electron counts (charge +1 → N−1 electrons → cation); an initial label inversion was detected and corrected by recomputation (see Failed attempts).

## Intermediate results

### 1. Isolated units (unit-intrinsic properties)

| Quantity | u_bdtf | u_bdd | u_3tcn |
|---|---|---|---|
| GFN2 HOMO / LUMO (eV) | −9.975 / −7.915 | −10.066 / −8.296 | −10.075 / −8.084 |
| B3LYP HOMO / LUMO (eV) | −5.250 / −1.785 | −5.428 / −2.241 | −5.472 / −2.143 |
| GFN2 dipole (D) | 0.00 | 0.17 | 6.01 |
| B3LYP dipole (D) | 0.00 | 0.17 | 5.29 |
| Vertical IP / EA (eV, GFN2) | 11.713 / 6.123 | 11.835 / 6.489 | 11.997 / 6.119 |

3T-CN ≈ BDD in HOMO depth; 3T-CN LUMO is 0.21 eV (GFN2) / 0.10 eV (B3LYP) *shallower*; EA advantage of BDD = 0.37 eV; dipole contrast ≈ 5.8 D. Sources: `outputs/analysis/xtb_electronic.json`, `outputs/analysis/orca_frontier.json`, `outputs/analysis/redox_analysis_v2.json`.

### 2. Matched tetramers at their own GFN2 minima

| Quantity | t_ref | t_cn | Δ(CN−ref) |
|---|---|---|---|
| GFN2 HOMO / LUMO (eV) | −9.774 / −8.550 | −9.821 / −8.571 | −0.047 / −0.021 |
| B3LYP HOMO / LUMO (eV) | −4.932 / −2.684 | −4.989 / −2.710 | −0.057 / −0.027 |
| Vertical IP / EA (eV, GFN2) | 10.647 / 7.650 | 10.692 / 7.605 | +0.045 / −0.045 |
| Terminal-junction Wiberg BO | 1.174 | 1.160 | −0.013 |
| CAM-B3LYP TDA S1 (eV) / f | 2.512 / 3.488 | 2.538 / 3.129 | +0.026 / −0.359 |
| B3LYP dipole (D) | 1.53 | 3.04 | +1.52 |

HOMO unit fractions (B3LYP): t_ref BDTF2 0.436, BDD1 0.274, BDD2 0.194, BDTF1 0.088; t_cn BDTF2 0.351, BDD1 0.320, 3TCN1 0.161, BDTF1 0.155. LUMO: t_ref BDD1 0.454, BDD2 0.274; t_cn BDD1 0.603, 3TCN1 0.111. **The terminal 3T-CN does not capture the LUMO despite being an isolated acceptor-like unit** — incorporation into the chain reorders the effective acceptor strength. Hole (cation CM5 Δq): t_cn BDTF1 0.218, BDTF2 0.179, BDD1 0.141, 3TCN1 0.145 — the hole remains backbone-delocalized, with slightly *less* on the terminal unit than in t_ref (BDD2 0.165). Added electron: t_cn BDD1 −0.256 vs 3TCN1 −0.165 (t_ref BDD1 −0.235, BDD2 −0.231).

### 3. Conformational correction (key intermediate finding)

The t_cn conformer minimum has a near-syn terminal junction (S–C–C–S φ = 19.5° GFN2, 25.0° after r2SCAN-3c), while t_ref is anti (176.3°/178.4°). The GFN2 relaxed scan shows anti is the true minimum for both; the selected t_cn conformer lies 1.85 kcal/mol above its scan minimum (t_ref's selected conformer is 3.32 kcal/mol *below* its scan minimum because other junctions relax further). Extracting the anti-planar scan frames and recomputing B3LYP single points at matched φ≈180°:

| Matched-anti B3LYP | t_ref | t_cn | Δ |
|---|---|---|---|
| HOMO (eV) | −4.976 | −4.952 | +0.024 |
| LUMO (eV) | −2.720 | −2.715 | +0.005 |
| Gap (eV) | 2.255 | 2.237 | −0.018 |
| Dipole (D) | 1.55 | 2.51 | +0.96 |

So the ~0.05 eV frontier "deepening" at relaxed minima is mostly conformational; at matched conformation the electronic substitution effect is ≤0.03 eV, while ~1 D of extra chain dipole survives. Sources: `outputs/analysis/junction_conformers.json`, `outputs/analysis/anti_frame_sp.json`, `outputs/analysis/refinement_analysis.json`.

### 4. Junction torsion profiles

GFN2 relaxed scans (25 points, 0–360°), relative energies kcal/mol:

| System | min φ | 90° barrier | syn-planar (0°) |
|---|---|---|---|
| t_ref terminal junction | 179.9° | 6.70 | 1.63 |
| t_cn terminal junction | 180.0° | 6.10 | 2.14 |
| d_bdtf_bdd | 179.8° | 7.25 | 1.80 |
| d_bdtf_3tcn | 179.9° | 5.84 | 1.98 |
| j_bdd_model (smooth branch) | ±180° | 5.30 | 1.46 |
| j_cn_model | 180° | 4.60 | 2.43 |

B3LYP-D4/def2-SVP model scans (final, valid runs): j_bdd_model (v4, −180→0°, 7/7 converged): min 180°, 90° barrier 3.08, syn 0.81; j_cn_model (v3, 0→360°, 13/13 converged): min 150° (180° only +0.01), 90° barrier 2.02, syn 1.07. Both methods agree: **the CN-side junction has a lower perpendicular barrier but a higher syn-planar penalty**; anti-planarity is preferred in all cases. The syn penalty increase is consistent with the S···S contact across the junction tightening from 3.23 Å (t_ref syn) to 3.11 Å (t_cn syn) (`outputs/analysis/junction_conformers.json`).

### 5. r2SCAN-3c cross-check

Both tetramers re-optimized at r2SCAN-3c (converged, normal termination): all backbone junctions remain near anti-planar (t_ref: −174.2°, 178.0°, 178.4°; t_cn: −171.2°, −176.6°, terminal +25.0°). B3LYP single points on the refined geometries give HOMO −5.022/−5.084, LUMO −2.732/−2.718 (gap 2.290/2.366 eV) — the same qualitative picture (small shifts, gap change ≤0.08 eV), with the residual difference again dominated by the terminal-junction conformation. Heavy-atom RMSD vs GFN2: 1.33 Å (t_ref, mostly side-chain/junction relaxation) and 0.77 Å (t_cn).

## What belongs to the unit vs to the backbone

- **Unit-intrinsic:** near-equal HOMO depth of BDD/3T-CN; shallower isolated 3T-CN LUMO and smaller EA; large CN dipole; slightly higher syn-planar steric penalty of the 3′-substituted junction (reproduced by the methyl-only model, so it is steric/positional, not nitrile-electronic).
- **Incorporation-generated:** frontier delocalization over BDT-F/BDD that overrides the isolated-unit LUMO ordering (LUMO stays on internal BDD); near-cancellation of the isolated-unit IP/EA differences in the tetramer (±0.045 eV vs ±0.16–0.37 eV isolated); backbone-wide hole delocalization; the near-invariance of S1.
- **Cannot be separated by this model:** the net bulk aggregation change (dipolar attraction vs packing disruption), side-chain-mediated ordering (methyl convention removes alkyl interdigitation), polymer-length effects (tetramer only), and the effect of CN placement statistics in PM6-CN-x (x = 5–20% are composition labels, not simulated here). Solid-state electrostatics, dielectric screening, and film morphology are outside the finite-molecule model.

## Failed attempts and corrections (preserved)

1. **Structure build (3 failed iterations):** orientation assertion initially expected 5 bonds anchor→CN (correct is 6 via S1″); KeyError on H-atom unit props; wrong GetRingInfo API. Fixed; final build PASS for all 9 molecules.
2. **Charged-state label inversion:** first cation/anion batches used an inverted charge-sign assumption. Detected via printed electron counts; both species recomputed with corrected batches (energies identical, labels swapped). Wrong-label output quarantined as `outputs/analysis/redox_analysis_INVERTED_states.json`; corrected results in `redox_analysis_v2.json`.
3. **Redox analysis valence bug:** first analysis used full atomic numbers for xTB electron counts (S=16); xTB is valence-only (S=6). Fixed in v3 of the program.
4. **DFT model scans v1/v2 (invalid coordinate):** decks constrained `D 0 1 2 3` — four consecutive carbons, not the S–C–C–S junction torsion. Produced unphysical ~118 kcal deformations and spurious "linearity" failures at step 11. v1 logs and partial parse preserved (`outputs/execution_jobs/job_6689d57a337b43bea1871dcb295f21a5/`, `job_e9a4d968963741d98cf61300e08e7a98/`, `outputs/analysis/dft_scan_partial_INVALID_quartet.json`); v2 jobs cancelled.
5. **j_bdd GFN2 scan branch artifact:** frames +16°…+59° jump ~68–73 kcal/mol (H-pass-through/ring-opened branch: C4–S8 stretched to 3.26 Å). Excluded; smooth-branch barrier 5.30 kcal/mol used. The naive "clean barrier" field in `scan_analysis_v2.json` (73.29) is artifact-contaminated and superseded by `barrier_kcal_smooth_branch` in `final_comparison.json`.
6. **j_bdd DFT scan v3 (ring opening):** starting the correct-quartet scan at syn 0° triggered ORCA "Decreasing the constraint accuracy" and the optimizer opened both thiophene rings (C3–S9/C4–S8 → 3.24 Å). Invalid; preserved at `outputs/execution_jobs/job_953069d2ac004c47980e01029be40102/` and `outputs/analysis/dft_scans_v3_mixed.json` (j_cn part valid). v4 scan from anti −180→0° completed cleanly (7/7, rings intact, no constraint warnings) and is the reported j_bdd DFT profile.
7. **Partial-scan parser print bug:** None-format crash on missing step-11 xyz; fixed (None-safe formatting).

## Resource use

All computation ran through the managed Chemistry MCP layers within the 48-core / 204800 MiB / 0-GPU budget. Largest jobs: r2SCAN-3c tetramer optimizations (12 cores, ~3.5–3.7 h each), DFT model scans (8 cores; j_bdd v3 4.1 h invalid + v4 0.65 h valid; j_cn v3 2.75 h), B3LYP single points (8 cores, ~10 min each), GFN2 batches (42 optimizations + 6 scans + 18 charged single points, 1–2 cores each). Analysis programs: 1 core, seconds each.

## Artifact map (key paths)

- Structures & maps: `outputs/structures/{molecules.sdf,atom_maps.json,build_manifest.json}`, `outputs/structures/xyz/`, `outputs/minima/`, `outputs/refined/`
- GFN2 electronic: `outputs/analysis/xtb_electronic.json`; redox: `outputs/analysis/redox_analysis_v2.json`; GFN2 scans: `outputs/analysis/scan_analysis_v2.json`
- B3LYP frontier: `outputs/analysis/orca_frontier.json`; TDA results: `outputs/execution_results/0f99fa3c34bfb28ecebbdb1fd883e57410c9ac240b309bf2367c0f6b0c0f1eb8.json` (t_ref), `outputs/execution_results/5a95a02ef22a4e37d7011e731e89b31568afa5272ab85a7b61032fc75f268e30.json` (t_cn)
- DFT junction scans (valid): `outputs/analysis/dft_scans_final.json`; refinement: `outputs/analysis/refinement_analysis.json`; matched-anti SP: `outputs/analysis/anti_frame_sp.json`; junction conformers/contacts: `outputs/analysis/junction_conformers.json`
- Aggregation: `outputs/analysis/final_comparison.json`
- Job maps: `code/opt_batch_map.json`, `code/charged_job_map.json`, `code/orca_job_map.json`, `code/dft_scan_jobs_final.json`
- Programs: `code/build_structures.py`, `code/rank_and_prepare_scans.py`, `code/extract_xtb_electronic.py`, `code/analyze_scans_redox.py`, `code/orca_frontier_analysis.py`, `code/parse_dft_scans_v3.py`, `code/analyze_refinement.py`, `code/extract_anti_frames.py`, `code/parse_anti_sp.py`, `code/final_comparison.py`
- Raw job outputs/logs: `outputs/execution_jobs/<job_id>/` (128 job directories, including failed attempts)
