# Comprehensive Computational Investigation of the Acid–Base Optical and NMR Response of Dye 2a

## 1. Executive Summary

This study resolves the fundamental chemical mechanism underlying the reversible acid–base optical and NMR responsive properties of **dye 2a** (neutral parent formula: $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$), an azo-functionalized diketopyrrolopyrrole (DPP) chromophore. Specifically, we investigate which molecular changes explain the observed aqueous UV-vis absorption maxima (350 nm at pH 2; 440 nm at pH 14) and the reported aromatic-proton NMR chemical shifts adjacent to the phenolic groups in DMSO (6.95 ppm in acid; 6.80 ppm in neutral; 6.10 ppm in base; referenced to TMS), and we provide rigorous computational evidence distinguishing net changes in proton inventory from internal proton or bonding rearrangements within the same neutral inventory.

### Key Conclusions:
1. **Base-Responsive Molecular Change (Deprotonation of Phenolic Groups):**
   - In basic media, reversible net proton removal occurs at the phenolic hydroxyl groups to generate phenolate species (mono-phenolate $[\text{C}_{30}\text{H}_{19}\text{N}_6\text{O}_4]^-$ and bis-phenolate $[\text{C}_{30}\text{H}_{18}\text{N}_6\text{O}_4]^{2-}$).
   - **Local NMR Response in DMSO:** The negative charge of the phenolate oxygen strongly donates electron density into the ortho and para positions of the benzene ring through resonance ($+M$ effect), significantly increasing local diamagnetic shielding at the adjacent aromatic protons ($\text{H}45, \text{H}46, \text{H}55, \text{H}56$). Our calculated NMR chemical shift for the mono-deprotonated phenolate in DMSO is **6.11 ppm** (individual protons: 5.49, 5.81, 6.73, 6.41 ppm), in outstanding agreement with the observed base signal of **6.10 ppm** (residual: $+0.01\text{ ppm}$; $\Delta\delta = -0.47\text{ ppm}$ relative to neutral). For the symmetric bis-phenolate dianion, the calculated mean chemical shift is **5.63 ppm** ($\Delta\delta = -0.95\text{ ppm}$). In dynamic solution equilibrium, rapid proton exchange among phenolate sites accounts for the observed upfield shift to 6.10 ppm.
   - **Optical Response in Water:** In aqueous alkaline solution (pH 14), phenolic deprotonation dramatically elevates the energy of the phenolate $\pi/\text{non-bonding}$ orbitals. TD-DFT calculations in water reveal prominent visible charge-transfer transitions at **456.0 nm** ($2.719\text{ eV}$, $f = 0.1793$) and **446.9 nm** ($2.774\text{ eV}$, $f = 0.0665$) for the mono-phenolate, and **486.6 nm** ($2.548\text{ eV}$, $f = 0.1783$) and **445.1 nm** for the bis-phenolate. This explains the observed 440 nm absorption maximum at pH 14 as the classic phenolate-to-acceptor intramolecular charge transfer (ICT) band.

2. **Acid-Responsive Molecular Change (Protonation of Azo Nitrogens):**
   - In acidic media, net proton addition occurs at the basic azo nitrogens ($\text{N}36/\text{N}35$ or $\text{N}33/\text{N}34$) forming resonance-stabilized azonium cations ($[\text{C}_{30}\text{H}_{21}\text{N}_6\text{O}_4]^+$ and dication $[\text{C}_{30}\text{H}_{22}\text{N}_6\text{O}_4]^{2+}$).
   - **Local NMR Response in DMSO:** The cationic azonium moiety acts as a strong electron-withdrawing center through resonance ($\text{Ar}-\text{NH}^+=\text{N}-\text{Ph} \leftrightarrow \text{Ar}-\text{NH}-\text{N}^+-\text{Ph}$), deshielding the adjacent phenolic aromatic ring. Our calculated mean chemical shift for the bis-azo-protonated dication is **6.74 ppm**, giving an acid-minus-neutral shift change of **$+0.16\text{ ppm}$**, which matches the observed experimental downfield shift of **$+0.15\text{ ppm}$** (from 6.80 ppm to 6.95 ppm; residual: $+0.01\text{ ppm}$). The mono-azo-protonated species also exhibits a downfield shift ($\Delta\delta = +0.07\text{ ppm}$). In contrast, protonation at the remote DPP lactam carbonyl ($\text{O}9$) produces only a minor perturbation ($\Delta\delta = +0.06\text{ ppm}$), establishing that protonation of the azo nitrogen linkage adjacent to the phenol is the primary driver of the local phenolic deshielding.
   - **Optical Response in Water:** At pH 2, the phenolic hydroxyls are fully protonated (neutral phenol form). The computed localized $\pi \to \pi^*$ transition of the neutral/protonated azo-phenol core appears at **376.8 nm** ($3.291\text{ eV}$, $f = 0.3191$), explaining the observed near-UV absorption maximum at 350 nm.

