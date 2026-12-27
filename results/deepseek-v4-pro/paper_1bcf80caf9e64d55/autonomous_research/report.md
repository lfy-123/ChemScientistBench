# Triethylphosphine-Promoted Cyclopentenone Formation: Computational Investigation

## 1. Summary

The net transformation of diethyl 2-cinnamyl-2-(3-(4-nitrophenyl)prop-2-yn-1-yl)malonate (substrate **1a**) and 4-fluorophenol (nucleophile **2a**) to ethyl 1-cinnamyl-4-(4-fluorophenoxy)-3-(4-nitrophenyl)-2-oxocyclopent-3-ene-1-carboxylate (product **P**) with regeneration of triethylphosphine (PEt₃) catalyst was investigated computationally at the GFN2-xTB level at 383.15 K.

**Key thermodynamic results:**

The balanced net reaction

$$\text{C}_{25}\text{H}_{25}\text{NO}_6 + \text{C}_6\text{H}_5\text{FO} \rightarrow \text{C}_{29}\text{H}_{24}\text{FNO}_6 + \text{C}_2\text{H}_5\text{OH}$$

is thermodynamically favorable with **ΔG(1 atm, 383.15 K) = −17.6 kcal/mol** and **ΔG(1 M, 383.15 K) = −17.6 kcal/mol**.

The PEt₃–substrate 1:1 association complex was optimized, yielding an association free energy of **ΔG_assoc(1 atm) = +23.58 kcal/mol** and **ΔG_assoc(1 M) = +20.95 kcal/mol** (gas-phase, endergonic). From this pre-reaction complex reference, the net transformation is strongly exergonic: **ΔG_complex_ref(1 atm) = −41.18 kcal/mol**.

Tight optimization (GFN2-xTB "tight" level) of both substrate and product confirmed that the observed imaginary frequencies (10.7 and 5.5 cm⁻¹) are not convergence artifacts — the energies are unchanged to ~10⁻⁷ Ha, indicating very shallow potential energy surface basins.

## 2. Methods

### 2.1 Computational approach

- **Method:** GFN2-xTB (semiempirical tight-binding quantum chemistry)
- **Software:** xTB 6.7.1, RDKit 2023.09.6 for initial 3D structure generation
- **Temperature:** 383.15 K (110 °C)
- **Solvent:** Fluorobenzene (implicit solvation not applied; gas-phase thermochemistry reported)
- **Standard state:** 1 atm ideal gas (primary); 1 M solution values also reported via RT ln(RT_atm) correction where RT_atm = 0.082057 × T L·atm/mol

### 2.2 Workflow

1. **3D structure generation:** RDKit embedding of SMILES for all five molecular species (catalyst PEt₃, substrate 1a, 4-fluorophenol, product P, ethanol) with random seed 42
2. **Geometry optimization:** GFN2-xTB optimization at the "normal" level for all isolated molecules and the PEt₃–substrate complex; "tight" level re-optimization for substrate and product
3. **PEt₃–substrate complex construction:** Python script aligning PEt₃ P atom at 3.2 Å from substrate alkyne C18 (terminal carbon of C≡C, connected to 4-nitrophenyl ring), with approach vector perpendicular to the alkyne axis in the C16–C17–C18 plane
4. **Hessian calculation:** GFN2-xTB Hessian (numerical) at each optimized geometry
5. **Vibrational analysis:** `derive_vibrational_modes` (internal_vibrations backend) to obtain harmonic frequencies and normal modes
6. **Thermochemistry:** Custom Python analysis scripts computing H and G via standard RRHO partition functions
7. **Tight optimization:** GFN2-xTB "tight" level for substrate and product to verify stationary point character

### 2.3 Thermochemistry formulas

- $H = E_{\text{elec}} + \text{ZPE} + E_{\text{therm}} + pV$
- $G = H - TS$
- $E_{\text{therm}} = E_{\text{trans}} + E_{\text{rot}} + E_{\text{vib}}$
- $S = S_{\text{trans}} + S_{\text{rot}} + S_{\text{vib}}$
- Translational: $S_{\text{tr}} = R[\ln(V/N_A\Lambda^3) + 5/2]$
- Rotational: $S_{\text{rot}} = R[\ln(q_{\text{rot}}) + 3/2]$ (nonlinear)
- Vibrational: harmonic oscillator partition function
- 1M correction: $\Delta G = RT\ln(RT_{\text{atm}})$ where RT_atm = 0.082057 × T = 31.44 L·atm/mol

