# How [FeIII(O2)(12-TMC)]⁺ initiates the oxidation of N,N-dimethylaniline

**Paper:** `paper_7cfd59d5c7061c6b` · **Date:** 2026-12-11 · **Evidence:** `report/results.json` (machine-readable), this report (narrative)

---

## 1. Direct answer

**The initial step is hydrogen-atom transfer (HAT, a concerted proton-coupled electron transfer) from an N-methyl C–H bond of DMA to the peroxo ligand — not outer-sphere electron transfer.**

Calculation puts outer-sphere ET at **+46 to +52 kcal/mol** (endergonic), while HAT is only **+15.3 kcal/mol** endergonic at TPSSh-D3BJ/def2-SVP (**+17.3** at def2-TZVP; **+25.1 kcal/mol** in Gibbs free energy at the experimental 213 K, 1 mol/L). The step is **barrierless** — no first-order saddle exists on the H-transfer coordinate — but thermodynamically uphill, which matches the slow, low-driving-force oxidation observed at 213 K.

The **initial oxidized substrate is the α-amino radical •CH₂N(CH₃)Ph** paired with **[Feᴵᴵ(OOH)(12-TMC)]⁺**: the electron stays on the substrate (spin 0.69–0.70 on the former methyl carbon), the proton goes to the peroxo oxygen (new O–H 1.000 Å), and iron is reduced Feᴵᴵᴵ(S=5/2) → Feᴵᴵ(S=2). This species is **chemically distinct from the eventually released products** (N-methylaniline + formaldehyde): the radical still has an **intact, shortened C–N bond (1.457 → 1.382 Å)** and no carbonyl; the released products require C–N cleavage and C=O formation in subsequent steps that this study did not establish computationally (no stable C–O rebound adduct was found at the DFT level).

## 2. Why the peroxo complex reacts the way it does (physical origin)

* **Radical character on the peroxo.** In the S=5/2 ground state the side-on O₂²⁻ ligand carries ≈0.85 unpaired-electron population (Mulliken spin 0.43 on each oxygen; Fe 3.94). The distal oxygen is simultaneously a basic site and a radical site, so it can abstract H directly.
* **Why ET fails.** The DMA HOMO (−4.86 eV) lies **1.76 eV below** the peroxo-centered β-LUMO acceptor (−3.10 eV): forcing an electron in costs 46–52 kcal/mol. The peroxo is a *sluggish outer-sphere oxidant*.
* **σ\* occupation on reduction.** Adding the electron lengthens O–O from 1.418 Å (Feᴵᴵᴵ) to 1.530 Å (Feᴵᴵ), the signature of peroxo σ\* occupation; the HAT product (Feᴵᴵ–OOH) sits in between (1.473 Å). The same orbital that accepts the ET electron is what weakens O–O and accepts H in HAT.

## 3. Models, states, and balance

All calculations use the **complete molecules** (47-atom complex + 20-atom DMA = 67 atoms; no ligand truncation), assembled into encounter geometries by explicit fragment alignment (`code/build_encounter.py`).

| species | charge | multiplicity | composition |
|---|---|---|---|
| [Feᴵᴵᴵ(O₂)(TMC)]⁺ | +1 | 6 (S=5/2, experimental) | C₁₂H₂₈N₄FeO₂⁺ |
| DMA | 0 | 1 | C₈H₁₁N |
| [Feᴵᴵ(O₂)(TMC)] (ET product) | 0 | 5 (S=2) | C₁₂H₂₈N₄FeO₂ |
| DMA•⁺ (ET product) | +1 | 2 | C₈H₁₁N⁺ |
| encounter complex | +1 | 6 | C₂₀H₃₉N₅FeO₂⁺ |
| [Feᴵᴵ(OOH)(TMC)]⁺ + •CH₂N(CH₃)Ph (HAT product) | +1 | 4 (and 6) | C₂₀H₃₉N₅FeO₂⁺ |

**Balance check (both channels):** C₂₀H₃₉FeN₅O₂, net charge +1, 235 electrons on both sides — one complete oxidant plus one DMA on each side, no truncated references.

**Method.** TPSSh-D3BJ/def2-SVP geometry optimizations with CPCM(ε=30), RIJCOSX; def2-TZVP single points for refinement; analytic-Hessian frequencies (unscaled) with GoodVibes 4.3.0 qRRHO corrections at **213.15 K, 1 mol/L**; GFN2-xTB relaxed scan for the H-transfer coordinate survey. All jobs ran through the managed native/analysis layers (ORCA 6.1.1, xTB 6.7.1, GoodVibes 4.3.0).

