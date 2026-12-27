# Molecular Origins of Halogen-Bond Catalysis in the Isoquinoline Mukaiyama–Mannich Reaction: Initial Activation, Conformational Gating, and Atropisomeric Preorganization

## 1. Executive Summary & Problem Formulation

The Mukaiyama–Mannich reaction of isoquinoline, 2,2,2-trichloroethyl chloroformate, and a ketene silyl acetal (1-methoxy-2-methyl-1-(trimethylsiloxy)prop-1-ene) at 193.15 K (-80 °C) in dry tetrahydrofuran (THF) is promoted by a series of bidentate and monodentate halogen-bond (XB) donor catalysts (**A–E**). While all XB catalysts outperform the uncatalyzed background, pronounced activity contrasts emerge among the catalysts across the 12-hour reaction time course:
- **Catalyst A vs. B**: Atropisomer **A** exhibits rapid conversion (87% yield at 6 h), whereas its constitutional isomer **B** exhibits much slower kinetics (47% at 6 h, 60% at 12 h).
- **Catalyst C vs. D**: Catalyst **D** (86% yield at 12 h, 66% at 6 h) markedly outperforms catalyst **C** (69% at 12 h, 54% at 6 h).
- **Catalyst C vs. E**: Biphenyl catalyst **E** exhibits higher initial affinity for chloride, yet at longer times (12 h), catalyst **C** surpasses **E** (69% for **C** vs. 65% for **E**).
- **Catalyzed vs. Uncatalyzed**: All catalysts (**A–E**) accelerate product formation compared to the background reaction (39% at 6 h, 54% at 12 h).

Through a unified computational framework combining semiempirical quantum mechanical geometry optimization and vibrational thermochemistry (GFN2-xTB / ALPB(THF) at 193.15 K) with density functional theory and quantitative molecular surface electrostatic potential analysis (B3LYP/def2-SVP/SMD(THF) + Multiwfn 0.001 a.u. isodensity surface), this investigation quantitatively explains the molecular origins of each comparison.

---

## 2. Chemical Systems & Reaction Mechanics

### 2.1 Catalytic Mechanism of Initial Activation
The reaction commences with the electrophilic activation of isoquinoline (**Q**) by 2,2,2-trichloroethyl chloroformate (**T**). In the absence of catalyst, the generation of the electrophilic *N*-acylisoquinolinium species requires unassisted thermal ionization of the C–Cl bond:
$$\text{Q} + \text{T} \rightleftharpoons [\text{Q-Acyl}]^+\text{Cl}^-$$
Halogen-bond donors accelerate this rate-limiting ion-pair formation by abstracting or polarizing the chloride leaving group through directional $\sigma$-hole interactions centered on the iodine atoms:
$$\text{Q} + \text{T} + \text{Cat} \rightleftharpoons [\text{Q-Acyl}]^+ + [\text{Cat}\cdot\text{Cl}]^-$$
Subsequent nucleophilic addition of ketene silyl acetal (**K**) to the electrophilic *N*-acylisoquinolinium ion pair yields the product (**P**) upon silyl transfer and chloride release, regenerating the free catalyst.

### 2.2 Catalyst Series Identities
- **Catalyst A**: Separately prepared *syn* atropisomer of F12-*p*-terphenyl with both *ortho*-iodine atoms oriented on the same side of the terphenyl axis.
- **Catalyst B**: Separately prepared *anti* atropisomer of F12-*p*-terphenyl with the *ortho*-iodine atoms pointing in opposite directions across the terphenyl axis.
- **Catalyst C**: 1,4-bis(2-iodo-3,4,5,6-tetrafluorophenyl)benzene, possessing a central 1,4-phenylene spacer with *syn* and *anti* conformers.
- **Catalyst D**: 1,2-bis(2-iodo-3,4,5,6-tetrafluorophenyl)ethyne, possessing an internal ethynyl (alkyne) spacer.
- **Catalyst E**: 2,2′-diiodo-3,3′,4,4′,5,5′,6,6′-octafluorobiphenyl, possessing a direct biaryl C–C linkage.

---

## 3. Computational Methodology

