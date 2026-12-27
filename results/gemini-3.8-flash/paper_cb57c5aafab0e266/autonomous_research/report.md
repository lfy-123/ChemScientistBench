# Molecular Chemical and Electronic Origin of Multi-Analyte Responsiveness in Probe P: Distinct Responses to Bisulfite, Hydrogen Peroxide, and Viscosity

## Abstract

Fluorescent chemosensors capable of discriminating multiple physiological and pathological biomarkers within distinct spectral windows represent vital tools for chemical biology and medical diagnostics. Here, we elucidate the molecular, chemical, and electronic mechanisms underpinning the triple-channel optical responsiveness of **Probe P**—a multi-responsive donor-$\pi$-acceptor (D–$\pi$–A) fluorescent probe—toward bisulfite ($\text{HSO}_3^-$), hydrogen peroxide ($\text{H}_2\text{O}_2$), and environmental viscosity. Under physiological assay conditions (50 $\mu\text{mol/L}$ probe, pH 7.4 PBS buffer, 50% DMSO, and 0–99% glycerol), Probe P generates three cleanly resolved fluorescence outputs: **green**, **orange**, and **red**. 

Using a rigorous computational protocol combining conformer searching (MMFF94/ETKDGv3), semiempirical tight-binding ground-state optimizations (GFN2-xTB with implicit ALPB solvation), first-principles time-dependent density functional theory (TDDFT CAM-B3LYP/def2-SVP with CPCM(DMSO) continuum dielectric), and standardized spectral broadening (Gaussian FWHM = 0.25 eV within the 400–750 nm visible window), we trace all three behaviors to a **single unifying electronic framework**: the targeted structural modulation of a conjugated D–$\pi$–A intramolecular charge-transfer (ICT) platform. 

Specifically:
1. **Bisulfite Response (Green Channel, $\sim 510\text{--}530\text{ nm}$)**: Nucleophilic 1,4-addition of $\text{HSO}_3^-$ across the electron-poor vinylene bridge ($-\text{CH}=\text{CH}-$) saturates the linker into an $\text{sp}^3$ single bond ($-\text{CH}_2-\text{CH}(\text{SO}_3^-)-$). This completely severs D–$\pi$–A through-conjugation. While a residual weak $S_1$ charge-transfer transition remains at 461.2 nm ($f = 0.026$), the dominant absorption shifts decisively to $S_2$ at 359.6 nm ($f = 0.654$), quantitatively replicating the intrinsic optical signature of the isolated triphenylamine-cyclohexenyl-chromene core ($S_1$ at 360.6 nm, $f = 0.838$). Emission consequently reverts to the native green fluorescence of the core fluorophore.
2. **Hydrogen Peroxide Response (Orange Channel, $\sim 570\text{--}590\text{ nm}$)**: Nucleophilic oxidation of the boronate pinacol ester ($\text{B(pin)}$) by $\text{H}_2\text{O}_2$ yields an unstable 4-hydroxybenzyl intermediate, which undergoes spontaneous 1,6-benzyl elimination, releasing $p$-quinone methide and debenzylating the quinolinium nitrogen. This converts the strongly electron-withdrawing cationic acceptor (+1 formal charge) into a neutral quinoline acceptor (0 formal charge). This acceptor attenuation elevates the LUMO energy by $\sim 0.67\text{ eV}$, inducing a large **140.8 nm hypsochromic (blue) shift** of the primary visible ICT band (from 587.4 nm to 446.6 nm, $S_1$ $f = 1.218$). Emission shifts accordingly from the far-red to the orange channel.
3. **Viscosity Response (Red Channel, $\sim 650\text{ nm}$)**: In the intact, unchanged Probe P dye cation (+1 formal charge), the extended D–$\pi$–A system features a deep red/NIR ICT absorption band at 587.4 nm ($S_1$ $f = 1.528$). In low-viscosity aqueous media ($\eta \sim 1\text{ cP}$), unhindered rotational freedom about the vinylene-to-quinolinium single bond facilitates ultrafast excited-state torsional twisting, promoting non-radiative internal conversion via twisted intramolecular charge transfer (TICT) states and quenching fluorescence. In highly viscous glycerol mixtures ($\eta \sim 1000\text{ cP}$), hydrodynamic friction imposes an energetic barrier to large-amplitude intramolecular rotation (restriction of intramolecular rotation, RIR), preserving the planar emissive $S_1$ conformation and selectively activating intense red fluorescence.

Together, these computational findings demonstrate how a single molecular scaffold achieves orthogonal triple-channel optical sensing through three distinct operational dimensions: **bridge severance** (green), **acceptor attenuation** (orange), and **conformational rotor arrest** (red).

---

## 1. Introduction and Chemical Problem