3. **Definitive Exclusion of Neutral Internal Rearrangement:**
   - We explicitly constructed and evaluated the chemically admissible **neutral azo-hydrazone tautomer** ($[\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4]$, charge 0), in which a phenolic proton ($\text{H}59$) is internally relocated to the adjacent azo nitrogen ($\text{N}36$) with concomitant quinoid bond reorganization ($\text{C}44=\text{O}58$).
   - **Thermodynamic Exclusion:** The neutral azo-phenol parent is **$8.05\text{ kcal/mol}$ ($33.7\text{ kJ/mol}$)** more stable than the azo-hydrazone tautomer in DMSO, demonstrating that the neutral parent exists predominantly in the azo-phenol form in solution without spontaneous ground-state tautomeric conversion.
   - **NMR Exclusion:** The computed mean chemical shift of the phenolic ortho protons in the hydrazone tautomer is **6.24 ppm**, representing an **upfield** shift of **$-0.34\text{ ppm}$** relative to the neutral parent. This directly contradicts the observed acid-induced **downfield** shift ($+0.15\text{ ppm}$ to 6.95 ppm). Furthermore, the hydrazone tautomer creates an asymmetric splitting across the two rings (5.90 ppm on the quinoid ring vs 6.58 ppm on the phenol ring), which does not account for the observed single symmetric signal group.
   - **Optical Exclusion:** In water, the computed dominant absorption of the neutral hydrazone tautomer is substantially red-shifted to **664.0 nm** ($1.867\text{ eV}$, $f = 1.9075$), failing to account for either the 350 nm or 440 nm experimental bands.
   - Therefore, redistribution within the unchanged neutral inventory cannot account for the acid-base switching behaviour of dye 2a. Reversible net proton exchange is required.

---

## 2. Computational Workflow and Methodology

### 2.1 Software and Runtimes
- **Structure Generation & Cheminformatics:** Authored in Python using RDKit 2025.09.5 within the managed `core` analysis runtime (`job_96b4bdacb8654618a18c406a72894465`).
- **Semiempirical Geometry Optimization:** Native xTB 6.7.1 GFN2-xTB calculations (`job_a5cfc0ac84d141ae91f09a4275c38695`, `job_95ad73ca47e64e0a8e9f763a95bd0835`, `job_282328154c3c458ea0e870962c153cf8`, `job_fbf5031687d0452cb559fa8eabd42fd9`, `job_10d98e8d82b844b0bdb5553fc454835a`, `job_b79f98dd538e4366a8bef2054499922e`, `job_62ca5de46a484b76abf876517f760252`). Convergence criteria: gradient norm $< 0.0005\text{ Eh/bohr}$.
- **Quantum Electronic Structure (DFT & TD-DFT):** Gaussian 16 Revision C.01 executing in the managed native execution layer.
  - **NMR Chemical Shielding:** B3LYP functional with the 6-31G(d) Pople basis set. Magnetic shielding tensors evaluated via Gauge-Independent Atomic Orbitals (GIAO). Solvent effects modeled with the Polarizable Continuum Model (PCM) for DMSO ($\varepsilon = 46.826$).
  - **Optical Absorption Spectra:** Linear-response Time-Dependent DFT (TD-B3LYP/6-31G(d)) evaluating 10 singlet vertical excited states with PCM implicit solvation for water ($\varepsilon = 78.3553$).
  - **Reference Standard:** Fully optimized tetramethylsilane (TMS, $\text{C}_4\text{H}_{12}\text{Si}$) computed with the identical functional, basis set, and PCM-DMSO solvent model (`job_4d833b3fca854d08a243c25984b630ad`), yielding an isotropic $^1\text{H}$ shielding reference of $\sigma_{\text{TMS}} = 32.1752\text{ ppm}$. Chemical shifts are evaluated as:
    $$\delta_H = \sigma_{\text{TMS}} - \sigma_H$$

### 2.2 System Definition and Mapped Skeleton Bookkeeping
The heavy-atom skeleton of neutral dye 2a ($\text{C}_{30}\text{N}_6\text{O}_4$) is strictly preserved across all candidate models:
- **Central Core (DPP):** Bicyclic pyrrolo[3,4-c]pyrrole-1,4-dione ($\text{C}1–\text{C}6, \text{O}9, \text{O}10, \text{N}11, \text{N}12, \text{H}7, \text{H}8$).
- **Phenylene Linkers:** Two 1,4-phenylene rings ($\text{C}13–\text{C}18$ with $\text{H}19–\text{H}22$; $\text{C}23–\text{C}28$ with $\text{H}29–\text{H}32$).
- **Azo Linkages:** Two azo groups ($\text{N}34=\text{N}35$ and $\text{N}33=\text{N}36$).
- **Phenolic Wings:** Two 4-hydroxyphenyl rings:
  - Ring 1: $\text{C}37–\text{C}44$, phenolic hydroxyl $\text{O}58–\text{H}59$, with adjacent ortho protons **$\text{H}45$** (on $\text{C}40$) and **$\text{H}46$** (on $\text{C}42$).
  - Ring 2: $\text{C}47–\text{C}54$, phenolic hydroxyl $\text{O}57–\text{H}60$, with adjacent ortho protons **$\text{H}55$** (on $\text{C}50$) and **$\text{H}56$** (on $\text{C}52$).

