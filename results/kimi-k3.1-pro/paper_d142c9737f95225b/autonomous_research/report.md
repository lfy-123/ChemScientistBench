# Mn–NNS/NN transfer hydrogenation: evidence-based partial report (case_11)

## Scope and bottom line

This study tested explicit two-CO amido (A2) and amine/Mn–H donor (D) hypotheses for methyl-NNS, tert-butyl-NNS and the sulfur-free NN control. The labels A2 and D describe these particular models, not a compulsory active-state CO count. Intact NNS, S-decoordinated NNS and sulfur-free NN are separate chemical models; **HL_0 is never used as a surrogate for an S-decoordinated NNS ligand**.

The defensible results are stationary-point thermochemistry and coordination assignments. Singlet A2 is below triplet A2 for all three models, but only by 3.018 (Me), 1.882 (tBu) and 2.373 kcal mol−1 (NN) on the present free-energy surface. These are model-state energy gaps, not complete catalyst population calculations. Me A2 and tBu A2 both optimize with long Mn···S distances (4.697 and 3.759 Å), whereas Me D retains short Mn–S (2.351 Å). The reoptimized tBu D minimum is coordination-distorted (Mn···Namine = 3.627 Å, Mn···S = 3.178 Å) and is not an intact κ²-NN donor replacement.

No chemically validated, matched oxidation or reduction transition-state set was obtained. Consequently, this report does **not** assign an activation-energy ordering, a harder half-reaction, an R/S kinetic preference, or a macroscopic ee. The supplied observation—both NNS and NN are active, with NN slightly better—remains an experimental observation, not something reproduced quantitatively by these calculations.

## Computational models and energy conventions

### DFT stationary points

ORCA 6.1.1 calculations used r2SCAN-3c, TightSCF and CPCM(2-propanol), followed by geometry optimization and vibrational analysis. Electronic energies E and reported Gibbs free energies G are in hartree. Free energies are evaluated at 298.15 K and 1 atm. ORCA's ideal-gas thermal analysis was used without a 1-atm-to-1-M conversion. Its vibrational entropy uses the QRRHO treatment with a 100 cm−1 reference frequency; no separate custom low-frequency correction was applied. Thus, “G” below is an implicit-solvent, ideal-gas-thermal-contribution model free energy, not a complete solution-standard-state free energy.

### Path-generation models

Pysisyphus/GFN2-xTB calculations used ALPB(methanol). Their electronic path-image energies were used only for path generation and diagnostics. They were not mixed with ORCA/CPCM(2-propanol) Gibbs energies. Earlier native xTB attempts using `--cpcm 20.072` printed `Unknown option '--cpcm' provided` and `GBSA solvation false`; they are not validated isopropanol-solvated results.

Mechanical exit status, an optimizer's convergence message, or one imaginary frequency was never treated as sufficient validation. Connectivity, transferred-hydrogen identity and endpoint evidence were also required.

## Candidate states, formation and stabilization

### Precursors and proposed activation inventories

The supplied NNS precursors are cationic `[Mn(HL_R)(CO)3]+` with external Br−; the NN precursor is neutral `[Mn(HL_0)Br(CO)3]` with inner-sphere Br. The computed Me precursor minimum has Mn–N3 = 2.032 Å, Mn–Namine = 2.143 Å and Mn–S = 2.400 Å, with 105 real modes. The computed NN precursor minimum has Mn–N3 = 2.030 Å and Mn–Namine = 2.162 Å, with 93 real modes. Their G values are −4941.26368175 and −4503.81375107 Eh, respectively.

A balanced contact-pair activation hypothesis is

`precursor + KOtBu -> A2 + CO + tBuOH + KBr`.

For NNS, “precursor” denotes the neutral cation/Br contact-pair composition. For NN, the initial Br is inner-sphere. This inventory explicitly includes CO loss, N-deprotonation, tert-butanol and K/Br. A complete precursor-conversion ΔG was not calculated because a matching frequency-checked KOtBu reference and validated complete set of coproduct states were not available. CO, acetone, tert-butanol and a neutral KBr contact-pair reference were completed, but the KBr model is not a solvated ionic population model.

The original tBu precursor optimization was unconverged and has no usable G. A later scaffold-based repair was cancelled before convergence and had unresolved hydrogen-mapping concerns. No intact tBu precursor G is therefore reported.

### A2 spin/coordination comparison

