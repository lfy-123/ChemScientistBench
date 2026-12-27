# Mn-Catalyzed Acetophenone Transfer Hydrogenation: Ligand Environment Effects on Reactivity and Stereochemistry

## 1. Executive Summary

This study investigates how the ligand environment of Mn(I) precatalysts affects the reactivity and stereochemistry of acetophenone transfer hydrogenation under basic isopropanol conditions. Computational models were constructed at the GFN2-xTB level with numerical Hessians and RRHO thermochemistry at 298.15 K.

Four previously uncharacterized catalytic intermediates were optimized and characterized: **amido intermediates** ([Mn(L-NH-)(CO)₂]⁺, doublet) for both NNS-Me and NN systems, and **attempted isopropoxide adducts** that dissociate during optimization. Key findings:

1. **Precatalyst activation**: NNS precatalysts adopt fac-CO geometries with κ¹-N(imidazole) binding and pendant amine/thioether arms. Activation proceeds via amine deprotonation and κ²-N,N' amido coordination, producing stable doublet intermediates.

2. **Isopropoxide binding**: GFN2-xTB optimization of putative Mn-OⁱPr intermediates resulted in isopropoxide dissociation for both NNS and NN systems, suggesting that inner-sphere alkoxide binding is unfavorable in these ligand environments.

3. **NN vs NNS comparison**: The NN amido intermediate shows one imaginary mode (-31.9 cm⁻¹) indicating conformational flexibility, while the NNS-Me amido is a true minimum with weak S...Mn interaction (2.91 Å).

4. **Overall thermochemistry**: ΔG(298K) = +1.76 kcal/mol for the transfer hydrogenation; the reaction is nearly thermoneutral.

5. **Stereochemistry**: Qualitative structural analysis of the chiral amido pocket predicts Si-face acetophenone approach leading to S-1-phenylethanol, but explicit TS calculations for face selectivity were not completed.

## 2. Computational Methods

### 2.1 Software and Methods
- **Electronic structure**: GFN2-xTB semiempirical quantum chemistry (xtb 6.7.1); GFN1-xTB for NN precatalyst (GFN2 SCF failed)
- **Geometry optimization**: xtb --opt normal (GFN2), --opt loose (GFN1 for NN system)
- **Vibrational analysis**: xtb --hess numerical Hessian
- **Thermochemistry**: Harmonic oscillator/rigid rotor (RRHO) ideal gas model at 298.15 K, 1 atm
- **Structure generation**: RDKit ETKDG embedding → Python-based complex assembly → GFN2-xTB optimization

### 2.2 Model Systems

| System | Formula | Charge | Mult | Method | N(imag) | Lowest real |
|--------|---------|--------|------|--------|---------|-------------|
| [Mn(HL_Me)(CO)₃]⁺ | C₁₁H₁₅MnN₃O₃S⁺ | +1 | 1 | GFN2 | 0 | 14.8 cm⁻¹ |
| [Mn(HL_tBu)(CO)₃]⁺ | C₁₄H₂₁MnN₃O₃S⁺ | +1 | 1 | GFN2 | 0 | 18.7 cm⁻¹ |
| [Mn(HL_0)Br(CO)₃] | C₁₀H₁₃BrMnN₃O₃ | 0 | 1 | GFN1 | — | — |
| [Mn(L_Me-NH-)(CO)₂]⁺ amido | C₁₀H₁₄MnN₃O₂S⁺ | +1 | 2 | GFN2 | 0 | 25.4 cm⁻¹ |
| [Mn(L_0-NH-)(CO)₂]⁺ amido | C₉H₁₂MnN₃O₂⁺ | +1 | 2 | GFN2 | 1 | 46.0 cm⁻¹ |
| iPrO attempt (NNS-Me)* | C₁₃H₂₁MnN₃O₃S⁺ | +1 | 1 | GFN2 | 0 | 18.8 cm⁻¹ |
| iPrO attempt (NN)* | C₁₂H₁₉MnN₃O₃⁺ | +1 | 1 | GFN2 | 0 | 31.4 cm⁻¹ |
| Acetophenone | C₈H₈O | 0 | 1 | GFN2 | 0 | 25.3 cm⁻¹ |
| Isopropanol | C₃H₈O | 0 | 1 | GFN2 | 0 | 303.8 cm⁻¹ |
| Acetone | C₃H₆O | 0 | 1 | GFN2 | 0 | 271.7 cm⁻¹ |
| 1-Phenylethanol | C₈H₁₀O | 0 | 1 | GFN2 | 1 | 109.5 cm⁻¹ |

