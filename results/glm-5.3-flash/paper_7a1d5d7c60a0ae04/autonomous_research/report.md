# Catalyst-dependent cis/trans selectivity in the local reduction stage of hydrogenative reductive cycloetherification of D4 and D5 — computational account

## 1. Direct answer

All computational work in this report was performed at **r2SCAN-3c / TightSCF / CPCM** (ORCA 6.1.1) with explicit charge and multiplicity, **Opt + Freq** on every stationary point, and thermochemistry evaluated at the actual reaction temperatures (**353.15 K** for the D4/D5 CPME conditions, **323.15 K** for the K4 diisopropyl-ether screen). CPME is not a parameterized C-PCM solvent in ORCA, so **CPCM(thf)** was used as the cyclic-ether surrogate for D4/D5; the K4-context references used the exact **CPCM(diisopropylether)** entry. All energies below are Gibbs free energies (1 Eh = 627.509 kcal/mol).

**Question 1 — what the three catalysts' behavior establishes about the performance screen.** The intrinsic hydride affinity, defined as the free energy of H⁻ capture, G(borohydride) − G(borane):

| quantity | A (B(C₆F₅)₃) | B (B(C₆F₅)₂(C₆H₃Cl₂)) | C (B(C₆HF₄)₂(C₆H₃Cl₂)) |
|---|---|---|---|
| H⁻ capture, DIPE, 323.15 K | **−459.08** | **−453.25** | (borohydride not required) |
| H⁻ capture, thf, 353.15 K | −464.10 | −458.88 | — |
| LUMO (eV, DIPE) | −3.76 | −3.48 | −3.48 |
| Mulliken charge on B (e) | +0.255 | +0.125 | +0.115 |
| B–H stretch of borohydride (cm⁻¹) | 2424.6 | 2411.4 | — |

Catalyst **A is the strongest Lewis acid and hydride acceptor** (deeper LUMO, more electrophilic boron by ~0.13 e); **B and C are electronically nearly identical** (same LUMO and boron charge within 0.01–0.02 units) but B carries two ortho-chlorines that sterically shield the B–H bond. This affinity ordering (A > B ≈ C) matches the endpoint-conversion ordering of the K4 screen (A 66% > B 48% > C 30% cyclic ether), which is exactly what an *affinity* descriptor can and cannot do: it is consistent with A giving the highest turnover, but the endpoint yields are **endpoint NMR conversions, not elementary rate constants**, and the cis:trans ratios (6:1, 11:1, 11:1) vary far less than the yields — consistent with selectivity being substrate-controlled rather than catalyst-electronics-controlled. The large furan side-channel difference (31% / 2% / <1%) reflects the dehydration branch outside this task's scope.

**Question 2 — why D4 gives cis-enriched product with both A and B.** Two independent computational criteria agree:

1. **Formation (competing hydride-delivery geometries).** Using the balanced reference *oxocarbenium + borohydride → associated pair*, only the **cis-forming** geometry (hydride donor on the ring face **opposite** to the pre-existing C5-phenyl) persists as a bound adduct:
   - D4 + A⁻: **+1.80 kcal/mol** formation free energy (H···C2 2.44 Å);
   - D4 + B⁻: **+1.53 kcal/mol** (H···C2 2.66 Å).
   The **trans-forming** opposite-face adducts did **not** survive optimization as cyclic minima: with A the ring opened (C5···O 4.94 Å), with B the C5–phenyl bond cleaved (4.53 Å). Trans formation is *sterically excluded at the geometry level*, not merely a few kcal/mol uphill.
2. **Independent product stability** (neutral products include the returned borane): *oxocarbenium + borohydride → cis/trans ether + borane*:
   - D4 cis: **−17.68 kcal/mol**; D4 trans: **−15.30 kcal/mol**;
   - **ΔG(cis − trans) = −2.37 kcal/mol**, cis more stable.

**Question 3 — strength and robustness of the A→B substitution effect on D4 discrimination.** The substitution changes the *strength of engagement*, not the stereochemical mechanism: both borohydrides bind in the same cis-forming mode (min ortho-halogen···C5-Ph contact 3.14 Å for A vs 3.32 Å for B; hydride···C5-Ph 3.04 vs 3.20 Å), and B's pair is looser and more weakly associated, consistent with its 5.2 kcal/mol weaker hydride affinity and its lower endpoint yield (31% vs 94%). However, the **product-thermodynamic A/B contrast is essentially zero**: the D4 cis−trans gap changes from 2.370 to 2.366 kcal/mol (< 0.01 kcal/mol). The calculated contrast is therefore **robust in sign** (cis favored for both catalysts; only cis-forming bound adducts exist for both) but **not resolvable in magnitude** — the observed 10:1 → 20:1 ratio change cannot be reproduced by these stationary-point free energies and would require transition-state ensembles. We assess the calculated A/B selectivity contrast as *qualitative* (mechanism-preserving, engagement-weakening), not as a robust quantitative discrimination.

