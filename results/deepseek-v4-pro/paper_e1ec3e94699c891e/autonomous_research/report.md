# Molecular Account of Luminescence and Light-Induced ROS Behavior of YBL-OH, YBL, and YOL

## 1. Chemical Species and Conditions

The three dyes are bromide salts of singly charged organic cations. Their structures share a common D-π-A motif: a triphenylamine (TPA) donor connected through a thiophene-ethylene bridge to an N-alkylated cationic acceptor ring. The species compared are the isolated monocations in aqueous CPCM continuum solvation (water, ε = 80.4), modeled as closed-shell singlet ground states (charge = +1, multiplicity = 1).

| Dye | Formula (cation) | Ring-N Substituent | Acceptor Ring | Heavy Atoms |
|-----|-----------------|-------------------|---------------|-------------|
| YBL-OH | C41H41N2OS⁺ | N–(CH₂)₈–OH | Quinolinium | 45 |
| YBL | C42H43N2S⁺ | N–(CH₂)₈–CH₃ | Quinolinium | 45 |
| YOL | C38H41N2S⁺ | N–(CH₂)₈–CH₃ | Pyridinium | 41 |

The three pairwise comparisons are:
- **YBL-OH vs. YBL:** Terminal –OH vs. –CH₃ on the N-alkyl chain; identical conjugated π-system (quinolinium acceptor).
- **YBL vs. YOL:** Quinolinium vs. pyridinium acceptor ring; identical alkyl chain (N–nonyl).
- **YBL-OH vs. YOL:** Both ring type and terminal substituent differ.

## 2. Computational Methods

### 2.1 Geometry preparation
3D structures were generated from SMILES using RDKit (ETKDG embedding + MMFF94 optimization) with all hydrogens retained. Geometries were then optimized at the GFN2-xTB level (charge = +1, singlet, optimization level = normal).

### 2.2 Ground-state electronic structure
Single-point calculations at the PBE0/def2-SVP level with CPCM implicit solvation (water) using ORCA 6.1.1 provided orbital energies and total SCF energies.

### 2.3 Vertical excited states
TD-DFT at the PBE0/def2-SVP level (CPCM water, D4 dispersion correction) computed the 10 lowest singlet excited states, yielding vertical excitation energies, oscillator strengths, and dominant orbital-transition character.

### 2.4 Key evidence paths
- Optimized structures: `outputs/execution_jobs/job_2faf1ce9d6a1407c999df84b3fa3ebdf/_tool_artifacts/objects/art_931e90ee3e144296bb0901ac588c87e4.json` (YBL-OH), `outputs/execution_jobs/job_c4aa3fddad614935a725b6e1b0b8d133/_tool_artifacts/objects/art_0de88bedc633475a8f2a79c42154dc8a.json` (YBL), `outputs/execution_jobs/job_daeecc04712a40e88ee16fa50e90e251/_tool_artifacts/objects/art_3a92e19332834f4bbba8e64524701a08.json` (YOL)
- Orbital results: `outputs/execution_jobs/job_83677350ae334acdb7bf08905dbdcca8/_tool_artifacts/objects/art_d4f437906000405d81c639a745059362.json` (YBL-OH), `outputs/execution_jobs/job_6c19f0d28e8941c299f69607ba50c1a2/_tool_artifacts/objects/art_6079ac79be5f4568a5b04d932cab7386.json` (YBL), `outputs/execution_jobs/job_d88fdad61cdb4027a2ec4d7e833bc78e/_tool_artifacts/objects/art_359f79bebf154efaabc91c71194095c2.json` (YOL)
- TD-DFT results: `outputs/execution_jobs/job_6ee2b8e69aa8442abc7e1cfb89609d77/_tool_artifacts/objects/art_7ea5cb886f8941e1b314dcc54ac27fc0.json` (YBL-OH), `outputs/execution_jobs/job_2872b665c34f42889d871dff2f09a40d/_tool_artifacts/objects/art_d6861a325ac74c148a849c654c9af73b.json` (YBL), `outputs/execution_jobs/job_e053c90789e74107b34b9d5056d8c623/_tool_artifacts/objects/art_587896782853426db96a4257942add63.json` (YOL)

