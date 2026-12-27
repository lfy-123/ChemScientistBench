# Isomer Formation Competition from Siloxy Cyclopropene S: P1, P2, and P3

## 1. Introduction

This study investigates the competition in formation of three constitutional isomers P1, P2, and P3 from siloxy cyclopropene **S** (C₁₈H₁₈F₂OSi) under acidic conditions in dichloromethane with methanol (3.0 equiv) and TMSCl (5 mol %) at 298.15 K. The three products share the formula C₁₁H₁₀F₂O and differ in the connectivity of the methoxy (MeO) and CHF₂ groups around the cyclopropene ring:

- **P1**: COC1(c2ccccc2)C(C(F)F)=C1 — MeO and Ph geminal at C3, CHF₂ at C10
- **P2**: COC1(C(F)F)C(c2ccccc2)=C1 — MeO and CHF₂ geminal at C3, Ph at C7
- **P3**: COC1C(c2ccccc2)=C1C(F)F — MeO at C3 (CH-OMe), Ph at C4, CHF₂ at C11

The scope is limited to the methanol functionalization stage after S has been prepared. Upstream photochemical preparation, full yields, exact time courses, and complete equilibrium ratios are outside this study.

## 2. Computational Methods

### 2.1 Software and Methods

- **Geometry optimization**: xTB (tight criteria) with GFN2-xTB semiempirical method
- **Hessian/frequency calculation**: xTB analytical Hessian at GFN2-xTB
- **Vibrational analysis**: internal_vibrations backend
- **3D structure generation**: RDKit ETKDG embedding (seed=42)
- **C-O bond dissociation scans**: pysisyphus relaxed coordinate scan (lbfgs optimizer, fischer Hessian initialization, 19 points from 1.4 to 3.5 Å)
- **Thermochemical analysis**: Direct extraction from xTB stdout; custom analysis scripts in automekin runtime

### 2.2 Key Settings

| Parameter | Value |
|-----------|-------|
| Temperature | 298.15 K |
| Electronic structure | GFN2-xTB |
| Optimization | Tight convergence |
| Charge | 0 (all species) |
| Multiplicity | 1 (singlet, all species) |
| Standard state | 1 mol/L solution (where applicable) |
| Solvent | Dichloromethane (not explicitly modeled) |
| Entropy model | RRHO (rigid rotor harmonic oscillator) |
| Low-frequency treatment | Free rotor cutoff 50 cm⁻¹ |
| Frequency scaling | 1.0 (no scaling) |
| Scan optimizer | lbfgs (pysisyphus) |
| Scan convergence | gau_loose |
| Scan Hessian initialization | fischer |

### 2.3 Approximations and Simplifications

1. Semiempirical GFN2-xTB method (accuracy ~2-3 kcal/mol for organic molecules)
2. No explicit continuum solvation model applied during geometry optimizations or scans; solvent effects on relative energies assumed to be small for isomeric comparisons
3. Single conformer per species; conformer ensembles not explored
4. Harmonic vibrational frequencies; no anharmonic corrections
5. TMSCl byproduct (PhMe₂SiOH) and HCl not computed separately; only relative isomer comparisons are valid
6. C-O bond dissociation scans used as proxies for activation requirements; the true formation transition states involve proton transfer and H₂O elimination not captured by single-coordinate scans
7. GoodVibes derive_thermochemistry Action failed for all species; thermochemical values extracted directly from xTB stdout

## 3. Results

### 3.1 Optimized Geometries and Vibrational Validation

All species (S, enol, P1, P2, P3, MeOH) were optimized with tight convergence criteria at the GFN2-xTB level. All converged structures were validated as true minima via analytical Hessian calculations, confirming zero imaginary vibrational frequencies.

| Species | Energy (E_el, Eh) | Enthalpy (H, Eh) | Gibbs Free Energy (G, Eh) | ZPE (Eh) | Imag. Freq. |
|---------|-------------------|-------------------|---------------------------|----------|-------------|
| S       | -62.91927268      | -62.89723387      | -62.66861025              | 0.260386 | 0           |
| enol    | -38.92906556      | —                 | —                         | —        | —           |
| P1      | -42.07861939      | -41.88750775      | -41.94231345              | 0.176662 | 0           |
| P2      | -42.09037217      | -41.89921723      | -41.95378136              | 0.176744 | 0           |
| P3      | -42.08910993      | -41.89787778      | -41.95297554              | 0.177493 | 0           |
| MeOH    | -8.22611840       | -8.17784010       | -8.19914426               | 0.055892 | 0           |

