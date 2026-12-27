# PM6 → PM6-CN backbone substitution: unit-level vs incorporated-backbone effects

## 1. Direct answer

**Question:** What molecular explanation connects replacing BDD sites by 3T-CN residues in the PM6 backbone to changes in donor electronic behavior and aggregation tendency, and which effects belong to the constituent units vs. arise upon incorporation?

**Answer (from GFN2-xTB calculations on the two matched four-unit segments BDT-F–BDD–BDT-F–BDD and BDT-F–BDD–BDT-F–3T-CN, methyl side-chain convention, H-capped ends):**

1. **The frontier-orbital shifts predicted from isolated units do NOT survive incorporation into the PM6-derived backbone.** Isolated, 3T-CN vs. BDD gives ΔLUMO = +0.208 eV (3T-CN LUMO destabilized), ΔEA = −0.366 eV and ΔHOMO = −0.013 eV. In the four-unit backbone segments these become ΔHOMO = +0.012 eV, ΔLUMO = +0.010 eV, ΔIP = +0.001 eV and ΔEA = −0.041 eV — i.e. essentially zero. The effect is progressively diluted with conjugation length: ΔLUMO goes +0.208 eV (isolated units) → +0.085 eV (two-unit junction) → +0.010 eV (four-unit segment). The frontier levels of the incorporated chain are delocalized over the BDT-F/BDT backbone and are insensitive to the terminal-unit substitution.
2. **The polarity signature of the 3T-CN residue survives incorporation essentially undamped.** The isolated 3T-CN unit carries a permanent dipole of 6.015 D (vs. 0.056 D for BDD); substitution of the terminal unit raises the segment dipole by +5.062 D (1.259 → 6.321 D) and the junction dipole by +4.774 D. The nitrile group is strongly polar in every representation (N ≈ −0.237 e, CN carbon ≈ +0.115 e; nearly unchanged isolated vs. incorporated). The large local dipole is a genuine **unit property that transfers** into the backbone.
3. **The substituted junction does not perturb backbone conjugation or planarity.** The terminal-junction C–C bond (third BDT-F → fourth unit) is near-identical in both segments: length 1.4181 Å (BDD) vs. 1.4185 Å (3T-CN), Wiberg bond order 1.218 vs. 1.195, and near-trans torsion −177.3° vs. +179.0°. The isodesmic substitution energies are ≈ +0.56 kcal/mol (segment level) and +0.70 kcal/mol (junction level) — thermodynamically negligible.

**Molecular account:** the cyano-terthiophene substitution leaves the donor's electronic energetics (HOMO/LUMO/IP/EA, optical gap ≈ 1.20 eV in both segments) nearly unchanged because the frontier orbitals delocalize over the alternating BDT-F/BDD backbone; what it adds is a strong, locally conserved permanent dipole at each substituted site while preserving the near-planar, trans, well-conjugated backbone geometry. The molecular contribution to aggregation tendency is therefore **not** an electronic-energetic one, but a polarity one: each 3T-CN site contributes ~5 D of permanent dipole with uncompromised backbone planarity, providing additional electrostatic (dipole–dipole and CN···H/S) attraction between chains that coexists with the π-stacking of an un-disrupted conjugated backbone. This is a proposed bulk implication — the aggregation free energy itself was not computed (see Limitations).

## 2. Methods, software and parameters

| Stage | Software / backend | Method & settings |
|---|---|---|
| Model construction | RDKit 2025.09.5 (managed analysis job, `core` runtime) | Explicit atom/bond graphs built from the residue definitions in `data/inputs/system.json`; connection sites marked with isotope-2 H markers, connected by single C–C bonds; remaining markers demoted to H caps |
| 3D embedding | RDKit ETKDGv3 + UFF | 8 conformers, seed 20261204, `useRandomCoords`, inter-ring dihedrals set to trans (180°); best (most-trans) conformer selected |
| Geometry optimization | xTB 6.7.1 (native jobs) | GFN2-xTB, `--opt vtight`, charge 0, uhf 0, gas phase (no solvation) |
| Single points / properties | xTB 6.7.1 (native jobs) | GFN2-xTB `--sp` at optimized geometries: neutral (charge 0/uhf 0), cation (charge +1/uhf 1), anion (charge −1/uhf 1); Wiberg bond orders (`wbo`), partial charges, dipole moments from the same outputs |
| Analysis | Managed Python (core runtime) | Dihedral/bond-length/WBO analysis of optimized XYZ; IP/EA from ΔSCF; isodesmic substitution energies |

Temperature: all calculations are 0 K gas-phase electronic-structure calculations (no thermochemistry); "aggregation" discussion is qualitative. Units: energies in Eh as reported by xTB, converted with 1 Eh = 27.211386 eV = 627.5095 kcal/mol; dipoles in Debye; lengths in Å.