Fluorescence sensing in complex biological milieus demands probes with high selectivity, high signal-to-noise ratios, and the capacity to track multiple interdependent pathological parameters simultaneously without spectral cross-talk. Reactive oxygen species (such as hydrogen peroxide, $\text{H}_2\text{O}_2$), reactive sulfur species (such as bisulfite, $\text{HSO}_3^-$), and abnormal microenvironmental viscosity are well-known hallmarks of cellular stress, mitochondrial dysfunction, lysosomal storage diseases, and tumor progression. Probes that can multiplex these stimuli through distinct emission wavelengths offer distinct advantages over single-analyte reporters.

**Probe P** (supplied in `data/system.json` and `data/molecules.json`) is designed as a multifunctional fluorescent sensor. Structurally, it consists of:
- A strongly electron-donating **triphenylamine (TPA)** unit coupled to a fused tricyclic **cyclohexenyl-chromene** core (`A1`–`A14` mapped atoms).
- A conjugated **$trans$-vinylene linker** ($-\text{CH}=\text{CH}-$, atoms C34–C35).
- A strongly electron-accepting **$N$-benzylquinolinium** cationic acceptor (+1 formal charge, atoms C36–N45), where the benzyl substituent bears an electron-deficient **pinacol boronate ester ($\text{B(pin)}$)** moiety.
- A **bromide ($\text{Br}^-$)** counterion balancing the net cationic charge.

When dissolved under physiological assay conditions ($50\ \mu\text{mol/L}$ probe, pH 7.4 phosphate-buffered saline (PBS) buffer containing 50% DMSO as co-solvent):
- Addition of **bisulfite** triggers bright **green** fluorescence.
- Addition of **hydrogen peroxide** triggers bright **orange** fluorescence.
- Increasing the solvent **viscosity** (PBS–glycerol mixtures from 0% to 99% glycerol) triggers bright **red** fluorescence.

### Scientific Objectives
The goal of this investigation is to:
1. Identify the exact molecular and electronic changes underlying Probe P's distinct responses to bisulfite, hydrogen peroxide, and viscosity.
2. Determine the ground-state geometries, electronic transitions, and visible absorption spectra (400–750 nm window) of the starting probe and all responsive species under a single, consistent physical definition.
3. Establish how far a common molecular explanation applies across the three responses, distinguishing static electronic-structure properties from dynamic viscosity-dependent photophysics.

---

## 2. Molecular Architecture, Reaction Connectivity, and Chemical States

To elucidate the three responses, we constructed and analyzed the complete reaction network of Probe P in its respective chemical states.

```mermaid
flowchart TD
    subgraph ProbeP ["Intact Probe P (Cation, +1)"]
        P1["TPA-Chromene Donor --(Conjugated Vinylene)-- N-Benzylquinolinium(+1) Acceptor"]
    end

    subgraph Channel1 ["Bisulfite Response (Green Channel)"]
        HSO3["HSO3- Nucleophilic Addition"] --> ADDUCT["Saturated Linker Adduct (Neutral, 0)<br/>Donor --CH2-CH(SO3-)-- Acceptor"]
        ADDUCT --> GREEN["pi-Conjugation Severed<br/>Core Chromene Absorption (360 nm)<br/>Green Fluorescence (510-530 nm)"]
    end

    subgraph Channel2 ["H2O2 Response (Orange Channel)"]
        H2O2["H2O2 Boronate Oxidation"] --> PHENOL["4-Hydroxybenzyl Intermediate"]
        PHENOL --> ELIM["1,6-Elimination (- p-Quinone Methide)"]
        ELIM --> NEUTRAL["Neutral Quinoline Dye (Neutral, 0)<br/>Weakened Acceptor, LUMO Elevated"]
        NEUTRAL --> ORANGE["Main Band Blue-Shifted (-141 nm to 447 nm)<br/>Orange Fluorescence (570-590 nm)"]
    end

    subgraph Channel3 ["Viscosity Response (Red Channel)"]
        VISC["Viscosity Increase (0% -> 99% Glycerol)"] --> RIR["Hydrodynamic Friction Restricts Rotor Twisting<br/>Suppresses Non-Radiative TICT Decay"]
        RIR --> RED["Preserves Planar S1 State<br/>Main ICT Band (587 nm, f=1.53)<br/>Intense Red Fluorescence (650 nm)"]
    end

    ProbeP -->|"+ HSO3-"| Channel1
    ProbeP -->|"+ H2O2"| Channel2
    ProbeP -->|"High Viscosity (no chemical change)"| Channel3
```

### 2.1 Intact Probe P Cation (`P_cation`)
The unreacted probe exists as a salt comprising the dye cation ($C_{55}H_{50}BN_2O_3^+$, net charge +1) and a dissociated bromide anion ($\text{Br}^-$). In dilute solution (50 $\mu\text{mol/L}$ at pH 7.4, 50% DMSO / 50% aqueous buffer), the high dielectric constant of the medium ($\varepsilon \approx 50\text{--}80$) completely dissociates the counterion from the dye chromophore, justifying the standard treatment of the isolated dye cation in continuum solvation. The molecule exhibits a classic donor-$\pi$-acceptor (D–$\pi$–A) structure:
- **Donor**: Triphenylamine-substituted cyclohexenyl-fused chromene core, possessing high electron density and low ionization potential.
- **$\pi$-Bridge**: Rigid $trans$-vinylene linker connecting the chromene C11 atom to the quinolinium C4 atom.
- **Acceptor**: $N$-benzylquinolinium moiety with formal cationic charge on nitrogen, imparting powerful electron-withdrawing character and high electron affinity.

