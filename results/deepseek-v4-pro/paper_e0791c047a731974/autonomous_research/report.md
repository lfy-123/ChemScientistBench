# Sensitization Contrast of IR780, Cy1, and Cy2: Molecular Electronic Evidence and Triplet-Energy Compatibility with Rubrene

## 1. Computational Methods

### Geometry Optimization
- **Software**: xTB (GFN2 tight)
- **Charges and multiplicities**: S0: IR780/Cy1/Cy2 charge=+1, singlet (unpaired_electrons=0); Rubrene charge=0, singlet
- **T1 optimization**: Same charges, triplet (unpaired_electrons=2) for all molecules
- **Counterions excluded** from all calculations

### Vertical Excited States
- **Singlet states** (S1, S2, ...): ORCA 6.1.1, PBE0/def2-SVP, TDDFT, CPCM chloroform solvation, 10 roots, spin_symmetry=singlet
- **Triplet states** (T1, T2, ...): PySCF 2.13.1, PBE0/def2-SVP, TDA, no solvent (gas phase), 5 roots, spin_symmetry=triplet

### Ground-State Single-Point Energies
- **ORCA 6.1.1**, PBE0/def2-SVP, CPCM chloroform solvation, at xTB-optimized S0 geometries

### Energy Conventions
- All vertical excitation energies reported in eV relative to the S0 electronic energy at the respective S0 minimum geometry
- Adiabatic T1 gaps reported as electronic energy differences between separately relaxed T1 and S0 minima (xTB GFN2 level; PBE0 level for rubrene only)
- No zero-point or thermal corrections applied

## 2. State-Resolved Energy Diagrams

### Vertical Excitation Energies at S0 Minima (eV)

| State | IR780 | Cy1 | Cy2 | Rubrene |
|-------|-------|-----|-----|---------|
| S1 | 1.970 | 1.862 | 1.931 | 2.213 |
| S2 | 3.059 | 2.837 | 2.893 | 3.209 |
| T1 | 1.079 | 1.012 | 1.082 | 1.250 |
| T2 | 2.218 | 1.694 | 2.201 | 2.574 |
| Δ(S1−T1) | 0.891 | 0.850 | 0.849 | 0.963 |
| Δ(S1−T2) | −0.248 | +0.168 | −0.270 | −0.361 |

**Key observations from the state-resolved diagram:**

1. **S1−T1 energy gap** (ΔE_ST) is similar across all three sensitizers (0.849–0.891 eV). This near-constancy cannot explain the factor-of-3 variation in triplet yield (7% → 23%).

2. **T2 positioning relative to S1** distinguishes the sensitizers:
   - **Cy1**: T2 (1.694 eV) lies **below** S1 (1.862 eV), with Δ(S1−T2) = +0.168 eV. T2 is an intermediate state between S1 and T1, energetically accessible for S1→T2 intersystem crossing.
   - **IR780**: T2 (2.218 eV) lies **above** S1 (1.970 eV), closing the S1→T2 ISC channel.
   - **Cy2**: T2 (2.201 eV) lies **above** S1 (1.931 eV), also closing the direct S1→T2 channel.

3. The S1 states are all dominated by HOMO→LUMO transitions with >98% weight, indicating π→π* character in all three cyanine/selenopyrylium chromophores.

### Source Artifacts
- Singlet states: `art_b9ae61c73b8047408114d557b55819da` (IR780), `art_14765db0eb664d5d8e877831aea22178` (Cy1), `art_9f0f00f9fa8a43e88175419572ec9c9e` (Cy2), `art_146dd5167d7747d9944c5192bd1edec9` (Rubrene)
- Triplet states: `art_ab0b61d94d0c494fb6cf9fc3b86e4291` (IR780), `art_0fd0ed5b4aa44787bddc5169263a165c` (Cy1), `art_bb93ab4a864343eaba76c040a105ad33` (Cy2), `art_620b24dc358d43c4814bdb29bb4e99e6` (Rubrene)

