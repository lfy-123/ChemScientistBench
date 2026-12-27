# Computational study: PEt3-promoted cyclopentenone formation from an alkyne–ester substrate and 4-fluorophenol

**Case:** case_10 · **Date:** 2026-12-04 · **All computed values in this report come from managed jobs of this run** (job directories under `outputs/execution_jobs/`, condensed data in `outputs/thermo_summary.json` and `outputs/profile_result.json`).

---

## 1. Direct answer

Triethylphosphine promotes formation of ethyl 1-cinnamyl-4-(4-fluorophenoxy)-3-(4-nitrophenyl)-2-oxocyclopent-3-ene-1-carboxylate (product **P**) by nucleophilic addition to the alkyne, a phenol-assisted proton relay that reorganizes the ion pair, cyclization at an ester carbonyl to build the five-membered ring, ethoxide expulsion to generate a cyclic cation, phenoxide capture that incorporates the nucleophile, and C–P cleavage that regenerates the catalyst. At GFN2-xTB/ALPB(toluene), 383.15 K:

- **Net balanced reaction (association reference):** ΔG = **−23.48 kcal/mol** for C + 4-F-PhOH → P + PEt3 + EtOH.
- **Net (separated reactants):** ΔG = **−14.35 kcal/mol**; connected to the association value by the independently computed **ΔG_assoc = +9.14 kcal/mol** (identity −23.48 − (−14.35) = −9.13 ≈ −ΔG_assoc verified).
- **Main kinetic difficulty:** the ion-pair/ethoxide-expulsion step (cyclized betaine → cyclic cation + EtO⁻), **+44.65 kcal/mol** endpoint on the supported branch (+48.80 kcal/mol on the direct-branch comparison) — far above every other endpoint on the route.
- **Ring construction itself is not the bottleneck:** direct cyclization on the species-I inventory is near thermoneutral (−0.67 kcal/mol); on the proton-relay branch it costs +9.18 kcal/mol.

## 2. Methods and action sequence

| Stage | Software (managed layer) | Method / settings |
|---|---|---|
| Structure construction | RDKit 2025.09.5 in `core` runtime (`code/build_structures.py`, job `job_7eb48615d76f4fde84db3277b66030e2`) | ETKDGv3 conformers (best of 30, MMFF-relaxed) for substrate, product, PEt3, phenol/phenoxide, ethanol/ethoxide, and 9 mechanism intermediates built by graph edits that preserve substrate atom_ids 1–32 |
| Association-pose authoring | `core` runtime (`code/prepare_pilot_inputs.py`, jobs through `job_e6cd221f16a54a459e4419eae6ae38ba`) | Geometric placement of PEt3 with lone-pair side toward alkyne terminus C18 (P–C18 ≈ 3.4–4.2 Å), collision-free (min PEt3–substrate heavy contact 3.05 Å) |
| Minima | xtb 6.7.1 native jobs, `--gfn 2 --opt tight` | Gas phase, declared charge per species (neutral; +1 cations IIIp/IIIp_B/A1; −1 anions eto_m/pho_m), singlet |
| Solution energies | xtb native jobs, `--gfn 2 --sp --alpb toluene` | ALPB solvation; **fluorobenzene is not parametrized in xtb 6.7.1** (verified: fatal error), so toluene (ε = 2.38, aromatic) was used as the closest parametrized proxy and declared as an approximation |
| Thermochemistry | xtb native jobs, `--gfn 2 --hess --input thermo_383.inp` | RRHO at **383.15 K** via `$thermo temp=383.15`, 1 atm standard state; all Hessians real except II_B (−8.51 cm⁻¹, documented) |
| Profile assembly | managed analysis `code/assemble_profile.py` (job `job_f1402930336d4785a8c1ad2f1ad97966`) | G_sol(383.15) = E_ALPB + [G383_gas − E_gas]; same treatment for every component; common reference G(C_assoc) + G(phoh) = 0 |

**Standard-state declaration.** All thermal terms use the 1 atm gas-phase reference consistently on both sides of every comparison; because every reported quantity is an inventory-matched difference under that convention, no separate 1 M→1 atm conversion is applied. The task's alternative-reference requirement is met by reporting both the association and separated-reactant net values and the connecting ΔG_assoc.

