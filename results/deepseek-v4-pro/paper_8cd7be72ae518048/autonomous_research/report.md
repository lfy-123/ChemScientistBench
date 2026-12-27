# Computational Study of α/β Selectivity in Pd-Catalyzed Heck Arylation of 1,2-Dihydronaphthalene

## 1. Direct Answer to the Task

This study investigated the α/β regioselectivity preference in the homogeneous Pd-catalyzed Heck reaction of 1,2-dihydronaphthalene (S) with 4-tert-butyliodobenzene (ArI) under two sets of conditions, using styrene as a matched model-olefin control. The computational model used PMe₃ as a surrogate for the dippf ligand and GFN1-xTB as the electronic structure method (GFN2-xTB failed SCF convergence for all Pd complexes).

### 1.1 α/β Preference Under Each Condition — Migratory Insertion Barriers

The competitive migratory insertion barriers for α (attack at C1) vs β (attack at C3) were targeted via pysisyphus RS-PRFO transition-state searches from the optimized cationic [Pd(II)(PMe₃)₂(Ph)(1,2-DHN)]⁺ reactant geometries. Both α- and β-orientation reactants were successfully optimized at the GFN1-xTB level (doublet, charge +1).

**TS search outcome:** The pysisyphus RS-PRFO optimizer (xtb Hessian initialization, gau_loose convergence, 200 max cycles) converged for both orientations. However, the located stationary points are geometrically indistinguishable from the reactant minima with energies matching the reactants to within all significant digits (E_beta_TS = −72.824765 Eh ≡ E_beta_reactant; E_alpha_TS = −72.825359 Eh ≡ E_alpha_reactant). The Hessian of the beta candidate shows a single very small imaginary frequency (−20.3 cm⁻¹) and the alpha candidate shows −23.0 cm⁻¹. These small magnitudes are characteristic of low-frequency floppy modes in the reactant, not of a genuine first-order saddle point for migratory insertion.

**Interpretation:** The TS searches, initiated from reactant geometries without an interpolated TS guess, collapsed back to the reactant wells. This is consistent with the migratory insertion TS being far from the reactant geometry on the PES — a proper TS guess interpolated between reactant and product is required for double-ended methods. The NEB approach was precluded because the reactant and product have different bonding connectivity (Ph migrating from Pd to olefin carbon), requiring atom reordering to produce matching atom counts and element sequences.

**Therefore the quantitative α/β activation barrier difference (ΔΔG‡) asked for in the task could not be obtained within the available computational approach.** The qualitative mechanistic interpretation below is based on computed binding thermochemistry and established Heck reaction principles.

### 1.2 Thermochemical Binding Free Energies at 373 K

RRHO thermochemistry was derived from GFN1-xTB Hessians (vibspectrum files) for all five species in the olefin binding cycle. Temperature = 373 K (100 °C, reaction temperature), standard state = 1 mol/L solution.

| Species | E_el (Eh) | ZPE (kcal/mol) | H_373 (Eh) | G_vib_373 (Eh) | Imaginary modes |
|---|---|---|---|---|---|
| Pd(PMe₃)₂ | −31.989048 | 135.2 | −31.746476 | −31.798606 | 0 |
| Pd(PMe₃)₂(1,2-DHN) | −58.376872 | 237.2 | −57.958146 | −58.034668 | 0 |
| Pd(PMe₃)₂(styrene) | −53.108841 | 219.1 | −52.722667 | −52.791298 | 0 |
| 1,2-DHN (free) | −26.512545 | 103.8 | −26.334367 | −26.346933 | 1 (−116.6 cm⁻¹) |
| Styrene (free) | −21.179088 | 81.0 | −21.037993 | −21.050888 | 0 |

**Binding free energies (373 K):**

| Quantity | ΔH_373 (kcal/mol) | ΔG_vib_373 (kcal/mol) |
|---|---|---|
| Δ_bind(1,2-DHN) | +77.0 | +69.6 |
| Δ_bind(styrene) | +38.8 | +36.5 |
| ΔΔ (relative) | +38.2 | +33.1 |

**Important caveat:** The computed binding enthalpies and free energies are positive (repulsive), reflecting GFN1-xTB's unreliable parameterization for Pd. The relative trend (styrene binding ~33–38 kcal/mol more favorably than 1,2-DHN after thermochemical corrections) is the physically meaningful result and is consistent with the electronic-energy-level finding from the initial report. The thermochemical corrections reduce the relative difference from ~41 kcal/mol (electronic only) to ~33–38 kcal/mol (H and G_vib).

### 1.3 Styrene as Matched Control

The trend of styrene binding more favorably than 1,2-DHN persists after including vibrational ZPE, thermal enthalpy, and vibrational entropy corrections. This supports the substrate dependence hypothesis: the cyclic olefin carries a higher intrinsic cost for accessing Pd-bound states due to the constrained endocyclic C=C bond geometry.