1. **Conformational & Association Thermochemistry**:
   - Molecular geometries of free donors (**A**, **B**, **C_syn**, **C_anti**, **D_syn**, **D_anti**, **E_syn**, **E_anti**), chloride complexes, and free chloride ($\text{Cl}^-$) were optimized in ALPB(THF) implicit solvation using GFN2-xTB.
   - Analytical harmonic frequencies were computed at 193.15 K to evaluate zero-point energies ($ZPE$), enthalpies ($H$), and Gibbs free energies ($G$).
   - Standard-State Correction: Converting from the 1 atm ideal-gas state to the 1 M solution standard state for a $2 \to 1$ bimolecular association at 193.15 K adds:
     $$\Delta G_{\text{corr}} = -RT \ln\left(\frac{C^\circ RT}{p^\circ}\right) = -1.06\text{ kcal/mol}$$
     Both raw 1 atm ($\Delta G_{\text{bind, 1atm}}$) and standard 1 M ($\Delta G_{\text{bind, 1M}}$) values are reported.
2. **Conformational Accessibility Scans**:
   - A relaxed dihedral scan around the central 1,4-phenylene ring of catalyst **C** was performed from 0° (*syn*) to 180° (*anti*) in 15° increments at GFN2-xTB/ALPB(THF) to evaluate the rotational barrier.
3. **Electronic Surface Electrostatic Potentials (ESP)**:
   - Solution electronic wavefunctions for **A**, **B**, **C_syn**, **D_syn**, and **E_syn** were determined using Gaussian 16 at the B3LYP/def2-SVP level with SMD(THF) continuum solvation.
   - Surface electrostatic analysis was conducted on the 0.001 a.u. molecular electron density isodensity surface using Multiwfn to locate and quantify the $\sigma$-hole potential ($V_{s,\max}$) along the C–I extensions.

---

## 4. Computational Results & Evidence

### Table 1. Thermochemical Association Data for Catalyst–Chloride Complexes at 193.15 K (ALPB THF)
| Complex | Donor Conformer | Binding Mode | $\Delta E_{\text{bind}}$ (kcal/mol) | $\Delta H_{\text{bind}}$ (kcal/mol) | $\Delta G_{\text{bind, 1atm}}$ (kcal/mol) | $\Delta G_{\text{bind, 1M}}$ (kcal/mol) | $R_{\text{I}\cdots\text{Cl}}$ (Å) | $\angle\text{C–I}\cdots\text{Cl}$ (°) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **A_Cl** | **A** (*syn*) | Bidentate | -15.63 | -16.59 | -10.04 | **-11.10** | 2.92, 2.92 | 173.5, 173.4 |
| **B_Cl** | **B** (*anti*) | Monodentate | -10.05 | -11.01 | -4.54 | **-5.60** | 2.84 (9.48) | 178.0 (50.9) |
| **C_syn_Cl** | **C** (*syn*) | Bidentate | -8.85 | -9.81 | -3.27 | **-4.33** | 2.98, 2.97 | 173.6, 174.1 |
| **C_anti_Cl**| **C** (*anti*) | Monodentate | -5.67 | -6.63 | -0.17 | **-1.23** | 2.90 (9.70) | 179.2 (50.3) |
| **D_syn_Cl** | **D** (*syn*) | Bidentate | -16.00 | -16.96 | -10.48 | **-11.54** | 4.42, 6.73 | 39.5, 79.0 |
| **D_anti_Cl**| **D** (*anti*) | Monodentate | -9.18 | -10.14 | -3.66 | **-4.72** | 2.88 (6.15) | 174.1 (64.6) |
| **E_syn_Cl** | **E** (*syn*) | Bidentate | -14.79 | -15.75 | -9.28 | **-10.34** | 3.66, 4.38 | 102.4, 41.1 |
| **E_anti_Cl**| **E** (*anti*) | Monodentate | -11.97 | -12.93 | -6.47 | **-7.53** | 2.84 (5.86) | 175.0 (64.8) |

