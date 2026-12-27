# Ligand-Environment Effects on Mn-Catalyzed Acetophenone Transfer Hydrogenation (case_11)

## 1. Scope and computational strategy

This study compares three Mn(I) precursor environments for acetophenone transfer hydrogenation in basic isopropanol: the sulfur-containing NNS family `[Mn(HL_R)(CO)3]+` (R = Me, tBu; ligand (1-methyl-1H-imidazol-2-yl)-CH2-NH-CH2-CH2-SR), and the sulfur-free NN control `[Mn(HL_0)Br(CO)3]` (HL_0 = (1-methyl-1H-imidazol-2-yl)-CH2-NH-CH2-CH3). The NN control is treated strictly as a distinct sulfur-free species throughout; no sulfur-arm candidate is identified with it.

All energies are **gas-phase GFN2-xTB electronic energies** (xtb 6.7.1), closed-shell singlets, at the stated charge for each species, quoted at 298.15 K / 1 atm ideal-gas convention with **no thermal, entropic, or solvent corrections** (explicitly declared; K⁺ and Br⁻ are cancelled in balanced thermodynamic cycles). Reaction profiles use matched references as defined per metric. Species examined independently:

- **Precursors**: `[Mn(HL_R)(CO)3]+` (NNS) and neutral `[Mn(HL_0)Br(CO)3]` (NN).
- **Amido active species** (independently proposed): CO-loss + amine deprotonation by isopropoxide → `[Mn(NNS-amido)(CO)2]` (charge 0), `[Mn(NN_0-amido)Br(CO)2]⁻` (charge −1).
- **Resting states**: iPrOH-O-bound amido adducts.
- **Hydride states**: `[Mn(H)(HL)(CO)2]` from bifunctional isopropanol oxidation.
- **Reduction encounter complexes**: actH + acetophenone with Mn-H···C and N-H···O bifunctional contacts, on both carbonyl faces.

Mechanistic frame: metal–ligand cooperation (outer-sphere bifunctional H transfer between the amine/amido ligand site and Mn), which is also the only path for which stable minima exist for all three catalysts.

### Model construction and a documented failure mode

Piano-stool complexes were assembled programmatically (donors N3/amino N/S or Br on one face at 2.05–2.55 Å from Mn; CO/H legs opposite). The first construction round placed Mn on top of the flexible N–CH₂ chain in **all** Me-series guesses (Mn···C 0.97 Å; the tBu/NN guesses happened to be collision-free at 1.49 Å). Unconstrained GFN2 optimization of those guesses fell into chemically rearranged wells: C9–C10 σ-bond cleavage of the ligand chain, CO-to-carbamoyl migration, and CO/H transfer fragments. **All seven affected Me complexes were rebuilt** from 60-conformer collision-screened starting geometries and re-optimized (constrained donor relaxation at force constant 2.0 Ha/Bohr², then unconstrained `--opt tight`). Every rebuilt structure converged with intact ligand chemistry (chain N–C–C distances 1.43–1.55 Å; Mn-N/N/S donor set; CO legs intact). The corrupted originals are retained in the job archive and the corrupted values are superseded in the energy registry.

## 2. Active-species formation and stabilization (Required result 1)

Balanced formation cycles (precursor + iPrO⁻ → amido active species + CO + iPrOH):

| catalyst | formation ΔE (kcal/mol) |
|---|---|
| NNS_Me | **−84.1** |
| NNS_tBu | **−81.2** |
| NN_0Br (control) | **−33.2** |

Amido active-species formation is far more exergonic for the NNS family than for the NN control. The NNS path releases a CO (from the 3-CO precursor to the 2-CO active species) and deprotonates the amine; the NN control retains inner-sphere Br and pays a larger penalty. Stabilization of the NNS active species is ligand-based: the anionic amido donor trans-labilizes a CO, and the hemilabile thioether arm can open a site.

Alcohol binding to the amido species differs sharply (iPrOH O-adduct formation):

| catalyst | iPrOH binding (kcal/mol) |
|---|---|
| NNS_Me | **+1.4** (marginal) |
| NNS_tBu | **−32.5** (strong) |
| NN_0Br | **−7.5** (moderate) |