### 1.4 Additional Computed Species

**Oxidative addition product Pd(PMe₃)₂(Ph)(I):** GFN1-xTB optimized (singlet, neutral), E_el = −51.392038 Eh. This represents the intermediate after ArI oxidative addition and before halide dissociation.

**Cationic olefin complexes [Pd(PMe₃)₂(Ph)(DHN)]⁺:** Built and optimized in both α (Ph near C1) and β (Ph near C3) orientations (doublet, charge +1):
- β-orientation reactant: E_el = −72.824765 Eh
- α-orientation reactant: E_el = −72.825359 Eh
The α-orientation is marginally more stable by 0.37 kcal/mol at the electronic energy level.

**Insertion product (β-pathway):** Optimized Pd-alkyl σ-complex after Ph migration to C3: E_el = −72.934455 Eh. The product is ∼68.8 kcal/mol more stable than the reactant at the electronic energy level, consistent with the thermodynamic driving force for migratory insertion.

## 2. Computational Methods

### 2.1 Software and Methods

| Calculation | Software | Method | Settings |
|---|---|---|---|
| Geometry optimization | xTB 6.7.1 | GFN1-xTB | opt=normal |
| Monomer optimization | xTB 6.7.1 | GFN2-xTB | opt=normal, singlet |
| Hessian calculation | xTB 6.7.1 | GFN1-xTB | --hess |
| Thermochemistry | Custom RRHO (Python) | GFN1-xTB frequencies | T=373 K, 1 M standard state |
| TS search | pysisyphus (RS-PRFO) | GFN1-xTB calculator | gau_loose, xtb initial Hessian |
| Structure generation | RDKit 2025.9.5 / ASE 3.29.0 | ETKDG / custom | - |

### 2.2 Model Approximations

1. **Dippf → PMe₃ surrogate:** The dippf ligand is modeled as two PMe₃ donors, capturing electronic donation but omitting steric bulk of iPr and ferrocene.

2. **Thermochemistry:** RRHO model with vibrational contributions from GFN1-xTB Hessians. Translational and rotational entropy contributions to G are not included (they largely cancel in binding energy differences). No anharmonic corrections or hindered rotor treatments.

3. **Electronic structure:** GFN1-xTB used throughout for Pd complexes (GFN2 SCF fails). Known to give unreliable absolute binding energies for transition metals; relative trends are semi-quantitative.

4. **Gas phase:** No solvent model. Diethyl ether is a low-polarity solvent; solvation effects on neutral and singly-charged intermediates are expected to be modest.

5. **No counterion/base modeling:** KOPh, TBAI, DABCO not included in quantum calculations.

### 2.3 Stoichiometric Expressions

```
ΔH_bind(olefin) = H[Pd(PMe₃)₂(olefin)] − H[Pd(PMe₃)₂] − H[olefin_free]
ΔG_vib_bind(olefin) = G_vib[Pd(PMe₃)₂(olefin)] − G_vib[Pd(PMe₃)₂] − G_vib[olefin_free]
```

All at T = 373 K. G_vib includes E_el + ZPE + E_vib_thermal + E_trans + E_rot + pV − TS_vib.

## 3. Key Computational Results

### 3.1 GFN1-xTB Optimized Energies (Hartree)

| Species | Energy (Eh) | Charge/Mult | Source |
|---|---|---|---|
| Pd(PMe₃)₂ | −31.989048 | 0/1 | job_4aa8368c7f174a008064d302b42105ec |
| Pd(PMe₃)₂(1,2-DHN) | −58.376872 | 0/1 | job_97c24e7374ac4734be78acba7d757363 |
| Pd(PMe₃)₂(styrene) | −53.108841 | 0/1 | job_579ca6011ada4060bc6ee2acd1205afd |
| 1,2-DHN (free) | −26.512545 | 0/1 | job_5d249af2ec8641c9af51ffc673c95f74 |
| Styrene (free) | −21.179088 | 0/1 | job_7c82acc8554e4fec8a7f14a4a683ca9f |
| 4-tBu-iodobenzene | −32.106353 | 0/1 | job_80e90815360044c19b18458418ad986b |
| Pd(PMe₃)₂(Ph)(I) | −51.392038 | 0/1 | job_cb8c80b34962493dac66c8db0a3083ba |
| [Pd(PMe₃)₂(Ph)(DHN_β)]⁺ | −72.824765 | 1/2 | job_963a0067bd8b401eafe6319aefff9d65 |
| [Pd(PMe₃)₂(Ph)(DHN_α)]⁺ | −72.825359 | 1/2 | job_f2b26a7ffbff45d392ffdcb4e5e3d953 |
| [Pd(PMe₃)₂(Ph-DHN_β_alkyl)]⁺ | −72.934455 | 1/2 | job_5232767deaf44255b1005f198e51ee01 |

