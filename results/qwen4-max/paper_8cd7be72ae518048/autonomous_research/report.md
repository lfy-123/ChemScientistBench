# case_07 — Computational explanation of α/β selectivity in a Pd/dippf-catalyzed Heck reaction

**Status: honest partial report.** Catalyst speciation, oxidative addition, iodide binding, and olefin access (binding) free energies were computed and are reported below. The *matched Gibbs activation energies* for migratory insertion and their α/β difference — the central required result — are **NOT established**: no insertion transition state received a completed vibrational (frequency) calculation within the available time, and the cationic α-insertion saddle was not reliably located. Styrene insertion barriers were not computed. All such gaps are listed explicitly in §7 and in `results.json:unresolved`. No missing calculation is claimed to have succeeded.

---

## 1. Direct answer (with units and honest caveats)

**Question.** For the homogeneous Pd-catalyzed Heck reaction of 1,2-dihydronaphthalene (S) with 4-tert-butyliodobenzene (ArI), explain the α/β product preference under (A) β-selective conditions [Pd(OAc)₂/dippf/KOPh/n-Bu₄NI, Et₂O, 100 °C; β/α = 45:1] and (B) α-selective conditions [Pd(dba)₂/dippf/DABCO, Et₂O, 100 °C; α/β = 7:1], and how the cost of accessing productive olefin-bound states and competition within those states jointly affect reactivity; use styrene as a matched control.

**What the calculations support (computed, BP86-D4/def2-SVP/CPCM(Et₂O), 373.15 K):**

1. **Iodide-controlled speciation switch (the robust qualitative result).** Iodide binds the cationic aryl-Pd(II) complex strongly, converting it to the neutral complex:
   - I⁻ + [(dippf)PdAr]⁺ → (dippf)PdArI: **ΔE = −27.6 kcal/mol** (electronic-energy level).
   - I⁻ + (dippf)PdArI → [(dippf)PdArI₂]⁻: **ΔE = −1.6 kcal/mol** (weakly favorable; anionic state accessible at high iodide).
   - Oxidative addition (dippf)Pd⁰ + ArI → (dippf)PdArI: **ΔG(373 K) = −18.3 kcal/mol** (exergonic).
   This rationalizes the working hypothesis: **iodide-rich (β-selective) conditions favor the neutral (dippf)PdArI reference; iodide-free/DABCO (α-selective) conditions favor the cationic [(dippf)PdAr]⁺ reference** (DABCO outer-sphere base).

2. **Olefin access is endergonic and much costlier on the neutral reference** (ΔG, 373.15 K, 1 atm, quasi-RRHO):
   - cation + S → π-cation-S: **+6.4 kcal/mol**
   - cation + styrene → π-cation-sty: **+8.9 kcal/mol**
   - neutral + styrene → π-neutral-sty: **+27.6 kcal/mol** (caveat: 1 small imaginary mode, −13.35 cm⁻¹)
   - neutral + S: **+8.4 kcal/mol at electronic-energy level only** (frequency timed out; *not* a Gibbs value and *not* comparable to the G-tier numbers).
   The large neutral access cost is consistent with the neutral (β-selective) pathway needing more forcing conditions and being slower. **Access cost is a major, distinct component of the overall barrier**, separate from within-state insertion competition.

3. **Styrene binding control (G-tier, cation reference):** styrene binds the cation **less** favorably than cyclic S by **ΔΔG_bind = +2.45 kcal/mol**. The preorganized cis-alkene of S gives modestly easier cationic π-access.

**What is NOT established (required result 1 and parts of 3):**
- **No verified Gibbs activation energy ΔG‡ for insertion under either condition**, because no insertion TS has a completed frequency job. Only *provisional electronic-energy* saddle-candidate barriers exist for S:
  - neutral (β-selective): α 21.0, β 12.6 kcal/mol → **ΔΔE‡(α−β) = +8.5 kcal/mol favoring β** — *qualitatively consistent* with β/α = 45:1, but unverified.
  - cation (α-selective): α 52.3, β 14.1 kcal/mol → ΔΔE‡(α−β) = +38 kcal/mol favoring β — **contradicts** the observed α/β = 7:1. The cation α-TS was **not reliably located**; this result is unresolved and must not be used to infer the α-selectivity mechanism.
- **Styrene insertion barriers, their α/β difference, and the styrene-vs-S insertion-barrier difference** were not computed (scan jobs cancelled while queued).