## 3. Results

### 3.1 Frontier Orbital Energetics (PBE0/def2-SVP, CPCM water)

| Dye | HOMO (eV) | LUMO (eV) | H-L Gap (eV) | H-L Gap (nm) | HOMO–1 (eV) |
|-----|-----------|-----------|-------------|-------------|-------------|
| YBL-OH | −5.426 | −3.155 | 2.271 | 546 | −6.392 |
| YBL | −5.420 | −3.182 | 2.238 | 554 | −6.382 |
| YOL | −5.373 | −2.956 | 2.417 | 513 | −6.389 |

The HOMO energies are nearly identical for YBL-OH and YBL (−5.426 vs. −5.420 eV), differing by only 6 meV. This reflects the fact that the terminal substituent (−OH vs. −CH₃) lies on the saturated alkyl chain, far from the conjugated π-system, and therefore has negligible influence on the frontier orbital energies. The HOMO–1 lies approximately 0.96 eV below the HOMO for all three dyes and corresponds to the same π-delocalized character.

YOL shows a slightly destabilized HOMO (−5.373 eV) and more strongly destabilized LUMO (−2.956 eV) relative to YBL, yielding a wider HOMO–LUMO gap (2.417 vs. 2.238 eV). This gap-widening of ~0.18 eV is the electronic signature of replacing the fused benzo ring of the quinolinium acceptor with the smaller pyridinium ring, which reduces the π-conjugation length of the electron-accepting terminus and raises the LUMO energy.

### 3.2 Vertical S₁ Excitation Energies (TD-PBE0/def2-SVP, CPCM water)

| Dye | S₁ Energy (eV) | S₁ Wavelength (nm) | Oscillator Strength (f) | Dominant Transition | Weight |
|-----|---------------|-------------------|------------------------|--------------------|--------|
| YBL-OH | 1.912 | 648.3 | 1.464 | HOMO→LUMO (161a→162a) | 0.989 |
| YBL | 1.882 | 658.6 | 1.448 | HOMO→LUMO (161a→162a) | 0.989 |
| YOL | 2.057 | 602.6 | 1.665 | HOMO→LUMO (148a→149a) | 0.989 |

For all three dyes, the S₁ state is overwhelmingly dominated by a single HOMO→LUMO one-electron promotion (>98.9% weight), confirming a pure intramolecular charge-transfer (ICT) character. The transition dipole moments are large (5–6 a.u.), consistent with the high oscillator strengths and the strong fluorescence observed experimentally.

The S₁ energy ordering is YOL (2.057 eV) > YBL-OH (1.912 eV) > YBL (1.882 eV). The YBL-OH/YBL pair gives a 30 meV difference (648 vs. 659 nm), while YOL is blue-shifted by ~145 meV (~56 nm) relative to YBL. These trends mirror the HOMO–LUMO gap ordering, confirming that S₁ is fundamentally a HOMO→LUMO ICT state whose energy is governed by the donor–acceptor orbital gap.

### 3.3 S₁ Excited State Energies as Energetic Propensity

The S₁ energy (E₀₋₀, approximated by the vertical excitation energy) represents the thermodynamic potential available from the lowest singlet excited state. All three dyes have S₁ energies substantially above the energy required for singlet oxygen (¹O₂) sensitization (0.98 eV, the ¹Δ_g ← ³Σ_g¯ transition of O₂). The computed S₁ energies of 1.88–2.06 eV provide an *energetic propensity* for energy transfer to ground-state triplet oxygen; this is a thermodynamic threshold, not a rate or yield.

However, the DCFH ROS indicator experiment uses 470 nm (2.64 eV) illumination. All three dyes absorb at this wavelength (S₁ transition plus higher excited states, e.g., YOL S₂ at 408.7 nm, YOL S₃ at 349.1 nm). The experimental observation of a light-dependent ROS signal under 470 nm illumination is consistent with all three dyes being photoexcited, but the magnitude of the signal — even if compared across dyes — does not by itself establish a difference in a molecular rate constant such as the intersystem-crossing rate (k_ISC) or the singlet-oxygen quantum yield (Φ_Δ). The TD-DFT results reported here provide only vertical excitation energies and oscillator strengths from the Franck–Condon geometry; they do not provide spin–orbit coupling matrix elements, nonadiabatic coupling vectors, or conical-intersection topographies needed to distinguish ISC kinetics.

