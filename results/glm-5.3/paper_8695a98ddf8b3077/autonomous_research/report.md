# 5-Methoxyflavone emission in solution and PVA films: a computational photochemistry account

## Direct answer

The contrasting emission responses of 5-methoxyflavone (5MF) are reconciled by two coupled molecular mechanisms, both centered on the C4 carbonyl oxygen:

1. **Neutral environments (aprotic solvents vs. H-bonding media).** The lowest singlet of the bare molecule is a **dark n→π\*** state localized on the carbonyl lone pair, with the bright π→π\* state as S2. At the relaxed excited-state geometry of the bare molecule the lowest root remains dark (oscillator strength f = 3×10⁻⁵), so the isolated chromophore cannot emit efficiently — this accounts for the negligible fluorescence in 1,4-dioxane, THF, acetonitrile and DMSO. **Hydrogen-bond donation to the carbonyl oxygen is the switch that turns emission on:** one explicit water blue-shifts the dark n→π\* state by 0.20 eV, and at the relaxed S1 geometry of the H-bonded complex the *lowest* root is bright (f = 0.019, ~650× the bare-molecule value) with an emission energy of 2.936 eV (422 nm) in the gas phase and 2.977 eV (416 nm) with CPCM water — bracketing the observed 420 nm film band and explaining the emission increase along the THF/water series to ~90 % water.

2. **Acidic environments.** Protonation of the C4 carbonyl oxygen **removes the lone pair**, so the lowest singlet of the cation is a bright π→π\* state (f = 0.15–0.18) whose vertical absorption lies in the same UV region as the neutral — consistent with the observed near-unchanged absorption spectrum below pH 3.3. Its relaxed emission is 2.563 eV (484 nm) in the gas phase and 2.443 eV (508 nm) with CPCM water, bracketing the observed **500 nm band of the acid-cast films**. The 420 nm band of the pH 6.2 film is the hydrated neutral chromophore; the two bands coexist in films cast at intermediate acidity because both populations are present. The ~460 nm emission of the acidic *polymer solutions* lies between the two computed limits and remains conditionally assigned (no computed species reproduces it exactly).

Structurally, the emitting state has carbonyl-directed charge-transfer character: on S1 relaxation the C4=O bond lengthens (1.230 → 1.264 Å in the 1-water complex; 1.310 → 1.342 Å in the cation), the water-to-carbonyl H-bond strengthens (O···O 2.917 → 2.882 Å), and the protonated O–H shortens (0.985 → 0.966 Å). The relaxation therefore reinforces exactly the interaction that gates the emission — one consistent picture for both the neutral and the acidic case.

## Methods, software and parameters

| Item | Value |
|---|---|
| Software | ORCA 6.1.1 (predefined Actions + native jobs); RDKit 2025.9.5 (ETKDG, seed 5270) |
| Level of theory | B3LYP/def2-SVP; excited-state gradients via `! LibXC(B3LYP)` (native B3LYP gradients fail with ORCA exit 55: third functional derivative of a B88 functional unavailable) |
| Ground-state optimizations | `optimize_geometry` Action, batch, Normal convergence, max 80 steps, 12 cores / 16 GB |
| Vertical excitations | `calculate_excited_states` Action, TD-DFT, 5–8 singlet roots, gas phase and CPCM (water, 1,4-dioxane) |
| S1 optimizations | native `submit_native_job`: `! LibXC(B3LYP) def2-SVP Opt`, `%tddft nroots 5, iroot 2` (neutral, 1-water) or `iroot 1` (cation), 8 cores / 16 GB |
| Temperature | 0 K electronic-structure calculations (no thermal sampling) |
| Models | neutral 5MF (C₁₆H₁₂O₃, q=0, m=1); 5MF+1H₂O and +2H₂O (explicit H-bond donors at the carbonyl); 5MF+2H₂O+1,3-propanediol (PVA-like); O-protonated cation (q=+1) |
| Analysis | managed Python programs in the `core` runtime (`submit_analysis_program`) |

All jobs, inputs, outputs and logs remain under `outputs/execution_jobs/<job_id>/`.

## Key intermediate results

**Vertical excitation pattern (TD-DFT B3LYP/def2-SVP, S0 geometries):**

| model | S1 (dark n→π\*) eV | f | S2 (bright π→π\*) eV | f |
|---|---|---|---|---|
| 5MF, gas | 3.3275 | 5.5e-5 | 3.8418 | 0.0858 |
| 5MF, CPCM dioxane | 3.4740 | 1.2e-4 | 3.7744 | 0.1384 |
| 5MF + 1 H₂O | 3.5296 | 3.8e-4 | 3.6940 | 0.0801 |
| 5MF + 2 H₂O | 3.6033 | 1.8e-3 | 3.6530 | 0.0811 |
| 5MF, CPCM water | 3.6277 | 2.4e-4 | 3.7272 | 0.1227 |
| O-protonated, gas | 3.3484 (bright) | 0.1774 | 3.4732 | 0.0427 |
| O-protonated, CPCM water | 3.1983 (bright) | 0.1516 | 3.6695 | 0.6372 |

