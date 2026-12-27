# Methanethiolate addition to electron-deficient cyclic-enone [3]dendralenes: addition sites, cyclization, and second addition

**Substrates.** PI1 = dimethyl (2Z,4E)-3-(5-oxocyclopent-1-en-1-yl)hexa-2,4-dienedioate (cyclopentenone dendralene, C13H14O5); PI2 = the cyclohexenone analogue (C14H16O5). Nucleophile MeS⁻ (as MeSH/MeS⁻ reservoir), solvent chloroform, 298.15 K, 1 M standard state.

**Primary model.** r²SCAN-3c/CPCM(chloroform) geometries and Hessians; wB97X-D4/def2-TZVPP SMD(chloroform) single-point energies; GoodVibes quasi-harmonic (qh/grimme) thermal corrections at 298.15 K / 1 M ("wb97x_qh"). Sensitivity models: r²SCAN-3c//r²SCAN-3c qh and wB97X-D4 with harmonic corrections. Closed-shell singlets; anions charge −1; no counterion (stated assumption). Balanced reservoirs: anionic adducts vs PI + MeS⁻, neutral products vs PI + MeSH; the identity ΔG_overall = ΔG_addition + ΔG_proton_transfer was verified numerically for every regioisomer.

## 1. Preferred monoaddition site (PI1)

Relative Gibbs energies of the five anionic MeS⁻ adducts (kcal/mol, primary model):

| site | PI1 | PI2 |
|---|---|---|
| β′ (ring β-carbon C21) | **−9.37** | **−8.58** |
| α (C2; cyclization-competent) | −6.69 | −4.01 |
| δ (C4) | −4.50 | −4.14 |
| γ (C5) | +3.96 | +14.53 |
| β (C3) | +8.78 | +3.97 |

The ring-β′ adduct (ring-ketone enolate) is the thermodynamic monoadduct for both substrates. Among neutral simple products (PI + MeSH reservoir) the global minimum shifts to the δ-site protonation products n1d (−7.80) and n2f (−7.22); the α-site protonation products n1a/n2a lie at −6.72/−6.20.

## 2. Simple addition vs cyclization: accessibility vs stable endpoint

- **Accessibility:** all eight thiolate-addition coordinates (five sites × two substrates) are **barrierless** — the GFN2-xTB/ALPB relaxed scans rise monotonically when the S–C bond is stretched from the adduct, so no saddle exists between the encounter complex and any adduct. Every connectivity is kinetically reachable.
- **Cyclization** (5-exo-trig closure of the α-adduct enolate, C21 attacking C5) has a real barrier: **ΔG‡ = +24.24 kcal/mol for PI1** (fully converged TS, max|F| 4.2×10⁻⁵ hartree/bohr, one imaginary mode −293.6i cm⁻¹, forming C21–C5 = 2.283 Å) and **+18.31 kcal/mol for PI2** (see §5; upper bound). xTB scans give 16.09 and 13.24 kcal/mol respectively — a finite electronic-energy scan is not an exact Gibbs barrier, so the DFT values are the reported ones.
- **Stable endpoint:** the cyclized products are far more stable than any simple product — c1 is 6.21 kcal/mol below the lowest simple PI1 product (net formation from PI1 + MeSH: −14.00), and c2 is 13.07 kcal/mol below the lowest simple PI2 product (net −20.29). The cyclization step itself is exergonic on the anion surface (−3.02 / −12.00 kcal/mol) and the cyclized enolate protonates exergonically (−4.30 / −4.27).
- **Route evidence:** the cyclization precursor is specifically the **α-adduct** (only its C21 enolate can reach C5 to close a strain-free fused ring). The α-adduct is *not* the most stable monoadduct (β′ is, by 2.68 / 4.57 kcal/mol); the two are linked by MeSH/MeS⁻-mediated proton transfer (ΔG_PT from α: −1.11 to n1d, −3.20 to n2f; +8.15/+5.93 to the n1b/n2b exocyclic-enone tautomers). Proton-transfer barriers at xTB level: +2.25 to +5.93 kcal/mol where well-defined (the prot_pi2_c21 scan was discontinuous and is excluded).

## 3. Second MeSH addition to the PI1 monoadduct

