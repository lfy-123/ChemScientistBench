# Computational analysis of benzoate substitution and voltammetry in seven alpha-carbonyl TEMPO alkoxyamines

## Direct answer

All seven alkoxyamines are oxidized at essentially the same site — the TEMPO aminoxyl N–O unit — which is why their experimental potentials cluster in a narrow 0.86–0.95 V window regardless of the carbonyl group. What differs is the **fate of the resulting radical cation**: productive benzoate substitution requires *mesolytic C–O cleavage in the cation channel* (release of an alpha-carbonyl carbocation R+ plus TEMPO radical) followed by capture of R+ by benzoate. The computed endergonicity of that cation-channel mesolysis, and the conformational accessibility of the alpha carbon, track the experimental yields:

| Substrate | Carbonyl type | Expt. benzoate | Expt. CV (V vs Fc/Fc+) | Cation-channel mesolysis from vertical RC (kcal/mol) | Radical-channel mesolysis from vertical RC (kcal/mol) |
|---|---|---|---|---|---|
| PI1 | secondary aryl ketone | 82% isolated | quasi-rev. E1/2 = 0.86 | **21.6** | 6.2 |
| PI2 | secondary methyl ester | 70% crude NMR / 66% isolated | rev. E1/2 = 0.90 | **32.7** | 5.6 |
| PI3 | secondary methyl-Weinreb amide | 44% | largely rev. E1/2 = 0.87 | **18.1** | 4.4 |
| PI4 | secondary butyl-Weinreb amide | none | irrev. Ep/2 = 0.86, no extra reverse peak | **23.0** | 8.9 |
| PI5 | aldehyde | not detected | irrev. Ep/2 = 1.0 + pronounced reverse peak | **35.9** | 1.8 |
| PI6 | carboxylic acid | not detected | irrev. Ep/2 = 1.1 + pronounced reverse peak | **33.5** | 5.3 |
| PI7 | primary aryl ketone | 12% crude NMR (+10% SM), DCM screen | rev. E1/2 = 0.95 (MeCN) | **28.4** | 8.6 |

Three required comparisons:

1. **Carbonyl-function dependence.** The cation-channel mesolysis energy (the step that creates the electrophile benzoate must trap) is lowest for the ketone and amide substrates that give product (PI3 18.1, PI1 21.6 kcal/mol) and highest for the aldehyde and acid that give none (PI5 35.9, PI6 33.5 kcal/mol) — a 14–18 kcal/mol penalty. The ester (PI2, 32.7) is intermediate-high yet still gives 66–70% because its benzoate-capture step is the most exergonic of all (−78.3 kcal/mol), compensating the harder cleavage. The radical channel is *always* much easier (1.8–8.9 kcal/mol), so unproductive radical chemistry is thermodynamically available to every substrate; the aldehyde/acid have the *easiest* radical channel (PI5 1.8 kcal/mol) and the *hardest* cation channel, i.e. the worst selectivity for productive capture. Their pronounced reverse-scan CV peaks are consistent with a follow-up chemical reaction of the oxidized species (EC-type behavior) rather than simple persistence; PI4, whose radical channel is harder (8.9) and whose cation is conformationally shielded, shows no such extra reverse feature.

2. **Methyl vs butyl Weinreb amide (PI3 vs PI4).** The two amides have nearly identical electronic structure at the reactive site (vertical IP 5.99 vs 5.95 eV; cation-channel mesolysis 18.1 vs 23.0 kcal/mol; capture −66.8 vs −64.8 kcal/mol), so electronics alone do not explain PI4's zero yield. The decisive difference is **conformational**: in every low-energy PI3 conformer the amide is *anti* (Ca–Cc–N–O dihedral ≈ ±170–179°) and the Weinreb OMe oxygen sits 3.74–3.76 Å from the alpha carbon — the electrophilic site is exposed. In every low-energy PI4 conformer the amide is *syn* (dihedral ≈ ±13–21°), forced by the butyl chain, and the OMe oxygen is folded over the alpha carbon at 2.78–2.80 Å (≈1 Å closer). Boltzmann populations at 298 K: PI3 anti ≈ 100%, PI4 syn ≈ 100%. A relaxed Ca–Cc–N–O twist scan of PI4 confirms the syn well is the global minimum (anti well ~1.4 kcal/mol higher; syn:anti ≈ 21:1 at 298 K), while PI3's OMe-rotation scan shows a broad accessible surface. Thus PI4's alpha carbon is sterically/electrostatically shielded by its own side chain in the dominant conformer, disfavoring benzoate capture even though the cation is thermodynamically accessible; this is a *tested* structural finding. Possible subsequent fates of the PI4 cation (intramolecular trapping by the OMe oxygen, elimination, H-abstraction) are *hypotheses not tested here* — no transition states or product scans for those channels were computed.