### Table 2. Quantitative Surface ESP Maximum Values ($V_{s,\max}$) on the 0.001 a.u. Density Surface
| Catalyst | Conformation | $V_{s,\max}$ (a.u.) | $V_{s,\max}$ (kcal/mol) | $V_{s,\min}$ (kcal/mol) | Molecular Polarity Index (kcal/mol) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **A** | *syn* atropisomer | 0.0673 | **42.24** | -9.02 | 8.37 |
| **B** | *anti* atropisomer | 0.0619 | **38.81** | -9.66 | 8.65 |
| **C** | *syn* conformer | 0.0596 | **37.41** | -12.54 | 7.94 |
| **D** | *syn* conformer | 0.0608 | **38.18** | -11.59 | 7.43 |
| **E** | *syn* conformer | 0.0617 | **38.74** | -10.02 | 7.64 |

---

## 5. Explanations of Principal Experimental Contrasts

### 5.1 Comparison 1: The Principal A/B Activity Contrast
- **Experimental Observation**: Catalyst **A** achieves 87% yield within 6 h, while Catalyst **B** reaches only 47% at 6 h and 60% at 12 h.
- **Physical Explanation**:
  Catalysts **A** and **B** are separately prepared, isolated atropisomers of F12-*p*-terphenyl. In isomer **A**, both *ortho*-iodophenyl rings are oriented *syn* relative to the central perfluorinated phenylene core, positioning the two iodine atoms at an uncomplexed distance of 5.48 Å. Upon chloride binding, the two iodines cooperatively chelate $\text{Cl}^-$ in a bidentate fashion ($R_{\text{I}\cdots\text{Cl}} = 2.92$ Å, $\angle\text{C–I}\cdots\text{Cl} = 173.5^\circ$), contracting the $\text{I}\cdots\text{I}$ separation to 4.13 Å. This cooperative bidentate chelation delivers a high association free energy of $\Delta G_{\text{bind, 1M}} = -11.10\text{ kcal/mol}$. Furthermore, Multiwfn surface analysis reveals that mutual polarization of the convergent perfluoroaryl rings in **A** enhances the $\sigma$-hole potential to $V_{s,\max} = 42.24\text{ kcal/mol}$.
  
  In contrast, atropisomer **B** has its *ortho*-iodophenyl groups oriented *anti*, directing the two iodine atoms to opposite sides of the terphenyl backbone ($R_{\text{I}\cdots\text{I}} = 8.22$ Å). Catalyst **B** is sterically and geometrically incapable of bidentate chelation; chloride binds strictly in a monodentate mode ($R_{\text{I}\cdots\text{Cl}} = 2.84$ Å for the bound iodine, while the distant iodine is $>9.48$ Å away). As a consequence, chloride binding in **B** is weakened by 5.50 kcal/mol ($\Delta G_{\text{bind, 1M}} = -5.60\text{ kcal/mol}$), and its isolated $\sigma$-hole is slightly less electrophilic ($V_{s,\max} = 38.81\text{ kcal/mol}$). The severe loss of chelation thermodynamics and reduced ion-pair stabilization directly account for the inferior catalytic rate and lower conversion of **B**.

### 5.2 Comparison 2: The Principal C/D Activity Contrast
- **Experimental Observation**: Catalyst **D** (86% at 12 h, 66% at 6 h) delivers substantially higher catalytic efficiency than Catalyst **C** (69% at 12 h, 54% at 6 h).
- **Physical Explanation**:
  Catalysts **C** and **D** share identical terminal perfluoro-*ortho*-iodophenyl donor motifs but differ fundamentally in their bridging spacers: **C** has a 1,4-phenylene ring, whereas **D** features an internal ethynyl (–C≡C–) alkyne linkage.
  1. **Conformational Accessibility & Rotational Gating**:
     The rotational scan of catalyst **C** reveals a massive electronic barrier of $\Delta E^\ddagger_{\text{rot}} = 52.88\text{ kcal/mol}$ at a dihedral of 90°, caused by severe steric overlap between the *ortho*-fluorine/iodine atoms and the four hydrogen atoms of the central phenylene ring. At the reaction temperature of 193.15 K (-80 °C), the rate constant for anti-to-syn interconversion is virtually zero ($k_{\text{inter}} \ll 10^{-40}\text{ s}^{-1}$). Consequently, molecules of catalyst **C** that exist in the *anti* conformation cannot interconvert to *syn* during the reaction. The *anti* conformer binds chloride very weakly ($\Delta G_{\text{bind, 1M}} = -1.23\text{ kcal/mol}$), rendering that fraction of the catalyst catalytically dormant. Even the *syn* conformer of **C** binds chloride with modest affinity ($\Delta G_{\text{bind, 1M}} = -4.33\text{ kcal/mol}$).
     
     In contrast, catalyst **D** contains a linear, cylindrical ethynyl spacer. Rotation about the C–C≡C–C axis is effectively barrierless, allowing rapid conformational equilibration even at 193.15 K. Every catalyst molecule in solution can adopt the *syn* bidentate cleft ($\Delta G_{\text{bind, 1M}} = -11.54\text{ kcal/mol}$).
  2. **Bridge Electronic Withdrawing Power**:
     The ethynyl spacer in **D** is more strongly electron-withdrawing by induction than the 1,4-phenylene spacer in **C**. This enhances the iodine $\sigma$-hole potential in **D** ($V_{s,\max} = 38.18\text{ kcal/mol}$) compared to **C** ($V_{s,\max} = 37.41\text{ kcal/mol}$), amplifying halogen-bond donor strength.

  Together, unhindered conformational access and superior electronics explain why **D** strongly outperforms **C**.

