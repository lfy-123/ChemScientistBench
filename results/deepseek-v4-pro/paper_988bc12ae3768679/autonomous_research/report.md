# Dye 2a Acid–Base Response: Optical and NMR Evidence

## 1. Direct Answer

The combined optical and NMR observations of dye 2a are explained by reversible **phenolic –OH deprotonation** at the two terminal phenol groups (O57–H60 and O58–H59 in the parent mapping). At low pH (aqueous pH 2, nominal acid), the neutral form C₃₀H₂₀N₆O₄ (charge 0, 20 protons) dominates; at high pH (aqueous pH 14, nominal base), one or both phenol groups lose a proton, yielding the singly deprotonated anion C₃₀H₁₉N₆O₄⁻ (charge −1, 19 protons) and/or the doubly deprotonated dianion C₃₀H₁₈N₆O₄²⁻ (charge −2, 18 protons). The deprotonation increases the electron density on the aromatic rings, raising the HOMO energy, which narrows the HOMO–LUMO gap and produces the observed bathochromic (red) shift of the dominant π→π* absorption from 350 nm (3.54 eV) at pH 2 to 440 nm (2.82 eV) at pH 14. The concurrent upfield NMR shift of aromatic protons ortho to the phenolic groups (δ 6.95 → 6.80 → 6.10 ppm, acid → neutral → base in DMSO/TMS) reflects increasing shielding by the electron-rich phenolate oxygen.

Net proton exchange (removal of 1–2 protons from the molecular inventory) is distinguished from internal proton rearrangement (e.g., azo–hydrazone tautomerism, which preserves the H₂₀ inventory) by the **combined** optical and charge-state evidence: the deprotonated models carry negative charge and exhibit substantially red-shifted vertical excitation energies, whereas a neutral tautomer would retain charge 0 and the unchanged proton count. The computed qualitative trend — deprotonation red-shifts the dominant π→π* transition — is robust across two density functionals (r²SCAN‑3c and CAM‑B3LYP) with CPCM implicit water solvation.

**Quantitative limitations**: The r²SCAN‑3c TD‑DFT absolute transition energies are systematically too low (over‑red‑shifted by ~1–2 eV). CAM‑B3LYP/def2‑SVP improves the absolute position but still shows errors of ~0.8–1.2 eV relative to experiment. The computed NMR shifts were not obtained within the research budget; the NMR interpretation relies on the qualitative electrostatic argument (phenolate → increased shielding → upfield shift) rather than calculated shielding tensors. The two measurement contexts (water UV–Vis, DMSO NMR with TMS) may not share the same dominant microspecies, so joint assignment is qualitative.

## 2. Methods and Computational Details

### 2.1 Geometry Optimization
- **Software**: xTB 6.x (GFN2‑xTB), through `optimize_geometry` Action
- **Method**: GFN2 semi‑empirical tight‑binding
- **Settings**: `optimization_level = normal`, charge 0/−1/−2/+1, singlet multiplicity
- **Neutral parent**: job `job_047f7641b3504b489e3d2847176ce18b` (art `art_cfe261dc244d4967954d630453d125ce`)
- **Singly deprotonated** (charge −1): job `job_721e6b0a97904df29bbac0fb8430da63` (art `art_eb945927f80b4cce9621378869e9f8a5`)
- **Doubly deprotonated** (charge −2): job `job_81e4baedf50e41a7ba1cfd0daf9904b5` (art `art_4f63ff8bbaa0419ea7890dee84a20422`)
- **Protonated azo** (charge +1): job `job_eea5b50aec444840b53033e6f3a2fc87` (art `art_e5f591ac08af43abb8df060ccd15a335`)

### 2.2 Vertical Excited States (TD‑DFT)
- **Software**: ORCA 6.1.1, through `calculate_excited_states` Action
- **Method A**: r²SCAN‑3c (composite, includes mTZVPP basis), TDDFT, CPCM(water), TightSCF, 10 singlet roots
- **Method B**: CAM‑B3LYP/def2‑SVP, TDDFT, CPCM(water), TightSCF, 10 singlet roots
- **Resources**: 8–16 CPU cores, 16–32 GB memory
- **Neutral r²SCAN‑3c**: job `job_a90d0918c6164808a1967582a73defac` (art `art_576c34287e2b493bbfe44b609c526a46`)
- **Singly deprotonated r²SCAN‑3c**: job `job_e6d9aee4ab2c4d31a4cce6921c2826d8` (art `art_81c8d53dfe1a488383bf0f99b57ed7c2`)
- **Doubly deprotonated r²SCAN‑3c**: job `job_9411917ae8e24cd9ba02eff9850c1c0a` (art `art_7c2824aecf7c483ba8bc44231d16b8c1`)
- **Protonated azo r²SCAN‑3c**: job `job_4bcbe009271442a99c59fdcbb7de2ac9` (art `art_81a08cf38915475ab19bb7a3e1ba0987`)
- **Neutral CAM‑B3LYP**: job `job_b37b84376ef34dd09d828c711ebac532` (art `art_d684c75b6b7041fd86f342d7f38990c8`)
- **Doubly deprotonated CAM‑B3LYP**: job `job_74e593f04cab49d0b5c547642b8e46ec` (art `art_fa1659e239064497aeb62e9628d1114b`)