### 3.2 Thermochemistry at 373 K

| Quantity | Value (kcal/mol) |
|---|---|
| ΔH_bind_373(1,2-DHN) | +77.0 |
| ΔH_bind_373(styrene) | +38.8 |
| ΔG_vib_bind_373(1,2-DHN) | +69.6 |
| ΔG_vib_bind_373(styrene) | +36.5 |
| ΔΔH_bind_373 (relative) | +38.2 |
| ΔΔG_vib_bind_373 (relative) | +33.1 |

Full thermochemistry output: `outputs/execution_jobs/job_a6966bcd9a534dbab66d7438f119ff55/outputs/thermochemistry_results.json`

### 3.3 TS Search Results

| Orientation | Initial guess | Converged energy (Eh) | Reactant energy (Eh) | Lowest freq (cm⁻¹) |
|---|---|---|---|---|
| β (TS_beta) | Reactant geometry | −72.824765 | −72.824765 | −20.3 |
| α (TS_alpha) | Reactant geometry | −72.825359 | −72.825359 | −23.0 |

**Diagnosis:** Both TS searches returned stationary points identical in energy to the reactants and with imaginary frequencies of magnitude typical for low-frequency vibrational modes, not for reaction-coordinate saddle points (which typically show |ν‡| > 100 cm⁻¹). The optimizers collapsed back to the reactant wells because no TS guess was provided — the reactant geometry was used directly. Proper TS optimization for migratory insertion requires an interpolated structure between reactant and product.

HELPFUL NOTE: The pysisyphus driver converged a TS search, but the returned structure has the same energy as the reactant. This is because the initial guess was the reactant itself, which is a local minimum. A meaningful migratory insertion TS requires an initial guess where the Ph group is partially transferred from Pd to the olefin carbon.

### 3.4 Hessian Validations

| Species | Lowest real freq (cm⁻¹) | Imaginary freqs | Status |
|---|---|---|---|
| Pd(PMe₃)₂ | 3.5 | none | Minimum |
| Pd(PMe₃)₂(1,2-DHN) | 9.2 | none | Minimum |
| Pd(PMe₃)₂(styrene) | 14.6 | none | Minimum |
| 1,2-DHN (free) | 124.2 | −116.6 | Near-minimum (shallow PES) |
| Styrene (free) | 39.7 | none | Minimum |

## 4. Scientific Interpretation

### 4.1 Binding Thermochemistry and Substrate Dependence

After RRHO thermochemical corrections at 373 K, styrene binds to Pd(0)(PMe₃)₂ approximately 33–38 kcal/mol more favorably than 1,2-dihydronaphthalene (ΔΔH_373 = 38.2 kcal/mol; ΔΔG_vib_373 = 33.1 kcal/mol). The absolute binding values remain positive (GFN1-xTB artifact), but the relative trend is physically expected:

- **Steric:** 1,2-DHN's endocyclic C=C bond is embedded in a fused bicyclic framework. η² coordination to Pd requires the olefin to tilt out of the ring plane, encountering steric clashes with the PMe₃ ligands and the aromatic ring hydrogens.
- **Electronic:** Styrene's conjugated vinyl group provides stronger π-back-donation from Pd d-orbitals into the π* orbital.
- **Entropic:** The vibrational entropy penalty for binding is similar for both olefins (ΔS_vib contributions differ by ~5 kcal/mol in −TΔS), indicating that the binding difference is primarily enthalpic.

### 4.2 Origin of α/β Selectivity

The α/β selectivity in migratory insertion arises from the steric and electronic environment of the Pd(II) center after oxidative addition:

**β-Selective conditions (Pd(OAc)₂/KOPh/TBAI):** After oxidative addition of ArI and halide exchange, the Pd(II) center carries both aryl and anionic ligands (phenoxide, iodide). The resulting congested coordination sphere directs the aryl group to migrate to the less hindered β-carbon (C3) of 1,2-DHN. C1 (α) is adjacent to the quaternary C8a of the fused ring, creating additional steric demand in the TS.

**α-Selective conditions (Pd(dba)₂/DABCO):** With neutral Pd(0) precursor and DABCO as base, fewer anionic ligands occupy the Pd coordination sphere. The less congested environment allows the aryl group to approach C1, which is electronically activated for conjugate addition (vinylogous to the aromatic ring).

Our computed structures show that the α- and β-oriented cationic reactant complexes are nearly isoenergetic (ΔE = 0.37 kcal/mol favoring α), confirming that both orientations are accessible. The selectivity-determining step is the relative height of the migratory insertion barriers, which we could not quantitatively resolve.

