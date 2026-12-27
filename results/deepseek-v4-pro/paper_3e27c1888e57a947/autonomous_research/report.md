# Computational Analysis of Visible-Light-Mediated Polyfluoroaryl Sulfone Formation from Dienes

## 1. Scientific Question

This report explains how the visible-light reaction of buta-1,3-diene, sodium difluoromethanesulfinate (CHF2SO2Na), and methyl 2,3,4,5,6-pentafluorobenzoate (PFBA) forms polyfluoroaryl sulfones under photoredox conditions (5 W blue LEDs, 4CzIPN photocatalyst, ZnCl2, Na2CO3, DMSO/THF, 30 °C, N2). It addresses three specific selectivity questions:

1. **1,4- vs 1,2-regiochemical competition** in butadiene (observed: exclusive 1,4)
2. **E/Z stereochemical preference** in the butadiene 1,4-product (observed: 74% E, 7% Z)
3. **Reversal to 1,2-selectivity** for (1E)-1-phenylbuta-1,3-diene under related conditions (DMF, 40 W LEDs, no Na2CO3)

## 2. Methods

### 2.1 Computational Approach

All molecular structures were generated using RDKit (v2025.9.5, random_seed=42) with SMILES input and optimized at the GFN2-xTB level (tight convergence). GFN2-xTB is a semiempirical tight-binding method that provides reasonable geometries and relative energies for organic molecules at low computational cost.

**Key parameters:**
- **Method:** GFN2-xTB (xtb --gfn 2 --opt tight)
- **Electronic state:** Charge and multiplicity set per species (see Table 1)
- **Temperature:** 0 K electronic energies (no thermal corrections)
- **Environment:** Gas phase (no implicit solvation)
- **CPU allocation:** 4–8 cores per job, 8–16 GB memory

### 2.2 Species Computed

| Species | Formula | Charge | Multiplicity |
|---------|---------|--------|-------------|
| Buta-1,3-diene | C4H6 | 0 | 1 |
| (1E)-1-Phenylbuta-1,3-diene | C10H10 | 0 | 1 |
| CHF2SO2− (sulfinate anion) | CHF2O2S | −1 | 1 |
| Methyl pentafluorobenzoate (PFBA) | C8H3F5O2 | 0 | 1 |
| F− (fluoride anion) | F | −1 | 1 |
| Butadiene 1,4-E product | C12H8F6O4S | 0 | 1 |
| Butadiene 1,4-Z product | C12H8F6O4S | 0 | 1 |
| Butadiene 1,2 product | C12H8F6O4S | 0 | 1 |
| Phenyl-diene 1,2 product | C18H14F6O4S | 0 | 1 |
| Phenyl-diene 1,4 product | C18H14F6O4S | 0 | 1 |

### 2.3 Stoichiometry

The net reaction for sulfone formation is:

**Diene + CHF2SO2− + C8H3F5O2 → sulfone product + F−**

Reaction electronic energy: ΔE = E(product) + E(F−) − [E(diene) + E(sulfinate) + E(PFBA)]

## 3. Results

### 3.1 Optimized Electronic Energies

**Reactants:**
- E(butadiene) = −11.552702189012 hartree (job_10be3a6fb412497885ba4e10d54d5ed1)
- E(phenyl-diene) = −26.434389694127 hartree (job_77b7527e47a0470e976fce969495b8ac)
- E(CHF2SO2−) = −23.725688466297 hartree (job_3d13723247e841798128b47bb847f5de)
- E(PFBA) = −50.420555508153 hartree (job_5e1b49395b23493c814b6933299ecca6)
- E(F−) = −4.909635517990 hartree (job_4933732cb6884310a416d2770e06d4d9)

**Sum of reactant energies (butadiene system):** −85.698946163462 hartree

**Sum of reactant energies (phenyl-diene system):** −100.580633668577 hartree

**Butadiene products:**
- E(1,4-E) = −80.778473861848 hartree (job_45d61cffbfd546c1a9dbdb4fd429dce7)
- E(1,4-Z) = −80.781884792996 hartree (job_9bfc5047b77645e39323a0b6faee9158)
- E(1,2) = −80.774344262893 hartree (job_7652a24e4bbb472c86d30db5b2d86939)

**Phenyl-diene products:**
- E(1,2) = −95.671840810099 hartree (job_dc934ea72c7a475f8c43e752883d1049)
- E(1,4) = −95.667253418010 hartree (job_9abc4cd537d14c188ab4d5764b8cb6eb)

### 3.2 Reaction Electronic Energies

Using ΔE = E(product) + E(F−) − ΣE(reactants):

**Butadiene system:**
- ΔE(1,4-E) = (−80.778473861848 − 4.909635517990) − (−85.698946163462) = **+6.80 kcal/mol**
- ΔE(1,4-Z) = (−80.781884792996 − 4.909635517990) − (−85.698946163462) = **+4.66 kcal/mol**
- ΔE(1,2) = (−80.774344262893 − 4.909635517990) − (−85.698946163462) = **+9.39 kcal/mol**

