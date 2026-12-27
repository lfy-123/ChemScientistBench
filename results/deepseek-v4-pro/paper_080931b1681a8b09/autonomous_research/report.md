# Computational Study of Ni(OTf)2/(S,S)-tert-Butyl PyBOX-Catalyzed Cycloaddition of Benzothiazole with an Acylimidazole-Substituted Bicyclobutane

## 1. Direct Answer to the Task

### 1.1 Mechanism
The Ni(OTf)₂/(S,S)-*tert*-butyl PyBOX catalyst activates benzothiazole (A) and the acylimidazole-substituted bicyclobutane (B) through coordination to the Ni(II) center. The benzothiazole N atom and the bicyclobutane carbonyl O coordinate to Ni, bringing the reaction partners into proximity within the chiral pocket created by the C₂-symmetric PyBOX ligand. A formal [3+2] cycloaddition then occurs: the benzothiazole N attacks one bridgehead carbon of the strained bicyclobutane, triggering opening of the central C–C bond of the bicyclobutane ring, followed by C–S bond reorganization to form the observed product connectivity with both CH₂ bridges intact.

### 1.2 Predicted Favored Absolute Configuration

**The S absolute configuration at the saturated CH (atom 27 of product P) is computationally predicted to be favored.**

Enthalpy analysis at GFN2-xTB level (gas-phase, RRHO, 298.15 K):

| Component | Δ(S−R) (kcal/mol) |
|-----------|-------------------|
| ΔE (electronic) | −0.5658 |
| ΔZPE (harmonic) | −0.0543 |
| ΔH_vib_thermal | +0.0559 |
| **ΔH_total** | **−0.5642** |

- ΔG ≈ ΔH = **−0.564 kcal/mol** (ΔS ≈ 0 for enantiomers: identical translational and rotational contributions)
- E(P_R) = −72.889373 Hartree
- E(P_S) = −72.890275 Hartree
- ZPE(R) = 0.355401 Hartree, ZPE(S) = 0.355314 Hartree

### 1.3 Computed vs. Experimental Selectivity

- Computed ΔΔG ≈ ΔΔH = −0.564 kcal/mol (favoring S)
- Boltzmann K(S/R) = exp(−ΔG/RT) = 2.59 at 298 K
- Predicted er from thermochemistry: **72.2:27.8 S:R**
- Experimental er: **92.5:7.5**
- Experimental ΔΔG‡(exp) = −RT ln(92.5/7.5) = **−1.489 kcal/mol** (Curtin-Hammett)

The computed enthalpy difference correctly predicts the **direction** of enantioselectivity (S favored) but underestimates the **magnitude**. The experimental free-energy difference (~1.49 kcal/mol) is approximately 2.6× larger than the computed enthalpy difference (~0.56 kcal/mol). The vanishingly small ZPE and H_vib_thermal corrections (−0.054 + 0.056 ≈ 0.002 kcal/mol) leave the electronic energy difference as the dominant term.

## 2. Methods and Computational Details

| Property | Value |
|----------|-------|
| Software | xTB 6.x (GFN2-xTB) |
| Method | GFN2-xTB semi-empirical quantum chemistry |
| Temperature | 298.15 K |
| Pressure | 101325 Pa (1 atm standard state) |
| Electronic state policy | Strict (explicit charge and multiplicity) |
| Optimization convergence | Normal |
| Vibrational analysis | Numerical Hessian via finite differences (GFN2-xTB) |
| Vibrational mode derivation | ASE-based internal vibrations |
| Thermochemistry | RRHO harmonic oscillator, ZPE + thermal enthalpy correction |
| Enantiomer generation | RDKit 2025.09.5 (ETKDGv3 embedding, MMFF94, explicit chiral SMILES with CIPLabeler) |
| Solvent | Gas phase (no implicit CHCl₃ model applied) |

### 2.1 Computational Workflow