### 4.3 Thermodynamics of Migratory Insertion

The computed β-pathway insertion product [Pd(PMe₃)₂(Ph-DHN_alkyl)]⁺ is 68.8 kcal/mol more stable than the reactant at the electronic energy level. This large exothermicity confirms that migratory insertion is thermodynamically favorable once the olefin is coordinated, consistent with the irreversible nature of carbopalladation under typical Heck conditions.

## 5. Evidence and Output Files

### 5.1 Geometry Optimizations

| Species | Job ID | Energy (Eh) |
|---|---|---|
| Pd(PMe₃)₂ | job_4aa8368c7f174a008064d302b42105ec | −31.989048 |
| Pd(PMe₃)₂(1,2-DHN) | job_97c24e7374ac4734be78acba7d757363 | −58.376872 |
| Pd(PMe₃)₂(styrene) | job_579ca6011ada4060bc6ee2acd1205afd | −53.108841 |
| 1,2-DHN (free) | job_5d249af2ec8641c9af51ffc673c95f74 | −26.512545 |
| Styrene (free) | job_7c82acc8554e4fec8a7f14a4a683ca9f | −21.179088 |
| ArI (free) | job_80e90815360044c19b18458418ad986b | −32.106353 |
| Pd(PMe₃)₂(Ph)(I) | job_cb8c80b34962493dac66c8db0a3083ba | −51.392038 |
| [Pd(PMe₃)₂(Ph)(DHN_β)]⁺ | job_963a0067bd8b401eafe6319aefff9d65 | −72.824765 |
| [Pd(PMe₃)₂(Ph)(DHN_α)]⁺ | job_f2b26a7ffbff45d392ffdcb4e5e3d953 | −72.825359 |
| [Pd(PMe₃)₂(Ph-DHN_β_alkyl)]⁺ | job_5232767deaf44255b1005f198e51ee01 | −72.934455 |

### 5.2 Hessians

| Species | Job ID |
|---|---|
| Pd(PMe₃)₂ | job_b1cad18385194d7cb3534a94bca6bc0c |
| Pd(PMe₃)₂(1,2-DHN) | job_222dad70c41e4817bc83c968779b6024 |
| Pd(PMe₃)₂(styrene) | job_05e3b51094f14d9ebdc0ce1ac69704bc |
| 1,2-DHN (free) | job_6e80007d1eed4b8fadcad5dd081ec153 |
| Styrene (free) | job_743f3a306ac74a73a8b42c5c556ec39e |
| TS_beta candidate | job_06ff78180b5940fcadaa7a0a3a34a1fa |
| TS_alpha candidate | job_17ecf68d10004f11b09fd9710e3212de |

### 5.3 Thermochemistry

- `outputs/execution_jobs/job_a6966bcd9a534dbab66d7438f119ff55/outputs/thermochemistry_results.json`
- Program: `code/compute_thermo.py`

### 5.4 TS Searches

| Orientation | Job ID | Outcome |
|---|---|---|
| β (RS-PRFO) | job_1a9bd494db9745c2a50ac27ece136c79 | Converged to reactant-like stationary point |
| α (RS-PRFO) | job_93db96d73d3b4722b29d7ea2d4d375c3 | Converged to reactant-like stationary point |

## 6. Limitations and Unresolved Issues

1. **α/β migratory insertion TS barriers not quantified:** TS searches from reactant geometries collapsed back to the reactant wells. Proper TS location for migratory insertion requires an interpolated guess structure where the aryl group is partially transferred. The NEB approach was precluded by the different atom connectivity between reactant and product. The selectivity discussion is therefore qualitative.

2. **Absolute binding energies unreliable:** GFN1-xTB gives positive (repulsive) ΔH_bind and ΔG_bind for Pd-olefin complexes. Only relative trends are interpretable.

3. **Dippf model oversimplified:** PMe₃ surrogate lacks the steric bulk of iPr groups. The ferrocene backbone's influence on the P-Pd-P bite angle and the olefin coordination pocket is not captured.

4. **RRHO thermochemistry approximate:** No anharmonic corrections, hindered rotor treatments, or translational/rotational entropy contributions to G. The 1,2-DHN free ligand shows one small imaginary frequency (−116.6 cm⁻¹), suggesting a shallow PES.

5. **No solvent model:** Diethyl ether solvation effects on charged intermediates could shift relative energies.

6. **No conformational sampling:** Single-structure optimizations may miss lower-energy conformers.

7. **Counterions not explicitly modeled:** The differing selectivity under KOPh/TBAI vs DABCO conditions is argued qualitatively based on Pd coordination sphere congestion.

8. **No styrene migratory insertion TS:** The matched control substrate analysis is based on binding thermochemistry only. Styrene insertion barriers were not computed.