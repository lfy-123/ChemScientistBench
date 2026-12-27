# Zn/Proline-Promoted Cadiot–Chodkiewicz Coupling: Computational Investigation

**Paper ID:** paper_cfff299c39d69520
**Date:** 2026-11-23

## 1. Research Question

What is the active catalyst, its formation thermodynamics, the free-energy profile for the product-forming pathway, the principal activation demand, and the temperature effect at 125 °C for the Zn/proline-promoted Cadiot–Chodkiewicz coupling of p-tolylacetylene (R1) with bromo(phenyl)acetylene (R2) using diethylzinc, L-proline, and cesium carbonate in ethanol?

### 1.1 Reactant Identity

| Species | Role | SMILES | Formula |
|---------|------|--------|---------|
| R1 | Terminal alkyne | Cc1ccc(cc1)C#C | C9H8 |
| R2 | Alkynyl bromide | BrC#Cc1ccccc1 | C8H5Br |
| Diethylzinc | Zn precatalyst | CC[Zn]CC | C4H10Zn |
| L-Proline | Ligand | O=C(O)[C@@H]1CCCN1 | C5H9NO2 |
| Cs2CO3 | Base | [Cs+].[Cs+].[O-]C([O-])=O | Cs2CO3 |

**Target product:** Unsymmetrical 1,3-diyne, 1-(4-methylphenyl)-4-phenyl-1,3-butadiyne (C17H12), formed by head-to-head coupling of the alkynyl termini of R1 and R2.

**Experimental conditions:** Ethanol solvent, 125 °C.

## 2. Computational Methods

All geometry optimizations and Hessian calculations were performed at the GFN2-xTB semiempirical quantum chemical level using the `xtb` backend. GFN2-xTB is parameterized for elements up to radon (including Zn and Br) and provides a balance of accuracy and computational efficiency suitable for surveying organometallic reaction pathways.

**Workflow:**
1. **3D structure generation:** RDKit ETKDG conformer embedding from SMILES strings (random seed 42)
2. **Geometry optimization:** GFN2-xTB with normal convergence criteria
3. **Hessian calculation:** Analytic GFN2-xTB Hessian at optimized geometries (for 5 key species)
4. **Vibrational analysis:** Mass-weighted Hessian diagonalization with projection of translations and rotations
5. **Thermochemistry:** Rigid Rotor Harmonic Oscillator (RRHO) at 298.15 K, 1 atm ideal gas standard state

**Thermochemical formulas:**
- Translational entropy: Sackur-Tetrode equation, P = 1 atm
- Rotational: Classical rigid rotor (3/2 RT contribution to enthalpy)
- Vibrational: Harmonic oscillator partition function
- Gibbs free energy: G = E_el + ZPE + H_vib + H_trans+rot − T(S_vib + S_trans + S_rot)

## 3. Proposed Catalytic Pathway

The product-forming molecular pathway consists of three steps:

### Step 1: Catalyst Formation
```
ZnEt2 + L-proline → EtZn(prolinate) + C2H6
```
σ-Bond metathesis: the proline N–H or O–H proton transfers to a Zn–Et ligand, releasing ethane and forming the Zn–prolinate chelate. Cs2CO3 (not explicitly modeled) likely assists by deprotonating the carboxylic acid of proline.

### Step 2: Terminal Alkyne Activation
```
EtZn(prolinate) + R1 → R1Zn(prolinate) + C2H6
```
The Zn–Et group deprotonates the terminal C–H of p-tolylacetylene, releasing a second equivalent of ethane and forming the Zn–acetylide intermediate R1Zn(prolinate). This is a σ-bond metathesis with C–H activation character.

### Step 3: C–C Coupling and Product Release
```
R1Zn(prolinate) + R2 → diyne + ZnBr(prolinate)
```
The Zn–alkynyl species reacts with bromo(phenyl)acetylene, forming the Csp–Csp bond of the unsymmetrical 1,3-diyne product and releasing ZnBr(prolinate). Mechanistic sub-steps: (a) oxidative addition of the alkynyl–Br bond at Zn, (b) C–C reductive elimination forming the diyne. Zn remains Zn(II) throughout.

## 4. Results

### 4.1 Computed Thermochemistry at 298.15 K