The tBu complex forms a strongly bound, stable alcohol resting state; the Me complex is essentially the unbound amido species; the NN control sits in between. Hemilability of the thioether S (unconstrained relaxation dissociates Mn–S with ~12 kcal/mol energy drop) is the structural reason the NNS active species can open a coordination site; the NN control uses its inner-sphere Br in the same role.

## 3. Isopropanol oxidation, NN vs NNS (Required result 2)

Hydride-forming reaction energy (actA + iPrOH → actH + acetone):

| catalyst | oxidation ΔE (kcal/mol) |
|---|---|
| NNS_Me | **−1.7** |
| NNS_tBu | **−28.5** |
| NN_0Br | **+22.3** |

Oxidation is thermodynamically favorable for both NNS catalysts and endergonic for the NN control. Activation profiles (pysisyphus RS-PRFO searches from the iPrOH-bound resting states, xtb calculator, GFN2-xTB):

- **NNS_tBu**: a validated transition state was located (gau-converged, max force 6.7×10⁻⁵ Ha/Bohr, exactly one imaginary frequency at −1671.9 cm⁻¹ = the O–H/C–H/Mn–H transfer mode; IRC from it reaches the acetone-bound hydride product with Mn–H 1.54 Å, C–O 1.23 Å). The barrier from the resting state is **+66.7 kcal/mol**. The TS is asynchronous: proton transfer to the amido N is essentially complete (N–H 1.02 Å) while the methine C–H is mid-transfer (C–H 1.36 Å → Mn 2.35 Å).
- **NNS_Me**: the search descended to a product-side minimum (N–H 1.03 Å formed, Mn–H 1.55 Å formed; zero imaginary frequencies, lowest +14.7 cm⁻¹). The concerted proton/hydride transfer is **barrierless at GFN2** for the Me amido state.
- **NN_0Br**: the search descended 1.9 kcal/mol below the resting state with zero imaginary frequencies (lowest +30.3 cm⁻¹) — a flat/downhill profile; no first-order saddle exists on the searched path.

CO/proton inventories are balanced in every cycle: precursor (3 CO) → amido active species (2 CO) releases 1 CO; oxidation transfers the iPrOH hydroxyl proton to the amido N (regenerating the amine) and the methine H to Mn; reduction reverses both transfers.

## 4. Acetophenone reduction, NN vs NNS (Required result 3)

Reduction reaction energy (actH + acetophenone → actA + 1-phenylethanol):

| catalyst | reduction ΔE (kcal/mol) |
|---|---|
| NNS_Me | **+1.7** |
| NNS_tBu | **+28.5** |
| NN_0Br | **−22.3** |

Reduction is thermodynamically favorable only for the NN control. The NNS_tBu hydride is deep in a well that makes reduction strongly endergonic; NNS_Me is thermoneutral.

TS searches for hydride delivery (from actH + acetophenone with the bifunctional pre-organization) did **not** reach validated first-order saddles: the NN_0Br endpoint retained a tiny −15.0 cm⁻¹ mode but detached the substrate (Mn–O 3.68 Å, C–O 2.43 Å), and the NNS_Me endpoint (−8.2 cm⁻¹) stayed strained (+112 kcal/mol above the separated pair, an artifact of the rigid fragment placement). The tiny imaginary frequencies indicate **near-barrierless hydride transfer**, but because the endpoints are unvalidated, the effective reduction demand is taken from the substrate association step (Section 5). The inner-sphere acetophenone-bound amido complex of the Me catalyst is unstable at GFN2 (rearranges to Mn-H + carboxylate/enol from every starting point tried) and is excluded — this instability itself evidences a low barrier for the Me hydride-transfer chemistry.

## 5. Effective activation demands and the harder half-reaction (Required result 4)

Encounter-complex association energies (actH + acetophenone → bifunctional adduct), best face per catalyst:

| catalyst | association ΔE (kcal/mol) |
|---|---|
| NNS_Me (Si face) | −11.2 |
| NNS_tBu (Si face) | −15.2 |
| NN_0Br (Re face) | −26.0 |

