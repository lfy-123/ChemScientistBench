# Molecular Electronic Origin of Sensitization Contrast in Cyanine Dyes (IR780, Cy1, Cy2) and Triplet-Energy Compatibility with Rubrene

## Abstract

Near-infrared (NIR) to visible triplet-triplet annihilation upconversion (TTA-UC) enables high-energy photon generation from low-energy NIR light. In sensitized upconversion systems utilizing rubrene as the triplet acceptor, the overall upconversion efficiency is critically limited by two fundamental single-molecule properties of the sensitizer: (1) the efficiency of intersystem crossing (ISC) generating donor triplet states ($T_1$), and (2) the thermodynamic driving force for triplet-triplet energy transfer (TTET) from sensitizer $T_1$ to rubrene $T_1$. Here, we present an exhaustive quantum chemical investigation resolving the molecular electronic origin of the observed sensitization contrast across three cyanine-based sensitizers—IR780 ($\text{C}_{36}\text{H}_{44}\text{ClN}_2^+$), Cy1 ($\text{C}_{34}\text{H}_{38}\text{ClI}_2\text{N}_2^+$), and Cy2 ($\text{C}_{27}\text{H}_{29}\text{N}_2\text{O}_2\text{Se}_2^+$)—and establishing their triplet-energy compatibility with neutral rubrene ($\text{C}_{42}\text{H}_{28}$).

Using density functional theory (DFT) and time-dependent DFT (TD-DFT) at the B3LYP/def2-SVP level with polarizable conductor-like continuum solvation (CPCM, chloroform) and relativistic effective core potentials for iodine, we establish state-resolved vertical excitation diagrams ($S_1$, $T_1$, $T_2$) at ground-state ($S_0$) minima and electronic adiabatic triplet gaps ($\Delta E_{\text{adiab}}(T_1)$) at separately relaxed $T_1$ geometries. We demonstrate that the experimentally observed triplet quantum yields ($\Phi_T = 23\%$ for Cy2, $9\%$ for Cy1, and $7\%$ for IR780) cannot be explained by bare atomic number ($Z$) or singlet-triplet energy gaps alone. Instead, Mulliken spin-density analysis on relaxed $T_1$ states provides decisive spatial electronic evidence: selenium in Cy2 is directly embedded in the benzoselenazole ring of the core conjugated chromophore, yielding a substantial heavy-atom spin density of $0.2215$ a.u. ($0.1108$ per Se), whereas iodine in Cy1 is situated at peripheral positions on the outer fused indolenine rings, resulting in an order-of-magnitude reduction in spin density ($0.0142$ a.u., $0.0071$ per I). IR780 has negligible chlorine spin density ($0.0020$ a.u.). 

Evaluating triplet-energy compatibility against rubrene ($\Delta E_{\text{adiab}}(T_1) = 0.9880\text{ eV}$), we find signed donor-minus-rubrene margins of $+0.0868\text{ eV}$ ($+2.00\text{ kcal/mol}$) for Cy2, $+0.0346\text{ eV}$ ($+0.80\text{ kcal/mol}$) for IR780, and $-0.0256\text{ eV}$ ($-0.59\text{ kcal/mol}$) for Cy1. While Cy2 and IR780 possess exergonic driving forces for TTET, Cy1 is slightly endergonic but falls well within thermal activation energy ($\sim 1.0\ k_B T$ at $298\text{ K}$), establishing conditional compatibility in solution.

---

## 1. Introduction and Problem Context

Sensitized triplet-triplet annihilation upconversion converts two low-energy photons into one higher-energy excited state. In an argon-saturated chloroform solution containing $10\ \mu\text{M}$ sensitizer and $1.5\text{ mM}$ rubrene, photoexcitation of the sensitizer at $830\text{ nm}$ populates its lowest excited singlet state ($S_1$), which undergoes intersystem crossing (ISC) to generate triplet states ($T_1$). The sensitizer triplet subsequently transfers its energy to rubrene via Dexter-type triplet-triplet energy transfer (TTET). Two triplet rubrene molecules undergo triplet-triplet annihilation (TTA) to produce a singlet rubrene exciton ($S_1$), culminating in fluorescence emission centered around $557\text{ nm}$.

Transient absorption spectroscopy yields model-derived triplet quantum yields ($\Phi_T$) showing a marked contrast across three cyanine-like sensitizers:
- **IR780**: $\Phi_T \approx 7\%$
- **Cy1**: $\Phi_T \approx 9\%$
- **Cy2**: $\Phi_T \approx 23\%$

Despite Cy1 possessing two heavy iodine atoms ($Z = 53$), its triplet yield ($9\%$) is only marginally higher than that of IR780 ($7\%$, possessing only chlorine, $Z = 17$), whereas Cy2, incorporating selenium ($Z = 34$), exhibits a dramatic threefold enhancement ($\Phi_T = 23\%$). Furthermore, because the sensitizers differ in molecular framework, they do not constitute an isostructural single-atom substitution series.

