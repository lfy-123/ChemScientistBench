# Dye 2a — acid–base optical and NMR response: reproduction report

**Paper:** `paper_988bc12ae3768679` · **Machine-readable results:** `report/results.json`

## Research question

Which molecular changes explain the combined acid–base optical and NMR observations of dye 2a,
and what evidence distinguishes net changes in proton inventory from internal proton or bonding
rearrangements within the same inventory?

## Direct answer

The switch is driven primarily by **net proton-inventory changes** (phenol → phenolate, ultimately
the diphenolate), with a **bounded internal-rearrangement contribution** that is real for NMR but
insufficient for optics.

| Observation | Experiment | Computed (this work) | Residual |
|---|---|---|---|
| water λmax, pH 2 | 350 nm | **N0 (neutral azo) 358.8 nm**, f = 3.33 | +8.8 nm |
| water λmax, pH 14 | 440 nm | **A2 (diphenolate, C30H18N6O4²⁻) 404.8 nm**, f = 2.83 | −35.2 nm |
| water λmax (neutral, alt) | not supplied | A1 408.8 / K2 397.2 / P_beta 430.6 nm | — |
| DMSO ¹H, acid − neutral | +0.15 ppm | P_alpha +0.10, P_beta +0.04, P_carb +0.02 ppm | ≤0.13 ppm (weak but right sign) |
| DMSO ¹H, base − neutral | −0.70 ppm | **A2 −1.11 ppm (uniform, 4/4 H)**; A1 −0.56 ppm (2/4 H); K2 −0.74 ppm (4/4 H) | A2 −0.41; K2 +0.04 |

Key discriminators actually computed:

1. **Per-nucleus NMR fingerprint.** A1 (mono-deprotonation of the arm carrying H59/O58) shifts only
   its own arm (Δ(45,46) = −1.08, −1.16 ppm; Δ(55,56) = +0.03, −0.02 ppm; spread 1.20 ppm).
   A2 and K2 shift all four nearly equally (spreads 0.17 and 0.12 ppm). The single averaged
   experimental line is consistent with the *uniform* movers.
2. **Inventory-neutral optical ceiling.** K2, the best azo–hydrazone tautomer (H20, q = 0 unchanged),
   gives the largest no-exchange red shift (+38.4 nm, bright S1 f = 4.01) but still misses 440 nm by
   43 nm, and its SMD-water equilibrium population is 1.5×10⁻⁶ (ΔG = +7.94 kcal/mol vs N0).
   K1 is +15.8 nm with ΔG = +4.40 (population 6×10⁻⁴). **Within the tautomers computed, the
   principal switch cannot be produced without net proton loss.** (This bounds only K1/K2; other
   inventory-neutral microspecies were not tested.)
3. **Balanced proton thermodynamics** (H⁺(aq) ≡ H3O⁺ − H2O, wB97X-D3/def2-SVP SMD water, 298.15 K):
   * N0 + H2O → A1 + H3O⁺: ΔG = **+32.8** kcal/mol (pKa_eq 24.0; method-inflated absolute scale)
   * A1 + H2O → A2 + H3O⁺: ΔG = **+34.4** (ΔpKa +1.2 — second ionization not suppressed)
   * N0 + H3O⁺ → P_beta/P_alpha/P_carb + H2O: ΔG = **−6.6 / −9.58 / +4.93**
   * N0 → K1/K2 (no proton exchange): ΔG = **+4.40 / +7.94**; 2 N0 → A1 + P_beta: +26.2
4. **Excited-state charge-flow signature** (UPOP unrelaxed TD-DFT, fragment sums; NTO 136a→137a
   weight 0.60–0.91 in all species — one ππ* band throughout):
   N0 symmetric (±0.04 e); A1 core → deprotonated phenolate side (+0.13/−0.13 e);
   P_beta into the protonated azo N33 (−0.23 e, push–pull); K2 phenol rings → imine Ns (−0.12/+0.08 e).
   A single matched peak cannot fix the site; the patterns separate.
5. **Acid strand tension (retained).** Computed azo-N protonation is exergonic yet the cation bands
   (406–431 nm) are incompatible with the 350 nm acid band; the near-neutral P-family NMR shifts
   (+0.02…+0.10) match the observed +0.15 only weakly. The acid solution keeps a neutral-like
   chromophore; the model overestimates aqueous azo basicity, or pH 2 leaves most dye unprotonated.

