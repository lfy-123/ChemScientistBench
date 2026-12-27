# BF3-catalyzed condensation of N-phenylbenzamidine with benzil: mechanism, selectivity, and the role of the Lewis acid

## 1. Direct answer

**How does the reaction proceed?** N-phenylbenzamidine ("amidine") and benzil condense through a connected three-step ionic mechanism (all structures characterized at B3LYP-D3(BJ)/def2-SVP with SMD(toluene); energies refined at def2-TZVP):

1. **C–N bond formation (TS1 region).** The imine nitrogen (N_i) of the amidine attacks a benzil carbonyl with concerted N–H proton transfer to the carbonyl oxygen. Eight genuine first-order transition states (exactly one imaginary frequency each, counted directly from the frequency list) were located; the relevant C–N-forming saddle lies at **+43.4 kcal/mol (N_i attack, ts1_ni)** on the common reference. A connectivity audit showed the additional "ts1_na" saddle (+41.4) is a proton-isomer variant of the same N_i-attack channel, not an N_a-attack TS; the true N_a-attack saddle was not located, so the regiochemistry is established by the downstream adduct energies (below).
2. **Ring closure (TS2 region).** The amino-alcohol adduct closes intramolecularly to a **cyclic 1,2-diol** (i2, cis/trans; BF3 can bind either hydroxyl: i2_bf3a +14.3, i2_bf3b +13.7 kcal/mol). The ring closure is a **concerted C2–N13 bond formation + N13→O1 proton transfer**: the DFT saddle **ts2_cis** (imag −1513.4 cm⁻¹, the proton-transfer mode; forming C2–N13 = 1.601 Å, N13–H 1.205 Å / O1···H 1.381 Å) lies **+38.9 kcal/mol above the adduct i1ni_Z (+48.8 on the common reference)**. Without BF3 this is a second wall comparable to TS1.
3. **BF3-assisted semipinacol dehydration (TS3 region).** BF3 binds the departing hydroxyl (B–O = 1.547 Å at ts3_p1_cis), the C–O bond breaks (1.769 Å) with concerted **1,2-phenyl migration** (migrating C···C = 2.545 Å), forging the imidazolone C=N bond and releasing water·BF3. This step forges the tetraphenyl imidazolone P1.

**What controls accessibility of the competing routes?** The two inequivalent amidine nitrogens are almost equally accessible at the C–N-forming saddle (Δ = 2.1 kcal/mol between ts1_ni and the proton-isomer variant ts1_na), but the **N_i-first adduct is 15.5 kcal/mol more stable** than the N_a-first adduct (i1ni_Z +9.84 vs i1na_Z +25.33 kcal/mol), funneling everything through the N_i-first channel. Along the ring-forming pathway the **cis** diols/saddles are below their trans counterparts (diols by 0.7–1.1 kcal/mol; semipinacol saddle by 4.9 kcal/mol).

**What controls the P1 connectivity?** The selectivity is decided at the semipinacol step, not at the first attack. Both BF3-bound cis diols are accessible, but only i2_bf3a_cis places the migrating phenyl near-antiperiplanar to the leaving C–O bond (149.5° vs 113.4° in i2_bf3b_cis). Consequently the **P1 semipinacol is barrierless** (ts3_p1_cis at −0.44 kcal/mol relative to i2_bf3a_cis), while the **P2 route retains a 14–24 kcal/mol barrier** (GFN2-xTB scan maximum 14.4; DFT vertical single-point estimate 24.3). P1 is also thermodynamically preferred: −1.79 kcal/mol (B3LYP-D3BJ) / −2.58 kcal/mol (WB97X-D4) relative to P2.

**What does BF3 do?** Not entry-step carbonyl activation: benzil·BF3 is **unbound at 1 M** (+2.9 kcal/mol) and the BF3-on-carbonyl entry channel (ts1_ni_bf3, +58.7 kcal/mol) is not competitive. **Amidine·BF3 is the resting state** (−18.4 kcal/mol), and BF3's indispensable roles are downstream:

- **Ring closure (step 2):** BF3 coordination to the adduct's remaining carbonyl (i1ni_bf3_adduct, a true minimum at +11.16; the coordination is slightly endergonic, +1.33 kcal/mol at 1 M, ~15% bound at 388 K if equilibrated) flattens the ring-closure coordinate to a scan bracket of **≤ 6.9 kcal/mol** above the bound adduct (maximum +6.33 kcal/mol at d(C2–N13) = 1.50 Å, no interior maximum), versus **+38.9 kcal/mol uncatalyzed** — a **~29 kcal/mol lowering at matched geometry** (effective barrier ~8–9 kcal/mol above separated i1ni_Z + BF3). Without BF3, ring closure is a wall comparable to TS1.
- **Semipinacol (step 3):** BF3 converts the diol OH into a leaving group, making the P1 dehydration barrierless.

