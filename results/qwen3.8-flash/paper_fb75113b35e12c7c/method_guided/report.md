# Thiol addition to electron-deficient [3]dendralenes PI1/PI2 — computational reproduction report

**System.** PI1 = dimethyl (2Z,4E)-3-(5-oxocyclopent-1-en-1-yl)hexa-2,4-dienedioate (C13H14O5, cyclopentenone dendralene); PI2 = the cyclohexenone analogue (C14H16O5). Nucleophile: methanethiolate MeS− (CH3S−) / methanethiol MeSH (CH4S). Solvent chloroform (SMD), T = 298.15 K, 1 M standard state. All ΔG below in **kcal/mol** at 1 M unless stated; definitions per `computational_route.md`:
ΔG_anion = G(adduct−) − G(sub) − G(MeS−); ΔG_neutral = G(product) − G(sub) − G(MeSH); ΔG_second = G(bis) − G(mono) − G(MeSH); G_i = E_refined,solution,i + (G_geometry,i − E_geometry,i); 1 M shift = +RT ln(C°RT/p°) = +1.8933 per net molecule.

## Action sequence, software, methods

1. **Candidate construction** (managed RDKit job, key `build-3d-candidates-v7`, job_5fd38612…): 39 mapped species (substrates, MeS−, MeSH, α/β/β′/γ/δ/cycA/cycG anionic and neutral adducts for both substrates, 5 PI1 bis adducts), formula-checked against the substrate + CH3S(−/H) balances, 80 xyz seeds.
2. **Stage A** (ORCA 6.1.1 native, 80 jobs of 4 cores/6 GB; ledger `outputs/orcaA/submitted_batch1.tsv`): r2SCAN-3c Opt+Freq, `%cpcm SMD("Chloroform")`, anions (−1, singlet), neutrals (0, singlet). 79/80 runs gave converged opt + 0 imaginary frequencies; parsed by managed job_2e1c718f… → `stageA_table5.json` (bundle `outputs/stageA_bundle5.tar.gz`).
3. **Stage B** (78 ORCA SPs on the best Stage-A geometries): WB97X-D3/def2-TZVP SMD (`stageB_wb97.tsv`) and M062X/def2-TZVP SMD (`stageB_m06v2.tsv`). The first M06 attempt (39 jobs, `stageB_m06.tsv`) **failed**: ORCA 6.1 rejects the keyword `M06-2X`; regenerated decks use `M062X` (+ %pal 2). Parsed via job_327a3e2e… + bundle `outputs/stageB_bundle2.tar.gz`; refined assembly job_75e705a7… → `refined_thermo_v3.json` with G_x = E_x + (G_A − E_A).
4. **Constrained relaxed scans** (r2SCAN-3c SMD; ledgers `scan_batch1/2.tsv`): 10 batch-1 scans under %pal 4 stalled on the anion ion-pair surfaces (canceled); continuation decks from saved step geometries (`code/make_scan_restarts.py`) also failed under %pal 4 ("error termination in SCF gradient/Startup", rc=0) and **completed under %pal 2 / %maxcore 2600** (`outputs/scanR/decks_v3/`). 13 profiles parsed from *_trj.xyz (job_0e8bc21e… → `scan_profiles_run3.json`).
5. **Thermo assembly** (managed): `code/assemble_thermo.py` (Stage-A, job_92eebbe7…) and `code/assemble_refined.py` (3-functional + class summaries).

## Stoichiometry

- PI1 C13H14O5 + MeS− → C14H17O5S− (all anionic mono-adduct connectivities); + MeSH → C14H18O5S (neutral mono-adducts).
- PI2 C14H16O5 + MeS− → C15H19O5S−; + MeSH → C15H20O5S.
- PI1 mono + MeSH → bis C15H22O5S2. All DFT species match these formulas (ledger `stageA_ledger5.json`).

## Results

