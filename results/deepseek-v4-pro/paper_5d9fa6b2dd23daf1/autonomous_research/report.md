# TfOH/HFIP-Catalyzed Cyclization of (E)-Hex-3-enyl Substrates with 1-Adamantanol: Computational Thermochemical Analysis

**Case ID:** case_09  
**Date:** 2026-11-23  
**Method:** GFN2-xTB semi-empirical quantum chemistry + RRHO thermochemistry  

## 1. Scientific Question

What are the thermodynamic driving forces for the TfOH/HFIP-catalyzed cyclization of:
- **(E)-hex-3-enoic acid** (S_acid) + 1-adamantanol (AdOH) → trans lactone (P_acid) + H2O
- **N-[(3E)-hex-3-enyl]-p-toluenesulfonamide** (S_amide) + 1-adamantanol (AdOH) → trans pyrrolidine (P_amide) + H2O

And how do the acid-substrate and sulfonamide-substrate routes compare thermodynamically?

## 2. Computational Approach

### 2.1 Level of Theory
All calculations were performed at the **GFN2-xTB** level (extended tight-binding, semi-empirical quantum chemistry). This method provides a balance of accuracy and computational efficiency for molecules of this size (up to 60 atoms, 387 amu for P_amide).

### 2.2 Workflow
1. **3D structure generation** from SMILES using RDKit (random seed 42), with explicit E-alkene and trans-ring stereochemistry constraints
2. **Geometry optimization** at GFN2-xTB (charge=0, multiplicity=1) for all 8 species
3. **Hessian calculation** at optimized geometries to verify minima and obtain harmonic vibrational frequencies
4. **Thermochemistry analysis** via custom Python script computing:
   - Zero-point energy (ZPE) from harmonic frequencies
   - Thermal enthalpy correction (vibrational + translational + rotational)
   - Vibrational entropy: Grimme quasi-harmonic with 100 cm⁻¹ cutoff
   - Rotational entropy: free-rotor approximation from principal moments of inertia
   - Translational entropy: Sackur-Tetrode equation
   - Concentration correction: RT ln(V_m × 1000) for 1 atm gas → 1 mol/L solution
   - Temperature: 293.15 K

### 2.3 Catalyst Treatment
TfOH serves as a catalyst (5 mol%) and is regenerated in the catalytic cycle. The net balanced reactions omit TfOH:
- **Acid route:** C6H10O2 + C10H16O → C16H24O2 + H2O
- **Amide route:** C13H19NO2S + C10H16O → C23H33NO2S + H2O

HFIP solvent effects are not modeled; all energies are gas-phase electronic energies.

## 3. Results

### 3.1 Stationary Point Validation
All 8 species (S_acid, AdOH, TfOH, H2O, HFIP, P_acid, S_amide, P_amide) were confirmed as **true minima** with **zero imaginary frequencies** in their respective Hessian diagonalizations. Key validation:

| Species | N_atoms | N_vib modes | Imaginary freqs | Status |
|---------|---------|-------------|-----------------|--------|
| S_acid | 18 | 48 | 0 | minimum |
| AdOH | 27 | 75 | 0 | minimum |
| TfOH | 9 | 21 | 0 | minimum |
| H2O | 3 | 3 | 0 | minimum |
| HFIP | 12 | 30 | 0 | minimum |
| P_acid | 42 | 120 | 0 | minimum |
| S_amide | 36 | 102 | 0 | minimum |
| P_amide | 60 | 173 | 0 | minimum |

### 3.2 Thermochemical Data (293.15 K, 1 M standard state)

| Species | E_elec (Ha) | ZPE (Ha) | H_corr (Ha) | S_vib | S_trans | S_rot | G (Ha) |
|---------|------------|----------|-------------|-------|---------|-------|--------|
| S_acid | -26.063680 | 0.148588 | 0.158769 | 102.1 | 167.5 | 167.1 | -25.950724 |
| AdOH | -33.704608 | 0.243257 | 0.252221 | 68.7 | 171.1 | 168.1 | -33.494984 |
| P_acid | -54.740940 | 0.373082 | 0.388652 | 177.4 | 177.2 | 183.0 | -54.409363 |
| S_amide | -51.791009 | 0.293815 | 0.313576 | 250.0 | 177.4 | 188.7 | -51.543270 |
| P_amide | -80.484379 | 0.518841 | 0.543100 | 310.4 | 182.7 | 194.6 | -80.015120 |
| H2O | -5.070544 | 0.020101 | 0.023818 | 0.0 | 144.5 | 95.1 | -5.070521 |
| TfOH | -32.276107 | 0.035343 | 0.044486 | 83.2 | 170.9 | 164.0 | -32.275357 |
| HFIP | -39.902398 | 0.057363 | 0.067819 | 102.2 | 172.3 | 168.7 | -39.881118 |