Without BF3 neither step has a low-energy pathway → the observed **0% yield**. DMAP sequesters BF3 (dmap_bf3 −20.8 kcal/mol at 1 M, stronger than the amidine) → **30% yield**; BHT does not bind BF3 → **62%** (blank-like); 4 Å sieves remove the weakly bound water coproduct (h2o_bf3 −0.75 kcal/mol) → **70%**.

**Profile extremes (common reference = separated amidine_Z + benzil + BF3, 1 M, 298.15 K):** the highest verified point on the uncatalyzed (BF3-spectator) channel is the ring-closure/proton-transfer saddle **ts2_cis at +48.8 kcal/mol**; the C–N-forming saddle ts1_ni lies at +43.4 (upper bound; xTB ~32–37). On the BF3-catalyzed channel the ring closure drops to ≤ 6.9 and the semipinacol is barrierless, so the productive channel is gated by the TS1 region. Stabilized product endpoint = **P1 + H2O·BF3 at −11.39 kcal/mol**.

---

## 2. Action sequence: software, methods, temperature, parameters

| Stage | Software | Model / parameters | Output |
|---|---|---|---|
| Structure generation & screening | xtb (GFN2-xTB), ALPB toluene | Restrained 1D/2D scans of C–N and C–O coordinates; conformer/dihedral analysis | xtb_ranking2.json, xtbscan.log files |
| Minima (27 species incl. i1ni_bf3_adduct) | ORCA 6.1.1 | B3LYP-D3(BJ)/def2-SVP, SMD(toluene) via `%cpcm smd true SMDsolvent "toluene" end`, RIJCOSX, def2/J, DefGrid2, Opt+Freq | dft_summary.json |
| Transition states | ORCA 6.1.1 | OptTS+Freq, InHess XTB2, maxiter 200–250, from scan frames/scan maxima (`%geom scan B i j = start, end, steps end end` syntax; indices are 0-BASED) | 8 converged saddles + documented failures |
| Ring-closure scans | ORCA 6.1.1 | Corrected constrained scans of C2–N13: r6 (2.85→1.50 Å, 15 pts), r7 (1.50→1.42 Å, 5 pts) from i1ni_Z; BF3-assisted v2 (2.85→1.50 Å, 15 pts) from the BF3-coordinated adduct | r6/r7/v2 .allxyz profiles |
| Energy refinement | ORCA 6.1.1 | B3LYP-D3(BJ)/def2-TZVP//def2-SVP single points (35 decks); WB97X-D4/def2-TZVP validation (7 decks; keyword must be `WB97X-D4` — `WB97XD` fails with INPUT ERROR in ORCA 6.1) | 42 SP jobs |
| Profile assembly | Python (code/analyze_dft.py + code/extend_profile.py) | G = E_SP(TZVP) + G_corr(SVP freq, 298.15 K, 1 atm) + 1.89 kcal/mol per molecule (1 atm→1 M); common reference = amidine_Z + benzil + BF3 | dft_profile.json (v6) |
| Temperature | — | Thermochemistry at 298.15 K, 1 atm, corrected to 1 M standard state (RT ln 24.46 = 1.89 kcal/mol per molecule; C1M_EH = 1.89/627.509474 Eh) | — |

Resources: managed native jobs (ORCA/xtb) and managed analysis jobs only; 8 cores / 1800 MB per ORCA job typically; full job→id map in `research/dft_job_map.json`.

---

## 3. Intermediate results (key numbers, kcal/mol, 1 M, common reference)

