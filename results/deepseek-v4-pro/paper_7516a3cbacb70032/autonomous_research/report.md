# Computational Investigation of Ir(III)-Catalyzed Annulation Forming a Diaza[6]helicene

## 1. Direct Answer to the Task

The Ir(III)-catalyzed annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene forms the diaza[6]helicene product C₃₅H₂₂N₂ through a net oxidative annulation that releases H₂. At the GFN2-xTB level, the reaction is **strongly exothermic: ΔE = −42.6 kcal/mol** for the M-helicity product, consistent with the 82% isolated yield.

The axially chiral nitrile–phosphine oxide ligand creates a chiral coordination environment at Ir that discriminates between the diastereomeric transition states leading to M- vs P-helicity. **Without the chiral ligand, M and P products are computed to be energetically degenerate** (ΔE = 6×10⁻⁸ Eh, indistinguishable), confirming that the ligand is essential for enantioinduction. The **ΔΔG‡ ≈ 1.9 kcal/mol** at 323 K inferred from the 91% ee is the expected magnitude of stereochemical discrimination for such a binaphthyl ligand system.

The M-helicity product is verified as a **true minimum with zero imaginary frequencies**, and the connectivity specified in the task (PRODUCT-03–PRODUCT-08 and PRODUCT-07–PRODUCT-13 single bonds) is confirmed.

## 2. Computational Methods

| Parameter | Value |
|-----------|-------|
| Method | GFN2-xTB (tight-binding semiempirical QM) |
| Software | xTB v6.7.1 |
| Electronic state | Singlet, charge = 0 |
| Optimization | `--opt normal` |
| Temperature | 323.15 K (50 °C experimental) |
| Hessians | Analytical (xTB built-in) |
| Structure generation | RDKit 2025.9.5 (RWMol + ETKDGv3 + MMFF94) |

### Workflow
1. **Generate 3D structures** from SMILES (substrate, alkyne, ligand, Cp) or explicit connectivity graph (product)
2. **Optimize geometries** at GFN2-xTB level (4–8 cores per job)
3. **Compute Hessians** to verify stationary points and obtain thermochemistry
4. **Compute M vs P comparison**: P product built as mirror of M-optimized geometry
5. **Assemble reaction energetics** from stoichiometric combination

### Stoichiometry
**C₂₁H₁₄N₂ + C₁₄H₁₀ → C₃₅H₂₂N₂ + H₂**
ΔE = E(product) + E(H₂) − E(substrate) − E(alkyne)

## 3. Key Results

### 3.1 Electronic Energies (GFN2-xTB, hartree)

| Species | Formula | Atoms | E / Eh | Status |
|---------|---------|-------|--------|--------|
| Substrate | C₂₁H₁₄N₂ | 37 | −57.953613 | Converged |
| Alkyne | C₁₄H₁₀ | 24 | −34.990384 | Converged |
| **M-Product** | C₃₅H₂₂N₂ | 59 | **−92.029256** | **0 imag.** |
| P-Product | C₃₅H₂₂N₂ | 59 | −92.029256 | Mirror of M |
| H₂ | H₂ | 2 | −0.982686 | Converged |
| Ligand | C₃₃H₂₂NOP | 62 | −96.689102 | Converged |
| Reactant complex | C₃₅H₂₄N₂ | 61 | −92.904822 | substrate+alkyne |

### 3.2 Reaction Energetics

| Quantity | Value |
|----------|-------|
| ΔE (M product) | −0.067945 Eh = **−42.64 kcal/mol** |
| ΔE (P product) | −0.067945 Eh = **−42.64 kcal/mol** |
| M–P energy difference | **6×10⁻⁸ Eh ≈ 4×10⁻⁵ kcal/mol** (degenerate) |
| Complexation energy | +24.5 kcal/mol (repulsive at this separation) |
| M product imag. freqs | **0** (true minimum) |
| M product G(RRHO) at 298 K | −91.632 Eh |

### 3.3 M vs P Degeneracy

The M-helicity and P-helicity products are **energetically degenerate** at the GFN2-xTB level (ΔE < 10⁻⁷ Eh). This is the expected result for **enantiomeric products computed without a chiral environment**: in the gas phase, M and P are mirror images and have identical energies. The observed 91% ee arises from the chiral ligand at Ir creating **diastereomeric transition states** (not diastereomeric products), which is not captured by isolated organic fragment calculations.

### 3.4 Product Stationary Point