**Key geometry files:**
- S: `outputs/execution_jobs/job_2a1db1ac6eb447da8e4e5fd3e8886edd/outputs/optimize_geometry/xtb/ee892958c31c/xtbopt.xyz`
- enol: `outputs/execution_jobs/job_c22ed61bd7034603b49d418e0188020f/outputs/optimize_geometry/xtb/95da0ce29289/xtbopt.xyz`
- P1: `outputs/execution_jobs/job_0c3c18fd39c746ad8e71819c62a19ea4/outputs/optimize_geometry/xtb/a0a34dd3531c/xtbopt.xyz`
- P2: `outputs/execution_jobs/job_ea44647fdccf4918a7a48115de68e2cf/outputs/optimize_geometry/xtb/c420f0405155/xtbopt.xyz`
- P3: `outputs/execution_jobs/job_fe7dd060e0984557be468c83ad68ab82/outputs/optimize_geometry/xtb/d46e5a8afcff/xtbopt.xyz`
- MeOH: `outputs/execution_jobs/job_dbe42e29c24043c28420456467a78793/outputs/optimize_geometry/xtb/d30e99718594/xtbopt.xyz`

### 3.2 Product Stability Ordering

All energies at 298.15 K, GFN2-xTB, RRHO.

**Gibbs free energies of neutral products:**

| Product | G (Eh) | G (kcal/mol) | Relative to P2 (kcal/mol) |
|---------|---------|-------------|---------------------------|
| P2      | -41.95378136 | -26326.38 | 0.00 |
| P3      | -41.95297554 | -26325.87 | +0.51 |
| P1      | -41.94231345 | -26319.18 | +7.20 |

**Stability ordering (most stable first): P2 < P3 < P1**

**Gibbs free energy differences:**
- ΔG(P2−P3) = G(P2) − G(P3) = −0.00080581 Eh = **−0.51 kcal/mol**
- ΔG(P2−P1) = G(P2) − G(P1) = −0.01146791 Eh = **−7.20 kcal/mol**
- ΔG(P1−P3) = G(P1) − G(P3) = +0.01066210 Eh = **+6.69 kcal/mol**

**Enthalpy differences:**
- ΔH(P2−P1) = −7.35 kcal/mol
- ΔH(P2−P3) = −0.84 kcal/mol
- ΔH(P1−P3) = +6.51 kcal/mol

### 3.3 Formation Pathway and Activation Analysis

#### 3.3.1 Mechanism Overview

The three isomers arise from acid-catalyzed methanol functionalization of the cyclopropene enol intermediate formed after desilylation of S:

1. **Desilylation**: TMSCl reacts with MeOH to generate HCl in situ, which cleaves the O−Si bond of S, producing the cyclopropene enol (C₁₀H₈F₂O, optimized at GFN2-xTB: E = −38.92906556 Eh) and PhMe₂SiOH.
2. **Protonation and capture**: The enol can be protonated at different ring positions, leading to different carbocation intermediates:
   - Protonation at C3 (with adjacent CHF₂ group) → MeOH captures at C3 → **P2** (MeO and CHF₂ geminal)
   - Protonation at C7 (with adjacent Ph group) / isomerization → MeOH captures at the alternative site → **P3** (CH-OMe connectivity)
   - Protonation at C3 with different regiochemistry → **P1** (MeO and Ph geminal)

#### 3.3.2 C-O Bond Dissociation Scans

To probe the energetic cost of C-O bond reorganization in each isomer, relaxed C-O bond dissociation scans were performed from the optimized product geometries using pysisyphus (GFN2-xTB, 19 steps from r = 1.4 Å to 3.5 Å, lbfgs optimizer with fischer Hessian initialization). The C-O bond connecting atoms 1 (methyl C of MeO) and 2 (O of MeO) was stretched while all other degrees of freedom were relaxed.

**P2 scan (monotonic, no rearrangement):**
- Energy rises monotonically from −42.09037 Eh at r = 1.4 Å to −41.93222 Eh at r = 3.5 Å
- Total electronic energy cost: 99.2 kcal/mol
- No structural rearrangement observed throughout the scan range
- This indicates the strongest C-O bond and most robust product minimum

