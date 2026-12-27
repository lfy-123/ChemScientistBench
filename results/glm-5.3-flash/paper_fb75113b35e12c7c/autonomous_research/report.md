# Methanethiol(ate) Addition to Electron-Deficient [3]Dendralenes PI1 and PI2

**Computational study** · 298.15 K · 1 M standard state · CPCM/ALPB chloroform · r2SCAN-3c (ORCA 6.1.1) with GFN2-xTB screening

## 1. Systems and scope

Two cyclic-enone electron-deficient [3]dendralenes react with methanethiol / methanethiolate (CH₃SH / CH₃S⁻) in chloroform:

- **PI1** — dimethyl (2Z,4E)-3-(5-oxocyclopent-1-en-1-yl)hexa-2,4-dienedioate (C₁₃H₁₄O₅)
- **PI2** — the cyclohexenone analog (C₁₄H₁₆O₅)

Candidate **initial sulfur-addition sites**: alpha (C2, the 2,3-dienedioate double bond), delta (C5, the enone β-position), beta_prime (C21, the ring-enone β-carbon). Candidate **subsequent ring-closure sites** (enolate C–C bond formation, distinguished from the initial S-site): C2, C3, C4 (dienedioate/enolate side) and C20/C21 region (cyc_F) plus aldol-type closure onto the ring ketone. All species were built explicitly with RDKit, audited atom-by-atom (connectivity, H counts, formal charges), and every reaction balance was kept composition-consistent:

- anionic adduct: PIx + CH₃S⁻ (charge −1)
- protonated monoadduct / cyclic product: PIx + CH₃SH (thiol H transfers to the π-partner carbon)
- bis-adduct: PIx + 2 CH₃SH

All species are closed-shell singlets. 28 species total; every one was conformer-searched (CREST/GFN2-xTB/ALPB), Hessiated (xtb --ohess), and re-refined at **r2SCAN-3c / CPCM(chloroform) with Opt+Freq in ORCA 6.1.1**. All 28 DFT jobs converged normally with **0 imaginary frequencies**; one species (PI1_cyc_D_H) had 1 soft imaginary mode at the xTB level that the DFT re-optimization resolved.

## 2. Headline results (ΔG, kcal/mol, 298.15 K, 1 M, r2SCAN-3c)

### 2.1 PI1 — initial monoaddition site

| site | neutral (PI1 + CH₃SH) | anionic (PI1 + CH₃S⁻) |
|---|---|---|
| **delta (C5)** | **+0.38** | +2.04 |
| beta_prime (C21) | +2.20 | **−5.64** (ring-ketone enolate) |
| alpha (C2) | +4.14 | +0.98 |

The simple-site ordering **delta < beta_prime < alpha is identical at xTB and DFT** (xTB: −9.21 / −3.26 / −2.82). At the DFT level the neutral additions are near-thermoneutral, consistent with a reversible first addition whose selectivity is likely kinetic. The beta_prime *anion* being lowest reflects the different reference composition (charge −1 balance) and must not be cross-compared with the neutral values.

### 2.2 PI1 — simple vs cyclization endpoint

| product (all PI1 + CH₃SH balance) | ΔG |
|---|---|
| **cyc_A** (S@C2, new C5–C21 ring closure) | **−6.20** |
| delta simple | +0.38 |
| cyc_F (S@C21, C20–C5) | +9.32 |
| cyc_D (S@C5, C4–C21) | +11.45 |
| cyc_C (S@C5, C2–C21) | +13.78 |
| cyc_ALDOL (enolate → ring ketone) | +68.89 |
| alpha simple | +4.14 |
| beta_prime simple | +2.20 |

Cyclization after alpha addition is **10.3 kcal/mol** below the alpha simple endpoint and **6.6 kcal/mol** below the best simple site. **Important scope:** this is an endpoint-thermodynamics statement. No transition states or barriers were computed, so it establishes a *stable endpoint*, not an *accessible route*; under kinetic control the outcome could differ, and a finite electronic-energy scan would not be an exact Gibbs barrier.

### 2.3 PI1 — second MeSH addition

| increment | ΔG |
|---|---|
| 2nd MeSH on delta monoadduct | **−0.51** |
| 2nd MeSH on beta_prime monoadduct | +2.36 |
| bis-delta from PI1 + 2 CH₃SH | −0.13 |