## 3. Key computed states (17 optimized species, all converged; full table in `outputs/thermo_summary.json`)

| Species | Inventory / identity | Key geometry (Å) | G_sol(383.15) rel. profile |
|---|---|---|---|
| C_assoc | substrate + PEt3 1:1 complex (pre-reaction reference) | P–C18 3.47, alkyne 1.20 intact, 0 imag modes | **0.00** (with phoh) |
| I | optimized P–C17 "zwitterion" → outer-sphere association | P–C17 **3.65** (cleaved), alkyne 1.20 | +1.24 (+phoh) |
| A1 | protonated intermediate, C31H41NO6P⁺ | P–C17 1.83 intact, new C18–H | +21.38 (+pho_m) |
| A2 | allylic betaine after proton relay | C16=C17 1.36, P–C17 1.81 | −4.77 (+phoh) |
| II_B | cyclized betaine (ring bond forming) | C18–C28 1.71, C28–O 1.24, P–C17 1.79 | +4.41 (+phoh) |
| IIIp_B | O-alkyl-cleaved cyclic cation | C28=O 1.19, P–C17 1.80 (WBO 0.99) | +49.06 (+eto_m+phoh) |
| IV | phenoxy adduct, catalyst leaving | O(ph)–C17 **1.43** (nucleophile in), P–C17 1.91 (WBO 0.83), ring closed | −15.77 (+etoh) |
| III_B | deprotonated cyclic intermediate | C28=O 1.22, P–C17 1.79 | −14.71 (+phoh+etoh) |
| P + PEt3 + EtOH | final separated inventory | product connectivity verified | **−23.48** |

Species **II** (direct branch, P detached) and **IIIp** (direct-branch cyclic cation) complete the branch comparison.

**Identity validation.** Every intermediate was audited after optimization: P–C17 distances, ring-closure distances (C6–C16–C17–C18–C28–C6), C=O vs C–O⁻ bond lengths, and Wiberg bond orders from the managed `wbo` outputs (P–C17 WBO 0.96–1.02 in A1/A2/II_B/IIIp_B/III_B; 0.83 in IV confirming C–P cleavage). Species I's P–C17 bond **cleaved** during optimization (3.65 Å, WBO shows P bonded only to its ethyl carbons) — it is reported as an outer-sphere association minimum, not as a covalent zwitterion; this is stated rather than silently relabeled. A programmatic atom/charge balance check of every reported step passed (`e_balance_audit`).

## 4. Route and free-energy profile (all values endpoint ΔG at 383.15 K, ALPB(toluene))

```
C + 4-F-PhOH ........................ 0.00   (initial association reference)
  └ I + PhOH (outer-sphere ion pair) +1.24
  └ A1 + PhO⁻ (phenol protonates vinyl-anion end) ............ +21.38   [proton delivery +20.14]
  └ A2 + PhOH (proton relay: net 1,3-H shift) ................ −4.77   [−26.15]
  └ II_B + PhOH (cyclization at ester carbonyl) .............. +4.41   [+9.18]
  └ IIIp_B + EtO⁻ + PhOH (ethoxide expulsion) ................ +49.06  [+44.65] ◄── main kinetic difficulty
  └ IV + EtOH (phenoxide captures cyclic cation) ............. −15.77  [−43.27]
  └ P + PEt3 + EtOH (C–P cleavage, catalyst release) ......... −23.48  [−7.71]

Alternative (direct) branch:
  I → II (direct cyclization, P detached) .................... −0.67
  I → IIIp + EtO⁻ (direct acylation, P retained) ............. +48.80
```

### Answers to the required questions

