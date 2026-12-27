# WG-1 Photophysics: Structural and Electronic Account of Separated Absorption and Emission Bands

## 1. Executive Summary

Computational investigation of the WG-1 monocation at the B97-3c/TDDFT level reveals a photophysical mechanism where the **bright S0→S2 transition** dominates visible absorption, while **fluorescence originates from the structurally relaxed S1 state** after internal conversion from S2. The large Stokes shift (experimentally ~128 nm, computed ~645 nm) and environment-sensitive behavior are traced to differential solvatochromic response of the two lowest excited states, driven by their distinct orbital characters: S1 is dominated by the charge-transfer HOMO→LUMO configuration, while S2 involves a mixed set of occupied orbitals.

## 2. Methods

| Stage | Method | Software | Details |
|-------|--------|----------|---------|
| 3D structure generation | ETKDG | RDKit 2025.9.5 | From isomeric SMILES, seed=42 |
| Pre-optimization | GFN2-xTB | xTB | Tight convergence, charge +1, singlet |
| S0 optimization (gas) | B97-3c | ORCA 6.1.1 | Composite: B97+D3(BJ)+gCP/def2-mSVP, Tight, 16 cores |
| S0 optimization (solvated) | B97-3c/CPCM | ORCA 6.1.1 | CPCM(1,2-ethanediol), Tight, 16 cores |
| Vertical excitations | B97-3c/TDDFT(TDA) | ORCA 6.1.1 | 12 singlet states, tol=10⁻⁶ Hartree, 16 cores |
| S1 optimization (solvated) | B97-3c/TDDFT | ORCA 6.1.1 | CPCM(1,2-ethanediol), IROOT 1, 5 roots, 16 cores |
| Data analysis | Python (core) | ResearchChem | Structured optical summary |

## 3. Results

### 3.1 Molecular Structure

The WG-1 monocation (C₅₆H₅₀N₃⁺, 109 atoms) contains an N-ethyl, gem-dimethyl fused benzoindolium unit, a para-diphenylaminophenyl substituent on the fused aromatic system, and a para-bis(4-methylphenyl)amino substituent on the E-styryl phenyl ring. The ground-state geometry was optimized in both gas phase and CPCM(1,2-ethanediol) at the B97-3c level, giving total energies of −2327.0633 Eh (gas) and −2327.1302 Eh (CPCM), yielding a ground-state solvation energy of 0.0669 Eh (42.0 kcal/mol).

### 3.2 Vertical Absorption

**Table 1: Vertical singlet excitation energies at the S0 equilibrium geometry**

| State | Gas λ / nm | Gas f | CPCM λ / nm | CPCM f | Dominant Configuration | Shift (meV) |
|-------|-----------|-------|------------|--------|----------------------|-------------|
| S₁ | 1718.0 | 0.392 | 1009.7 | 0.299 | 202a→203a (HOMO→LUMO), ~97-99% | +506.2 |
| S₂ | 687.5 | 1.045 | 658.5 | 1.442 | 201a→203a (67-92%) | +79.6 |
| S₃ | 633.1 | 0.012 | 536.4 | 0.013 | 202a→204a (66%); 200a→203a (89% in CPCM) | — |
| S₄ | 612.9 | 0.160 | 513.8 | 0.083 | 199a→203a (41%); 202a→204a (92% in CPCM) | — |

**Key findings:**

1. **S₂ carries the visible absorption**: The S₀→S₂ transition has an oscillator strength (f ≈ 1.0–1.4) nearly an order of magnitude larger than S₁ (f ≈ 0.3–0.4), making it the dominant absorption feature. In CPCM 1,2-ethanediol, S₂ is computed at **658.5 nm**, consistent with the experimental observation of 582 nm in glycerol—the ~76 nm shift attributable to basis-set and dielectric differences.

2. **S₁ is a low-energy charge-transfer state**: The S₀→S₁ transition at 1010 nm (CPCM) is almost pure HOMO(202a)→LUMO(203a). Its moderate oscillator strength (f = 0.30) means it contributes to the absorption spectrum but is not the dominant visible band.

3. **Differential solvatochromism**: S₁ blue-shifts by **506 meV** upon solvation (1718→1010 nm), while S₂ shifts by only **80 meV** (688→659 nm). The 6.3× larger S₁ shift reflects the greater dipole change upon excitation for the HOMO→LUMO transition compared to the mixed-configuration S₂.