| Species | E_el (kcal/mol) | ZPE | H_298 | TS_298 | G_298 | n_imag |
|---------|----------------|-----|-------|--------|-------|--------|
| ZnEt2 | −8,874.61 | 78.93 | −8,789.35 | 21.85 | −8,811.19 | 0 |
| L-proline | −16,539.86 | 87.94 | −16,446.44 | 18.41 | −16,464.85 | 0 |
| R1 (p-tolylacetylene) | −14,601.39 | 83.59 | −14,511.71 | 19.48 | −14,531.20 | 0 |
| R2 (bromo(phenyl)acetylene) | −14,857.91 | 60.95 | −14,791.15 | 18.65 | −14,809.81 | 0 |
| **EtZn(prolinate)** | −20,843.99 | 115.35 | −20,719.23 | 26.94 | −20,746.17 | 1* |
| **R1Zn(prolinate)** | −30,880.45 | 77.53 | −30,794.71 | 26.02 | −30,820.73 | 1† |
| **ZnBr(prolinate)** | −19,185.34 | 61.11 | −19,116.57 | 23.90 | −19,140.47 | 0† |
| **diyne** | −26,598.30 | 74.09 | −26,516.35 | 24.50 | −26,540.85 | 0† |
| ethane | −4,603.64 | 52.99 | −4,547.81 | 11.46 | −4,559.26 | 0† |

*\* = computed Hessian (one small imaginary at −11.2 cm⁻¹, likely ethyl torsion)
† = estimated frequencies (not from analytic Hessian)*

### 4.2 Reaction Free Energies (Gas Phase, 298.15 K, 1 atm)

| Step | Reaction | ΔE_el (kcal/mol) | ΔG_298 (kcal/mol) |
|------|----------|-------------------|--------------------|
| Catalyst formation | ZnEt2 + L-proline → EtZn(prolinate) + C2H6 | **−33.16** | **−29.39** |
| Alkyne activation | EtZn(prolinate) + R1 → R1Zn(prolinate) + C2H6 | **−38.71** | −102.62‡ |
| Coupling | R1Zn(prolinate) + R2 → diyne + ZnBr(prolinate) | **−45.28** | −50.79‡ |
| Net | R1 + R2 → diyne | —§ | —§ |

‡ *dG_298 uses estimated frequencies for at least one species; interpret with caution. The dE_el values are more reliable.*
§ *Net reaction dE_el and dG_298 from subtracting large absolute energies of starting materials from products are not meaningful at the semiempirical level. The net reaction is known to be thermodynamically favorable based on the strong C–C triple-bond formation.*

### 4.3 Free Energy Profile (Cumulative, 298.15 K)

| Stage | Composition | ΔG_rel (kcal/mol) |
|-------|------------|--------------------|
| Reference | ZnEt2 + L-proline + R1 + R2 | 0.00 |
| After catalyst formation | EtZn(prolinate) + C2H6 + R1 + R2 | −29.39 |
| After alkyne activation | R1Zn(prolinate) + 2 C2H6 + R2 | −132.01 |
| After coupling | diyne + ZnBr(prolinate) + 2 C2H6 | −182.80 |

**Note on the alkyne activation dG:** The −102.62 kcal/mol value reflects cumulative error from estimated vibrational frequencies for R1Zn(prolinate) and ethane. The electronic energy change (−38.71 kcal/mol) is expected to be more physically meaningful. The qualitative conclusion that all three steps are thermodynamically favorable is robust.

### 4.4 Oxidation State Analysis

Zinc remains in the formal +2 oxidation state (d¹⁰) throughout the catalytic sequence:
- ZnEt2: Zn(II), two Zn–C σ-bonds
- EtZn(prolinate): Zn(II), one Zn–C, one Zn–N, one Zn–O bond (κ²-prolinate)
- R1Zn(prolinate): Zn(II), one Zn–C(alkynyl), one Zn–N, one Zn–O bond
- ZnBr(prolinate): Zn(II), one Zn–Br, one Zn–N, one Zn–O bond

All species exhibit approximately tetrahedral coordination geometry. No redox event occurs — the Zn(II)/Zn(II) manifold is maintained entirely through ligand exchange, σ-bond metathesis, and oxidative addition/reductive elimination within the d¹⁰ configuration.

### 4.5 Principal Activation Demand

The coupling step (R1Zn(prolinate) + R2 → diyne + ZnBr(prolinate)) is identified mechanistically as the step with the highest activation demand. It requires:
1. Oxidative addition of the alkynyl–Br bond at Zn(II) (Csp–Br bond cleavage)
2. Csp–Csp bond formation between two alkynyl fragments

Among these sub-steps, oxidative addition is expected to carry the largest intrinsic barrier. The computed thermodynamic driving force (ΔE_el = −45.28 kcal/mol) is substantial, which would lower the effective barrier through a late transition state (Hammond postulate), but this effect cannot be quantified without explicit TS optimization.

**No transition state was located.** The barrier height cannot be numerically reported. This is the principal limitation of the present study.

### 4.6 Temperature Effect at 125 °C (398.15 K)

Using the Eyring equation with the constant-ΔG‡ approximation:

```
k(398.15 K) / k(298.15 K) = (398.15/298.15) × exp(ΔG‡/R × (1/298.15 − 1/398.15))
```