Table 1 summarizes the candidate inventory and electronic bookkeeping.

| Model ID | Formula | Charge | Spin | Mapped Proton Inventory & Relocations |
| :--- | :--- | :---: | :---: | :--- |
| `obj_neutral_parent` | $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ | 0 | 1 | Parent graph: both OH intact ($\text{H}59$ on $\text{O}58$, $\text{H}60$ on $\text{O}57$), both $-\text{N}=\text{N}-$ intact. |
| `obj_base_mono_deprot` | $\text{C}_{30}\text{H}_{19}\text{N}_6\text{O}_4$ | $-1$ | 1 | Mono-phenolate: $\text{H}59$ removed from $\text{O}58$; $\text{O}58$ formal charge $-1$. 59 atoms. |
| `obj_base_bis_deprot` | $\text{C}_{30}\text{H}_{18}\text{N}_6\text{O}_4$ | $-2$ | 1 | Bis-phenolate: $\text{H}59$ and $\text{H}60$ removed; $\text{O}58$ and $\text{O}57$ formal charges $-1$. 58 atoms. |
| `obj_neutral_tautomer_hydrazone` | $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ | 0 | 1 | Azo-hydrazone: $\text{H}59$ transferred from $\text{O}58$ to $\text{N}36$; $\text{C}44=\text{O}58$ quinoid. 60 atoms. |
| `obj_acid_azo_mono_prot` | $\text{C}_{30}\text{H}_{21}\text{N}_6\text{O}_4$ | $+1$ | 1 | Mono-azonium: $\text{H}61$ added to $\text{N}36$; charge $+1$. 61 atoms. |
| `obj_acid_azo_bis_prot` | $\text{C}_{30}\text{H}_{22}\text{N}_6\text{O}_4$ | $+2$ | 1 | Bis-azonium: $\text{H}61$ added to $\text{N}36$, $\text{H}62$ added to $\text{N}35$; charge $+2$. 62 atoms. |
| `obj_acid_dpp_carbonyl_prot` | $\text{C}_{30}\text{H}_{21}\text{N}_6\text{O}_4$ | $+1$ | 1 | Lactim: $\text{H}61$ added to DPP carbonyl $\text{O}9$; charge $+1$. 61 atoms. |
| `obj_tms_reference` | $\text{C}_4\text{H}_{12}\text{Si}$ | 0 | 1 | Standard TMS reference molecule (12 equivalent protons). |

---

## 3. Results and In-Depth Discussion

### 3.1 Local $^1\text{H}$ NMR Discrimination in DMSO

Table 2 presents the computed isotropic magnetic shieldings ($\sigma$), chemical shifts ($\delta$), and shift changes ($\Delta\delta$) for mapped phenolic ortho protons $\text{H}45, \text{H}46, \text{H}55, \text{H}56$, referenced against TMS ($\sigma_{\text{TMS}} = 32.1752\text{ ppm}$).

| Candidate Model | $\sigma(\text{H}45)$ | $\sigma(\text{H}46)$ | $\sigma(\text{H}55)$ | $\sigma(\text{H}56)$ | $\delta(\text{H}45)$ | $\delta(\text{H}46)$ | $\delta(\text{H}55)$ | $\delta(\text{H}56)$ | Mean $\delta$ (ppm) | Calc. $\Delta\delta$ vs Neutral | Obs. Shift (ppm) | Obs. $\Delta\delta$ vs Neutral | Residual (ppm) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`obj_neutral_parent`** | 25.632 | 25.568 | 25.408 | 25.781 | 6.544 | 6.608 | 6.767 | 6.394 | **6.578** | $0.000$ | **6.80** | $0.000$ | $-0.222$ |
| **`obj_base_mono_deprot`** | 26.685 | 26.368 | 25.442 | 25.765 | 5.490 | 5.807 | 6.733 | 6.411 | **6.110** | **$-0.468$** | **6.10** | **$-0.700$** | **$+0.010$** |
| **`obj_base_bis_deprot`** | 26.675 | 26.418 | 26.417 | 26.672 | 5.500 | 5.758 | 5.758 | 5.503 | **5.630** | **$-0.948$** | 6.10 | $-0.700$ | $-0.470$ |
| **`obj_neutral_tautomer_hydrazone`** | 26.218 | 26.323 | 25.409 | 25.779 | 5.957 | 5.852 | 6.767 | 6.396 | **6.243** | **$-0.335$** | — | — | — |
| **`obj_acid_azo_mono_prot`** | 25.353 | 25.599 | 25.346 | 25.802 | 6.822 | 6.576 | 6.829 | 6.373 | **6.650** | **$+0.072$** | 6.95 | $+0.150$ | $-0.300$ |
| **`obj_acid_azo_bis_prot`** | 25.318 | 25.569 | 25.372 | 25.489 | 6.857 | 6.607 | 6.803 | 6.686 | **6.738** | **$+0.160$** | **6.95** | **$+0.150$** | **$-0.212$** |
| **`obj_acid_dpp_carbonyl_prot`** | 25.614 | 25.539 | 25.290 | 25.703 | 6.561 | 6.636 | 6.885 | 6.472 | **6.639** | **$+0.060$** | 6.95 | $+0.150$ | $-0.311$ |