| Species / region | ΔG | Note |
|---|---|---|
| amidine_bf3 + benzil | **−18.36** | catalyst resting state |
| benzil_bf3 + amidine | +2.9 | benzil·BF3 unbound at 1 M |
| BF3·OEt2 → Et2O + BF3 | +2.66 | BF3 source essentially dissociated |
| dmap_bf3 | **−20.75** | DMAP sequesters BF3 (→ 30% yield) |
| h2o_bf3 | −0.75 | weak; sieves help (→ 70% yield) |
| ts1_na + BF3 | +41.38 | proton-isomer variant of the N_i-attack channel (audited) |
| ts1_ni + BF3 | **+43.44** | C–N formation, N_i attack (RDS region of the catalyzed channel) |
| ts1_ni_bf3 | +58.68 | BF3-on-carbonyl entry channel, not competitive |
| i1ni_Z + BF3 | +9.84 | N_i-first adduct |
| i1na_Z + BF3 | +25.33 | N_a-first adduct (**+15.49** above i1ni) |
| **ts2_cis + BF3** | **+48.77** | ring closure + N→O proton transfer; **+38.93 above i1ni_Z** (uncatalyzed) |
| i1ni_bf3_adduct | +11.16 | BF3 on the remaining carbonyl (B–O 1.577 Å); binding +1.33 at 1 M |
| BF3-assisted ring closure | ≤ +6.9 above the bound adduct | scan bracket; ~29 kcal/mol lowering at matched geometry |
| i2_bf3a_cis / i2_bf3a_trans | +14.26 / +15.37 | diol, BF3 on O_a |
| i2_bf3b_cis / i2_bf3b_trans | +13.69 / +14.38 | diol, BF3 on O_b |
| ts3_p1_cis | **+13.82** | barrierless from i2_bf3a_cis (−0.44) |
| ts3_p1_trans | +18.70 | +4.43 from i2_bf3a_cis |
| P2 semipinacol | barrier 14.4 (xTB) / 24.3 (DFT vertical) | from i2_bf3b_cis |
| **P1 + H2O·BF3** | **−11.39** | product endpoint |
| P2 + H2O·BF3 | −9.60 | P1 favored by 1.79 (B3LYP) / 2.58 (WB97X-D4) |

Saddle character (imaginary frequencies, cm⁻¹): ts1_ni −225.8; ts1_na −79.5; ts1_ni_bf3 −1461.5 (proton shuttle); ts2_cis −1513.4 (N13→O1 proton transfer); ts2_trans −54.4 (loose, N···C = 3.032 Å); ts3_p1_cis −225.9; ts3_p1_trans −52.6. Minima: all 0 imaginary except BHT (−24.9, flat torsion; spectator only).

**Ring-closure evidence in detail.** Corrected constrained scans (ORCA `%geom scan` indices are 0-based; earlier r3–r5 scans used 1-based indices and constrained the wrong atoms — their steep walls were phenyl-clash artifacts and were superseded): from i1ni_Z the C2–N13 scan rises monotonically 0 → +35.16 kcal/mol at d = 1.50 Å (r6, 15 points) and +41.87 at 1.42 Å (r7 extension), with the proton retained on N13. An OptTS from the r6 step-13 frame (d = 1.693 Å) with the proton placed midway converged to ts2_cis (single imaginary mode −1513.4 cm⁻¹). With BF3 on the carbonyl oxygen the same scan rises only to +6.33 kcal/mol at 1.50 Å; freeing that endpoint slides back to the open adduct, so the BF3-bound ring closure is facile and reversible, and the productive exit is proton transfer to i2_bf3a_cis.

**Stoichiometry and arithmetic for the reaction values.** Overall reaction: amidine_Z + benzil + BF3 → P1 + H2O·BF3 (1 M standard state, per-molecule correction +1.89 kcal/mol for the products side having one molecule fewer; C1M_EH = 1.89/627.509474 = 0.0030119 Eh):

```
ΔG = [G(p1_a) + G(h2o_bf3) + 2·C1M] − [G(amidine_Z) + G(benzil) + G(bf3) + 3·C1M]
   = [−1225.158362 + (−401.036037) + 2·0.0030119] − [−611.849590 + (−689.719891) + (−324.609774) + 3·0.0030119]
   = (−1626.194399 + 0.0060238) − (−1626.179255 + 0.0090357)
   = −1626.188375 − (−1626.170219)  Eh
   = −0.018156 Eh × 627.509474 = −11.39 kcal/mol
```