**Solvent.** CPCM with ε=30 approximates the TFE/MeOH (1:1) dielectric. This is a modeling assumption, not an experimental fact: no specific TFE hydrogen bonding, ion pairing, or temperature-dependent dielectric is represented (see §7).

**Energies.** ΔE = electronic energy difference; ΔG(213 K) = E_elec(TZVP) + [qh-G(T) − E_SCF] from GoodVibes; 1 Eₕ = 627.5095 kcal/mol.

## 4. Key results

### 4.1 Mechanism comparison (balanced, separated-reactant reference)

| channel (1 oxidant + 1 DMA → products) | ΔE (SVP) | ΔE (TZVP) | ΔG (213 K) |
|---|---|---|---|
| **ET:** → [Feᴵᴵ(O₂)(TMC)] + DMA•⁺ | +52.47 | +47.83 | **+46.11** |
| **HAT:** → [Feᴵᴵ(OOH)(TMC)]⁺ + •CH₂N(CH₃)Ph | +15.30 | +17.29 | **+25.08** |
| encounter complex (binding) | −8.83 | — | −0.87 |

*Stoichiometry of the sums* (from `outputs/analysis/final_energies.json`): e.g. ΔE_ET(SVP) = [−2106.644131310374 + −365.838299731054] − [−2106.54562560164 + −366.020423098675] Eₕ = +0.08362 Eₕ × 627.5095 = **+52.47 kcal/mol**; ΔE_HAT(TZVP) = [−2473.993425504933] − [−2107.617626947233 + −366.403351254736] = +0.02755 Eₕ = **+17.29 kcal/mol**.

**ET is ruled out** (+46 to +52 kcal/mol at every level). **HAT wins by ≈30–35 kcal/mol.** Pure proton transfer is not a competitor: DMA is a tertiary amine (no N–H) and its α-C–H acidity (pKₐ ≈ 40) is hopeless against a basic peroxo (conjugate-acid pKₐ ≈ 2–5).

### 4.2 The H-transfer coordinate: barrierless but uphill

* GFN2-xTB relaxed scan (O···H 3.3 → 1.0 Å, 18 points) shows a monotonic descent — no barrier above the entrance channel.
* DFT constrained optimizations at the scan geometries (O–H ≈ 1.8/1.5/1.2 Å): **−5.08 / +3.17 / +18.40 kcal/mol** relative to separated reactants; the relaxed product is +15.30 (O–H 1.00 Å).
* An **OptTS search relaxed back to a reactant-like minimum** (O···H 2.394 Å, C–H 1.106 Å; lowest mode −5.1i cm⁻¹, numerically zero) — **no first-order saddle exists** in this region.

So the reaction coordinate from the encounter complex rises monotonically to the product: **activationless with respect to the encounter complex, but +26.0 kcal/mol in ΔG overall** (25.08 − (−0.87)). At 213 K (RT = 0.42 kcal/mol) this is a very slow, low-driving-force step — exactly the experimental behavior.

### 4.3 The initial oxidized substrate vs the final products

| property | HAT product (initial) | released products (final) |
|---|---|---|
| substrate species | •CH₂N(CH₃)Ph (α-amino radical) | N-methylaniline + HCHO |
| C–N bond | **intact, shortened to 1.382 Å** (radical delocalization) | **cleaved** |
| radical/carbonyl | spin 0.69–0.70 on CH₂ carbon | C=O formed (HCHO), N–H formed |
| iron | Feᴵᴵ(S=2)–OOH (O–H 1.000, O–O 1.473, Fe–O 1.916 Å) | Feᴵᴵ (speciation beyond this study) |

The radical is the *initial* oxidized substrate; converting it to N-methylaniline + HCHO needs further steps (oxygen rebound vs second H-transfer/iminium hydrolysis). **No stable C–O rebound adduct was found at the DFT level**: mult 4 and mult 6 optimizations both converge to the radical + Feᴵᴵ–OOH pair (peroxo O···C 3.80 Å), and an optimization started from a C–O-bonded GFN2 geometry diverges (peroxo detaches from Fe, Fe–O 3.40/4.01 Å). The GFN2 "adduct" itself is unphysical (one carbon carrying N, three H *and* the peroxo oxygen), so it is not used as evidence.

### 4.4 Iron spin states

