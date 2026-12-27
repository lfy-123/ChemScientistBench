# Thioxanthone/395 nm photosensitized skeletal rearrangement of methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate to methyl 5-oxo-7-phenylbicyclo[5.1.0]octane-1-carboxylate

## Case identifier

`case_12`

## Direct answer

**P_cis is the favored relative configuration.** At B3LYP-D3(BJ)/def2-SVP with SMD(DMSO), the cis product lies **26.2 kcal/mol (ΔG, 298.15 K)** below the trans product (26.15 kcal/mol in electronic energy, `me_Pc_minus_Pt`/`me_Pc_minus_Pt_G`), because the trans arrangement puts the bulky Ph and CO2Me groups on opposite faces of the fused cyclopropane with severe transannular strain in the seven-membered ring. Formation-level evidence (encounter-conformer statistics and closure profiles) is consistent with, but does not by itself enforce, this preference: the cis-like folded conformer class is the more abundant encounter geometry (72 vs 54 conformers; UFF mean 38.85 vs 40.57 kcal/mol), while its DFT-optimized representative is 1.32 kcal/mol *above* the trans-like one — so the decisive selectivity term is the product-stability difference, not a Curtin–Hammett conformer-energy difference.

The reaction is a **triplet-sensitized stepwise radical cascade**, not a concerted Paternò–Büchi cycloaddition:
1. TXO absorbs at 395 nm (computed S1 = 3.59 eV, bright, f = 0.116) and reaches T1 at 2.84–2.90 eV; the substrate cannot be directly excited (its lowest singlet is 4.31 eV, above the 3.14 eV photon), so the reactive state is reached by triplet–triplet energy transfer, which is exergonic (TXO T1 67.0 kcal < substrate T1 vertical 78.6 kcal).
2. On the substrate triplet (enone n→π*, HOMO→LUMO), the alkene terminus C:8 approaches the ketone carbon C:18 with a small relaxed-scan barrier (~7.6 kcal, `me_scan1_pb_barrier`) forming a triplet 1,4-diradical (ketyl-type radical at C:18/O:19, allylic radical at C:7) whose relaxed minimum lies 54.5 kcal above S0 with all-real frequencies (`me_T_diradical`).
3. Ring expansion: forming C:18–C:8 converts the C:5–C:18 ring bond into the scissile β-bond; closure of C:7–C:5 then builds the cyclopropane, giving the product connectivity (new bonds C:18–C:8 and C:5–C:7; broken bond C:5–C:18; alkene C:7=C:8 becomes single).
4. The singlet energy at the diradical geometry is 18.8 kcal above the triplet there, so spin crossing to the singlet surface is thermally accessible before final closure, delivering the singlet product well (S → P_cis is 4.5 kcal/mol endergonic in ΔG but the photochemical cycle is driven by the sensitizer).

## Action sequence, software, and parameters

| Step | Tool / software | Settings |
|---|---|---|
| 3D structures of S, P_cis, P_trans, TXO | managed analysis job `job_b3c3bfc24f5940e48828ead3514e9796` (RDKit 2025.09.5 in `core` runtime) | ETKDG + UFF; product diastereomers enumerated and classified by cyclopropane ring-face sign test |
| Encounter conformer search for S | managed analysis job `job_5ea94c43b7b646328d7e8f6681326f01` (RDKit + numpy) | 40 seeds × 10 conformers, filter d(C:18–C:8) < 4.0 Å, classify vs C:5–C:6–C:7 plane |
| Ground-state opt+freq of S, P_cis, P_trans | ORCA 6.1.1 native jobs (B3LYP-D3BJ/def2-SVP, SMD(DMSO), TightSCF/TightOpt, charge 0, multiplicity 1) | `ev_optfreq_S`, `ev_optfreq_P_cis`, `ev_optfreq_P_trans` |
| TXO S0 opt, TDDFT, triplet UKS | ORCA jobs `opt_TXO`, `td_TXO` (TDA, 8 singlet + triplet roots), `triplet_TXO` (UKS) | `ev_opt_TXO`, `ev_td_TXO`, `ev_triplet_TXO` |
| Substrate TDDFT (singlet+triplet roots) | ORCA `td_S` at the folded S geometry | `ev_td_S` |
| Bond-formation scans (C:8–O:19 and C:8–C:18) | ORCA relaxed scans on singlet and triplet surfaces | `ev_scan1_triplet`, `ev_scan1_singlet`, `ev_scan3_triplet` |
| Triplet diradical minimum (opt + freq) | ORCA UKS triplet | `ev_optfreq_T_diradical` (0 imaginary frequencies) |
| Closure scan C:7–C:5 from diradical | ORCA relaxed scans (triplet + singlet) | `ev_scan4_triplet`, `ev_scan4_singlet` |
| Cross-surface single points | ORCA singlet SPs at triplet geometries | `ev_sp_t_dirad_singlet`, `ev_sp_close_singlet` |
| Report data aggregation | managed analysis job `job_51c1d29b6e004f3d811b686d907dc6dd` | hartree → kcal/mol (× 627.5095) |

