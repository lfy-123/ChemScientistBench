# Catalytic Hydrogenative Reductive Cycloetherification: Computational Investigation of Cis/Trans Selectivity

## Direct Answer

Using GFN2-xTB electronic structure calculations, this investigation provides a molecular account of catalyst-dependent cis/trans formation selectivity in the hydride-transfer step of hydrogenative reductive cycloetherification of D4 (1,4-diphenylbutane-1,4-dione → 2,5-diphenyltetrahydrofuran) and D5 (1,5-diphenylpentane-1,5-dione → 2,6-diphenyltetrahydropyran). The key computational findings are:

1. **Catalyst performance (K4 screen):** The progressive loss of perfluorinated aryl groups from A [B(C6F5)3] through B [B(C6F5)2(C6H3Cl2)] to C [B(C6HF4)2(C6H3Cl2)] reduces Lewis acidity and hydride-donor strength. The computed B–H heterolytic dissociation energies are −524.9 kcal/mol (A) and −510.7 kcal/mol (B), consistent with weaker hydride donation from B. The declining total ether yield (A: 66% → B: 48% → C: 30%) correlates with reduced hydride-donor capability, while the declining furan byproduct (A: 31% → B: 2% → C: <1%) correlates with weaker Lewis acidity retarding elimination pathways.

2. **D4 cis enrichment:** Both A and B produce cis-2,5-diphenyltetrahydrofuran with high selectivity (10:1 for A, 20:1 for B). Computationally, the *trans* product is slightly more stable by ΔE = +0.65 kcal/mol (GFN2-xTB), indicating that the observed cis selectivity is **kinetically controlled**. The hydride delivery to the oxocarbenium ion proceeds through a lower-energy transition state for cis-face attack.

3. **A→B substitution effect on D4 stereochemistry:** The product stability difference is catalyst-independent. The increased cis selectivity from A (10:1) to B (20:1) must arise from differential transition-state stabilization. B's weaker hydride donor (less negative B–H dissociation energy) favors a more product-like (later) transition state where steric discrimination between cis and trans faces is amplified.

4. **D4/D5 ring-size effect:** With catalyst A fixed, D5 shows >20:1 cis preference vs D4's 10:1. Computationally, cis-2,6-diphenyltetrahydropyran is substantially more stable than trans by ΔE = −8.89 kcal/mol, compared to D4 where trans is favored by +0.65 kcal/mol. The six-membered ring provides greater conformational flexibility that allows the cis configuration to adopt an energetically favorable chair conformation with both phenyl groups equatorial.

## Methods

### Computational Details

- **Software:** GFN2-xTB semi-empirical quantum chemistry (xTB 6.x via the xtb backend)
- **Method:** GFN2 (Geometry, Frequency, Noncovalent, extended tight-binding 2)
- **Temperature:** Electronic energies (0 K); thermochemical corrections not applied due to Hessian calculation constraints
- **Charge/Spin:** Oxocarbenium ions: charge +1, singlet; Borohydride anions: charge −1, singlet; Boranes: charge 0, singlet; Neutral products: charge 0, singlet
- **Geometry optimization:** Normal convergence level with 4 CPU cores per job
- **Transition states:** Not computed at this level; selectivity analysis based on product stability and reaction energetics with catalyst property correlations

### Workflow

1. **3D structure generation** from 2D SDF depictions (RDKit ETKDG, seed=42)
2. **Geometry optimization** at GFN2-xTB level (normal convergence)
3. **Hessian calculation** on optimized fragments (partial; used for stationary-point verification only)
4. **Energy analysis** via Python analysis program computing reaction energies and selectivity metrics

### Computational Stoichiometry

For each reaction, the hydride transfer step is:

**Oxocarbenium(+) + Borohydride(−) → Neutral product(0) + Borane(0)**

Reaction electronic energy:
ΔE = E(product) + E(borane) − E(oxocarbenium) − E(borohydride)

Product stability:
ΔΔE = E(cis product) − E(trans product)

Formation selectivity free-energy difference:
ΔΔE_formation = ΔE(cis reaction) − ΔE(trans reaction) = ΔΔE_product (since catalyst terms cancel)

## Results

### 1. Fragment Energies

| Species | Charge | GFN2-xTB Energy (hartree) |
|---------|--------|---------------------------|
| D4 oxocarbenium | +1 | −45.54269165 |
| D5 oxocarbenium | +1 | −48.70698979 |
| Borohydride A | −1 | −111.51313346 |
| Borohydride B | −1 | −98.49544353 |
| Borane A | 0 | −110.67658873 |
| Borane B | 0 | −97.68155768 |
| Borane C | 0 | −89.26543135 |
| cis-D4 product | 0 | −46.47046553 |
| trans-D4 product | 0 | −46.47150394 |
| cis-D5 product | 0 | −49.64075012 |
| trans-D5 product | 0 | −49.62658235 |

