# Computational evidence report — Zn/proline-promoted coupling of 4-ethynyltoluene with bromo(phenyl)acetylene

**Paper:** `paper_cfff299c39d69520` · **Schema:** `autonomous-evidence-20261011` · **Generated:** 2026-12-13

## 1. Research question

What molecular catalyst, bond-forming chemistry and finite product-formation free-energy profile explain the Zn/proline-promoted coupling of the terminal alkyne 4-ethynyltoluene (R1, `Cc1ccc(cc1)C#C`) with bromo(phenyl)acetylene (R2, `BrC#Cc1ccccc1`), and what can the supported activation energetics establish about the effect of heating to 125 °C?

## 2. Bottom-line answer

The reaction is a **redox-neutral σ-bond-metathesis sequence on Zn(II)**. ZnEt₂ is protonolysed by L-proline to the mono(prolinolate) **EtZnL**; the terminal alkyne then transfers its proton to a zinc-bound ethyl through a proton-transfer saddle (**ts2**) to give the **zinc acetylide LZn–C≡C–tolyl** plus ethane; the acetylide associates with the bromoalkyne and crosses a **validated first-order transition state (ts3, one imaginary mode at −452 cm⁻¹)** where the C–C bond forms while C–Br breaks, giving **LZnBr + the cross-coupled diyne**. Zinc remains formally +II throughout; no Zn(I)/Zn(III) redox chemistry is required.

The **principal activation demand is the step-2 proton transfer** (local barrier ≤ 31.6 kcal/mol, an upper bound), not the C–C coupling (17.5 kcal/mol, validated TS). **Heating to 125 °C is decisive**: the Eyring estimate for the step-2 upper-bound barrier accelerates by ~10⁶ going from 298 K to 398 K (mean residence time at 0.1 M co-reactant: ~10³ years → ~3 days), while the coupling step stays fast (10 s → 4 ms). The residual days-scale upper bound at 125 °C for the modelled *intramolecular* zinc-ethyl route, set against an experiment that proceeds under these conditions, indicates the real deprotonation likely uses a lower-barrier assisted pathway (free proline or carbonate as base).

## 3. Computational protocol

| Layer | Setting |
|---|---|
| Geometry / frequencies | B3LYP-D3BJ/def2-SVP, SMD(ethanol), RIJCOSX, TightSCF, opt+freq |
| Energies | B3LYP-D3BJ/def2-TZVP single points, SMD(ethanol) |
| Thermochemistry | GoodVibes 4.3.0 QRRHO (Grimme QS/QH, 100 cm⁻¹ cutoffs, freq scale 1.0) at 298.15/398.15 K × 1 atm/1 M |
| Profile convention | G = E(def2-TZVP SP) + [G(QRRHO) − E(SCF)]; reference S0 = separated ZnEt₂ + 2 HL + R1 + R2 + Cs₂CO₃ |

All calculations ran as managed toolbox jobs (native ORCA 6.1.1 / GoodVibes, or authored analysis programs in the `core` runtime). Job identifiers are recorded per operation in `report/results.json`.

## 4. Active catalyst and ligand inventory

* ZnEt₂ + HL → **EtZnL** + C₂H₆ (step 1, ΔG = −37.5 kcal/mol at 298 K; no validated TS — the attempted ts1 search retained six imaginary modes and was discarded).
* The ligand inventory (2 equiv proline per Zn) makes **ZnL₂** the thermodynamic sink; the *reactive* species along the computed path is the mono-prolinolate **EtZnL** and its derivatives (zinc acetylide, LZnBr).
* Cs₂CO₃ is carried as the base/ion reservoir (consumed only after product formation, CsBr/CsHCO₃).
* Every stationary point is a closed-shell singlet consistent with d¹⁰ Zn(II); ligand changes are pure σ-bond metathesis (ethyl → acetylide → bromide). **No redox chemistry on zinc is required or observed.**

## 5. Bond-forming chemistry

**Step 2 — alkyne activation (proton transfer).** In the EtZnL···R1 adduct (rc2), the terminal alkyne H (H40) sits 4.06 Å from the zinc-bound ethyl carbon (C1). The relaxed scan of d(C1–H40) locates a saddle at **1.51 Å** with the proton shared between the two carbons (d(C32–H) = 1.15 Å): Zn–Et + H–C≡C → Zn–C≡C + C–H(ethane).

