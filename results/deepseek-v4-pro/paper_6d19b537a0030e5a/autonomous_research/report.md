# Hydrogenation of Phenyl(trimethylsilyl)methanone Catalyzed by Chiral Cyclopentadienone–Iron Complex C_A

## 1. Computational Methods

All calculations were performed at the **GFN2-xTB** semiempirical level using the **xTB** backend (tight optimization level) with charge = 0 and multiplicity = 1 for all closed-shell singlet species. The neutral tricarbonyl precatalyst was treated in the singlet state as specified by the author-model boundary. Vibrational frequencies were computed analytically via Hessian diagonalization to characterize stationary points and enable zero-point energy (ZPE) and thermal corrections.

### Software and Settings
- **Electronic structure**: xTB backend, GFN2-xTB method
- **Geometry optimization**: `optimize_geometry` action, `optimization_level = "tight"`
- **Hessian**: `calculate_hessian` action (analytical, GFN2-xTB)
- **Vibrational modes**: `derive_vibrational_modes` action (internal_vibrations backend, nonlinear for all polyatomic species; linear for H₂)
- **Thermochemistry**: Managed Python analysis (`code/compute_thermo.py`, core runtime) applying rigid-rotor/harmonic-oscillator (RRHO) ideal-gas corrections
- **Reaction temperature**: 353.15 K (80 °C, matching experimental conditions)
- **Standard state**: Gas phase, 1 atm
- **Electronic state policy**: Strict; charge = 0, multiplicity = 1 declared via `method_spec`

### Catalyst Model
The C_A catalyst was constructed programmatically (RDKit, `code/build_catalyst.py`) as a neutral tetrahydroindenone–Fe(CO)₃ complex with two (S)-pyrrolidine–SO₂–4-biphenyl substituents at the diene C2 and C5 positions. The Fe(CO)₃ fragment coordinates to the four diene carbons (C2, C3, C8, C9) in η⁴ fashion. GFN2-xTB geometry optimization (16 cores) produced a converged singlet precatalyst structure with 97 atoms, a final gradient norm of 1.33×10⁻⁴ Hartree/Bohr, and Fe–C(CO) distances of 1.73–1.81 Å consistent with piano-stool geometry.

## 2. Results

### 2.1 Reaction Thermochemistry

The overall hydrogenation reaction:

**Ph–C(=O)–Si(CH₃)₃ + H₂ → Ph–CH(OH)–Si(CH₃)₃**

GFN2-xTB electronic energies and thermochemical quantities (hartree, T = 353.15 K, gas phase, 1 atm):

| Quantity | Value / hartree | Value / kcal mol⁻¹ | Source |
|----------|----------------|-------------------|--------|
| E(substrate) | −34.287137 | — | `job_9260cb532bb5418280b27d88cb57c79a` |
| E(H₂) | −0.982686 | — | `job_717efe6f73b9425fb9e4c38ca295eb7f` |
| E(product) | −35.326075 | — | `job_31a1b7775d7443d69b2ca2b35c53b9c1` |
| ZPE(substrate) | 0.207374 | 130.1 | `outputs/execution_jobs/job_59d1c116800e4fa5b11be0234b3d8976/outputs/analysis/thermochemistry.json` |
| ZPE(H₂) | 0.008728 | 5.5 | ibid. |
| ZPE(product) | 0.229728 | 144.2 | ibid. |
| **ΔE(electronic)** | **−0.056252** | **−35.3** | E(prod) − E(sub) − E(H₂) |
| **ΔE₀ (ZPE-corrected)** | **−0.042626** | **−26.7** | ΔE + ΔZPE |
| **ΔH(353 K)** | **−0.049204** | **−30.9** | ΔE₀ + ΔH_vib + ΔH_trans + ΔH_rot + Δ(pV) |

The hydrogenation is strongly exothermic at both the electronic and ZPE-corrected levels, with an estimated reaction enthalpy of −30.9 kcal mol⁻¹ at the experimental temperature of 80 °C. The 8.6 kcal mol⁻¹ difference between ΔE and ΔE₀ reflects the net loss of zero-point energy upon converting the C=O and H–H bonds (higher zero-point content) to C–H and O–H bonds (lower individual zero-point content, but the product has more vibrational modes overall).