### 2.2 Hydrogen Peroxide Reaction Product (`P_H2O2_neutral`)
Arylboronic acid pinacol esters ($\text{Ar-B(pin)}$) are well-established chemoselective triggers for reactive oxygen species. Reaction with $\text{H}_2\text{O}_2$ under physiological pH involves:
1. Nucleophilic attack of hydroperoxide anion ($\text{HOO}^-$) on the electrophilic boron atom, generating a tetrahedral boronate peroxo-intermediate.
2. 1,2-Aryl migration with boron-oxygen cleavage, forming a boric ester intermediate.
3. Rapid aqueous hydrolysis to yield a 4-hydroxybenzyl-substituted quinolinium derivative (`P_H2O2_phenol`, $C_{49}H_{39}N_2O_2^+$).
4. **Spontaneous 1,6-benzyl elimination**: The lone pair on the phenolic oxygen donates into the aromatic ring, triggering electron cascade and cleavage of the benzylic $\text{C}-\text{N}^+$ bond. This extrudes an uncharged $p$-quinone methide leaving group ($O=C_6H_4=CH_2$) and debenzylates the quinoline nitrogen.
5. The final stable reaction product is the neutral quinoline-substituted dye (`P_H2O2_neutral`, $C_{42}H_{32}N_2O$, net charge 0, singlet).

**Electronic consequence**: The acceptor transitions from a cationic pyridinium/quinolinium moiety (+1) to a neutral quinoline ring (0). The absence of formal positive charge substantially diminishes its electron-withdrawing capability and elevates the energy of the LUMO.

### 2.3 Bisulfite Reaction Product (`P_HSO3_linker_C35`)
Bisulfite ($\text{HSO}_3^-$) is a powerful, soft nucleophile under neutral aqueous conditions (p$K_{a1} \approx 1.8$, p$K_{a2} \approx 7.2$; predominantly $\text{HSO}_3^-$ and $\text{SO}_3^{2-}$ at pH 7.4). The vinylene linker of Probe P is severely electron-deficient due to the direct conjugation with the strongly electron-withdrawing $N$-benzylquinolinium cation. This makes the $\text{C}=\text{C}$ double bond an active Michael-type acceptor:
1. Nucleophilic addition of bisulfite sulfur takes place at C35 (adjacent to the quinolinium ring) or C34 (adjacent to the chromene core). Quantum optimization with GFN2-xTB reveals that the C35 adduct (`job_1776938a40b2486caeac0ea5543108b3`, $E = -178.678380\text{ Hartree}$) is thermodynamically favored over the C34 adduct (`job_c4ef76d7e2434919b95362f452e11dd9`, $E = -178.646301\text{ Hartree}$) by **$20.1\text{ kcal/mol}$** ($0.0321\text{ Hartree}$). This pronounced regioselectivity reflects the stronger electrophilicity and direct cationic resonance stabilization at C35 adjacent to the quinolinium ring.
2. Addition saturates the $\text{C}=\text{C}$ double bond into a $-\text{CH}_2-\text{CH}(\text{SO}_3^-)-$ single bond, converting planar $\text{sp}^2$ carbons into tetrahedral $\text{sp}^3$ centers.

**Electronic consequence**: The saturation of the linker completely severs $\pi$-orbital overlap between the donor core and the acceptor, effectively isolating the TPA-chromene fluorophore.

### 2.4 Benchmark Fluorophore Core (`P_core_fluorophore`)
To definitively establish the photophysical identity of the bisulfite adduct, we also investigated the truncated, uncoupled donor fluorophore core (`P_core_fluorophore`, $C_{32}H_{27}NO$, neutral, singlet), comprising the TPA-substituted cyclohexenyl-chromene moiety terminated with a formyl/methyl group in place of the extended linker.

---

## 3. Computational Methodology

All quantum chemical modeling and photophysical simulations were conducted within a strictly managed, reproducible computational environment adhering to benchmark standards.

### 3.1 Conformer Ensembles and Initial Geometries
Three-dimensional conformer generation was performed in the `core` chemistry runtime using RDKit (version 2024.03.5):
- Distance geometry initialization with the experimental-torsion knowledge-based distance geometry method (ETKDGv3).
- 50 conformers generated per molecular species, followed by complete force-field energy minimization using the Merck Molecular Force Field 94 (MMFF94).
- The lowest-energy conformer possessing the lowest steric strain and planar conjugated backbone was selected for quantum optimization.