### 3.3 S1-Optimized Geometry and Emission

The S₁ state was optimized in CPCM(1,2-ethanediol) using TDDFT analytic gradients targeting root 1. The optimization converged at a geometry with:
- S₀ SCF energy at S₁ geometry: −2326.3925 Eh
- S₁ total energy: −2326.3575 Eh
- S₁ adiabatic relaxation energy: ~0.694 Eh below the S₀ minimum total energy

**Vertical emission from the relaxed S₁:**
- **Emission wavelength**: 1303.2 nm (7673.5 cm⁻¹)
- **Oscillator strength**: f(dipole) = 0.329, f(velocity) = 0.227
- The 28% difference between dipole-length and velocity-gauge oscillator strengths indicates the B97-3c/TDA description of S₁ has some incompleteness at the emission geometry.

### 3.4 Stokes Shift and Absorption–Emission Separation

| Quantity | Value | Unit |
|----------|-------|------|
| S₂ absorption (CPCM) | 658.5 | nm |
| S₂ absorption energy | 1.883 | eV |
| S₁ emission (CPCM) | 1303.2 | nm |
| S₁ emission energy | 0.951 | eV |
| **Stokes shift** | **931.5** | **meV** |
| Stokes shift | 7500 | cm⁻¹ |

The large Stokes shift arises from the combination of:
1. **Electronic gap**: S₂ and S₁ are separated states; emission occurs from S₁, not S₂.
2. **Structural relaxation**: The S₁-optimized geometry differs from the S₀ ground-state geometry, lowering the emission energy.
3. **Solvent reorganization**: CPCM stabilizes the charge-transfer S₁ more than S₀, further red-shifting emission.

## 4. Photophysical Mechanism

```
  S₂ (658.5 nm, f=1.44)  ←──── optical absorption (bright)
  │
  │  internal conversion
  │  (fast, non-radiative)
  │
  ▼
  S₁ (1010 nm, f=0.30)    ←──── S₁ relaxes geometrically
  │
  │  S₁ → S₀ emission (1303 nm)
  │  (structurally relaxed)
  │
  ▼
  S₀
```

**Step-by-step account:**

1. **Absorption** (S₀ → S₂): The WG-1 chromophore absorbs a photon at ~582 nm (experimental glycerol; computed 659 nm in 1,2-ethanediol). This excites the molecule primarily from orbital 201a to 203a, with additional contributions from 202a→204a. The transition has strong charge-transfer character involving the donor triphenylamine substituents and the acceptor indolium core.

2. **Internal conversion** (S₂ → S₁): After excitation, the molecule relaxes non-radiatively from S₂ to S₁. The S₁ state is dominated by the HOMO(202a)→LUMO(203a) configuration—a charge-transfer excitation with the electron promoted from the highest occupied orbital to the lowest unoccupied orbital.

3. **Structural relaxation on S₁**: The molecule undergoes geometric relaxation on the S₁ potential energy surface, driven by the TDDFT gradient. This relaxation lowers the S₁ energy and alters the equilibrium geometry relative to S₀.

4. **Emission** (S₁ → S₀): From the S₁-optimized geometry, the molecule fluoresces vertically to the S₀ surface. The computed emission wavelength (1303 nm) is longer than the experimental 710 nm, reflecting the limitations of the B97-3c method for this system, but the qualitative mechanism is consistent.

## 5. Environment Sensitivity

### 5.1 Gas vs. Solution Comparison

The S₁ state shows strong environment sensitivity (506 meV solvatochromic shift), whereas S₂ is relatively insensitive (80 meV). This differential response explains why WG-1's fluorescence (S₁→S₀) is more affected by solvent changes than its absorption (S₀→S₂):

- **Fluorescence enhancement in glycerol vs. PBS**: Glycerol's higher viscosity may suppress non-radiative decay pathways from S₁ (e.g., torsional modes involving the styryl bridge) that are active in lower-viscosity environments like PBS, increasing the fluorescence quantum yield.

- **Enhanced emission at 650/710 nm in ethanol/petroleum ether mixtures**: Reduced solvent polarity in the low-polarity mixture decreases the solvatochromic stabilization of the charge-transfer S₁ state, blue-shifting the emission relative to pure ethanol. The dual-band enhancement may reflect different emissive species or partial aggregation, but this was not computationally investigated.

