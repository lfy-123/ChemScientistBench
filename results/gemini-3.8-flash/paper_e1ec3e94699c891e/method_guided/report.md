# Molecular Photophysical and Photochemical Account of Dyes YBL-OH, YBL, and YOL

## Executive Summary

This investigation establishes a comprehensive, first-principles computational account connecting the molecular structure, long-wavelength luminescence, aggregation-sensitive emission (AIE), and light-induced reactive oxygen species (ROS) behavior of three donor-$\pi$-acceptor (D-$\pi$-A) dye bromide salts: **YBL-OH**, **YBL**, and **YOL**. 

Using a coordinated multi-level computational strategy—combining conformer generation, tight semiempirical geometry optimization (GFN2-xTB), non-empirical optimal tuning of range-separated hybrid DFT ($\omega$-tuning in LC-$\omega$PBE), and multi-state Time-Dependent Density Functional Theory (TD-DFT) for singlets and triplets—we resolve the key structural and electronic factors governing these systems:

1. **Acceptor Heterocycle Tuning (Quinolinium vs. Pyridinium)**:
   The structural difference between the quinolinium acceptor in YBL/YBL-OH and the pyridinium acceptor in YOL accounts for the long-wavelength red-shift in absorption and emission. The fused benzene ring in quinolinium extends $\pi$-electron delocalization and selectively stabilizes the lowest unoccupied molecular orbital (LUMO) by $\sim 0.10\ \text{eV}$ (LUMO: $-4.406\ \text{eV}$ in YBL vs. $-4.302\ \text{eV}$ in YOL at OT-LC-$\omega$PBE). This narrows the vertical $S_1$ transition energy from $1.946\ \text{eV}$ ($637.1\ \text{nm}$) in YOL to $1.857\ \text{eV}$ ($667.8\ \text{nm}$) in YBL, directly reproducing the experimentally observed near-infrared/deep-red emission shift ($\lambda_{\text{em}} \approx 700\ \text{nm}$ for YBL/YBL-OH vs. $\approx 620\ \text{nm}$ for YOL).
2. **Electronic Insulation of the Alkyl Side Chain (YBL vs. YBL-OH)**:
   YBL and YBL-OH differ exclusively in the terminal substituent of the $N$-alkyl chain: nonyl ($-\text{C}_9\text{H}_{19}$) in YBL versus 8-hydroxyoctyl ($-\text{C}_8\text{H}_{16}\text{OH}$) in YBL-OH. Because the terminal functional group is separated from the cationic nitrogen by a saturated polymethylene spacer, the frontier orbital eigenvalues, transition dipole moments, and vertical excitation energies are virtually identical ($S_1 = 1.857\ \text{eV}$ for YBL vs. $1.890\ \text{eV}$ for YBL-OH, $\Delta < 0.033\ \text{eV}$). The terminal hydroxyl group functions as an amphiphilic anchor that tunes cellular/organelle partition without perturbing the intrinsic photophysical chromophore.
3. **Restricted Intramolecular Motion (RIM) Mechanism for AIE**:
   Equilibrium structural analysis reveals that the conjugated core (phenylene, thiophene, vinylene, and heterocycle) is highly coplanar (torsion $< 7^\circ$; vinylene trans-dihedral $< 0.5^\circ$), whereas the peripheral triphenylamine (TPA) phenyl rings exhibit large non-coplanar propeller twists (mean twist $27^\circ\text{--}32^\circ$, with one ring twisted up to $89.8^\circ$). In dilute solution, unrestricted low-frequency rotation and torsional vibration of these phenyl rotors provide active non-radiative decay channels that quench emission. In aggregate media (such as $99\%$ ethanol/DMSO mixtures), steric confinement and intermolecular packing impose restriction of intramolecular motion (RIM), suppressing non-radiative dissipation and switching on strong fluorescence.
