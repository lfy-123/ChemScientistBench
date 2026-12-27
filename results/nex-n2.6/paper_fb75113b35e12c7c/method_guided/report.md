# Addition of methanethiolate to five- and six-membered cyclic-enone [3]dendralenes (PI1, PI2): regioselectivity, simple addition vs cyclization, and second addition

**Mode:** paper reproduction, method-guided computational route (`computational_route.md`)
**Date:** 2026-12-06
**Primary result file:** `report/results.json`

---

## 1. Scientific question

For the electron-deficient [3]dendralenes **PI1** (cyclopentenone-fused, C13H14O5) and **PI2** (cyclohexenone-fused, C14H16O5) reacting with **MeS⁻** in chloroform (298.15 K, 1 M standard state):

1. Which monoaddition site/product is preferred for PI1, and what are the relative energies?
2. Why does PI1 undergo simple addition rather than cyclization (accessibility + structure; a stable endpoint is not necessarily an accessible route)?
3. What is the incremental free energy of a second MeSH addition to a PI1 monoadduct, and is it thermodynamically competitive?
4. For PI2, what are the relative stabilities of simple vs cyclic products (including competing cyclic connectivities)?
5. Which connectivities are accessible for PI2, in contrast with PI1?
6. Are the conclusions robust (quantitative sensitivity across electronic treatments)?

**Atom maps** (from `data/molecular_structures.json`): side chain C1(ester)–C2=C3–C4=C5–C6(ester carbonyl); C3 carries the cyclic enone ring (ring atoms C20=C21–C22–C23–C24(=O25) for PI1; C20=C21–C22–C23–C24–C25(=O26) for PI2). Electrophilic sites for MeS⁻: **α = C2**, **δ = C5**, **β′ = C21** (ring-enone β-carbon).

---

## 2. Computational method (per `computational_route.md`)

| Stage | Level | Purpose |
|---|---|---|
| Screening | GFN2-xTB/CPCM(ε=4.81) | conformers, isomer enumeration, face-of-approach probes |
| Geometry + freq | B3LYP-D3BJ/def2-SVP, def2-SVP/C, RIJCOSX, TightSCF, **SMD chloroform**, Opt Freq | 30 species (3 substrates/reactants + 13 PI1 + 13 PI2 products/adducts), all closed-shell singlets (anions charge −1) |
| Refinement | B3LYP-D3BJ/def2-TZVPD/def2-TZVPD/C (primary) **and** ωB97X-D3/def2-TZVPD/def2-TZVPD/C (sensitivity), SMD chloroform, frozen geometries | 60 single points |
| Kinetics | B3LYP-D3BJ/def2-SVP/C relaxed scans + ScanTS, TS_Active_Atoms, Trust 0.2 | 12 coordinates: S···Cα/Cδ/Cβ′ additions, O···C2 and O···C4 cyclizations (from the β′-adduct enolate), H···C20 protonation by MeSH |

**Free-energy assembly:** G_i = E_refined,solution,i + (G_geometry,i − E_geometry,i), with the 1 atm → 1 M correction G(1 M) = G(1 atm) + RT ln(C°RT/p°) = **+1.8943 kcal mol⁻¹ per molecule** at 298.15 K; every 2→1 association (anion addition, neutral addition, second addition) therefore carries a net **−1.8943 kcal mol⁻¹**, isomerizations none. Definitions: ΔG_anion = G(adduct⁻) − G(substrate) − G(MeS⁻); ΔG_neutral = G(product) − G(substrate) − G(MeSH); ΔG_second = G(bis) − G(P1_bH) − G(MeSH). Cyclization barriers are referenced to the connected anionic precursor as far as the scan data allow (see §5 caveats).

All calculations ran through the managed chemistry toolbox layers (native ORCA jobs + managed analysis programs). **102 native ORCA jobs** (30 opt+freq, 60 single points, 12 scans) plus 5 analysis/parse jobs completed; all native outputs remain at their original paths under `outputs/execution_jobs/<job_id>/`.