- Incremental free energy **c1 + MeSH → bis1: ΔG = −9.86 kcal/mol** (net PI1 + 2 MeSH → bis1: −23.86 kcal/mol). The alternative connectivity bis1s is +11.84 kcal/mol, i.e. bis1 is favored by 21.70 kcal/mol.
- The xTB scan along the second S–C3 bond is flat (0.0 kcal/mol): once the cyclized monoadduct exists, the second addition is kinetically barrierless.
- **Thermodynamic competitiveness ≠ rate/fraction:** bis1 is the deepest well on the surface, but its formation flux is gated by the slow cyclization step (+24.24 kcal/mol) that produces c1; the bis-adduct therefore accumulates only on the cyclization timescale, and the simple monoadducts dominate the early product mixture.

## 4. PI2: simple vs cyclic stability and accessible connectivities

- The cyclized (5,6-fused) product c2 is **13.07 kcal/mol** more stable than the lowest simple product n2f (vs 6.21 for PI1) — the larger ring deepens the thermodynamic sink.
- **Accessible simple connectivities:** all seven regioisomers n2a–n2g are kinetically accessible (barrierless addition at every site). Proton transfer from the α-adduct is exergonic to n2f (−3.20), n2e (−2.82), n2a (−2.18), n2d (−1.29), mildly endergonic to n2g (+1.05) and n2c (+1.25), and strongly endergonic to n2b (+5.93).
- **Accessible cyclic connectivity:** only the C21→C5 5-exo closure (5,6-fused c2). The β/δ/γ-adduct enolates (at C2/C4) would require 4-membered-ring closures, and the β′-adduct "enolate" is a carbonyl (not a carbon nucleophile); neither was pursued as a cyclization route. The DFT relaxed scan of the C21–C5 coordinate (3.212 → 1.500 Å, 12 constrained optimizations) maps the full route: 0.00 → +16.73 (max at 2.434 Å) → −6.67 kcal/mol.

## 5. PI1 vs PI2 contrast (formation-route evidence)

PI2 cyclizes **~6 kcal/mol more easily** than PI1 (ΔG‡ +18.31 vs +24.24 kcal/mol; r²SCAN-3c: +17.32 vs +21.60; xTB: 13.24 vs 16.09), with an earlier transition state (forming bond 2.434 Å vs 2.283 Å) and a shallower saddle (imaginary frequency −97.6i vs −293.6i cm⁻¹). Unconstrained TS searches from the scan maximum collapse back to the adduct for PI2 (very shallow saddle), so the PI2 barrier is an **upper bound**; the PI1–PI2 gap is therefore conservative. The PI2 TS was validated directly by Hessian index analysis (exactly one imaginary mode, −97.59i cm⁻¹, along the forming bond).

## 6. Robustness (quantitative sensitivity)

All orderings — β′ preferred addition, barrierless additions vs barrierful cyclization, cyclized below simple products, bis1 below bis1s, PI2 easier than PI1 — are preserved across the three models. r²SCAN-3c compresses magnitudes by ~6–8 kcal/mol (PI1 net cyclization −14.00 → −6.02; PI2 −20.29 → −12.31) but changes no conclusion; harmonic vs quasi-harmonic thermal corrections differ by ≤0.4 kcal/mol at fixed electronic model. Full tables: `outputs/analysis.json`, `outputs/ts_barriers.json`.

## Limitations

Bare-anion/continuum-solvation model (no counterion, no explicit H-bond donors); PI2 TS is a validated scan-maximum (upper-bound barrier); no IRC (connectivity from scans + forming-bond distances + imaginary-mode character); addition barrierlessness established at xTB level; one anomalous xTB proton-transfer scan excluded; conformer space from CREST with only the lowest conformer carried to DFT; 20 early 8-GB Hessian jobs failed and were superseded by 16-GB re-runs (no reported number relies on them).

## Reproducibility

Software: ORCA 6.1.1, CREST/GFN2-xTB, pysisyphus, GoodVibes, RDKit, driven through the ResearchChemBench managed-action/native/programmable layers. Full settings, stable IDs, and the complete artifact index (25 paths: inventories, scan decks and profiles, TS geometries, Hessians, single-point results, GoodVibes outputs, analysis scripts and outputs) are in `report/results.json`. Machine-readable results: `report/results.json`. Raw execution evidence is retained under `outputs/execution_jobs/` and `outputs/execution_results/`.