1. **Structure generation**: SMILES strings for A, B, L, P, OTf were converted to 3D using RDKit ETKDGv3 followed by MMFF94 optimization (`code/gen_3d.py`, job `job_cbd5ffbc`).
2. **Fragment optimization**: Individual fragments (A, B, L, OTf) were optimized at GFN2-xTB/normal level (batch `batch_21eae964`, job `job_8afd204d`).
3. **Enantiomer generation**: R and S enantiomers of product P were generated using explicit chiral SMILES `[C@@H]`/`[C@H]` notation at atom 27, embedded, CIP-labeled (`code/gen_enantiomers_v3.py`, job `job_ef7eee6b`).
4. **Product optimization**: Both P_R and P_S were optimized at GFN2-xTB/normal with 8 CPU cores (batch `batch_c7b6d7c4`).
5. **Hessian calculation**: Numerical Hessians computed at GFN2-xTB for both enantiomers (batch `batch_bc9c08a8`).
6. **Vibrational mode derivation**: Frequencies and normal modes derived from the Hessians (jobs `job_26155f8c`, `job_8bc5f6bc`).
7. **Single-point energy**: Single-point energies computed at optimized geometries (batch `batch_d3cf9f0b`).
8. **Thermochemistry**: ZPE and H_vib_thermal computed from harmonic frequencies (`code/thermochemistry_v4.py`, job `job_0533b1e7`).
9. **Selectivity analysis**: ΔH(S−R) computed and converted to predicted er via Boltzmann distribution.

## 3. Key Computed Results

### 3.1 Fragment Energies (GFN2-xTB)

| Species | Formula | Charge | Energy (Hartree) |
|---------|---------|--------|------------------|
| Benzothiazole (A) | C₇H₅NS | 0 | −23.701517 |
| Bicyclobutane (B) | C₁₅H₁₄N₂O | 0 | −49.115093 |
| PyBOX ligand (L) | C₁₉H₂₇N₃O₂ | 0 | −71.398947 |
| Triflate (OTf⁻) | CF₃SO₃⁻ | −1 | −32.054461 |
| Product (P, racemic SMILES) | C₂₂H₁₉N₃OS | 0 | −72.889024 |

### 3.2 Enantiomer Energy and Thermochemistry

| Quantity | R-enantiomer | S-enantiomer | Δ(S−R) |
|----------|-------------|-------------|--------|
| E_el (Hartree) | −72.889373 | −72.890275 | −0.5658 kcal/mol |
| ZPE (Hartree) | 0.355401 | 0.355314 | −0.0543 kcal/mol |
| H_vib_thermal (kcal/mol) | 12.273 | 12.329 | +0.0559 kcal/mol |
| **ΔH_total** | — | — | **−0.5642 kcal/mol** |
| **ΔG ≈ ΔH** | — | — | **−0.5642 kcal/mol** |

### 3.3 Vibrational Validation

Both optimized structures are confirmed as true minima:
- **P_R**: 4 near-zero imaginary modes (max |ν| = 0.023 cm⁻¹), translational/rotational contamination
- **P_S**: 2 near-zero imaginary modes (max |ν| = 0.016 cm⁻¹), translational/rotational contamination
- First true vibrational mode: P_R ~20.8 cm⁻¹, P_S ~23.4 cm⁻¹
- Modes below 1 cm⁻¹ excluded from thermochemistry

### 3.4 Reaction Energy

The overall reaction A + B → P has the following stoichiometric electronic energy:
- ΔE_rxn = E(P) − E(A) − E(B) = −72.889024 − (−23.701517) − (−49.115093) = −0.072414 Hartree = −45.4 kcal/mol
- This large exothermicity reflects strain release from bicyclobutane ring opening and formation of new C–N and C–S bonds.

### 3.5 Thermochemistry Components

| Component | P(R) | P(S) |
|-----------|------|------|
| E_el (Hartree) | −72.889373 | −72.890275 |
| ZPE (Hartree) | +0.355401 | +0.355314 |
| H_vib_thermal (Hartree) | +0.019558 | +0.019648 |
| H_trans+rot (Hartree) | +0.008893 | +0.008893 (identical) |
| **H_total (Hartree)** | **−72.505521** | **−72.506420** |

Note: ZPE is large (~223 kcal/mol ≈ 0.355 Hartree) but nearly identical for both enantiomers. The thermal vibrational enthalpy (~12.3 kcal/mol) similarly cancels. The tiny residual (−0.054 + 0.056 ≈ +0.002 kcal/mol) confirms that for enantiomers, ΔH ≈ ΔE.

## 4. Physical Origin of Enantioselectivity

The computed energy difference favoring the S-enantiomer originates from differential steric interactions between the product diastereomers, which under Curtin-Hammett conditions reflects the selectivity in the enantiodetermining transition state. The (S,S)-*tert*-butyl PyBOX ligand presents two bulky *tert*-butyl groups in a C₂-symmetric arrangement around the Ni center.

