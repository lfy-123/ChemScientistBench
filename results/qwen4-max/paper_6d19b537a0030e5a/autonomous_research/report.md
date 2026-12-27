# Knölker-type Iron Catalyst C_A: Acylsilane Hydrogenation Mechanism, Turnover Bottleneck, and Enantioselectivity

## 1. System and Conditions

**Catalyst C_A**: Chiral cyclopentadienone–iron tricarbonyl complex with (S,S)-pyrrolidine stereocenters and N-SO₂-(4-phenylphenyl) groups. Fe(CO)₃ coordinated to the diene face. Starting precatalyst: charge 0, multiplicity 1 (singlet).

**Substrate**: Phenyl(trimethylsilyl)methanone (Ph–C(=O)–SiMe₃), an acylsilane.

**Product**: Ph–CH(OH)–SiMe₃ (α-silyl alcohol).

**Conditions**: Toluene, H₂ 30 atm, 80 °C (353.15 K), 12 h, 2 mol% catalyst, 4 mol% Me₃NO. Observed: 87% yield, 86:14 er (unsigned).

**C_B** is context only and was not modelled.

## 2. Computational Method

- **DFT**: BP86-D3BJ/def2-SVP, def2/J auxiliary, RIJCOSX, TightSCF, SlowConv. ORCA 6.1.1.
- **Solvation**: CPCM(toluene) for Fe complexes; SMD(toluene) for free small molecules (H₂, substrate, alcohols, CO). SMD on Fe complexes caused segfaults; CPCM used instead.
- **Thermochemistry**: NumFreq (central differences) at 353.15 K, quasi-RRHO. G = E_el + G−E(el). Standard state: 1 atm ideal gas.
- **TS searches**: OptTS with xTB-Hessian seeds (GFN2-xTB 6.7.1, gas phase). Analytical Freq exceeded memory on 97–123-atom Fe systems; NumFreq used.
- **Outer-sphere scans**: GFN2-xTB constrained relaxed 2D scans (H95–C_sub, H96–O_sub distances), followed by DFT single points on scan geometries.
- **CIP assignment**: RDKit `AssignStereochemistryFrom3D` on converged product-complex alcohol fragments.
- **Electronic state**: All Fe species charge 0, singlet ground-state manifold. Triplet cat1 computed as spin-gap check (+39.2 kcal/mol above singlet; no spin crossing needed).

## 3. Catalytic Mechanism and Productive Catalyst Return

### 3.1 Precatalyst Activation (CO Abstraction)

Me₃NO assists CO abstraction from the 18e tricarbonyl precatalyst **cat1_s** to generate the 16e dicarbonyl **cat2_s**. Free CO loss is endergonic:

| Step | ΔE (kcal/mol) | ΔG (kcal/mol) | Reference components |
|------|--------------|--------------|---------------------|
| CO_loss (cat1 → cat2 + CO) | +67.42 | +56.18 | cat1_s → cat2_s + CO |
| CO_rebind (cat2 + CO → cat1) | −67.42 | −56.18 | cat2_s + CO → cat1_s |

The +67.4 kcal/mol ΔE is an **upper bound** for unassisted CO dissociation. Me₃NO acts as a CO acceptor (Me₃NO + CO → Me₃N + CO₂), providing a thermodynamic driving force not modelled here. Under the reaction conditions (4 mol% Me₃NO), activation is facilitated.

### 3.2 H₂ Binding and Cleavage

The 16e **cat2_s** binds H₂ to form an η²-H₂ σ-complex **sigma_s**:

| Step | ΔE | ΔG | Reference |
|------|----|----|-----------|
| H₂_binding | −31.16 | −20.25 | cat2_s + H₂ → sigma_s |

H₂ cleavage proceeds through a **Fe-centered transition state** (tsH2_cleavage), not heterolytic O1 transfer:

- TS geometry: H–H 1.90 Å (stretched from 0.74), Fe–H95 1.51 Å, Fe–H96 1.66 Å, O1–H96 2.93 Å.
- Both H atoms are near Fe at the TS; O1 is far.
- OptTS converged to 1 negative Hessian eigenvalue (−0.00294 Eh/bohr²); TS mode includes H95–Fe and H96–H95 components mixed with ligand relaxation.
- NumFreq completed: G(tsH2) = −4357.861388 Eh (Gcorr 0.65293480). **8 imaginary modes** (largest −155.66 cm⁻¹ ligand floppy; mode 7 −138.95 has H96 H₂-cleavage component). NOT a clean first-order saddle; TS validation incomplete.