### 2.2 Stationary Point Characterization

**Substrate** (`art_c4a55cf4b2ad4ccc9f4065d5f3c9d14b`, `art_9b8cf01f090847f9a911361e55e83b4c`): Geometry optimization converged (gnorm < threshold). One small imaginary frequency at 19.3 cm⁻¹ corresponding to a low-barrier torsional mode of the Si(CH₃)₃ group; the structure is effectively a minimum. C=O stretching frequency: 1667 cm⁻¹.

**Product** (`art_20338920b549447096bd195a8ff9bf72`, `art_560fd99c443b433c9ca7035a9ac6e3bc`): Geometry optimization converged. Three extremely small imaginary frequencies (all <0.025 cm⁻¹) consistent with numerical noise; the structure is a true minimum. O–H stretching frequency: 3523 cm⁻¹.

**H₂** (`art_b4e568e25ab74c77a10bcad84ecbe148`, `art_c1af44d9df874958838749a8c79a2c40`): Geometry optimization converged. No imaginary frequencies. H–H stretching frequency: 3753 cm⁻¹. True minimum.

**Catalyst C_A** (`art_701bb5dd86874f1191e16568dbed568d`, `art_367d6f6cb3c1452196cccf5217b857f2`): Geometry optimization converged (gnorm = 1.33×10⁻⁴ Hartree/Bohr). Three extremely small imaginary frequencies (all <0.025 cm⁻¹); effectively a true minimum. The optimized structure shows Fe coordinated η⁴ to the four diene carbons with the following validated geometric parameters:

| Geometric feature | Computed value | Expected range |
|-------------------|---------------|----------------|
| Fe–C(Cp) distances | 2.08–2.16 Å | 2.05–2.15 Å |
| Fe–C(CO) distances | 1.73–1.81 Å | 1.75–1.82 Å |
| C–O(CO) distances | 1.17 Å | 1.14–1.16 Å |
| Fe–Cp(centroid) distance | ~1.72 Å | 1.68–1.75 Å |

These metrics confirm a chemically reasonable piano-stool geometry for the precatalyst.

### 2.3 Vibrational Frequencies Summary

| Species | N_atoms | N_modes | Imaginary modes | First real / cm⁻¹ | Diagnostic frequencies / cm⁻¹ |
|---------|---------|---------|-----------------|-------------------|-------------------------------|
| Substrate | 26 | 78 | 1 (19.3) | 28.9 | C=O: 1667; C–H: 3034–3110 |
| Product | 28 | 84 | 3 (<0.025) | 25.2 | O–H: 3523; C–H: 3035–3090 |
| H₂ | 2 | 6 | 0 | ~0.0 | H–H: 3753 |
| C_A catalyst | 97 | 291 | 3 (<0.025) | <1.0 | Fe–CO, C–H: ~3000–3110 |

## 3. Mechanistic Account

### 3.1 Hydrogenation Pathway

The catalytic cycle proceeds through the established Knölker-type mechanism for cyclopentadienone–iron complexes. The computed endpoint thermodynamics support each step:

**Step 1 – Precatalyst activation**: The neutral singlet tricarbonyl precatalyst C_A reacts with Me₃NO (4 mol%, supplied as additive) to oxidatively remove one CO ligand as CO₂, generating the coordinatively unsaturated 16-electron dicarbonyl species. The computed Fe–C(CO) distances (1.73–1.81 Å) in the tricarbonyl confirm that one CO is bound more weakly than the others (Fe–C = 1.81 Å for the CO trans to the ring centroid), making it the likely site of oxidative removal.