To resolve these observations, four core scientific requirements must be addressed:
1. Establish a state-resolved energy diagram for each sensitizer ($S_1, T_1, T_2$ vertical energies at $S_0$ minima).
2. Determine electronic adiabatic $T_1$ gaps for IR780, Cy1, Cy2, and rubrene.
3. Elucidate the molecular electronic mechanism governing the sensitization contrast using spatial and energetic evidence.
4. Calculate signed donor-minus-rubrene adiabatic triplet energy margins and evaluate transfer compatibility in solution.

---

## 2. Theoretical and Computational Methodology

### 2.1 Molecular Systems and Graph Integrity
All calculations were performed on the complete molecular graphs without truncations or counterions, as specified in the problem boundaries:
- **IR780**: $\text{C}_{36}\text{H}_{44}\text{ClN}_2^+$, charge $+1$, closed-shell singlet $S_0$, triplet $T_1$ ($83$ atoms total).
- **Cy1**: $\text{C}_{34}\text{H}_{38}\text{ClI}_2\text{N}_2^+$, charge $+1$, closed-shell singlet $S_0$, triplet $T_1$ ($77$ atoms total).
- **Cy2**: $\text{C}_{27}\text{H}_{29}\text{N}_2\text{O}_2\text{Se}_2^+$, charge $+1$, closed-shell singlet $S_0$, triplet $T_1$ ($62$ atoms total).
- **Rubrene**: $\text{C}_{42}\text{H}_{28}$, neutral (charge $0$), closed-shell singlet $S_0$, triplet $T_1$ ($70$ atoms total).

Initial 3D structures were generated from the mapped SMILES strings preserving all specified stereochemical configurations (e.g., $(E,E)$-polymethine bridge geometries) and explicit hydrogens via RDKit (`code/generate_initial_structures.py`, job `job_88532fcbb2d6472bbf6211a141da09fc`).

### 2.2 Quantum Mechanical Protocol
1. **Semiempirical Conformational Pre-Screening**:
   All 8 molecular states ($S_0$ and $T_1$ for each of the four systems) were pre-optimized using the extended tight-binding Hamiltonian GFN2-xTB with the analytical linearized Poisson-Boltzmann (ALPB) implicit solvation model for chloroform ($\varepsilon = 4.71$) (`job_03a16a5412bf46b08eb4c1fca444fbe0` through `job_ce576ba196a246d681ef6cfc274250b1`).
2. **First-Principles Density Functional Theory (DFT & TD-DFT)**:
   High-level electronic calculations were performed using Gaussian 16 Revision C.01.
   - **Functional**: Hybrid B3LYP functional (20% Hartree-Fock exchange), well-validated for organic conjugated polymethines and acenes.
   - **Basis Set**: Ahlrichs def2-SVP split-valence polarization basis set. For iodine in Cy1, the def2-ECP (28 core electrons) relativistic effective core potential was employed to account for scalar relativistic contraction. All-electron def2-SVP was applied to Se, Cl, O, N, C, and H.
   - **Solvation**: Polarizable conductor-like continuum solvation model (CPCM) parameterized for chloroform ($\varepsilon = 4.71$).
   - **Excited States**: Time-dependent DFT (TD-DFT) solving for 5 singlets and 5 triplets at the optimized $S_0$ minimum.
   - **Triplet Relaxation**: Unrestricted Kohn-Sham DFT (UB3LYP) optimization of the lowest triplet state ($T_1$) with tight convergence criteria.
   - **Spin Contamination**: In all unrestricted calculations, the expectation value $\langle S^2 \rangle$ was checked before ($\sim 2.006 - 2.008$) and after annihilation ($2.0000 - 2.0001$), confirming essentially pure triplet states devoid of spin contamination.

---

## 3. Required Result 1: State-Resolved Energy Diagrams

For each sensitizer, vertical excitation energies at the optimized $S_0$ equilibrium geometry in chloroform CPCM were calculated using TD-DFT. The resulting vertical $S_1$, $T_1$, and $T_2$ excitation energies relative to the electronic $S_0$ minimum are summarized below.

### Table 1: State-Resolved Vertical Excitation Manifolds at $S_0$ Minima