### 3.4 Aggregation-Sensitive Emission

The experimental observation states that fluorescence increases as the ethanol fraction in DMSO/ethanol mixtures rises from 0 to 99%. This behavior is characteristic of aggregation-induced emission (AIE) dyes in which molecular motion (particularly phenyl-ring rotation of the TPA donor) is restricted in aggregated or viscous environments, suppressing nonradiative decay and enhancing radiative emission. All three dyes share the TPA-thiophene-vinyl-acceptor scaffold, so this common structural motif accounts for their shared AIE-type behavior.

The computed oscillator strengths for S₁ are large (f = 1.45–1.67), indicating that the radiative rate from S₁ should be intrinsically high for all three dyes. Differences in the absolute fluorescence quantum yield in solution vs. aggregate would depend on the relative balance of radiative and nonradiative decay pathways, which are not computed here.

## 4. Conclusions

### 4.1 Structural–electronic relationships

1. **YBL-OH and YBL are electronically near-identical.** The terminal –OH vs. –CH₃ on the saturated N-alkyl chain does not participate in the conjugated π-system. This is confirmed computationally: HOMO energies differ by 6 meV, LUMO energies by 27 meV, and S₁ excitation energies by 30 meV — all below the expected accuracy of the method. Any experimental difference in luminescence or ROS behavior between YBL-OH and YBL cannot be attributed to differences in the vertical Franck–Condon electronic structure or the energetic propensity from S₁.

2. **YOL is electronically distinct from YBL and YBL-OH.** Replacing the quinolinium acceptor with a pyridinium ring (YBL→YOL) raises the LUMO by 0.23 eV and widens the HOMO–LUMO gap by ~0.18 eV, blue-shifting the S₁ transition by ~56 nm (0.145 eV). This is the sole structural difference that produces a computationally discernible change in the frontier orbital energies and vertical excitation energies.

3. **The S₁ state is a pure HOMO→LUMO ICT transition** in all three dyes. The HOMO is localized on the TPA-thiophene donor region and the LUMO on the vinylene-acceptor region, consistent with the large transition dipole moments and oscillator strengths.

### 4.2 Energetic propensity vs. photochemical rate

The computed S₁ energies (1.88–2.06 eV) establish that all three dyes have sufficient *thermodynamic driving force* for energy transfer to ³O₂ → ¹O₂, an energetic propensity. These values do not constitute or predict a photochemical rate constant, ISC quantum yield, or ROS generation yield. The observed differences in DCFH signal among the three dyes — if any exist beyond experimental uncertainty — cannot be attributed to differences in S₁ energy, HOMO–LUMO gap, or oscillator strength alone, because these quantities are nearly identical for YBL-OH/YBL and differ only modestly (≈7%) for YOL/YBL. Establishing a molecular rate difference would require explicit computation of spin–orbit coupling, singlet–triplet energy gaps, and nonradiative decay pathways, which lie outside the scope of this investigation.

### 4.3 Unresolved questions

- The influence of the –OH group in YBL-OH on aggregation behavior through hydrogen-bonding interactions (not captured by single-molecule calculations) remains an open question.
- The role of bromide counterion and explicit solvent in modulating excited-state dynamics is not addressed by these calculations.
- Triplet-state energies and S₁–Tₙ gaps, which are critical for ISC efficiency, were not computed.

## 5. Reproducibility

- Software: ORCA 6.1.1, xTB (GFN2), RDKit 2025.09.5
- Geometry optimization: GFN2-xTB, charge = +1, singlet, optimization level = normal
- Ground state and TD-DFT: PBE0/def2-SVP, CPCM(water), D4 dispersion (TD-DFT only)
- TD-DFT: Tamm–Dancoff approximation (TDA) was not used; full TD-DFT with 10 singlet roots
- All calculations performed with 16 CPU cores and 32 GB memory per job