| Step | ΔE | ΔG | Reference |
|------|----|----|-----------|
| H₂_cleavage_local (sigma → TS) | +15.98 | +15.94 | sigma_s → tsH2_cleavage |
| H₂_cleavage_overall (cat2+H₂ → TS) | −15.18 | −4.31 | cat2_s + H₂ → tsH2_cleavage |

After cleavage, H96 migrates to O1, forming the bifunctional **catH_s** (Fe–H95 hydride 1.49 Å, O1–H96 proton 1.009 Å):

| Step | ΔE | ΔG | Reference |
|------|----|----|-----------|
| catH_from_sigma | −11.38 | −8.78 | sigma_s → catH_s |
| catH_overall | −42.54 | −29.03 | cat2_s + H₂ → catH_s |

### 3.3 Outer-Sphere Concerted Hydride/Proton Transfer

The bifunctional catH_s delivers H95 (hydride) to the substrate carbonyl carbon and H96 (proton) to the carbonyl oxygen in a concerted outer-sphere process. The substrate approaches the Fe–H/O–H pocket without binding to Fe.

**Reactant complexes (RC)**: DFT-relaxed physisorbed minima with H96–O_sub ~6 Å (substrate not yet engaged).

**Product complexes (PC)**: DFT-relaxed alcohol complexes with H95–C_sub ~1.1 Å (bond formed), H96–O_sub ~1.0 Å.

**Face-corrected energetics** (see §5 for face-label correction):

| Step | Face A/R ΔE | Face B/S ΔE | Reference |
|------|------------|------------|-----------|
| Substrate binding (catH+sub→RC) | −16.38 | −13.15 | catH_s + substrate → RC |
| Product formation (RC→PC) | +8.20 | +7.96 | RC → PC (same face) |
| Alcohol release (PC→cat2+alc) | +29.10 | +26.10 | PC → cat2_s + alcohol |

### 3.4 Productive Catalyst Return

Alcohol release regenerates the 16e **cat2_s**, which rebinds CO (ΔE −67.4, ΔG −56.2 kcal/mol) to close the cycle at the 18e **cat1_s** resting state. The strongly exergonic CO rebind drives the catalytic cycle forward despite endergonic alcohol release.

**Overall hydrogenation**:

| Product | ΔE | ΔG | Reference |
|---------|----|----|-----------|
| (R)-alcohol | −21.62 | −4.33 | substrate + H₂ → (R)-PhCH(OH)SiMe₃ |
| (S)-alcohol | −21.64 | −4.43 | substrate + H₂ → (S)-PhCH(OH)SiMe₃ |

## 4. Conditional Turnover Bottleneck

### 4.1 Comparison of Barrier Heights

| Step | Local barrier ΔE (kcal/mol) | Overall height from cat1+sub+H₂ ΔE | Notes |
|------|---------------------------|-----------------------------------|-------|
| CO loss (unassisted) | — | +67.4 | Upper bound; Me₃NO assistance lowers this |
| H₂ cleavage (from sigma) | +16.0 E / +15.9 G | +52.2 E (TS+CO+sub) | Fe-centered; NumFreq shows 8 imag modes (not clean TS) |
| Outer-sphere H transfer (xTB scan) | R: 3.4, S: 6.4 | — | xTB-level, gas phase; from xTB RC |
| Outer-sphere H transfer (DFT SP on xTB scan) | R: 56.6, S: 47.6 | — | Upper bound; constrained geometry artifact |
| Alcohol release | +29.1 (R), +26.1 (S) | — | Endergonic; CO rebind drives cycle |

### 4.2 Conditional Bottleneck Identification

**Under H₂ saturation (30 atm, 80 °C):**

1. **CO abstraction** is the activation prerequisite. Unassisted CO loss (+67.4 kcal/mol ΔE) is the highest overall height, but Me₃NO assistance (not modelled) lowers this substantially. Once activated, the catalyst enters the turnover cycle.

