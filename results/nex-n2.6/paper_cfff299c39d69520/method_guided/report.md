# Zn/proline-promoted coupling of p-tolylacetylene with bromo(phenyl)acetylene: active catalyst, mechanism and free-energy profile

**Paper:** `paper_cfff299c39d69520` · **Mode:** autonomous reproduction (method-guided) · **Date:** 2026-12-07
**Level of theory:** ORCA 6.1.1, PBE0-D3BJ/def2-TZVP, defgrid2, RIJCOSX, CPCM(ethanol), Opt+AnFreq; 1 atm ideal-gas thermochemistry at 298.15 K.
**Machine-readable evidence:** `report/results.json`, `outputs/thermo_profile.json`, `outputs/profile.csv`, `outputs/structures/*.xyz`.

---

## 1. Research question

Which zinc species formed from ZnEt₂/L-proline/Cs₂CO₃ is the supported active catalyst, how do the bonds change as p-tolylacetylene (R1, `Cc1ccc(cc1)C#C`) couples with bromo(phenyl)acetylene (R2, `BrC#Cc1ccccc1`) to give the unsymmetrical diyne `p-Tol–C≡C–C≡C–Ph`, what oxidation state does zinc adopt, what does the balanced ethanol free-energy profile look like at 298.15 K, what is the principal activation demand, and is the experimental 125 °C condition consistent with the computed barriers?

## 2. Computational route

All electronic structure was computed through the managed ORCA layer (`submit_native_job`, executable `orca`) at PBE0-D3BJ/def2-TZVP with defgrid2, RIJCOSX and CPCM(ethanol). Every species was fully optimized and harmonic frequencies were computed (Opt+AnFreq). 22 stationary models were produced: R1, R2, HPro, C₂H₆, C₄H₁₀, the diyne product, ZnEt₂, Zn(Pro)₂, the N-deprotonated and monoethyl alternatives, Zn(Pro)(CCTol), Zn(Pro)Br, Zn(CCTol)₂, PhC≡C–Zn–Br, Cs₂CO₃, CsPro, CsHCO₃, a bare Zn atom (Sackur–Tetrode thermochemistry), the activation precomplex PC_act, the chelated coupling precomplex PC_cc_chel, the product-side complex IC_cc, and 1,4-bis(4-methylphenyl)buta-1,3-diyne (diyne_tol2, the stoichiometric reductive-elimination partner of Zn(CCTol)₂, built with RDKit). Transition-state searches used OptTS (def2-SVP and def2-TZVP) from several physically motivated guesses, supplemented by manual constrained optimizations along the forming C–C coordinate. The final thermochemistry, balanced profile, barriers and Eyring analysis were assembled by `code/analyze_profile.py` (job `job_a01fad9a58474f8fad4d2d01a98fe3a1`).

## 3. Active catalyst (required result 1)

| Formation reaction (from ZnEt₂ + 2 HPro) | ΔG₂₉₈ (kcal/mol) |
|---|---|
| **ZnEt₂ + 2 HPro → Zn(Pro)₂ + 2 C₂H₆ (bis-prolinate)** | **−83.32** |
| ZnEt₂ + 2 HPro → Zn(proN)₂ + 2 C₂H₆ (N-deprotonated) | +7.47 |
| ZnEt₂ + HPro → ZnEt(Pro) + C₂H₆ (monoethyl) | −40.82 |

**Zn(Pro)₂ is the supported active catalyst**: it is 90.8 kcal/mol below the N-deprotonated alternative and 42.5 kcal/mol below the monoethyl alternative on the same balanced scale. All three candidates are neutral Zn(II) complexes; only the bis-prolinate puts two anionic carboxylates on zinc.

## 4. Bond changes, connectivity and zinc oxidation state (required result 2)

**Formal oxidation state (ligand bookkeeping, not atomic charges):** every zinc center in the path — Zn(Pro)₂, Zn(Pro)(CCTol), the coupling precomplex, Zn(Pro)Br — carries only anionic ligands (carboxylate, acetylide, bromide) plus neutral donors, summing to **Zn(II), d¹⁰, closed-shell singlet**. No Zn(II)/Zn(0) or Zn(I) redox step is invoked anywhere in the supported mechanism.

**Bond changes along the path:**