**Step 3 — C–C coupling / C–Br cleavage (validated TS).** The zinc acetylide binds R2 weakly (rc3_v2: Zn–Cb 1.905 Å, Cb···Cc 3.518 Å, Cc–Br 1.798 Å, Zn···Br 3.212 Å). Compressing Cb···Cc (relaxed scan, 3.50 → 1.90 Å) climbs monotonically to the saddle at **d(Cb–Cc) = 1.90 Å** (flat top: the 1.90 point is only 0.5 kcal above 1.80 Å; the ScanTS extension surface falls beyond). At the saddle: Cb–Cc 1.900 Å (forming), Cc–Br 1.881 Å (stretched from 1.798 Å), Zn–Br 3.923 Å (not yet formed) — an **asynchronous** metathesis in which C–C formation leads and Br transfer completes after the saddle. The harmonic analysis shows **exactly one imaginary mode (−452.2 cm⁻¹)**; the next mode is +10.5 cm⁻¹. The IRC confirms connectivity: backward it descends −19.9 kcal to the separated adduct (Cb–Cc → 3.07 Å, Cc–Br 1.80 Å); forward it descends into the C–C-bonded valley (Cb–Cc → 1.61 Å with Cc–Br stretching to 1.96 Å; the Br→Zn transfer completes beyond the 30-step window).

## 6. Free-energy profile (ethanol, 298.15 K, 1 atm)

| Stage | Species (balanced) | ΔG (kcal/mol) |
|---|---|---|
| S0 | ZnEt₂ + 2 HL + R1 + R2 + Cs₂CO₃ | 0.00 |
| post_step1 | EtZnL + C₂H₆ + HL + R1 + R2 + Cs₂CO₃ | −37.53 |
| rc2 | [EtZnL···R1] + C₂H₆ + HL + R2 + Cs₂CO₃ | −34.43 |
| **ts2** | proton-transfer saddle + C₂H₆ + HL + R2 + Cs₂CO₃ | **−2.86** |
| post_step2 | LZn–C≡C–tolyl + 2 C₂H₆ + HL + R2 + Cs₂CO₃ | −60.68 |
| rc3 | [LZn–C≡C–tolyl···R2] + 2 C₂H₆ + HL + Cs₂CO₃ | −47.22 |
| **ts3** | coupling/metathesis TS + 2 C₂H₆ + HL + Cs₂CO₃ | **−29.76** |
| post_step3 | LZnBr + diyne + 2 C₂H₆ + HL + Cs₂CO₃ | −110.05 |
| post_step4 | ZnL₂ + CsBr + CsHCO₃ + diyne + 2 C₂H₆ | +50.51 *(see §9)* |

Identical profiles at 1 M and at 398.15 K are in `report/results.json` (e.g. rc3 −49.1, ts3 −31.7 kcal/mol at 298 K/1 M).

## 7. Transition-state evidence and diagnostics

* **ts3 (coupling) — validated.** Located as the maximum of a 9-point relaxed Cb–Cc scan started from the converged adduct; the maximum is bracketed (energies rise monotonically 3.50→1.90 Å and fall beyond, confirmed by the ScanTS surface at 1.90/1.80/1.70/1.60 Å). Harmonics: one imaginary mode (−452.2 cm⁻¹). IRC: converged in both directions (backward to the adduct, forward to the C–C-bonded valley).
* **ts2 (proton transfer) — upper bound only.** The constrained-scan maximum carries two imaginary modes (−226.3, −89.4 cm⁻¹). Every refinement attempted on this flat PES slid away from the transfer path: OptTS following either soft mode (both displacement directions), OptTS following the transfer mode with the exact Hessian, and ScanTS (which converged to a product-side structure with three imaginary modes, −179/−71/−23 cm⁻¹, from which the IRC descends toward zinc acetylide + ethane). A final constrained optimization holding d(C(alkynyl)–H) = 1.35 Å (proton half-transferred) converged with the constraint satisfied — but the ethyl group simply drifted away (C···C opens from 2.62 to 3.47 Å) instead of accepting the proton. The constrained maximum is therefore retained **as a documented upper bound**; the true barrier is likely lower, and the isolated weakly bound adduct appears to possess no compact four-centre transfer saddle at all.
* **Rejected build artifact.** The first-generation rc3/ts3 family contained a phenyl↔prolinate steric clash (C···C 1.57 Å) inflating those species by ~40–50 kcal; it was rebuilt (rotation search about the alkyne axis) and re-converged as rc3_v2. All first-generation numbers were discarded.
* **Thermochemistry cross-check.** Borrowing the rc2 QRRHO correction for the ts2 saddle (vs a computed saddle frequency log) changes the barrier by only 0.1 kcal/mol. The validated ts3 uses its own frequency calculation (imaginary mode excluded).