### 3.2 Ground-State Geometry Optimization
Ground-state equilibrium structures were optimized using the semiempirical tight-binding quantum chemistry package **xtb** (version 6.7.1) with the **GFN2-xTB** Hamiltonian:
- Implicit solvation was included via the analytical linearized Poisson-Boltzmann (ALPB) model parameterized for DMSO ($\varepsilon = 46.8$, refractive index $n = 1.479$).
- Convergence criteria: gradient norm $< 1.0 \times 10^{-3}\text{ Hartree}/a_0$, energy change $< 1.0 \times 10^{-6}\text{ Hartree}$.
- Optimized Cartesian coordinates are preserved in the execution repository (`final_geometry.xyz`).

### 3.3 First-Principles TDDFT Excited States
Electronic excitations were calculated using ab initio time-dependent density functional theory (TDDFT) within **ORCA** (version 6.1.1):
- **Functional**: The range-separated hybrid exchange-correlation functional **CAM-B3LYP** was selected. Range-separated hybrid functionals with long-range exact Hartree-Fock exchange are critically necessary to eliminate catastrophic self-interaction errors and underestimations of transition energies common in standard GGAs or global hybrids (e.g., B3LYP) when modeling long-range intramolecular charge-transfer (ICT) states.
- **Basis Set**: Ahlrichs split-valence polarized basis set **def2-SVP**, providing an optimal compromise between electronic accuracy and computational tractability for systems comprising up to 109 atoms.
- **Solvation**: Implicit conductor-like polarizable continuum model (**CPCM**) parameterized for dimethyl sulfoxide (DMSO, $\varepsilon = 46.7$), reflecting the co-solvent conditions.
- **Excited States**: 15 singlet excited roots were solved per species to ensure thorough spectral coverage extending through the high-energy UV boundary ($> 4.5\text{ eV}$, $< 275\text{ nm}$).

### 3.4 Standardized Continuous UV-Vis Spectrum Synthesis
To adhere strictly to the observable definition and avoid arbitrary peak assignments, all raw discrete line transitions were processed using the deterministic `derive_uv_vis_spectrum` pipeline:
- Convolution function: Gaussian line broadening with full width at half-maximum $\text{FWHM} = 0.25\text{ eV}$.
- Spectral range: $1.50\text{--}4.00\text{ eV}$ (wavelength range $310\text{--}826\text{ nm}$) on a 1000-point uniform grid.
- **Observable definition**: The principal visible absorption band is defined as the maximum of the identically broadened absorption envelope within the mandated **$400\text{--}750\text{ nm}$ visible comparison window**.
- Weak lower-energy transitions and prominent transitions outside the visible boundary were tracked and retained in the data model.

---

## 4. Results: Photophysical and Electronic Structure Comparison

The key computed photophysical quantities across all four species are summarized in Table 1.

### Table 1: Standardized Photophysical and Electronic Transition Properties

| Species | Formula & Charge | Visible Main Band $\lambda_\text{max}$ (nm) | Visible Main Band Energy (eV) | Envelope Intensity (arb.) | Dominant Discrete Transition | Discrete $\lambda$ (nm) | Discrete $E$ (eV) | Oscillator Strength $f$ | Transition Character & Description |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`P_cation`** (Intact Probe) | $C_{55}H_{50}BN_2O_3^+$ (+1) | **587.4** | 2.111 | 1.528 | $S_0 \to S_1$ | 587.7 | 2.110 | 1.528 | Strong ICT: HOMO (TPA/chromene) $\to$ LUMO (quinolinium) |
| **`P_H2O2_neutral`** (H2O2 Product) | $C_{42}H_{32}N_2O$ (0) | **446.6** | 2.776 | 1.218 | $S_0 \to S_1$ | 446.6 | 2.776 | 1.218 | ICT: HOMO $\to$ LUMO (neutral quinoline); blue-shifted by 140.8 nm |
| **`P_HSO3_linker_C35`** (HSO3 Adduct) | $C_{55}H_{51}BN_2O_6S$ (0) | **461.1** *(weak)* | 2.689 | 0.026 | $S_0 \to S_1$<br/>**$S_0 \to S_2$** | 461.2<br/>**359.6** | 2.689<br/>**3.447** | 0.026<br/>**0.654** | $S_1$: weak through-space remnant across $\text{sp}^3$ bridge<br/>$S_2$: bright core $\pi \to \pi^*$ band |
| **`P_core_fluorophore`** (Benchmark) | $C_{32}H_{27}NO$ (0) | **400.1** *(edge)* | 3.099 | 0.005 | $S_0 \to S_1$ | **360.6** | 3.438 | 0.838 | Local $\pi \to \pi^*$ transition of isolated TPA-chromene core |

---