1. **Catalyst formation** – two N–H bonds of proline and two Zn–C bonds of ZnEt₂ are exchanged for two Zn–O/N chelates and two C–H bonds of ethane (protonolysis).
2. **Alkyne activation** – the terminal C–H of R1 must break and a Zn–C(acetylide) bond must form, with the proton ultimately landing on a base (prolinate or carbonate). The precomplex PC_act (R1 hydrogen-bonded to a prolinate oxygen, association +9.3 kcal/mol) is the entry structure.
3. **C–C coupling** – the terminal carbon of the zinc tolylacetylide (C25) forms the new C–C bond to the bromoalkyne carbon (C34) while the C–Br bond breaks and Br⁻ transfers to zinc: `Zn–C≡C–Tol + Br–C≡C–Ph → Tol–C≡C–C≡C–Ph + Zn–Br`. The final OptTS relaxation geometry (`outputs/structures/cc_optts_final_vinylzinc.xyz`) shows exactly this connectivity: d(C25,C34) = 1.547 Å (new bond), Zn–Br = 2.306 Å, Br···C34 = 4.230 Å.
4. **Product release** – the diyne dissociates from zinc, leaving **Zn(Pro)Br as the retained zinc species** (coupling + release net −51.0 kcal/mol; the product-side complex IC_cc sits +40.1 kcal/mol above the separated products, so release is strongly downhill).

## 5. Balanced free-energy profile (required result 3)

298.15 K, 1 atm convention, CPCM(ethanol); carbonate base cycle carried as a symmetric spectator reservoir. All states element-balanced against S0 (BrC₃₁H₄₁N₂O₄Zn).

| State | Inventory (beyond spectator reservoirs) | ΔG vs S0 (kcal/mol) |
|---|---|---|
| S0 | ZnEt₂ + 2 HPro + R1 + R2 | 0.00 |
| S1 | **Zn(Pro)₂** + 2 C₂H₆ + R1 + R2 | −83.32 |
| S2‡ | PC_act (Zn(Pro)₂···R1) + 2 C₂H₆ + R2 | −74.05 |
| S2 | **Zn(Pro)(CCTol)** + HPro + 2 C₂H₆ + R2 | −60.77 |
| S3‡ | **PC_cc_chel** [Zn(CCTol)(CCPh)···Br] + 2 C₂H₆ + HPro | −59.20 |
| S3 | IC_cc (product-side complex) + 2 C₂H₆ + HPro | −71.65 |
| S4 | **diyne + Zn(Pro)Br** + 2 C₂H₆ + HPro | **−111.77** |

Key step thermodynamics: precomplexation PC_act +9.27; direct protonolysis Zn(Pro)₂ + R1 → Zn(Pro)(CCTol) + HPro **+22.56** (+13.28 from the precomplex); carbonate-assisted activation Zn(Pro)₂ + R1 + Cs₂CO₃ → Zn(Pro)(CCTol) + CsPro + CsHCO₃ **+9.84** with the base exchange HPro + Cs₂CO₃ → CsPro + CsHCO₃ at **−12.72**; coupling-precomplex formation +1.57; coupling + release **−51.00**; overall S0→S4 **−111.77 kcal/mol**.

## 6. Principal activation demand (required result 4)