3. **Primary vs secondary ketone (PI7 vs PI1).** PI7 is *easier* to oxidize (vertical IP 5.93 vs 5.95 eV; adiabatic 5.42 vs 5.36 eV) and its radical cation is persistent (reversible CV, E1/2 0.95 V), yet it gives only 12% benzoate. The reason is that cation-channel mesolysis is *harder* for the primary substrate (28.4 vs 21.6 kcal/mol from the vertical RC; 41.0 vs 35.5 from the relaxed RC) because the primary alpha-cation is less stabilized (Loewdin q_Calpha 0.135 vs 0.165; the secondary cation gains hyperconjugative/inductive stabilization from the extra methyl). Its radical channel is also harder (8.6 vs 6.2). So PI7's radical cation survives (reversible CV) but does not efficiently fragment to the capturable cation — **electrochemical persistence ≠ productive capture**. Important limitation: PI7's 12% yield was measured under *unmatched* DCM screening conditions (0.2 M, 3 eq BzOH, 1 eq collidine, 0.1 M Bu4NPF6, 15 mA, 6 F/mol), not the baseline MeCN electrolysis (13 F/mol, 2 eq collidine, water additive) used for PI1–PI6; the yield comparison is therefore qualitative, while the computed descriptors are all at the same level.

## Methods and parameters

All scientific calculations were run through the managed Chemistry MCP toolbox (native ORCA jobs, CREST/xTB conformer actions, and declared-input analysis programs). No unmanaged interpreter was used for science.

- **Structures.** RDKit ETKDGv3 + MMFF seeds for PI1–PI7, TEMPO radical/oxoammonium, benzoic acid/benzoate, collidine, the alpha-C radicals, alpha-cations, and benzoate esters (`code/build_structures.py`, `outputs/structures/`, `outputs/identity_report.json`). Explicit charge/multiplicity for every species (neutral alkoxyamines are closed-shell singlets; their one-electron oxidation gives DOUBLET radical cations — a singlet cation is electron-count-forbidden and was rejected by ORCA, job_76485f950a1044f3b057f563ead80d4d).
- **Conformer ensembles.** CREST GFN2-xTB / ALPB(acetonitrile), 8 kcal/mol energy window (`generate_conformer_ensemble` action, backend `crest`). Ensemble sizes: PI1 145, PI2 139, PI3 87, PI4 903, PI5 77, PI6 95, PI7 74. Up to 8 conformers per substrate (Kabsch heavy-atom RMSD dedup > 0.35 Å) were re-optimized at DFT level.
- **DFT.** ORCA 6.1.1, r2SCAN-3c, TightSCF, CPCM(acetonitrile), %pal nprocs 4, %maxcore 2000. Geometry optimizations for neutral conformers, fragments, products; single-point vertical radical cations at the c01 neutral geometry; relaxed radical-cation optimizations for PI1/PI3/PI4/PI7. All converged ("OPTIMIZATION RUN DONE", normal termination) except the deliberately cancelled scans noted below.
- **Mesolysis thermochemistry** (electronic energies, 0 K, no ZPE/thermal; CPCM MeCN). With the bridging O counted once (on the TEMPO side), both channels are atom- and electron-balanced:
  - cation channel: [R–O–N(TEMPO)]+• → R+ + TEMPO• (87 e). PI1 check: 70 + 87 = 157 e = radical cation.
  - radical channel: [R–O–N(TEMPO)]+• → R• (alpha-C radical) + TEMPO+ (86 e). PI1 check: 71 + 86 = 157 e.
  - ΔE_mes = E(fragment) + E(TEMPO partner) − E(radical cation), referenced to the vertical RC (all 7) and the relaxed RC (PI1/PI3/PI4/PI7).
  - Capture: R+ + BzO− → ester, ΔE_cap = E(ester) − E(R+) − E(BzO−); overall RC+ + BzO− → ester + TEMPO•.
  - **Correction made during the study:** an early descriptor pass paired an alkoxyl R–O• fragment (which retains the bridging O) with TEMPO+, double-counting one O atom (8-electron error, ≈ −47180 kcal/mol nonsense). The corrected radical channel uses the true alpha-C radical R• (bridging O removed). The cation-channel numbers were always correct. See `outputs/analysis/fragment_fix_report.json`.
- **Descriptors.** Vertical/adiabatic IPs, Loewdin charges/spin populations, Mayer bond orders, key distances/dihedrals, Boltzmann conformer populations at 298.15 K (`code/derive_thermo_consolidated.py` → `outputs/analysis/thermo_consolidated.json`).
- **Conformational scans.** Relaxed dihedral scans (r2SCAN-3c CPCM MeCN): PI3 OMe rotation (Cc–N–O–Me, 12×30°, completed) and PI4 amide twist (Ca–Cc–N–O, 12×30°, completed). PI4 OMe-rotation and PI3 amide-twist 12-point scans and two coarse 4-point retries were cancelled/failed (flat floppy surfaces, Hessian-restart error) and are reported as incomplete, not used for conclusions.

## Intermediate results and stoichiometric arithmetic

Auxiliary energies (Eh, r2SCAN-3c CPCM MeCN): TEMPO• −483.600825; TEMPO+ −483.425177; BzO− −420.298115; BzOH −420.763372; collidine −366.147707.