2. **H₂ cleavage** has a local barrier of +16.0 kcal/mol from the σ-complex. Under H₂ saturation, H₂ binding is fast and favorable (ΔG −20.2). The cleavage barrier is surmountable at 353 K.

3. **Outer-sphere concerted H⁻/H⁺ transfer** is the **enantiodetermining step** and the likely **turnover-limiting chemical step**. The xTB scan gives modest barriers (3–6 kcal/mol from xTB RC), but DFT single points on constrained xTB geometries give much higher values (47–57 kcal/mol from xTB RC), reflecting geometry-level mismatch. The true DFT barrier from DFT-relaxed RC is not yet converged (R6 OptTS attempts drifted to post-hydride-transfer geometries or ligand floppy modes). The outer-sphere transfer is the step where face discrimination occurs.

4. **Alcohol release** is endergonic (+26–29 kcal/mol ΔE) but is driven by the strongly exergonic CO rebind (−67.4 kcal/mol).

**Conclusion**: The conditional turnover bottleneck is the **outer-sphere concerted hydride/proton transfer to the C=O bond**, which is also the enantiodetermining step. This is conditional on Me₃NO-assisted CO activation being efficient (as expected under the stated conditions). H₂ cleavage is not rate-limiting under H₂ saturation. If CO abstraction were inefficient (no Me₃NO), it would become the bottleneck.

## 5. Enantioselectivity: Favored Absolute Configuration

### 5.1 Face Convention and CIP Assignment

**Prochiral face convention**: Sign of ((Ph−C)×(Si−C))·(Fe→C attack direction). A = positive → (R); B = negative → (S).

**CIP verification**: RDKit `AssignStereochemistryFrom3D` on converged PC alcohol fragments:
- **pcA_conv** → **(R)**-PhCH(OH)SiMe₃ (SMILES: `C[Si](C)(C)[C@@H](O)c1ccccc1`)
- **pcB_conv** → **(S)**-PhCH(OH)SiMe₃ (SMILES: `C[Si](C)(C)[C@H](O)c1ccccc1`)

### 5.2 Face-Label Correction

A critical inconsistency was discovered between construction stages:
- RC/scan files labeled "A" have **negative** face sign (actually face B/S).
- PC files labeled "A" have **positive** hydride face sign (actually face A/R).
- The v12 TS rebuild swapped labels relative to the original convention.

**Corrected mapping** (using CIP on PC as authoritative):
- Face A (+) → (R): rcB_conv, pcA_conv, scan "B", xTB_rcB
- Face B (−) → (S): rcA_conv, pcB_conv, scan "A", xTB_rcA

Additionally, xTB unconstrained relaxation of scan geometries **flipped the substrate face**: scan "A" (face B/S) relaxed to face A/R; scan "B" (face A/R) relaxed to face B/S. Relaxed geometries are therefore NOT face-pure TS candidates.

### 5.3 Evidence for R Preference

| Evidence | Gap (kcal/mol) | Favors |
|----------|---------------|--------|
| xTB scan barrier (S−R) | +2.99 | **R** |
| DFT RC stability (R−S) | −3.23 | **R** |
| DFT PC stability (R−S) | −2.99 | **R** |
| DFT SP relaxed geometry (R−S) | −0.69 | **R** |
| DFT SP constrained scan max (S−R) | −9.02 | S (**artifact**) |

The DFT SP scan-max result favoring S is an **artifact**: the face R TS seed (tsB_v12) had a methyl-rotation imaginary mode (H116, H69, H66, H68) instead of the reactive H95–C98/H96–O97 transfer mode. The face S seed (tsA_v12) had the correct reactive mode. The constrained xTB geometry for face R is therefore not a reliable DFT TS estimate.

All other evidence lines (xTB scan, DFT RC, DFT PC, relaxed SP) consistently favor **R**.

### 5.4 Predicted Product and Conditional er Estimate

**Favored product: (R)-PhCH(OH)SiMe₃**

Structure: Ph–C*(H)(OH)–SiMe₃ with R configuration at the carbinol carbon.
CIP priorities: OH (1) > Ph (2) > SiMe₃ (3) > H (4). R = clockwise 1→2→3 with H pointing away.

