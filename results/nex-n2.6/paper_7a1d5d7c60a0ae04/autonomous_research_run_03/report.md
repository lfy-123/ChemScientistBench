# Computational account of catalyst- and ring-size-dependent cis/trans selectivity in reductive cycloetherification

**Systems.** Oxocarbenium ions **D4** (2,5-diphenyl-tetrahydrofuran-derived, 32 atoms) and **D5** (2,6-diphenyl-tetrahydropyran-derived, 35 atoms) reduced by chiral-anion borohydrides generated from triarylboranes **A** = B(C₆F₅)₃, **B** = B(C₆F₅)₂(C₆H₃Cl₂), **C** = B(C₆HF₄)₂(C₆H₃Cl₂). The elementary step studied is hydride delivery, [oxocarbenium]⁺ + [HBAr₃]⁻ → cyclic ether + BAr₃. *cis* product = hydride delivered to the face **opposite** the C5-phenyl; *trans* = same face.

**Experimental anchors.** D4+A: 94% yield, 10:1 cis:trans (80 °C, CPME). D4+B: 31%, 20:1. D5+A: 84%, >20:1. K4 screen (50 °C, DIPE): A 66%/6:1, B 48%/11:1, C 30%/11:1 (ether yields 31%/2%/<1%, furan major by-product for B/C).

**Level of theory.** B3LYP-D3BJ/def2-SVP (RIJCOSX, gas phase) geometry optimization + harmonic frequencies (OptTS with GFN2-xTB initial Hessian for TSs) ‖ wB97X-D3/def2-TZVP CPCM(ε = 4.76) single points ‖ GoodVibes 4.3.0 qRRHO thermochemistry (freq scale 0.99, ZPE scale 0.98, 100 cm⁻¹ cutoffs, 1 mol/L standard state) at 298.15 / 323.15 / 353.15 K. Final free energy: G(T) = E_SP(wB97X-D3/CPCM) + [G_qRRHO(T) − E_B3LYP]; H⁻ corrected analytically (Sackur–Tetrode, 1 M).

---

## 1. R1 — Affinity, activation, and endpoint conversion (K4 screen)

**Definitions.**
- *Affinity* — hydride affinity of the borohydride, **HA = G[BHAr₃]⁻ − G[BAr₃] − G[H⁻]** (more negative = stronger donor). This is a property of the catalyst pair only.
- *Activation* — hydride-delivery barrier from separated ions, **ΔG_act,sep = G(TS) − G(oxocarbenium) − G[BHAr₃]⁻**, for the productive cis channel.
- *Endpoint conversion* — thermodynamic drive of product formation, **ΔG_ht = G(ether) + G(BAr₃) − G(oxocarbenium) − G[BHAr₃]⁻**.

**Affinity (kcal/mol):**

| Catalyst | 298 K | 323 K | 353 K | K4 conversion |
|---|---|---|---|---|
| A | −67.05 | −66.58 | **−66.02** | 66% |
| B | −59.28 | −58.77 | **−58.17** | 48% |
| C | −57.89 | −57.36 | **−56.73** | 30% |

**Activation (ΔG_act,sep, cis channel, kcal/mol):**

| System | 323 K | 353 K | note |
|---|---|---|---|
| D4·A | −2.23 | **−0.76** | reactant-like saddle — **barrierless** cis channel |
| D4·B | 0.57 | **2.10** | genuine transfer TS |
| D4·C | (9.49) | **(10.90)** | cis saddle is reactant-like; no transfer TS located |
| D5·A | 1.02 | **2.52** | early transfer TS |

**Endpoint (ΔG_ht, 353 K):** −24.73 to −34.83 kcal/mol for **all** (substrate, catalyst, diastereomer) combinations — every channel is strongly exergonic.

**Account.** The three catalysts differ by ~9–10 kcal/mol in hydride affinity (A ≫ B > C), and this orders the cis delivery barrier A (< 0) < B (2.1) < C (≥ contact-pair-mediated; its located cis saddle at 10.9 is reactant-like, so the true cis channel is effectively barrierless from the contact pair while the trans transfer barrier is 9.26). Because every hydride-transfer product well is 25–35 kcal/mol deep (ΔG_ht ≪ 0), the reaction is irreversible and the K4 conversion ordering **A 66% > B 48% > C 30%** is a kinetic consequence of affinity → activation, not of endpoint thermodynamics. The same logic explains the D4/D5 screen: A delivers hydride fastest (94% yield on D4), and the small extra cis barrier for D5 (2.52 kcal/mol) is consistent with the slightly lower 84% yield.