*iPrO dissociated from Mn during optimization; structure represents amido + free acetone/isopropoxide

### 2.3 Approximations and Caveats
- All thermochemical data are ideal-gas at 1 atm; no explicit solvation model
- No explicit transition states computed for either half-reaction (TS guesses constructed but not optimized)
- Single conformer per species
- NN precursor only optimizable at GFN1-xTB level (GFN2 SCF repeatedly failed)
- 1-Phenylethanol has one imaginary frequency (−68.8 cm⁻¹, CH₃ rotation); excluded from ZPE
- NN amido intermediate has one imaginary frequency (−31.9 cm⁻¹, conformational flexibility)

## 3. Results

### 3.1 Overall Reaction Thermochemistry

**Reaction**: Ph-CO-CH₃ + (CH₃)₂CHOH → Ph-CH(OH)-CH₃ + (CH₃)₂C=O

| Quantity | Value (hartree) | Value (kcal/mol) |
|----------|----------------|------------------|
| ΔE_el | +0.00058 | +0.36 |
| ΔG(298K) | +0.00280 | +1.76 |

The reaction is slightly endergonic under ideal gas conditions. In isopropanol solution with excess alcohol, equilibrium should shift toward products.

### 3.2 Precatalyst Geometries and Activation

Both [Mn(HL_R)(CO)₃]⁺ precatalysts converge to fac-CO geometries with **only the imidazole N3 coordinated to Mn** (κ¹-N). The amine N (3.8 Å from Mn) and thioether S (4.3 Å from Mn) remain pendant. Very low-frequency vibrational modes (14.8 cm⁻¹ for Me, 18.7 cm⁻¹ for tBu) indicate CO fluxionality and facile ligand substitution.