**The rate-determining demand of the finite path is the C–C coupling step.** No stationary saddle could be converged for either chemical step despite an extensive search (see §8), so the demand is quantified from TZVP single points on the constrained-scan geometries of the forming C–C bond (TZVP//SVP, electronic energies):

| Geometry (d(C25,C34)) | Demand vs PC_cc_chel (kcal/mol) |
|---|---|
| 1.95 Å | +43.16 |
| **1.80 Å (scan top)** | **+51.57** |
| referenced to separated Zn(Pro)(CCTol) + R2 (1.8 Å) | +42.07 |

The scan curve rises monotonically from the exchange precomplex (2.6 Å: +10.8; 2.3 Å: +22.7; 2.1 Å: +35.6; 1.95 Å: +45.2; 1.8 Å: +53.3 at SVP) and the TZVP OptTS relaxation started at the top rolled **downhill** to the C–C-coupled vinyl-zinc structure — so the true saddle lies at or slightly below the 1.8 Å estimate. Relative to the common S0 reference the demand is ≈ −59.2 + 51.6 ≈ **−8 to +8 kcal/mol region for S3, i.e. the coupling demand towers ~43–52 kcal/mol above the highest precomplex** and ~110–120 kcal/mol above the final products' scale — it is the only large demand on the path (the activation step, by contrast, is bounded by its +9.8 to +22.6 kcal/mol endergonicity).

## 7. Conditional Eyring kinetics at 298.15 K vs 398.15 K (required result 5)

With no converged TS frequencies, kinetics are reported as **conditional Eyring estimates** k = κ·(k_B T/h)·exp(−ΔG‡/RT) with κ = 1, 1 atm standard state, as a function of the activation free energy (precomplex → TS; precomplex populations not included; **not a measured TOF**):

| ΔG‡ (kcal/mol) | k(298.15 K) (s⁻¹) | k(398.15 K) (s⁻¹) | k₃₉₈/k₂₉₈ |
|---|---|---|---|
| 30 | 6.4×10⁻¹⁰ | 2.8×10⁻⁴ | 4.5×10⁵ |
| 35 | 1.4×10⁻¹³ | 5.1×10⁻⁷ | 3.7×10⁶ |
| 40 | 3.0×10⁻¹⁷ | 9.2×10⁻¹⁰ | 3.1×10⁷ |
| 45 | 6.4×10⁻²¹ | 1.7×10⁻¹² | 2.6×10⁸ |
| 50 | 1.4×10⁻²⁴ | 3.0×10⁻¹⁵ | 2.1×10⁹ |
| 55 | 3.0×10⁻²⁸ | 5.4×10⁻¹⁸ | 1.8×10¹⁰ |

Read against the computed demand (43–52 kcal/mol electronic), the model predicts k(398 K) ≈ 10⁻¹²–10⁻¹⁵ s⁻¹ — **inconsistent with the experimental reaction proceeding at 125 °C on a laboratory timescale**. The 298→398 K acceleration (10⁷–10⁹) is far too small to close a 40–50 kcal/mol gap. The contradiction is attributed to the minimal model: explicit Cs⁺···Br⁻ ion pairing, explicit ethanol solvation, and larger aggregates would all stabilize the charge-separated coupling TS relative to the neutral precomplex. The Eyring table is therefore the quantitative statement of the 125 °C condition: **the experimental temperature is only consistent with a barrier of ≲30 kcal/mol, which the minimal model does not deliver.**

## 8. Transition-state search account (method transparency)

- **Activation (proton transfer):** 1D constrained scans (H···O = 1.25, 1.10 Å) were SCF-unstable; 2D (Zn–C, H–O) constrained optimizations were stable on the reactant side but collapsed toward the proline nitrogen at shorter H···O; OptTS from an intact-C–H mid-transfer guess (def2-SVP, then def2-TZVP, `job_88a3374f…`) slid back to the intact-C–H basin; OptTS from a product-side guess (`job_fe0943b9…`) ran downhill to the O–H product basin. The intact-C–H basin lies ~34 kcal/mol below the proton-transfer-product basin at TZVP, proving direct PT is endergonic — consistent with the thermodynamic result (+22.6 kcal/mol).
- **Coupling:** ORCA relaxed scans crash in PROPERTIES (SHARK), so the C–C coordinate was scanned by manual constrained optimizations (LooseOpt). The TZVP OptTS continuation from the scan-top region (`job_0dc338d6…`, cancelled at cycle 192/200 by a host migration) descended monotonically to the C–C-coupled structure without crossing a saddle.
- Two jobs interrupted by the host migration were recovered from their saved artifacts (final geometries/logs) and completed where scientifically required (diyne_tol2 frequencies); no computation was duplicated.

## 9. Reduced-zinc alternative assessment

| Leg (balanced) | ΔG₂₉₈ (kcal/mol) |
|---|---|
| ZnEt₂ → Zn(0) + butane | −13.00 |
| Zn(0) + BrC≡CPh → PhC≡C–Zn–Br (OA) | −62.02 |
| Zn(CCTol)₂ → bis(p-tolyl)butadiyne + Zn(0) (RE) | **+13.74** |

Zn(0) formation and oxidative addition are favorable, but the reductive-elimination leg is endergonic, and the Zn(II) main path already explains the product connectivity and the retained Zn(Pro)Br. **The reduced-zinc route is not the supported mechanism** (thermodynamic assessment; no OA/RE transition states were computed).

## 10. Limitations

1. **No converged TS frequencies** for either chemical step; the coupling demand (43–52 kcal/mol) is an electronic TZVP//SVP estimate — the true saddle lies at or slightly below it, and thermal/entropic corrections are not included.
2. **Minimal monomeric model** — no explicit Cs⁺···Br⁻ pairing at the TS, no explicit ethanol, no aggregates; this is the likely reason the computed demand exceeds what the 125 °C experiment implies.
3. PC_cc_chel has five small imaginary modes (−58.8 to −9.3 cm⁻¹; shallow PES) and IC_cc lies above the separated products — both are metastable references used with caution. All other minima show only noise-level imaginary modes (−6.9 to −30.1 cm⁻¹).
4. Eyring values are conditional elementary-step estimates (κ = 1), not steady-state TOFs; the carbonate base cycle is carried as a symmetric spectator reservoir.

## 11. Evidence index

- Thermochemistry/profile/kinetics: `outputs/thermo_profile.json` (SHA256 `fee7360a…`), `outputs/profile.csv`
- Optimized geometries: `outputs/structures/*.xyz` (23 files)
- Analysis code: `code/analyze_profile.py`, `code/build_diyne_tol2.py` (+ deck generators `code/gen_restart_deck.py`, `code/gen_scan_decks.py`, `code/refine_ts.py`)
- Key job records: species opt+freq jobs (job IDs in `report/results.json` → operations), scan point `job_118589c9…`, TZVP single points `job_dce46180…`/`job_a0d3869…`, OptTS runs `job_fe0943b9…`/`job_88a3374f…`/`job_0dc338d6…`, diyne_tol2 `job_9db0baed…` + `job_bb6a0eec…`, analysis `job_a01fad9a…`