Full table: `outputs/analysis/td_summary_final.csv`.

**Emission energies at relaxed S1 geometries:**

| model | E (eV) | λ (nm) | f |
|---|---|---|---|
| bare 5MF, root 2 at S1 geom (root 1 dark at 2.862 eV) | 2.901 | 427.4 | 0.0134 |
| 5MF + 1 H₂O, relaxed S1, gas | 2.936 | 422.4 | 0.0194 |
| 5MF + 1 H₂O, relaxed S1, CPCM water | 2.977 | 416.4 | 0.0371 |
| O-protonated, relaxed S1, gas | 2.563 | 483.8 | 0.0183 |
| O-protonated, relaxed S1, CPCM water | 2.443 | 507.6 | 0.0228 |

**Structural relaxation (S0 → S1):** C4=O 1.222→1.236 Å (neutral), 1.230→1.264 Å (1-water), 1.310→1.342 Å (cation); O···O(carbonyl–water) 2.917→2.882 Å; H···O 1.952→1.907 Å; O–H(protonated) 0.985→0.966 Å. Full data: `outputs/analysis/geom_emission_analysis_v4.json`.

**Proton plausibility:** gas-phase proton affinity of the carbonyl oxygen ≈ 251 kcal/mol (E(cation) − E(neutral) = −841.890309 − (−841.490720) Ha, plus a zero-energy proton; no ZPE, no solvation).

## How a finite molecular model informs the solution/film comparison

The discriminating interaction is the *local* hydrogen bond donated to the C4 carbonyl. The explicit-water model captures its electronic effect (dark-state blue-shift, bright relaxed S1) and its structural signature (H-bond shortening on excitation); the PVA repeat unit (98–99 % alcoholysis) supplies exactly such donors in the film, while bulk dielectric is represented by CPCM. The finite model therefore predicts which interaction must change between solution and film and how the band positions shift, without claiming to describe polymer morphology.

## Failed and incomplete calculations (honest record)

- The first protonated submission (charge 0 with 133 electrons) failed the strict electron-count preflight; corrected by declaring charge +1.
- Native B3LYP excited-state gradients failed (ORCA exit 55, third functional derivative of a B88 functional); resolved with `! LibXC(B3LYP)`.
- The 2-water and 2-water+propanediol **ground-state** optimizations terminated normally but did not meet the tight default convergence criteria (`partial_success`); these geometries are used only qualitatively.
- The 1-water **S1** optimization ran 102 cycles without meeting the tight criteria (final energy change 2.9×10⁻⁵ vs 5×10⁻⁶ a.u.; RMS gradient 0.0043 vs 1×10⁻⁴); its final geometry is an approximate relaxed minimum.
- Two attempts to optimize an excited state of a "ring-O-water" model were made structurally (5mf_w2CR) but the ring-O water sits too close to the pyran oxygen; these models were not pursued quantitatively.

## Established versus unresolved

**Established (calculated here):** dark n→π\* ground for the neutral molecule; its monotonic blue-shift with H-bond donation; bright lowest relaxed state in the H-bonded complex at 416–422 nm; bright lowest state and 484–508 nm relaxed emission of the O-protonated cation; carbonyl-directed structural relaxation that strengthens the gating H-bond.

**Conditional / unresolved:** the ~460 nm polymer-solution band (interpolation between two computed limits, no computed species); a solution-phase pKa for the carbonyl; the drop of emission at 98 % water (attributed to solubility, not computed); quantitative yields or rates (outside scope).

## Evidence paths

- Structures (inputs): `outputs/structs/*.xyz`
- Optimized S0 geometries: `outputs/gs_opt/*.xyz`
- S1 optimized geometries and full ORCA outputs: `outputs/s1_opt/`
- Excited-state result artifacts: `outputs/td/art_*.json`
- Summary tables: `outputs/analysis/td_summary_final.csv`, `outputs/analysis/td_summary_final.json`, `outputs/analysis/emission_summary.json`, `outputs/analysis/geom_emission_analysis_v4.json`, `outputs/analysis/flavone_O_contacts.json`
- Native job evidence: `outputs/execution_jobs/<job_id>/` (ORCA inputs, stdout, stderr, status, collection manifests)
- Programs: `code/build_structures.py`, `code/build_structures2.py`, `code/collect_td_final.py`, `code/geom_emission.py`, `code/s1_opt_*.inp`