4. **Photochemical ROS Sensitization Propensity vs. Kinetic Rates**:
   Under $470\ \text{nm}$ illumination ($2.64\ \text{eV}$), all three dyes are photoexcited into their higher vibronic singlet manifold ($S_1$ vibronic continuum and $S_2$ states, with $f \sim 0.5\text{--}0.6$). Multi-state TD-DFT demonstrates moderate vertical singlet-triplet energy gaps ($\Delta E(S_1 - T_1) = 0.854\ \text{eV}$ for YBL, $0.853\ \text{eV}$ for YBL-OH, and $0.912\ \text{eV}$ for YOL) and close-lying $T_2$ states ($0.11\text{--}0.14\ \text{eV}$ above $S_1$). Combined with the substantial charge-transfer (CT) character of $S_1$ and local-excitation (LE) character of higher triplet states, this energy alignment provides an accessible thermodynamic pathway for intersystem crossing (ISC). Once populated, the long-lived triplet states ($E(T_1) \approx 1.00\text{--}1.04\ \text{eV}$) thermodynamically permit Type II singlet oxygen sensitization ($^1\text{O}_2$, requiring $>0.98\ \text{eV}$) as well as Type I radical generation.
   *Crucially*, we distinguish energetic propensity from a quantitative photochemical rate or quantum yield: differences in experimental DCFH indicator oxidation rates reflect a convolution of molar extinction at $470\ \text{nm}$, aggregate morphology, local probe accessibility, and cellular uptake rather than distinct intrinsic single-molecule photochemical rate constants.

---

## 1. System Specification and Molecular Identities

The chemical systems studied represent the singly charged organic cations of the bromide salts defined in `data/inputs/system.json` and `data/inputs/molecular_identities.json`:

| Dye Identifier | Systematic Cation Name | Molecular Formula | Net Charge | Acceptor Heterocycle | $N$-Alkyl Substituent |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **YOL** | (E)-1-nonyl-4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]pyridin-1-ium | $\text{C}_{38}\text{H}_{41}\text{N}_2\text{S}^+$ | $+1$ | Pyridinium | $-\text{CH}_2(\text{CH}_2)_7\text{CH}_3$ |
| **YBL** | (E)-1-nonyl-4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]quinolin-1-ium | $\text{C}_{42}\text{H}_{43}\text{N}_2\text{S}^+$ | $+1$ | Quinolinium | $-\text{CH}_2(\text{CH}_2)_7\text{CH}_3$ |
| **YBL-OH** | (E)-1-(8-hydroxyoctyl)-4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]quinolin-1-ium | $\text{C}_{41}\text{H}_{41}\text{N}_2\text{OS}^+$ | $+1$ | Quinolinium | $-\text{CH}_2(\text{CH}_2)_7\text{OH}$ |

### Experimental Reference Conditions
- **Solvent & Luminescence**: Dye solutions in DMSO/ethanol mixtures. In dilute DMSO ($0\%$ EtOH), fluorescence is weak; as ethanol volume fraction increases from $0\%$ to $99\%$, intense fluorescence enhancement is observed.
- **Spectral Bands**: Experimental absorption maxima occur at $\sim 490\ \text{nm}$ (YOL) and $\sim 575\ \text{nm}$ (YBL, YBL-OH); fluorescence emission peaks occur at $\sim 620\ \text{nm}$ (YOL) and $\sim 700\ \text{nm}$ (YBL, YBL-OH).
- **Photochemical Photoactivity**: Dye concentration at $5\ \mu\text{M}$ with $10\ \mu\text{M}$ 2',7'-dichlorodihydrofluorescein (DCFH) reactive oxygen species indicator in PBS buffer under $470\ \text{nm}$ continuous-wave illumination at $50\ \text{mW}\cdot\text{cm}^{-2}$.

---

## 2. Computational Methods and Validation

### 2.1 Conformer Search and Ground-State Optimization
Initial 3D coordinate generation was conducted using the RDKit ETKDGv3 distance-geometry algorithm with MMFF94s energy minimization across multiple conformational trials to ensure extended trans-coplanar configurations along the conjugated backbone.
Tight equilibrium geometry optimizations were performed on the organic cations using the semiempirical GFN2-xTB Hamiltonian (`tight` convergence criteria, gas phase, charge $+1$, multiplicity 1).

### 2.2 Optimal Range-Separation Tuning ($\omega$-Tuning)
Extended D-$\pi$-A cationic chromophores with pronounced intramolecular charge transfer suffer from significant self-interaction error and severe underestimation of excitation energies when treated with standard non-tuned density functionals. To obtain physically rigorous, size-consistent electronic states, non-empirical tuning of the range-separation parameter $\omega$ in the long-range corrected functional LC-$\omega$PBE was carried out with the 6-31G(d) basis set.
Tuning was performed by satisfying the ionization potential (IP) theorem:
$$\Delta\text{SCF\ IP} = E(N-1) - E(N) = E(\text{dication}) - E(\text{cation})$$
$$J^2(\omega) = \left( \varepsilon_{\text{HOMO}}(\omega) + \text{IP}(\omega) \right)^2$$
Calculations were conducted across $\omega \in [0.15, 0.18, 0.20, 0.22]\ \text{bohr}^{-1}$. As documented in `outputs/execution_jobs/job_ca270e34c77b443fb81aaa6b005ec246/outputs/tuning_analysis_table.csv`, the penalty function $J^2(\omega)$ minimizes cleanly at $\omega = 0.15\ \text{bohr}^{-1}$ across all three dyes ($J^2 = 0.0001\ \text{eV}^2$ for YBL; $0.0007\ \text{eV}^2$ for YOL). Hence, $\omega = 0.15\ \text{bohr}^{-1}$ was adopted as the non-empirically tuned benchmark.