TS1 barrier (N_i): `G(ts1_ni) + G(bf3) + 2·C1M − ref` = (−1301.497242 − 324.609774 + 0.0060238) − (−1626.179255 + 0.0090357) = 0.069227 Eh × 627.509474 = **+43.44 kcal/mol**. ts2_cis barrier: `E_TZVP(−1301.860515) + G_corr(0.371766) = G(−1301.488749)`; `G(ts2_cis) − G(i1ni_Z)` = (−1301.488749) − (−1301.550795) = 0.062046 Eh × 627.509 = **+38.93 kcal/mol** (common reference +48.77). Binding examples: `G(amidine_bf3) − G(amidine_Z) − G(bf3) − C1M` = (−936.485604 + 936.459364 − 0.0030119) Eh = −0.029252 Eh × 627.509 = **−18.36 kcal/mol**; `G(dmap_bf3) − G(dmap) − G(bf3) − C1M` = (−706.713831 + 706.683768 − 0.0030119) Eh = −0.033075 Eh × 627.509 = −20.75 kcal/mol; `G(i1ni_bf3_adduct) − G(i1ni_Z) − G(bf3) − C1M` = +1.33 kcal/mol. P2 vertical barrier: `E(sp_ts3p2_xtbts) − E(sp_i2_bf3b_cis)` = (−1624.702758) − (−1624.741449) = +0.038691 Eh × 627.509 = **+24.28 kcal/mol**. WB97X-D4 product gap: `E(p1_a) − E(p2_a)` = (−1226.687990) − (−1226.683883) = −0.004107 Eh × 627.509 = **−2.58 kcal/mol**.

---

## 4. Evidence that the transition states are genuine

Because ORCA 6.1.1's stdout line "Total number of imaginary perturbations … 0" is unreliable (it prints 0 even for genuine saddles), every frequency analysis was re-checked by counting frequencies < −0.05 cm⁻¹ in the VIBRATIONAL FREQUENCIES block (see `research/notes_ts_stationarity.md`). Eight first-order saddles were confirmed. Two additional stationary points were rejected as TSs: ts1_ni_bf3's 1D variant (a dissociation saddle, N_i–C = 4.496 Å, B–O = 7.765 Å) and ts3_p2_trans (0 imaginary modes — a collapsed minimum with C–O already 2.851 Å). A scripted connectivity audit (`code/check_structures.py`, covalent-radius criterion over all 23 key structures; see `outputs/execution_jobs/job_7bcdcec4a1cc424aa01bfc307b1afda4/outputs/structure_audit.json`) additionally reclassified two former TS candidates: "ts1_na" is a proton-isomer variant of the N_i-attack channel (attacking N = non-phenyl N; the N_a–H proton transferred to the distal oxygen), and "ts1_na_bf3" was removed entirely (wrong amidine tautomer and intermolecular — an encounter complex, not a C–N-forming TS).

**Failed TS searches (reported honestly):** the P2 semipinacol saddle (ts3_p2_cis) could not be localized at DFT — its relaxed scans crashed four times in different ORCA modules (GUESS, LEANSCF, Startup ×2) around d(C–O) = 1.65–1.75 Å, so the P2 barrier is bracketed with the xTB scan (14.4 kcal/mol) and a DFT vertical single point (24.3 kcal/mol). The earlier ring-closure search failures (1D/2D scan-guess OptTS runs, runaway/sliding-back restarts) were traced to the scan-index error described above and superseded by the corrected r6/r7 scans and the converged ts2_cis OptTS; an additional independent OptTS from the corrected-scan wall (proton pre-shifted toward O1) converged to the same ring-closure region.

---

## 5. Artifact paths