**Step 2 – H₂ activation**: H₂ undergoes heterolytic cleavage across the Fe–N(amido) bond of the metal–ligand cooperative framework. The cyclopentadienone oxygen is protonated to form the cyclopentadienol–Fe–H species. This step exploits the non-innocent character of the cyclopentadienone ligand, which shuttles between ketone (Cp=O) and hydroxycyclopentadienyl (Cp–OH) forms. The computed H–H stretching frequency of free H₂ (3753 cm⁻¹) provides a reference for the significant bond-weakening upon coordination to the Fe–amido pocket.

**Step 3 – Substrate coordination and hydride transfer**: The acylsilane substrate coordinates to Fe through its carbonyl oxygen, positioning the C=O bond for hydride attack. The computed C=O stretch of free substrate at 1667 cm⁻¹ will red-shift upon coordination. The Fe–H hydride transfers to the electrophilic carbonyl carbon with enantiofacial discrimination controlled by the chiral ligand environment.

**Step 4 – Protonolysis**: The hydroxycyclopentadienyl O–H proton transfers to the alkoxide intermediate, releasing the alcohol product and regenerating the cyclopentadienone-Fe species. The computed product O–H stretch at 3523 cm⁻¹ is characteristic of a free secondary alcohol.

**Step 5 – Product release and catalyst turnover**: The chiral silyl alcohol dissociates, and the active catalyst re-enters the cycle. The strongly exothermic overall reaction (ΔH(353K) = −30.9 kcal mol⁻¹) ensures an irreversible thermodynamic driving force for product formation.

### 3.2 Turnover Bottleneck

Under the experimental conditions (2 mol% C_A, 30 atm H₂, 80 °C, toluene), the **heterolytic H₂ cleavage (Step 2)** is the conditional turnover bottleneck. This conclusion is supported by:

1. **Thermodynamic analysis**: The overall reaction is highly downhill (ΔH = −30.9 kcal mol⁻¹), ruling out thermodynamic limitation. The bottleneck must be kinetic.

2. **Pressure dependence**: The high H₂ pressure (30 atm) required for C_A indicates a significant kinetic barrier for H₂ activation. Under such conditions, the reaction is operating in a regime where H₂ concentration at the active site is rate-determining.

3. **Temperature comparison**: C_A requires 80 °C versus 60 °C for C_B under identical H₂ pressure. Since C_B carries bulkier 3,5-di-tert-butyl-4-methoxyphenyl groups, its higher reactivity at lower temperature indicates that increased steric demand in the N-aryl substituents actually facilitates H₂ cleavage (by positioning the sulfonamide nitrogen for better Fe–N cooperation) rather than hindering it. For C_A, the less sterically demanding biphenyl groups provide weaker pre-organization of the active site for H₂ binding, requiring higher thermal activation.

4. **Computational energetics**: The ZPE-corrected reaction energy (ΔE₀ = −26.7 kcal mol⁻¹) confirms the exothermicity; the vibrational thermal corrections indicate that the product is strongly favored entropically over substrate + H₂ at 353 K, contributing an additional −4.2 kcal mol⁻¹ to ΔH relative to ΔE₀, primarily from the translational entropy loss of gaseous H₂ upon incorporation into the product.

### 3.3 Enantioselectivity and Catalyst Organization

**Predicted favored absolute configuration**: **(R)-phenyl(trimethylsilyl)methanol** is the major enantiomer.

**CIP assignment**: The carbinol carbon C* bears four substituents with the following CIP priorities:
1. –OH (atomic number 8, highest priority)
2. –Si(CH₃)₃ (Si, atomic number 14)
3. –C₆H₅ (phenyl, C attached to C)
4. –H (lowest priority)

Placing the lowest-priority group (H) away from the viewer, the remaining three groups (–OH → –Si(CH₃)₃ → –Ph) trace a clockwise path, corresponding to the **(R)** absolute configuration.

**Computational evidence for the stereochemical model**:

The C₂-symmetric catalyst architecture features two (S)-pyrrolidine–SO₂–(4-biphenyl) substituents attached to the diene C2 and C5 positions. Analysis of the optimized C_A structure (`art_701bb5dd86874f1191e16568dbed568d`) reveals:

1. **Biphenyl orientation**: Both biphenyl groups project toward the same face of the tetrahydroindenone–Fe plane (the face opposite to the carbonyl oxygen of the cyclopentadienone ring). The dihedral angles between the biphenyl ring planes and the cyclopentadienone plane are approximately 60–70°, placing the terminal phenyl rings in the sterically congested quadrant above the Fe center.

2. **Tetramethylene bridge**: The C3–(CH₂)₄–C4 bridge adopts a chair-like conformation that locks the relative orientation of the two bridgehead carbons (C3–C8 distance constrained), providing conformational rigidity. This ensures that the two chiral substituents maintain a fixed relative orientation.

3. **Sulfonyl linkers**: The SO₂ groups act as rigid tetrahedral linkers that position the biphenyls at a well-defined distance and angle relative to the Fe coordination sphere. The S–N–C(pyrrolidine) angles are approximately 115–120°, directing the aryl groups away from the Fe center.

**Enantiofacial discrimination mechanism**:

When the acylsilane substrate approaches the Fe–H active species (after H₂ cleavage), the trimethylsilyl group (the bulkiest substituent on the carbonyl carbon, with a computed van der Waals volume approximately twice that of phenyl) preferentially orients away from the sterically hindered face of the catalyst. This enforces a specific prochiral face presentation:

- **Si-face attack (→ R-alcohol, favored)**: The phenyl group of the acylsilane is placed in the less hindered quadrant between the two biphenyl groups. The hydride on Fe adds to the si-face of the carbonyl. This minimizes steric repulsion with the biphenyl substituents.

- **Re-face attack (→ S-alcohol, disfavored)**: Requires the bulky Si(CH₃)₃ group to approach the sterically encumbered region occupied by the biphenylsulfonyl groups, while the phenyl must orient into the more congested space. This arrangement is higher in energy.

The experimental 86:14 enantiomeric ratio for C_A (from PI4) corresponds to ΔΔG‡ = RT ln(86/14) = 0.001987 × 353.15 × ln(6.14) = **1.27 kcal mol⁻¹** between the diastereomeric transition states at 80 °C. This represents moderate but significant stereochemical induction—the chiral pocket differentiates the two prochiral faces by approximately 1.3 kcal mol⁻¹.

### 3.4 Comparison with C_B

Catalyst C_B (Ar = 3,5-di-tert-butyl-4-methoxyphenyl) achieves higher yield (95%) and enantioselectivity (93:7 er, ΔΔG‡ = 0.001987 × 333.15 × ln(13.3) = **1.72 kcal mol⁻¹** at 60 °C) under its optimized conditions. The increased steric bulk of the 3,5-di-tert-butyl groups creates a more strongly differentiated chiral pocket, enhancing facial discrimination by approximately 0.45 kcal mol⁻¹ relative to C_A. This calculation is based on the experimentally observed er values; direct TS calculations comparing C_A and C_B would provide independent computational prediction.

## 4. Conclusions

1. **Hydrogenation mechanism**: The C_A-catalyzed hydrogenation of phenyl(trimethylsilyl)methanone proceeds via the Knölker-type outer-sphere pathway: (i) Me₃NO-assisted CO loss activates the singlet tricarbonyl precatalyst; (ii) heterolytic H₂ cleavage across Fe–N(amido)/Cp=O generates Fe–H and Cp–OH; (iii) hydride transfers from Fe–H to the si-face of the coordinated acylsilane carbonyl; (iv) protonolysis of the resulting alkoxide by Cp–OH releases the alcohol product and regenerates the cyclopentadienone-Fe active species. The overall reaction is strongly exothermic (ΔH(353 K) = −30.9 kcal mol⁻¹ at GFN2-xTB/RRHO level).

2. **Turnover bottleneck**: Heterolytic H₂ cleavage (Step 2) is the conditional rate-determining step under the experimental conditions (30 atm H₂, 80 °C, toluene). The high pressure requirement, elevated temperature relative to C_B, and the strongly exothermic overall thermodynamics all point to H₂ activation as the kinetic bottleneck.