| Model/state | E (Eh) | G (Eh) | significant imaginary modes | Coordination diagnostic (Å) |
|---|---:|---:|---|---|
| Me NNS A2 singlet | −2253.266772853154 | −2253.08020439 | none | Mn–N3 2.030; Mn–Namine 2.027; Mn···S 4.697 |
| Me NNS A2 triplet | −2253.258369218243 | −2253.07539568 | none | Mn–N3 2.019; Mn–Namine 2.028; Mn···S 4.557 |
| tBu NNS A2 singlet | −2371.157043137539 | −2370.89093873 | none | Mn–N3 2.000; Mn–Namine 2.081; Mn···S 3.759 |
| tBu NNS A2 triplet | −2371.150067041822 | −2370.88793965 | none | Mn–N3 2.014; Mn–Namine 2.028; Mn···S 3.681 |
| NN A2 singlet | −1815.794948020379 | −1815.63383226 | none | Mn–N3 2.037; Mn–Namine 2.049 |
| NN A2 triplet | −1815.786908601374 | −1815.63005001 | none | Mn–N3 2.035; Mn–Namine 2.015 |

The subtraction is `G(triplet) − G(singlet)`: +3.017511 kcal mol−1 (Me), +1.881951 (tBu) and +2.373398 (NN). These modest gaps support the singlet member of each tested pair, not exclusivity of singlet catalysis or a population prediction under reaction conditions.

### Donor models

Me D is a normal, converged minimum with G = −2254.29288220 Eh, 99 modes and no significant imaginary frequencies. It retains Mn–S = 2.351 Å and Mn–Namine = 2.162 Å. NN D is likewise a normal minimum with G = −1816.81821800 Eh, 87 modes and no significant imaginary frequencies.

The original tBu D structure had a −49.29 cm−1 mode. Reoptimization removed significant imaginary frequencies but changed coordination: Mn–Namine = 3.627 Å and Mn–S = 3.178 Å, with G = −2372.02178411 Eh. This is a valid different minimum, not evidence for the originally intended intact donor.

## Alcohol binding and isopropanol oxidation

The required oxidation mapping was kept explicit: alcohol C–H hydrogen -> Mn–H, alcohol O–H hydrogen -> ligand N–H, with acetone as coproduct and the same two-CO inventory on both sides.

The intended reaction is

`A2·iPrOH -> D + acetone`,

but the separated-state thermodynamic analogue

`A2 + iPrOH -> D + acetone`

can be evaluated without claiming that the reactant pair is a bound minimum. The resulting balanced Gibbs differences are:

- Me NNS: `G(Me D) + G(acetone) − G(Me A2) − G(iPrOH) = −24.493753 kcal mol−1`.
- Sulfur-free NN: `G(NN D) + G(acetone) − G(NN A2) − G(iPrOH) = −6.740211 kcal mol−1`.

These are overall reaction free energies for the selected models, **not activation free energies**, binding free energies or evidence for a concerted pathway. No matched tBu value is reported because its D minimum has different coordination.

Alcohol-contact construction repeatedly failed to produce a validated oxidation-ready reference. Early Me/tBu contacts optimized to Mn···Hc ≈ 7.4–7.6 Å, N···Hoh ≈ 4.1–4.2 Å and Mn–O ≈ 6.8–7.0 Å. Later side-offset NN contacts preserved alcohol bonds but relaxed to Mn···Hc = 2.225–2.715 Å and N···Hoh = 4.911–5.904 Å; they therefore do not realize the required simultaneous Mn–H/N–H transfer contact. No reliable alcohol-binding ΔG or oxidation ΔG‡ follows.

## Acetophenone reduction

The required mapping is Mn–H -> product stereocenter H and ligand N–H -> product O–H. Donor configurations and contact composition must be specified; no universal active CO count was imposed.

Three completed Me DFT `Opt Freq` calculations are real-frequency minima:

1. **Ketone/donor contact:** G = −2638.99370565 Eh; C=O = 1.230 Å, Mn–H = 1.573 Å and N–H = 1.019 Å.
2. **Alcohol-product contact:** G = −2638.98670691 Eh; C–O = 1.445 Å, transferred C–H = 1.099 Å and O–H = 0.999 Å.
3. **A second product-like contact:** G = −2638.98725501 Eh; C–O = 1.396 Å, C–H = 1.137 Å and O–H = 1.048 Å. Its input had been named as a candidate TS, but the deck used `Opt Freq`; all 150 modes are real. It is a minimum, not a TS.

These structures support the existence of reactant-like and product-like Me contact minima. They do not establish a connecting path or a reduction barrier. A separate Me DFT `OptTS` attempt reached an optimizer-convergence message but was cancelled before a complete frequency block and normal termination; it supplies no validated TS.