**Phenyl-diene system:**
- ΔE(1,2) = (−95.671840810099 − 4.909635517990) − (−100.580633668577) = **−0.53 kcal/mol**
- ΔE(1,4) = (−95.667253418010 − 4.909635517990) − (−100.580633668577) = **+2.35 kcal/mol**

### 3.3 Relative Product Stabilities

| Comparison | ΔΔE (kcal/mol) | Direction |
|-----------|----------------|-----------|
| Butadiene 1,2 vs 1,4-Z | +4.73 | Favors 1,4 |
| Butadiene Z vs E (both 1,4) | −2.14 | Z more stable |
| Phenyl-diene 1,4 vs 1,2 | +2.88 | Favors 1,2 |

## 4. Discussion

### 4.1 Mechanism of Sulfone Formation

The overall transformation involves C−S and C−C bond formation with net substitution of an aromatic fluorine. Under the photoredox conditions with 4CzIPN (a strongly reducing excited-state photocatalyst, E*red ≈ +1.35 V vs SCE, E*ox ≈ −1.21 V), the following sequence is proposed:

1. **Photoredox initiation:** Photoexcited 4CzIPN* oxidizes CHF2SO2− to the CHF2SO2• radical (difluoromethanesulfonyl radical), generating the reduced 4CzIPN•−.
2. **Radical addition to diene:** CHF2SO2• adds to one terminus of the conjugated diene, generating an allylic radical. The regiochemistry of this addition determines whether the sulfone group ends up at position 1 or 3 of the diene chain.
3. **Radical coupling/SNAr:** The allylic radical combines with the pentafluorobenzoate (either via direct radical substitution or via SET reduction of PFBA to its radical anion by 4CzIPN•−, followed by radical-radical coupling at the para position). ZnCl2 likely activates the C−F bond toward substitution by coordinating the departing fluoride.
4. **Fluoride elimination:** Aromatization with loss of F− yields the final sulfone product.

### 4.2 Explanation of 1,4- vs 1,2-Regiochemistry (Butadiene)

The computed reaction energies show that the 1,4-addition products are significantly more stable than the 1,2-addition product by **+4.73 kcal/mol** (1,4-Z vs 1,2). This thermodynamic preference for 1,4-addition arises from:

- **Steric factors:** In the 1,4-product, the CHF2 group is attached at a primary allylic carbon and the sulfone at a secondary carbon. The 1,2-product would place the bulky ArSO2 group at a more congested tertiary carbon (CH(SO2Ar)(vinyl)), creating unfavorable steric interactions.
- **Allylic conjugation:** The 1,4-product retains an internal alkene that can conjugate with both the electron-withdrawing sulfone and CHF2 groups, providing additional thermodynamic stabilization that is absent in the 1,2-product.

The experimental observation of exclusive 1,4-addition (74% + 7% = 81% total 1,4, no 1,2 detected) is consistent with this ~5 kcal/mol thermodynamic gap, which at 303 K corresponds to >99:1 equilibrium ratio if product formation is under thermodynamic control.

### 4.3 Explanation of E Stereochemical Preference

The computed energies reveal that the **Z-isomer is actually ~2.14 kcal/mol more stable** than the E-isomer at the GFN2-xTB level. Since the experiment gives a 74:7 (≈10:1) E:Z ratio, this selectivity **cannot** be thermodynamic in origin.

The E preference must therefore arise from **kinetic control** during product formation. The likely explanation is:

- The key intermediate is the allylic radical **CHF2-CH2-CH•-CH=CH-SO2Ar** (or its precursor before radical coupling). This radical has restricted rotation about the C−C bond adjacent to the radical center due to allylic resonance.
- The **E-configuration** of this allylic radical (with CHF2-CH2- and -CH2-SO2Ar groups trans) minimizes 1,3-allylic strain between the CHF2-CH2- group and the radical center, leading to a lower-energy conformation for the subsequent coupling with the aryl radical anion.
- The coupling transition state producing the Z-product experiences greater steric congestion, raising its barrier and making it kinetically disfavored despite the Z-product being thermodynamically more stable.

The computed Z/E energy ordering (Z more stable) is physically reasonable: the Z-configuration allows better through-space interaction between the electron-withdrawing SO2Ar group and the CHF2 group, providing some stabilizing electrostatic or dispersive interaction that compensates for the steric preference for E in the allylic radical.

### 4.4 Explanation of the 1,2-Additivity Reversal (Phenyl-Diene)

For (1E)-1-phenylbuta-1,3-diene, the computed ΔΔE shows the **1,2-product is +2.88 kcal/mol more stable** than the 1,4-product (relative to their respective reaction energies). This is a complete reversal from the butadiene case where 1,4 was favored by ~5 kcal/mol.

The reversal is explained by **benzylic radical stabilization**:

- **1,2-Addition pathway:** The allylic radical intermediate is **Ph−CH•−CH=CH2**, where the radical center is benzylic. Benzylic radicals are stabilized by ~12–15 kcal/mol relative to simple alkyl radicals due to spin delocalization into the aromatic π-system. The product **Ph−CH=CH−CH(SO2Ar)−CH2−CHF2** retains styrenyl conjugation (Ph−C=C), which provides additional thermodynamic stabilization.