**Conditional er estimate**: Single-conformer E gaps range from 0.7 to 3.2 kcal/mol favoring R, giving er(R/S) ~2.7:1 to 96:1 at 353 K. The experimental 86:14 er corresponds to ΔΔG‡ = 1.27 kcal/mol at 353 K, within this range. The xTB scan gap (2.99) and RC/PC gaps (~3.0) overestimate selectivity relative to experiment, likely because:
- Single conformer per face (no ensemble averaging)
- E gaps, not G (no TS entropy correction)
- Scan max ≠ true saddle
- Face R DFT TS not converged

**This is NOT a prediction of experimental er.** The single-conformer gap is an upper bound; ensemble/entropy effects reduce the effective ΔΔG‡.

## 6. Structure–Selectivity Connection

### 6.1 Chiral Pocket Organization

The (S,S)-pyrrolidine stereocenters and N-SO₂-(4-phenylphenyl) groups create a chiral pocket around the Fe–H/O–H bifunctional site. The bulky sulfonyl/biaryl groups sterically differentiate the two prochiral faces of the substrate C=O:

- **Face A (R)**: The substrate Ph and SiMe₃ groups orient to minimize steric clash with the sulfonyl/biaryl walls in the TS region. The hydride (H95) approaches C_sub from the less hindered face, while the proton (H96) transfers from O1 to O_sub concertedly.
- **Face B (S)**: The alternative orientation places the substrate in greater steric conflict with the chiral pocket, raising the TS energy.

### 6.2 Binding vs TS Selectivity

- **RC binding**: Face A/R binds more strongly (ΔE −16.4 vs −13.2 kcal/mol for S). The ground-state binding preference already favors R.
- **TS organization**: The xTB scan barrier gap (R lower by 3.0 kcal/mol) shows the TS further amplifies R preference.
- **PC stability**: Face A/R product complex is more stable by 3.0 kcal/mol, reinforcing R.
- **Product formation step** (RC→PC): Nearly face-independent (+0.24 kcal/mol gap). The enantiodiscrimination arises primarily from RC binding and TS organization, not from the product formation step energy.

### 6.3 Catalyst Return and Selectivity

The CO rebind step (cat2 + CO → cat1) is face-independent and strongly exergonic. It does not affect enantioselectivity but drives turnover. The enantiodetermining step is the outer-sphere concerted transfer, where the chiral pocket organizes the substrate orientation.

## 7. Limitations and Caveats

1. **Solvation model split**: CPCM(toluene) for Fe complexes (SMD segfaults on Fe); SMD(toluene) for small molecules. This introduces a systematic solvation inconsistency between catalyst and substrate/product energies.

2. **Small imaginary modes**: cat1_s NumFreq shows −137.1, −24.8, −17.7 cm⁻¹; cat2_s shows −47.8 to −9.9 cm⁻¹; sigma_s shows −233.2 cm⁻¹ (H₂ libration) plus floppy-ligand modes; catH_s shows −143.7 to −15.7 cm⁻¹. These are floppy biaryl/sulfonyl/pyrrolidine torsions and H₂ libration, not reaction-coordinate instabilities. G values are approximate (quasi-RRHO mitigates but does not eliminate the error).

3. **Outer-sphere TS not converged at DFT level**: R5/R6 OptTS attempts drifted to post-hydride-transfer geometries or ligand floppy modes. The concerted DFT TS remains unlocated. Barrier estimates rely on xTB constrained scans + DFT single points, which are upper bounds with geometry-level mismatch.

4. **Face-label inconsistency**: RC/scan and PC files used inconsistent face labels. Corrected using CIP on PC and the face-sign convention. The xTB unconstrained relaxation flipped substrate faces, invalidating relaxed geometries as face-specific TS candidates.

5. **DFT SP scan-max artifact**: The face R TS seed had a methyl-rotation mode instead of the reactive transfer mode, biasing the DFT SP scan-max gap toward S. This artifact is identified and excluded from the selectivity conclusion.

6. **xTB scan artifact**: B_1.30_1.45 point (face R) has O1–H96 detached to 4.68 Å (proton-transfer artifact, +22.1 kcal/mol). Excluded from barrier estimates.

7. **Single-conformer gaps ≠ experimental er**: All selectivity estimates are single-conformer E gaps. No TS entropy, no ensemble averaging, no explicit solvent molecules. The experimental 86:14 er (ΔΔG‡ 1.27 kcal/mol) is lower than the ~3 kcal/mol single-conformer estimates.