**Subtraction order / reference convention used throughout:** binding ΔG = G(π) − G(core) − G(free olefin); within-state barrier = E(TS) − E(π) (same condition reference); selectivity difference ΔΔ‡ = (α barrier) − (β barrier), so **ΔΔ‡ > 0 favors β**. Overall access+insertion = G(TS) − G(core) − G(olefin) = binding + barrier (not evaluable at G-tier because TS frequencies are missing).

---

## 2. Action sequence, software, method, temperature

All scientific calculations were **observable managed jobs** (native ORCA via `submit_native_job`; structure assembly, parsing, integrity audit via `submit_analysis_program` in the `quantum` runtime). No numerical/scientific work was run through a built-in shell.

**Software:** ORCA 6.1.1 (native); Python analysis programs (`code/build_v7.py`, `code/build_ts_v2.py`, `code/parse_orca.py`, `code/integrity_v7.py`).

**Electronic-structure method (model `m_bp86_cpcm`):** BP86 GGA + Grimme D4 dispersion; def2-SVP orbital basis; def2/J auxiliary; RI-J; TightSCF; implicit **CPCM(diethylether)** (ε = 4.3030, refrac = 1.3526).
- Optimizations: `! BP86 def2-SVP def2/J RI D4 TightSCF SlowConv Opt CPCM(diethylether)`; `%scf MaxIter 500, SmearTemp 5000, Shift 0.3 ErrOff 0.1`; `%geom InHess Almloef, MaxIter 300` (continuations `InHess Read`). nprocs 8, maxcore 3000 (large freq jobs reduced to nprocs 4, maxcore 2000 after a process-group memory kill).
- Frequencies: `! ... TightSCF Freq CPCM(diethylether)`, `%freq Temp 373.15`, **SmearTemp/Shift removed** (ORCA forbids response + finite-temperature smearing — this caused an early batch failure, fixed in v2 decks).
- TS searches: constrained relaxed scan (`B ipso-Ctarget 2.25 C`, +`B Pd-I 2.60 C` for neutral) → `OptTS` with `InHess Read` and `TS_Mode {B ipso ctgt} end`. (The `TS_Active_Atoms` keyword failed to parse in this ORCA build across several syntax variants; it was dropped and `TS_Mode` alone used.)

**Thermochemistry (model `m_quasi_rrho`):** quasi-RRHO at **373.15 K, 1 atm**: vibrational entropy interpolated to a free rotor below 100 cm⁻¹ with w = 1/(1+(100/f)⁴) (Grimme); Head-Gordon enthalpy damping toward RT/2 for low modes; effective free-rotor moment μ′ = μ·BAV/(μ+BAV), BAV = 1e-44 kg·m². G = E_el + H_corr − T·S_corr. **1 atm → 1 M** correction = kT·ln(1000·R·T/p₀) = **+2.537 kcal/mol per species** (reported separately; lowers a binding ΔG by 2.54 kcal/mol, cancels for within-state insertion).

**Temperature/solvent/standard state:** 373.15 K (100 °C, matching experiment); Et₂O implicit; 1 atm ideal-gas standard state for G (1 M variant noted). All species closed-shell singlet; charges declared per state (cation +1, neutral 0, anionic −1, iodide −1, phenoxide −1).

**Constraints (model constrained minima, not fully relaxed):** Pd–C_ipso 2.05 Å (all aryl states); Pd–I 2.60 Å (neutral); Pd–I₂ 2.75 Å (anionic); both Pd–C(olefin) at placement value (π complexes); Pd–P 2.30 Å (neutral π, anti-hemilability).

---

## 3. Intermediate results and stoichiometric arithmetic

Conversion: 1 Eh = 627.5094740631 kcal/mol. **G-tier** values use frequency-job E_el + G_corr for *all* species (self-consistent). **E-tier** values use Opt/OptTS energies for *all* species (self-consistent). The two tiers are **not mixed** (see §6 method sensitivity).