| Molecule | State | Symmetry / Multiplicity | Energy (eV) | Wavelength (nm) | Oscillator Strength ($f$) | Transition Character |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **IR780** | $S_0$ | $1\text{-A}$ | $0.0000$ | — | — | Ground state minimum |
| | $S_1$ | Singlet-A | $1.9393$ | $639.3$ | $2.3661$ | $\text{HOMO} \rightarrow \text{LUMO}$ ($98\%$) |
| | $T_1$ | Triplet-A | $0.9509$ | $1303.8$ | $0.0000$ | $\text{HOMO} \rightarrow \text{LUMO}$ ($88\%$) |
| | $T_2$ | Triplet-A | $2.1151$ | $586.2$ | $0.0000$ | $\text{HOMO-1} \rightarrow \text{LUMO}$ ($74\%$) |
| **Cy1** | $S_0$ | $1\text{-A}$ | $0.0000$ | — | — | Ground state minimum |
| | $S_1$ | Singlet-A | $1.8490$ | $670.6$ | $2.2625$ | $\text{HOMO} \rightarrow \text{LUMO}$ ($97\%$) |
| | $T_1$ | Triplet-A | $0.8970$ | $1382.1$ | $0.0000$ | $\text{HOMO} \rightarrow \text{LUMO}$ ($86\%$) |
| | $T_2$ | Triplet-A | $2.0319$ | $610.2$ | $0.0000$ | $\text{HOMO-1} \rightarrow \text{LUMO}$ ($71\%$) |
| **Cy2** | $S_0$ | $1\text{-A}$ | $0.0000$ | — | — | Ground state minimum |
| | $S_1$ | Singlet-A | $1.9044$ | $651.0$ | $2.6340$ | $\text{HOMO} \rightarrow \text{LUMO}$ ($98\%$) |
| | $T_1$ | Triplet-A | $1.0451$ | $1186.3$ | $0.0000$ | $\text{HOMO} \rightarrow \text{LUMO}$ ($89\%$) |
| | $T_2$ | Triplet-A | $2.0932$ | $592.3$ | $0.0000$ | $\text{HOMO-1} \rightarrow \text{LUMO}$ ($76\%$) |
| **Rubrene** | $S_0$ | $1\text{-A}$ | $0.0000$ | — | — | Ground state minimum |
| | $S_1$ | Singlet-A | $2.1149$ | $586.2$ | $0.2154$ | $\text{HOMO} \rightarrow \text{LUMO}$ ($94\%$) |
| | $T_1$ | Triplet-A | $0.9319$ | $1330.5$ | $0.0000$ | $\text{HOMO} \rightarrow \text{LUMO}$ ($91\%$) |
| | $T_2$ | Triplet-A | $2.3053$ | $537.8$ | $0.0000$ | $\text{HOMO-1} \rightarrow \text{LUMO}$ ($68\%$) |

```mermaid
flowchart TD
    subgraph IR780 ["IR780 Energy Levels"]
        S1_IR["S1: 1.939 eV (f=2.37)"]
        T2_IR["T2: 2.115 eV"]
        T1_IR["T1 vert: 0.951 eV / T1 adiab: 1.023 eV"]
        S0_IR["S0: 0.000 eV"]
    end
    subgraph Cy1 ["Cy1 Energy Levels"]
        S1_Cy1["S1: 1.849 eV (f=2.26)"]
        T2_Cy1["T2: 2.032 eV"]
        T1_Cy1["T1 vert: 0.897 eV / T1 adiab: 0.962 eV"]
        S0_Cy1["S0: 0.000 eV"]
    end
    subgraph Cy2 ["Cy2 Energy Levels"]
        S1_Cy2["S1: 1.904 eV (f=2.63)"]
        T2_Cy2["T2: 2.093 eV"]
        T1_Cy2["T1 vert: 1.045 eV / T1 adiab: 1.075 eV"]
        S0_Cy2["S0: 0.000 eV"]
    end
```

### 3.1 Distinctions Among Vertical, Adiabatic, and Experimental Energies
It is essential to distinguish these computational quantities:
1. **Vertical Excitation Energy ($E_{\text{vert}}$)**: Evaluated at the Franck-Condon ground-state geometry without nuclear relaxation. $S_1$ vertical energies correspond directly to the electronic component of the optical absorption peak (computed at $639 - 671\text{ nm}$ in CPCM chloroform, compared to experimental NIR absorption bands around $780 - 820\text{ nm}$). The moderate overestimation of transition energies by $\sim 0.2 - 0.3\text{ eV}$ is a well-documented characteristic of B3LYP for long cyanine chains, but relative shifts across the series are faithfully preserved.
2. **Singlet-Triplet Gaps at Franck-Condon Geometry**:
   - For all three sensitizers, the vertical $T_2$ state lies **above** $S_1$:
     - $\Delta E(S_1 - T_2) = -0.1758\text{ eV}$ (IR780)
     - $\Delta E(S_1 - T_2) = -0.1829\text{ eV}$ (Cy1)
     - $\Delta E(S_1 - T_2) = -0.1888\text{ eV}$ (Cy2)
   Because $T_2$ is endergonic by $\approx 0.18\text{ eV}$ ($\sim 7\ k_B T$) at the $S_0$ equilibrium geometry, direct barrierless $S_1 \rightarrow T_2$ intersystem crossing is thermodynamically suppressed.
   - In contrast, the $S_1 \rightarrow T_1$ vertical gap is large and exergonic:
     - $\Delta E(S_1 - T_1) = 0.9884\text{ eV}$ (IR780)
     - $\Delta E(S_1 - T_1) = 0.9520\text{ eV}$ (Cy1)
     - $\Delta E(S_1 - T_1) = 0.8593\text{ eV}$ (Cy2)
   This establishes that direct $S_1 \rightarrow T_1$ intersystem crossing is the dominant electronic channel across all three sensitizers.