- Final energy profile (v6, includes ts2_cis and i1ni_bf3_adduct): `outputs/execution_jobs/job_f929c8780210441b8c170e49e6ff2531/outputs/dft_profile.json`
- Parsed ORCA summary (26 minima + 7 saddles + diagnostics): `outputs/execution_jobs/job_906c25bb7bdd4bb6a0ad90c86f6de27e/outputs/dft_summary.json`
- Stationarity audit: `research/notes_ts_stationarity.md`; interpretation notes: `research/notes_profile_interpretation.md`; structure/connectivity audit: `outputs/execution_jobs/job_7bcdcec4a1cc424aa01bfc307b1afda4/outputs/structure_audit.json`; scan diagnosis: `outputs/execution_jobs/job_9e3a0447fca440508e00f4327f9d24bd/outputs/ring_scan_diagnosis.json`
- Job→id map (every native job): `research/dft_job_map.json`
- Analysis code: `code/build_inputs.py`, `code/gen_sp_spec.py`, `code/parse_orca.py`, `code/analyze_dft.py`, `code/extend_profile.py`, `code/analyze_scans3.py`, `code/analyze_xtb2.py`, `code/check_structures.py`, `code/analyze_ring_scans.py`
- Representative geometries: `outputs/execution_jobs/job_6232d0c72b904c839ad7899181c57fcb/optts_scan_ts1_ni.xyz` (ts1_ni), `outputs/execution_jobs/job_166fbe08088542a1bf3e177ab196b16c/optts_ts2_cis_r4.xyz` (ts2_cis), `outputs/execution_jobs/job_c4f6bfc054f44a0daeed0129f8051e0f/optfreq_i1ni_bf3_ringclose.xyz` (i1ni_bf3_adduct), `outputs/execution_jobs/job_ff08ca48b35b4a83b8d3f7fd75a87884/ts3_p1_cis_r2.xyz` (ts3_p1_cis), `outputs/execution_jobs/job_2199d11c8b3140bfb7499e0691a9ec91/optts_ts1_ni_bf3_2d.xyz` (ts1_ni_bf3), `research/structures_ts2_cis.xyz`
- Scans: `outputs/execution_jobs/job_92250836cf3644d58dc186af8b94aa4c/ts2cis_scan_r6.allxyz` (ring closure, corrected, uncatalyzed), `outputs/execution_jobs/job_b1bf71fdd6e34a7798ae9e21bb2d2800/ts2cis_scan_r7.allxyz` (extension), `outputs/execution_jobs/job_ff25382572ab45ecbcaaa8a319753c91/ts2bf3_scan_v1.allxyz` (BF3-assisted), `outputs/execution_jobs/job_ee43a683bc42440c83bf67bbb15ce35e/xtbscan.log` (P2 semipinacol, xTB), `outputs/execution_jobs/job_305b9e855173450695c360556bd45786/xtbscan.log` (ring bond, xTB)

All native calculation artifacts remain under `outputs/execution_jobs/<job_id>/`.

---

## 6. Assumptions and limitations

1. **Unlocalized P2 semipinacol saddle.** ts3_p2_cis was not converged at DFT despite systematic attempts (four crashes in different ORCA modules; all logged). The P2 barrier rests on the GFN2-xTB scan (14.4 kcal/mol) and a DFT vertical single point at the xTB saddle geometry (24.3 kcal/mol). The P1-vs-P2 conclusion survives because the barrier contrast (0 vs ≥14 kcal/mol) exceeds the combined method uncertainty.
2. **Scan-index error (corrected).** ORCA `%geom scan` atom indices are 0-based; the earlier ring-closure scans (r3–r5, BF3-scan v1) used 1-based indices and constrained the wrong atoms, producing artifact walls. All ring-closure conclusions rest on the corrected scans (r6, r7, BF3-scan v2) and the converged ts2_cis OptTS; the superseded scans remain in the job record.
3. **Transferring proton.** ts2_cis was located from a scan frame with the proton placed midway between N13 and O1; its imaginary mode (−1513 cm⁻¹) is the proton-transfer coordinate, and the harmonic treatment of a transferring proton makes its free-energy correction approximate. The BF3-assisted ring-closure barrier is a constrained-scan bracket (monotonic to d = 1.50 Å, no interior maximum), not an optimized saddle.
4. **Flat PES at TS1.** The C–N-forming saddles are early/late and loose; DFT values (+41/+43) are upper bounds, xTB gives ~32–37. On the uncatalyzed channel the ring-closure saddle (+48.8) is the highest verified point; for the catalyzed channel the rate-determining-step assignment (C–N formation vs the ≤ 6.9 kcal/mol ring-closure bracket) rests on that upper bound.
5. **Temperature/standard state.** Thermochemistry at 298.15 K, 1 atm → 1 M; the experiment runs at 388 K in toluene. No conformer ensembles at reaction temperature.
6. **Implicit solvation** (SMD toluene); no explicit solvent, ion pairing, or concentration effects.
7. **BHT** retains a flat −24.9 cm⁻¹ mode (approximate thermochemistry); it is a spectator and does not bind BF3.
8. **BF3 shuttling** (amidine → adduct carbonyl → diol OH) is represented by discrete minima, not a continuous transfer path; the adduct-coordination is slightly endergonic (+1.33 kcal/mol at 1 M), so the bound population is modest and the catalysis is best viewed as a lowering of the ring-closure wall along the BF3-bound coordinate.
9. **Single-reference methods** only (B3LYP-D3BJ, WB97X-D4, GFN2-xTB) on closed-shell organics; no multireference diagnostics.
10. The 1 M standard-state correction is applied uniformly; actual experimental concentrations differ (0.3 mmol in 2 mL ≈ 0.15 M each).