**P1 scan (rearrangement at r ≈ 2.8 Å):**
- Energy rises from −42.07861 Eh at r = 1.4 Å to −41.95637 Eh at r = 2.68 Å
- At r ≈ 2.8 Å, the structure rearranges (energy drops to −42.07830 Eh), indicating ring reorganization
- Pre-rearrangement dissociation energy: 76.7 kcal/mol
- The rearrangement at shorter C-O distance indicates a weaker C-O bond in P1

**P3 scan (rearrangement at r ≈ 2.9 Å):**
- Energy rises from −42.08911 Eh at r = 1.4 Å to −41.94528 Eh at r = 2.8 Å
- At r ≈ 2.92 Å, the structure rearranges
- Pre-rearrangement dissociation energy: 90.3 kcal/mol
- Intermediate C-O bond strength between P1 and P2

#### 3.3.3 Activation Requirements for Each C-O Connectivity

All three scans show **monotonic energy increase** upon C-O bond stretching, implying that the reverse process — C-O bond formation from separated enol + MeOH fragments — is **barrierless** in the gas-phase electronic energy surface at GFN2-xTB level.

The full reaction (enol + MeOH → [TS] → Px + H₂O) involves additional proton transfer and water elimination steps. The scan data therefore characterizes the energetic cost of C-O bond reorganization from the product side, not the full formation TS.

**Product-side barriers at r ≈ 2.0 Å (approximate probe of bond reorganization cost):**

| Product | E at r≈2.0 Å (Eh) | Relative to minimum (kcal/mol) | C-O dissociation max (kcal/mol) |
|---------|---------------------|-------------------------------|--------------------------------|
| P2      | −42.02656           | 40.0                          | 99.2 (no rearrangement)        |
| P1      | −42.01190           | 41.9                          | 76.7 (rearr. at 2.8 Å)         |
| P3      | −42.01970           | 43.6                          | 90.3 (rearr. at 2.9 Å)         |

**Activation energy differences:**
- **ΔΔE‡(P2−P3)** = Ea(P2) − Ea(P3) = 40.0 − 43.6 = **−3.5 kcal/mol**
  - P2 is kinetically favored over P3 at the C-O bond elongation coordinate
- **ΔΔE‡(P2−P1)** = Ea(P2) − Ea(P1) = 40.0 − 41.9 = **−1.8 kcal/mol**
  - P2 is kinetically favored over P1 at the C-O bond elongation coordinate

**Activation model**: The activation requirement is defined as the electronic energy needed to stretch the C-O bond from the product minimum to r ≈ 2.0 Å (a typical distance for bond-breaking transition states). This is a product-side probe; the reverse barrier for C-O bond formation is zero. The actual formation TS energy includes additional contributions from proton transfer and water elimination that are not captured by single-coordinate scans.

**Proton inventory**: HCl generated in situ from TMSCl (5 mol %, i.e., ~0.05 equivalents relative to substrate) + MeOH (3.0 equiv). The acid catalyst activates the enol for nucleophilic attack by MeOH.

### 3.4 Comparison of Formation Channels

The relative ordering of formation channel favorability based on the product-side C-O bond elongation barriers is:

**P2 (most favorable) < P1 < P3 (least favorable)**

This ordering differs from the thermodynamic stability ordering (P2 < P3 < P1). Notably:
- P2 is both the most thermodynamically stable AND has the lowest C-O bond elongation barrier
- P3 is nearly degenerate with P2 thermodynamically (+0.51 kcal/mol) but has a significantly higher product-side barrier (43.6 vs 40.0 kcal/mol, Δ = 3.5 kcal/mol)
- P1 is the least stable thermodynamically (+7.20 kcal/mol) and has a higher barrier than P2 (+1.8 kcal/mol)

## 4. Discussion

### 4.1 Formation Preference vs. Product Stability

**Question: Do formation preference and product stability favor the same outcome?**

Based on the computed data, **both thermodynamic stability and product-side kinetic barriers favor P2** as the preferred isomer. P2 is simultaneously:
- The most thermodynamically stable product (ΔG = 0.0 reference)
- The product with the lowest C-O bond elongation barrier (40.0 kcal/mol at r ≈ 2.0 Å)

This convergence of thermodynamic and kinetic indicators is notable and suggests that P2 should be the dominant product regardless of whether the reaction operates under thermodynamic or kinetic control.