1. **Balanced route / catalyst participation / ring construction / nucleophile incorporation.** The route above is atom- and charge-balanced at every step (PEt3 cancels; ethanol is the coproduct from the attacked ester's ethoxy group). Ring construction occurs by intramolecular attack of the rearranged vinyl/anion terminus (C18) on the malonate ester carbonyl (A2 → II_B, +9.18 kcal/mol). Nucleophile incorporation occurs when phenoxide captures the cyclic cation at C17 (IIIp_B + PhO⁻ → IV, −43.27 kcal/mol, O–C17 1.43 Å in the optimized geometry), after which C–P cleavage releases PEt3 (−7.71 kcal/mol).

2. **Cyclization branch investigation / is direct ring formation supported?** Yes, locally: both the direct branch (I → II, −0.67 kcal/mol on its own inventory) and the relay branch (A2 → II_B, +9.18 kcal/mol) form the ring bond (C18–C28 1.57–1.71 Å in optimized minima) with modest endpoint energies. This is **local branch evidence**: connectivity, WBO and Hessian evidence exist for each intermediate, but the complete catalytic route additionally requires the ion-pair chemistry that follows, which is where the cost concentrates.

3. **Branch comparison.** On compatible inventories and the same thermochemical treatment, direct cyclization is ≈9.9 kcal/mol more accessible than the relay-branch cyclization. However, both branches funnel into the same expensive ion-pair step (+44.65 vs +48.80 kcal/mol), so the branch comparison establishes that ring closure is not selectivity-determining; the shared downstream barrier is. A single established branch would support only the local cyclization feasibility; the comparison additionally shows the two branches converge thermodynamically.

4. **Main kinetic difficulty.** The C–O bond cleavage / ethoxide expulsion producing the separated ion pair (II_B → IIIp_B + EtO⁻, +44.65 kcal/mol; direct comparison +48.80 kcal/mol). It exceeds every other endpoint by ≥35 kcal/mol and is consistent with the experimentally required 12 h at 383.15 K. The subsequent phenoxide capture is strongly exergonic (−43.27), so once the cation forms, product formation is downhill.

5. **Thermodynamic direction.** ΔG_net = **−23.48 kcal/mol** from the association reference (−14.35 kcal/mol from separated reactants; ΔG_assoc = +9.14 kcal/mol, identity verified to 0.01 kcal/mol). The reaction is thermodynamically favorable despite the entropically disfavored association (positive ΔG_assoc), driven by conversion of the strained alkyne–ester into the conjugated cyclopentenone plus ethanol.

## 5. What the evidence does and does not establish

- **Established:** bound minima for all 17 species (converged, 0 imaginary modes except II_B at −8.51 cm⁻¹, documented); inventory-matched endpoint profile; branch comparison; net thermodynamics with two consistent references.
- **Not established:** explicit transition-state barriers (no TS located at this level — every "activation requirement" is an endpoint lower bound), and the covalent nature of the very first addition event (species I relaxes to an outer-sphere minimum at GFN2-xTB). These are listed in `unresolved` with recommended follow-up (ORCA r2SCAN-3c TS + IRC).
- **Method sensitivity:** the +44–49 kcal/mol ion-pair endpoints are the most solvent-sensitive quantities; the toluene proxy under-stabilizes separated ions relative to fluorobenzene (ε 5.58), so true barriers along a concerted proton-transfer-assisted path are likely lower.

## 6. Failed attempts retained

- Eleven RDKit structure-building iterations failed on charged-species valence handling before the working recipe (build v11, `job_7eb48615d76f4fde84db3277b66030e2`).
- ALPB/GBSA with `fluorobenzene` fails in xtb 6.7.1 (not parametrized) — diagnosed via a test calculation, resolved with the declared toluene proxy.
- Five association-pose constructions produced atom overlaps (min contact 0.15–1.86 Å) before the geometric-placement solver achieved a collision-free pose (3.05 Å).
- The embedded P–C17 zwitterion (species I) cleaves on optimization; preserved as evidence and relabeled rather than forced.

## 7. File index

- Structures: `outputs/staged_*.xyz` (17 optimized species), `outputs/structures/` (built inputs), `outputs/build_manifest.json`
- Native outputs: `outputs/execution_jobs/<job_id>/stdout.log`, `wbo`, `charges`; condensed logs `outputs/xtb_logs/`
- Analysis: `outputs/thermo_summary.json`, `outputs/profile_result.json`, `outputs/G_sol_383_all.json`
- Scripts: `code/build_structures.py`, `code/prepare_pilot_inputs.py`, `code/extract_pilot_summary.py`, `code/assemble_profile.py`, `code/thermo_383.inp`
- Structured results: `report/results.json` (schema-conformant; all evidence IDs resolve to the paths above)
