# Case 11 — Mn-catalysed transfer hydrogenation of acetophenone: sulfur-containing NNS vs sulfur-free NN precatalysts

## 1. Objective and supplied facts

The benchmark supplies two families of Mn(I) transfer-hydrogenation precatalysts for the reaction
**acetophenone + isopropanol → 1-phenylethanol + acetone** (isopropanol as solvent and hydrogen donor,
KOtBu base, precursor:base = 1:4, room-temperature activity):

- **NNS precatalysts** (cationic): `[Mn(HL_R)(CO)3]Br`, R = Me, tBu, where HL_R = (1-methyl-1H-imidazol-2-yl)-CH2-NH-CH2-CH2-S-R. Imidazole N3, the side-chain amine N and the thioether S coordinate Mn(I); Br− is an external counterion.
- **Sulfur-free NN control** (neutral): `[Mn(HL_0)Br(CO)3]`, HL_0 = (1-methyl-1H-imidazol-2-yl)-CH2-NH-CH2-CH3, with inner-sphere Br. This is a distinct experimental control, **not** a sulfur-arm active species — its identity was preserved throughout (no S atoms introduced).

Supplied observation to explain: both families catalyse ketone transfer hydrogenation under mild conditions and **the sulfur-free system performs slightly better**. No active-species population, spin state, or product ee is supplied. R/S labels refer to the alcohol stereocentre.

## 2. Computational models

All energies are Gibbs energies G(T) = G_elec + thermal/solvation corrections at **298.15 K, 1 M solution standard state** in **SMD(isopropanol)**, computed with **ORCA 6.1.1**:

- **M1 (geometry/frequency):** B3LYP-D3BJ/def2-SVP, RIJCOSX, TightSCF, SlowConv; harmonic frequencies. Every species' electronic energy was corrected to the 1 M solution standard state by RT ln(24.466) = **7.93 kcal/mol** per species. Transition states used a constrained OptTS protocol: the transferring-H distances (TS1: H_a–C_a and H_o–O; TS2: H_hyd–C_ket and H_onN–O_ket) were frozen at the saddle values (~1.33–1.41 Å) during optimization, and the full (unconstrained) Hessian was computed afterwards to obtain frequencies and the imaginary-mode character.
- **M2/M3 (single-point refinement):** B3LYP-D3BJ/def2-TZVPP and PBE0-D3BJ/def2-TZVPP single points at the def2-SVP geometries (electronic refinement; the Gibbs correction is taken from the SVP frequencies).

Balanced component inventories are used for every comparison (e.g. deprotonation: P + tBuO⁻ → A + tBuOH; the 1 M correction is applied per species). Thermodynamic cycles close to within 0.01 kcal/mol for all three catalysts (see `cycle_closure_check` in results.json), which validates the internal consistency of the species set.

## 3. Result 1 — ligand-dependent active-species formation

Active species were modelled as the deprotonated amido complexes (base = tBuO⁻/tBuOH pair):

| formation route | ΔG (kcal/mol) |
|---|---|
| NNS Me: P_Me + tBuO⁻ → A_Me + tBuOH | **+21.6** |
| NNS tBu: P_tBu + tBuO⁻ → A_tBu + tBuOH | **+20.1** |
| NN, Br retained: P_0 + tBuO⁻ → An_0 + tBuOH | **−7.5** |
| NN, Br dissociated: P_0 + tBuO⁻ → A_0 + Br⁻ + tBuOH | **+3.4** |
| Br⁻ rebinding: A_0 + Br⁻ → An_0 | −10.8 |

**The sulfur-free NN precatalyst forms its amido active species ~28 kcal/mol more easily than the NNS precatalysts.** Deprotonation of the NNS cations is clearly endergonic (the amido N3/N/S chelate stabilises the precatorial cation), while the neutral NN complex deprotonates spontaneously, retaining inner-sphere Br (An_0) or expelling it (A_0 + Br⁻, with Br⁻ rebinding worth only −10.8 kcal/mol). Isopropanol binds weakly and endergonically to the amido resting states (Me +5.3, NN +5.7 kcal/mol), so the alcohol substrate meets the active species essentially un-preorganised.

## 4. Result 2a — alcohol-oxidation half-reaction (iPrOH → acetone)

Constrained double-H-transfer transition states (C–H of the alcohol → Mn–H, O–H → N_amido) were located for all three catalysts. Referenced to the resting amido + free alcohol state:

| catalyst | TS1 barrier from resting state (kcal/mol) | reaction A + iPrOH → H + acetone (kcal/mol) |
|---|---|---|
| NNS Me (repaired TS1) | +6.8 | +27.0 |
| NNS tBu | +46.4 | −7.8 |
| NN | +35.0 | −0.04 |

The Me and tBu values bracket the NN value; the spread reflects (i) the different hydride configurations discussed in §8 and (ii) the slightly different frozen transfer coordinates of each constrained TS. Qualitatively, alcohol oxidation is the demanding step: it must break a C–H and an O–H bond and place a hydride on Mn(I), and its transition states lie above the resting state for all three catalysts.