## Candidate set and bookkeeping

All eight species are built from the mapped parent (ids 1–60, heavy skeleton C30N6O4 preserved,
**274 electrons and closed-shell singlet everywhere** — isoelectronic design):

| id | edit (relative to C30H20N6O4) | q | note |
|---|---|---|---|
| N0 | none | 0 | azo form |
| A1 | −H59 (O58 arm) | −1 | mono-phenolate |
| A2 | −H59 −H60 | −2 | diphenolate |
| P_beta | +H61 on N36 | +1 | azo-N protonated (arm 2) |
| P_alpha | +H61 on N33 | +1 | azo-N protonated (arm 2, core side) |
| P_carb | +H61 on O10 | +1 | carbonyl protonated |
| K1 | H60: O57 → N34 | 0 | mono azo–hydrazone, **inventory unchanged** |
| K2 | H60→N34, H59→N33 | 0 | bis hydrazone, **inventory unchanged** |

Geometry validation (managed analysis jobs): after SMD-water DFT optimization, proton placement was
re-verified from every final geometry — K1/K2 show N–H 1.022 Å with the phenolic O–H broken
(O57···H60 6.13 Å), P_beta/P_alpha keep H61 on azo N (1.033/1.030 Å) with both phenols intact,
P_carb keeps H61–O10 0.975 Å; azo N=N stretches 1.242→1.295 Å upon hydrazone formation.
Frequency strand: N0, A1, K1, K2 are true minima (0 imaginary); A2/P_beta/P_alpha/P_carb each carry
one very soft mode (−2.45, −6.79, −10.22, −9.65 cm⁻¹; flat coordinates, treated as converged).

## Method and action sequence

Conventions fixed in `computational_route.md` and applied uniformly:

* **Geometries:** GFN2-xTB (ALPB water / GBSA DMSO, tight; seeded ±0.08 Å out-of-plane z-noise to
  escape the exactly-planar 2D start) → wB97X-D3/def2-SVP SMD-water Opt+Freq via the
  `optimize_geometry` Action (orca backend) and native ORCA jobs. Water strand uses the SMD-water
  geometries; the NMR strand uses GBSA-DMSO geometries (separate context, one consistent chain).
* **Optics:** linear-response TD-DFT (12 roots, singlets, DoNTO) in **SMD Water with the ORCA
  nonequilibrium (LR-CPCM) solvation convention** for vertical excitations — the single solvent-
  response convention for all 8 species; energies in eV and nm, fosc, NTO composition from stdout.
* **NMR:** GIAO ¹H, wB97X-D3/def2-SVP, **SMD DMSO**, one fixed TMS anchor = SiH4
  (σ_iso = 28.295 ppm, 4 equivalent H), δ = σ_TMS − σ_sample, no per-species refit.
  Averaging convention: the reported experimental "aromatic protons adjacent to the phenolic
  groups" line is compared to the **mean over the four mapped ortho protons (ids 45, 46, 55, 56)**;
  per-proton values reported for the fingerprint test. Atom-order rule: XYZ file order = parent ids
  with removed H omitted and added H last ⇒ ORCA nucleus index + 1 = parent atom id for all mapped H.
* **Thermodynamics:** balanced aqueous proton via explicit **H3O⁺ − H2O** (both optimized and
  frequency-characterized in SMD water, both true minima); G = printed "Final Gibbs free energy".
* **Execution:** all computation through managed jobs (`submit_native_job`, `execute_action`/
  `submit_action_batch_async`, `submit_analysis_program`). Absolute δ offset (−3.10 ppm at N0) is
  reported; only differences vs N0 at one anchor are used for discrimination.

Run sequence (95 managed jobs total, all terminal): candidate build → xTB water opt ×8 →
identity check ×1 → ORCA water opt ×8 (after the charge-grouping revision) → water-geometry check ×1 →
xTB DMSO opt ×8 → GIAO ×9 (incl. corrected TMS) → TD-DFT ×8 → UPOP ×8 → Freq ×10 →
final consolidated analysis ×2 (first failed on a parser bug, second succeeded).

## Intermediate and final quantities (selected)

Full tables in `outputs/final_analysis.json` (sha256 recorded in results.json),
`outputs/tddft_transitions.json`, `outputs/water_geom_check.json`, `outputs/xtb_check.json`.