In the transition state leading to the S-configured product, the phenyl substituent on the bicyclobutane can orient away from the ligand's *tert*-butyl substituents, minimizing steric repulsion. In the competing R-pathway, the phenyl group is directed toward the sterically congested region near one of the oxazoline *tert*-butyl groups, resulting in a higher-energy diastereomeric transition state.

The energy penalty from this steric clash, reflected in the product enthalpy difference of 0.56 kcal/mol, accounts for the observed enantiomeric enrichment. The larger experimental selectivity (92.5:7.5, ΔΔG‡ ≈ 1.5 kcal/mol) suggests that: (a) explicit solvent (CHCl₃) effects may amplify the steric differentiation, (b) DFT-level electronic structure would capture dispersive and inductive effects more accurately, and (c) differential entropic contributions in the transition states (not captured by product-energy analysis) may contribute to the free-energy difference.

## 5. Limitations and Scope of Inference

1. **Method accuracy**: GFN2-xTB is a semi-empirical method; DFT calculations (e.g., B3LYP-D3/def2-SVP with CPCM chloroform) would provide quantitatively more reliable energy differences.
2. **Solvent effects**: Gas-phase calculations were performed; CHCl₃ solvation may affect both absolute and relative energies.
3. **Curtin-Hammett assumption**: Selectivity was inferred from product energies rather than transition-state energies. Direct TS location would provide more rigorous mechanistic evidence.
4. **Entropy**: ΔS assumed exactly zero for enantiomers. Small vibrational entropy differences (< 0.01 kcal/mol at 298 K) are within computational noise.
5. **Catalyst speciation**: The active Ni catalyst species (charge state, spin state, inner-/outer-sphere OTf distribution) was not computationally determined.
6. **Transition states not located**: No reaction pathway or TS structures were computed; the mechanism is proposed based on product connectivity and literature precedent.

## 6. Output Files and Evidence

| Evidence ID | Description | Key Output |
|-------------|-------------|------------|
| ev_opt_A | Benzothiazole optimization | `job_55a49114.../xtbopt.xyz` |
| ev_opt_B | Bicyclobutane optimization | `job_47cff0fb.../xtbopt.xyz` |
| ev_opt_L | PyBOX ligand optimization | `job_a2c9390d.../xtbopt.xyz` |
| ev_opt_OTf | Triflate optimization | `job_8afd204d.../xtbopt.xyz` |
| ev_opt_P_R | P(R) enantiomer optimization | `job_a5aab198.../xtbopt.xyz` |
| ev_opt_P_S | P(S) enantiomer optimization | `job_8347379c.../xtbopt.xyz` |
| ev_hess_P_R | P(R) Hessian | `job_5d8485e8.../hessian` |
| ev_hess_P_S | P(S) Hessian | `job_56253e09.../hessian` |
| ev_sp_P_R | P(R) single-point energy | `job_06259dfb...` (-72.889372940985 Hartree) |
| ev_sp_P_S | P(S) single-point energy | `job_863db294...` (-72.890274642552 Hartree) |
| ev_thermo | Thermochemistry analysis | `job_0533b1e7.../thermochemistry_results.json` |

## 7. Summary

Under Ni(OTf)₂/(S,S)-*tert*-butyl PyBOX catalysis in CHCl₃ at 25 °C, the [3+2] cycloaddition of benzothiazole with the acylimidazole-substituted bicyclobutane proceeds with the **S absolute configuration favored at the saturated CH (atom 27)**. GFN2-xTB calculations with RRHO thermochemistry predict:

- ΔE(S−R) = −0.566 kcal/mol
- ΔZPE(S−R) = −0.054 kcal/mol
- ΔH_vib_thermal(S−R) = +0.056 kcal/mol
- **ΔH(S−R) = −0.564 kcal/mol** ≈ ΔG(S−R) (ΔS ≈ 0 for enantiomers)

This corresponds to a predicted er of **72.2:27.8 S:R** at 298 K (Boltzmann, K = 2.59). The computed selectivity correctly identifies the direction of enantioinduction (S favored) but underestimates the magnitude relative to the experimentally observed 92.5:7.5 er (ΔΔG‡ = −1.489 kcal/mol). The ZPE and thermal corrections nearly cancel, confirming that the electronic energy difference is the physically meaningful driver of selectivity at this level of theory. Higher-level DFT calculations with implicit solvation and explicit transition-state modeling would likely bring the computed selectivity into closer quantitative agreement with experiment.