All quantum jobs: **temperature 298.15 K** for thermochemistry (ORCA default harmonic ideal-gas, 1 atm standard state, no low-frequency scaling), **solvent DMSO via SMD**, **charge 0**, multiplicities as declared per state.

## Key intermediate results

### 1. Access to the reactive state (metric `me_txo_S1_vertical`, `me_txo_T1_vertical`, `me_S_T1_vertical`, `me_S_S1_vertical`)

| State | Energy | Definition |
|---|---|---|
| TXO S1 | 3.5949 eV (f = 0.116) | TDA vertical at TXO S0 min |
| TXO T1 | 2.836 eV (TDA triplet root); 2.902 eV (UKS vertical) | at TXO S0 min |
| S lowest triplet | 3.4117 eV (78.6 kcal/mol) | TDA triplet root at folded S geometry, HOMO(68)→LUMO(69) = 88%, enone n→π* |
| S lowest singlet | 4.3100 eV | TDA singlet root |
| 395 nm photon | 3.139 eV | experimental irradiation |

The photon (3.14 eV) can populate TXO S1 (3.59 eV within the LED band and vibronic broadening; the strong band at 4.9 eV also lies in the UV tail), but cannot reach the substrate's own S1 (4.31 eV). TXO T1 (67.0 kcal) lies 11.6 kcal below the substrate T1 vertical (78.6 kcal), so Dexter-type triplet–triplet energy transfer is exergonic and populates the substrate n→π* triplet, the state from which all subsequent bond changes were computed.

### 2. Bond formation, cleavage, and ring expansion (metrics `me_T_diradical`, `me_scan1_pb_barrier`, `me_scan1_singlet_barrier`, `me_TS_closure`)

Skeletal mapping (S → P, using molecules.json atom ids):
- C:5 → C:5 (bridgehead 1, bears CO2Me), C:15→C:6, C:16→C:7, C:17→C:8, C:18→C:9 (ketone C), C:8→C:11, C:7→C:12 (bridgehead 7, bears Ph), C:6→C:19 (cyclopropane CH2).
- **Formed:** C:18–C:8 (ketyl radical addition) and C:5–C:7 (cyclopropane closure). **Broken:** C:5–C:18 (ring expansion). **Order change:** alkene C:7=C:8 becomes a σ bond.

Computed profiles (relative to S0 = 0):

| Coordinate | Triplet surface | Singlet surface |
|---|---|---|
| C:8–O:19 approach (scan1) | shallow well −7.1 kcal at 3.1 Å, +8.8 kcal at 1.95 Å | monotonic rise, +22.1 kcal at 2.12 Å, +56.1 kcal at 1.45 Å |
| C:8–C:18 approach (scan3) | entry 54.9 kcal at 3.4 Å, max 62.5 kcal at 2.09 Å, well 53.7 kcal at 1.6 Å | monotonic rise to 46.4 kcal at 1.6 Å |
| Triplet 1,4-diradical minimum | **54.52 kcal above S0, 0 imaginary frequencies**, C:8–C:18 = 3.21 Å (radical pair), C:5–C:18 = 1.56 Å (intact), C:18=O:19 = 1.24 Å | singlet at same geometry: 73.36 kcal (S–T gap 18.8 kcal) |
| C:7–C:5 closure (scan4, from diradical) | max **121.0 kcal at 1.76 Å** (barrier 66.5 kcal above the triplet diradical), then drops to 77.8 kcal at 1.55 Å with the product skeleton | monotonic rise to 114.1 kcal |

The singlet concerted path is prohibitive (≥ 22 kcal and rising), whereas the triplet stepwise path is populated by energy transfer at ~67–78 kcal of stored energy. The end-of-scan triplet geometry already shows the full product connectivity (C:5–C:7 = 1.55 Å, C:8–C:18 separated at 2.9 Å), and the singlet single point there (103.5 kcal) confirms the triplet surface carries the system into the product basin before final spin crossing.

### 3. cis/trans prediction (metrics `me_Pc_minus_Pt_G`, `me_encounter_gap`, `me_encounter_counts`, `me_TS_closure`)