### 3.1 Frequency-job Gibbs energies (Eh), 373.15 K, quasi-RRHO
| species | E_el (freq) | G(373) | n_imag |
|---|---|---|---|
| frag_S | −386.834589183724 | −386.711661628476 | 0 |
| frag_styrene | −309.445827061515 | −309.356506113810 | 0 |
| frag_ArI | −686.493329114601 | −686.348697494347 | 0 |
| frag_phenoxide | −306.766320088561 | −306.714906708639 | 0 |
| frag_DABCO | −345.110335478799 | −344.971772707299 | 0 |
| frag_dba | −730.977588944368 | −730.785267729458 | 0 |
| frag_dippf | −2805.906293596618 | −2805.478379779862 | 0 |
| LPd0 | −2934.001788316720 | −2933.574481709833 | 0 |
| LPdAr_cat | −3322.516523952649 | −3321.911863136012 | 0 |
| LPdArI | −3620.552239184855 | −3619.952285013081 | 0 |
| LPdArI2_an | −3918.558644118269 | −3917.956355541793 | 1 (−32.95 cm⁻¹) |
| pi_cat_S_r1 | −3709.374677446430 | −3708.613259022903 | 0 |
| pi_cat_sty_r1 | −3631.984909755940 | −3631.254206571312 | 0 |
| pi_neu_sty_r1 | −3929.997831558957 | −3929.264789825434 | 1 (−13.35 cm⁻¹) |
| pi_neu_S_r1 | — (freq TIMEOUT) | unavailable | — |

### 3.2 Binding / access free energies (G-tier)
- **bind_cat_S** = G(pi_cat_S_r1) − G(LPdAr_cat) − G(frag_S)
  = (−3708.613259022903) − (−3321.911863136012) − (−386.711661628476)
  = 0.010265741585 Eh × 627.5095 = **+6.44 kcal/mol**.
- **bind_cat_sty** = (−3631.254206571312) − (−3321.911863136012) − (−309.356506113810) = 0.014162678510 Eh = **+8.89 kcal/mol**.
- **bind_neu_sty** = (−3929.264789825434) − (−3619.952285013081) − (−309.356506113810) = 0.044001301457 Eh = **+27.61 kcal/mol** (1 small imag caveat).
- **bind_diff(sty−S, cat)** = 0.014162678510 − 0.010265741585 = 0.003896936925 Eh = **+2.45 kcal/mol**.
- **bind_neu_S (E-tier only)** = E(pi_neu_S_r1 Opt) − E(LPdArI Opt) − E(frag_S Opt)
  = (−4007.394590991754) − (−3620.571997911593) − (−386.835921385891) = 0.013328305730 Eh = **+8.36 kcal/mol** (no thermal/entropy; freq timed out).

### 3.3 Oxidative addition and iodide equilibria
- **OA (G-tier)** = G(LPdArI) − G(LPd0) − G(frag_ArI)
  = (−3619.952285013081) − (−2933.574481709833) − (−686.348697494347) = −0.029105808901 Eh = **−18.26 kcal/mol**.
- **I_bind_cat (E-tier)** = E(LPdArI Opt) − E(LPdAr_cat Opt) − E(I⁻ SP)
  = (−3620.571997911593) − (−3322.527070617545) − (−298.000917814581) = −0.044009479467 Eh = **−27.62 kcal/mol**.
- **I2_bind (E-tier)** = E(LPdArI2_an Opt) − E(LPdArI Opt) − E(I⁻ SP)
  = (−3918.575544978426) − (−3620.571997911593) − (−298.000917814581) = −0.002629252252 Eh = **−1.65 kcal/mol**.
  (Iodide monatomic Gibbs thermo was not computed via a managed job; iodide equilibria are E-level only.)

### 3.4 Insertion saddle-candidate energies (PROVISIONAL, E-tier, NOT vibrationally verified)
OptTS last single-point energies (Eh): TS_cat_S_alpha −3709.303596808390; TS_cat_S_beta −3709.364359560074; TS_neu_S_alpha −4007.361086878532; TS_neu_S_beta −4007.374562911701. π references (Opt E): pi_cat_S_r1 −3709.386885326977; pi_neu_S_r1 −4007.394590991754.
- barrier_cat_S_alpha = 0.083288518587 Eh = **52.26 kcal/mol** (anomalously high).
- barrier_cat_S_beta = 0.022525766903 Eh = **14.14 kcal/mol**.
- ΔΔE‡(cat, α−β) = 0.060762751684 Eh = **+38.13 kcal/mol** (favors β; **contradicts** α-selectivity → unresolved).
- barrier_neu_S_alpha = 0.033504113222 Eh = **21.02 kcal/mol**.
- barrier_neu_S_beta = 0.020028080053 Eh = **12.57 kcal/mol**.
- ΔΔE‡(neu, α−β) = 0.013476033169 Eh = **+8.46 kcal/mol** (favors β; qualitatively consistent with β-selectivity, but unverified).