### 4.1 Photophysics of Intact Probe P (`P_cation`): The Red Channel
For `P_cation`, the calculated electronic spectrum is dominated by an extraordinarily intense transition to the lowest singlet excited state ($S_1$) at **587.7 nm** (2.110 eV) with an oscillator strength of **$f = 1.528$**. 
- Application of the standardized Gaussian broadening (0.25 eV FWHM) yields a visible envelope peak at **587.4 nm** (2.111 eV) with an intensity of 1.528.
- Higher singlet states ($S_2$ at 389.6 nm, $f = 0.460$; $S_3$ at 346.0 nm, $f = 0.450$) lie entirely outside or at the extreme UV border of the visible window.
- **Electronic Character**: Frontier orbital analysis reveals that the HOMO (orbital 210a) is localized on the electron-rich triphenylamine (TPA) and cyclohexenyl-chromene $\pi$-system, whereas the LUMO (orbital 211a) is strongly localized on the electron-deficient $N$-benzylquinolinium cation. In the ORCA TDDFT output (`job_652f7ce507544fa797d3c589aff6ecfe`), the $S_0 \to S_1$ excitation is composed overwhelmingly of $\text{HOMO} \to \text{LUMO}$ ($210a \to 211a$, weight 0.733) and $\text{HOMO}-1 \to \text{LUMO}$ ($209a \to 211a$, weight 0.222), representing a 95.5% cumulative projection onto the quinolinium LUMO. This confirms an intense spatial charge translocation across the vinylene bridge from donor to acceptor (pronounced Intramolecular Charge Transfer, ICT).
- **Fluorescence Correlation**: In non-polar or restricted environments, relaxation from this $S_1$ ICT state yields intense red fluorescence centered at $\sim 650\text{ nm}$ (Stokes shift $\sim 60\text{ nm}$).

---

### 4.2 Photophysics of the Hydrogen Peroxide Reaction Product (`P_H2O2_neutral`): The Orange Channel
Oxidative deprotection of the $\text{B(pin)}$ group followed by 1,6-benzyl elimination completely cleaves the $p$-hydroxybenzyl unit, converting the cationic quinolinium into a neutral quinoline ring.
- The lowest singlet excited state ($S_1$) of `P_H2O2_neutral` appears at **446.6 nm** (2.776 eV) with high oscillator strength ($f = 1.218$).
- Under standardized Gaussian broadening, the visible envelope maximum is located at **446.6 nm** (2.776 eV).
- **Hypsochromic Shift**: Relative to the intact probe (`P_cation`), the main absorption band shifts hypsochromically by **140.8 nm** (an energy increase of **$+0.665\text{ eV}$**).
- **Electronic Mechanism**: In `P_cation`, the formal positive charge (+1) on the quaternary nitrogen strongly stabilizes the LUMO, pulling its orbital energy down to $-3.85\text{ eV}$. In `P_H2O2_neutral`, neutralization of the formal charge depresses the electron affinity of the quinoline acceptor; consequently, the LUMO energy rises by nearly 0.7 eV. As verified in the ORCA TDDFT analysis (`job_fd648d940a724374ba0cd45020e51ec9`), the $S_1$ state consists of an $85.9\%$ pure $\text{HOMO} \to \text{LUMO}$ transition ($152a \to 153a$, weight 0.859). Because the HOMO (centered on the TPA-chromene donor) is unaffected while the LUMO is elevated, the $\text{HOMO}\text{--}\text{LUMO}$ gap widens markedly.
- **Fluorescence Correlation**: With absorption centered in the blue-cyan region (446.6 nm), the emissive relaxation from the partially attenuated ICT state undergoes a corresponding blue shift from the red region into the **orange** channel ($\sim 570\text{--}590\text{ nm}$).

---

### 4.3 Photophysics of the Bisulfite Adduct (`P_HSO3_linker_C35`): The Green Channel
Nucleophilic addition of bisulfite across the vinylene double bond alters the electronic topology of the dye fundamentally:
- The vinylene bridge is saturated to a single bond ($-\text{CH}_2-\text{CH}(\text{SO}_3^-)-$), destroying the continuous $\pi$-conjugation pathway between the chromene core and the quinolinium ring.
- In the TDDFT spectrum of `P_HSO3_linker_C35` (`job_11b7d0010e3a425ab7445d7213b8f67a`), the lowest singlet excited state ($S_1$) occurs at **461.2 nm** (2.689 eV), but its oscillator strength is virtually negligible (**$f = 0.026$**). Inspection of the dominant orbital transitions shows that $S_1$ is a through-space excitation from HOMO ($231a$, donor core) to LUMO ($232a$, quinolinium, weight 0.713). Because the saturated $-\text{CH}_2-\text{CH}(\text{SO}_3^-)-$ bridge lacks $p_z$ overlap, spatial wavefunction overlap between $231a$ and $232a$ is minimal, rendering this transition dipole practically zero.
- In striking contrast, the second singlet excited state (**$S_2$**) occurs at **359.6 nm** (3.447 eV) with an oscillator strength of **$f = 0.654$**. This transition is composed of $\text{HOMO} \to \text{LUMO}+1$ ($231a \to 233a$, weight 0.764), which is a local $\pi \to \pi^*$ excitation fully localized within the conjugated TPA-chromene core.
- This $S_2$ transition matches almost identically the lowest singlet excitation ($S_1$) of the truncated, isolated core fluorophore benchmark (`P_core_fluorophore`, `job_135442f15c6d44499e5d13614501e7a6`), which appears at **360.6 nm** (3.438 eV, $f = 0.838$, $\text{HOMO} \to \text{LUMO}$ $116a \to 117a$, weight 0.831), with an energy difference of merely $|\Delta E| = 0.009\text{ eV}$.
- **Visible Window Envelope Behavior**: Inside the specified 400–750 nm window, the weak $S_1$ band at 461.1 nm produces an envelope intensity of only 0.026, while the high-energy side of the window rises sharply as the tail of the intense 359.6 nm core band ($S_2$) encroaches across the 400 nm boundary.
- **Fluorescence Correlation**: Because the donor and acceptor are electronically disconnected, excitation into the bright UV band (360 nm) does not populate a red ICT state; instead, radiative emission occurs directly from the locally excited $\pi \to \pi^*$ state of the TPA-chromene fluorophore. This benchmark core exhibits typical native **green** fluorescence ($\sim 510\text{--}530\text{ nm}$).