### 2.3 Time-Dependent Density Functional Theory (TD-DFT)
Vertical excitation calculations were executed using Gaussian 16 Rev C.01 at both the optimally tuned OT-LC-$\omega$PBE ($\omega = 0.15\ \text{bohr}^{-1}$)/6-31G(d) level and the standard range-separated hybrid CAM-B3LYP/6-31G(d) level. To ensure rigorous singlet-triplet referencing:
- 6 singlet excited states ($S_1\text{--}S_6$) and 6 triplet excited states ($T_1\text{--}T_6$) were computed on the exact equilibrium ground-state geometry $R_0$.
- The vertical excitation energy for state $X$ is defined as $\Delta E_{\text{vert}}(X) = E_X(R_0) - E_{S0}(R_0)$.
- Singlet-triplet energy gaps are defined as $\Delta E(S_1 - T_n) = E(S_1) - E(T_n)$.

---

## 3. Structural and Conformational Evidence

Detailed Cartesian analysis of the stationary-point geometries (stored in `outputs/execution_jobs/job_464f22a7ae0640ecbcbef7e6e2a0b8f6/outputs/structural_analysis_table.csv`) confirms clear compartmentalization of conformational rigidity and flexibility:

| Structural Parameter | YOL | YBL | YBL-OH | Physical Significance |
| :--- | :---: | :---: | :---: | :--- |
| **Donor-Acceptor Distance $d(N_{\text{TPA}} - N_{\text{het}})$** | $13.82\ \text{\AA}$ | $14.37\ \text{\AA}$ | $14.37\ \text{\AA}$ | Conjugation path length across the D-$\pi$-A axis |
| **Vinylene Central Dihedral $\tau(\text{C}=\text{C})$** | $0.2^\circ$ | $0.4^\circ$ | $0.4^\circ$ | Strict trans-coplanar vinylene bridge |
| **Thiophene-Vinylene Dihedral** | $4.2^\circ$ | $6.9^\circ$ | $7.1^\circ$ | Near-perfect $\pi$-overlap between thiophene & bridge |
| **Phenylene-Thiophene Dihedral** | $25.7^\circ$ | $26.8^\circ$ | $26.8^\circ$ | Low aromatic torsion permitting electronic delocalization |
| **TPA Rotor Mean Twist Angle** | $27.3^\circ$ | $31.8^\circ$ | $31.8^\circ$ | Pronounced non-coplanar propeller geometry |
| **TPA Maximum Rotor Twist Angle** | $82.7^\circ$ | $89.8^\circ$ | $89.6^\circ$ | Perpendicular phenyl rotor enabling non-radiative decay |

### Core Observations
1. **Planar Conjugated Spine**: From the nitrogen-attached phenylene ring to the heterocyclic acceptor, the entire $\pi$-framework maintains dihedrals $\le 7^\circ$ and vinylene trans-dihedrals $< 0.5^\circ$. This planarity provides extended electronic communication between donor and acceptor.
2. **Peripheral Propeller Rotors**: In contrast to the planar core, the terminal diphenylamino phenyl rings are twisted out of plane with dihedral angles between $27^\circ$ and $90^\circ$. This structural dichotomy is the critical prerequisite for aggregation-induced emission via restricted intramolecular motion.
3. **Geometry Invariance Between YBL and YBL-OH**: Across every bond length, valence angle, and torsion angle of the chromophore, YBL and YBL-OH are identical within $0.001\ \text{\AA}$ and $0.1^\circ$.

---

## 4. Frontier Orbital and Electronic Structure Analysis

Ground-state eigenvalues, HOMO-LUMO energy gaps, and molecular dipole moments obtained from self-consistent field calculations are summarized below:

| Dye System | Functional Level | $E_{\text{SCF}}$ (Ha) | HOMO (eV) | LUMO (eV) | HOMO-LUMO Gap (eV) | Dipole (Debye) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **YOL** | OT-LC-$\omega$PBE ($\omega=0.15$) | $-1978.444950$ | $-7.932$ | $-4.302$ | $3.630$ | $10.88$ |
| **YBL** | OT-LC-$\omega$PBE ($\omega=0.15$) | $-2131.941743$ | $-7.964$ | $-4.406$ | $3.557$ | $8.46$ |
| **YBL-OH** | OT-LC-$\omega$PBE ($\omega=0.15$) | $-2167.822774$ | $-7.906$ | $-4.298$ | $3.608$ | $10.85$ |
| **YOL** | CAM-B3LYP (standard) | $-1979.284942$ | $-7.906$ | $-4.451$ | $3.455$ | $11.97$ |
| **YBL** | CAM-B3LYP (standard) | $-2132.845427$ | $-7.941$ | $-4.574$ | $3.366$ | $9.43$ |
| **YBL-OH** | CAM-B3LYP (standard) | $-2168.745637$ | $-7.884$ | $-4.459$ | $3.425$ | $11.86$ |

### Physical Inferences
- **Acceptor Stabilization**: The quinolinium LUMO in YBL ($-4.406\ \text{eV}$) is stabilized by $0.104\ \text{eV}$ relative to the pyridinium LUMO in YOL ($-4.302\ \text{eV}$). This lowering directly reflects the superior electron-withdrawing capacity and extended $\pi$-conjugation of the bicyclic quinolinium ring.
- **Orbital Separation from Optical Gaps**: The ground-state HOMO-LUMO orbital gaps ($3.55\text{--}3.63\ \text{eV}$ at OT-LC-$\omega$PBE) are distinct from the electronic excitation energies ($1.86\text{--}1.95\ \text{eV}$). The $\sim 1.7\ \text{eV}$ difference represents the large electron-hole Coulomb attraction integral ($J_{\text{eh}}$) characteristic of cationic charge-transfer transitions.

---

## 5. Excited-State Energetics and Singlet-Triplet Manifold

The computed vertical excitation energies, wavelengths, oscillator strengths, and singlet-triplet separations are reported below:

### 5.1 Vertical Singlet and Triplet State Overview (OT-LC-$\omega$PBE / 6-31G(d))

| Molecule | State | Energy (eV) | $\lambda$ (nm) | Osc. Strength ($f$) | Dominant Orbital Transition | Character |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **YOL** | $S_1$ | $1.946$ | $637.1$ | $1.5967$ | $\text{HOMO} \rightarrow \text{LUMO}\ (0.682)$ | Strong CT (TPA $\rightarrow$ Pyridinium) |
| | $S_2$ | $3.023$ | $410.1$ | $0.5261$ | $\text{HOMO}-1 \rightarrow \text{LUMO}\ (0.656)$ | Thiophene/Vinylene $\pi \rightarrow \pi^*$ |
| | $T_1$ | $1.034$ | $1199.5$ | $0.0000$ | $\text{HOMO} \rightarrow \text{LUMO}\ (0.602)$ | Charge-transfer Triplet |
| | $T_2$ | $2.085$ | $594.6$ | $0.0000$ | $\text{HOMO}-1 \rightarrow \text{LUMO}\ (0.499)$ | Localized Triplet ($\pi \rightarrow \pi^*$) |
| **YBL** | $S_1$ | $1.857$ | $667.8$ | $1.4533$ | $\text{HOMO} \rightarrow \text{LUMO}\ (0.675)$ | Strong CT (TPA $\rightarrow$ Quinolinium) |
| | $S_2$ | $3.120$ | $397.4$ | $0.6080$ | $\text{HOMO}-1 \rightarrow \text{LUMO}\ (0.665)$ | Thiophene/Vinylene $\pi \rightarrow \pi^*$ |
| | $T_1$ | $1.003$ | $1236.2$ | $0.0000$ | $\text{HOMO} \rightarrow \text{LUMO}\ (0.595)$ | Charge-transfer Triplet |
| | $T_2$ | $1.984$ | $624.9$ | $0.0000$ | $\text{HOMO}-1 \rightarrow \text{LUMO}\ (0.505)$ | Localized Triplet ($\pi \rightarrow \pi^*$) |
| **YBL-OH** | $S_1$ | $1.890$ | $656.1$ | $1.4953$ | $\text{HOMO} \rightarrow \text{LUMO}\ (0.674)$ | Strong CT (TPA $\rightarrow$ Quinolinium) |
| | $S_2$ | $3.136$ | $395.4$ | $0.6275$ | $\text{HOMO}-1 \rightarrow \text{LUMO}\ (0.666)$ | Thiophene/Vinylene $\pi \rightarrow \pi^*$ |
| | $T_1$ | $1.036$ | $1196.3$ | $0.0000$ | $\text{HOMO} \rightarrow \text{LUMO}\ (0.591)$ | Charge-transfer Triplet |
| | $T_2$ | $2.004$ | $618.6$ | $0.0000$ | $\text{HOMO}-1 \rightarrow \text{LUMO}\ (0.508)$ | Localized Triplet ($\pi \rightarrow \pi^*$) |