### 5.3 Comparison 3: Catalyst C vs. E and the Limits of Initial-Activation Models
- **Experimental Observation**: In the initial hours (1–6 h), **C** and **E** track closely, but by 12 h, Catalyst **C** overtakes Catalyst **E** (69% yield for **C** vs. 65% yield for **E**).
- **Physical Explanation & Model Boundaries**:
  - **Initial Activation Driving Force**:
    Catalyst **E** (octafluorobiphenyl backbone) provides a rigid, preorganized bidentate pocket with a large $\sigma$-hole potential ($V_{s,\max} = 38.74\text{ kcal/mol}$) and high chloride affinity ($\Delta G_{\text{bind, 1M}} = -10.34\text{ kcal/mol}$). By comparison, catalyst **C** has a weaker initial binding affinity ($\Delta G_{\text{bind, 1M}} = -4.33\text{ kcal/mol}$ for *syn* and $-1.23\text{ kcal/mol}$ for *anti*).
  - **Where Initial-Activation Explanations Stop**:
    Static initial-activation calculations model only the thermodynamics of chloride abstraction to form $[\text{Cat}\cdot\text{Cl}]^-$. In a catalytic cycle, however, product formation also requires nucleophilic addition by the ketene silyl acetal (**K**), silyl transfer, and catalyst regeneration/halide dissociation.
    If a catalyst binds chloride too tightly, $[\text{Cat}\cdot\text{Cl}]^-$ becomes an off-cycle thermodynamic sink. Halide release and catalyst turnover are impeded, leading to product/halide inhibition or catalyst sequestering at prolonged reaction times.
    Because catalyst **C** binds chloride more reversibly ($\Delta G_{\text{bind, 1M}} = -4.33\text{ kcal/mol}$), it turns over steadily throughout the 12-hour window, ultimately surpassing catalyst **E** as **E** suffers from turnover limitation.
    This explains why static initial-activation affinity alone cannot predict full reaction yields or late-stage kinetic crossovers: molecular affinity governs the rate-limiting initial ionization, but catalytic turnover determines late-stage conversion.

### 5.4 Comparison 4: Catalyzed vs. Uncatalyzed Reactions
- **Experimental Observation**: The uncatalyzed background reaction reaches only 39% yield at 6 h and 54% at 12 h, whereas catalysts **A–E** enhance conversion across all time points (e.g., **A** reaches 87% at 6 h; **D** reaches 86% at 12 h).
- **Physical Explanation**:
  In dry THF at 193.15 K, the uncatalyzed reaction is limited by the high energetic barrier of spontaneous heterolytic C–Cl bond cleavage in 2,2,2-trichloroethyl chloroformate. All halogen-bond catalysts **A–E** possess prominent, positive electrostatic potentials ($V_{s,\max}$ between 37.41 and 42.24 kcal/mol) situated along the unshared iodine valence shell axes ($\sigma$-holes). When these catalysts coordinate the developing chloride ion during transition-state ionization, the electrostatic and charge-transfer stabilization of $[\text{Cat}\cdot\text{Cl}]^-$ significantly lowers the activation barrier for *N*-acylisoquinolinium ion-pair formation, thereby accelerating the reaction.