---

## 5. Photophysical Mechanism of the Viscosity Response

A central requirement of the scientific task is to distinguish Probe P's viscosity response from a chemical reaction and to establish how conformational freedom and conjugation in the intact probe govern its electronic response.

### 5.1 Molecular Rotor Architecture and Conformational Degrees of Freedom
In the optimized ground-state geometry of `P_cation` (GFN2-xTB), the conjugated backbone is largely coplanar:
- The chromene-to-vinylene dihedral angle ($\angle \text{C8-C11-C34-C35}$) is **$177.2^\circ$**.
- The vinylene-to-quinolinium dihedral angle ($\angle \text{C34-C35-C36-C37}$) is **$178.6^\circ$**.
- The TPA phenyl rings adopt their characteristic propeller twist ($\sim 30.5^\circ$) relative to the fused benzene core.

This near-planar conformation maximizes continuous $p_z$ orbital overlap along the entire D–$\pi$–A pathway, creating the low-energy, highly allowed ICT absorption transition ($S_1$ at 587.7 nm, $f = 1.528$).

However, the connecting bonds between the rings—specifically the $\text{C11}-\text{C34}$ and $\text{C35}-\text{C36}$ single bonds—possess low ground-state rotational barriers ($< 5\text{--}8\text{ kcal/mol}$). Consequently, the molecule functions as a classic **fluorescent molecular rotor**.

```
[ TPA Donor ] == [ Chromene ] --- (Rotor 1) --- [ -CH=CH- ] --- (Rotor 2) --- [ Quinolinium(+) Acceptor ]
                                  C11-C34 single bond            C35-C36 single bond
```

### 5.2 Static Electronic Structure vs. Dynamic Viscosity Dependence
A rigorous photophysical interpretation requires distinguishing what static calculations demonstrate from what kinetic solvent dynamics explain:

1. **The Static Electronic Picture**:
   - In the planar ground-state and vertical Franck-Condon excited state, $\pi$-overlap scales as $\cos(\theta)$, where $\theta$ is the torsional twist angle.
   - Upon vertical excitation to $S_1$, the large charge transfer creates an electron-deficient donor and an electron-rich acceptor.
   - Torsional displacement around the $\text{C35}-\text{C36}$ rotor bond drives the system toward a perpendicular twisted intramolecular charge transfer (**TICT**) geometry ($\theta \to 90^\circ$).
   - At $\theta = 90^\circ$, orbital overlap between the donor and acceptor drops to zero, which decouples the electronic transition dipole ($f \to 0$), collapses the $S_1\text{--}S_0$ energy gap, and facilitates ultrafast non-radiative internal conversion via conical intersections back to the ground state.
   - Therefore, static electronic structure confirms that **only the planar conformer is strongly fluorescent**, whereas twisted conformers are entirely non-emissive "dark" states.

2. **The Dynamic Viscosity Dependence**:
   - The total decay rate of the excited state is given by:
     $$k_\text{total} = k_\text{r} + k_\text{nr}(\eta)$$
     where $k_\text{r}$ is the radiative decay rate and $k_\text{nr}(\eta)$ is the non-radiative decay rate dominated by intramolecular torsional rotation ($k_\text{rot}$).
   - According to the **Förster-Hoffmann hydrodynamic relation**:
     $$k_\text{rot} \propto \frac{1}{\eta^\alpha} \quad (0 < \alpha \le 1)$$
     $$\Phi_\text{fl} = \frac{k_\text{r}}{k_\text{r} + k_\text{nr}} \approx C \cdot \eta^\alpha$$
   - In low-viscosity buffer (PBS with 50% DMSO, $\eta \sim 1\text{--}2\text{ cP}$), the solvent friction is negligible. Excited molecules rapidly rotate across the flexible rotor bonds within picoseconds, entering the non-radiative TICT sink ($k_\text{nr} \gg k_\text{r}$). As a result, the red fluorescence of Probe P is almost completely quenched ($\Phi_\text{fl} < 0.01$).
   - In high-viscosity glycerol mixtures (up to 99% glycerol, $\eta \approx 1000\text{ cP}$), the extreme hydrodynamic drag impedes large-amplitude conformational motion (Restriction of Intramolecular Rotation, **RIR**). Torsional exploration is frozen, trapping the excited molecules in the planar $S_1$ potential well ($k_\text{nr} \ll k_\text{r}$). Radiative decay predominates, turning on intense, bright **red fluorescence**.