*S in J/(mol·K); G = E_elec + ZPE + thermal_H - T·S_total + conc_corr (0.002952 Ha)*

### 3.3 Reaction Energies

| Route | ΔE (Ha) | ΔE (kJ/mol) | ΔG (Ha) | ΔG (kJ/mol) |
|-------|---------|-------------|---------|-------------|
| Acid: S_acid + AdOH → P_acid + H2O | -0.04320 | -113.4 | -0.03418 | -89.7 |
| Amide: S_amide + AdOH → P_amide + H2O | -0.05931 | -155.7 | -0.04739 | -124.4 |

**Difference:** ΔΔG(acid-amide) = +0.01321 Ha = +34.7 kJ/mol (amide more favorable)

## 4. Discussion

### 4.1 Thermodynamic Feasibility
Both cyclization reactions are strongly exergonic at room temperature. The computed ΔG values (-89.7 kJ/mol for the acid route, -124.4 kJ/mol for the amide route) indicate that both reactions are thermodynamically downhill by a substantial margin, consistent with the experimental observation that both proceed to completion within 2 hours at room temperature.

### 4.2 Comparison of Acid vs. Amide Routes
The sulfonamide cyclization is more thermodynamically favorable than the carboxylic acid cyclization by **34.7 kJ/mol** at the Gibbs free energy level. This difference arises primarily from the electronic contribution (ΔΔE = +42.3 kJ/mol favoring the amide), partially offset by a larger entropic penalty in the amide case.

**Entropy analysis:** S_amide has significantly larger vibrational entropy (250.0 vs 102.1 J/(mol·K) for S_acid) due to the flexible tosyl and hexenyl chains. Upon cyclization, this flexibility is partially lost (S_vib of P_amide = 310.4 J/(mol·K) is still large but represents a smaller increase relative to atom count than the acid case). This differential entropic effect modestly reduces the amide advantage in ΔG relative to ΔE, but the amide route remains clearly more favorable.

### 4.3 Driving Force vs. Kinetic Accessibility
**Important caveat:** The absence of transition state calculations means we cannot comment on kinetic accessibility. In principle, the thermodynamically more favorable reaction (amide) could have a higher barrier and be kinetically slower, or vice versa. The experimental literature on similar TfOH/HFIP systems suggests that both acid and sulfonamide substrates cyclize readily under these conditions, with the specific kinetics depending on the nucleophilicity of the oxygen vs. nitrogen attacking group and the stability of the developing carbocation intermediate.

### 4.4 Role of HFIP Solvent
HFIP (hexafluoroisopropanol) is a strongly hydrogen-bond-donating, weakly nucleophilic solvent that enhances acid-catalyzed reactions through:
1. Increased effective acidity of TfOH
2. Stabilization of cationic intermediates  
3. Poor solvation of adamantanol, driving precipitation

None of these effects are captured in our gas-phase model. The experimental observation that adamantanol is insoluble in both substrate/HFIP solutions provides an additional entropic driving force (precipitation removes product from equilibrium) not accounted for in the computed ΔG values, which assume all species at 1 M in homogeneous solution.

### 4.5 Quality of GFN2-xTB for This System
GFN2-xTB is parameterized for general thermochemistry and geometries across the periodic table. For organic molecules of this type, geometries are typically reliable, but relative energies may have errors of 20-40 kJ/mol compared to DFT. Key concerns:
- Relative energies of O-heterocycles (lactone) vs. N-heterocycles (pyrrolidine) may have systematic errors
- No dispersion correction (though GFN2 includes some dispersion-like terms)
- No implicit solvation

## 5. Conclusions

1. **Both cyclization reactions are thermodynamically favorable** at GFN2-xTB level, with ΔG(acid) = -89.7 kJ/mol and ΔG(amide) = -124.4 kJ/mol at 293.15 K (1 M standard state).

2. **The sulfonamide cyclization is more exergonic** than the carboxylic acid cyclization by 34.7 kJ/mol. This is consistent with the greater electronic driving force for N-heterocycle formation, partially offset by entropy.

3. **All 8 stationary points are verified minima** with zero imaginary frequencies at GFN2-xTB, providing a solid foundation for the thermochemical analysis.

4. **Critical gaps remain:**
   - No transition states or activation barriers → kinetics unknown
   - No solvation modeling → HFIP effects absent
   - No catalytic intermediates → mechanism uncharacterized
   - Semi-empirical level → DFT validation recommended

5. **The computational results are consistent with experiment** insofar as both reactions have large negative ΔG values, explaining why they proceed to completion under mild conditions. However, the relative rates cannot be predicted from thermodynamic data alone.

## 6. Data Availability

All computational inputs, outputs, and analysis scripts are archived at the paths referenced in `report/results.json`. The primary thermochemistry results are at `outputs/execution_jobs/job_11387bfdd23a4a5997b2b718d9e5c719/outputs/thermo_results.json`.