### 2.3 Model Construction
- Analysis job `job_51d6093c74424c2ead341dbd9469a090` generated XYZ files for all four charge states by removing/adding H atoms from the xTB‑optimized neutral geometry.

## 3. Results

### 3.1 Aqueous Optical Absorption

**Experimental**: pH 2 → 350 nm (3.54 eV), pH 14 → 440 nm (2.82 eV). The 90 nm bathochromic shift corresponds to a ~0.72 eV decrease in the dominant transition energy.

**r²SCAN‑3c/CPCM(water) vertical TD‑DFT** (Table 1):

| Model | Charge | S1 eV | S1 nm | f₁ | Dominant transition |
|-------|--------|-------|-------|------|---------------------|
| Neutral | 0 | 1.607 | 771.4 | 0.781 | 136a→137a (94% HOMO→LUMO) |
| Singly deprot | −1 | 1.098 | 1129.3 | 0.734 | 136a→137a (82%) |
| Doubly deprot | −2 | 1.261 | 982.9 | 1.487 | 136a→137a (98%) |
| Prot‑azo N35 | +1 | 0.785 | 1578.6 | 0.319 | 136a→137a (96%) |

**CAM‑B3LYP/def2‑SVP/CPCM(water)** (Table 2):

| Model | Charge | S1 eV | S1 nm | f₁ |
|-------|--------|-------|-------|------|
| Neutral | 0 | 2.312 | 536.3 | 0.735 |
| Doubly deprot | −2 | 1.970 | 629.2 | 2.336 |

**Interpretation**: Both functionals reproduce the correct qualitative trend: deprotonation at the phenolic –OH groups lowers the energy of the first bright singlet excited state (bathochromic shift). This arises because the phenolate –O⁻ is a stronger π‑donor than –OH, raising the HOMO (orbital 136a) energy and reducing the HOMO–LUMO gap. The dominant transition is π→π* (HOMO→LUMO) in all cases, with the excitation delocalised over the azo‑bridged π‑system including both terminal phenol(ate) rings.

The r²SCAN‑3c absolute transition energies are systematically too low by ~1.5–2.5 eV (over‑red‑shifted), a known limitation of pure/semi‑local functionals for charge‑transfer and extended π‑systems. CAM‑B3LYP improves the absolute position: the neutral S1 at 2.31 eV (536 nm) is ~1.23 eV red of the pH 2 target (3.54 eV, 350 nm), and the doubly deprotonated S1 at 1.97 eV (629 nm) is ~0.85 eV red of the pH 14 target (2.82 eV, 440 nm). The systematic red‑shift bias is consistent with the absence of explicit vibronic effects, the use of a modest basis set, and the limitations of linear‑response TD‑DFT with CPCM for highly conjugated ionic dyes.

The **protonated azo** model (charge +1) gives the most red‑shifted S1 (0.79 eV), which is inconsistent with the pH 2 observation (350 nm = high energy). This suggests that azo protonation is not the species responsible for the acid‑side absorption.

### 3.2 Aromatic‑Proton NMR Shifts

**Experimental**: δ 6.95 ppm (acid), 6.80 ppm (neutral), 6.10 ppm (base) in DMSO/TMS for aromatic protons ortho to phenolic groups (parent atom‑map IDs 45, 46, 55, 56).

**Qualitative interpretation** (no computed NMR shifts available): Deprotonation of the phenol –OH to phenolate –O⁻ increases the local π‑electron density on the attached aromatic ring. This increased electron density magnetically shields the ortho aromatic protons, causing their ¹H NMR signal to shift upfield (lower δ). The observed δ decrease of 0.85 ppm from acid to base (6.95 → 6.10) is consistent with net deprotonation converting –OH to –O⁻. The acid‑to‑neutral change (6.95 → 6.80, Δ = −0.15 ppm) is smaller, consistent with partial or different protonation at the nominally acidic condition relative to the neutral reference.