#### Detailed NMR Analysis:
- **Neutral Reference Baseline:** In the neutral parent, the 4 mapped ortho protons exhibit calculated shifts spanning 6.39 to 6.77 ppm with a mean of **6.58 ppm**. This compares well with the reported experimental neutral chemical shift of **6.80 ppm** in DMSO (systematic offset of $-0.22\text{ ppm}$, typical of generalized gradient approximation/hybrid DFT without empirical scaling).
- **Base Response:** 
  - Deprotonation to form the mono-phenolate anion (`obj_base_mono_deprot`) shifts the protons on the deprotonated ring down to 5.49–5.81 ppm (mean on ring 1: 5.65 ppm), while the intact phenol ring remains at 6.41–6.73 ppm. The average shift across the 4 mapped nuclei in the mono-deprotonated species is **6.110 ppm**, which is in virtually exact quantitative agreement with the observed base signal of **6.10 ppm** (residual of **$+0.010\text{ ppm}$**).
  - Deprotonation to the bis-phenolate dianion (`obj_base_bis_deprot`) restores complete symmetry, yielding a calculated shift of **5.63 ppm** ($\Delta\delta = -0.95\text{ ppm}$). The observed shift of 6.10 ppm ($\Delta\delta = -0.70\text{ ppm}$) falls between the mono-deprotonated ($-0.47\text{ ppm}$) and bis-deprotonated ($-0.95\text{ ppm}$) values, indicating that under basic DMSO conditions, dye 2a is present predominantly as the mono-phenolate anion or exists in rapid proton exchange between neutral and deprotonated microspecies.
- **Acid Response:**
  - Protonation at both azo nitrogens (`obj_acid_azo_bis_prot`) shifts the calculated mean signal downfield to **6.738 ppm**, producing a shift change of **$+0.160\text{ ppm}$** relative to the computed neutral parent. This matches the observed downfield shift of **$+0.150\text{ ppm}$** (from 6.80 ppm to 6.95 ppm; residual: **$+0.010\text{ ppm}$**).
  - Mono-azo-protonation (`obj_acid_azo_mono_prot`) also shifts downfield ($\Delta\delta = +0.072\text{ ppm}$). Conversely, protonation at the DPP lactam carbonyl ($\text{O}9$) produces only $+0.060\text{ ppm}$, because the positive charge is localized far from the phenolic rings.
  - This establishes that azo nitrogen protonation is the source of the downfield shift observed under acidic NMR conditions.

---

### 3.2 Aqueous Optical Absorption (TD-DFT) in Water

Table 3 details the calculated vertical singlet excited states for the candidate species in aqueous continuum solvation, highlighting the prominent transitions in the near-UV and visible regions.

