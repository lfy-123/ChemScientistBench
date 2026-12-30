# How iodoperfluoroarene catalysts A–E promote the initial activation of the isoquinoline Mukaiyama–Mannich reaction

Conditions modelled: THF, 193.15 K. Energies are in kcal/mol. Free energies are at the 1 mol/L standard state unless stated otherwise.

## 1. Direct answer

The catalysts act at the initial-activation step. Isoquinoline Q and chloroformate T first form a covalent 1-chloro-N-acyl-1,2-dihydroisoquinoline adduct, `QT_covalent_1Cl`:

| Q + T → | ΔE | ΔH | ΔG (1 atm) | ΔG (1 M) |
|---|---|---|---|---|
| QT_covalent_1Cl | −15.81 | −13.82 | −4.89 | −5.95 |
| QT⁺ + Cl⁻ (free ions) | +0.88 | +3.00 | +6.53 | +6.53 |

The catalyst pulls chloride out of this adduct with C–I···Cl⁻ halogen bonds. That releases the N-acylisoquinolinium electrophile QT⁺, which the silyl ketene acetal K attacks.

- **Without catalyst**, ionisation `QT_covalent_1Cl → QT⁺ + Cl⁻` costs ΔG = +12.49 (1 M; +11.42 at 1 atm). The ωB97X‑D4 value is +11.27.
- **With catalyst**, the reaction becomes `QT_covalent_1Cl + cat → QT⁺ + cat·Cl⁻`. The ionisation free energy drops by exactly the catalyst's chloride affinity.

| Catalyst | Cl⁻ binding mode | ΔG_bind (1 M) r2SCAN‑3c | ΔG_bind (1 M) ωB97X‑D4 | ΔG_ion (cat‑assisted) | Ternary ion pair ΔG (1 M) | V_S,max | Yield ratio cat/none, 5 h |
|---|---|---|---|---|---|---|---|
| A (syn) | bidentate | **−10.92** | −8.17 | +1.57 | −7.99 | 33.0 | 2.61 |
| D | bidentate (syn rotamer) | −9.76 (ensemble −9.22) | −7.73 | +2.73 | −7.02 | 32.8 | 1.85 |
| C | bidentate (syn); anti is monodentate | −9.22 (ensemble −9.12) | −7.03 | +3.26 | −5.59 | 29.8 | 1.58 |
| B (anti) | monodentate only | −5.86 | −3.25 | +6.62 | −4.54 | 32.0 | 1.30 |
| E | monodentate only | −5.84 | −3.20 | +6.64 | −3.65 | 31.9 | 1.42 |
| none | — | — | — | +12.49 (Cl⁻ free) | — | — | 1.00 |

Raw 1 atm values are 1.061 kcal/mol less negative for every binding reaction (Δn = −1). See `report/results.json`, quantities `q_dG_bind_1atm_*`.

**1. A vs B (the principal contrast).**
- The prepared syn isomer A wraps chloride in a bidentate chelate: I···Cl 3.096 and 3.095 Å, C–I···Cl 172.8° and 172.7°.
- Anti B can only bind chloride monodentately (I···Cl 2.978 Å; the second iodine is 9.45 Å away).
- Chloride affinity: A −10.92 vs B −5.86 (1 M), i.e. ΔΔG = −5.05. At 1 atm: −9.86 vs −4.80. ωB97X‑D4 gives ΔΔG = −4.92.
- Distortion/interaction energies: A pays 2.24 distortion but gains −17.35 interaction. B pays 0.75 and gains −10.52.
- Catalysed ionisation costs +1.57 with A and +6.62 with B.
- In the explicit ternary ion-pair models:
  - A keeps QT⁺ separated (closest Cl···C 3.61 Å) and forms with −7.99.
  - B leaves Cl in near-covalent contact with C1 (2.90 Å) and forms with −4.54.
- The σ-holes are almost equal (33.0 vs 32.0), so the A/B difference comes from topology, not σ-hole strength.
- A and B cannot interconvert at 193 K. The syn→anti ring-rotation TS has one imaginary mode (−37.5 cm⁻¹), and quasi-IRC links it to A_syn and B_anti. Its ΔG‡ is 36.5 (t½ ≈ 10²⁵ h). Each prepared atropisomer was therefore modelled as itself, not as an ensemble; A and B differ by only −0.17 in G.

**2. C vs D.**
- Both catalysts chelate chloride (I···Cl 3.13–3.15 Å).
- D is the stronger activator by a small but consistent margin:
  - ensemble ΔG_bind: −9.22 vs −9.12 (r2SCAN‑3c); −7.73 vs −7.03 (ωB97X‑D4)
  - ionisation: +2.73 vs +3.26
  - ternary ion pair: −7.02 vs −5.59