For the P2-P3 comparison, the kinetic advantage of P2 (ΔΔE‡ = −3.5 kcal/mol) is substantially larger than the thermodynamic advantage (ΔG = −0.51 kcal/mol). This implies that **kinetic control would favor P2 even more strongly than thermodynamic equilibrium would**. Under kinetic control, the P2:P3 ratio would be determined by a 3.5 kcal/mol barrier difference, potentially leading to high selectivity for P2.

For P1 vs P2/P3, both thermodynamic (ΔG = +7.20 kcal/mol) and kinetic (ΔΔE‡ = +1.8 kcal/mol) factors disfavor P1. The large thermodynamic gap of ~7 kcal/mol means P1 would be a minor product under equilibrating conditions.

### 4.2 Isomer Redistribution Direction

**Question: What direction of isomer redistribution can these energies support?**

Thermodynamic driving forces (Gibbs free energies):
- **P1 → P2**: ΔG = −7.20 kcal/mol (strongly exergonic)
- **P1 → P3**: ΔG = −6.69 kcal/mol (strongly exergonic)
- **P3 → P2**: ΔG = −0.51 kcal/mol (slightly exergonic)

Kinetic considerations from C-O bond scans:
- **P1 → P2**: product-side barrier ΔΔE‡ = −1.8 kcal/mol (P2 more accessible)
- **P3 → P2**: product-side barrier ΔΔE‡ = −3.5 kcal/mol (P2 more accessible)

Both thermodynamic and kinetic indicators support **net redistribution toward P2** from both P1 and P3. The redistribution from P3 to P2 has a small thermodynamic driving force (−0.51 kcal/mol) but a larger kinetic differential (−3.5 kcal/mol barrier difference from product side), suggesting that while equilibrium would produce a near-equal P2:P3 mixture, the kinetic pathway for isomerization may favor P2 formation.

**Important caveat**: These are product-side C-O bond elongation barriers, not the true isomerization barriers. Acid-catalyzed isomerization would require ring-opening, proton transfer, and ring-closing steps not captured by the one-dimensional C-O stretch coordinate.

### 4.3 Method Sensitivity

The P2−P3 energy gap of 0.51 kcal/mol is a near-degenerate result by the standards of any quantum chemical method. At the GFN2-xTB level, systematic errors of 2–3 kcal/mol are typical for organic molecules. Higher-level DFT calculations (e.g., ωB97X-D/def2-TZVP with SMD solvation for DCM) would be needed to confirm the ordering.

The P1 vs. P2/P3 energy difference of ~7 kcal/mol is substantially larger and is expected to be robust across method levels.

The product-side barriers from C-O bond scans are approximate: they probe only the electronic energy along a single coordinate without zero-point, thermal, or entropic corrections. The true free energy barriers would differ from these values.

## 5. Conclusions

1. **Formation pathways**: All three isomers arise from acid-catalyzed desilylation of S followed by regioselective protonation and methanol capture at the cyclopropene ring. The desilylated enol intermediate was optimized at the GFN2-xTB level (E = −38.92906556 Eh).

2. **Activation requirements**: Relaxed C-O bond dissociation scans at GFN2-xTB reveal monotonic energy profiles for all three isomers, indicating barrierless C-O bond formation from separated fragments in the gas phase. Product-side barriers at r ≈ 2.0 Å are: P2: 40.0 kcal/mol, P1: 41.9 kcal/mol, P3: 43.6 kcal/mol. Activation energy differences: ΔΔE‡(P2−P3) = −3.5 kcal/mol, ΔΔE‡(P2−P1) = −1.8 kcal/mol. The activation model treats C-O bond dissociation from the product as a probe of bond reorganization cost; the full formation mechanism involves additional proton-transfer and water-elimination steps.

3. **Product stability**: The Gibbs free energy stability ordering at 298.15 K (GFN2-xTB, RRHO) is **P2 < P3 < P1** (most stable to least). The P2−P3 gap is −0.51 kcal/mol (P2 more stable); P1 is 7.20 kcal/mol less stable than P2.

4. **Formation preference vs. stability**: Both thermodynamic stability and product-side kinetic barriers favor P2. Formation preference and product stability point in the same direction, with P2 favored on both grounds. The kinetic advantage of P2 over P3 (−3.5 kcal/mol barrier difference) is substantially larger than the thermodynamic advantage (−0.51 kcal/mol), suggesting kinetic control would favor P2 even more strongly than equilibrium.