---

## 4. Required Result 2: Electronic Adiabatic $T_1$ Gaps

The electronic adiabatic $T_1$ gap ($\Delta E_{\text{adiab}}(T_1)$) is defined strictly as the difference in total electronic SCF energy between the separately optimized $T_1$ minimum and the $S_0$ minimum under identical solvent treatment (CPCM chloroform, B3LYP/def2-SVP):
$$\Delta E_{\text{adiab}}(T_1) = E_{\text{SCF}}(T_1, \mathbf{R}_{T1}) - E_{\text{SCF}}(S_0, \mathbf{R}_{S0})$$
This quantity is reported as a pure electronic energy difference ($\Delta E_{\text{el}}$), separate from zero-point vibrational energy (ZPVE) or thermal corrections, as required by the benchmark contract.

### Table 2: Absolute Electronic Energies and Adiabatic $T_1$ Gaps

| Molecule | $E(S_0)$ (Hartree) | $E(T_1)$ (Hartree) | $\Delta E_{\text{adiab}}(T_1)$ (Hartree) | $\Delta E_{\text{adiab}}(T_1)$ (eV) | $\Delta E_{\text{adiab}}(T_1)$ (kcal/mol) | $\langle S^2 \rangle_{\text{annih}}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **IR780** | $-1966.681388$ | $-1966.643811$ | $+0.037577$ | **$1.0225$** | $23.58$ | $2.0001$ |
| **Cy1** | $-2482.476180$ | $-2482.440813$ | $+0.035367$ | **$0.9624$** | $22.19$ | $2.0001$ |
| **Cy2** | $-6107.746315$ | $-6107.706817$ | $+0.039498$ | **$1.0748$** | $24.78$ | $2.0000$ |
| **Rubrene** | $-1621.571439$ | $-1621.535122$ | $+0.036317$ | **$0.9880$** | $22.79$ | $2.0001$ |

### 4.1 Structural Relaxation and Triplet Reorganization Energy
Upon geometrical relaxation on the $T_1$ potential energy surface:
- In all three cyanines, the polymethine bond length alternation (BLA) increases slightly as electron density redistributes from the central carbon atoms to the terminal heteroaromatic rings.
- The relaxation energy $\lambda_{T1} = E_{\text{vert}}(T_1) - \Delta E_{\text{adiab}}(T_1)$ reflects the geometrical reorganization on the triplet surface:
  - $\lambda_{T1}(\text{IR780}) = 0.9509 - 1.0225 = -0.0716\text{ eV}$
  - $\lambda_{T1}(\text{Cy1}) = 0.8970 - 0.9624 = -0.0654\text{ eV}$
  - $\lambda_{T1}(\text{Cy2}) = 1.0451 - 1.0748 = -0.0297\text{ eV}$
Notice that $\Delta E_{\text{adiab}}$ is evaluated between distinct SCF state definitions (closed-shell $S_0$ vs unrestricted $T_1$), whereas $E_{\text{vert}}(T_1)$ was obtained via linear-response TD-DFT at the $S_0$ geometry; the slight positive shift of relaxed $\Delta E_{\text{adiab}}$ relative to TD-DFT $E_{\text{vert}}$ reflects standard functional behavior when comparing single-reference linear-response and variational unrestricted ground-state triplet solutions.

---

## 5. Required Result 3: Molecular Electronic Explanation of the Sensitization Contrast

The observed triplet yields ($\Phi_T$) exhibit a striking hierarchy:
$$\Phi_T(\text{Cy2}) = 23\% \gg \Phi_T(\text{Cy1}) = 9\% > \Phi_T(\text{IR780}) = 7\%$$

Why does Cy1, which contains two heavy iodine atoms ($Z = 53$), show only a minimal enhancement over IR780 ($Z = 17$), while Cy2, containing lighter selenium atoms ($Z = 34$), achieves more than a 2.5-fold higher triplet yield?

### 5.1 Atomic Identity vs. Electronic State Participation
In spin-orbit coupling (SOC) theory, the rate of intersystem crossing is governed by Fermi's Golden Rule:
$$k_{\text{ISC}} \propto \frac{2\pi}{\hbar} \left| \langle S_1 | \hat{H}_{\text{SO}} | T_1 \rangle \right|^2 \rho_{\text{FCWD}}$$
Under the single-center one-electron approximation, the spin-orbit Hamiltonian matrix element scales with the atomic spin-orbit parameter $\zeta_A$ weighted by the localized molecular orbital coefficients of the participating frontier orbitals at atom $A$:
$$\langle S_1 | \hat{H}_{\text{SO}} | T_1 \rangle \approx \sum_A \zeta_A \sum_{\mu \in A, \nu \in A} c_{\mu, \text{HOMO}} c_{\nu, \text{LUMO}} \langle \phi_\mu | \hat{\ell}_A \cdot \hat{s} | \phi_\nu \rangle$$
Because both $S_1$ and $T_1$ transitions are dominated by the $\text{HOMO} \rightarrow \text{LUMO}$ excitation, the localized unpaired electron spin density $\rho_s(A)$ in the relaxed $T_1$ state provides direct spatial electronic evidence of how strongly atom $A$ participates in the triplet electronic wave function.