- Molecular differences that account for this:
  - **(i) Stronger σ-holes on D**: V_S,max 32.8 vs 29.8. D is fully perfluorinated with an alkyne linker, while C's central ring is C₆H₄.
  - **(ii) Slightly better chelate energetics**: distortion 1.69 vs 2.04, interaction −15.55 vs −15.20.
  - **(iii) Conformational availability**:
    - D rotates freely about the alkyne (xTB barrier 0.02), so every D molecule can reach the chelating geometry.
    - C syn↔anti rotation has ΔG‡ = 16.9 (TS −116.8 cm⁻¹, quasi-IRC endpoints C_syn and C_anti; t½ ≈ 6×10² h at 193 K).
    - So about 24% of C (Boltzmann, 193.15 K) is trapped as the anti form, which binds chloride monodentately (−4.79).
- The C–D energy gap (0.1–1.4 depending on descriptor and level) is much smaller than A–B (≈5). This matches the smaller observed D–C yield gap (9–21 points after 3 h, against 25–43 points for A–B).
- The 1 h inversion (C 16% > D 13%) is not explained by these data.

**3. C vs E.**
- E's perpendicular biaryl (C(I)–C–C–C(I) 97°) cannot bring both iodines to one site:
  - the xTB planarisation barriers are 40.7 and 51.9;
  - a forced chelate relaxes to a non-halogen-bonded contact (I···Cl 5.25/4.38 Å), 5.3 above the monodentate complex.
- E is therefore a monodentate donor with the same chloride affinity as B (−5.84 vs −5.86).
- Initial activation predicts C > E by 3.3 (r2SCAN‑3c) or 3.8 (ωB97X‑D4) in chloride affinity, and by 1.9 in ternary ion-pair formation.
- That matches the **sign** of the observed C ≥ E at 1, 3, 4, 5, 6 and 12 h. It does not match the **size**: the observed gap is only 1–5 points, while the computed gap corresponds to a ~10⁴ ratio in binding constants.
- At 8 h E passes C (59 vs 57%). No computed initial-activation property can produce this crossing, so it is retained as **unresolved**.
- The computed evidence covers only the initial chloride-activation thermodynamics. Processes that could cause the crossing were not computed: catalyst turnover and chloride transfer to silicon (TMSCl formation), product or salt inhibition, catalyst stability, the uncatalysed background, and replicate error (not reported in the data).

**4. Enhancement relative to the uncatalysed reaction.**
- Relative to uncatalysed ionisation (+12.49), the catalysts lower ΔG_ion by:

  | Catalyst | ΔΔG_ion, r2SCAN‑3c | ΔΔG_ion, ωB97X‑D4 |
  |---|---|---|
  | A | −10.92 | −8.17 |
  | D (syn) | −9.76 | −7.73 |
  | C (syn) | −9.22 | −7.03 |
  | B | −5.86 | −3.25 |
  | E | −5.84 | −3.20 |

- The order A > D > C > B ≈ E ranks the observed enhancement over the "none" run. Observed yield ratios at 5 h are A 2.61, D 1.85, C 1.58, E 1.42, B 1.30.
- Spearman ρ between computed binding strength and yield is 0.90 at 3, 4, 5, 6 and 12 h, 0.67 at 1 h and 0.70 at 8 h (n = 5). The only mis-ranked pair is the near-degenerate B/E.
- σ-hole strength alone ranks poorly (ρ = 0.60 at 3–6 h).
- Isoquinoline binding (C–I···N) is too weak to compete with chloride: ΔG(1 M) runs from −1.68 (A) to +0.26 (E).
- These ΔΔG values are thermodynamic driving forces for ion-pair formation, not rate constants. At 0.5 mol% loading, with a large uncatalysed background, they show up as only 1.3–2.8-fold yield gains.

## 2. Systems (composition, charge, spin, atom correspondence)

All species are closed-shell singlets (multiplicity 1). Geometries are in `outputs/dft_geoms/*.xyz`. Atom maps are listed per system in `results.json` (`systems[].input_atom_map`). Complexes keep the free catalyst's atom order, with Cl⁻ (or Q, or QT⁺) appended.

- **Catalysts (charge 0)**:
  - A_syn (C18F12I2): both I on the same face of the central C₆F₄ ring (I offsets of the same sign).
  - B_anti (C18F12I2): I offsets of opposite sign.
  - C_syn / C_anti (C18H4F8I2).
  - D_syn / D_anti (C14F8I2).
  - E_anti (C12F8I2): the global minimum.