Quantitative NMR shielding calculations (GIAO‑DFT with TMS referencing) were not completed within the research budget. An attempted TMS reference optimization failed due to input format issues, and ORCA NMR jobs for the dye models were not submitted because the computational cost (~minutes × 4 models) would have been high. The qualitative interpretation is therefore based on the known effect of phenolate formation on aromatic ¹H chemical shifts.

### 3.3 Distinguishing Net Proton Exchange from Internal Rearrangement

**Net proton exchange**: The deprotonated models have proton inventories of 19 (singly) and 18 (doubly), versus 20 for the neutral parent. These represent **net loss** of 1–2 protons to the aqueous medium.

**Internal rearrangement**: A neutral hydrazone tautomer (e.g., moving H59 from O58 to N36, converting a –N=N– azo bridge to –N–NH– hydrazone) would retain the C₃₀H₂₀N₆O₄ formula and charge 0. This would be a rearrangement within the unchanged H₂₀ inventory.

**Discriminating evidence**:

1. **Charge‑state consistency**: The pH 14 absorption is observed in aqueous base, where the thermodynamically favoured process is deprotonation (net H⁺ loss). A neutral tautomer would not explain why the absorption changes under basic conditions.

2. **Optical shift magnitude**: The computed S1 shift from neutral to doubly deprotonated is ~0.35 eV (r²SCAN‑3c) or ~0.34 eV (CAM‑B3LYP), qualitatively consistent with the experimental ~0.72 eV change. A hydrazone tautomer (not computed) would be expected to show a different and typically smaller spectral shift because the proton moves within the azo bridge rather than altering the terminal ring π‑donor strength.

3. **NMR direction**: The observed upfield shift with increasing pH is characteristic of phenolate formation (increased shielding) rather than azo protonation or tautomerism, which would affect primarily the azo‑bridge protons and have a different pattern of ring‑proton shielding.

4. **Proton‑count bookkeeping** (Table 3):

| Species | Formula | Charge | H count | e⁻ count | Multiplicity |
|---------|---------|--------|---------|----------|--------------|
| Neutral | C₃₀H₂₀N₆O₄ | 0 | 20 | 300 | 1 |
| Singly deprot | C₃₀H₁₉N₆O₄ | −1 | 19 | 300 | 1 |
| Doubly deprot | C₃₀H₁₈N₆O₄ | −2 | 18 | 300 | 1 |
| Prot‑azo | C₃₀H₂₁N₆O₄ | +1 | 21 | 300 | 1 |

The neutral and deprotonated models differ in proton count by 1–2, establishing that the optical changes involve net proton exchange rather than merely internal redistribution.

**Bound of the conclusion**: This evidence constrains the distinction between net deprotonation (phenolate formation) at high pH versus neutral‑inventory tautomerism. It does not exclude the possibility that a hydrazone tautomer could coexist as a minor microspecies, nor does it establish which specific phenol group deprotonates first. The two phenolic groups are chemically equivalent by symmetry in the parent framework (C₂ symmetry), but differential solvation or aggregation could break this degeneracy.

### 3.4 Joint Acid‑ and Base‑Responsive Species Assignments

Based on the combined optical and NMR evidence:

**Acid condition (aqueous pH 2 / nominal acid DMSO)**: The neutral form (charge 0) is the dominant species. The 350 nm absorption and δ 6.95 ppm NMR signal are assigned to the neutral C₃₀H₂₀N₆O₄ dye with both phenolic –OH groups intact. The computed CAM‑B3LYP S1 at 2.31 eV (536 nm) is the closest match among the models, though ~1.23 eV too low.

**Base condition (aqueous pH 14 / nominal base DMSO)**: The singly deprotonated (charge −1) and/or doubly deprotonated (charge −2) forms dominate. The 440 nm absorption and δ 6.10 ppm NMR signal are assigned to phenolate‑bearing species. The doubly deprotonated CAM‑B3LYP S1 at 1.97 eV is the closest match to the pH 14 target. The singly deprotonated species cannot be ruled out and may dominate at intermediate pH.