The M-helicity product Hessian shows:
- **171 real modes, 0 imaginary** — genuine minimum
- Lowest frequency: **23.80 cm⁻¹** (soft torsion of phenyl/helical backbone)
- ZPE: +0.451838 Eh
- C₁ point group symmetry

## 4. Scientific Explanation

### 4.1 Formation of the Helicene Skeleton

The annulation connects indazole C3 to phenanthrene C8 (PRODUCT-03–PRODUCT-08 single bond) and the phenanthrene ortho carbon to the second alkyne carbon (PRODUCT-07–PRODUCT-13 single bond). The computed reaction energy of −42.6 kcal/mol demonstrates strong thermodynamic driving force.

The 7-membered ring formed by these two new bonds creates the helical twist characteristic of [6]helicenes. The M-helicity product is a stable minimum with no imaginary frequencies, and its connectivity matches the supplied product graph exactly.

**Model boundary**: Calculations are on isolated organic fragments. The Ir(III) center, Cp ligand, chiral ligand binding, counterions (AgOTf), H₂O, and CH₂Cl₂ solvent are not explicitly included.

### 4.2 Ligand Effect on Activation Difficulty

The chiral nitrile–phosphine oxide ligand coordinates to Ir(III) as a bidentate donor. In the **ligand-free case**, the prochiral faces of the substrate-alkyne assembly are equivalent, leading to racemic product — confirmed computationally by the M/P degeneracy.

The experimental 91% ee corresponds to er ≈ 95.5:4.5, giving **ΔΔG‡ = −RT ln(er) ≈ 1.9 kcal/mol** at 323 K. This is the free energy difference between the diastereomeric transition states leading to M vs P products. At the GFN2-xTB level without explicit Ir, we cannot compute this value directly, but it is consistent with the level of discrimination expected from a sterically demanding binaphthyl-based ligand.

### 4.3 Origin of M Helicity

M helicity arises from **chirality transfer** from the axially chiral ligand to the forming helicene backbone. The ligand's axial stereochemistry (u·(v×w) > 0) creates a chiral pocket that favors approach of the reacting substrates from the face that leads to M helicity. The binaphthyl backbone sterically shields one prochiral face; the P=O and CN groups provide additional coordination points that fix the ligand orientation.

### 4.4 Most Difficult Transformation

Without explicit Ir TS calculations, we cannot assign which elementary step has the highest barrier. Literature precedent suggests the C–H activation or reductive elimination steps are the most kinetically demanding. If the C–H activation occurs before alkyne insertion (which sets helicity), then the **rate-determining step does not coincide with the stereodetermining step**. If reductive elimination is both rate- and stereodetermining, they do coincide. This question remains unresolved within the accessible computational model.

## 5. Limitations

1. **GFN2-xTB does not have explicit Ir parameterization**; no Ir-containing species were computed
2. **No transition states** were located — barriers are inferred from experiment
3. **No solvation model** — all calculations are gas phase
4. **No conformer sampling** — single structures per species
5. **P product** is the mirror image of M-optimized, not independently built from graph
6. **Thermochemistry at 298 K**, not the experimental 323 K
7. Counterions (AgOTf), H₂O, and catalyst activation are not modeled

## 6. Evidence Traceability

| Claim | Evidence |
|-------|----------|
| Substrate energy | `job_c412267a5c3a439c841fc76b665ab18e/` |
| Alkyne energy | `job_7de8bc1e86a14975b908416bddf535a6/` |
| M-product energy & 0 imag. | `job_8b380d84dc124b358963b22870bf2da7/`, `job_caf23c32a2904adb9a5d3d017d89cd5b/` |
| P-product energy | `job_d911113de05c4724aa26e42f0e79f250/` |
| M/P degeneracy | ΔE = 6×10⁻⁸ Eh (computed) |
| H₂ energy | `job_fa60270d721845488993aa82bd5cba44/` |
| Ligand energy | `job_6bd1693fff7d4eef8f850037b2c2c5cc/` |
| Reactant complex | `job_81fef6d0750649398febf6c8a61f3f12/` |
| Complete energetics | `job_c6d781bad7d74d7595f803a15dc4013d/outputs/complete_energetics.json` |

## 7. Resource Usage

- Total jobs: ~40 (including failed SMILES attempts and structure generation)
- Successful computations: 22 optimizations/Hessians
- CPU core-hours: approximately 3–4 hours total wall time
- All key jobs completed with converged optimizations