- **Chloride complexes (charge −1)**: `*_Cl_bi` (bidentate) and `*_Cl_mono` (monodentate), plus the failed chelate E_syn_Cl_bi.
- **Substrates**:
  - Cl⁻ (−1)
  - Q (C9H7N)
  - T (C3H2Cl4O2)
  - QT⁺ (C12H9Cl3NO2, +1)
  - QT_covalent_1Cl (C12H9Cl4NO2, 0)
  - QT_Cl_pair: an ion-pair start that relaxed to covalent C1–Cl 2.06 Å.
- **Q complexes**: `*_Q` (charge 0).
- **Ternary ion pairs**: tern_A … tern_E, each [cat·Cl]⁻···QT⁺ (overall 0).
- **Transition states**: TS_A_syn_rot and TS_C_syn_rot (0).

## 3. Methods and action sequence

1. **Model building** (`code/build_models.py`, RDKit ETKDG + GFN2‑xTB; `code/build_Q_complexes.py`; `code/build_ternary.py`; `code/build_E_syn.py`; `code/build_tern_D.py`): starting structures, syn/anti assignments, Cl⁻, Q and ternary placements.
2. **DFT optimisation and frequencies** (ORCA 6.1.1, `code/orca_opt/*.inp`):
   - level: `! r2SCAN-3c CPCM(THF) TightSCF TightOpt Opt Freq`, `%freq Temp 193.15`
   - 8 cores, maxcore 3000 MB
   - thermochemistry: Grimme qRRHO (ω₀ = 100 cm⁻¹)
   - ORCA's G uses a 1 atm ideal-gas standard state per species.
3. **Fragment single points** for distortion/interaction (`code/orca_sp/*_catfrag.inp`).
4. **Rotation transition states** (OptTS with an exact Hessian):
   - TS mode analysis: `code/ts_mode_check.py`.
   - Quasi-IRC: ±0.6 Å displacement along the imaginary mode (`code/displace_mode.py`), then free optimisation (`code/orca_opt/qrc_*.inp`).
5. **σ-hole ESP** (`code/sigma_hole_esp.py`): PySCF PBE0/def2‑TZVP, V_S,max on the 0.001 e/bohr³ surface.
6. **Torsion scans**: xtb 6.7.1 GFN2/ALPB(THF) relaxed scans (`code/xtb_scan/`, parsed by `code/parse_xtb_scans.py`).
7. **High-level single points** (`code/orca_hl/*_hl.inp`): ωB97X‑D4/def2‑TZVPPD RIJCOSX CPCM(THF) DEFGRID3, on the r2SCAN‑3c geometries; G_hl = E_hl + (G − E)_r2SCAN‑3c.
8. **Analysis** (`code/final_analysis_v2.py`, manifest `code/manifest_v2.json`, native outputs bundled in `outputs/analysis_bundle_v2.txt`):
   - reaction energies, ensembles, distortion, ternaries, QRC fingerprints and high-level single points → `outputs/final_v2.json`;
   - `code/descriptor_stats.py` → `outputs/descriptor_stats.json` (rank tests and enhancements);
   - `code/build_results.py` → `report/results.json`.

**Conventions**
- **E, H and G**:
  - E is the electronic energy including CPCM.
  - H and G are at 193.15 K.
  - Cl⁻ thermal terms are analytic: H = E + 5/2 RT; S from the Sackur–Tetrode equation (34.43 cal/mol/K), giving G − E = −5.69 kcal/mol at 1 atm.
- **Standard state**: 1 atm → 1 M adds +RT ln(1/c_gas) per solute, with c_gas = P/RT = 0.06309 M, i.e. +1.0606 kcal/mol at 193.15 K.
  - Example, A: ΔG(1 M) = ΔG(1 atm) + Δn·1.0606 = −9.856 + (−1)(1.0606) = −10.917.
  - Reactions with Δn = 0 (catalyst-assisted ionisation) are independent of the convention.
- **Residual imaginary modes** below 10 cm⁻¹ in minima are restored as real |ν| in the qRRHO sum; ORCA omits them. Affected species: B_anti (2.3), C_syn_Cl_bi (3.1), E_anti_Q (8.9) and tern_E (6.5 cm⁻¹). Raw ORCA G is retained in `final_v2.json` (`G_ORCA_Eh`).
- **Sensitivity check**: raising all modes below 100 cm⁻¹ to 100 cm⁻¹ (`dG100_1M`) changes binding free energies by less than 0.5 kcal/mol.
- **Conformers**: binding values use matched conformer pairs (A_syn/A_syn_Cl_bi, B_anti/B_anti_Cl_mono, C_syn/C_syn_Cl_bi, …). C and D are additionally given as syn+anti Boltzmann ensembles (C_syn 0.76 / C_anti 0.24; D_syn 0.25 / D_anti 0.75). A and B were not ensemble-averaged.