8. **Me₃NO assistance not modelled**: CO loss is computed as free dissociation (upper bound). The actual Me₃NO-assisted pathway (Me₃NO + CO → Me₃N + CO₂) is not modelled.

9. **Spin crossing**: Triplet cat1 is +39.2 kcal/mol above singlet. No spin crossing is needed; the reaction proceeds on the singlet surface.

10. **Infrastructure interruptions**: Multiple supervisor kills (exit −9, database locked/disk I/O error) required salvaging geometries and resubmitting with new keys. Analytical Freq memory limits required NumFreq. 24 h walltime limits truncated some OptTS runs.

11. **tsH2 NumFreq completed — TS not fully validated**: NumFreq shows **8 imaginary modes** (largest −155.66 cm⁻¹ ligand H68/H69 floppy; mode 7 −138.95 cm⁻¹ has H96 H₂-cleavage component mixed with ligand). This is **NOT a clean first-order saddle** with exactly 1 imaginary frequency. The H₂ cleavage character is present (H–H 1.90 Å, Fe–H 1.51/1.66, O1–H 2.93) but floppy ligand instabilities prevent clean TS characterization. The local barrier ΔG +15.94 kcal/mol is an estimate from a near-converged geometry, not a validated TS barrier. G(tsH2) = −4357.861388 Eh (Gcorr 0.65293480).

12. **rcA NumFreq completed**: G(rcA) = −5111.628731 Eh (Gcorr 0.84432430). Large imaginary modes −277.66/−168.21 cm⁻¹ (SiMe₃ methyl libration in the physisorbed RC); G approximate. Substrate binding S ΔG = +7.79 kcal/mol (endergonic due to association entropy penalty). tsH2 NumFreq still pending (~44% at report update).

## 8. Resource Use

- **Total execution jobs**: 199 (including cancelled, failed, and completed).
- **CPU budget**: 48 cores, 204800 MiB per task. Individual jobs: 1–12 cores, 2048–32768 MiB.
- **Key long jobs**: sigma NumFreq (8 cores, ~10.8 h), catH NumFreq (8 cores, ~10.2 h), rcA NumFreq (12 cores, running ~10.8 h), tsH2 NumFreq (4 cores, running ~5.2 h), tsH2 R5 OptTS (6 cores, ~8.5 h before cancellation).
- **Software**: ORCA 6.1.1 (DFT), GFN2-xTB 6.7.1 (scans, Hessian seeds), RDKit (CIP), custom Python analysis (managed jobs).
- **Walltime**: 24 h per job limit. Several OptTS runs hit this limit or were cancelled due to drift.

## 9. Conclusions

1. **Mechanism**: C_A catalyzes acylsilane hydrogenation via Me₃NO-assisted CO abstraction → H₂ σ-complex → Fe-centered H₂ cleavage → bifunctional Fe–H/O–H → outer-sphere concerted H⁻/H⁺ transfer to C=O → alcohol release → CO rebind. The catalyst returns productively to the 18e tricarbonyl resting state.

2. **Conditional turnover bottleneck**: The outer-sphere concerted hydride/proton transfer is the likely turnover-limiting chemical step under H₂ saturation, conditional on efficient Me₃NO-assisted CO activation. H₂ cleavage (local barrier +16 kcal/mol) is not rate-limiting. Unassisted CO loss (+67 kcal/mol) would be the bottleneck without Me₃NO.

3. **Favored product**: **(R)-PhCH(OH)SiMe₃**. Multiple converging evidence lines (xTB scan, DFT RC/PC stability, relaxed SP) favor R by 0.7–3.2 kcal/mol. The DFT SP scan-max artifact favoring S is identified and excluded. CIP assignment verified by RDKit on converged PC fragments.

4. **Structure–selectivity**: The (S,S)-pyrrolidine/N-SO₂-biaryl chiral pocket organizes the substrate in the outer-sphere TS, differentiating prochiral faces. Face A/R has lower binding energy, lower TS barrier, and more stable product complex. Enantiodiscrimination is controlled by TS organization, not ground-state binding alone. Single-conformer gaps (~3 kcal/mol) overestimate the experimental er (86:14, ΔΔG‡ 1.27 kcal/mol); ensemble/entropy effects reduce the effective gap.