## 2. R2 — Why D4 is cis-enriched with A and B: formation vs product stability

**Formation (TS) term.** Same-face (trans) delivery forces the borohydride against the C5-phenyl shield:

| System | ΔG_act(cis) | ΔG_act(trans) | ΔΔG_act | kinetic cis:trans (353 K) | observed |
|---|---|---|---|---|---|
| D4·A | ≤ 0 (barrierless) | 36.09 | 36.85 | "cis-only" limit | 10:1 |
| D4·B | 2.10 | 5.51 | **3.41** | **~129:1** | 20:1 |

(323 K: B gives 3.94 − 0.57 = 3.38 kcal/mol → ~192:1.)

**Independent product-stability term.** ΔG_iso = G(cis product complex) − G(trans product complex) = **+0.81 kcal/mol at 353 K** (+0.75/+0.78 at 298/323 K): the *trans*-THF product complex is slightly **more** stable.

**Interpretation.** Formation kinetics and product thermodynamics **disagree in sign** for D4. Since product equilibration would favor *trans* (ΔG_iso > 0), the observed cis excess (10:1, 20:1) must be **kinetic**: hydride delivery to the face opposite the C5-phenyl has the lower TS for both catalysts. The model reproduces the direction and magnitude class (cis ≫ trans) but overestimates the ratio (~129:1 vs 20:1 for B), as expected for a gas-phase/implicit-solvent cluster without explicit solvation and ion-pair dynamics. For A the cis channel is barrierless — selectivity is encounter-controlled, and the computed +36 kcal/mol trans barrier should be read as "trans effectively inaccessible within this cluster model", not as a literal ratio.

## 3. R3 — Effect of the A → B substitution on D4 discrimination

- **Affinity:** HA drops by **7.85 kcal/mol** (−66.02 → −58.17 at 353 K).
- **Activation:** the cis delivery barrier rises from the barrierless limit to **+2.10 kcal/mol** (353 K; +0.57 at 323 K) — the direct molecular cause of the conversion drop (94% → 31% on D4; 66% → 48% in K4).
- **Discrimination:** computed cis:trans changes from the "cis-only limit" (A: trans TS at +36.09) to a finite **~129:1** (B: ΔΔG_act = 3.41 kcal/mol). Both catalysts are strongly cis-selective; B trades activity for a *computed* trans channel that is still heavily penalized (5.51 vs 36.09 kcal/mol).

**Strength/robustness.** The *activity* change is robust: 2.1 kcal/mol (barrier) and 7.9 kcal/mol (affinity) are far outside the ~1–2 kcal/mol protocol error and match the large yield changes. The *selectivity* contrast is **not robust**: the experiments differ only by a factor ~2 (10:1 → 20:1 on D4; 6:1 → 11:1 in K4, i.e. ~0.9 kcal/mol), while the model places both catalysts at/above ~129:1 and cannot rank them. The honest statement is: **both catalysts are predicted (and observed) to be strongly cis-selective; the model reproduces the sign but not the small magnitude difference of the A/B selectivity contrast.**

## 4. R4 — Ring-size effect D4 → D5 (catalyst A fixed)

**Formation.**

| | ΔG_act(cis) | ΔG_act(trans) | ΔΔG_act | kinetic cis:trans (353 K) | yield |
|---|---|---|---|---|---|
| D4·A | ≤ 0 (barrierless) | 36.09 | — (limit) | cis-only | 94% |
| D5·A | 2.52 (early TS) | 8.45 | **5.93** | **~4700:1** | 84% |

Ring expansion makes the cis channel a real (early, d(C2–H) = 2.049 Å) barrier and **lowers the trans barrier dramatically** (36.09 → 8.45 kcal/mol): the six-membered oxocarbenium presents a more accessible trans face to the borohydride. Formation is therefore slower for D5 (consistent with 84% vs 94% yield) but remains strongly cis-selective.

**Product stability — sign flip with ring size.**