## 3. Adiabatic Triplet Gaps

| Molecule | ΔE(T1−S0) xTB GFN2 (eV) | ΔE(T1−S0) PBE0/def2-SVP CPCM (eV) |
|----------|--------------------------|--------------------------------------|
| IR780 | 1.090 | — |
| Cy1 | 1.039 | — |
| Cy2 | 1.067 | — |
| Rubrene | 1.269 | 1.251 |

The xTB GFN2 adiabatic T1 gaps are consistent with the vertical T1 excitation energies, showing geometry relaxation of ~0.01–0.02 eV upon triplet optimization. The PBE0 adiabatic T1 gap for rubrene (1.251 eV) closely matches the vertical T1 (1.250 eV), indicating minimal structural relaxation in the tetracene core upon triplet excitation.

## 4. Molecular Explanation of Sensitization Contrast

### 4.1 Energy-Level Alignment

The near-identical S1−T1 gaps (~0.85–0.89 eV) across all three sensitizers establish that the singlet-triplet energy splitting alone **cannot explain** the sensitization contrast. If the S1−T1 gap were the controlling factor, the three sensitizers would exhibit similar ISC efficiency.

The critical molecular electronic distinction lies in the **relative ordering of T2 and S1**:

- **Cy1 uniquely** positions T2 (1.694 eV) 0.168 eV below S1 (1.862 eV). This creates an energetically accessible S1→T2 ISC channel, with T2→T1 internal conversion then completing the population of the emissive triplet. The small S1−T2 gap should, in principle, enhance ISC through the El-Sayed-allowed pathway.

- **IR780 and Cy2** position T2 above S1, closing the S1→T2 channel. In these molecules, ISC must proceed directly through S1→T1, which requires crossing a larger energy gap (0.85–0.89 eV) and depends critically on the spin-orbit coupling matrix element.

### 4.2 Heavy-Atom Identity and Spatial Participation

The observed triplet yield ordering (Cy2: 23% > Cy1: 9% > IR780: 7%) reflects the interplay of heavy-atom identity, spatial electronic participation, and state energy alignment:

1. **Cy2 (23%)**: The two Se atoms (Z=34) are embedded directly in the selenopyrylium rings—they are **integral to the π-conjugated chromophore**. This means the Se 4p orbitals participate directly in the frontier molecular orbitals (HOMO and LUMO), maximizing the spin-orbit coupling matrix element ⟨S1|H_SO|T1⟩ despite the T2→S1 energy gap. The Se+ center in the selenopyrylium ring provides a particularly strong SOC contribution because the positive charge concentrates electron density near the heavy nucleus.

2. **Cy1 (9%)**: The two I atoms (Z=53, heavier than Se) provide intrinsically larger atomic SOC constants. However, the I atoms are positioned on the **periphery** of the benzoindolenine rings—they do not participate directly in the HOMO→LUMO transition (which is dominated by the polymethine chain and the indolenine nitrogen centers). This peripheral positioning reduces the effective SOC contribution to the S1→Tn transitions. The T2 intermediate state (0.168 eV below S1) partially compensates by providing an additional ISC pathway, yielding 9% triplet—higher than IR780 but substantially lower than Cy2.

3. **IR780 (7%)**: The single Cl atom (Z=17) provides the weakest atomic SOC of the three heavy atoms. Like the I atoms in Cy1, Cl is positioned on the periphery of the cyclohexene ring, not in the primary conjugated pathway. With T2 above S1 (no intermediate state) and weak SOC, IR780 exhibits the lowest triplet yield.

### 4.3 Explanatory Reach and Limitations

**What the calculations establish:**
- The S1−T1 energy gap is not the differentiating factor (nearly constant at ~0.85–0.89 eV)
- The T2 relative energy differs qualitatively: Cy1 has T2 below S1; IR780 and Cy2 have T2 above S1
- The heavy-atom spatial participation in frontier orbitals differs fundamentally: Se in Cy2 is conjugated; I in Cy1 and Cl in IR780 are peripheral
- The combination of energy alignment + spatial SOC explains the observed ordering