### 1. Preferred PI1 monoaddition site
Anion stage (r2 / wb / m06): **β′ −6.12/−3.43/−5.66** best; α −4.36/−3.40/−4.95; δ −2.76/−1.18/−2.83; γ +4.13/+6.32/+4.76; β +6.42/+13.23/+10.90 (kcal/mol, 1 M). Neutral endpoint order differs: γ −2.60 and δ −2.04 best (α −0.12, β′ +3.17) because proton transfer of the β′-enolate by MeSH is uphill (+9.29 r2; +4.98 wb; +7.82 m06) while the γ-anion protonates downhill (−6.73). So PI1's "unresolved" site resolves as β′-attack whose protonated resting state is the γ/δ simple adduct; the paper's ambiguity is consistent with the anion/endpoint decoupling.

### 2. PI1: simple addition vs cyclization
From the β′-addition enolate, the **5(O)-exo-trig γ closure (cycG) is the anionic global minimum**: −8.68 vs reactants, −2.55 vs the open β′ anion (robust: −5.35/−1.92 wb, −7.00/−1.34 m06). The **5(O)-endo-trig α closure (cycA) is inaccessible**: +11.16 vs reactants (+8.50 m06), forward-scan rise +39.5 kcal/mol electronic. But on the neutral (observable) side cyclization loses: protonation of cycG− is +11.66 uphill, neutral cycG +2.99 sits 5.6 kcal/mol above the best simple neutral (r2; +6.9 wb, +5.6 m06), and neutral cycA +17.24 (ring-opens barriered rise ~12 electronic, drop −38.0). **Outcome: PI1 stops at simple addition; cyclization is an anion-side basin only — accessible (exo) for the anion, not a stable neutral endpoint.**

### 3. Second MeSH addition to a PI1 monoadduct
Incremental ΔG (1 M; r2 / wb / m06): to C4 of the β′ monoadduct **Nb_C4 −3.68/−6.10/−5.77**; via cycA monoadduct **cycA_C4 −3.97/−4.43/−5.50**; Nb_C3 +1.02/−0.11/−1.58; dC4_b′ +1.41/+0.75/+0.29; Nb_C2 +3.35/+0.34/−0.09. The second addition is **thermodynamically competitive (exergonic) at the C4 connectivities in every functional** — bis(thioether) endpoints are accessible; the C2/dC4-b′ routes are borderline-to-non-competitive (sign of Nb_C2 not robust, flagged). Endpoint thermodynamics only: no rate/fraction claim is made.

### 4. PI2: simple vs cyclic product classes
Neutral ΔG (r2 / wb / m06): **cycG −5.30/−6.52/−6.72 = global minimum**; δ −1.74/−5.52/−4.03, α −1.72/−4.40/−3.72, β′ −0.71/−0.77/−1.34, γ +0.24/−2.04/−1.85, β +3.66, **cycA +5.28/1.59/1.79** (weakest cyclic). The cyclic-vs-open gap is negative in all three functionals (−3.57/−1.00/−2.69): **the exo-cyclic class wins for PI2**, and the competing endo connectivity is clearly less stable. Anion side: cycG− is isoenergetic with the open β′− (+0.70 vs open; wb +1.09, m06 +0.71), cycA− near thermoneutral vs reactants (−0.36 r2; +0.83 wb; −2.47 m06) and +0.78 to +5.54 vs the open anion (method-sensitive, flagged).

### 5. Accessibility and the PI1/PI2 difference
- Approach scans (electronic, SMD): β′ paths monotone with the deepest drops (PI2 β′ −121.3, PI2 α −116.2, PI1 β′ ends −7.9 after a 10.2 rise; PI1 α shows the largest reorganization rise 26.0 before dropping) — β′ is the smoothest, kinetically favored anionic site; δ (PI2 rise 9.4, PI1 monotone −97.5) also accessible.
- Closure scans: PI1 endo rise +39.5 / reverse open−drop −14.9 (barrier ~21.8); PI2 endo rise +30.1 but minimum stays on the **open** side (argmin at 4.02 Å) and the endpoint is +5.2 above the start; PI2 exo rise only +10.2. Combined with endpoints: ring size controls everything — the cyclopentane skeleton's five-membered enol-ether ring costs strain + conjugation (closed neutral above open in all methods; endo anion inaccessible), the cyclohexane skeleton's six-membered ring relieves it (closed neutral below every simple product; both cyclic anions reachable, exo deepest).