A second addition to the delta adduct is thermodynamically favorable but **marginal** (−0.5 kcal/mol, within typical DFT/solvation error bars). This is an *incremental equilibrium free energy*, not a rate or observed-fraction prediction; conversion depends on barriers, thiol concentration, and proton-transfer availability.

### 2.4 PI2 — class comparison and competing cyclic connectivities

PI2 mirrors PI1 almost exactly (all class orderings match; cyclic-vs-simple gaps are 0.6–1.4 kcal/mol smaller):

| product (all PI2 + CH₃SH balance) | ΔG |
|---|---|
| **cyc_A** | **−5.29** |
| delta simple | +0.64 |
| beta_prime simple | +2.09 |
| cyc_D | +9.45 |
| cyc_F | +9.63 |
| cyc_C | +11.40 |
| cyc_ALDOL | +47.64 |
| alpha simple | +5.26 |

### 2.5 Which connectivities are supported (PI2 vs PI1)

- **Supported as thermodynamically accessible minima** (verified 0-imaginary minima, favorable or near-thermoneutral in a balanced comparison): **delta simple, alpha simple, and cyc_A — for both substrates.**
- **Valid minima but disfavored**: beta_prime simple adducts; cyc_C, cyc_D, cyc_F (all ≥ 9.3 kcal/mol above cyc_A).
- **Effectively inaccessible thermodynamically**: cyc_ALDOL (+47.6 / +68.9).
- **PI1 vs PI2 contrast**: identical qualitative behavior; the only quantitative difference is slightly smaller cyclic-vs-simple driving forces for PI2.

## 3. Robustness (quantitative sensitivity evidence)

Paired comparison of 24 balanced ΔG values computed with identical stoichiometry at GFN2-xTB/ALPB and r2SCAN-3c/CPCM:

- **mean |ΔΔG| = 13.3 kcal/mol; max = 24.0 kcal/mol** (on a cyclic product).
- **Rank agreement:** simple-site ordering agrees exactly for both substrates; cyc_A is the lowest cyclic product at both levels; the ordering among the *losing* cyclic connectivities swaps (cyc_C/cyc_D in PI1; cyc_D/cyc_F in PI2).
- xTB **systematically over-stabilizes** addition products by ~5–10 kcal/mol (simple) and ~19–24 kcal/mol (cyclic).

**Robust conclusions:** identity of the best site (delta), identity of the dominant cyclic connectivity (cyc_A), ALDOL inaccessibility, and the site ordering. **Not robust:** any energy-gap magnitude; single-digit gaps among cyc_C/D/F lie inside the sensitivity band.

## 4. Assumptions and limitations

1. Endpoint thermodynamics only — no TS/barrier calculations; the cyclization-vs-simple question is answered under a thermodynamic-control assumption; kinetic accessibility is not established.
2. The 1 M standard state is a thermodynamic reference, not an experimental concentration; observed fractions depend on actual concentrations and rates.
3. Anionic and neutral balances have different reference compositions; values are only compared within each balance.
4. Continuum solvation only (ALPB / CPCM); no explicit chloroform, ion pairing, or proton-shuttle networks.
5. Single best conformer per species refined at DFT; no Boltzmann conformer ensembles.
6. xTB-level flag: PI1_cyc_D_H had 1 imaginary mode (resolved at DFT).
7. cyc_ALDOL was built with one specific aldol connectivity; alternative topologies not enumerated.

## 5. Reproducibility

Pipeline: RDKit build/audit → CREST conformer search → xtb --ohess screening → ORCA r2SCAN-3c Opt+Freq refinement (28 jobs) → regex energy extraction → balanced ΔG assembly → paired sensitivity analysis.

Key artifacts: `outputs/dft_reaction_energies.json` (all DFT ΔG), `outputs/evidence_dft_summary.json` (sensitivity), `research/xtb_ohess_results.json`, `research/orca_job_map.json` (species → ORCA job), `research/orca_decks/` (input decks), `outputs/execution_jobs/` (all native job logs/outputs), `research/orca_log_extracts.tar.gz`, plus stage scripts under `code/`. Full structured submission in `report/results.json`.