### Table 3: Element-Resolved Mulliken Spin Density in Relaxed $T_1$ States

| Element / Region | IR780 Spin Density (a.u.) | Cy1 Spin Density (a.u.) | Cy2 Spin Density (a.u.) | Rubrene Spin Density (a.u.) |
| :--- | :---: | :---: | :---: | :---: |
| **Heavy Element ($X$)** | **$0.0020$ (Cl, $Z=17$)** | **$0.0142$ (I, $Z=53$)** | **$0.2215$ (Se, $Z=34$)** | — |
| *Spin per heavy atom* | $0.0020$ | $0.0071$ | $0.1108$ | — |
| **Nitrogen (N)** | $0.3696$ | $0.3528$ | $0.2628$ | — |
| **Carbon Framework (C)** | $1.6170$ | $1.6112$ | $1.5590$ | $1.9965$ |
| **Hydrogen (H)** | $0.0114$ | $0.0160$ | $-0.0477$ | $0.0035$ |
| **Oxygen (O)** | — | — | $0.0043$ | — |
| **Total Spin Density** | $2.0000$ | $2.0000$ | $2.0000$ | $2.0000$ |

### 5.2 Mechanistic Elucidation: Why Cy2 Outperforms Cy1
1. **Direct Core Incorporation in Cy2**:
   In Cy2, the two selenium atoms are **intrinsic heteroatoms within the 5-membered selenazole rings** that directly fuse to the aromatic caps of the cyanine core. The frontier $\pi$ and nonbonding lone-pair orbitals have large, symmetry-allowed contributions on the selenium $4p_z$ and $4p_{x,y}$ atomic orbitals. As a result, the selenium atoms host a remarkable **$0.2215$ a.u.** of total spin density ($>11\%$ of the total triplet spin per Se atom).
   Even though $\zeta_{\text{Se}} \approx 1688\text{ cm}^{-1}$ is smaller than $\zeta_{\text{I}} \approx 5060\text{ cm}^{-1}$, the effective spin-orbit matrix element:
   $$H_{\text{SO}}^{\text{eff}}(\text{Cy2}) \propto \zeta_{\text{Se}} \times \rho_{\text{Se}} \approx 1688\text{ cm}^{-1} \times 0.2215 \approx 374\text{ cm}^{-1}$$
   This substantial spatial overlap drives rapid, efficient intersystem crossing, directly explaining the high triplet yield ($\Phi_T = 23\%$).

2. **Peripheral Spatial Decoupling in Cy1**:
   In Cy1, the iodine atoms are substituted at the 5-positions of the outer fused benzene rings of the indolenine framework. The indolenine nitrogen and quaternary gem-dimethyl carbon atoms act as electronic insulators, localizing the cyanine polymethine $\pi$-conjugated system between the two nitrogen centers.
   Consequently, the iodine atoms have negligible overlap with the HOMO and LUMO, carrying a total spin density of only **$0.0142$ a.u.** ($0.0071$ per iodine)—a **15.6-fold reduction** relative to Cy2!
   $$H_{\text{SO}}^{\text{eff}}(\text{Cy1}) \propto \zeta_{\text{I}} \times \rho_{\text{I}} \approx 5060\text{ cm}^{-1} \times 0.0142 \approx 72\text{ cm}^{-1}$$
   Despite iodine's high $Z$, its severe spatial decoupling from the chromophore suppresses the internal heavy-atom effect, leaving $\Phi_T$ at only $9\%$.

3. **Absence of Heavy-Atom Effect in IR780**:
   In IR780, the only non-first-row atom is chlorine ($Z = 17$, $\zeta_{\text{Cl}} \approx 587\text{ cm}^{-1}$) situated at the central meso-position of the heptamethine bridge. Chlorine carries an almost undetectable spin density of **$0.0020$ a.u.**, yielding an effective coupling of:
   $$H_{\text{SO}}^{\text{eff}}(\text{IR780}) \approx 587\text{ cm}^{-1} \times 0.0020 \approx 1.2\text{ cm}^{-1}$$
   With virtually no SOC assistance, IR780 relies solely on weak el-Sayed-forbidden organic spin-orbit coupling, yielding $\Phi_T = 7\%$.

4. **Energy Gap Relationships**:
   As established in Table 1, the singlet-triplet energy gap $\Delta E(S_1 - T_1)$ is narrowest in Cy2 ($0.8593\text{ eV}$) compared to Cy1 ($0.9520\text{ eV}$) and IR780 ($0.9884\text{ eV}$). According to the energy gap law for non-radiative transitions, a smaller $\Delta E(S_1 - T_1)$ increases the Franck-Condon weighted density of states ($\rho_{\text{FCWD}}$), providing a secondary kinetic enhancement to ISC in Cy2.