**These are not Gibbs activation energies and not validated transition states.** No TS frequency completed; the cation α candidate is unreliable.

---

## 4. Validation of minima / TS and chemical assignment

**Minima (fragments, LPd0, cores, cation π):** frequency jobs completed with **0 imaginary modes** for frag_S/styrene/ArI/phenoxide/DABCO/dba/dippf, LPd0, LPdAr_cat, LPdArI, pi_cat_S_r1, pi_cat_sty_r1. **LPdArI2_an** has one small imaginary mode (−32.95 cm⁻¹) and **pi_neu_sty_r1** one (−13.35 cm⁻¹), both artifacts of constrained optimization; treated as real for thermo and flagged. **pi_neu_S_r1** frequency **timed out** (no vibrational data).

**Chemical-assignment / integrity audit** (`code/integrity_v7.py`, job_48cd0c69…): all 9 accepted v7 geometries `intact=True` — min H–H ≥ 1.76 Å (no detached H₂), H49–C18 and H84–C71 ≈ 1.10–1.11 Å, C18–ArC ≥ 4.8 Å (no cyclometalation), olefin C=C 1.37–1.41 Å, Pd–C_ipso ≈ 2.0–2.08 Å.

**Critical corrected error:** all earlier **v5 aryl-complex energies were INVALID**. A wrong Ar placement direction on a misfit frame (original guesses had Pd–Fe 1.44 Å, inside the ferrocene) caused the constrained optimizer to **fuse H49+H84 into a detached H₂ (0.77 Å)** and **cyclometalate C18 to the Ar ring (1.52 Å)**. The **v7 rebuild** (`code/build_v7.py`) on the verified-intact LPd0 frame with *scanned* ligand/olefin directions removed this artifact. LPd0 itself was always intact (ligand bond diffs < 0.01 Å vs frag_dippf; Pd–Fe 3.75 Å). **No v5 aryl-complex energy is used anywhere in this report.**

**Transition states:** constructed by constrained relaxed scan (ipso–C_target = 2.25 Å) → OptTS (`InHess Read`, `TS_Mode`). All four S saddle candidates reached near-stationarity (RMS grad ≲ 1e-4) and were cancelled to free resources; **none received a completed frequency calculation**, so **single-imaginary-mode and reaction-mode validation is absent**. The TS_cat_S_beta scan-point frequency job **timed out**. Pathway endpoints (π complex → insertion TS) are defined by the atom mapping (S: α = Ar→C4/idx0, β = Ar→C3/idx1; styrene: α = Ar→CHPh/idx1, β = Ar→CH2/idx0), but **no IRC or computed reaction profile** was produced. **No barrierless claim is made.**

---

## 5. Component inventory, common reference, output paths

**Common reference:** each condition set uses its own aryl-Pd core as the zero for within-state competition — cation [(dippf)PdAr]⁺ for α-selective (DABCO), neutral (dippf)PdArI for β-selective (iodide). Free fragments (S, styrene, ArI, dippf, dba, DABCO, phenoxide, I⁻) and LPd0 provide the access/oxidative-addition references. Binding and barrier are kept distinct (binding = access cost; barrier = within-state competition).

**Key output paths (all preserved):**
- Geometries: `outputs/structures/v7/*_final.xyz` (cores + π); `outputs/structures/ts_v7b/*_optts_final.xyz` (TS candidates).
- Decks/registries: `outputs/orca/decks_v7/`, `outputs/orca/v7_registry.json`, `outputs/orca/decks_ts_v7b/`, `outputs/orca/ts_v7b_registry.json`.
- Thermo parses: `outputs/analysis/parsed_frag_lpd0_v3.json`, `parsed_LPdAr_cat.json`, `parsed_LPdArI.json`, `parsed_LPdArI2_an.json`, `parsed_pi_cat_sty_r1.json`; `outputs/execution_jobs/job_b6eda7aefcad40b29c0348493ff1e981/outputs/analysis/parsed_pi2.json`; `outputs/execution_jobs/job_cfcf6cef7aa14b03a9934d121bf658b5/outputs/analysis/parsed_ts_optts.json`.
- Integrity: `outputs/analysis/integrity_v7.json`. Ledger: `outputs/analysis/LEDGER.md`.
- Native job logs: `outputs/execution_jobs/<job_id>/stdout.log` (job ids cited per evidence item in `results.json`).