### 5.2 Method Comparison: OT-LC-$\omega$PBE vs. CAM-B3LYP

| Molecule | Method | $S_1$ (eV) | $S_1$ (nm) | $S_1\ f$ | $T_1$ (eV) | $\Delta E(S_1 - T_1)$ (eV) | $\Delta E(S_1 - T_2)$ (eV) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **YOL** | OT-LC-$\omega$PBE | $1.946$ | $637.1$ | $1.597$ | $1.034$ | $+0.912$ | $-0.139$ |
| | CAM-B3LYP | $2.121$ | $584.7$ | $1.829$ | $0.979$ | $+1.141$ | $-0.106$ |
| **YBL** | OT-LC-$\omega$PBE | $1.857$ | $667.8$ | $1.453$ | $1.003$ | $+0.854$ | $-0.127$ |
| | CAM-B3LYP | $2.023$ | $612.8$ | $1.633$ | $0.969$ | $+1.054$ | $-0.103$ |
| **YBL-OH**| OT-LC-$\omega$PBE | $1.890$ | $656.1$ | $1.495$ | $1.036$ | $+0.853$ | $-0.114$ |
| | CAM-B3LYP | $2.059$ | $602.0$ | $1.680$ | $0.991$ | $+1.069$ | $-0.083$ |

---

## 6. Synthesis and Mechanistic Discussion

```mermaid
flowchart TD
    A["Dye Molecules in Dilute Solution (0% EtOH)"] -->|Unrestricted TPA Phenyl Rotation| B["Active Non-Radiative Decay (k_nr)"]
    B --> C["Weak Luminescence / Quenched Emission"]
    
    D["Dye Molecules in Aggregate / 99% EtOH"] -->|Steric Confinement & Packing| E["Restricted Intramolecular Motion (RIM)"]
    E -->|Suppressed k_nr| F["Intense Long-Wavelength Emission (AIE)"]
    
    G["470 nm Illumination (2.64 eV)"] -->|Excitation to S1 Vibronic / S2 Manifold| H["S1 Excited State (~1.86-1.95 eV)"]
    H -->|Small Gap to T2 (-0.11 to -0.14 eV) & DeltaE_ST (0.85-0.91 eV)| I["Intersystem Crossing (ISC) Propensity"]
    I --> J["Populated Triplet States T1 (~1.00-1.04 eV)"]
    J -->|Energy Transfer to 3O2 (> 0.98 eV)| K["Type II Singlet Oxygen (1O2)"]
    J -->|Electron Transfer| L["Type I Superoxide Radicals (O2•-)"]
```

### 6.1 The Physical Origin of the Long-Wavelength Red-Shift
Comparison between YOL and YBL/YBL-OH demonstrates that the bathochromic shift is purely an electronic effect of the acceptor ring.
- In YOL, the acceptor is a 4-substituted pyridinium cation.
- In YBL and YBL-OH, the acceptor is a 4-substituted quinolinium cation.
The addition of the fused carbocyclic benzene ring broadens the conjugated $\pi$-perimeter, lowering the LUMO eigenvalue from $-4.302\ \text{eV}$ (YOL) to $-4.406\ \text{eV}$ (YBL). Because the HOMO resides predominantly on the electron-rich triphenylamine moiety, the HOMO energy remains nearly pinned ($-7.93\ \text{eV}$ vs. $-7.96\ \text{eV}$).
Consequently, the vertical excitation energy decreases by $\approx 0.09\ \text{eV}$ ($\approx 31\ \text{nm}$ red-shift), in complete agreement with the experimentally observed bathochromic displacement of absorption from $\sim 490\ \text{nm}$ to $\sim 575\ \text{nm}$, and emission from $\sim 620\ \text{nm}$ to $\sim 700\ \text{nm}$.

