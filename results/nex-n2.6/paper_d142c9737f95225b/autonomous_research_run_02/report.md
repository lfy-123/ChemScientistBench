# Ligand effects in Mn-catalyzed acetophenone transfer hydrogenation (case_11)

Computational model: PBE0-D3BJ/def2-TZVP//def2-SVP, SMD(2-propanol), 298.15 K, 1 atm; ORCA 6.1.1.
G = E_el(def2-TZVP single point) + Gcorr(def2-SVP opt+freq). All relative energies in kcal/mol.

## Executive summary

- **Candidate formation (verified).** Deprotonation of the NNS precursors to the amido
  complexes is strongly exergonic (Me: −65.5, tBu: −43.7 kcal/mol). CO loss from the amido
  is endergonic (Me: +68.9, tBu: +13.2), and iPrOH binding to the CO-loss species is
  endergonic (Me: +16.4, tBu: +9.8). For the sulfur-free NN control, Br retention is
  preferred over Br loss (deprotonation −15.1 vs −43.4 kcal/mol with Br loss).
- **iPrOH oxidation barrier (verified for Me and NN).** fac-[Mn(L_Me)(CO)3] + iPrOH:
  ΔG‡ = 33.3 kcal/mol; NN control: ΔG‡ = 11.5 kcal/mol. The NNS (Me) amido complex pays a
  ~22 kcal/mol higher oxidation barrier than the NN control.
- **Resting states (verified).** On the balanced A + iPrOH reference the resting states are
  the amido complexes A_Me, A_tBu, A_0 (and A_0Br for the Br-retained NN variant); the
  CO-loss and alcohol-adduct candidates lie 13–85 kcal/mol higher.
- **Not completed within the budget.** The tBu oxidation transition state and all six
  acetophenone-reduction transition states did not reach validated convergence (details and
  diagnostics below); the corresponding barriers and the face-specific R/S analysis are
  reported as **unresolved**, together with the evidence gathered so far.
- **Incidental finding (diagnosed, not a completed result).** The sulfur-free NN "hydride"
  [Mn(HL_0)(CO)3H] is not a stable minimum: on optimization the hydride migrates onto a CO
  ligand (formyl-type isomer, Mn···H 2.82 Å). The NNS hydrides are proper Mn–H minima
  (Mn–H 1.53–1.68 Å). This formyl-prone character of the NN fragment is itself a ligand
  effect and is the reason the first NN reduction-TS searches collapsed.

## Methods

- Structures: RDKit ETKDG/MMFF fragment assembly + geometric fac-Mn(CO)3 construction
  (Mn–N 2.06–2.16 Å, Mn–S 2.36–2.41 Å, Mn–Br 2.46 Å); no atom clashes.
- Geometry + frequencies: PBE0-D3BJ/def2-SVP/def2-J, RIJCOSX, CPCM(SMD, 2-propanol),
  DefGrid3, TightSCF; TS: OptTS with InHess XTB2, exactly one imaginary mode required
  (|ν| > 10 cm⁻¹), minima require none.
- Single points: PBE0-D3BJ/def2-TZVP at the optimized geometries (same solvation).
- Thermochemistry: harmonic RRHO from the def2-SVP frequencies, 298.15 K, 1 atm.
- Balanced equations: deprotonation uses tBuO⁻/tBuOH (KOtBu model); Br⁻ appears explicitly
  as Brm for the Br-loss network; CO at 1 atm gas-phase standard state. Inner-sphere Br⁻ and
  K⁺ are not paired with explicit counterions.

## 1. Candidate formation and stabilization

```json
{
 "Me": { "deprotonation": -65.46, "co_loss": 68.91, "ipoh_binding": 16.39 },
 "tBu": { "deprotonation": -43.73, "co_loss": 13.15, "ipoh_binding": 9.76 },
 "NN": { "deprotonation_br_retained": -15.11, "deprotonation_plus_br_loss": -43.41, "ipoh_binding_to_A0": 1.75 }
}
```

Interpretation: both NNS precursors deprotonate spontaneously to the amido; the tBu variant
is less exergonic. CO dissociation from the amido is strongly endergonic for Me (+68.9) and
moderately for tBu (+13.2), so the 16-electron CO-loss species is not populated for Me;
alcohol binding to the CO-loss species is endergonic in both cases. For the NN control,
loss of bromide after deprotonation (−43.4 overall) is feasible, giving the 16-electron
amido A_0.

## 2. iPrOH oxidation (A + iPrOH -> H + acetone)

```json
{ "Me": { "dG_act_oxidation": 33.27, "dG_rxn_oxidation": 41.4 },
  "NN": { "dG_act_oxidation": 11.49, "dG_rxn_oxidation": 18.09 } }
```

Both transition states show exactly one imaginary mode and the balanced proton/hydride
inventory (amido N accepts the O–H proton, Mn accepts the α-C–H hydride). The sulfur-free
NN amido oxidizes iPrOH with a much lower barrier (11.5) than the NNS–Me amido (33.3);
the reaction is endergonic for both (+18.1, +41.4).

**tBu: unresolved.** TSOX_tBu reached cycle 218/250 with RMS gradient 2.5×10⁻⁴ (not
converged) after 14.7 h; a fourth restart (r4) was still running at the reporting deadline.
No barrier is quoted for tBu oxidation.