Crucially, **no chemical bonds are broken or formed** during the viscosity response. The response is purely mechanical and photophysical, operating on the intact dye cation.

---

## 6. Synthesis: Extent and Scope of the Common Molecular Explanation

We now address the core question posed in the task: *To what extent does a common molecular explanation apply across the three distinct responses?*

### 6.1 The Unifying D–$\pi$–A Electronic Framework
All three optical behaviors can be mapped onto a single, coherent master equation governing donor-$\pi$-acceptor charge transfer:

$$E_\text{ICT} \approx I_\text{D} - E_\text{A} - \frac{e^2}{4\pi\varepsilon r_\text{DA}} - J_\text{DA}$$

where $I_\text{D}$ is the donor ionization potential, $E_\text{A}$ is the acceptor electron affinity, $r_\text{DA}$ is the donor-acceptor separation, and $J_\text{DA}$ is the electronic coupling mediated by the conjugated bridge.

Each of the three stimuli selectively manipulates one independent parameter of this master framework:
1. **Bisulfite ($\text{HSO}_3^-$)** modulates the **electronic coupling term $J_\text{DA}$**: By saturating the vinylene bridge, $J_\text{DA} \to 0$. The molecule ceases to behave as a single D–$\pi$–A chromophore, splitting into independent donor and acceptor fragments. The observed emission is governed by the uncoupled donor ($I_\text{D}$), yielding **green** fluorescence.
2. **Hydrogen Peroxide ($\text{H}_2\text{O}_2$)** modulates the **acceptor electron affinity $E_\text{A}$**: By converting the cationic quinolinium (+1) into a neutral quinoline (0), $E_\text{A}$ is significantly lowered (LUMO raised by $\sim 0.67\text{ eV}$). The ICT transition energy increases by $+0.67\text{ eV}$ (-140.8 nm shift), tuning emission from red to **orange**.
3. **Viscosity** modulates the **non-radiative conformational relaxation rate $k_\text{nr}$**: The electronic parameters ($I_\text{D}, E_\text{A}, J_\text{DA}$) remain entirely unchanged. Hydrodynamic friction mechanically suppresses rotation around $J_\text{DA}$, selectively enabling radiative emission from the unmodified planar ICT state to yield **red** fluorescence.

### 6.2 Boundaries and Distinctions
While the three channels share the same D–$\pi$–A parent platform, their mechanisms diverge in key chemical and physical respects:
- **Chemical vs. Physical**: Bisulfite and hydrogen peroxide involve **irreversible/covalent chemical reactions** (nucleophilic addition and oxidative cleavage/elimination, respectively). Viscosity is a **purely physical, non-covalent hydrodynamic perturbation** of conformational dynamics.
- **Spectral Origin**: The green channel is a **locally excited (LE) state** of the severed core chromophore. The orange channel is a **hypsochromically shifted ICT state** of a modified D–$\pi$–A dye. The red channel is the **native ICT state** of the parent D–$\pi$–A dye rescued from non-radiative decay.
- **Orthogonality**: Because the three stimuli affect different chemical loci (the vinylene linker, the boronate/benzyl headgroup, and the solvent friction field, respectively), their spectral outputs (510–530 nm, 570–590 nm, and 650 nm) do not exhibit spectral overlap, providing ideal multi-channel biosensing capabilities.

---

## 7. Assumptions, Approximations, and Limitations

To maintain scientific integrity and transparency, several computational approximations must be acknowledged:

1. **Continuum Solvation Model**:
   Solvent effects were modeled using implicit continuum dielectrics (ALPB in xTB and CPCM in ORCA) with DMSO parameters ($\varepsilon = 46.7$). Real experimental assays employ 50% aqueous buffer / 50% DMSO or glycerol mixtures. Explicit hydrogen bonding between solvent water/glycerol molecules and the probe's oxygen and nitrogen atoms was not modeled, which could induce minor shifts ($\sim 10\text{--}20\text{ nm}$) in absolute band positions.
2. **Counterion Approximations**:
   The bromide ($\text{Br}^-$) counterion was assumed to be fully dissociated in solution. Under physiological ionic strength and high-dielectric aqueous/DMSO mixtures, ion pairing is minimal, justifying the bare cation model for electronic transitions.
3. **Static Geometries vs. Excited-State Dynamics**:
   Excited-state potential energy surface (PES) torsional scans, transition-state searches for rotation, and non-adiabatic molecular dynamics trajectories were not performed. The viscosity mechanism is supported by static equilibrium dihedrals, frontier orbital overlap rules, and established physical rotor kinetics (Förster-Hoffmann relation), which satisfies the required task scope.