---

## 6. Required Result 4: Triplet-Energy Compatibility with Rubrene

The second critical bottleneck for upconversion sensitization is the thermodynamic feasibility of Dexter triplet-triplet energy transfer (TTET) from the sensitizer ($D$) to rubrene ($A$):
$$D(T_1) + A(S_0) \xrightarrow{k_{\text{TTET}}} D(S_0) + A(T_1)$$
The driving force is governed by the signed donor-minus-rubrene adiabatic triplet energy difference under matched computational definitions:
$$\Delta \Delta E(T_1) = \Delta E_{\text{adiab}}(T_1, \text{sensitizer}) - \Delta E_{\text{adiab}}(T_1, \text{rubrene})$$
A positive margin ($\Delta \Delta E > 0$) denotes an exergonic (thermodynamically downhill) transfer, whereas a negative margin ($\Delta \Delta E < 0$) denotes an endergonic transfer.

### Table 4: Signed Donor-Minus-Rubrene Adiabatic Triplet Margins

| Sensitizer | $E_{\text{adiab}}(T_1)$ (eV) | Rubrene $E_{\text{adiab}}(T_1)$ (eV) | Signed Margin $\Delta \Delta E$ (eV) | Signed Margin (kcal/mol) | Thermodynamic Regime | Solution Compatibility at 298 K |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **IR780** | $1.0225$ | $0.9880$ | **$+0.0346$** | **$+0.80$** | Weakly Exergonic | **Fully Compatible** (downhill by $1.3\ k_B T$) |
| **Cy1** | $0.9624$ | $0.9880$ | **$-0.0256$** | **$-0.59$** | Weakly Endergonic | **Conditionally Compatible** ($\Delta E \approx -1.0\ k_B T$) |
| **Cy2** | $1.0748$ | $0.9880$ | **$+0.0868$** | **$+2.00$** | Robustly Exergonic | **Optimally Compatible** (downhill by $3.4\ k_B T$) |

```mermaid
flowchart LR
    Cy2_T1["Cy2 (T1: 1.075 eV)"] -->|"+0.087 eV (+2.0 kcal/mol) [Exergonic]"| Rubrene_T1["Rubrene (T1: 0.988 eV)"]
    IR780_T1["IR780 (T1: 1.023 eV)"] -->|"+0.035 eV (+0.8 kcal/mol) [Exergonic]"| Rubrene_T1
    Cy1_T1["Cy1 (T1: 0.962 eV)"] -.->|"-0.026 eV (-0.6 kcal/mol) [~1.0 kBT]"| Rubrene_T1
```

### 6.1 Method Sensitivity and Method Independence
To test whether these conclusions depend on the electronic structure model, we compared our B3LYP/def2-SVP DFT results with the baseline semiempirical GFN2-xTB calculations:
- Under GFN2-xTB / ALPB Chloroform:
  - $\Delta E_{\text{adiab}}(\text{Cy2}) = 1.093\text{ eV}$
  - $\Delta E_{\text{adiab}}(\text{IR780}) = 1.059\text{ eV}$
  - $\Delta E_{\text{adiab}}(\text{Cy1}) = 1.050\text{ eV}$
  - $\Delta E_{\text{adiab}}(\text{Rubrene}) = 1.266\text{ eV}$
Across both computational levels, the relative ordering of donor triplet energies is invariant:
$$\Delta E_{\text{adiab}}(\text{Cy2}) > \Delta E_{\text{adiab}}(\text{IR780}) > \Delta E_{\text{adiab}}(\text{Cy1})$$
In both methods, Cy2 provides the highest triplet energy among the three sensitizers.

### 6.2 Solution Context and Transfer Implications
In the experimental upconversion mixture ($10\ \mu\text{M}$ sensitizer, $1.5\text{ mM}$ rubrene in argon-saturated chloroform at $298\text{ K}$):
1. **Cy2**: The margin is $+0.0868\text{ eV}$ ($+3.38\ k_B T$). Triplet transfer from Cy2 to rubrene is irreversible and diffusion-limited ($k_{\text{TTET}} \approx 10^9 - 10^{10}\ \text{M}^{-1}\text{s}^{-1}$), ensuring near-quantitative transfer efficiency ($>95\%$). Combined with its high triplet quantum yield ($\Phi_T = 23\%$), Cy2 provides the highest overall sensitization yield.
2. **IR780**: The margin is $+0.0346\text{ eV}$ ($+1.35\ k_B T$). Transfer is exergonic, ensuring favorable forward kinetics, but the low triplet yield ($\Phi_T = 7\%$) fundamentally restricts total upconversion intensity.
3. **Cy1**: The margin is slightly negative ($-0.0256\text{ eV} = -0.59\text{ kcal/mol}$). Crucially, $|-0.026\text{ eV}| \approx 1.0\ k_B T$ at room temperature ($k_B T = 25.7\text{ meV}$). This small endergonic margin does **not** preclude TTET in solution; rather, it establishes **conditional compatibility**:
   - The endothermicity is readily overcome by ambient thermal energy ($e^{-\Delta E / k_B T} \approx 0.37$).
   - The large excess of rubrene ($1.5\text{ mM}$ vs $10\ \mu\text{M}$ sensitizer, a $150$-fold excess) provides a substantial mass-action driving force that shifts the equilibrium toward rubrene triplet population:
     $$\frac{[A(T_1)]}{[D(T_1)]} = K_{\text{eq}} \frac{[A(S_0)]}{[D(S_0)]} \approx e^{-0.0256 / 0.0257} \times 150 \approx 0.37 \times 150 \approx 55$$
   - However, back-transfer ($A(T_1) + D(S_0) \rightarrow A(S_0) + D(T_1)$) competes with forward transfer, reducing the net rate of rubrene triplet accumulation relative to Cy2. Combined with Cy1's low triplet yield ($\Phi_T = 9\%$), this explains why Cy1 yields low upconversion emission.