**Stoichiometric expressions** (G in Eh, 1 Eh = 627.5095 kcal/mol)
- Chloride binding: ΔG_bind = G(cat·Cl⁻) − G(cat) − G(Cl⁻). For A:
  - G(A_syn_Cl_bi) = −2939.57910891
  - G(A_syn) = −2479.21164619
  - G(Cl⁻) = −460.35176 (1 atm; E = −460.342687 plus the analytic thermal term)
  - result: −9.86 kcal/mol at 1 atm, −10.92 at 1 M.
- Catalysed ionisation: ΔG_ion(cat) = G(QT⁺) + G(cat·Cl⁻) − G(QT_cov) − G(cat) = ΔG_ion(uncat) + ΔG_bind(cat). For A: +12.49 − 10.92 = +1.57.
- Ternary ion pair: ΔG_tern = G(tern) − G(QT_cov) − G(cat).
- Rotation barrier: ΔG‡ = G(TS) − G(syn minimum).
- Ensemble: G_ens = −RT ln Σ exp(−G_i/RT).

## 4. Validity evidence

- **Minima**: all optimisations converged (TightOpt) and terminated normally.
  - Imaginary modes are zero except the noise-level soft modes listed above. Re-optimising after displacement left modes of the same size (B_anti −2.18, C_syn_Cl_bi −4.73, E_anti_Q −7.33 cm⁻¹), with energy changes below 0.01 kcal/mol, so these are flat-surface numerical noise.
  - C_anti_Cl_mono (−42.8 cm⁻¹) was replaced by C_anti_Cl_mono_r2, which has no imaginary modes.
  - B_anti_Q was replaced by its re-optimised structure (no imaginary modes).
- **TS_A_syn_rot**: one imaginary mode (−37.5 cm⁻¹, 43% of the mode norm on the rotating ring). Quasi-IRC endpoints:

  | Displacement | Endpoint | Fingerprint RMS | ΔE vs reference |
  |---|---|---|---|
  | +0.6 Å | A_syn | 0.047 Å | −0.07 kcal/mol |
  | −0.6 Å | B_anti | 0.042 Å | +0.01 kcal/mol |

- **TS_C_syn_rot**: one imaginary mode (−116.8 cm⁻¹; mixed mode, so connectivity was tested explicitly). Quasi-IRC endpoints:

  | Displacement | Endpoint | Fingerprint RMS | ΔE vs reference |
  |---|---|---|---|
  | + | C_anti | 0.0007 Å | +0.02 kcal/mol |
  | − | C_syn | 0.053 Å | +0.06 kcal/mol |

  A conventional IRC was too slow and was cancelled. Its partial log is retained.
- **Halogen bonds**: every XB contact has I···Cl 2.98–3.15 Å (vdW sum 3.73 Å) and C–I···Cl 166.9–179.5°.
- **Ternaries**: tern_A–D have no imaginary modes; tern_E has one −6.5 cm⁻¹ mode.
  - The first D ternary (monodentate start) stalled after 143 cycles and was cancelled.
  - A chelated D ternary was built by superposition onto the C ternary. It converged and is 3.2 kcal/mol lower in E.
- **Functional check**: ωB97X‑D4 makes every chloride affinity 2.0–2.8 kcal/mol less negative, but keeps the order A > D > C > B ≈ E and the A–B, D–C and C–E differences (−4.9, −0.7, −3.8).

## 5. Limitations and unresolved findings

- No transition states were computed for chloride transfer or for K addition, and no microkinetic model was built. All catalyst comparisons are thermodynamic driving forces for the initial activation.
- Continuum solvation only (CPCM). No explicit THF, and no counter-ion aggregation beyond the 1:1:1 ternary models.
- Unresolved observations:
  - **C/E crossing at 8 h**: not explained by any computed quantity; it lies beyond the evidence (see answer 3).
  - **1 h C > D inversion**: not explained.
- Execution deviations are recorded in `research/process_deviation.md`:
  - after a context reset, four shell Python calls were used for bookkeeping and inspection; no reported number comes from them;
  - an early ASE torsion scan was invalid (constraint-mask bug) and was replaced by native xtb scans.

## 6. Key output paths

- Results and analysis: `report/results.json`, `outputs/final_v2.json`, `outputs/descriptor_stats.json`.
- Geometries: `outputs/dft_geoms/`, `outputs/qrc/`.
- Supporting data: `outputs/sigma_hole_esp.json`, `outputs/xtb_scan_summary.json`, `outputs/ts_mode_check.json`.
- Native ORCA inputs and logs: `outputs/execution_jobs/<job_id>/` (job ledgers in `research/jobs_stage2.txt`, `research/jobs_frag.txt`, `research/jobs_hl.txt`).
- Hash index: `research/artifact_index.tsv`.