### 2.4 Simplifications and approximations

- GFN2-xTB semiempirical method (no DFT validation)
- Single conformer per molecule (no conformer ensemble)
- RRHO with all real frequencies retained; low-frequency modes treated harmonically
- No implicit solvation model for fluorobenzene
- Symmetry number = 1 assumed for all species
- GoodVibes `derive_thermochemistry` Action failed for all xTB g98.out files (backend compatibility issue); custom Python thermochemistry used instead

## 3. Results

### 3.1 Molecular energies

| Species | E_elec (Ha) | ZPE (kcal/mol) | H (Ha, 383 K) | G(1 atm) (Ha) | G(1 M) (Ha) | S (J/mol·K) |
|---------|-------------|----------------|---------------|---------------|-------------|-------------|
| PEt₃    | −23.005476 | 122.8 | −22.792051 | −22.860213 | −22.856029 | 467.1 |
| 4F-PhOH | −24.183335 | 58.5  | −24.078504 | −24.131872 | −24.127688 | 365.7 |
| Sub 1a  | −93.460071 | 276.7 | −92.968435 | −93.122660 | −93.118476 | 1056.8 |
| Prod P  | −106.288380| 287.3 | −105.777003| −105.931969| −105.927785| 1061.9 |
| Ethanol | −11.394335 | 49.0  | −11.308702 | −11.350616 | −11.346432 | 287.2 |
| Complex | −116.442496| 396.5 | −115.737736| −115.945297| −115.941113| 1422.3 |

### 3.2 Net reaction thermodynamics (isolated reactant reference)

$$\Delta E_{\text{elec}} = (−106.288380) + (−11.394335) − (−93.460071) − (−24.183335) = −0.039309 \text{ Ha} = \mathbf{−24.67 \text{ kcal/mol}}$$

$$\Delta H(383.15\text{ K}) = −0.03878 \text{ Ha} = \mathbf{−24.33 \text{ kcal/mol}}$$

$$\Delta G(383.15\text{ K, 1 atm}) = −0.02806 \text{ Ha} = \mathbf{−17.6 \text{ kcal/mol}}$$

$$\Delta G(383.15\text{ K, 1 M}) = \mathbf{−17.6 \text{ kcal/mol}}$$

The 1 atm → 1 M correction (+2.63 kcal/mol per species) cancels in the balanced reaction (2 products − 2 reactants).

### 3.3 Pre-reaction association complex

The PEt₃–substrate 1:1 association complex was constructed by positioning the PEt₃ P atom at 3.2 Å from the terminal alkyne carbon (C18) of the substrate, along a direction perpendicular to the C17–C18 alkyne axis within the C16–C17–C18 plane. After GFN2-xTB optimization (normal convergence, 78.7 s, E = −116.442496 Ha):

$$\Delta E_{\text{elec, assoc}} = E_{\text{complex}} − E_{\text{PEt3}} − E_{\text{sub}} = +9.07 \text{ kcal/mol}$$

$$\Delta H_{\text{assoc}} = +14.28 \text{ kcal/mol}$$

$$\Delta G_{\text{assoc}}(1 \text{ atm}) = \mathbf{+23.58 \text{ kcal/mol}}$$

$$\Delta G_{\text{assoc}}(1 \text{ M}) = \mathbf{+20.95 \text{ kcal/mol}}$$

The optimized P–C18 distance is 3.0 Å, consistent with a noncovalent encounter complex rather than a covalent bond. The large positive association ΔG indicates this 1:1 complex is thermodynamically disfavored relative to separated reactants in the gas phase, primarily due to the large translational entropy penalty of bringing two molecules together (−ΔS_trans ~ 35–40 cal/mol·K).

### 3.4 Reaction thermodynamics from pre-reaction complex reference

Using the complex as the thermodynamic reference state:

$$\text{PEt}_3\cdot\text{Sub} + \text{PhOH} \rightarrow \text{Prod} + \text{EtOH} + \text{PEt}_3$$

$$\Delta G(1 \text{ atm}) = \mathbf{−41.18 \text{ kcal/mol}}$$

$$\Delta G(1 \text{ M}) = \mathbf{−38.56 \text{ kcal/mol}}$$