| | ΔG_iso (298 K) | ΔG_iso (353 K) | preference |
|---|---|---|---|
| D4 → THF | +0.75 | **+0.81** | trans slightly more stable |
| D5 → THP | −2.07 | **−1.93** | **cis more stable** |

**Physical origin.** In the six-membered **THP chair**, the cis-2,6-diphenyl product can place **both phenyl groups equatorial** (diequatorial), a clearly favored geometry; in the five-membered **THF ring** the cis-2,5 arrangement forces one phenyl into a pseudo-axial/poor environment, so the trans-THF product is slightly more stable. Consequently:
- **D4:** kinetics favors cis, thermodynamics slightly favors trans → selectivity is purely kinetic, eroded a little by the small trans product stability.
- **D5:** kinetics **and** thermodynamics both favor cis → reinforced cis selectivity (>20:1 observed).

## 5. Transition-state validity audit

| Stationary point | d(C2–H) Å | d(B–H) Å | ν_im (cm⁻¹) | classification |
|---|---|---|---|---|
| TS_D4A_cis | 2.276 | 1.245 | −25.3 | reactant-like saddle → cis channel **barrierless** |
| TS_D4A_trans | 1.805 | 1.284 | — | transfer TS |
| TS_D4B_cis | 1.821 | 1.285 | — | transfer TS |
| TS_D4B_trans | 1.888 | 1.311 | — | transfer TS |
| TS_D4C_cis | 2.755 | 1.221 | −307 | reactant-like saddle → cis channel barrierless from pair |
| TS_D4C_trans | 1.845 | 1.327 | — | transfer TS |
| TS_D5A_cis | 2.049 | 1.243 | −28.8 | early transfer TS |
| TS_D5A_trans | 1.804 | 1.303 | — | transfer TS |

P_D5A_cis relaxed to product (d(C2–H) = 1.106 Å) — no independent cis contact-pair reference for D5·A. Contact-pair barriers (ΔG_act,contact) are reported in `thermo_metrics.json` as secondary metrics; the trans pairs of D4·B/D4·C are dissociated (d(C2–H) 2.6–3.4 Å) and their contact references are geometry-sensitive.

## 6. Key limitations

1. Gas-phase structures + implicit CPCM(ε = 4.76) single points; no explicit solvent/base/counterion. Absolute selectivity ratios are overestimated (129:1 vs 20:1 observed for D4·B; "barrierless" vs 10:1 for D4·A).
2. cis channels of A and C have no located transfer TS (reactant-like saddles); their ratios are limiting values and the +36 kcal/mol trans barrier for A is likely overstated.
3. Single-conformer treatment per species; conformational ensembles and ion-pair speciation are outside the cluster model.
4. The two experimental condition sets (80 °C CPME; 50 °C DIPE) are bracketed at 353/323 K, but solvent-specific effects (e.g. DIPE/furan side products) are not modeled.
5. Factor-~2 selectivity differences between catalysts (~0.9 kcal/mol) are within the protocol error and are not resolved.

## 7. Reproducibility

- Full numeric record: `outputs/execution_jobs/job_bcb6a63a668a46fdadd90940226355bb/outputs/analysis/thermo_metrics.json` (final free energies G(T) for all 35 species at 3 temperatures + all metrics + TS classifications).
- Single-point energies: `outputs/execution_jobs/job_05fb8171f9c04a46a1eccf9bbe9c94d4/outputs/analysis/sp_energies.json` (35 species, mapped to ORCA jobs in `outputs/sp_index.json`).
- GoodVibes thermochemistry: batch results at 298/323/353 K (`job_f514162b…`, `job_37c8d9a3…`, `job_59999459…/result.json`) plus TS_D4A_cis singles (`job_6b6a1277…`, `job_c68e9439…`, `job_1d649b38…/result.json`).
- Pipeline scripts under `code/` (`analyze_xtb_relax.py`, `gen_ts_pair_inputs.py`, `check_opt_geoms.py`, `extract_sps.py`, `thermo_metrics_final.py`); optimized geometries under `outputs/optimized/`, `outputs/pairs/`, `outputs/ts_guesses/`.
- Software: ORCA 6.1.1, xtb (GFN2), GoodVibes 4.3.0, Python 3 (managed "core" runtime). All work ran through the managed job layers; per-job logs retained under `outputs/execution_jobs/`.