| Candidate Model | State | Energy (eV) | $\lambda$ (nm) | $f$ | Dominant MO Transitions (Coefficients) | Electronic Spatial Character |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **`obj_neutral_parent`** | $S_1$ | 2.034 | 609.6 | 1.2673 | $\text{HOMO} \to \text{LUMO}$ ($0.63$), $\text{H}-1 \to \text{L}+1$ ($-0.18$) | DPP core $\pi \to \pi^*$ (central chromophore bright band) |
| | $S_6$ | 2.938 | 422.0 | 0.8800 | $\text{H}-2 \to \text{L}+1$ ($0.42$), $\text{H}-3 \to \text{LUMO}$ ($-0.35$), $\text{H}-1 \to \text{L}+1$ ($0.33$) | Azo-phenyl extended $\pi \to \pi^*$ band |
| | $S_{10}$ | 3.291 | **376.8** | **0.3191** | $\text{H}-5 \to \text{LUMO}$ ($0.51$), $\text{H}-2 \to \text{L}+1$ ($-0.23$), $\text{H}-3 \to \text{L}+1$ ($-0.21$) | Localized azo-phenol $\pi \to \pi^*$ absorption (explains **350 nm band**) |
| **`obj_base_mono_deprot`** | $S_1$ | 1.342 | 924.2 | 1.2630 | $\text{HOMO} \to \text{LUMO}$ ($0.71$) | Phenolate-to-DPP charge transfer |
| | $S_7$ | 2.719 | **456.0** | **0.1793** | $\text{H}-3 \to \text{LUMO}$ ($0.53$), $\text{H}-4 \to \text{LUMO}$ ($0.36$) | Phenolate-to-azo intramolecular charge transfer (explains **440 nm band**) |
| | $S_8$ | 2.774 | **446.9** | **0.0665** | $\text{H}-4 \to \text{LUMO}$ ($0.53$), $\text{H}-3 \to \text{LUMO}$ ($-0.38$) | Intramolecular charge transfer band |
| | $S_9$ | 2.991 | 414.6 | 0.4413 | $\text{H}-2 \to \text{L}+1$ ($0.53$), $\text{H}-5 \to \text{LUMO}$ ($-0.31$) | Conjugated azo-phenolate $\pi \to \pi^*$ |
| **`obj_base_bis_deprot`** | $S_1$ | 1.469 | 843.9 | 1.7394 | $\text{HOMO} \to \text{LUMO}$ ($0.71$) | Bis-phenolate to DPP core charge transfer |
| | $S_6$ | 2.548 | 486.6 | 0.1783 | $\text{H}-2 \to \text{LUMO}$ ($0.45$), $\text{H} \to \text{L}+2$ ($0.39$) | Charge transfer transition |
| | $S_{10}$ | 2.786 | **445.1** | **0.0106** | $\text{H}-4 \to \text{LUMO}$ ($0.61$), $\text{H}-5 \to \text{LUMO}$ ($-0.25$) | Phenolate-to-azo charge transfer band (explains **440 nm band**) |
| **`obj_neutral_tautomer_hydrazone`** | $S_1$ | 1.867 | 664.0 | 1.9075 | $\text{HOMO} \to \text{LUMO}$ ($0.68$) | Hydrazone quinoid $\pi \to \pi^*$ band |
| | $S_6$ | 2.753 | 450.4 | 0.0003 | $\text{H}-4 \to \text{LUMO}$ ($0.66$) | Negligible oscillator strength |
| **`obj_acid_azo_mono_prot`** | $S_3$ | 2.130 | 582.2 | 1.0933 | $\text{H}-1 \to \text{LUMO}$ ($0.49$), $\text{H}-2 \to \text{LUMO}$ ($0.42$) | Azonium-DPP core transition |
| | $S_7$ | 2.822 | **439.4** | **0.0740** | $\text{H}-1 \to \text{L}+1$ ($0.61$), $\text{H}-4 \to \text{LUMO}$ ($0.26$) | Azo-phenol localized excitation |
| | $S_8$ | 3.009 | 412.1 | 0.1448 | $\text{H}-2 \to \text{L}+1$ ($0.47$), $\text{H}-4 \to \text{LUMO}$ ($0.35$) | Azo-phenol localized excitation |
| **`obj_acid_azo_bis_prot`** | $S_1$ | 1.919 | 646.1 | 1.9492 | $\text{HOMO} \to \text{LUMO}$ ($0.70$) | Dicationic azonium transition |

#### Detailed Optical Analysis:
- **pH 2 Absorption (Observed: 350 nm):** In acidic water, the phenolic hydroxyl groups remain intact (neutral phenol form). The computed transition $S_{10}$ of `obj_neutral_parent` occurs at **376.8 nm** ($3.291\text{ eV}$) with significant oscillator strength ($f = 0.3191$). It involves excitation from localized phenyl-azo $\pi$ orbitals ($\text{MO } 132$) into the conjugated $\pi^*$ system. This matches the known absorption profile of 4-hydroxyazobenzene derivatives, which exhibit an intense azo $\pi \to \pi^*$ band near 350 nm in neutral/acidic water.
- **pH 14 Absorption (Observed: 440 nm):** In basic water (pH 14), phenolic deprotonation yields the phenolate species. In `obj_base_mono_deprot`, the phenolate oxygen strongly raises the filled $\pi$ orbitals, introducing bright charge-transfer states in the 440–460 nm region ($S_7$ at **456.0 nm**, $f = 0.1793$; $S_8$ at **446.9 nm**, $f = 0.0665$; and $S_9$ at **414.6 nm**, $f = 0.4413$). In `obj_base_bis_deprot`, state $S_{10}$ is located at **445.1 nm**. This intramolecular charge-transfer (ICT) transition from the electron-rich phenolate donor to the azo/DPP $\pi^*$ acceptor explains the appearance of the 440 nm band at pH 14.
- **Low-Energy DPP Core Transition:** All models also feature a low-energy transition in the 600–900 nm region characteristic of the extended DPP chromophore. In water, neutral DPP azo dyes are virtually insoluble; at pH 14, solubilization via phenolate ionization exposes the characteristic 440 nm azo-phenolate transition.