### 6. Robustness / sensitivity
- **Electronic treatment** (same geometries, SMD, 3 Hamiltonians): every class decision used above (β′ best anion site ×2 substrates; PI1 open > cyclic; PI2 cycG global neutral minimum; second addition competitive only via C4/cycA_C4) is preserved; absolute ΔG tiers shift 1–3.5 kcal/mol. Only two sign-sensitive items: PI1_bis_Nb_C2 (+3.35 → ≈0) and PI2 cycA− vs open (+5.54 → +0.78) — both flagged above.
- **Conformers**: 39/39 species have ≥1 valid minimum; median G spread 0.7 kcal/mol; largest 10.49 (PI2_ani_beta ion-pair rotamers), 5.84 (PI1_bis_Nb_C4), 4.05 (PI1_neu_b′); comparisons always use the best conformer, so rankings hold.
- **Stationarity**: 79/80 Stage-A opt+freq runs converged (0 imaginary); PI1_ani_delta_c0 and PI2_neu_deltaC2_c1 had one imaginary each (covered by sibling conformers); the last Stage-A run (PI2_neu_gamma c0, 30.3 kh wall) terminated normally but unconverged and is superseded by its valid c1 minimum.

## Key intermediate outputs (paths)

- Stage-A table/geoms/ledger: `outputs/execution_jobs/job_2e1c718fcc844e43bed1d30c4cac0ab9/outputs/stageA_{table,geoms,ledger}5.json`; bundle `outputs/stageA_bundle5.tar.gz`.
- Stage-A thermo: `outputs/execution_jobs/job_92eebbe705c543b48fdfaa3a0dec909c/outputs/thermo_stageA_v3.json`.
- Stage-B tables: `outputs/execution_jobs/job_327a3e2ee8c14163a8d8d0598baf3dc5/outputs/stageB_table_wb97.json`; bundle `outputs/stageB_bundle2.tar.gz` (78 SPs).
- Refined 3-functional thermo + class summaries: `outputs/execution_jobs/job_75e705a7940a4f0895999cf944402c3e/outputs/refined_thermo_v3.json` (v2: job_9dcd3e29…).
- Scan profiles: run1 `job_11c880d2…/scan_profiles_run1.json`, run2 `job_dd0d65bc…/scan_profiles_run2.json`, final 13-trajectory `job_0e8bc21e38ab4106a629bf31ad7e05bb/outputs/scan_profiles_run3.json`; inputs indexed by `outputs/scanA/profile_index_run2.json`, decks `outputs/scanR/decks_v3/`.
- Reference G (Eh, 1 atm): PI1 −879.572882, PI2 −918.845858, MeS− −438.145334, MeSH −438.641683.

## Resource use (actual, from job records)

250 managed jobs: 225 native ORCA (Stage-A 80, Stage-B 78+39 failed-keyword, scans 27 incl. canceled/stalled, pilots/repairs) + 25 analysis jobs. **516.2 CPU core-hours**, 142.5 job-wall-hours, peak reservation 12×(4c/6 GB) = 48 cores / 72 GB — within the 48-core / 200 GiB budget; no job was retried after success and no result was regenerated after a lost response (submission keys in `outputs/orcaA/*.tsv`).

## Limitations

No transition states (accessibility inferred from relaxed-scan topology + endpoints, never claimed as ΔG‡); scans are electronic curves; separated-ion convention for MeS−; 2–3 conformers per species (PI2_ani_beta outlier shows the sampling floor); harmonic thermochemistry; single-conformer Stage-B refinement shares one thermal correction.

**Bottom line.** MeS− adds to both dendralenes preferentially at β′ (anion-controlled, barrierless-approach scans). PI1 stops at simple (γ/δ-protonated) addition — its exo-cyclization is an anion-side trap and protonation reverses the ring — while a competitive second thiol addition (C4 routes, −3.7 to −6.1 kcal/mol) explains bis-adducts. PI2's six-membered ring makes the exo-cyclic neutral the global product minimum (−5.3 to −6.7 kcal/mol, all functionals), reproducing the observed ring-size switch.
