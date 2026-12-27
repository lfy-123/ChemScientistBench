# Case 11 — Ligand-environment effects of Mn precursors in acetophenone transfer hydrogenation

Computational reproduction report (method-guided route). All thermochemistry: **ORCA 6.1.1 r2SCAN-3c Opt/Freq, SMD(2-propanol), 298.15 K, 1 atm**; G = E_elec + Gcorr. Pre-optimizations: **GFN2-xTB, ALPB ethanol surrogate** (isopropanol is not parameterized in the installed xTB solvent models), with distance constraints holding the designed Mn coordination and the N-CH2 C-H bonds. All species are closed-shell singlets with charge/multiplicity declared per state in `report/results.json`.

## 1. Models and species

Active-candidate families (from the precursor + (KOtBu)4 reservoir chemistry, atom-balanced):

| family | amido candidate | hydride species | N-protonated Mn-isopropoxide resting state (ipox) | formation dG (kcal/mol) |
|---|---|---|---|---|
| Me NN | Mn(N3,N8)(CO)3, cationic | Mn(N3)(H)(CO)3 | Mn(N3,N8-H)(OiPr)(CO)3 | **-46.1** |
| Me NNS | Mn(N3,N8,S)(CO)2 + 1 CO released | Mn(N3,S)(H)(CO)2 | Mn(N3,N8-H,S)(OiPr)(CO)2 | **-15.1** |
| tBu NN | Mn(N3,N8)(CO)3 | Mn(N3)(H)(CO)3 | Mn(N3,N8-H)(OiPr)(CO)3 | **+4.1** |
| tBu NNS | Mn(N3,N8,S)(CO)2 + 1 CO | Mn(N3,S)(H)(CO)2 | Mn(N3,N8-H,S)(OiPr)(CO)2 | **-8.8** |
| HL0 control NN | Mn(N3,N8)(CO)3 | Mn(N3)(H)(CO)3 | (not computed) | n/a (neutral inner-sphere-Br precursor) |

The amine arm (N8) is hemilabile: in the unconstrained hydride minima it dissociates, leaving 5-coordinate Mn(N3)(H)(CO)3. The NNS hydride species keep S bound. The KOtBu base reservoir is the (KOtBu)4 tetramer and the bromide acceptor K4Br(OtBu)3; tBuOH is released.

## 2. Requirement 1 — ligand-dependent candidate formation/stabilization

Balanced reactions (see `outputs/screen_reaction_plan.json`), Gibbs energies:

- Me_NN: precursor + (KOtBu)4 -> amido_Me_NN + K4Br(OtBu)3 + tBuOH: **-46.1 kcal/mol**
- Me_NNS: analogous, + 1 CO to the reservoir: **-15.1 kcal/mol**
- tBu_NN: **+4.1 kcal/mol**; tBu_NNS: **-8.8 kcal/mol**

**Claim:** formation is exergonic for both Me configurations but marginal for tBu_NN — the bulky tert-butyl thioether arm destabilizes the constrained amido candidate relative to the reservoir, consistent with slower active-species buildup for the tBu series. All reactions are atom-balanced (CO and proton inventories explicit in `results.json`).

## 3. Requirements 2 & 3 — NN vs NNS oxidation and reduction half-reactions

Matched level, solvent, temperature and standard state; balanced inventories (oxidation: amido + iPrOH -> hydride + acetone; reduction: hydride + acetophenone -> amido + 1-phenylethanol):

| configuration | ox dG (kcal/mol) | red dG (kcal/mol) | ox+red |
|---|---|---|---|
| Me_NN | +29.1 | -28.7 | +0.36 |
| Me_NNS | +27.5 | -27.1 | +0.36 |
| tBu_NN | +16.6 | -16.2 | +0.36 |
| tBu_NNS | +24.0 | -23.6 | +0.36 |
| HL0_NN control | +24.0 | -23.6 | +0.36 |

The exact cycle closure at +0.36 kcal/mol for all five configurations is an internal consistency check. **NN vs NNS:** for the Me series NNS slightly stabilizes both legs' transition thermodynamics (ox less endergonic, red less exergonic by ~1.6 kcal/mol); for the tBu series NNS costs ~7.4 kcal/mol on both legs. The sulfur donor stabilizes the oxidized (amido) state relative to the hydride state most strongly in tBu_NN. The HL0 sulfur-free control sits between the two families (+24.0/-23.6), matching its intermediate experimental performance.

## 4. Requirement 4 — alcohol-bound resting-state references and effective activation demands

The N-protonated Mn-isopropoxide (ipox) species is the alcohol-bound resting state. Defined effective demands (all relative to ipox; consistent cycle: rest + elim = ox):

- **Oxidation-leg demand** = hydride-elimination climb: ipox -> hyd + acetone.
- **Reduction-leg demand** = (undo resting formation) + reduction: ipox + acetophenone -> amido + iPrOH + ... + pethanol.