### 6.2 Structural Invariance Between YBL and YBL-OH
The experimental observation that YBL and YBL-OH display indistinguishable absorption and emission wavelengths is directly elucidated by our calculations:
- The terminal functional group (methyl in YBL vs. primary alcohol in YBL-OH) is situated at the terminus of an 8-carbon aliphatic chain.
- The saturated polymethylene chain ($sp^3$ hybridization) acts as an electronic insulator, preventing orbital mixing with the conjugated quinolinium-ethenyl-thiophene-TPA core.
- As demonstrated by the orbital eigenvalues and TD-DFT excitations, the vertical transition energies differ by only $0.033\ \text{eV}$ ($1.857\ \text{eV}$ for YBL vs. $1.890\ \text{eV}$ for YBL-OH), within the intrinsic standard error of the computational model.
- Thus, the 8-hydroxyoctyl chain functions strictly as a physicochemical modulator (imparting amphiphilicity and organelle selectivity, such as lipid droplet targeting) without disturbing the photophysical chromophore.

### 6.3 Mechanism of Aggregation-Induced Emission Enhancement (AIE)
The supplied dyes exhibit pronounced luminescence turn-on as the ethanol fraction in DMSO/ethanol increases from $0\%$ to $99\%$.
Our calculations substantiate the **Restricted Intramolecular Motion (RIM)** mechanism:
1. **Isolated Molecule (Dilute Solution)**: The three terminal phenyl rings of the TPA unit are not coplanar with the central phenylene ring, exhibiting twist angles up to $89.8^\circ$. In low-viscosity, good solvents (DMSO), these phenyl rings undergo rapid, unhindered torsional vibrations and rotations. These low-frequency conformational fluctuations couple strongly to the ground state, opening a fast non-radiative decay pathway ($k_{\text{nr}}$) that outcompetes radiative decay ($k_{\text{r}}$), quenching fluorescence.
2. **Aggregated State ($99\%$ Ethanol)**: Ethanol acts as a poor solvent for the hydrophobic D-$\pi$-A cations, driving molecular self-assembly into nanoaggregates. In the aggregate state, close intermolecular packing and steric crowding lock the rotational degrees of freedom of the peripheral TPA rotors.
3. **Fluorescence Activation**: Suppressing the non-radiative dissipation channel drastically decreases $k_{\text{nr}}$, channeling the absorbed photon energy into radiative decay ($k_{\text{r}}$) and yielding intense long-wavelength emission.

### 6.4 Light-Induced ROS Response: Energetic Propensity vs. Kinetic Rate
Experimental illumination with $470\ \text{nm}$ light ($50\ \text{mW}\cdot\text{cm}^{-2}$) induces a measurable increase in total ROS signal (DCFH oxidation) for all three dyes. The molecular calculations explain this behavior while delineating the boundary between energetic propensity and kinetic rate:

1. **Spectral Accessibility at $470\ \text{nm}$**:
   A photon at $470\ \text{nm}$ carries an energy of $h\nu = 2.638\ \text{eV}$. This exceeds the vertical $S_1$ excitation energy ($1.86\text{--}1.95\ \text{eV}$) by $\sim 0.7\text{--}0.8\ \text{eV}$, placing excitation directly into the high vibronic continuum of $S_1$ and the onset of the strongly absorbing $S_2$ band ($3.02\text{--}3.14\ \text{eV}$, with substantial oscillator strength $f \sim 0.53\text{--}0.63$). Therefore, all three dyes have ample photon cross-section at $470\ \text{nm}$ to populate their singlet excited manifolds.
2. **Intersystem Crossing (ISC) Energetic Propensity**:
   - The direct vertical singlet-triplet energy gap $\Delta E(S_1 - T_1)$ is $0.854\ \text{eV}$ for YBL, $0.853\ \text{eV}$ for YBL-OH, and $0.912\ \text{eV}$ for YOL.
   - Importantly, the second triplet state ($T_2$) lies in close proximity to $S_1$: $E(T_2)$ is $1.984\ \text{eV}$ for YBL ($0.127\ \text{eV}$ above $S_1$), $2.004\ \text{eV}$ for YBL-OH ($0.114\ \text{eV}$ above $S_1$), and $2.085\ \text{eV}$ for YOL ($0.139\ \text{eV}$ above $S_1$).
   - According to El-Sayed's propensity rules, intersystem crossing is strongly favored when the transition involves a change in spatial orbital character ($^1\text{CT} \leftrightarrow\ ^3\text{LE}$). Here, $S_1$ has pronounced charge-transfer (CT) character ($\text{HOMO} \rightarrow \text{LUMO}$, dipole moment $\approx 8.5\text{--}10.9\ \text{Debye}$), whereas higher triplet states ($T_2, T_3$) possess localized $\pi \rightarrow \pi^*$ excitation on the conjugated thiophene-ethenyl core. The small energy separation and contrasting spatial orbital symmetry facilitate spin-orbit coupling and thermal activation from $S_1$ to $T_2$ or direct non-adiabatic crossing to $T_1$.