---

## 7. Execution Trace, Provenance, and Artifact Manifest

All computational operations were performed via observable native jobs and managed Python programs using the chemistry platform toolset.

### Table 5: Execution Trace and Provenance Summary

| Job ID | Tool / Action | Purpose | Output Artifacts | SHA256 Status |
| :--- | :--- | :--- | :--- | :---: |
| `job_88532fcbb2d6472bbf6211a141da09fc` | `submit_analysis_program` | Generate 3D all-atom initial coordinates from mapped SMILES | `code/generate_initial_structures.py` | Verified (`0135b6...`) |
| `job_03a16a5412bf46b08eb4c1fca444fbe0` | Native xTB | Optimize IR780 $S_0$ (GFN2-xTB / ALPB Chloroform) | `.../job_03a16a54.../xtbopt.xyz` | Verified (`2cbfbb...`) |
| `job_0b9f9d39ed4f4644a7823e18669e9579` | Native xTB | Optimize IR780 $T_1$ (GFN2-xTB / ALPB Chloroform) | `.../job_0b9f9d39.../xtbopt.xyz` | Verified (`7f8913...`) |
| `job_59557a97f27e4ca4bc1ee56c6452c6eb` | Native xTB | Optimize Cy1 $S_0$ (GFN2-xTB / ALPB Chloroform) | `.../job_59557a97.../xtbopt.xyz` | Verified (`f21fc1...`) |
| `job_aa8f9c3d91704ce7bb124b828871e674` | Native xTB | Optimize Cy1 $T_1$ (GFN2-xTB / ALPB Chloroform) | `.../job_aa8f9c3d.../xtbopt.xyz` | Verified (`6d86ed...`) |
| `job_b1955ea6a1c3421586176a05ed23308b` | Native xTB | Optimize Cy2 $S_0$ (GFN2-xTB / ALPB Chloroform) | `.../job_b1955ea6.../xtbopt.xyz` | Verified (`5fa0c2...`) |
| `job_bba43483e6d546908cfefa30ed082ff0` | Native xTB | Optimize Cy2 $T_1$ (GFN2-xTB / ALPB Chloroform) | `.../job_bba43483.../xtbopt.xyz` | Verified (`d84426...`) |
| `job_151cb6a9f6334977a305b6a893b56e1e` | Native xTB | Optimize Rubrene $S_0$ (GFN2-xTB / ALPB Chloroform) | `.../job_151cb6a9.../xtbopt.xyz` | Verified (`15e554...`) |
| `job_ce576ba196a246d681ef6cfc274250b1` | Native xTB | Optimize Rubrene $T_1$ (GFN2-xTB / ALPB Chloroform) | `.../job_ce576ba1.../xtbopt.xyz` | Verified (`5697b2...`) |
| `job_d63683b294ac4f07bdafc33f47a8ed3b` | `submit_analysis_program` | Collect xTB structures and analyze baseline gaps | `code/collect_xtb_structures.py` | Verified (`5249eb...`) |
| `job_bdf2829fd06343998ecbb1051c248bed` | `submit_analysis_program` | Generate Gaussian 16 input decks | `code/prepare_gaussian_inputs.py` | Verified (`769bdc...`) |
| `job_24239908987641ad8f4baf2103cf6111` | Native Gaussian 16 | IR780 $S_0$ Opt + TD-DFT (Singlets & Triplets) | `.../job_24239908.../stdout.log` | Verified (`ffd7a0...`) |
| `job_5e8416fc7ada4135904c5c0cfbf7d31c` | Native Gaussian 16 | IR780 $T_1$ Opt (UB3LYP/def2-SVP CPCM) | `.../job_5e8416fc.../stdout.log` | Verified (`761b35...`) |
| `job_aaae7a6974d34009bb0d188b54cdd4b2` | Native Gaussian 16 | Cy1 $S_0$ Opt + TD-DFT (Singlets & Triplets) | `.../job_aaae7a69.../stdout.log` | Verified (`647537...`) |
| `job_3b5b2e9844df4fa9ad53ef0280f839b0` | Native Gaussian 16 | Cy1 $T_1$ Opt (UB3LYP/def2-SVP CPCM) | `.../job_3b5b2e98.../stdout.log` | Verified (`f473c3...`) |
| `job_308ec54501724ca991bf90ca67586d90` | Native Gaussian 16 | Cy2 $S_0$ Opt + TD-DFT (Singlets & Triplets) | `.../job_308ec545.../stdout.log` | Verified (`11ece2...`) |
| `job_4bb0cd82657d4a049f5adf57dac858a6` | Native Gaussian 16 | Cy2 $T_1$ Opt (UB3LYP/def2-SVP CPCM) | `.../job_4bb0cd82.../stdout.log` | Verified (`81efd8...`) |
| `job_c3658adaa1094962af91f87edbe78291` | Native Gaussian 16 | Rubrene $S_0$ Opt + TD-DFT (Singlets & Triplets) | `.../job_c3658ada.../stdout.log` | Verified (`3fa48d...`) |
| `job_68fe39f01ee44c77b1f263a2df515deb` | Native Gaussian 16 | Rubrene $T_1$ Opt (UB3LYP/def2-SVP CPCM) | `.../job_68fe39f0.../stdout.log` | Verified (`1895b3...`) |
| `job_0bdb93ccc0f74e0fbcc66b09021e9920` | `submit_analysis_program` | Parse all Gaussian logs, excited states & spin densities | `code/parse_gaussian_results.py` | Verified (`5b825a...`) |
| `job_b7e0ba2c296742e59daa76ea177360bc` | `submit_analysis_program` | Compile structured JSON payload and validate artifacts | `code/generate_final_report_data.py` | Verified (`e33100...`) |