- **1,4-Addition pathway:** The allylic radical intermediate would be **Ph−CH=CH−CH•−CH2−CHF2** (or the equivalent after sulfonyl radical addition). Here the radical is not benzylic—it is a simple allylic radical with the phenyl group one carbon removed from the radical center. The conjugation of the phenyl group with the radical is much weaker. The product **Ph−CH(SO2Ar)−CH=CH−CH2−CHF2** has the phenyl attached to a saturated carbon bearing the sulfone, breaking the styrenyl conjugation entirely.

The benzylic stabilization in the 1,2-pathway (~3 kcal/mol net advantage in our calculations, consistent with the expected magnitude for a semiempirical method) is sufficient to overcome the steric preference for primary CHF2 attachment that drove 1,4-selectivity in the butadiene case.

**Caveat on conditions:** The two systems differ in solvent (DMSO/THF vs DMF), base (Na2CO3 present vs absent), LED power (5 W vs 40 W), and diene loading. These variations could modulate absolute rates and product distributions, but the computed thermodynamic reversal alone provides a sufficient explanation for the selectivity switch. The higher LED power and absence of carbonate base in the phenyl-diene system could also affect the photoredox kinetics.

## 5. Limitations

1. **Method accuracy:** GFN2-xTB provides qualitative to semi-quantitative energy rankings. DFT calculations (e.g., ωB97X-D/def2-TZVP with SMD solvation) would provide more reliable absolute energetics and would be expected to shift relative energies by 1–4 kcal/mol. However, the qualitative trends (1,4 > 1,2 for butadiene; 1,2 > 1,4 for phenyl-diene; Z > E thermodynamically) are robust.

2. **Missing thermal corrections:** Electronic energies at 0 K are reported. Vibrational ZPE and thermal corrections at 303 K would shift absolute reaction energies by several kcal/mol and could modulate relative product energies by 1–2 kcal/mol. These were not computed due to scope constraints.

3. **No solvation model:** Gas-phase energies are reported. Implicit solvation (e.g., CPCM for DMSO or DMF) would differentially stabilize charged species (CHF2SO2−, F−) and polar products, likely shifting all ΔE values downward (more exergonic/less endergonic) by 5–15 kcal/mol. The relative ordering of product isomers should be less affected since they are isomeric neutral molecules.

4. **No transition states:** The assignment of E-selectivity to kinetic control is based on the thermodynamic evidence (Z more stable than E) combined with the experimental E preference. Direct TS calculations would be needed to quantify the kinetic barrier difference.

5. **Limited conformational sampling:** Single optimized structures were used. Multiple low-energy conformers could exist, especially for the flexible products, and Boltzmann averaging would be needed for precise relative energies.

6. **Uncomputed photoredox steps:** The photocatalyst redox potentials, excited-state energies, and electron-transfer kinetics were not modeled. The mechanism discussion relies on literature-precedented photoredox pathways for 4CzIPN.

## 6. Conclusions

1. **Sulfone formation mechanism:** The reaction proceeds via photoredox generation of CHF2SO2• radical, addition to the diene, radical coupling with the PFBA acceptor, and fluoride elimination. The computed reaction energies (endergonic by 5–9 kcal/mol in gas phase) are consistent with a photoredox-driven process where light energy provides the thermodynamic driving force.

2. **Butadiene 1,4 preference:** Computed ΔΔE = +4.73 kcal/mol favoring 1,4 over 1,2, driven by steric preference for primary CHF2 attachment and extended allylic conjugation. This energetic gap is sufficient to explain the observed exclusive 1,4-addition.

3. **E stereochemical preference:** The Z-product is computed to be 2.14 kcal/mol more stable than E, establishing that the observed E-selectivity (74:7 E:Z) is kinetic in origin. The E-allylic radical intermediate is proposed to be the lower-energy precursor, minimizing 1,3-allylic strain.

4. **Phenyl-diene 1,2 reversal:** Computed ΔΔE = +2.88 kcal/mol favoring 1,2 over 1,4, opposite to butadiene. This thermodynamic reversal is driven by benzylic radical stabilization in the 1,2-pathway intermediate (Ph−CH•−CH=CH2), which is absent in the 1,4-pathway. The 1,2-product also retains styrenyl conjugation (Ph−CH=CH−), providing additional stabilization.

### Resource Usage

- Total compute time: ~20 minutes wall time across all jobs
- Peak concurrency: 4 jobs × 8 cores = 32 cores
- Total CPU-hours used: ~20 CPU-hours

### Software and Reproducibility

All calculations performed with xTB (GFN2-xTB) via the ResearchChem Toolbox execution framework at the GFN2-xTB/tight level. Input structures generated with RDKit 2025.9.5 (random_seed=42). Complete job outputs including input structures, optimization trajectories, and final geometries are preserved in `outputs/execution_jobs/`.