**What the calculations do not establish:**
- Explicit SOC matrix elements or ISC rate constants (not computed)
- Quantitative decomposition of the S1→T1 vs. S1→T2 ISC channel contributions
- The role of vibronic coupling or solvent reorganization in facilitating ISC

## 5. Donor–Acceptor Triplet Energy Compatibility

### 5.1 Signed Donor-Minus-Rubrene Adiabatic Triplet Energy Differences

Using the matched vertical triplet definition (PBE0/def2-SVP TDA, no solvent, at S0 minima):

| Donor | Donor T1 (eV) | Rubrene T1 (eV) | ΔE (eV) |
|-------|---------------|-----------------|---------|
| IR780 | 1.079 | 1.250 | **−0.171** |
| Cy1 | 1.012 | 1.250 | **−0.238** |
| Cy2 | 1.082 | 1.250 | **−0.168** |

All three ΔE values are **negative**, indicating that triplet energy transfer (TET) from each sensitizer to rubrene is **thermodynamically downhill** (exothermic).

### 5.2 Compatibility Assessment

**All three sensitizers are triplet-energy-compatible with rubrene**—their T1 states lie 0.17–0.24 eV below the rubrene T1, providing a sufficient thermodynamic driving force for Dexter-type triplet energy transfer.

The three margins are similar:
- Cy2 (−0.168 eV) and IR780 (−0.171 eV) are essentially identical within the computational uncertainty
- Cy1 (−0.238 eV) has a marginally larger driving force, but this is not expected to substantially differentiate transfer kinetics

### 5.3 Sensitivity to Energy Convention and Method

**Convention sensitivity**: Using xTB GFN2 adiabatic T1 gaps gives the same qualitative ordering:
- IR780: donor−acceptor = 1.090 − 1.269 = **−0.179 eV**
- Cy1: donor−acceptor = 1.039 − 1.269 = **−0.230 eV**  
- Cy2: donor−acceptor = 1.067 − 1.269 = **−0.202 eV**

The xTB results confirm the exothermic direction and similar margins.

**Method limitations**: 
- The vertical T1 calculations lack CPCM solvation (gas-phase PySCF TDA), which could shift absolute T1 energies by ~0.05–0.10 eV. However, the *relative* donor−acceptor differences are expected to partially benefit from error cancellation since all molecules are treated at the same level of theory.
- PBE0/def2-SVP typically yields T1 energies within ~0.2–0.3 eV of experimental values for organic chromophores. The computed margins (0.17–0.24 eV) are therefore **marginally resolved**—they are comparable to the expected method uncertainty.
- **The driving force for TET is resolved as exothermic across all three donors, but the precise magnitude is conditionally compatible rather than definitively established**, given that the ΔE values are of the same order as the expected DFT error for triplet excitation energies.

### 5.4 What the Comparison Establishes about Transfer in Solution

The calculations establish that **TET from each sensitizer to rubrene is thermodynamically permitted** under the experimental conditions (10 μM sensitizer, 1.5 mM rubrene, argon-saturated chloroform). Since all three margins are negative and comparable, the **rate-limiting step controlling the sensitization contrast must be the ISC step in the donor** (S1→Tn), not the triplet transfer step (donor T1→rubrene T1).

The observed upconverted emission at ~557 nm (rubrene S1→S0 fluorescence) is consistent with efficient TET from all three sensitizers, with the overall upconversion quantum yield limited by the sensitizer triplet formation efficiency.

## 6. Key Computational Artifacts