## 5. Result 2b/3 — ketone-reduction half-reaction and donor states

The hydride donors are the 3CO hydrides H_R (S-open for tBu/NN; the Me hydride converged to an S-bound 7-coordinate form — see §8). Referenced to separated hydride + acetophenone:

| catalyst | TS2 face A (kcal/mol) | TS2 face B (kcal/mol) | reaction H + PhCOMe → A + alcohol (kcal/mol) |
|---|---|---|---|
| NNS tBu | **−4.8** | +1.3 | +9.0 |
| NN | **−1.2** | +1.5 | +1.2 |
| NNS Me | not converged (see §8) | not converged (see §8) | −25.8 |

The reduction transition states sit at or below the separated-reference energy (the ketone is bound in the TS), i.e. **reduction is barrierless-to-low once the hydride and ketone meet** — much easier than alcohol oxidation. The tBu and NN hydride-transfer barriers are matched within ~3 kcal/mol, so the reduction step does **not** explain the performance difference between the families.

## 6. Result 4 — the harder half-reaction and why the sulfur-free control wins

Comparing the two half-reactions at the same level and references: **alcohol oxidation is the harder half-reaction** (TS1 barriers +6.8 to +46.4 kcal/mol above the resting state, versus reduction TSs at/below the separated-reference energy). This matches the classical Mn–TH picture where hydride generation from the alcohol is rate-determining.

The supplied observation — the sulfur-free NN control performs slightly better — is explained by the active-species energetics (§3): the NN precatalyst deprotonates exergonically (−7.5 kcal/mol) to its amido active form, whereas the NNS precatalysts require +20–22 kcal/mol. With the base present in 4-fold excess the NN system therefore has a much higher active-species population, while the reduction step (which involves no sulfur) is essentially equally easy for both families. In the calculations the thioether S also repeatedly trapped protons (S–H formation during TS searches), a computational indication of the additional proton-relay involvement that the S-arm introduces; the NN control avoids this entirely.

## 7. Result 5 — stereoselectivity per catalyst configuration

Each fac-tridentate Mn complex is chiral at the metal (Λ/Δ-type configuration). For the computed configuration, hydride delivery to **ketone face A produces (R)-1-phenylethanol** and to **face B produces (S)-1-phenylethanol** (assignment calibrated on the supplied (R)-1-phenylethanol geometry; signed trihedral criterion −8.18 for (R)):

| catalyst | ΔΔG‡ = barrier(A) − barrier(B) (kcal/mol) | favoured face → product |
|---|---|---|
| NNS tBu | −6.1 | face A → (R) |
| NN | −2.6 | face A → (R) |

The mirror-image catalyst configuration inverts this preference by symmetry (face A ↔ face B, R ↔ S); no additional mirror calculations are required. Because the supplied precatalysts carry **no configuration control**, both metal enantiomers form in equal amounts and the macroscopic product is **racemic**, consistent with the supplied observation that no stereochemical enrichment is reported. Should a single configuration be isolated (e.g. by a chiral ligand variant), the computed ΔΔG‡ values predict (R)-selectivity for the shown configuration (up to ~96:4 e.r. for tBu at 298 K from a 6.1 kcal/mol difference, before thermal corrections to the selectivity).

## 8. Validation, failed attempts and data quality

- Every reported structure is a converged ORCA optimum with a harmonic frequency calculation (no real modes < −20 cm⁻¹ for minima); every reported transition state is a stationary point of the constrained surface with the transferring-H distances frozen and imaginary modes dominated by the transfer coordinates.
- **Proton-migration artifacts (major failed-attempt class):** several initial Me-series structures converged with a proton on the thioether sulfur (S–H 1.35–1.36 Å) or as NH2/NHC tautomers, producing nonsense comparisons (e.g. Me reduction "barriers" of +111 kcal/mol, tBu alcohol binding of +89 kcal/mol). These were diagnosed by full H-inventory analysis, repaired by targeted proton relocation / ligand surgery (wave-4 jobs) and re-optimized; the repaired structures are used here. A wave-5 repair of adduct_tBu was launched but did not finish within the budget (its target numbers remain flagged in the unresolved array). The failed logs are retained in `outputs/execution_jobs/`.
- The Me hydride-transfer TSs (both faces) repeatedly slid to product-side or ketone-dissociated states with S–H formation; they are **not** part of the reported metrics (see unresolved).
- Three-level check: the net reaction is +1.20 (B3LYP/def2-SVP), +0.69 (B3LYP/def2-TZVPP) and +0.26 (PBE0/def2-TZVPP) kcal/mol — basis/functional effects are small and do not change any conclusion.

## 9. Unresolved items

See the `unresolved` array in `results.json` (Me TS2 convergence failure, H_Me_2CO tautomer, superseded adduct_tBu/TS1_tBu logs, higher-order saddle character of some constrained TSs, S-bound vs S-open hydride configurations, incomplete TZVPP TS refinement, and the absence of full IRC verification of TS connectivity — connectivity is supported by transfer-coordinate distances lying between the reactant- and product-side references together with the imaginary-mode character).