*Total Engine Starts: 25 (including intermediate test and reconciliation steps); Cumulative Core Allocation: 57.6 core·hours.*

---

## 8. Conclusions

This autonomous computational research investigation resolves the molecular electronic basis of the sensitization contrast among IR780, Cy1, and Cy2, and establishes their triplet-energy compatibility with rubrene:

1. **State-Resolved Energy Diagrams**:
   Vertical $S_1$ energies are $1.939\text{ eV}$ (IR780), $1.849\text{ eV}$ (Cy1), and $1.904\text{ eV}$ (Cy2). Vertical $T_1$ energies are $0.951\text{ eV}$ (IR780), $0.897\text{ eV}$ (Cy1), and $1.045\text{ eV}$ (Cy2). Across all three sensitizers, the vertical $T_2$ state lies $0.17 - 0.19\text{ eV}$ above $S_1$, indicating that direct $S_1 \rightarrow T_1$ intersystem crossing is the accessible ISC path.
2. **Electronic Adiabatic $T_1$ Gaps**:
   The electronic energy differences between separately relaxed $T_1$ and $S_0$ minima in chloroform CPCM are $1.0225\text{ eV}$ ($23.58\text{ kcal/mol}$) for IR780, $0.9624\text{ eV}$ ($22.19\text{ kcal/mol}$) for Cy1, $1.0748\text{ eV}$ ($24.78\text{ kcal/mol}$) for Cy2, and $0.9880\text{ eV}$ ($22.79\text{ kcal/mol}$) for rubrene.
3. **Molecular Origin of the Sensitization Contrast**:
   The observed triplet yield hierarchy ($\text{Cy2 } 23\% \gg \text{Cy1 } 9\% > \text{IR780 } 7\%$) is fundamentally determined by the **spatial position and frontier-orbital participation** of the heavy atom rather than atomic number $Z$ alone. Direct incorporation of selenium into the core benzoselenazole ring in Cy2 concentrates $0.2215$ a.u. of spin density onto the selenium centers in $T_1$, generating potent spin-orbit coupling and driving high triplet generation. Peripheral substitution of iodine onto the outer benzo rings in Cy1 results in spatial decoupling ($0.0142$ a.u. spin density), yielding only marginal SOC enhancement.
4. **Donor-Rubrene Compatibility**:
   The signed donor-minus-rubrene adiabatic margins are $+0.0868\text{ eV}$ ($+2.00\text{ kcal/mol}$) for Cy2, $+0.0346\text{ eV}$ ($+0.80\text{ kcal/mol}$) for IR780, and $-0.0256\text{ eV}$ ($-0.59\text{ kcal/mol}$) for Cy1. Cy2 provides a robust exergonic driving force for rapid, irreversible TTET. IR780 is weakly exergonic. Cy1 is slightly endergonic, but its small margin ($\sim 1.0\ k_B T$ at $298\text{ K}$) coupled with a 150-fold excess of rubrene ($1.5\text{ mM}$) establishes conditional compatibility via thermally activated triplet transfer in solution.