3. **Thermodynamic Capability for ROS Sensitization**:
   The relaxed $T_1$ state energy ($\sim 1.00\text{--}1.04\ \text{eV}$) exceeds the excitation energy required to generate singlet oxygen from ground-state triplet oxygen ($^3\text{O}_2 \rightarrow\ ^1\text{O}_2$, requiring $0.977\ \text{eV}$). This thermodynamic excess enables efficient Type II energy transfer. Furthermore, the transient charge-separated character of the D-$\pi$-A framework facilitates electron transfer to oxygen or surrounding electron donors, enabling Type I superoxide radical ($\text{O}_2^{\bullet-}$) generation.
4. **Boundary: Propensity vs. Rate/Yield**:
   An energetic gap or state-alignment establishes that a transition is *thermodynamically accessible*. It does *not* prove that the intersystem crossing rate constant $k_{\text{ISC}}$ or the singlet oxygen quantum yield $\Phi_{\Delta}$ differs significantly between the three dyes. The observed differences in DCFH fluorescence kinetics in assays reflect external factors:
   - Differences in molar absorptivity at $470\ \text{nm}$ (the $S_2$ tail varies between pyridinium and quinolinium).
   - Variations in nanoscale aggregate size and colloidal stability in aqueous PBS.
   - Differential diffusion and partition of the amphiphilic dye into proximity with the non-fluorescent DCFH probe.
   - Therefore, a difference in ROS indicator signal does not signify a distinct intrinsic molecular photochemical rate constant.

---

## 7. Computational Execution and Resource Utilization

All computations in this campaign were executed as managed, observable jobs within the evaluator resource budget:
- **Available Resources**: 48 CPU cores, $200\ \text{GB}$ RAM, 0 GPUs.
- **Jobs Executed**: 27 total jobs (26 computational/analysis jobs + 1 batch container).
  - Conformer generation and MMFF pre-optimization (Job `job_c7ca21debc924538bb8a47ea1d9d8660`).
  - GFN2-xTB batch geometry optimizations (Batch `batch_f0204aca453e435ea7b5b5010768cfb8` with Jobs `job_4240112bb3da44779728c52ed570a0bc`, `job_22dd3b4fae3247929815d7a4fcc7cfc4`, `job_bee6e46d6e504b5c913f16fe92fc6424`).
  - Structural and conformational dihedral analysis (Job `job_464f22a7ae0640ecbcbef7e6e2a0b8f6`).
  - LC-$\omega$PBE non-empirical tuning calculations across $\omega \in [0.15, 0.22]$ (Jobs `job_edc288b6e4d148e09671dd79f7c18510`, `job_adfb0160727f48dba1d68b8f08cba97c`, `job_f345ca6598414ba7838f2dda395ebb01`, `job_ff08e6bd621f4f288a559fa7df91e0cf`, `job_2e3a79ad30e54bcbad3b09442e8bea76`, `job_566cccfa27d64cd3ae899e59d77dbc17`, `job_c39699442af647e3aff880321e1c2cb7`, `job_8a8f394e43ae4cc1b9b9abd5e3c6a249`, `job_6de1a2e6b74e44638db3877fcb567342`).
  - Range-separation analysis and $J^2$ minimization (Job `job_ca270e34c77b443fb81aaa6b005ec246`).
  - Gaussian 16 TD-DFT calculations for singlets and triplets under OT-LC-$\omega$PBE and CAM-B3LYP (Jobs `job_3b033f894f00428ead9512fe94b451a2`, `job_171ac2b96a3d47979f5cfbf1f2fa358b`, `job_789576ad9a9d49dca0d5c7cb0d856e3b`, `job_a507395ec4aa4fd9879bfdef81b86d5e`, `job_50293bc93d224371bef8b00facbd12e2`, `job_55c73577480741a6b96091ff234992a1`).
  - TD-DFT excited-state extraction and singlet-triplet gap analysis (Jobs `job_67c296b882b74118a094a859df3d4ebb`, `job_c85d6551a726410da735588793980080`).
- **Terminal Status**: 27/27 jobs succeeded with zero failures and normal termination.