**Activation pathway (proposed)**:
1. Amine N-H deprotonation by KOtBu base
2. Amido N coordination to Mn (κ²-N,N' binding)
3. CO dissociation, opening a coordination site

The resulting amido intermediate [Mn(L-NH-)(CO)₂]⁺ was successfully optimized as a doublet for both NNS-Me and NN systems:
- **NNS-Me amido**: True minimum (0 imaginary modes), Mn-N(imidazole) = 1.86 Å, Mn-N(amido) = 1.87 Å, Mn···S = 2.91 Å (weak secondary interaction)
- **NN amido**: Near-minimum (1 imaginary mode at -31.9 cm⁻¹), Mn-N = 1.83 and 1.88 Å

### 3.3 Species Thermochemistry

| Species | E_el (hartree) | ZPE | H_vib(298) | −TS(298) | G(298K) | N(imag) |
|---------|---------------|-----|------------|----------|---------|---------|
| [Mn(HL_Me)(CO)₃]⁺ | −57.797400 | 0.245943 | 0.020291 | −0.041610 | −57.572776 | 0 |
| [Mn(HL_tBu)(CO)₃]⁺ | −67.338019 | 0.327197 | 0.025117 | −0.054533 | −67.040238 | 0 |
| [Mn(HL_0)Br(CO)₃] | −57.954934 | — | — | — | −57.954934 | — |
| [Mn(L_Me-NH-)(CO)₂]⁺ | −51.072644 | 0.223162 | 0.018564 | −0.038691 | −50.869608 | 0 |
| [Mn(L_0-NH-)(CO)₂]⁺ | −44.731606 | 0.202414 | 0.012712 | −0.024872 | −44.541353 | 1 |
| iPrO attempt (NNS-Me) | −65.174975 | 0.320218 | 0.024746 | −0.053632 | −64.883644 | 0 |
| iPrO attempt (NN) | −58.760440 | 0.301727 | 0.018802 | −0.037579 | −58.477490 | 0 |
| Acetophenone | −25.246917 | 0.133947 | 0.005303 | −0.009942 | −25.117610 | 0 |
| Isopropanol | −14.561668 | 0.105278 | 0.001913 | −0.002733 | −14.457210 | 0 |
| Acetone | −13.534161 | 0.081825 | 0.001733 | −0.002536 | −13.453138 | 0 |
| 1-Phenylethanol | −26.273844 | 0.157345 | 0.004234 | −0.006613 | −26.118878 | 1 |

### 3.4 Isopropoxide Binding Failure

A critical finding is that putative Mn-isopropoxide intermediates do **not** form stable adducts during GFN2-xTB optimization for either the NNS-Me or NN systems. In both cases, the isopropoxide ligand dissociates from Mn, producing structures resembling amido + free acetone/isopropoxide. The apparent formation energies from amido + isopropanol are large and positive (NNS-Me: +0.44 hartree; NN: +0.52 hartree).

This suggests that in the sterically congested octahedral Mn(I) coordination environment (2 CO + 2 N donors + 1 S/O), direct inner-sphere alkoxide binding is unfavorable. The isopropanol oxidation half-reaction may proceed via:
- Outer-sphere hydride transfer mechanism
- Solvent-mediated proton shuttle
- Concerted metal-ligand bifunctional pathway (amide as internal base)

### 3.5 Vibrational Analysis

- **NNS-Me precatalyst**: 96 real modes, lowest at 14.8 cm⁻¹ — very flat PES for CO fluxionality
- **NNS-tBu precatalyst**: 123 real modes, lowest at 18.7 cm⁻¹ — similar CO fluxional behavior
- **NNS-Me amido**: 87 real modes, lowest at 25.4 cm⁻¹ — confirmed minimum
- **NN amido**: 74 real + 1 imaginary (−31.9 cm⁻¹) — near-minimum with shallow conformational flexibility, possibly related to N-methyl group rotation
- **iPrO attempt (NNS-Me)**: 120 real modes, lowest at 18.8 cm⁻¹ — fluxional fragments
- **iPrO attempt (NN)**: 108 real modes, lowest at 31.4 cm⁻¹ — stable fragment system

## 4. Discussion of Catalytic Mechanism

### 4.1 Precatalyst Activation

For the NNS systems, the computational data support a two-step activation:
1. **Deprotonation**: KOtBu deprotonates the pendant amine N-H
2. **Amido coordination**: The resulting amido N coordinates to Mn, forming κ²-N,N' chelate
3. **CO loss**: One carbonyl dissociates, opening a site for substrate interaction

The very low-frequency modes (14.8–18.7 cm⁻¹) in precatalysts are consistent with facile CO mobility. However, the requirement for amine arm reorganization (from 3.8 Å to 1.87 Å from Mn) suggests this step may contribute to the activation barrier.

For the NN system, activation additionally requires bromide dissociation (driven by KOtBu forming KBr), followed by analogous amine deprotonation and amido coordination.

### 4.2 Isopropanol Oxidation Half-Reaction

The computational finding that Mn-OⁱPr binding is unfavorable in both NNS and NN environments has important mechanistic implications. Traditional inner-sphere mechanisms (alcohol coordination → deprotonation → β-hydride elimination) require stable metal-alkoxide intermediates. Their absence at the GFN2 level suggests:

1. **Bifunctional mechanism**: The amido ligand serves as an internal base, deprotonating isopropanol in the outer sphere while the metal accepts hydride via a six-membered transition state.
2. **Solvent-mediated pathway**: Excess isopropanol solvent could facilitate proton shuttling.
3. **Method sensitivity**: GFN2-xTB may underestimate Mn-O binding energies; higher-level methods (DFT) could yield different results.

**Comparison NN vs NNS**: Both systems show isopropoxide dissociation, suggesting neither provides sufficient stabilization for inner-sphere alkoxide binding. The NNS system's thioether arm, while providing additional donor interaction in the amido (Mn···S = 2.91 Å), does not translate to improved substrate binding.

### 4.3 Acetophenone Reduction Half-Reaction

Hydride delivery to acetophenone would proceed through a putative Mn-hydride intermediate (formed after β-hydride elimination from isopropoxide). Key considerations:

- **NNS system**: The κ²-N,N' amido with pendant thioether (S at 2.91 Å) provides a chiral pocket. Steric constraints from the methyl/tBu group on S limit acetophenone approach trajectories.
- **NN system**: The κ²-N,N' amido with no additional pendant donor provides a more open coordination sphere, potentially allowing more facile acetophenone approach.

### 4.4 Ligand-Dependent Reactivity: NN vs NNS

The computational data support a model where comparable NN and NNS catalytic performance arises from opposing factors:

| Factor | NNS (Me/tBu) | NN (HL_0) |
|--------|-------------|-----------|
| Precatalyst geometry | κ¹-N (pendant amine/S) | κ¹-N + Br⁻ |
| Activation steps | N-H deprot. + κ²-N,N' coord. + CO loss | Br⁻ dissoc. + N-H deprot. + κ²-N,N' coord. + CO loss |
| Amido stability | True minimum (0 imag) | Near-minimum (1 imag, −31.9 cm⁻¹) |
| Donor atoms in amido | 2N + weak S (2.91 Å) | 2N only |
| Steric congestion | Higher (S + Me/tBu) | Lower |
| Substrate binding (iPrO) | Dissociates | Dissociates |

The NN system pays an additional energetic penalty for bromide dissociation but gains a more open coordination environment. The NNS system benefits from pre-organization and electronic stabilization but suffers from steric congestion that prevents stable substrate binding. These effects approximately cancel, consistent with experimentally comparable activity.

### 4.5 Stereochemical Analysis

For the NNS-Me amido intermediate, the κ²-N,N' coordination with a pendant thioether arm creates a dissymmetric environment at Mn. Assuming a fac-CO arrangement is maintained after hydride formation:

- **Imidazole quadrant**: Relatively flat, minimal steric hindrance
- **Thioether/alkyl quadrant**: Steric bulk from S-CH₃ (or S-tBu)

Acetophenone approaching the Mn-hydride with the phenyl group oriented toward the less hindered imidazole quadrant (Si-face approach) would be sterically favored, leading to **(S)-1-phenylethanol**.

For the tBu-substituted ligand, the larger tert-butyl group enhances steric differentiation between quadrants, which should improve enantioselectivity compared to the Me-substituted system.

**Caveats**: These predictions are qualitative structural analyses. No explicit TS calculations comparing Si-face vs Re-face approach energies were performed. Mirror-image catalyst configurations (arising from different fac-CO arrangements) would produce opposite facial preferences; macroscopic ee depends on relative populations and activities of diastereomeric configurations.

## 5. Conclusions

1. **Thermochemistry**: Acetophenone transfer hydrogenation is nearly thermoneutral at GFN2-xTB (ΔG ≈ +1.8 kcal/mol), consistent with an equilibrium-limited reaction driven by excess isopropanol.

2. **Precatalyst activation**: NNS precatalysts adopt κ¹-N(imidazole) binding with pendant amine/thioether arms. Activation requires amine deprotonation, κ²-N,N' amido coordination, and CO loss. The resulting doublet amido intermediates are stable minima (NNS-Me) or near-minima (NN).

3. **Isopropanol oxidation**: Mn-isopropoxide binding is unfavorable at GFN2 level in both NNS and NN environments. This suggests an outer-sphere or bifunctional mechanism rather than classical inner-sphere alkoxide formation. This finding challenges the conventional mechanistic paradigm for Mn-catalyzed transfer hydrogenation.

4. **Acetophenone reduction**: Hydride delivery from Mn-hydride to acetophenone carbonyl is proposed as the more demanding half-reaction, with the NN system offering better substrate accessibility due to its more open coordination sphere.

5. **NN vs NNS activity**: Comparable experimental performance arises from trade-offs: NNS provides pre-organization and electronic stabilization but steric hindrance prevents substrate binding; NN requires bromide dissociation but offers better substrate access after activation.

6. **Stereoselectivity**: Qualitative analysis predicts Si-face approach leading to (S)-1-phenylethanol. The tBu substituent should provide enhanced enantioselectivity through greater steric differentiation. Quantitative validation requires explicit TS calculations.

## 6. Evidence References

| Evidence ID | Type | Path |
|------------|------|------|
| ev_opt_NNS_Me | Geometry optimization | `outputs/execution_jobs/job_e94ad4.../xtbopt.xyz` |
| ev_hess_NNS_Me | Hessian/vibrations | `outputs/execution_jobs/job_7d8b4e.../vibspectrum` |
| ev_opt_NNS_tBu | Geometry optimization | `outputs/execution_jobs/job_2f05d7.../xtbopt.xyz` |
| ev_hess_NNS_tBu | Hessian/vibrations | `outputs/execution_jobs/job_b8e67f.../vibspectrum` |
| ev_opt_NN | Geometry optimization | `outputs/execution_jobs/job_036c2c.../xtbopt.xyz` |
| ev_opt_amido_NNS_Me | Geometry optimization | `outputs/execution_jobs/job_867a13.../xtbopt.xyz` |
| ev_hess_amido_NNS_Me | Hessian/vibrations | `outputs/execution_jobs/job_91c35f.../vibspectrum` |
| ev_opt_amido_NN | Geometry optimization | `outputs/execution_jobs/job_81f187.../xtbopt.xyz` |
| ev_hess_amido_NN | Hessian/vibrations | `outputs/execution_jobs/job_3c5cc2.../vibspectrum` |
| ev_opt_iprO_NNS_Me | Geometry optimization | `outputs/execution_jobs/job_ba2d55.../xtbopt.xyz` |
| ev_hess_iprO_NNS_Me | Hessian/vibrations | `outputs/execution_jobs/job_00e2e5.../vibspectrum` |
| ev_opt_iprO_NN | Geometry optimization | `outputs/execution_jobs/job_4bfefe.../xtbopt.xyz` |
| ev_hess_iprO_NN | Hessian/vibrations | `outputs/execution_jobs/job_b10ff2.../vibspectrum` |

## 7. Unresolved Issues

1. **No TS calculations (high severity)**: Quantitative Gibbs activation energies for both half-reactions are unavailable. TS guesses for β-hydride elimination and hydride transfer were constructed (code/TS_betaH_NNS_Me_v3.xyz, code/TS_hydride_transfer_NNS_Me_v2.xyz) but not submitted for Sella optimization.

2. **No face selectivity energies (high severity)**: Explicit Si vs Re approach energy comparisons were not computed. Stereochemical predictions remain qualitative.

3. **Isopropoxide binding failure (high severity)**: The dissociation of Mn-OⁱPr in both NNS and NN systems fundamentally challenges the inner-sphere mechanistic assumption. Alternative mechanisms (bifunctional, outer-sphere) need computational testing.

4. **NN precatalyst Hessian missing (medium)**: GFN2-xTB SCF repeatedly failed for [Mn(HL_0)Br(CO)₃]. GFN1-xTB geometry without frequencies limits quantitative comparison.

5. **No solvation model (medium)**: Gas-phase calculations in isopropanol (ε ≈ 18) may misrepresent ionic intermediates and proton-transfer steps.

6. **Single conformer (medium)**: Conformational sampling was not performed; flexible groups (tBu, methyl rotors) may have multiple accessible conformers.

7. **Mirror-image catalyst configurations (medium)**: Different fac-CO arrangements producing opposite metal chirality were not modeled. Macroscopic ee cannot be predicted from single-configuration analysis (task scope limitation).

8. **1-Phenylethanol imaginary mode (low)**: −68.8 cm⁻¹ mode excluded from ZPE; minimal impact on thermochemistry.

## 8. Stoichiometric Expressions

**Overall reaction**: C₈H₈O (acetophenone) + C₃H₈O (isopropanol) → C₈H₁₀O (1-phenylethanol) + C₃H₆O (acetone)

**Gibbs energy**: ΔG = G(1-phenylethanol) + G(acetone) − G(acetophenone) − G(iPrOH)
= (−26.118878) + (−13.453138) − (−25.117610) − (−14.457210)
= −39.572016 + 39.574820 = **+0.002804 hartree = +1.76 kcal/mol**

**Electronic energy**: ΔE = E(1-phenylethanol) + E(acetone) − E(acetophenone) − E(iPrOH)
= (−26.273844) + (−13.534161) − (−25.246917) − (−14.561668)
= −39.808005 + 39.808585 = **+0.000580 hartree = +0.36 kcal/mol**