## 8. Principal activation demand

On the common S0-referenced scale (298 K, 1 atm): **step 2 = 31.6 kcal/mol local barrier** (upper bound; height −2.9 kcal/mol vs S0) versus **step 3 = 17.5 kcal/mol** (validated; height −29.8 kcal/mol vs S0). Step 2 is therefore the principal activation demand, exceeding step 3 by ≥14 kcal/mol. Two caveats: (i) because the step-2 refinements all slid downhill, the true step-2 barrier is likely below the quoted upper bound; (ii) the step-3 *effective* barrier from the separated zinc acetylide + R2 is 30.9 kcal/mol because the encounter-complex formation is endergonic by +13.5 kcal/mol — the two steps are comparable when the association penalty is included, but the proton-transfer saddle remains the single largest stationary-point demand.

## 9. Effect of heating to 125 °C (398.15 K)

Eyring TST on the local barriers (1 M standard state; pseudo-first-order timescales at 0.1 M co-reactant; **not** a turnover frequency):

| Step | k (298 K) | τ (298 K, 0.1 M) | k (398 K) | τ (398 K, 0.1 M) | Acceleration |
|---|---|---|---|---|---|
| Step 2 (upper bound) | 4.4×10⁻¹¹ | 2.3×10¹¹ s (~7×10³ y) | 3.8×10⁻⁵ | 2.6×10⁵ s (~3.0 d) | ~9×10⁵ |
| Step 3 (validated) | 0.97 | 10.3 s | 2.8×10³ | 3.6×10⁻³ s | ~2.8×10³ |

Heating to 125 °C is thus **essential and sufficient rationale** for the experimental protocol: at room temperature the proton-transfer barrier makes product formation negligible on any practical timescale, while at 125 °C the coupling step is essentially barrierless on the laboratory scale and even the conservative upper-bound intramolecular deprotonation route reaches days. Because the experiment *does* proceed at 125 °C, the residual upper bound implies the operative deprotonation pathway is assisted (e.g. by free proline or carbonate rather than the intramolecular zinc-ethyl group) and lies below the computed bound.

## 10. Limitations and unresolved alternatives

1. **Step-2 TS not validated** — the flat, weakly bound adduct PES defeated all refinement attempts (OptTS/ScanTS slide to minima; a constrained proton-transfer geometry lets the ethyl drift away); 31.6 kcal/mol is an upper bound. This behaviour itself supports an assisted (external-base) deprotonation in the real system.
2. **Ionic exchange stage** — post_step4 (+50.5 kcal/mol) involves separated Cs⁺/Br⁻/HCO₃⁻ pairs whose continuum-solvation treatment is unreliable (+160 kcal/mol step); catalyst regeneration is out of scope and no mechanistic claim rests on that stage.
3. **Base mechanism** — only the intramolecular zinc-ethyl deprotonation route was modelled; carbonate- or proline-assisted routes may lower the step-2 barrier (consistent with the residual upper bound).
4. **Standard-state sensitivity** — association free energies (rc2, rc3) shift by ~2 kcal/mol between 1 atm and 1 M conventions; both are reported.

## 11. Provenance

Every number above is reproducible from the managed job records under `outputs/execution_jobs/`; the machine-readable evidence (models, operations, artifacts with SHA-256, results with extraction locators, claims, validations) is in `report/results.json`. Key artifacts: `computed_profile_v2.json` (job_2dd5ec1f…), ts3 TS geometry + Hessian (jobs job_0a6a1b60…, job_ad5261f7…), ts2 saddle geometry + Hessian (jobs job_21c3a111…, job_e8265def…), TZVP single points, GoodVibes JSONs, and the two IRC logs.