**Programs:** `code/build_v7.py`, `code/build_ts_v2.py`, `code/parse_orca.py`, `code/integrity_v7.py`, `code/compute_metrics.py` (written; metrics in this report were assembled from the parsed tables above).

---

## 6. Method-sensitive results and uncertainty

- **Opt vs freq single-point discrepancy:** at the "same" species, optimization E_el (SmearTemp 5000 + Shift) and frequency E_el (no smearing/shift) differ by up to ~0.02 Eh (~12 kcal/mol), reflecting geometry-version and SCF-solution sensitivity. Hence G-tier metrics use frequency energies for *all* species and E-tier metrics use Opt/OptTS energies for *all* species; **the tiers are never mixed**. Absolute barriers carry this uncertainty.
- **Level of theory:** BP86 (GGA, no exact exchange)/def2-SVP (double-zeta) with implicit CPCM is modest; small selectivity differences (a few kcal/mol) are within method uncertainty. No hybrid/larger-basis single points, explicit solvation, or counterion (K⁺/n-Bu₄N⁺) effects were computed.
- **Constrained geometries:** π complexes are axial-binding models on a T-shaped cation / 5-coordinate neutral; cores are constrained minima. Release tests (unconstrained Opt) were not completed; two states retain small imaginary modes.
- **Quasi-RRHO** low-mode treatment materially affects the entropy of large floppy complexes; the 1 atm→1 M correction (+2.54 kcal/mol/species) shifts binding values but cancels for within-state insertion.
- **Iodide** free-ion solvation/entropy is not captured at E-level; the strong −27.6 kcal/mol iodide binding is an electronic-energy estimate.

---

## 7. Unresolved questions (evidence insufficient)

1. **Matched Gibbs activation energies ΔG‡(α), ΔG‡(β) and ΔΔG‡ under each condition (required result 1): NOT established.** No insertion TS has a completed frequency; no verified single-imaginary-mode TS exists. Only provisional E-level saddle candidates for S.
2. **Cation α-insertion TS not reliably located** (provisional ΔΔE‡ = +38 kcal/mol favors β, contradicting α/β = 7:1). The α-selective within-state mechanism is unresolved.
3. **Styrene insertion TSs not computed** (cat-sty α/β scans cancelled while queued). Styrene α/β barriers, their difference, and the styrene-vs-S insertion-barrier difference (required result 3) are unavailable. Only styrene *binding* (G-tier, cation) is reported.
4. **pi_neu_S_r1 frequency timed out** → neutral S binding is E-level only (+8.36 kcal/mol), not a Gibbs value.
5. **TS_cat_S_beta scan-point frequency timed out** → no vibrational characterization of any cation S saddle.
6. **DABCO/OPh adducts** of [LPdAr]⁺ could not be placed without steric clash (min contacts 1.02/1.33 Å); treated as outer-sphere, reported as unresolved supporting states. The actual α-selective base/counterion environment is not modeled.
7. **β-H elimination and chain-walking** steps not computed; product-forming steps after insertion uncharacterized. No barrierless claim (no computed elimination profiles).
8. **Small imaginary modes** in LPdArI2_an (−32.95 cm⁻¹) and pi_neu_sty_r1 (−13.35 cm⁻¹); fully relaxed minima/release tests incomplete.
9. **No exact rates/yields inferred**; experimental β/α = 45:1 and α/β = 7:1 used only as qualitative targets.

---

## 8. Bottom line

The calculations **robustly support an iodide-controlled cation↔neutral speciation switch** (iodide binding −27.6 kcal/mol; oxidative addition −18.3 kcal/mol) and show that **olefin access is endergonic and far costlier on the neutral reference** (neutral+styrene +27.6 vs cation+S +6.4 kcal/mol), with styrene binding the cation slightly less favorably than cyclic S (+2.45 kcal/mol). A provisional neutral-pathway preference for β insertion (+8.5 kcal/mol, E-level) is qualitatively consistent with β-selectivity under iodide. **However, the central quantitative deliverable — verified matched Gibbs activation energies and their α/β difference under each condition — is not achieved**, the cation α-TS is unresolved, and styrene insertion barriers are missing. This report is therefore a truthful partial result; the missing calculations are explicitly enumerated above and in `results.json:unresolved`, and none is claimed to have succeeded.