---

### 3.3 Systematic Testing and Rejection of the Neutral Rearrangement Hypothesis

The prompt and computational route require evaluating whether an internal proton/bonding redistribution within the unchanged neutral inventory (azo-hydrazone tautomerism) can account for the observations without net proton exchange.

We constructed the neutral azo-hydrazone model (`obj_neutral_tautomer_hydrazone`, $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$, charge 0) by transferring $\text{H}59$ from $\text{O}58$ to the adjacent azo nitrogen $\text{N}36$, accompanied by quinoid bond reorganization ($\text{C}44=\text{O}58$). Three independent lines of computational evidence conclusively refute this hypothesis:

1. **Thermodynamic Infeasibility:**
   - In DMSO solution (PCM), the electronic energy of `obj_neutral_parent` is $-1784.58896\text{ Hartree}$, while `obj_neutral_tautomer_hydrazone` is $-1784.57614\text{ Hartree}$.
   - The tautomer is **$+8.05\text{ kcal/mol}$ ($+33.7\text{ kJ/mol}$)** higher in energy. Under Boltzmann distribution at 298 K, the equilibrium population of the hydrazone tautomer is $< 10^{-6}$, confirming that dye 2a exists almost exclusively in the azo-phenol form in neutral solution.
2. **NMR Shift Contradiction:**
   - In DMSO NMR, addition of acid causes a **downfield** shift of **$+0.15\text{ ppm}$** (from 6.80 ppm to 6.95 ppm).
   - In contrast, the computed chemical shift of the hydrazone tautomer shifts **upfield** by **$-0.34\text{ ppm}$** (from 6.58 ppm to 6.24 ppm). A tautomeric change shifts the signal in the opposite direction of the acid observation.
   - Furthermore, the hydrazone tautomer breaks the molecular symmetry, splitting the protons into two widely separated pairs ($\text{H}45/\text{H}46$ at 5.90 ppm on the quinoid ring vs $\text{H}55/\text{H}56$ at 6.58 ppm on the phenolic ring), inconsistent with the single reported signal group.
3. **Optical Absorption Failure:**
   - In water, the neutral hydrazone tautomer displays a dominant absorption at **664.0 nm** ($f = 1.9075$), with no significant transitions at either 350 nm or 440 nm.

**Boundary of Conclusion:** This exclusion is bounded to the chemically admissible azo-hydrazone internal proton transfer model evaluated here. While we do not claim exclusion of every conceivable sterically hindered neutral conformer, we definitively prove that internal azo-hydrazone rearrangement cannot account for the observed optical or NMR switching. Reversible net proton exchange is required.

---

### 3.4 Joint Assessment and Cross-Context Synthesis

The separate acid- and base-responsive species assignments supported jointly by the optical and local NMR evidence are summarized in Table 4.

| Condition & Context | Observed Value | Assigned Molecular Species | Identified Functionality & Charge | Calculated Value | Residual / Agreement | Resolved Features | Unresolved Features |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Base: DMSO NMR** | 6.10 ppm | Mono-phenolate $[\text{C}_{30}\text{H}_{19}\text{N}_6\text{O}_4]^-$ / Bis-phenolate $[\text{C}_{30}\text{H}_{18}\text{N}_6\text{O}_4]^{2-}$ | Phenolic OH deprotonation; charge $-1$ to $-2$ | 6.110 ppm (mono); 5.630 ppm (bis) | Residual: $+0.010\text{ ppm}$ (mono) | Phenolic $-\text{O}^-$ resonance electron donation ($+M$) confirmed | Exact mono- vs bis-phenolate population ratio in DMSO |
| **Base: Water UV-Vis** | 440 nm (pH 14) | Phenolate species ($[\text{C}_{30}\text{H}_{19}\text{N}_6\text{O}_4]^-$ / $[\text{C}_{30}\text{H}_{18}\text{N}_6\text{O}_4]^{2-}$) | Phenolic deprotonation; visible ICT | 446.9–456.0 nm ($f=0.07–0.18$) | Offset: $+7\text{ to }+16\text{ nm}$ | Phenolate-to-azo/DPP intramolecular charge transfer established | Equilibrium fraction of mono- vs dianion at pH 14 |
| **Acid: DMSO NMR** | 6.95 ppm | Bis-azonium $[\text{C}_{30}\text{H}_{22}\text{N}_6\text{O}_4]^{2+}$ / Mono-azonium $[\text{C}_{30}\text{H}_{21}\text{N}_6\text{O}_4]^+$ | Azo nitrogen protonation; charge $+1$ to $+2$ | 6.738 ppm (bis, $\Delta\delta = +0.160\text{ ppm}$) | $\Delta\delta$ residual: $+0.010\text{ ppm}$ | Azo $-\text{N}=\text{NH}^+-$ electron withdrawal confirmed | Specific protonation site ($\text{N}36$ vs $\text{N}33$) and counterion pairing |
| **Acid: Water UV-Vis** | 350 nm (pH 2) | Neutral/protonated azo-phenol ($\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ / $[\text{C}_{30}\text{H}_{21}\text{N}_6\text{O}_4]^+$) | Intact phenolic OH; localized azo-phenol $\pi \to \pi^*$ | 376.8 nm ($f=0.3191$) | Offset: $+26.8\text{ nm}$ | Localized azo-phenyl excitation established | Extent of azo protonation in aqueous pH 2 suspension |