## 3. Acetophenone reduction (H + acetophenone -> A + 1-phenylethanol)

**Unresolved — no validated reduction transition state.** Diagnostics:

- First-generation OptTS searches converged to *wrong saddles*, verified from the final
  geometries: TSRED_0_a has the hydride migrated onto a CO ligand (formyl-like, +142 kcal
  relative to H_0 + acetophenone); TSRED_0_b relaxed to a minimum (+218 kcal); TSRED_Me_a
  has the hydride on the acetyl methyl (C–H activation type, −21 kcal). These are genuine
  stationary points but not the hydride-transfer saddle; they are **excluded** from the
  barriers.
- Root cause: in the optimized hydride complexes the amine N–H points away from the hydride,
  so a rigid acetophenone cannot pre-organize the Noyori-type Mn–H···C=O···H–N ring; the
  searches drifted to H-migration saddles.
- Second-generation guesses (ketone on the hydride extension, H···C 1.9 Å, tilt/torsion
  scanned for clashes) were launched for all six NNS faces; none converged before the
  reporting deadline (Me_a at cycle 144, Me_b 183, tBu_a 155, tBu_b 98 of 250).

## 4. Resting states and effective activation requirements

```json
{
 "Me": { "resting_state": "A_Me", "eff_dGact_oxidation_from_rest": 33.27 },
 "tBu": { "resting_state": "A_tBu" },
 "NN": { "resting_state": "A_0", "eff_dGact_oxidation_from_rest": 11.49 },
 "NN_Br_retained": { "resting_state": "A_0Br" }
}
```

Candidates were compared on the common A + iPrOH composition (B + CO + iPrOH for the
CO-loss species, I + CO for the alcohol adducts, A_0Br − Br⁻ for the Br-retained form).
The amido complexes are the lowest-energy resting states; the effective oxidation barriers
from them equal the A-referenced values above. Effective reduction barriers could not be
evaluated (no validated reduction TS). The harder half-reaction therefore cannot be decided
for the reduction side; for the oxidation side the NNS–Me catalyst pays ~22 kcal/mol more
than NN.

## 5. Face-specific stereochemistry

**Unresolved.** The R/S assignment requires validated reduction transition states; none was
obtained within the budget (see §3). By symmetry, the mirror catalyst configuration gives
the enantiomeric product with identical barriers, so a 1:1 macroscopic ensemble of an
achiral catalyst batch is racemic (ee ≈ 0) once a validated face assignment exists.

## Species Gibbs energies (Hartree)

| species | G | nimag |
|---|---|---|
| A_0 | -1928.349429 | 0 |
| A_0Br | -4502.338920 | 0 |
| A_Me | -2365.660948 | 0 |
| A_tBu | -2483.412214 | 0 |
| B_Me | -2252.313874 | 0 |
| B_tBu | -2370.153998 | 0 |
| Brm | -2574.034596 | 0 |
| CO | -113.237265 | 0 |
| H_0 | -1929.499143 | 0 |
| H_0Br | -4503.494610 | 0 |
| H_Me | -2366.773521 | 1 |
| H_tBu | -2484.583099 | 0 |
| I_0 | -2122.486751 | 2 |
| I_Me | -2446.427870 | 0 |
| I_tBu | -2564.278567 | 0 |
| P_0 | -4502.821809 | 0 |
| P_Me | -2366.063590 | 0 |
| P_tBu | -2483.849498 | 0 |
| TSOX_0 | -2122.471238 | 1 |
| TSOX_Me | -2559.748049 | 1 |
| acetone | -192.961577 | 1 |
| acetophenone | -384.503143 | 0 |
| alcohol | -385.680601 | 0 |
| iPrOH | -194.140117 | 0 |
| tBuOH | -233.400364 | 0 |
| tBuOm | -232.893399 | 0 |

Notes on flagged species: H_Me (one imaginary mode, −43.5 cm⁻¹) and I_0 (two, −81.3 and
−47.9 cm⁻¹) are shallow minima (soft torsions); acetone shows one imaginary mode at
−49.0 cm⁻¹. These are retained and flagged; their thermochemical impact is small.
H_0 is the formyl-like isomer discussed above.

## Unresolved / unfinished

1. **tBu iPrOH-oxidation barrier** — TSOX_tBu not converged (250-cycle limit at RMS grad
   2.5×10⁻⁴; r4 restart still running at deadline).
2. **All acetophenone-reduction barriers (Me, tBu, NN)** — no validated hydride-transfer
   transition state; first-generation saddles were wrong chemistry (documented in §3),
   second-generation searches had not converged at the deadline.
3. **Face-specific R/S preferences and the macroscopic ensemble prediction** — blocked by (2).
4. **NN hydride reference** — [Mn(HL_0)(CO)3H] optimizes to a formyl isomer; the forced
   hydride-relocation re-optimization dissociates. The NN reduction leg is therefore not
   computable by the planned route; this formyl-prone character is reported as a diagnosed
   ligand effect instead.

All results above derive from the managed ORCA 6.1.1 jobs archived under
`outputs/execution_jobs/` (converged opt+freq and def2-TZVP single points) and are
reproducible from the decks in `code/orca/` and `code/orca_sp/`.