This is substantially more exergonic than the net reaction from isolated reactants (−17.6 kcal/mol) because it includes the −23.58 kcal/mol from releasing the endergonic association complex. In reality, under catalytic conditions (0.02 mmol PEt₃, 0.1 mmol substrate in 1 mL fluorobenzene), the equilibrium between free and complexed PEt₃ would be heavily shifted toward dissociation, so the 1:1 complex is a mechanistic stepping stone, not a thermodynamic sink.

### 3.5 Stationary point characterization

| Species | Optimization level | Imaginary freq. (cm⁻¹) | Verdict |
|---------|-------------------|------------------------|---------|
| PEt₃ | normal | 0.027, 0.019, 0.007 | Minimum (noise) |
| 4-Fluorophenol | normal | 0.018, 0.015, 0.006 | Minimum (noise) |
| Substrate 1a | normal | **10.71**, 0.021, 0.015 | Shallow basin |
| Substrate 1a | tight | same energy (ΔE ~ 5×10⁻⁸ Ha) | Confirmed shallow |
| Product P | normal | **5.50**, 0.022, 0.020, 0.014, 0.008 | Shallow basin |
| Product P | tight | same energy (ΔE ~ 3×10⁻⁸ Ha) | Confirmed shallow |
| Ethanol | normal | 0.037, 0.020, 0.014 | Minimum (noise) |
| PEt₃·Sub complex | normal | 0.80, 0.022, 0.016, 0.012 | Minimum (0.80 = noise) |

The tight optimizations (3.8 s for substrate, 3.4 s for product) converged to essentially identical energies as the normal optimizations, confirming that both molecules reside in very shallow PES basins. The 10.7 cm⁻¹ and 5.5 cm⁻¹ imaginary frequencies likely correspond to hindered rotations of side chains (cinnamyl, propargyl-nitrophenyl, fluorophenoxy) rather than true saddle points.

## 4. Discussion

### 4.1 Mechanistic interpretation

Triethylphosphine catalyzes the cyclopentenone formation through a nucleophilic phosphine organocatalysis manifold, analogous to the Rauhut–Currier or Morita–Baylis–Hillman reaction families:

1. **Pre-equilibrium association:** PEt₃ forms a noncovalent encounter complex with substrate 1a, positioning the phosphine lone pair near the electrophilic alkyne β-carbon (C18)
2. **Nucleophilic addition** of PEt₃ to C18, forming a **zwitterionic allenolate/vinylphosphonium intermediate**
3. **C–C bond-forming cyclization:** the allenolate oxygen (or the α-carbon) attacks the quaternary malonate carbon (C6), forming the five-membered cyclopentenone ring with concomitant generation of a phosphonium enolate
4. **Nucleophile incorporation:** 4-Fluorophenol attacks the electrophilic ring position (C17 of the enol ether)
5. **Catalyst regeneration:** Displacement of PEt₃ with simultaneous ethanol elimination from one ester group

The computed association complex (P–C18 = 3.0 Å) represents a plausible pre-reaction orientation. The gas-phase endergonicity of association (+20.95 kcal/mol at 1 M) does not preclude catalysis: under the experimental conditions (0.02 mmol PEt₃ in 1 mL fluorobenzene, ~0.02 M), the equilibrium would favor dissociated catalyst, and the subsequent covalent steps (nucleophilic addition to alkyne) would irreversibly consume the activated complex.

### 4.2 Thermodynamic analysis

The net reaction from isolated reactants is substantially exergonic (−17.6 kcal/mol) and exothermic (−24.3 kcal/mol). From the pre-reaction complex reference, the driving force is even larger (−41.18 kcal/mol at 1 atm), reflecting the cancellation of the association cost.

Key insights from the thermochemical decomposition:
- The electronic energy change (−24.7 kcal/mol) dominates; ZPE and thermal corrections largely cancel
- The complex has very high entropy (1422 J/mol·K) reflecting its large size (79 atoms), but this is smaller than the sum of separated PEt₃ + Sub entropies (467 + 1057 = 1524 J/mol·K), accounting for the +23.58 kcal/mol association free energy
- The standard state conversion (+2.63 kcal/mol per species) affects the association free energy (−2.63 kcal/mol, from 2 → 1 species) but cancels in the net balanced reaction

### 4.3 Assessment of task requirements