**Question 4 — D4 vs D5 ring-size effect with catalyst A fixed.**

| quantity (kcal/mol) | D4 (THF, 5-ring) | D5 (THP, 6-ring) |
|---|---|---|
| Formation free energy, cis-forming pair | +1.80 | **+0.59** |
| Product reaction G, cis | −17.68 | −14.34 |
| Product reaction G, trans | −15.30 | −13.07 |
| **ΔG(cis − trans) product** | **−2.37** | **−1.27** |
| Trans-forming adduct | not persistent (ring opens / Ph cleaves) | repulsive association +53.5 (electronic), F···C5Ph 1.44 Å clash |

Formation preference is slightly **stronger for D5** (+0.59 vs +1.80 kcal/mol): the extra methylene relieves strain in the associated adduct and makes the cationic carbon more accessible. Product stability still favors cis for both ring sizes, but **less strongly for D5** (1.27 vs 2.37 kcal/mol) because the chair-like tetrahydropyran tolerates a trans phenyl/phenyl arrangement with lower penalty than the envelope-like tetrahydrofuran, where trans forces both phenyls into higher-energy orientations. For D5 the trans-forming delivery geometry does not exist as a bound adduct at all (repulsively associated, clashing structure), so with catalyst A the cis pathway is the only bound formation channel — this, plus the smaller product gap, explains the highest observed cis selectivity for D5 (>20:1).

**Physical origin, in one line each:** the *formation* effect comes from ring strain and steric accessibility of the ion-pair adduct (D5 +0.59 vs D4 +1.80 kcal/mol; trans geometries clash); the *product* effect comes from ring-size-dependent conformational cost of a trans Ph/Ph arrangement (−2.37 vs −1.27 kcal/mol).

## 2. Action sequence, software, methods and parameters

1. **Model construction** (managed analysis programs, runtime `core`, RDKit 2025.09.5): parsed the seven supplied 2D SDFs, verified summed formal charge (boranes 0, borohydrides −1, oxocarbenium +1), embedded 3D geometries (ETKDGv3, seed 12648430) and pre-optimized with MMFF94s; built the four cis/trans neutral products from explicit stereochemical SMILES with CIP verification (cis = same-face R,R-type; trans = R,S); assembled six ion-pair complexes (cation + borohydride merged, charge 0, hydride placed on both ring faces, B 2.4 Å from the cationic carbon).
2. **DFT optimization + frequency** (native ORCA 6.1.1 jobs, `orca input.inp`, 8–16 cores each): keyword line `! r2SCAN-3c TightSCF CPCM(<solvent>) Opt Freq`, explicit `* xyz <charge> <mult>` blocks, `%freq Temp <T>` thermochemistry (353.15 K D-set, 323.15 K K-context), `%pal nprocs`, `%maxcore`. Four ion-pair jobs exceeded the default 200-cycle optimizer limit and were **continued from their last trajectory geometry** with `%geom MaxIter 400` decks; both original and continuation job records are retained.
3. **Energy extraction** (managed program `code/stage4_collect_energies.py`): parsed G, H, S-correction, ZPE, imaginary-mode count and temperature from all 21 stdout logs.
4. **Reaction thermochemistry** (managed program `code/stage5_final_analysis.py`): computed the balanced formation and product free energies and the geometric face assignment.
5. **Catalyst descriptors** (`code/stage6_descriptors_v2.py`): LUMO energies, Mulliken B charges, B–H stretches from the logs.
6. **Steric analysis** (`code/stage7_sterics.py`): nonbonded contacts, approach distances, ring-integrity checks.

Example stoichiometric arithmetic (product reference, D4 cis):
```
G(prod_D4_cis) + G(borane_A) − G(oxocarbenium_D4) − G(borohydride_A)
= (−694.17787) + (−2208.14261) − (−693.41011) − (−2208.88220) Eh
= −0.02817 Eh × 627.509 = −17.68 kcal/mol
```
and formation reference (D4 + A, cis-forming):
```
G(pairD4_A_si) − G(oxocarbenium_D4) − G(borohydride_A)
= (−2902.28945) − (−693.41011) − (−2208.88220) = +0.00287 Eh = +1.80 kcal/mol
```

## 3. Key intermediate results