Models (methyl side-chain convention, H-capped ends, formulas from RDKit):
- `seg_bdd` = BDT-F–BDD–BDT-F–BDD, C₈₀H₄₂F₄O₄S₁₆ (146 atoms incl. H)
- `seg_cn` = BDT-F–BDD–BDT-F–3T-CN, C₇₅H₄₃F₄NO₂S₁₅ (138 atoms incl. H); the third BDT-F connects to the 5″ end (outer ring attached at central 5′), unprimed 5 end H-capped, per the task convention (verified: ring B sits on central 5′, ring A on 2′)
- `unit_bdtf`, `unit_bdd`, `unit_3tcn` = isolated units, both connection sites H-capped
- `junc_bdd`, `junc_cn` = two-unit junction controls (third BDT-F + fourth unit)

All geometry optimizations converged ("convergence criteria satisfied"; final gradient norms 4×10⁻⁵–2×10⁻⁴ Eh/α). All single points were SCF-converged.

## 3. Key results

### Frontier levels (GFN2-xTB, optimized geometries)

| Model | HOMO (eV) | LUMO (eV) | gap (eV) | dipole (D) |
|---|---|---|---|---|
| unit_bdtf | −9.973 | −7.918 | 2.056 | 0.00 |
| unit_bdd | −10.062 | −8.292 | 1.770 | 0.06 |
| unit_3tcn | −10.075 | −8.084 | 1.991 | 6.02 |
| junc_bdd (BDT-F/BDD) | −9.845 | −8.469 | 1.376 | 1.15 |
| junc_cn (BDT-F/3T-CN) | −9.825 | −8.384 | 1.441 | 5.93 |
| seg_bdd (PM6-like) | −9.765 | −8.565 | 1.199 | 1.26 |
| seg_cn (PM6-CN-like) | −9.753 | −8.556 | 1.197 | 6.32 |

### Substitution effect (3T-CN − BDD) in the three representations

| Quantity | isolated units | two-unit junction | four-unit segment |
|---|---|---|---|
| ΔHOMO (eV) | −0.013 | +0.020 | +0.012 |
| ΔLUMO (eV) | +0.208 | +0.085 | +0.010 |
| ΔIP (eV) | +0.165 | — | +0.001 |
| ΔEA (eV) | −0.366 | — | −0.041 |
| Δdipole (D) | +5.96 | +4.77 | +5.06 |

Vertical IP/EA from ΔSCF (neutral/cation/anion single points at the neutral optimized geometry):
- seg_bdd: IP = 10.641 eV, EA = 7.660 eV
- seg_cn: IP = 10.642 eV, EA = 7.619 eV
- unit_bdd: IP = 11.832 eV, EA = 6.485 eV
- unit_3tcn: IP = 11.998 eV, EA = 6.119 eV

### Terminal junction geometry (third BDT-F → fourth unit)

| Segment | bond length (Å) | Wiberg BO | torsion (°) |
|---|---|---|---|
| seg_bdd (→BDD) | 1.4181 | 1.218 | −177.3 |
| seg_cn (→3T-CN) | 1.4185 | 1.195 | +179.0 |

### Isodesmic substitution reaction energies (stoichiometry and arithmetic)

Segment level:
  E(seg_bdd) + E(unit_3tcn) → E(seg_cn) + E(unit_bdd)
  (−279.985158317021) + (−50.342597332256) = −330.327755649277 Eh (LHS)
  (−260.267907002587) + (−70.058961681649) = −330.326868684236 Eh (RHS)
  ΔE = RHS − LHS = +0.000886965 Eh = **+0.557 kcal/mol** (+0.024 eV)

Junction level:
  E(junc_bdd) + E(unit_3tcn) → E(junc_cn) + E(unit_bdd)
  (−140.483400444821) + (−50.342597332256) = −190.825997777077 Eh (LHS)
  (−120.765914037011) + (−70.058961681649) = −190.824875718660 Eh (RHS)
  ΔE = +0.001122058 Eh = **+0.704 kcal/mol** (+0.031 eV)

### CN group partial charges (GFN2)

| Model | q(N) (e) | q(C of C≡N) (e) |
|---|---|---|
| unit_3tcn | −0.235 | +0.114 |
| junc_cn | −0.237 | +0.115 |
| seg_cn | −0.237 | +0.115 |

## 4. Calculated vs. proposed statements

**Established by calculation (0 K, gas phase, GFN2-xTB, methyl side chains):**
- All numbers in §3.
- The frontier-level substitution effects of isolated units are strongly attenuated upon incorporation (ΔLUMO: +0.208 → +0.085 → +0.010 eV).
- The dipole increment (+5 D) is retained upon incorporation.
- The terminal-junction geometry, bond order and near-trans planarity are essentially unchanged by the substitution; the isodesmic substitution energy is ≈ +0.6–0.7 kcal/mol.