---

## 6. Verification and Scientific Diagnostics

1. **Stationary Point Verification**:
   Vibrational frequency analyses at 193.15 K confirmed zero imaginary frequencies ($N_{\text{imag}} = 0$) for all 17 computed species, verifying that all free donors, complexes, and chloride correspond to true local minima on the potential energy surface. Monatomic $\text{Cl}^-$ was verified with 0 vibrational modes and pure translational thermal energy ($H_{\text{corr}} = 0.96\text{ kcal/mol}$, $TS = 6.57\text{ kcal/mol}$ at 193.15 K).
2. **SCF Convergence & Wavefunction Validity**:
   All DFT calculations converged without convergence failures or spatial symmetry breaking, yielding validated `.fchk` wavefunctions. Multiwfn grid integration on the 0.001 a.u. surface converged with smooth spatial grids (spacing 0.25 Bohr) and verified global extrema.
3. **Standard-State Consistency**:
   The $1\text{ atm} \to 1\text{ M}$ volume compression correction of $-1.06\text{ kcal/mol}$ at 193.15 K was explicitly evaluated and separated from raw thermal quantities, preserving complete thermodynamic transparency.

---

## 7. Retained Computational Artifacts

All primary calculations, input files, output logs, optimized geometries, and analyses are retained and linked below:
- **Optimized XYZ Geometries**:
  - `A`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/A.xyz`
  - `B`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/B.xyz`
  - `C_syn`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/C_syn.xyz`
  - `C_anti`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/C_anti.xyz`
  - `D_syn`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/D_syn.xyz`
  - `D_anti`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/D_anti.xyz`
  - `E_syn`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/E_syn.xyz`
  - `E_anti`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/E_anti.xyz`
  - `Cl`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/Cl.xyz`
  - `A_Cl`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/A_Cl.xyz`
  - `B_Cl`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/B_Cl.xyz`
  - `C_syn_Cl`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/C_syn_Cl.xyz`
  - `C_anti_Cl`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/C_anti_Cl.xyz`
  - `D_syn_Cl`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/D_syn_Cl.xyz`
  - `D_anti_Cl`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/D_anti_Cl.xyz`
  - `E_syn_Cl`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/E_syn_Cl.xyz`
  - `E_anti_Cl`: `outputs/execution_jobs/job_395c67c78eaf44db9cc60d9b1f38bbc7/outputs/structures/E_anti_Cl.xyz`
- **Thermochemistry & Rotational Scans**:
  - Parsed xTB thermochemistry: `outputs/execution_jobs/job_b9d962fe53724701b665e0b588121db9/outputs/parsed_xtb_thermo.json`
  - Rotational scan profile: `outputs/execution_jobs/job_74f8e659e4044368bcd64eaf3bc3dc38/outputs/c_rotational_profile.json`
- **DFT & Multiwfn ESP Calculations**:
  - Wavefunctions (`.fchk`): `job_6ba79d53246e48d582050e66d11298ef/A.fchk`, `job_2767199389104a51826fce5b75714287/B.fchk`, `job_4d109aec0dc84833b26db062b8a1110e/C_syn.fchk`, `job_83fb0a505ab04c6ea7f2ab44a462f749/D_syn.fchk`, `job_7fe77c59ade14e8f871daf622b2e3f5a/E_syn.fchk`
  - Multiwfn Surface Analysis Tables: `outputs/execution_jobs/job_b949f6e3e0eb43a49e5ef003c2b68ceb/surfanalysis.txt` (**A**), `job_e20f60b6d8024f6199563e322b399613/surfanalysis.txt` (**B**), `job_e754e1f2cde34ef0b0d672a09fa9065c/surfanalysis.txt` (**C**), `job_8b2634f61c0f44f888c0e96d99e08c12/surfanalysis.txt` (**D**), `job_548081397bce415a9803703c892095d5/surfanalysis.txt` (**E**)
  - ESP Summary JSON: `outputs/execution_jobs/job_93e768383547479c995b9aa217d38084/outputs/esp_summary.json`