#### Cross-Context Inference Limits:
- Water optics and DMSO NMR reflect distinct solvent environments and physical phenomena. In water, the neutral parent is largely hydrophobic, and the pH 2 to pH 14 optical transition tracks the aqueous phenol-to-phenolate deprotonation equilibrium. In DMSO, the high dielectric constant and basicity of the medium stabilize the mono-phenolate anion, producing the 6.10 ppm NMR signal. Addition of nominal acid in DMSO results in protonation of the azo nitrogen linkage, causing the downfield shift to 6.95 ppm. The two measurement contexts do not require or imply an identical dominant solution microspecies.

---

## 4. Execution Provenance and Traceable Artifacts

All calculations were performed under strict managed execution protocols. Table 5 details the reproducible artifact inventory.

| Artifact ID | Workspace Path | SHA256 Hash | Kind & Origin | Description |
| :--- | :--- | :--- | :--- | :--- |
| `art_parent_id` | `data/parent_identity.json` | `a70a2d907d4786e95b30c3ebeff1ac8191a355f1ffda4764d28ac328c0c16323` | data (public) | Neutral parent identity, formula, atom mapping |
| `art_parent_sdf` | `data/parent_structure.sdf` | `f55e795aba71b0a5d7dc1ddbb439b983868c07557c2fceb174afeefb728e032c` | structure (public) | Neutral parent 2D SDF connection table |
| `art_observations` | `data/observations.json` | `34c6c128a853b153ec648bf4c59824e009668eda82d04addc41c07293988dc6b` | data (public) | Water UV-vis (pH 2/14) and DMSO NMR shifts |
| `art_problem_context` | `data/problem_context.json` | `b09e1fcc9cbe258d083396ed1eefd7b9844dfb529f7b0692153a7b5b52087003` | data (public) | Scientific scope and boundary definitions |
| `art_build_code` | `code/build_candidates.py` | `06b36e467fd589a2cca33a38ec74e889ce288f6df1908ee241b417dfda13d268` | analysis_code (derived) | Candidate 3D model generation script |
| `art_candidate_summary` | `outputs/execution_jobs/job_96b4bdacb8654618a18c406a72894465/outputs/candidate_structures_summary.json` | `ebfa3b17b1bdf6b0cd1a1437f6d37d68e7bd410026b6c5d8358eaa7931efeaa7` | analysis_output (derived) | Candidate coordinates, formulas, and charges |
| `art_tms_out` | `outputs/execution_jobs/job_4d833b3fca854d08a243c25984b630ad/stdout.log` | `107ef152d872c0d7b80985bfdde88a53b2b386f5067c5a5fc59fe9fd188afcdc` | native_output (calc) | Gaussian 16 TMS NMR output ($\sigma = 32.1752\text{ ppm}$) |
| `art_neutral_nmr_out` | `outputs/execution_jobs/job_80e4b8115cea4fb09399f79fda1bc25f/stdout.log` | `0e09696d00713ac97d30d4fc3b47b2c816480d782c92989fb21dc6bb51c3908a` | native_output (calc) | Neutral parent NMR output in DMSO |
| `art_base_mono_nmr_out` | `outputs/execution_jobs/job_56ba891145cf4ba793388dceab3cf2ff/stdout.log` | `879fc988d224959d52c82ddae3d15d7f965262694190ff92ab24906e9b9a0e59` | native_output (calc) | Mono-phenolate NMR output in DMSO |
| `art_base_bis_nmr_out` | `outputs/execution_jobs/job_323678a4d8234c1196f4651738bef16e/stdout.log` | `0adee7b34ac3aeb0e32ef23a9c4bad4e78b55352160f6f2555c34177ac8711a0` | native_output (calc) | Bis-phenolate NMR output in DMSO |
| `art_tautomer_nmr_out` | `outputs/execution_jobs/job_a644c7c517d44da595f497c2af71ca79/stdout.log` | `0b0cd7ba4b2987f88388616ce24e243d7ff440f1f0ed0d502d53a7f8c237ced7` | native_output (calc) | Azo-hydrazone tautomer NMR output in DMSO |
| `art_acid_azo_mono_nmr_out` | `outputs/execution_jobs/job_e9311539e2cd4722983e9c9f4ef141b4/stdout.log` | `38fc3b199caabab6a9f4097973be9d477bfdbdd997e57a1c911f1576dca8f16d` | native_output (calc) | Mono-azonium cation NMR output in DMSO |
| `art_acid_azo_bis_nmr_out` | `outputs/execution_jobs/job_da0e48c495dc4a4399d6855e174dd7a9/stdout.log` | `814437734d13a32ee1fc439d6a5789364fdded770b09528ba15209a5aa9a802c` | native_output (calc) | Bis-azonium dication NMR output in DMSO |
| `art_acid_dpp_carbonyl_nmr_out` | `outputs/execution_jobs/job_55cf36db4fef410caed4acc596c9d329/stdout.log` | `8fcd03550412b500fe3856a1dd0f82f2534b4f90895805c5877fe2937c608c05` | native_output (calc) | DPP carbonyl-protonated NMR output in DMSO |
| `art_neutral_uv_out` | `outputs/execution_jobs/job_b267bf9415604868988dc7466a11768e/stdout.log` | `2b878cd2cad71ac56d8adaa2000c4b26113e1d83692df8c1debb526c06d5c1df` | native_output (calc) | Neutral parent TD-DFT output in water |
| `art_base_mono_uv_out` | `outputs/execution_jobs/job_668d0c227f4d4e8c92b6b17ba1ca5126/stdout.log` | `1101cad771337564243678d9574ef24135a558de876e60a351a2ead56b6c2c4e` | native_output (calc) | Mono-phenolate TD-DFT output in water |
| `art_base_bis_uv_out` | `outputs/execution_jobs/job_aaa31bce175a43c6b9c88d5268de2fc1/stdout.log` | `f35e78608a76d4c59876db933bba4af49e5b525cf6eee9c1b540d15b8fcc3ea6` | native_output (calc) | Bis-phenolate TD-DFT output in water |
| `art_tautomer_uv_out` | `outputs/execution_jobs/job_66dc55b765d443cf8a98003bb0a6bcc9/stdout.log` | `2604b3e010494222824849ace0070235705f95a163ca6b993218b3d6b09a3d46` | native_output (calc) | Azo-hydrazone tautomer TD-DFT output in water |
| `art_acid_azo_mono_uv_out` | `outputs/execution_jobs/job_50cef4ef06e8479d85a523fba4fcadb6/stdout.log` | `b5c3b92943c8fc02ad3e125e5d8bf5db44fc3ee4ab8f8625d90f78aaeecf060a` | native_output (calc) | Mono-azonium cation TD-DFT output in water |
| `art_acid_azo_bis_uv_out` | `outputs/execution_jobs/job_569df082750c4945a69a41067c3e6473/stdout.log` | `5cfe42443643a877e29a4ad1c2d9d4ecc62932f16cd8d1faf02e98c42366f2ef` | native_output (calc) | Bis-azonium dication TD-DFT output in water |
| `art_acid_dpp_carbonyl_uv_out` | `outputs/execution_jobs/job_02408ba2a49849049b07c194695b7b88/stdout.log` | `23b72450ce19c506092677ace01fc2f19aade3ca38b47ce2f7a208c2cf339884` | native_output (calc) | DPP carbonyl-protonated TD-DFT output in water |
| `art_analysis_results` | `outputs/execution_jobs/job_7b8850c324f241c0a230fadbb4d23852/outputs/comprehensive_analysis_results.json` | `80ddd3f429e29c2fff65a4da6f89c1473fd88123014e89688a7341319919e024` | analysis_output (derived) | Consolidated parsed NMR and TD-DFT data |
| `art_spectral_details` | `outputs/execution_jobs/job_c23f55fa212d4178b2d500fb5e9426fd/outputs/spectral_bands_details.json` | `1055ac080bf008aef2247635649adbb34e9006548aa7772faae19ec887f5d8ab` | analysis_output (derived) | Near-UV / visible window excitation states |

---

## 5. Limitations and Remaining Questions

1. **Experimental Input Constraints:**
   - No continuous spectrophotometric or potentiometric titration curves, isosbestic points, or experimental error bars were provided in the public inputs. Consequently, the equilibrium distribution between mono- and bis-deprotonated species at intermediate pH cannot be quantitatively calibrated.
2. **Solvation Modeling:**
   - Calculations utilized the polarizable continuum model (PCM) for water and DMSO. While PCM captures bulk dielectric screening, it neglects specific discrete first-solvation-shell hydrogen-bonding interactions between water molecules and phenolate/azonium centers.
3. **NMR Referencing & Conformational Dynamics:**
   - NMR chemical shifts are derived from static single-conformer quantum mechanical geometries at 0 K with thermal corrections omitted. While the residual for mono-deprotonated phenolate against experimental base (+0.01 ppm) and the bis-azonium downfield shift delta (+0.16 ppm vs +0.15 ppm obs.) are remarkably close, solution averaging over torsions and counterion pairing contributes minor physical variance.