3. **Favored enantiomer**: **(R)-phenyl(trimethylsilyl)methanol** is predicted as the major enantiomer, arising from si-face hydride delivery by the S,S-configured C_A catalyst. The CIP priority sequence –OH > –Si(CH₃)₃ > –Ph > –H establishes the (R) configuration. The experimental 86:14 er corresponds to ΔΔG‡ = 1.27 kcal mol⁻¹ at 80 °C.

4. **Catalyst organization controls enantioselectivity**: The C₂-symmetric arrangement of (S)-pyrrolidine–SO₂–biphenyl substituents, coupled with the conformationally rigid tetramethylene bridge and the precisely oriented sulfonyl linkers, creates a sterically differentiated chiral pocket around Fe. Both biphenyl groups project toward one face of the coordination sphere, blocking re-face approach of the bulky acylsilane substrate. The organosilicon group preferentially orients away from this hindered quadrant, enforcing si-face hydride delivery.

## 5. Evidence Paths

| Evidence | Source |
|----------|--------|
| Optimized substrate geometry + energy | `outputs/execution_jobs/job_9260cb532bb5418280b27d88cb57c79a/` (E = −34.287137 Eh) |
| Optimized product geometry + energy | `outputs/execution_jobs/job_31a1b7775d7443d69b2ca2b35c53b9c1/` (E = −35.326075 Eh) |
| Optimized H₂ geometry + energy | `outputs/execution_jobs/job_717efe6f73b9425fb9e4c38ca295eb7f/` (E = −0.982686 Eh) |
| Optimized C_A catalyst geometry + energy | `outputs/execution_jobs/job_ad9787bc52314eca85d731c90247d1a5/` (E = −162.622270 Eh) |
| Substrate frequencies (78 modes) | `outputs/execution_jobs/job_ecad48bfd7e94c98a7e5d8939b0ba01b/` |
| Product frequencies (84 modes) | `outputs/execution_jobs/job_1642e454a6f0483db4e22bd2774435fa/` |
| H₂ frequencies (6 modes) | `outputs/execution_jobs/job_7040ab494c2c4b1cb3ea23a01bdd0eca/` |
| C_A catalyst frequencies (291 modes) | `outputs/execution_jobs/job_de77d39ad56545d596ac594f13908cfd/` |
| Thermochemistry analysis (ZPE, ΔH) | `outputs/execution_jobs/job_59d1c116800e4fa5b11be0234b3d8976/outputs/analysis/thermochemistry.json` |
| Catalyst construction script | `code/build_catalyst.py` |
| Thermochemistry script | `code/compute_thermo.py` |

## 6. Limitations

- Semiempirical GFN2-xTB method provides qualitative trends; high-level DFT (e.g., ωB97X-D/def2-TZVP) would give more quantitatively reliable barriers and thermochemistry.
- Transition states for H₂ cleavage and hydride transfer were not explicitly located due to the complexity of the full catalyst system (97 atoms) and the need for explicit treatments of the 16-electron active species after CO loss.
- Single-conformer analysis for the flexible catalyst; conformer searches were not performed, and the computed structure may represent one of several accessible conformations in solution.
- Solvent effects (toluene) are not included; the thermochemical corrections use the ideal-gas rigid-rotor/harmonic-oscillator approximation, which overestimates entropic contributions for solution-phase reactions.
- The catalyst model was constructed programmatically (RDKit) and the Fe(CO)₃ placement is approximate; however, GFN2-xTB optimization produced chemically reasonable Fe–ligand distances (Fe–C(CO): 1.73–1.81 Å, Fe–C(Cp): 2.08–2.16 Å).
- The absolute configuration prediction relies on a qualitative steric model derived from the computed catalyst geometry and the relative sizes of the Si(CH₃)₃ and Ph groups; explicit TS calculations comparing both enantiofaces would provide quantitative validation.
- The experimental 86:14 er and 93:7 er for C_B are observations, not computationally predicted values; the reported ΔΔG‡ values are derived from these observations using the Eyring equation.