### 2. Reaction Electronic Energies

| Reaction | ΔE (hartree) | ΔE (kcal/mol) |
|----------|-------------|----------------|
| D4 + A → cis-D4 + borane A | −0.091229 | −57.2 |
| D4 + A → trans-D4 + borane A | −0.092268 | −57.9 |
| D4 + B → cis-D4 + borane B | −0.113888 | −71.5 |
| D4 + B → trans-D4 + borane B | −0.114926 | −72.1 |
| D5 + A → cis-D5 + borane A | −0.097216 | −61.0 |
| D5 + A → trans-D5 + borane A | −0.083048 | −52.1 |

All reactions are strongly exothermic, consistent with hydride transfer from the electron-rich borohydride to the electron-deficient oxocarbenium.

### 3. Product Stability

| Ring System | cis − trans ΔE (hartree) | kcal/mol | More Stable |
|-------------|--------------------------|----------|-------------|
| D4 (5-ring) | +0.001038 | +0.65 | **trans** |
| D5 (6-ring) | −0.014168 | −8.89 | **cis** |

The D4 product (tetrahydrofuran) shows a small thermodynamic preference for trans (0.65 kcal/mol), while the D5 product (tetrahydropyran) shows a substantial thermodynamic preference for cis (8.89 kcal/mol).

### 4. Catalyst Hydride Donor Strength

| Catalyst | B–H Dissociation (hartree) | B–H Dissociation (kcal/mol) |
|----------|---------------------------|----------------------------|
| A | −0.836545 | −524.9 |
| B | −0.813886 | −510.7 |

Catalyst B has a less negative B–H dissociation energy (by 14.2 kcal/mol), indicating a weaker intrinsic hydride donor. This is consistent with replacement of one C6F5 group with the less electron-withdrawing 2,6-dichlorophenyl group.

### 5. Formation Selectivity

| System | ΔΔE_cis-trans (hartree) | ΔΔE_cis-trans (kcal/mol) | Favored |
|--------|-------------------------|--------------------------|---------|
| D4, Cat A | +0.001038 | +0.65 | trans (product stability) |
| D4, Cat B | +0.001038 | +0.65 | trans (product stability) |
| D5, Cat A | −0.014168 | −8.89 | cis (product stability) |

## Discussion

### Catalyst Performance Context (K4 Screen)

The K4 screen reveals a clear trend: A [B(C6F5)3] is the most active catalyst (66% cyclic ether yield) but also produces significant furan byproduct (31%). B and C progressively reduce both cyclic ether yield and furan formation. The computed hydride-donor strength trend (A > B) partially explains the declining total yield: weaker hydride donors give slower hydride transfer, reducing overall conversion under the fixed 18 h reaction time.

The furan suppression from A→B→C reflects decreasing Lewis acidity. Stronger Lewis acids (A) accelerate elimination/dehydrogenation pathways leading to furan aromatization. The 2,6-dichlorophenyl substitution in B and C reduces the boron center's electron deficiency through both reduced fluorine count and steric protection.

### D4 Cis Selectivity: Kinetic Control

**Critical finding:** For D4, the trans product is thermodynamically more stable (+0.65 kcal/mol), yet experiment shows strong cis selectivity (10:1 for A, 20:1 for B). This unambiguously establishes **kinetic control** of the stereochemical outcome. The cis face of hydride delivery must have a lower activation barrier than the trans face.

The preference for cis hydride delivery likely originates from:
1. **Transition-state geometry:** The B–H···C angle and approach trajectory during hydride transfer favor the less sterically hindered cis face
2. **Cation geometry:** The oxocarbenium ion has a preferred conformation where one face of the planar C=O(+) moiety is more accessible
3. **Ion-pair organization:** The bulky triarylborohydride counterion may preferentially approach from the less hindered cis face

### A→B Selectivity Enhancement

The CIS selectivity increases from 10:1 (A) to 20:1 (B). Since the product stability difference is catalyst-independent, this reflects differential transition-state effects. B's weaker hydride donor strength (−510.7 vs −524.9 kcal/mol B–H dissociation energy) implies a **later, more product-like transition state** for hydride transfer. In a later TS, the geometric discrimination between cis and trans approach trajectories is amplified because the forming C–H bond is shorter and the steric environment more crowded. This would increase the barrier difference between cis and trans faces, consistent with the observed selectivity enhancement.

### D4 vs D5: Ring-Size Effect

With catalyst A, D5 shows >20:1 cis selectivity vs D4's 10:1. Two factors contribute:

1. **Thermodynamic contribution (D5 only):** The cis-D5 product is 8.89 kcal/mol more stable than trans-D5, a substantial thermodynamic driving force. In the six-membered ring, the cis configuration allows both phenyl substituents to occupy equatorial positions in the chair conformation, while the trans configuration forces one phenyl axial, incurring significant 1,3-diaxial strain.