Per-species ¹H δ (ppm) for ids 45/46/55/56 → mean → Δ vs N0:
N0 3.52/3.89/3.52/3.89 → 3.70 → 0 · A1 2.44/2.72/3.55/3.87 → 3.15 → −0.56 ·
A2 2.49/2.69/2.49/2.69 → 2.59 → −1.11 · P_beta 3.71/3.83/3.48/3.94 → 3.74 → +0.04 ·
P_alpha 3.83/3.97/3.49/3.92 → 3.80 → +0.10 · P_carb 3.50/3.97/3.53/3.91 → 3.73 → +0.02 ·
K1 3.50/3.89/3.04/2.92 → 3.34 → −0.37 · K2 3.03/2.91/3.02/2.91 → 2.97 → −0.74.
(K1 is the only arm-1-selective mover: its Δ(55,56) = −0.49/−0.97 ppm; A1 is arm-2-selective.)

Dominant bands (SMD water): N0 358.8 nm (S4, f 3.33; S1–S3 nearly dark, f ≤ 5×10⁻⁴),
A1 408.8 (1.70), A2 404.8 (2.83), P_beta 430.6 (2.29), P_alpha 406.4 (2.14), P_carb 373.4 (2.39),
K1 374.6 (2.04), K2 397.2 (4.01, bright S1). HOMO/LUMO = 136a/137a throughout.

Gibbs free energies, SMD water (Eh): N0 −1782.457069 · A1 −1781.989870 · A2 −1781.520162 ·
P_beta −1782.882563 · P_alpha −1782.887275 · P_carb −1782.864148 · K1 −1782.450062 ·
K2 −1782.444416 · H2O −76.346238 · H3O⁺ −76.761172.

## Species assignments (joint optical + NMR)

* **Base (pH 14 / DMSO base):** diphenolate **A2** — the only computed species combining a large
  red shift (+46 nm, 405 nm) with a uniform four-proton upfield move (−1.11 ppm). Retained mismatch:
  35 nm under-shift vs 440 nm.
* **Acid (pH 2 / DMSO acid):** predominantly the **neutral azo chromophore (N0)**: 350 nm ≈ N0
  358.8 nm (8.8 nm); small downfield NMR change is in the direction of the N-protonated cations but
  under-predicted (+0.02…+0.10 vs +0.15 ppm). A minor, optically-invisible cation population is
  consistent with both strands (bands 406–431 nm would be visible if dominant). **Unresolved:**
  which site actually carries the acid proton; the model's exergonic azo-N protonation conflicts
  with the near-neutral acid spectrum.
* **Neutral (DMSO):** N0, with the caveat that a hydrazone component cannot be excluded in DMSO:
  K2 alone reproduces the *base-condition NMR mean shift* (−0.74 vs −0.70 ppm) without any proton
  exchange, while failing the water optics (397 nm ≠ 440 nm). Water optics and DMSO NMR are treated
  as distinct contexts and need not share one dominant microspecies.

## Limitations (full list in results.json)

No experimental error bars; no neutral-water λmax; −3.10 ppm GIAO absolute offset; method-inflated
absolute pKa (32.8 kcal/mol for the first ionization; only relative orderings used); vertical
LR-TD-DFT under-shifts the base band ~35 nm; single-conformer sampling; continuum-only solvation;
one soft imaginary mode on 4 species; tautomer screen limited to K1/K2; Mulliken/UPOP partition
sensitivity; unrelaxed excited densities.

## Failure report

All failed attempts are superseded and excluded from conclusions: the mixed-charge batch
preflight rejection (3 cancelled children — never resubmitted without per-charge grouping),
the invalid SiH8 TMS run (replaced by the corrected anchor), eight native pre-rejections
(keyword/resource mismatches, seconds-long exits), and the first final-analysis program
(graph-splitting bug; resubmitted as `final-analysis-2`, which succeeded). See
`results.json:failure_report` for job ids.

## Artifacts

115 workspace-relative artifacts with sha256 digests in `report/results.json` — candidate and
optimized geometries, input decks, all ORCA/xTB stdout logs, managed-analysis outputs
(`final_analysis.json`, verification JSONs), and the analysis programs (`code/build_candidates.py`,
`code/check_xtb_opt.py`, `code/check_water_geom.py`, `code/final_analysis.py`).