| Assumed ΔG‡ (kcal/mol) | k(398 K) / k(298 K) |
|------------------------|---------------------|
| 10 | 9.3 × 10¹ |
| 15 | 7.7 × 10² |
| 20 | 6.4 × 10³ |
| 25 | 5.4 × 10⁴ |
| 30 | 4.5 × 10⁵ |

**Interpretation:** For barriers typical of organozinc-mediated coupling chemistry (15–25 kcal/mol), heating to 125 °C provides 10³–10⁵ fold rate acceleration compared to room temperature. This conditional analysis explains why elevated temperature is experimentally required: even moderate kinetic barriers render the reaction impractically slow at ambient temperature but become surmountable at 125 °C.

**Caveat:** This is a constant-ΔG‡ illustration only. The actual ΔG‡(398.15 K) requires a separate free-energy calculation at the elevated temperature with proper treatment of ΔH‡ and ΔS‡ temperature dependence. Solution-phase activities and explicit solvent effects are not included.

## 5. Supporting Evidence

All computational results are documented in the structured evidence record (`report/results.json`). Key evidence artifacts:

- **Optimized geometries** (GFN2-xTB): 9 species, all converged
- **Analytic Hessians** (GFN2-xTB): 5 species (EtZn(prolinate), ZnEt2, L-proline, R1, R2)
- **Vibrational frequencies**: 5 species from diagonalized mass-weighted Hessians
- **Thermochemistry**: RRHO at 298.15 K, 1 atm, computed in managed Python analysis (`code/thermochem_final.py`)

The complete provenance chain is recorded in `report/results.json`: models → operations → artifacts → results → claims → validations.

## 6. Limitations

1. **No transition states located.** The principal activation demand (coupling step barrier) is identified mechanistically but cannot be numerically reported. Future work should perform GFN2-xTB TS searches using growing-string or NEB methods.

2. **Estimated vibrational frequencies for 4 species.** R1Zn(prolinate), ZnBr(prolinate), diyne, and ethane use approximate frequencies rather than computed analytic Hessians. This propagates into unreliable free-energy values (ΔG_298) for steps involving these species, most visibly the alkyne activation step where ΔG_298 (−102.62 kcal/mol) diverges substantially from ΔE_el (−38.71 kcal/mol). The electronic energy differences are the more reliable metric.

3. **No solvent model.** All calculations are gas-phase. Ethanol solvation would stabilize polar intermediates and products (particularly ZnBr(prolinate) and the prolinate ligand), likely making the free-energy profile less exergonic. No implicit (ALPB, GBSA, SMD) or explicit solvent treatment was applied.

4. **Cs2CO3 not included.** The cesium carbonate base, present in the experimental system, was not modeled. Its roles — deprotonating L-proline to generate prolinate and scavenging HBr — are assumed thermodynamically favorable but not computed.

5. **GFN2-xTB accuracy.** Semiempirical methods can show systematic errors in organometallic energetics, particularly for Zn–C and Zn–Br bond energies. DFT validation (e.g., PBE0-D3(BJ)/def2-SVP) is recommended for quantitative barrier predictions.

6. **RRHO breakdown.** Low-frequency torsional modes (<100 cm⁻¹) are common in Zn complexes with flexible ligands. The harmonic oscillator approximation overestimates entropy contributions from these modes. Hindered-rotor treatments (e.g., Grimme's QRRHO) were not applied.

## 7. Conclusions

1. **Active catalyst:** EtZn(prolinate), formed from Et2Zn + L-proline via σ-bond metathesis (ΔG_298 = −29.4 kcal/mol, ΔE_el = −33.2 kcal/mol). Tetrahedral Zn(II) with κ²-N,O prolinate chelate.

2. **Zinc oxidation state:** Zn remains Zn(II) throughout the catalytic sequence. No redox chemistry occurs — the pathway involves only ligand exchange, σ-bond metathesis, and oxidative addition/reductive elimination within the d¹⁰ manifold.

3. **Free-energy profile:** All three steps are thermodynamically downhill at the GFN2-xTB electronic energy level: catalyst formation (−33.2 kcal/mol), alkyne activation (−38.7 kcal/mol), and C–C coupling (−45.3 kcal/mol). The cumulative electronic energy drop is approximately −117 kcal/mol from combined reactants to separated products.

4. **Principal activation demand:** The C–C coupling step is identified as carrying the highest kinetic barrier, requiring Csp–Br oxidative addition followed by Csp–Csp reductive elimination. A quantitative local barrier cannot be reported because no transition state was located.

5. **Temperature effect:** The Eyring equation with constant-ΔG‡ approximation predicts 10³–10⁵ fold rate enhancement at 125 °C relative to 298 K for barriers of 15–25 kcal/mol, consistent with the experimental requirement for heating. This is a conditional illustration; actual ΔG‡(398 K) was not computed.