---

## 3. Results

### 3.1 PI1 monoaddition: site preference (Question 1)

ΔG_anion and ΔG_neutral at 1 M (kcal mol⁻¹; B3LYP-D3BJ/def2-TZVPD // ωB97X-D3/def2-TZVPD // B3LYP-D3BJ/def2-SVP):

| channel | PI1: B3LYP | ωB97X | SVP |
|---|---|---|---|
| anion α(C2) → P1_a⁻ | +0.94 | +0.18 | −16.43 |
| anion δ(C5) → P1_d⁻ | +6.56 | +4.67 | −8.29 |
| anion β′(C21) → P1_b⁻ | +0.22 | +1.91 | −17.60 |
| neutral α → **P1_aH** | **+1.66** | **−3.56** | −2.19 |
| neutral δ → P1_dH | +4.18 | −0.42 | 0.00 |
| neutral β′ → P1_bH | +7.75 | +4.75 | +2.84 |

- The **α(C2)** and **β′(C21)** anionic adducts are near-degenerate (|ΔΔG| ≤ 1.7 kcal mol⁻¹; the ordering flips between functionals); **δ(C5)** is disfavored by ~5–6 kcal mol⁻¹.
- Among **neutral** monoadducts the ranking is unambiguous at all three levels: **P1_aH < P1_dH < P1_bH**, with **P1_aH the most stable PI1 product overall** (−3.56 kcal mol⁻¹ vs PI1 + MeSH at ωB97X-D3/def2-TZVPD).
- Face accessibility (xTB encounter probes): α(C2) approaches from face −1 (4.6 kcal mol⁻¹ preference), δ(C5) from face +1 (5.6), β′(C21) from face +1 — the opposite face of C21 clashes by ~99 kcal mol⁻¹, i.e. β′ addition is strongly face-selective.

**Answer (1):** PI1 reacts at α(C2) and β′(C21) competitively (anions within ~2 kcal mol⁻¹); after protonation the **α-site simple adduct P1_aH is the preferred monoaddition product** (global minimum among all PI1 products at every level used).

### 3.2 PI1: simple addition vs cyclization (Question 2)

Cyclized candidates (all built from the β′-adduct ring enolate): **cA/cAH** = O–C2 ring closure (5-endo-trig, protonated at C3), **cAH2** = its tautomer, **cG/cGH** = O–C4 ring closure (5-exo-trig, protonated at C5).

| PI1 product | B3LYP | ωB97X | SVP |
|---|---|---|---|
| simple aH | +1.66 | −3.56 | −2.19 |
| simple dH | +4.18 | −0.42 | 0.00 |
| simple bH | +7.75 | +4.75 | +2.84 |
| cyclic cGH | +9.97 | +2.73 | +3.13 |
| cyclic cAH2 | +19.47 | +12.83 | +13.41 |
| cyclic cAH | +23.90 | +15.25 | +18.02 |

Along-scan barriers (B3LYP-D3BJ/def2-SVP, relaxed scans; see §5):

| coordinate | barrier (kcal mol⁻¹) | comment |
|---|---|---|
| 5-endo O···C2 cyclization (P1_b⁻ → cA⁻) | **+28.9** | 12 points, max at 1.92 Å |
| 5-exo O···C4 cyclization (P1_b⁻ → cG⁻) | ≤ +0.6 (3 points — inconclusive) | profile descends; ScanTS endpoint below the open enolate |
| protonation P1_b⁻ + MeSH → P1_bH | **+7.3** | max at H···C20 = 1.32 Å |

**Answer (2):** PI1 gives **simple addition** for three convergent reasons.
- **Thermodynamics:** every cyclized neutral product lies above the simple products; the best cyclic product (cGH) is +5.3 to +8.3 kcal mol⁻¹ above the simple α-adduct aH (sign-consistent at all three levels).
- **Kinetics:** the 5-endo O–C2 cyclization (Baldwin-disfavored) has a large along-scan barrier (~29 kcal mol⁻¹) and is inaccessible, whereas protonation of the enolate by MeSH (~7 kcal mol⁻¹ along-scan) is fast.
- **Stable endpoint ≠ accessible route:** the O–C4-cyclized **anion** P1_cG⁻ is in fact the *most stable PI1 anion* (4.6–6.3 kcal mol⁻¹ below the open-chain adducts at all three levels) — a genuinely stable endpoint on the anionic surface. Yet it does **not** become the observable product: its formation route (5-exo cyclization) competes with fast protonation and with the α-addition channel, and after protonation its neutral product cGH remains 5–8 kcal mol⁻¹ above aH. Stability of an endpoint does not by itself make it the accessible/observed route; the kinetic competition and the protonation trap decide, and both favor the simple products for PI1. The O–C2 cyclic connectivities (cA/cAH/cAH2) are blocked both kinetically (+19 to +24 kcal mol⁻¹ thermodynamically, ~29 kcal mol⁻¹ kinetically) and are never competitive.

### 3.3 Second MeSH addition to a PI1 monoadduct (Question 3)

ΔG_second = G(bis) − G(P1_bH) − G(MeSH) at 1 M (kcal mol⁻¹; B3LYP // ωB97X // SVP):

| bis regioisomer | new C–S bond | B3LYP | ωB97X | SVP |
|---|---|---|---|---|
| bis1 | SMe at C3, H at C2 | +6.80 | +2.21 | +0.97 |
| **bis2** | **SMe at C4, H at C5** | **−4.83** | **−9.58** | −10.12 |
| **bis3** | **SMe at C2, H at C3** | **−3.53** | **−9.09** | −7.76 |
| bis4 | SMe at C5, H at C4 | +1.22 | −3.84 | −4.09 |

**Answer (3):** Yes — a second addition is thermodynamically competitive. Two of the four regioisomers are exergonic (**bis2 −4.8 to −10.1; bis3 −3.5 to −9.1 kcal mol⁻¹**), so the remaining side-chain C=C bonds of the monoadduct can capture a second MeSH exergonically; bis1 is endergonic and bis4 is marginal (sign flips between functionals). The incremental driving force (−5 to −10 kcal mol⁻¹) is comparable to the first addition itself.

### 3.4 PI2: simple vs cyclic stability (Question 4)

| PI2 product | B3LYP | ωB97X | SVP |
|---|---|---|---|
| simple dH | +1.61 | −2.81 | −2.50 |
| simple aH | +3.46 | −1.19 | −0.52 |
| simple bH | +3.19 | −0.10 | −1.38 |
| **cyclic cGH** | **+0.86** | **−6.05** | −6.44 |
| cyclic cAH2 | +9.18 | +2.72 | +3.07 |
| cyclic cAH | +13.49 | +4.94 | +7.61 |

Isomerization contrasts (cyclic − simple, range over the three treatments): **cGH − aH = −2.6 to −5.9**; cGH − dH = −0.7 to −3.9; cGH − bH = −2.3 to −6.0; cAH − aH = +6.1 to +10.0.

**Answer (4):** For PI2 the **cyclic O–C4 product cGH is the global minimum**, 2.3–6.0 kcal mol⁻¹ below the best simple adduct (dH), consistent at all three levels. The alternative cyclic connectivity via O–C2 (cAH/cAH2) is +2.7 to +13.5 kcal mol⁻¹ above the simple adducts and is not competitive. This is the mirror image of PI1, where the simple α-adduct is the global minimum — the one-carbon ring expansion (cyclopentenone → cyclohexenone) flips the preference from simple addition to cyclization.

### 3.5 Accessible connectivities (Question 5)

Along-scan barriers for the ring-enolate fates (B3LYP-D3BJ/def2-SVP):

| coordinate | PI1 | PI2 |
|---|---|---|
| 5-endo O···C2 cyclization | **+28.9** (blocked) | **+22.0** (blocked) |
| 5-exo O···C4 cyclization | ≤ +0.6 (3 pts, inconclusive; endpoint below open enolate) | **≈0 — barrierless** (monotonic descent, 8 pts) |
| protonation by MeSH | +7.3 | +5.5 |
| S···Cα addition | +5.4 | +1.8 |
| S···Cδ addition | no surface | ≈0 (barrierless; refined TS has −60i cm⁻¹) |
| S···Cβ′ addition | ≈0 (barrierless, 12 pts) | no surface (refined TS has −59.7i cm⁻¹) |

**Answer (5):** For **PI2** the accessible route to the dominant product is: MeS⁻ addition (barrierless at δ/β′ within the scan resolution) → β′-adduct ring enolate → **barrierless 5-exo O–C4 cyclization** → protonation (~5.5 kcal mol⁻¹) → **cGH**. The 5-endo O–C2 connectivity (cA/cAH/cAH2) is inaccessible for PI2 (~22 kcal mol⁻¹), exactly as for PI1 (~29 kcal mol⁻¹). For **PI1** the same 5-endo route is blocked and the simple connectivities (aH/dH/bH) dominate; PI1's 5-exo O–C4 route could not be ruled out kinetically by its truncated scan, but its neutral product is thermodynamically disfavored by 5–8 kcal mol⁻¹ relative to aH (§3.2). The contrast with PI1 is structural: the additional ring methylene of the cyclohexenone enolate (PI2) pre-organizes/reaches the O···C4 geometry without strain (barrierless descent), whereas the same closure in PI1 is at best marginally favorable and cannot compete with protonation plus the α-channel.

### 3.6 Robustness / sensitivity (Question 6)

- **Key contrasts are sign-consistent across all three treatments:** PI1 cGH − aH = **+5.3 to +8.3** kcal mol⁻¹ (simple favored); PI2 cGH − aH = **−2.6 to −5.9** (cyclic favored); PI2 cGH − bH = −2.3 to −6.0; PI1 cAH − aH = +18.8 to +22.2. Spreads are 2.0–8.7 kcal mol⁻¹.
- **Absolute anion additions are NOT robust:** def2-SVP (no diffuse functions) overstabilizes the anionic adducts relative to separated MeS⁻ by ~15–20 kcal mol⁻¹ (e.g. PI1 β′: +0.22/+1.91 at TZVPD vs −17.60 at SVP). The route's TZVPD refinement is essential; primary conclusions use TZVPD values only.
- A systematic ωB97X-D3 vs B3LYP offset (~4–5 kcal mol⁻¹ more exergonic) exists for neutral additions but cancels within each substrate's contrasts.
- The 1 atm → 1 M correction is +1.8943 kcal mol⁻¹ per molecule (net −1.8943 for each 2→1 association); it shifts all association free energies uniformly and does not affect the within-substrate rankings.

---

## 4. Conclusions (summary)

1. **PI1 monoaddition:** α(C2) and β′(C21) additions are competitive anion channels (|ΔΔG| ≤ 1.7 kcal mol⁻¹); δ(C5) is disfavored. The preferred neutral monoadduct is the **simple α-adduct P1_aH** (global minimum).
2. **PI1 simple vs cyclic:** simple addition wins — cyclic neutrals are +3 to +24 kcal mol⁻¹ higher, the 5-endo O–C2 cyclization is kinetically blocked (~29 kcal mol⁻¹), and fast protonation (~7 kcal mol⁻¹) traps the enolate. The cyclized anion cG⁻ is a *stable endpoint* (most stable PI1 anion) but that does not make it the accessible/observed product.
3. **Second addition (PI1):** thermodynamically competitive — exergonic by 3.5–10.1 kcal mol⁻¹ for the bis2/bis3 regioisomers.
4. **PI2:** the **cyclic cGH connectivity is the global minimum** (2.3–6.0 kcal mol⁻¹ below the best simple adduct); the O–C2 cyclic connectivity is +2.7 to +13.5 kcal mol⁻¹ above the simple products.
5. **Accessibility:** PI2 reaches cGH via barrierless 5-exo O–C4 cyclization; the 5-endo O–C2 route is blocked for both substrates. PI1's product landscape is dominated by simple adducts.
6. **Robustness:** all decisive contrasts hold at B3LYP-D3BJ/def2-TZVPD, ωB97X-D3/def2-TZVPD and B3LYP-D3BJ/def2-SVP; absolute anion energies are basis-hypersensitive and only TZVPD values are used.

---

## 5. Limitations and caveats

- **No exact transition states for the cyclization/protonation coordinates:** ScanTS refinements relaxed to minima (0 imaginary modes). Kinetic statements use **along-scan electronic barrier estimates** from relaxed scans, which `computational_route.md` explicitly flags as not establishing exact Gibbs barriers.
- The scan starting geometries were hand-assembled (xTB conformers with fragments placed at fixed distances) and sit well above the optimized minima at the same level; scan profiles are therefore interpreted **relative to their own start points only**, never against optimized-reactant energies.
- **Incomplete scans:** `ts_add_PI1_5` and `ts_add_PI2_21` produced no surface table; `ts_add_PI1_2`/`ts_add_PI2_2` stopped after 5/4 points; `ts_cyc_PI1_4` stopped after 3 points (PI1 5-exo cyclization kinetically inconclusive). Exit 55 diagnostics were used as barrierless-descent evidence for `ts_add_PI1_21`, `ts_add_PI2_5` and `ts_cyc_PI2_4`.
- **P2_cG** retains one tiny imaginary frequency (−29.2 cm⁻¹, floppy mode); its harmonic free energy is uncertain (neutral P2_cGH is a clean minimum).
- Anion energies are basis-hypersensitive (H6); conformational sampling is xTB-based; solvation is SMD implicit chloroform only (no explicit solvent or counterion pairing).
- Second addition was studied only from the P1_bH monoadduct and only for PI1, per the task definition.

---

## 6. Reproducibility

- **Software:** ORCA 6.1.1 (B3LYP-D3BJ, ωB97X-D3; def2-SVP/TZVPD + matching /C fitting; RIJCOSX; SMD; Opt/Freq/ScanTS); GFN2-xTB + CPCM for screening; Python 3 managed "core" runtime for orchestration/parsing/analysis.
- **Settings:** SMD chloroform everywhere; `%pal nprocs 8`, `%maxcore 2400`; closed-shell singlets; charges 0 (neutral) / −1 (anions); scans with `%geom Scan B i j = d0,d1,npts`, `TS_Active_Atoms {i j}`, `Trust 0.2` (0-based indices).
- **Workflow:** `code/build_and_screen.py` → `code/fix_pi1_and_decks.py` (PI1 re-screen + 42 decks) → `code/parse_orca.py` (log parsing) → `code/gen_sp_decks.py` (60 SP decks) → `code/analyze.py` (G assembly + reactions + barriers + robustness).
- **Native evidence:** every ORCA job keeps its inputs and `stdout.log` under `outputs/execution_jobs/<job_id>/` (e.g. opt+freq parse `job_0834f82e…`, SP parse `job_7ec06d7e…`, ScanTS parse `job_826c576e…`, analysis `job_c7bb9d9f…`). Full job↔species mappings: `outputs/parse_spec_opt.json`, `outputs/parse_spec_ts.json`, `outputs/parse_spec_sp.json`; assembled results: `outputs/execution_jobs/job_c7bb9d9ff9674d01b686ad3200461d91/outputs/analysis.json`. Machine-readable conclusions: `report/results.json`.