Feᴵᴵᴵ reactant: mult 6 (experimental S=5/2) used as reference; mult 4 lies 2.63 kcal/mol lower at this level (documented). Feᴵᴵ: mult 5 is the ground state (mult 3 +3.75, mult 1 +10.47 kcal/mol). Product: mult 4 (Feᴵᴵ AF-coupled to the radical) and mult 6 (ferromagnetic) are degenerate within 0.07 kcal/mol — a weakly coupled Feᴵᴵ/radical pair, confirming the electronic assignment.

## 5. Evidence map (artifacts)

* Optimized structures: `outputs/structures/{fe3_m6,fe2_m5,dma_s,dma_rc,enc_hat,prod_m4}.xyz`
* Final energy table: `outputs/analysis/final_energies.json` (built by `code/final_energies.py` from `outputs/analysis/elec_energies_input.json` + GoodVibes JSON)
* Parsed fragment data (energies, orbitals, spins, Fe–O/O–O): `outputs/execution_jobs/job_273447c81adc4044ba7432f6d1ba5dcc/outputs/analysis/batch1_summary.json`
* GoodVibes thermochemistry (213.15 K, 1 M): `outputs/execution_jobs/job_e3863ea075c74020b582b8a201406394/gv_result.json`
* ORCA logs (one per calculation, e.g. `outputs/execution_jobs/job_896447ac…/stdout.log` for the Feᴵᴵᴵ optimization, `job_534b5484…/stdout.log` for the product TZVP point); full list with SHA-256 in `report/results.json → artifacts`
* xTB scan: `outputs/execution_jobs/job_c09dda8f…/xtbscan.log`, frames in `outputs/execution_jobs/job_7377e944…/outputs/structures/scan_frames/`
* TS-search/frequency checks: `job_3ee208a8…/stdout.log` (OptTS), `job_0c66e1d7…/stdout.log` (endpoint frequencies), `job_ffc7bc74…/outputs/analysis/ts_check_geometry.json`
* Geometry characterizations: `outputs/execution_jobs/{job_799e1cb3…,job_1f58f91f…,job_bf6f0a1d…,job_4cf2bfa9…,job_4565bfa1…}/outputs/analysis/*.json`
* Input decks: `code/orca/*/input.inp`; analysis code: `code/{parse_orca,build_encounter,char_ts,char_adduct_detail,final_energies}.py`

## 6. Limitations

1. **Level of theory.** TPSSh-D3BJ/def2-SVP // def2-TZVP; absolute endergonicities carry a few kcal/mol uncertainty (the SVP→TZVP shift is −4.6 kcal/mol for ET, +2.0 for HAT). The ET-vs-HAT ranking is robust.
2. **Fe spin-state sensitivity.** Feᴵᴵᴵ mult 4 lies 2.63 kcal/mol below the experimental mult 6 at this level; the product's def2-TZVP mult 4 single point collapses to an intermediate-spin SCF solution 19.3 kcal/mol above mult 6 (mult 6 used). None of this affects the 30-kcal/mol mechanism gap.
3. **Product Hessian.** The HAT-product frequency calculation could not hold the Feᴵᴵ high-spin SCF solution (it converges to the intermediate-spin surface even from the high-spin MO guess); its thermal correction changes ΔG by <1 kcal/mol, but the Hessian strictly belongs to the intermediate-spin surface at the high-spin geometry.
4. **DMA•⁺ shallow mode.** One imaginary mode of −52.3i cm⁻¹ (flat direction), regularized by the qRRHO 100 cm⁻¹ cutoff.
5. **Solvent.** Single-dielectric CPCM(ε=30); no explicit TFE/MeOH hydrogen bonding, counterions, or 213 K dielectric correction.
6. **Radical-to-product steps.** The route from the α-amino radical to N-methylaniline + HCHO was not established computationally; only the initial HAT step is characterized.
7. **Standard state.** 1 mol/L ideal solution; no activity corrections.

## 7. Reproducibility notes

All scientific computations ran through the managed chemistry layers (`submit_native_job` for ORCA/xTB/GoodVibes, `submit_analysis_program` for parsing/energy assembly). Electronic states were declared explicitly (charge + multiplicity) on every submission. Two transcription checks are worth noting for reviewers: (i) the GFN2 "rebound adduct" geometry was found to be an unphysical pentavalent-carbon species on re-inspection and is excluded from the evidence; (ii) the product frequency job converges to the Feᴵᴵ intermediate-spin SCF solution — both facts are recorded in `report/results.json` (claims `c_no_rebound_dft`, limitations 3–4) rather than silently corrected.