A GFN2 NN candidate converged with one imaginary frequency (−674.05 cm−1), but mapped IRC analysis showed N···Hn ≈ 5.35 Å and Hn–O already ≈0.97 Å. The path is hydride-only transfer with the proton already on oxygen, not the required Mn–H/N–H metal–ligand-cooperative reduction. Its later DFT `OptTS` calculation was cancelled without validated frequencies. The completed NN alcohol-contact DFT minimum has G = −2201.52046466 Eh and 138 real modes, but without a matched reactant and valid TS it cannot provide a barrier.

No validated tBu reduction pathway was obtained. Therefore no matched NN/NNS/Me/tBu reduction ΔG‡ or ΔΔG‡ is reported.

## Resting states, effective activation and the harder half-reaction

For either half-reaction, the relevant effective demand would be

`ΔG‡eff = G(TS) − G(resting state + required free substrates)`,

with all components on the same solvent/standard-state surface. Alcohol-bound or other resting-state references were not validated, and no complete matched TS set exists. Neither intrinsic nor resting-state-effective activation requirements can be compared reliably. **The harder half-reaction remains unresolved.**

## Face labels, mirror symmetry and macroscopic ee

Four constrained Me product geometries were assigned with `rdkit.Chem.rdCIPLabeler.AssignCIPLabels` using explicit coordinates/connectivity: r00 and r03 are S; r06 and r09 are R (RDKit 2025.09.5). Their constrained GFN2 product energies are not TS energies and cannot be used as kinetic preferences.

The attempted Me R-face r06 refinement was product-like and its Hessian had two imaginary frequencies (−58.91 and −33.36 cm−1), so it is not a TS. No computed `ΔΔG‡(R−S)` is available for configuration A.

The exact symmetry statement is conditional but rigorous: for a catalyst configuration A and its true mirror configuration B, corresponding pathways have equal activation free energies and opposite product CIP labels. If A were assigned to give S by a defined path, B gives R by the mirror path with the same ΔG‡. The four sampled same-catalyst contact geometries are not themselves exact mirror catalysts.

An intrinsic face preference within one configuration does not determine bulk ee. Macroscopic stereoselectivity also requires the catalyst enantiomer/diastereomer composition, relative populations and flux through all accessible pathways. No catalyst absolute configuration or stereochemical enrichment was supplied. A racemic or achiral ensemble cannot acquire net ee merely because one configuration has an intrinsic preference. No ee value is predicted.

## Relation to the supplied activity observation

The supplied observation is that both NNS families and sulfur-free NN are catalytically active, with NN slightly better. The computed models show that S coordination can change substantially between proposed A2 and D states, and that the sulfur-free control accesses analogous amido/amine–hydride model formulations without sulfur. This makes reduced dependence on sulfur-arm reopening a **plausible hypothesis**, not a demonstrated explanation. The present data lack matched activation barriers, resting states and populations needed to explain the small experimental activity difference or to rank Me versus tBu kinetics.

## Failed, rejected and incomplete work retained

- Original tBu precursor: unconverged; no G used.
- Scaffold-repaired tBu precursor DFT: cancelled before convergence; no thermochemistry used.
- Me DFT `OptTS` reduction attempt: cancelled after optimizer convergence but before a complete frequency block; not a validated TS.
- NN DFT `OptTS` reduction attempt: cancelled without converged optimization/frequencies; not used.
- NN reactant-contact DFT: ORCA error termination in PROPINT; no validated thermochemistry.
- Me R-face r06 candidate: product-like, two imaginary modes; rejected as TS.
- GFN2 NN one-imaginary-mode candidate: hydride-only connectivity; rejected as the required MLC path.
- Me/tBu and refined NN alcohol contacts: not oxidation-ready; no binding or oxidation barrier inferred.
- Relaxed scans, nonconverged NEBs and paths with fragmented or unphysical connectivity were used only as diagnostics, never as TS/Gibbs evidence.

At final inspection no jobs were active. Cancelled calculations were not silently treated as completed calculations, and inaccessible result indexes were not treated as validated scientific evidence.

## Unresolved scientific conclusions

Balanced precursor-conversion free energies, matched alcohol binding, oxidation barriers, complete matched reduction barriers, resting-state-effective barriers, the harder half-reaction, Me/tBu and NN/NNS kinetic orderings, intrinsic R/S ΔΔG‡ and macroscopic ee all remain unresolved. The supported conclusions are restricted to the identities, coordination/spin comparisons, real-frequency minima and explicitly balanced overall reaction thermodynamics reported here and in `results.json`.