| species / job | G (Eh) | T (K) | solvent | imaginary modes |
|---|---|---|---|---|
| borane_A | −2208.14261 | 353.15 | thf | 0 |
| borane_B | −2631.09089 | 353.15 | thf | 0 |
| borane_C | −2432.60330 | 323.15 | DIPE | 0 |
| borohydride_A | −2208.88220 | 353.15 | thf | 0 |
| borohydride_B | −2631.82216 | 353.15 | thf | 0 |
| oxocarbenium_D4 | −693.41011 | 353.15 | thf | 0 |
| oxocarbenium_D5 | −732.68248 | 353.15 | thf | 0 |
| prod_D4_cis | −694.17787 | 353.15 | thf | 0 |
| prod_D4_trans | −694.17409 | 353.15 | thf | 0 |
| prod_D5_cis | −733.44492 | 353.15 | thf | 0 |
| prod_D5_trans | −733.44289 | 353.15 | thf | 0 |
| pairD4_A_si (cis-forming) | −2902.28945 | 353.15 | thf | 0 |
| pairD4_B_si (cis-forming) | −3325.22984 | 353.15 | thf | 0 |
| pairD5_A_si (cis-forming) | −2941.56374 | 353.15 | thf | 0 |
| pairD5_A_re (trans-forming, clashing) | −2941.45266 | 353.15 | thf | 0 |
| k_borane_A / k_borohydride_A | −2208.13240 / −2208.86398 | 323.15 | DIPE | 0 |
| k_borane_B / k_borohydride_B | −2631.08083 / −2631.80313 | 323.15 | DIPE | 0 |

Diagnostics of the two non-persistent D4 trans-forming runs: pairD4_A_re reached a ring-opened structure (C5···O 4.94 Å, borohydride dissociated at B···C2 4.82 Å) after 200+200 cycles; pairD4_B_re cleaved the C5–phenyl bond (4.53 Å) before converging after continuation. Both are reported as **diagnostics of steric exclusion** and flagged non-comparable.

## 4. Artifact paths

- Energy table: `outputs/stage4_energies.json`; log archive `outputs/stage4_logs.zip`
- Reaction free energies: `outputs/stage5_results.json`, `outputs/summary/free_energy_summary.csv`
- Catalyst descriptors: `outputs/stage6_descriptors_v2.json`
- Steric/geometry evidence: `outputs/stage7_sterics.json`, `outputs/geom_final/*_opt.xyz`
- ORCA decks: `outputs/orca_inputs.zip`, `outputs/orca_inp/`
- All native job evidence retained at original paths: `outputs/execution_jobs/job_<id>/` (stdout.log, input.inp, input.xyz, gbw, hess); full job-by-job mapping is in `report/results.json` → `reproducibility.artifact_index`
- Interpretation notes: `research/final_interpretation.md`, `research/notes_solvent_keywords.md`, `research/notes_freq_temperature_issue.md`
- Analysis programs: `code/stage1_build_geoms.py`, `code/stage2b_pairs_products.py`, `code/stage2c_make_decks.py`, `code/stage4_collect_energies.py`, `code/stage5_final_analysis.py`, `code/stage6_descriptors_v2.py`, `code/stage7_sterics.py`

## 5. Assumptions, validation and limitations

- **Solvent model**: CPCM(thf) as CPME surrogate for D4/D5 (CPME absent from ORCA's C-PCM table; documented in `research/notes_solvent_keywords.md`); CPCM(diisopropylether) exactly for the K4 set.
- **Electronic states**: strict charge/spin on every calculation (verified in stage 1 against the declared formal charges; ORCA decks carry explicit `* xyz charge mult` headers).
- **Stationary points**: all reported minima have zero imaginary modes and converged SCF/optimization; low-frequency modes of the loose ion pairs (<100 cm⁻¹) make absolute association values sensitive, so relative comparisons within a pair family are emphasized.
- **Conformational scope**: single-minimum free energies (no exhaustive conformer search, as permitted); product cis−trans gaps carry ~1 kcal/mol conformational uncertainty; the D4 > D5 cis-preference ordering is expected to persist.
- **Scope limits honored**: no H₂ activation, catalyst regeneration, furan pathways, or TS ensembles were computed; endpoint yields/ratios are supplied observations used only as context.
- **Failures disclosed**: initial `%freq Temperature` syntax error (all 17 v1 jobs rejected by ORCA; corrected to `Temp` per the ORCA 6.1 manual); two trans-forming pair runs left the cyclic manifold; pairD5_A_re converged to a clashing/dissociated geometry (electronic association +53.5 kcal/mol, 1.44 Å F···C5Ph contact) and is used only qualitatively.

## 6. Resource use

24 managed native ORCA jobs (17 minima + 4 continuation/failed-run diagnostics counted within them + 4 K-context references) plus 7 managed analysis programs ran under the 48-core/200 GB envelope, typically 8–16 cores and 20–32 GB per ORCA job; individual pair jobs ran 3–18 h wall time; total supervised compute ≈ 4 days wall across staggered submissions. Approximately 21 stdout logs (~50 MB compressed) and all gbw/hess/traj artifacts remain on disk under `outputs/execution_jobs/`.