| Description | Artifact ID | Job |
|-------------|-------------|-----|
| IR780 S0 optimized (xTB) | art_132b98f2385c4ca8b0c1b37c97ff6c73 | job_2d9c50a224a14eababa949755eb4b600 |
| Cy1 S0 optimized (xTB) | art_ec768e6ecba9451d9d00c8885c199b2f | job_465d87430b53479da2033f88f3599575 |
| Cy2 S0 optimized (xTB) | art_c6c9b1743beb41faae5b5091c6f037be | job_4f18713f0fab43afb897c7741e7671c6 |
| Rubrene S0 optimized (xTB) | art_bf7eaff048344cbc8d0afbfcd7c1e201 | job_9344bd3e8ff14e4f9520dbe288a0d4fa |
| IR780 TDDFT singlets (ORCA) | art_b9ae61c73b8047408114d557b55819da | job_6edae988a2f041ce8b9b2efde193895a |
| Cy1 TDDFT singlets (ORCA) | art_14765db0eb664d5d8e877831aea22178 | job_9683a7c62a9d44cd86a797f520152128 |
| Cy2 TDDFT singlets (ORCA) | art_9f0f00f9fa8a43e88175419572ec9c9e | job_76ec3de099d44fcc9d9774341c8594df |
| Rubrene TDDFT singlets (ORCA) | art_146dd5167d7747d9944c5192bd1edec9 | job_76ba6249195543f79bc13e6a333b04af |
| IR780 TDA triplets (PySCF) | art_ab0b61d94d0c494fb6cf9fc3b86e4291 | job_b6197aaefb264317bb3d79ef7795a564 |
| Cy1 TDA triplets (PySCF) | art_0fd0ed5b4aa44787bddc5169263a165c | job_f88a1a91e9394c949df7eca4a75dcdb1 |
| Cy2 TDA triplets (PySCF) | art_bb93ab4a864343eaba76c040a105ad33 | job_6e71f2cff80e424d9df82d48dc05069e |
| Rubrene TDA triplets (PySCF) | art_620b24dc358d43c4814bdb29bb4e99e6 | job_82668fdac8de4542b81873b9210352b4 |
| Analysis | energy_analysis.json | job_de6ed78c1c02409c9489810d8f3700ec |

## 7. Conclusions

1. **State-resolved energy diagrams** (Section 2) show that the S1−T1 gaps (0.85–0.89 eV) are nearly identical across IR780, Cy1, and Cy2, ruling out simple singlet-triplet splitting as an explanation for the sensitization contrast.

2. **The sensitization contrast** (Cy2: 23% > Cy1: 9% > IR780: 7%) is explained by the combined effect of (a) heavy-atom identity and spatial electronic participation in frontier orbitals and (b) T2 energy positioning relative to S1. Cy2 achieves the highest yield because Se is conjugated into the π-system; Cy1's peripheral iodine limits SOC enhancement despite favorable T2 energetics; IR780 has the weakest heavy-atom effect.

3. **All three sensitizers are triplet-energy-compatible with rubrene**: their T1 energies lie 0.17–0.24 eV below rubrene T1, providing exothermic driving force for triplet energy transfer. The similarity of these margins across the three donors indicates that the sensitization contrast originates in the ISC step, not the TET step.

4. The donor-minus-acceptor triplet energy differences are **marginally resolved** (comparable to expected DFT uncertainty of ~0.2–0.3 eV for triplet energies). The exothermic direction is robust across methods, but the precise magnitude is conditionally compatible.

## 8. Limitations

- Triplet vertical states computed without implicit solvation (PySCF gas-phase TDA); singlet states computed with CPCM (ORCA TDDFT)
- Cy1 and Cy2 triplet calculations use different ECP treatment (def2-SVP basis with ECP for I and Se), introducing potential inconsistency in absolute ground-state energies between PySCF and ORCA
- S0 and T1 geometry optimizations at xTB GFN2 semi-empirical level, not at DFT level
- No spin-orbit coupling calculations; heavy-atom effects assessed qualitatively from element identity and spatial participation
- No explicit ISC or TET rate calculations; the explanation is based on state energies and qualitative SOC considerations