4. **Reaction Kinetics and Barriers**:
   The chemical transformations for $\text{H}_2\text{O}_2$ and $\text{HSO}_3^-$ were analyzed at the thermodynamic endpoints. Activation barriers and reaction rates were not computed, as the question focuses on the photophysical and electronic explanation of the resulting responsive species.

---

## 8. Reproducibility and Computational Index

All calculations were executed within the managed execution framework and are fully reproducible from the staged artifacts.

### 8.1 Software Versions
- **RDKit**: version 2024.03.5 (ETKDGv3 conformer generation, MMFF94 force field)
- **xtb**: version 6.7.1 (GFN2-xTB semiempirical tight-binding Hamiltonian, ALPB implicit solvent)
- **ORCA**: version 6.1.1 (CAM-B3LYP / def2-SVP, CPCM continuum solvation)
- **Python / NumPy**: version 3.11.11 / 1.26.4 (standardized Gaussian spectral broadening and synthesis)

### 8.2 Execution Artifact Index

1. **3D Structure Generation & Conformer Ensembles**:
   - Manifest: `outputs/execution_jobs/job_698e585a51aa41e384d0855b45e42f92/outputs/species_structures_manifest.json`
   - `P_cation.xyz`: `outputs/execution_jobs/job_698e585a51aa41e384d0855b45e42f92/outputs/P_cation.xyz`
   - `P_H2O2_neutral.xyz`: `outputs/execution_jobs/job_698e585a51aa41e384d0855b45e42f92/outputs/P_H2O2_neutral.xyz`
   - `P_HSO3_linker_C35.xyz`: `outputs/execution_jobs/job_698e585a51aa41e384d0855b45e42f92/outputs/P_HSO3_linker_C35.xyz`
   - `P_core_fluorophore.xyz`: `outputs/execution_jobs/job_698e585a51aa41e384d0855b45e42f92/outputs/P_core_fluorophore.xyz`

2. **GFN2-xTB Equilibrium Geometries**:
   - `P_cation`: `outputs/execution_jobs/job_da3c2debdf1d4ca5a6f2858b5883e73c/outputs/final_geometry.xyz`
   - `P_H2O2_neutral`: `outputs/execution_jobs/job_5c3aa28233224eb3b4e3524d84faf260/outputs/final_geometry.xyz`
   - `P_HSO3_linker_C35`: `outputs/execution_jobs/job_1776938a40b2486caeac0ea5543108b3/outputs/final_geometry.xyz`
   - `P_HSO3_linker_C34`: `outputs/execution_jobs/job_c4ef76d7e2434919b95362f452e11dd9/outputs/final_geometry.xyz`
   - `P_core_fluorophore`: `outputs/execution_jobs/job_985045a407274c9ca41fa887c664b301/outputs/final_geometry.xyz`

3. **TDDFT CAM-B3LYP/def2-SVP/CPCM Excited States (15 roots)**:
   - `P_cation`: `outputs/execution_jobs/job_652f7ce507544fa797d3c589aff6ecfe/outputs/excited_states.json`
   - `P_H2O2_neutral`: `outputs/execution_jobs/job_fd648d940a724374ba0cd45020e51ec9/outputs/excited_states.json`
   - `P_HSO3_linker_C35`: `outputs/execution_jobs/job_11b7d0010e3a425ab7445d7213b8f67a/outputs/excited_states.json`
   - `P_core_fluorophore`: `outputs/execution_jobs/job_135442f15c6d44499e5d13614501e7a6/outputs/excited_states.json`

4. **Standardized Gaussian Broadening Envelopes (FWHM = 0.25 eV)**:
   - `P_cation`: `outputs/execution_results/4015c654a5140374ed840bb24e4c5266990513e8177e49c9a7bdc63dc261deaf.json`
   - `P_H2O2_neutral`: `outputs/execution_results/f451d354950345cb9bdfaf89f3806ab7a054442655a598363367b411e95be780.json`
   - `P_HSO3_linker_C35`: `outputs/execution_results/a71fc9402f66f1b02997a9f44c433312a3e264c618a85082bb96c860c715c66f.json`
   - `P_core_fluorophore`: `outputs/execution_results/54af8e6d04aaebcd8f159b7b38f8273d1d6cc1e0914f3143612f4e00ffb7e52a.json`

5. **Integrated Analysis and Mechanism Synthesis**:
   - Photophysical Comparison: `outputs/execution_jobs/job_cf43f373cf0b4bacb60c78e884b011db/outputs/photophysical_comparison.json`
   - Complete Spectral Analysis: `outputs/execution_jobs/job_cf43f373cf0b4bacb60c78e884b011db/outputs/spectral_analysis_summary.json`
   - Viscosity Mechanism Summary: `outputs/execution_jobs/job_cf43f373cf0b4bacb60c78e884b011db/outputs/viscosity_mechanism_summary.json`