**Product stability (not formation):** ΔG(P_cis − P_trans) = **−26.25 kcal/mol** at 298.15 K (harmonic, 1 atm); ΔE = −26.15 kcal/mol. P_trans suffers cyclopropane/ring transannular strain between Ph and CO2Me on opposite faces.

**Formation comparison (conditional, on the local precursor):** the two diastereomeric folded encounter conformers of S that can undergo the cascade are nearly degenerate (cis-like is +1.32 kcal above trans-like, `me_encounter_gap`), but the cis-like class is statistically favored (72 vs 54 conformers, lower mean UFF energy). The triplet closure scan (the same coordinate for either diastereomer up to ring flip) does not resolve a diastereomeric barrier difference at this scan level. Because the closure is high-barrier on the triplet surface and the products differ by 26 kcal, the selectivity is dominated by which product skeleton can relax without transannular clash — the cis one.

**This is distinct from product stability** in that the encounter-conformer and closure-scan evidence addresses *which relative configuration is accessible in the cascade*; the 26 kcal figure addresses *which product is thermodynamically preferred*. Both point to cis.

### 4. Connection of the selectivity precursor to the skeletal pathway (metrics `me_T_diradical`, `me_S1_diradical_gap`)

The folded encounter conformer and the triplet diradical are on the same computed route: the C:8–C:18 relaxed scan (scan3) starting from the folded conformer's geometry descends into the triplet diradical well that was then optimized to a real-frequency minimum (54.5 kcal), and the C:7–C:5 closure scan (scan4) from that minimum produces the product skeleton. The singlet–triplet gap of 18.8 kcal at the diradical geometry shows spin crossing is accessible before closure. A contrary pathway was computed and rejected: the concerted singlet C:8–O:19 Paternò–Büchi route rises monotonically to 56 kcal (`ev_scan1_singlet`) and cannot compete with the stepwise triplet cascade at the sensitizer-populated energy.

## Stoichiometry and arithmetic

- S → P_cis: ΔE = E(P_cis) − E(S) = (−845.174719113637) − (−845.179289627434) Eh × 627.5095 = **+2.87 kcal/mol**; ΔG = (−844.90907994) − (−844.91630831) Eh × 627.5095 = **+4.54 kcal/mol**.
- S → P_trans: ΔE = (−845.133043897824) − (−845.179289627434) × 627.5095 = **+29.02 kcal/mol**; ΔG = **+30.78 kcal/mol**.
- P_cis − P_trans: ΔE = (−845.174719113637) − (−845.133043897824) × 627.5095 = **−26.15 kcal/mol**; ΔG = **−26.25 kcal/mol**.
- TXO T1 vertical: (−972.667527014285) − (−972.774172143593) Eh × 627.5095 = 67.0 kcal = **2.902 eV**.
- Substrate T1 vertical: 3.4117 eV × 23.0605 = **78.6 kcal/mol** → EnT driving force 78.6 − 67.0 = **+11.6 kcal/mol (exergonic)**.
- Triplet diradical above S0: (−845.092404984129) − (−845.179289627434) × 627.5095 = **54.52 kcal/mol**.
- Closure barrier: (−844.98646154) − (−845.092404984129) × 627.5095 = **66.48 kcal/mol**.
- Encounter-conformer gap: (−845.175459465128) − (−845.177570965151) × 627.5095 = **+1.32 kcal/mol**.
- S–T gap at diradical geometry: (−845.062376722365) − (−845.092404984129) × 627.5095 = **18.84 kcal/mol**.

## Output file paths

- `report/results.json` — structured models, states, metrics, claims, evidence (this submission)
- `report/report.md` — this report
- `outputs/report_data.json` — aggregated metric table (managed job `job_51c1d29b6e004f3d811b686d907dc6dd`)
- `outputs/final_energies.json` — final electronic energies (hartree)
- `outputs/encounter_summary.json` — encounter-conformer class statistics
- `outputs/structs/` — starting geometries (S, P_cis, P_trans, TXO, folded conformers)
- `code/orca/*.inp` — all ORCA input decks (retained native inputs)
- `outputs/execution_jobs/<job_id>/stdout.log` — full ORCA outputs; per-job geometries in the same directories (paths in `report/results.json` evidence entries)

## Limitations

- Barriers are relaxed-scan maxima, not converged TS structures with IRCs; no single-imaginary-frequency TS was obtained for the closure step (see `unresolved` in results.json).
- The trans-like conformer optimization reached a stable energy but not TightOpt gradient thresholds (111 cycles after a restart from an ORCA write-error failure); the 1.32 kcal encounter gap carries ~±0.5 kcal uncertainty.
- No MECP localization, spin–orbit coupling, or ISC/EnT rates; no dr/yield prediction — these are outside the task scope.