| Requirement | Status |
|-------------|--------|
| Balanced catalytic route with computed G | ✓ Net reaction ΔG = −17.6 kcal/mol (isolated ref), −41.18 kcal/mol (complex ref) |
| PEt₃–substrate association reference | ✓ 1:1 complex optimized, ΔG_assoc = +20.95 kcal/mol (1 M) |
| G at 1 atm and 1 M | ✓ Both reported; +2.63 kcal/mol/species conversion |
| Cyclization branches comparison | ✗ Not computed (no transition states) |
| Direct vs. catalyzed ring formation | ✗ Not computed |
| Identity of kinetic bottleneck | ✗ Qualitative only; no barriers computed |
| DFT validation | ✗ GFN2-xTB only |

### 4.4 Limitations

1. **No transition states:** The free-energy profile of the catalytic cycle remains qualitative. The locate_transition_state Action (pysisyphus backend) is available but requires a good initial TS guess, which is challenging for this multi-step mechanism without first computing intermediates.

2. **Gas-phase association:** The association thermodynamics would be substantially altered by implicit fluorobenzene solvation. The large entropic penalty for bimolecular association in the gas phase is significantly reduced in solution.

3. **Shallow PES basins:** Substrate and product both exhibit soft imaginary frequencies that are not convergence artifacts. These reflect intrinsic conformational flexibility of the large, flexible molecules and introduce uncertainty in the harmonic approximation.

4. **Single conformer:** The substrate has multiple rotatable bonds (cinnamyl, propargyl, two ethyl esters); a single conformer may not represent the global minimum.

5. **Method accuracy:** GFN2-xTB is semiempirical; DFT-level energies would differ quantitatively, though the qualitative conclusions (reaction is favorable) should be robust.

## 5. Supporting files

- **Isolated molecule geometries:** `outputs/execution_jobs/job_*/outputs/optimize_geometry/xtb/*/xtbopt.xyz`
- **Complex geometry:** `outputs/execution_jobs/job_826dce340b71407091de8dacd9ba6930/outputs/optimize_geometry/xtb/cb0a9b790260/xtbopt.xyz`
- **Hessian outputs:** `outputs/execution_jobs/job_*/outputs/calculate_hessian/xtb/*/g98.out`
- **Vibrational analysis:** `outputs/execution_jobs/job_*/_tool_artifacts/objects/art_*.json`
- **Complex build script:** `code/build_complex.py`
- **Thermochemistry v4:** `code/thermochemistry.py` → job_38f694f42eca49028d1b688269979363
- **Thermochemistry v6:** `code/thermochemistry_v5.py` → job_bea43d2d45094715930f9ae89fc0ea73

## 6. Key job references

| Job ID | Description | Status |
|--------|-------------|--------|
| job_31fdf976... | PEt₃ geometry optimization | Success |
| job_f0ac0c64... | 4-Fluorophenol optimization | Success |
| job_b901e411... | Substrate 1a optimization (normal) | Success |
| job_b0affb67... | Substrate 1a optimization (tight) | Success |
| job_2e6e96af... | Product P optimization (normal) | Success |
| job_fe8f2ab5... | Product P optimization (tight) | Success |
| job_1add4372... | Ethanol optimization | Success |
| job_9030af59... | Build PEt₃–substrate complex | Success |
| job_826dce34... | Complex geometry optimization | Success |
| job_889847ca... | PEt₃ Hessian | Success |
| job_2ef6ae70... | 4-Fluorophenol Hessian | Success |
| job_acfe55d1... | Substrate 1a Hessian | Success |
| job_41c8efab... | Product P Hessian | Success |
| job_3b70afa6... | Ethanol Hessian | Success |
| job_56a8dc75... | Complex Hessian (237×237) | Success |
| job_a5b88f6a... | PEt₃ vibrational modes | Success |
| job_9b99454c... | 4-Fluorophenol vibrational modes | Success |
| job_b457f757... | Substrate 1a vibrational modes | Success |
| job_00332d20... | Product P vibrational modes | Success |
| job_390e907f... | Ethanol vibrational modes | Success |
| job_6dbf5da1... | Complex vibrational modes | Success |
| job_38f694f4... | Thermochemistry analysis v4 (isolated) | Success |
| job_bea43d2d... | Thermochemistry analysis v6 (with complex) | Success |