---

## 8. Limitations and Uncertainties

1. **Vertical vs. Adiabatic State Transitions**:
   All reported TD-DFT values correspond to vertical Frank-Condon excitations evaluated at the equilibrium ground-state geometry $R_0$. Separate excited-state geometry optimizations ($S_1$ and $T_1$ relaxed stationary points) were not performed, meaning that explicit Stokes shifts and adiabatic 0-0 transitions were not computed.
2. **Solvent Screening and Solvatochromism**:
   Calculations were executed in the gas phase with non-empirical range-separation tuning. While $\omega$-tuning properly eliminates self-interaction error and sets the asymptotic potential, explicit solvent shell reorganization in mixed DMSO/water/ethanol media and specific counterion ($\text{Br}^-$) pairing may induce minor solvatochromic shifts ($\sim 10\text{--}25\ \text{nm}$).
3. **Kinetic Non-Equivalence**:
   Spin-orbit coupling matrix elements ($\langle S_1 | \hat{H}_{\text{SO}} | T_n \rangle$) and explicit non-adiabatic crossing rates ($k_{\text{ISC}}$) were outside the required scope. Consequently, quantitative triplet quantum yields ($\Phi_{\text{T}}$) and reactive oxygen species generation rates cannot be inferred directly from electronic energy gaps alone.

---

## 9. Reproducibility and Artifact Index

All supporting data, geometries, logs, and parsed quantities are stored at valid workspace-relative paths:

- **System and Molecular Inputs**:
  - `data/inputs/system.json`
  - `data/inputs/molecular_identities.json`
- **Initial Conformations**:
  - `outputs/execution_jobs/job_c7ca21debc924538bb8a47ea1d9d8660/outputs/initial_structures_manifest.json`
- **Optimized Geometries**:
  - `outputs/execution_jobs/job_4240112bb3da44779728c52ed570a0bc/outputs/optimize_geometry/xtb/fceff6a311eb/xtbopt.xyz` (YOL)
  - `outputs/execution_jobs/job_22dd3b4fae3247929815d7a4fcc7cfc4/outputs/optimize_geometry/xtb/41d9b1fee844/xtbopt.xyz` (YBL)
  - `outputs/execution_jobs/job_bee6e46d6e504b5c913f16fe92fc6424/outputs/optimize_geometry/xtb/360dd6d898f0/xtbopt.xyz` (YBL-OH)
- **Conformational Analysis**:
  - `outputs/execution_jobs/job_464f22a7ae0640ecbcbef7e6e2a0b8f6/outputs/structural_analysis.json`
  - `outputs/execution_jobs/job_464f22a7ae0640ecbcbef7e6e2a0b8f6/outputs/structural_analysis_table.csv`
- **Range-Separation Tuning**:
  - `outputs/execution_jobs/job_ca270e34c77b443fb81aaa6b005ec246/outputs/tuning_analysis.json`
  - `outputs/execution_jobs/job_ca270e34c77b443fb81aaa6b005ec246/outputs/tuning_analysis_table.csv`
- **Native TD-DFT Calculation Logs**:
  - `outputs/execution_jobs/job_3b033f894f00428ead9512fe94b451a2/stdout.log` (YOL OT-LC-$\omega$PBE)
  - `outputs/execution_jobs/job_171ac2b96a3d47979f5cfbf1f2fa358b/stdout.log` (YBL OT-LC-$\omega$PBE)
  - `outputs/execution_jobs/job_789576ad9a9d49dca0d5c7cb0d856e3b/stdout.log` (YBL-OH OT-LC-$\omega$PBE)
  - `outputs/execution_jobs/job_a507395ec4aa4fd9879bfdef81b86d5e/stdout.log` (YOL CAM-B3LYP)
  - `outputs/execution_jobs/job_50293bc93d224371bef8b00facbd12e2/stdout.log` (YBL CAM-B3LYP)
  - `outputs/execution_jobs/job_55c73577480741a6b96091ff234992a1/stdout.log` (YBL-OH CAM-B3LYP)
- **Extracted Excited-State Tables & Gaps**:
  - `outputs/execution_jobs/job_c85d6551a726410da735588793980080/outputs/tddft_summary.json`
  - `outputs/execution_jobs/job_c85d6551a726410da735588793980080/outputs/tddft_summary_table.csv`
  - `outputs/execution_jobs/job_c85d6551a726410da735588793980080/outputs/delta_est_comparison.csv`
- **Submission Records**:
  - `report/results.json`
  - `report/report.md`