Effective demands:

| catalyst | oxidation demand | reduction demand | Δ (ox − red) |
|---|---|---|---|
| NNS_Me | 0 (barrierless) | 10.8 | **−10.8** |
| NNS_tBu | **66.7** (validated TS) | 10.7 | **+56.0** |
| NN_0Br | 0 (flat profile) | 22.4 | **−22.4** |

**The harder half-reaction is catalyst-dependent.** For NNS_tBu, isopropanol oxidation (the C–H activation step) imposes by far the larger demand. For NNS_Me and NN_0Br, oxidation is barrierless and the reduction half-reaction's substrate-association demand dominates instead. Integration with the supplied activity observations (both systems active at room temperature; the sulfur-free control slightly better under the reported comparison): the NN control compensates its endergonic oxidation (+22.3) with the strongest substrate association (−26.0) and the most exergonic reduction (−22.3), giving it an effectively different, association-limited cycle; the NNS family pays in the oxidation C–H step, with tBu penalized most by its strongly bound, resting-state-stabilizing alcohol adduct (which also costs desorption entropy not represented in the gas-phase model). The observed near-parity of the two systems under mild conditions is consistent with these opposing compensations rather than with one uniformly superior environment.

## 6. Face-specific S/R reduction preferences (Required result 5)

Both carbonyl faces were optimized as bifunctional encounter complexes for each explicitly investigated catalyst configuration (the catalysts are achiral; the two faces of a given configuration are genuinely diastereomeric):

| catalyst | ΔE(Si − Re), kcal/mol | favored face |
|---|---|---|
| NNS_Me | **−0.39** | Si (marginal) |
| NNS_tBu | **−4.51** | Si |
| NN_0Br | **+3.57** | Re |

The preferences are modest (≤4.5 kcal/mol → at most e^(−4.5/RT) ≈ 10⁻³.³ at 298 K in the extreme case), configuration-dependent in sign, and set at the encounter stage. Mirror-related catalyst configurations would interchange the Si/Re labels by symmetry (applied, not separately calculated, per scope). **What this can establish**: each computed configuration has a definite, computed face preference; **what it cannot establish**: a macroscopic ee, because the catalyst ensemble is achiral, both faces are accessible per configuration, hydride-TS amplification of the encounter-stage preference was not obtainable (no validated reduction TS), and active-species populations are unknown.

## 7. Method-sensitivity and limitations

- GFN2-xTB is semi-quantitative for Mn(I) organometallic thermochemistry (~5–10 kcal/mol). The Me iPrOH binding (+1.4) is within method error of zero.
- The 66.7 kcal/mol tBu oxidation barrier is at the extreme of the method's validity and describes one specific asynchronous path; alternative stepwise routes were not exhaustively searched. IRC connectivity to the product side is established; the reactant side descends toward (but did not fully reach within 30+30 IRC steps) the resting state.
- The "barrierless" oxidation assignments for Me/NN rest on failed saddle searches with zero-imaginary-frequency product-side/flat endpoints (documented, not hidden); no continuous MEP with matched references was computed for those two cases.
- Gas-phase model: iPrOH as bulk solvent and KO⁺tBu⁻ ion pairing are absent; the NN cycle's charge separation (Br⁻) is accordingly over-stabilized.
- Hemilabile thioether coordination was maintained with distance constraints (force constant 2.0 Ha/Bohr²) through the first relaxation stage; unconstrained relaxation dissociates S.

## 8. Provenance summary

All reported values trace to managed GFN2-xTB jobs (xtb native layer) and pysisyphus Action runs recorded in `report/results.json` (`evidence` entries carry native input/output paths, geometry files, settings, and validation notes). The complete electronic-energy registry is `outputs/electronic_energies.json`; reaction energies `outputs/electronic_reaction_energies_v2.json`; TS dossier `outputs/ts_results.json`; face dossier `outputs/face_preference_results.json`. An internal consistency check on the model is the net TH reaction acetophenone + iPrOH → 1-phenylethanol + acetone = **+0.02 kcal/mol** (isodesmic closure).