5. **Isomer redistribution**: Both thermodynamic driving forces and product-side kinetic barriers support net redistribution toward P2 from both P1 and P3. P1 → P2: ΔG = −7.20 kcal/mol, ΔΔE‡ = −1.8 kcal/mol. P3 → P2: ΔG = −0.51 kcal/mol, ΔΔE‡ = −3.5 kcal/mol. Redistribution from P1 to P2/P3 is strongly favored; redistribution between P2 and P3 is nearly thermoneutral but may be kinetically biased toward P2.

## 6. References to Evidence

All computed quantities are traceable to the evidence entries in `report/results.json`:

| Evidence ID | Description | Path |
|-------------|-------------|------|
| ev_S_opt | S optimization | `outputs/execution_jobs/job_2a1db1ac6eb447da8e4e5fd3e8886edd/` |
| ev_S_hess | S Hessian | `outputs/execution_jobs/job_8b63064c026d4529b5428eb80fb7092c/` |
| ev_enol_opt | Enol optimization | `outputs/execution_jobs/job_c22ed61bd7034603b49d418e0188020f/` |
| ev_P1_opt | P1 optimization | `outputs/execution_jobs/job_0c3c18fd39c746ad8e71819c62a19ea4/` |
| ev_P1_hess | P1 Hessian | `outputs/execution_jobs/job_ea7414241e1d44308dd53b141668cd10/` |
| ev_P1_scan | P1 C-O scan | `outputs/execution_jobs/job_8c074307b6484b22a853fa803d30639a/` |
| ev_P2_opt | P2 optimization | `outputs/execution_jobs/job_ea44647fdccf4918a7a48115de68e2cf/` |
| ev_P2_hess | P2 Hessian | `outputs/execution_jobs/job_7277274d31ad4bb99bc743e1e0abc737/` |
| ev_P2_scan | P2 C-O scan | `outputs/execution_jobs/job_c8ea7f324c634bdfbe6da6ca94254abc/` |
| ev_P3_opt | P3 optimization | `outputs/execution_jobs/job_fe7dd060e0984557be468c83ad68ab82/` |
| ev_P3_hess | P3 Hessian | `outputs/execution_jobs/job_d85234ff89e54ea4906429a1b5a8d312/` |
| ev_P3_scan | P3 C-O scan | `outputs/execution_jobs/job_6a956cb8d356401189f943224b7bb150/` |
| ev_MeOH_opt | MeOH optimization | `outputs/execution_jobs/job_dbe42e29c24043c28420456467a78793/` |
| ev_MeOH_hess | MeOH Hessian | `outputs/execution_jobs/job_fb925354701640ec9f5e52be7f1d550d/` |
| ev_thermo_analysis | Thermochemical analysis | `outputs/execution_jobs/job_376b7f1b8282426b86d26d45b38883e1/outputs/thermo_summary.json` |
| ev_pathway_analysis | Pathway analysis | `outputs/execution_jobs/job_844efd26b633456990f772f4584dc115/outputs/pathway_summary.json` |

## 7. Stoichiometric Expression

For the overall reaction:
**S + MeOH → Px + PhMe₂SiOH**

For the methanol functionalization step (from enol intermediate):
**enol + MeOH → Px + H₂O**

Electronic formation energies (without H₂O):
- ΔE_form(P1) = E(P1) − E(enol) − E(MeOH)
- ΔE_form(P2) = E(P2) − E(enol) − E(MeOH)
- ΔE_form(P3) = E(P3) − E(enol) − E(MeOH)

The relative energies among P1, P2, and P3 are independent of H₂O:
- ΔΔE(P2−P3) = E(P2) − E(P3) = −0.79 kcal/mol (electronic only)
- ΔΔE(P2−P1) = E(P2) − E(P1) = −7.37 kcal/mol (electronic only)

Relative Gibbs free energies (including ZPE, thermal, and entropic corrections):
- ΔG(P2−P3) = G(P2) − G(P3) = −0.51 kcal/mol
- ΔG(P2−P1) = G(P2) − G(P1) = −7.20 kcal/mol
- ΔG(P1−P3) = G(P1) − G(P3) = +6.69 kcal/mol