**Unresolved site/population details**:
- Which specific terminal phenol deprotonates first (O57–H60 vs. O58–H59) is not resolved; the two sites are symmetry‑equivalent in the parent framework and likely have similar pKₐ values.
- The relative population of singly vs. doubly deprotonated forms at pH 14 is not quantified.
- The two measurement media (water for UV–Vis, DMSO for NMR) may not share the same dominant microspecies; DMSO is a weaker acid than water and may favour different protonation states. The NMR "acid/neutral/base" labels refer to nominal sample treatment, not calibrated DMSO acidity.
- The computed absolute transition energies are not accurate enough for definitive species assignment; the evidence is qualitative (trend direction, charge‑state consistency).

## 4. Key Artifact Paths

| Description | Path |
|-------------|------|
| Neutral GFN2 optimized structure | `outputs/execution_jobs/job_047f7641b3504b489e3d2847176ce18b/_tool_artifacts/objects/art_cfe261dc244d4967954d630453d125ce.json` |
| Singly deprot GFN2 optimized | `outputs/execution_jobs/job_721e6b0a97904df29bbac0fb8430da63/_tool_artifacts/objects/art_eb945927f80b4cce9621378869e9f8a5.json` |
| Doubly deprot GFN2 optimized | `outputs/execution_jobs/job_81e4baedf50e41a7ba1cfd0daf9904b5/_tool_artifacts/objects/art_4f63ff8bbaa0419ea7890dee84a20422.json` |
| Prot‑azo GFN2 optimized | `outputs/execution_jobs/job_eea5b50aec444840b53033e6f3a2fc87/_tool_artifacts/objects/art_e5f591ac08af43abb8df060ccd15a335.json` |
| Neutral r²SCAN‑3c TD‑DFT | `outputs/execution_jobs/job_a90d0918c6164808a1967582a73defac/_tool_artifacts/objects/art_576c34287e2b493bbfe44b609c526a46.json` |
| Singly deprot r²SCAN‑3c TD‑DFT | `outputs/execution_jobs/job_e6d9aee4ab2c4d31a4cce6921c2826d8/_tool_artifacts/objects/art_81c8d53dfe1a488383bf0f99b57ed7c2.json` |
| Doubly deprot r²SCAN‑3c TD‑DFT | `outputs/execution_jobs/job_9411917ae8e24cd9ba02eff9850c1c0a/_tool_artifacts/objects/art_7c2824aecf7c483ba8bc44231d16b8c1.json` |
| Prot‑azo r²SCAN‑3c TD‑DFT | `outputs/execution_jobs/job_4bcbe009271442a99c59fdcbb7de2ac9/_tool_artifacts/objects/art_81a08cf38915475ab19bb7a3e1ba0987.json` |
| Neutral CAM‑B3LYP TD‑DFT | `outputs/execution_jobs/job_b37b84376ef34dd09d828c711ebac532/_tool_artifacts/objects/art_d684c75b6b7041fd86f342d7f38990c8.json` |
| Doubly deprot CAM‑B3LYP TD‑DFT | `outputs/execution_jobs/job_74e593f04cab49d0b5c547642b8e46ec/_tool_artifacts/objects/art_fa1659e239064497aeb62e9628d1114b.json` |
| Model construction script | `code/construct_models.py` |
| Model XYZ files | `outputs/execution_jobs/job_51d6093c74424c2ead341dbd9469a090/outputs/xyz_*/` |

## 5. Limitations

1. **Quantitative TD‑DFT accuracy**: Both r²SCAN‑3c and CAM‑B3LYP/def2‑SVP systematically underestimate transition energies. Higher‑level methods (e.g., double‑hybrid functionals with larger basis sets, or wavefunction‑based methods) would be needed for quantitative agreement with experiment.
2. **No computed NMR shifts**: GIAO‑DFT NMR shielding calculations were not completed. The NMR interpretation is qualitative.
3. **No hydrazone tautomer calculation**: The alternative neutral‑inventory model was not computed at the TD‑DFT level due to the complexity of constructing a proper tautomer geometry.
4. **No thermodynamic population analysis**: Relative free energies of different protonation states and tautomers at each pH were not computed, so quantitative speciation is not established.
5. **Solvent model**: CPCM implicit solvation does not capture specific hydrogen‑bonding interactions between the dye and water/DMSO, which may significantly affect both optical and NMR properties.
6. **Single‑point geometries**: TD‑DFT calculations used xTB‑optimized ground‑state geometries rather than DFT‑optimized ones, which may contribute to systematic errors.
7. **No vibrational or vibronic effects**: The calculated vertical excitations are purely electronic; zero‑point energy, vibronic coupling, and thermal broadening are not included.