**Proposed bulk implications (NOT computed here):** the molecular contribution to enhanced aggregation of PM6-CN-x relative to PM6 is the ~5 D permanent dipole per 3T-CN site (dipole–dipole and CN···H/S electrostatic attraction between chains) coexisting with an un-disrupted, near-planar conjugated backbone that retains π-stacking capability. This interpretation follows from the calculated local polarity and preserved planarity but no aggregation free energy, morphology or device property was computed.

**What the model cannot separate:** (i) the effect of the real 2-ethylhexyl/n-octyl side chains (replaced by methyl per task convention) on interchain packing; (ii) backbone electronic effects at x% substitution for x = 5/10/15/20 (only the terminal-substitution pair was defined computationally; no random-sequence ensembles); (iii) solvent/temperature effects; (iv) whether the dipole-induced aggregation is attractive or orientational-only; (v) GFN2-xTB-specific method error in absolute frontier energies (~±0.3–0.5 eV typical), though the matched-pair differences are more reliable.

## 5. Action sequence and evidence paths

1. Model construction (managed analysis job `build-models-embed-v8`, job `job_53d6550b9b4c475dbddc1afbed671e0f`): `code/build_models.py` → `outputs/models_summary.json`, `outputs/xyz_*.xyz`
2. GFN2-xTB optimizations (native jobs, keys `xtb-opt-*-v1`): job dirs under `outputs/execution_jobs/`, optimized geometries copied to `outputs/xtbopt_*.xyz`
3. GFN2-xTB neutral single points (keys `xtb-sp-*-final-v2`): energies, HOMO/LUMO, dipoles, wbo, charges
4. GFN2-xTB cation/anion single points (keys `xtb-cat/an-*-v1`): IP/EA by ΔSCF
5. Analysis (managed jobs `analyze-results-v2` = `job_e3f18a3b90134947a345c345a4566f51`, `final-analysis-v1` = `job_995c7d441171460991fb4d4032684d80`): `code/analyze_results.py`, `code/final_analysis.py` → `outputs/analysis_summary.json`, `outputs/results_table.csv`, `outputs/final_summary.json`, `outputs/final_table.csv`

Key per-job evidence (all under `outputs/execution_jobs/<job_id>/`):
- seg_bdd opt: `job_bb1984c52dfe4a6588bb3cb9256169c4` (stdout.log, xtbopt.xyz, xtbopt.log)
- seg_cn opt: `job_25b378c86ebd4277ac347bb0d3dfc9b5`
- junc_bdd opt: `job_4d2ed0751de54422aa710a910524afd3`
- junc_cn opt: `job_7f359361597a41588a38792550f827b9`
- unit_bdtf/bdd/3tcn opt: `job_58c2e37b092d4647ac475e3fa642921e`, `job_cddf5c56d5054d15a7208d92ef566616`, `job_ea7f2aa1cbab4130a2cdd415e2612438`
- seg_bdd SP: `job_3025e08c598042bdadbc59520d431300`; seg_cn SP: `job_d5965c65565c486980c372e42a204069`
- junc_bdd SP: `job_f2f9d70cb8d94d7d947bbb1b4a9950bc`; junc_cn SP: `job_ca12c51c6e7c4656a21fd112bca423ca`
- unit SPs: `job_aa35c90d97394a87a0d0b2944b7d745e`, `job_f6a47abb562b460da4dd15dacd3ac065`, `job_ca2a57a09d5b4c738e73134def85e43c`
- cations: seg_bdd `job_b3f1ebeea0e243108b66c51ba07ab13a`, seg_cn `job_32a5d938a5d74a00b22a8515ade8fd64`, unit_bdd `job_b62a29b08e5a4d8db12f2bd782e263b0`, unit_3tcn `job_dd0ae49116514f609498cc79d50b5464`
- anions: seg_bdd `job_f0fb6aa4331a49dea77fc439ebf83c2a`, seg_cn `job_6d97829e66494b419ca4ee9f873616e9`, unit_bdd `job_796183f26fe945aab713c07cb1c41026`, unit_3tcn `job_da96e0348f3b4244b495131d840b9953`

Failed attempts (all diagnosed and fixed, kept for provenance): `job_9d897f702de846f4a6a713a0e36e3d9d` (dummy-atom symbol not supported), `job_a54481468c5e49a08187f754e8e9032d` (BDT valence error), `job_f198559ee9794ff49ca05a109edd77ce` (same), `job_352c321c5d0a4fd2b61e7b1dff1f1ea9` (ring-bond dihedral error), `job_580fabee09ef47b09180b70bbedb71d1` (Conformer API), `job_5170e92190a24f4098058f69fbf635c5` (undeclared output), `job_cc972a3c67d3428aa637bcb811da91e1` (unreachable workspace path in isolated job dir).

## 6. Resource use

Total compute: ~8 core-minutes of xTB (7 optimizations ≈ 2–134 s wall each with 2–8 cores; 15 single points ≈ 1–3 s each), ~1 min of RDKit model building/analysis. Peak memory per job ≤ 120 MB. Well within the 48-core / 200 GB budget.