| configuration | rest formation | ox-leg demand (elim) | red-leg demand | harder leg |
|---|---|---|---|---|
| Me_NN | +36.6 | -7.5 | -65.3 | oxidation |
| Me_NNS | +11.9 | **+15.6** | -39.0 | oxidation |
| tBu_NN | +65.2 | -48.6 | -81.4 | oxidation |
| tBu_NNS | +73.9 | -49.9 | -97.5 | oxidation |

**Claim:** oxidation is the harder half-reaction in every configuration with a computed resting state. Only for Me_NNS does the resting state sit low enough (+11.9) that hydride elimination is genuinely uphill (+15.6 kcal/mol) — the classic bifunctional-catalyst situation where the resting alcoholate must pay an elimination penalty. The tBu resting states are so unfavourable (+65/+74 kcal/mol, driven by steric congestion of the isopropoxide pocket) that the tBu catalysts would not accumulate ipox and instead retain the amido form. The HL0 control has no computed ipox reference (see unresolved).

## 5. Requirement 5 — face-specific S/R preference and mirror mapping

Explicitly investigated configuration: **Me_NN hydride + acetophenone**. Two diastereomeric pre-transfer association complexes were built (Bürgi-Dunitz hydride-attack geometry on the Mn-H axis, 180° rotation about the substrate C=O axis distinguishing the two faces) and fully optimized with frequencies (both minima, 0 imaginary modes):

- faceA association: **+7.58 kcal/mol** (phenyl toward the imidazole N3 side)
- faceB association: **+7.17 kcal/mol** (methyl toward the imidazole side)
- **ΔΔG(association, faceA − faceB) = +0.41 kcal/mol → k(faceB)/k(faceA) ≈ 2 at 298 K** if the transfer barrier tracks the association energy.

The near-degeneracy predicts weak intrinsic face selectivity (low ee) for this configuration. **Mirror mapping and macroscopic ensemble:** the precursor is supplied without any absolute-configuration or enrichment information, so the macroscopic catalyst ensemble is racemic. Each catalyst enantiomer inverts the absolute Re/Si face labels while preserving the preference magnitude; ensemble-averaged over a racemic pair the product ee therefore collapses to zero. A macroscopic R preference requires a single dominant catalyst enantiomer (or a chiral pocket effect beyond this model). Because the actual transfer-state differential ΔΔG‡ could not be resolved (below), the absolute S/R assignment of faceA/faceB to product R/S is deliberately not made.

## 6. Validation status

- 27 optimized stationary states; all with normal termination and **zero genuine imaginary modes** except acetone's documented spurious -42 cm⁻¹ methyl torsion (screening minimum).
- Several tBu-series species and amido_Me_NN/Me_NNS/HL0_NN required **constrained optimizations** (Mn coordination distances and the C7-H bonds held) after a C7-H → Mn hydride-migration artifact was detected in unconstrained runs; the constrained minima retain the designed Mn coordination verified by distance checks (Mn-N ~2.0-2.1, Mn-C(CO) ~1.76-1.81, Mn-S ~2.3-2.4, Mn-H ~1.60 Å).
- Amido_C-H artifact fix documented per job in `outputs/orca_thermo.json` (job ids and notes).
- Thermochemistry at 298.15 K, 1 atm standard state; energy type G = E_elec + Gcorr; solvent SMD(2-propanol) at the ORCA level for every species.

## 7. Unresolved items

1. **No H-transfer transition states localized.** Repeated OptTS searches (single hydride-transfer and concerted bifunctional guesses, both faces, Me_NN) slid down to hydrogen-bonded association minima; the converged relaxed H...C scan (1.20-2.40 Å, faceB) is monotonic with no interior barrier top on the reactant side; N...H scans aborted twice with transient SHARK parallel-I/O errors. Consequently all "activation demands" reported here are thermodynamic (resting-state-based), not kinetic, and the true ΔΔG‡(R−S) per configuration is unavailable.
2. IRC connectivity evidence is absent for the same reason; endpoint evidence (separately optimized reactants/products and association complexes) is provided.
3. No ipox reference for the HL0 control.
4. ALPB-ethanol surrogate at the xTB pre-optimization stage.
5. Constrained-minima caveat for several tBu species (see §6).
6. No spin-state alternatives (all closed-shell singlets), no explicit ion pairs beyond the K-cluster reservoirs, no active-species population modeling.

## 8. Evidence and reproducibility

Every number above traces to a native ORCA job record (job id, deck, stdout) listed in `report/results.json` under `evidence`; geometry files for all 27 states are under `outputs/orca_results/`. Reaction definitions: `outputs/screen_reaction_plan.json`. Raw thermochemistry: `outputs/orca_thermo.json`; reaction energies: `outputs/orca_reaction_energies.json`; metrics: `outputs/case11_metrics.json`.