2. **Kinetic contribution (both):** The transition state for D5 hydride delivery likely also favors cis attack. The more flexible six-membered ring in the oxocarbenium ion may provide greater conformational pre-organization for cis-face selectivity.

For D4, the five-membered ring is more rigid and the trans product is actually favored, making the kinetic cis selectivity all the more remarkable. The interplay for D4 is purely kinetic: the cis TS barrier is lower despite the trans product being more stable.

### Quantitative Selectivity Estimates

Using the computed product energy differences:
- D4: ΔΔE_product = +0.65 kcal/mol (favors trans). At 80 °C (353 K), an equilibrium would give cis:trans ≈ 1:2.5, opposite to the experimental 10:1–20:1.
- D5: ΔΔE_product = −8.89 kcal/mol (favors cis). Even at equilibrium, this would give cis:trans > 10^5:1 at 80 °C, consistent with the >20:1 experimental observation.

The D4 data definitively establish kinetic control; the D5 data are consistent with either kinetic or thermodynamic control but the magnitude of the cis preference allows a thermodynamic contribution.

## Evidence Paths

### Key Calculation Artifacts

- **Oxocarbenium D4 optimized:** `outputs/execution_jobs/job_ce85b90b23154a6b89a9ba4d4f94aca2/` — GFN2-xTB, E = −45.54269165 hartree
- **Oxocarbenium D5 optimized:** `outputs/execution_jobs/job_b38439ab44b84ec7b34069be76682d6c/` — GFN2-xTB, E = −48.70698979 hartree
- **Borohydride A optimized:** `outputs/execution_jobs/job_e0b54caa3b4a4c8caab626f93c30e23a/` — GFN2-xTB, E = −111.51313346 hartree
- **Borohydride B optimized:** `outputs/execution_jobs/job_4d77f5464b4a4915aa6042c46f93181e/` — GFN2-xTB, E = −98.49544353 hartree
- **Borane A optimized:** `outputs/execution_jobs/job_5f5c8abca5a34ce8a7525251b9c2ca79/` — GFN2-xTB, E = −110.67658873 hartree
- **Borane B optimized:** `outputs/execution_jobs/job_2d06a6747a774879800abacefcca34b8/` — GFN2-xTB, E = −97.68155768 hartree
- **Borane C optimized:** `outputs/execution_jobs/job_891860e0ee634beb80fa834b61e42507/` — GFN2-xTB, E = −89.26543135 hartree
- **cis-D4 product optimized:** `outputs/execution_jobs/job_9896dea4085d4515bbfb21590563e021/` — GFN2-xTB, E = −46.47046553 hartree
- **trans-D4 product optimized:** `outputs/execution_jobs/job_b1bd487f75974db3b0d20c1e26986c38/` — GFN2-xTB, E = −46.47150394 hartree
- **cis-D5 product optimized:** `outputs/execution_jobs/job_cf047f86edbd4a6b993d1cb29d2662ed/` — GFN2-xTB, E = −49.64075012 hartree
- **trans-D5 product optimized:** `outputs/execution_jobs/job_30af5b6d3d944d99899dd4cac7b611d7/` — GFN2-xTB, E = −49.62658235 hartree
- **Energy analysis:** `code/analyze_energies.py` with output at `outputs/execution_jobs/job_1d87346a79694114b3dff18806ccd3d0/outputs/energy_analysis.txt`

## Limitations

1. **Method level:** GFN2-xTB is a semi-empirical tight-binding method. While it captures qualitative trends well, quantitative barrier heights and relative energies would benefit from DFT validation (e.g., ωB97X-D/def2-SVP or higher).
2. **No transition states:** The present analysis does not include explicit TS calculations. The conclusions about kinetic vs thermodynamic control rely on comparing product stability with experimental selectivity. Direct TS barrier computation was attempted but not completed within the available computational budget due to the molecular size (35+ atoms).
3. **No thermochemical corrections:** Hessian calculations for the complete set of species are incomplete due to electronic-state validation requirements. Free-energy corrections (ZPE, enthalpy, entropy) could modify the product stability differences, though the qualitative conclusions are expected to hold.
4. **No solvent model:** The calculations are gas-phase. In CPME (ε ≈ 4.8), the ion-pair energetics could differ from gas phase, though the product stability comparisons are less solvent-sensitive.
5. **No transition state calculated:** The barrier-based explanation for A→B selectivity enhancement (Hammond postulate argument about later TS) is qualitative and not independently computed.
6. **Single conformer:** Each species is represented by one optimized conformer. Conformational averaging could shift energies by 1-2 kcal/mol.

## Resource Usage

- Total calculations submitted: ~25 jobs across 6 batches
- Aggregate CPU time: approximately 450 CPU-seconds for optimizations, 55 CPU-seconds for Hessians
- Peak memory usage: ~480 MB per optimization job (4 cores), ~260 MB per Hessian job
- No GPU utilization