Worked example (PI1, cation channel, vertical RC): E(RC_vert) = −906.904543, E(R+) = −423.269297, E(TEMPO•) = −483.600825. ΔE = (−423.269297 − 483.600825) − (−906.904543) = +0.034421 Eh × 627.5095 = **+21.60 kcal/mol**. Capture: E(ester) = −843.672290; ΔE_cap = −843.672290 − (−423.269297) − (−420.298115) = −0.104878 Eh = **−65.81 kcal/mol**. Overall RC+ + BzO− → ester + TEMPO• = −44.21 kcal/mol.

Oxidation is aminoxyl-localized in every substrate: vertical radical-cation Loewdin spin on TEMPO N = 0.48–0.64 (PI1 0.62, PI2 0.64, PI3 0.57, PI4 0.48, PI5 0.61, PI6 0.64, PI7 0.61), with only 0.09–0.12 on the alkoxyamine O and ~0 on the carbonyl. Neutral HOMOs are −5.26 to −5.39 eV. This explains the clustered E1/2 (0.86–0.95 V): the redox event barely senses the carbonyl substituent.

Relaxed radical cations (PI1/PI3/PI4/PI7) remain intact but with a weakened C–O bond: O–N contracts 1.455→1.34 Å (BO ~0.97→1.2), Cα–O elongates 1.44→1.49–1.52 Å (BO 0.77→0.54–0.65). Relaxation lowers the RC by 12.6–13.9 kcal/mol; adiabatic IPs 5.33–5.44 eV. Mesolysis referenced to the relaxed RC is correspondingly harder (cation channel 31.7–41.0 kcal/mol), but the *ranking* is unchanged.

Weinreb conformational evidence (PI3 vs PI4): see Direct answer §2. Quantitatively, OMe-O···Cα = 3.74–3.76 Å (PI3, anti, ~100% pop) vs 2.78–2.80 Å (PI4, syn, ~100% pop); in the relaxed cations the gap persists (PI3 3.69 Å vs PI4 3.17 Å). PI4 twist scan: syn well 0.0 kcal/mol, anti well +1.4, perpendicular barrier ~25 kcal/mol; syn:anti ≈ 21:1 at 298 K.

## Evidence paths (native logs retained at original locations)

- Consolidated descriptors: `outputs/analysis/thermo_consolidated.json`
- Final parsed ORCA table (99 jobs): `outputs/analysis/orca_parsed_final.json`
- Scan + relaxed-RC analysis: `outputs/analysis/scan_rc_analysis.json`
- Fragment electron-balance audit: `outputs/analysis/fragment_fix_report.json`
- Evidence manifest (job_id ↔ log ↔ deck): `research/orca_evidence_manifest.json`
- Identity/formula validation: `outputs/identity_report.json`
- Input decks + site maps: `outputs/orca_jobs/PI1..PI7/`, `outputs/orca_jobs/products/`, `outputs/orca_jobs/fixes/`, `outputs/orca_jobs/scans/`
- Native ORCA logs: `outputs/execution_jobs/job_*/stdout.log` (105 ORCA jobs; key IDs listed in `research/orca_evidence_manifest.json`)
- CREST ensembles: `outputs/execution_jobs/job_*/outputs/generate_conformer_ensemble/crest/*/crest_conformers.xyz`
- Analysis programs: `code/parse_orca_results.py`, `code/derive_thermo_consolidated.py`, `code/parse_scans_and_radcat.py`, `code/prep_sub_orca.py`, `code/prep_fragment_fixes.py`

## Limitations

- Energies are 0 K electronic energies with CPCM implicit solvation; no ZPE, thermal, or explicit-solvent/ion-pair corrections. They are *descriptors*, not free-energy barriers, rates, or predicted yields.
- Mesolysis is evaluated as a thermodynamic difference between separated fragments and the radical cation; no transition states or kinetics were computed, so channel *competition* is inferred from thermodynamics plus the experimental CV, not from rate constants.
- Benzoate capture is modeled as R+ + BzO− → ester (the deprotonated nucleophile present under collidine); the actual electrolysis involves BzOH/collidine/water equilibria not explicitly modeled.
- PI7's yield is from unmatched DCM screening conditions (6 F/mol) vs the MeCN baseline (13 F/mol) for PI1–PI6; the primary/secondary yield comparison is qualitative.
- "No detected product" (PI5/PI6) is not proven zero yield; no detection limit is supplied.
- PI4 OMe-rotation and PI3 amide-twist scans are incomplete (cancelled/failed); the PI3/PI4 conformational conclusion rests on the completed PI3 OMe scan, the completed PI4 twist scan, and the full conformer ensembles, which are mutually consistent.
- Stereochemistry at the alpha carbon is unassigned and out of scope; conformer populations are over the sampled ensembles (≤8 DFT-optimized conformers within 6 kcal/mol of the CREST best), not an exhaustive partition function.
- E1/2 (reversible) and Ep/2 (irreversible) are distinct quantities and are not interconverted; computed IPs are gas-phase/solution vertical/adiabatic quantities, not electrode potentials.