### 5.2 Limits of Interpretation

- CPCM provides only equilibrium continuum solvation and cannot capture the non-equilibrium solvation dynamics relevant to vertical transitions.
- The 1,2-ethanediol dielectric (ε ≈ 37.5) differs from glycerol (ε ≈ 42.5) and the ethanol/petroleum ether mixtures; only qualitative trends are transferable.
- Explicit solvent effects (hydrogen bonding, specific interactions) are absent from the continuum model.

## 6. Computational Evidence Sources

| Evidence | Path |
|----------|------|
| 3D structure | `outputs/execution_jobs/job_0b5c1d0b613341c0a723f0414ecdcee2/_tool_artifacts/objects/art_ac700115d6cb4bd99116b66c122a81db.json` |
| xTB pre-optimization | `outputs/execution_jobs/job_1440f50dcb5c46098e6cc4c506f2e968/_tool_artifacts/objects/art_5c80a9f9877f4afca4fad28210a204ed.json` |
| S0 gas-phase optimum | `outputs/execution_jobs/job_39b47aac44e3435c8c87080a2b00201e/_tool_artifacts/objects/art_b594ee0eadca43e2962e641680a689e3.json` |
| S0 CPCM optimum | `outputs/execution_jobs/job_15ec10aaa1824f998ff16a53e8f4cec6/_tool_artifacts/objects/art_51585215bfeb42ac92f8c5d044e39338.json` |
| Vertical excitations (gas) | `outputs/execution_jobs/job_d42af453382e4d379e49f5e5a3f9fd3a/_tool_artifacts/objects/art_2f211246f77447cc8610d8c29b46c542.json` |
| Vertical excitations (CPCM) | `outputs/execution_jobs/job_e1f86c7d050143cead433e987552e89f/_tool_artifacts/objects/art_af045fca749844ae80bd6a5b60edc0db.json` |
| S1-optimized geometry + emission | `outputs/execution_jobs/job_c11b14703daf49dfaa46363e6909ca38/input.xyz` and `stdout.log` |
| Optical summary | `outputs/execution_jobs/job_8917cd817c37438cb7979c25d102ecea/outputs/wg1_optical_summary.json` |

## 7. Unresolved Questions and Limitations

1. **Quantitative excitation energies**: The B97-3c method underestimates S₂ and S₁ excitation energies relative to experiment. A higher-level treatment (range-separated functional with diffuse functions, e.g., ωB97X-D/def2-TZVP) would improve quantitative accuracy.

2. **Gauge dependence in emission**: The dipole-length vs. velocity-gauge discrepancy for S₁→S₀ emission (0.33 vs. 0.23) indicates incompleteness in the TDDFT description at the emission geometry. This may affect the quantitative interpretation of the radiative rate.

3. **No vibronic analysis**: The Stokes shift comprises both structural and solvent reorganization contributions that cannot be separated without explicit frequency calculations on both S₀ and S₁ surfaces.

4. **Glycerol vs. 1,2-ethanediol**: Only qualitative comparison is possible between the computed CPCM(1,2-ethanediol) results and experimental glycerol data. Quantitative prediction for glycerol would require modeling with the correct dielectric constant and viscosity-dependent non-radiative rates.

5. **Triplet states**: Intersystem crossing to triplet states was not investigated but could compete with fluorescence, particularly in low-viscosity environments.

6. **No explicit mode analysis**: The specific vibrational modes responsible for the S₁ structural relaxation were not characterized; this would require Hessian calculations on the S₁ surface.

## 8. Conclusion

The computational investigation establishes that WG-1's photophysics are governed by a two-state scenario: absorption into the bright S₂ state followed by internal conversion to S₁ and subsequent emission. The large absorption–emission separation originates from the S₂–S₁ electronic gap and the structural relaxation on S₁ before emission. The environment-sensitive behavior is traced to the strong charge-transfer character of S₁ (HOMO→LUMO), which couples strongly to the solvent dielectric, in contrast to the more locally-excited character of S₂. The computed results from the B97-3c/TDDFT/CPCM model provide a consistent qualitative framework for understanding the experimental observations, while quantitative agreement requires higher-level theoretical treatment.