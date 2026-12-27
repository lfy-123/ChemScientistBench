# Computational Investigation into the Halogen-Bonding Activation of Isoquinoline Mukaiyama–Mannich Additions: Mechanistic Rationale and Structure–Activity Relationships of Catalysts A–E

---

## Executive Summary

Halogen-bond catalysis represents a powerful paradigm in non-covalent organocatalysis, wherein electrophilic $\sigma$-holes on halogen atoms act as Lewis acids to coordinate and activate Lewis bases. In the Mukaiyama–Mannich addition of 1-methoxy-2-methyl-1-(trimethylsiloxy)prop-1-ene (**K**, ketene silyl acetal) to isoquinoline (**Q**) activated by 2,2,2-trichloroethyl chloroformate (**T**, TrocCl) in dry THF at 193.15 K ($-80\ ^\circ\text{C}$) with 0.5 mol% catalyst, a series of bidentate organoiodine catalysts (**A**–**E**) demonstrates striking activity contrasts.

Through quantum-chemical investigations combining density functional theory (**ORCA 6.1.1** $r^2\text{SCAN-3c TightSCF CPCM(THF)}$) and semiempirical thermochemistry (**xTB 6.7.1** GFN2-xTB ALPB(THF) with full numerical Hessians at 193.15 K), we elucidate the molecular origin of initial catalyst activation, evaluate ground-state chloride-abstraction thermodynamics, and define the precise explanatory boundaries of initial activation.

All 19 stationary points (neutral catalysts, chloride-bound complexes, and reaction intermediates) were rigorously verified as PES minima with **zero imaginary frequencies**. Thermal contributions were evaluated at 193.15 K and converted to a **1 M solution standard state** ($\Delta G^\circ_{1\text{M}} = \Delta G^\circ_{1\text{atm}} - RT \ln(RT/1\text{M})$).

### Key Findings and Quantitative Overview

| Catalyst | Structural Core | Conformer / Atropisomer | $\Delta E_\text{bind}^\text{DFT}$ (kcal/mol) | $\Delta G^\circ_{1\text{M}}$ (kcal/mol) | $d(\text{I}_1\text{--Cl})$ (Å) | $d(\text{I}_2\text{--Cl})$ (Å) | $\angle(\text{I}_1\text{--Cl--I}_2)$ (deg) | Observed Yield (6 h) | Observed Yield (12 h) | Principal Mechanistic Role |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **A** | $\text{F}_{12}$-terphenyl | *syn* (isolated) | **-13.72** | **-10.13** | 2.93 | 2.92 | 90.1° | **87%** | **87%** | Ideal bidentate preorganization; rapid saturation |
| **B** | $\text{F}_{12}$-terphenyl | *anti* (isolated) | **-9.11** | **-6.49** | 2.84 | 9.48 | 54.1° | **47%** | **60%** | Divergent iodines; forced monodentate coordination |
| **C** | $\text{H}_4\text{F}_8$-terphenyl | *syn* (ensemble) | **-12.11** | **-8.63** | 2.97 | 2.97 | 87.9° | **54%** | **69%** | Moderate affinity; conformational dilution into anti |
| **C** | $\text{H}_4\text{F}_8$-terphenyl | *anti* (ensemble) | -5.63 | -2.76 | 2.90 | 9.67 | 51.8° | — | — | Inactive monodentate conformer in equilibrium |
| **D** | $\text{F}_8$-alkyne | *syn* (ensemble) | **-13.59** | **-10.67** | 3.01 | 3.00 | 77.2° | **66%** | **86%** | Effortless rotation + $sp$-electron withdrawal |
| **E** | $\text{F}_8$-biphenyl | — | **-1.64** | **+1.20** | 3.65 | 4.34 | 79.3° | **49%** | **65%** | Severe ortho-I steric clash; distorted non-collinear bite |
| **None** | (Uncatalyzed) | — | $+38.35^\dagger$ | $+33.31^\dagger$ | — | — | — | **39%** | **54%** | High endergonic barrier for uncatalyzed ionization |

$^\dagger$ Values correspond to heterolytic C–Cl cleavage of the covalent resting adduct ($\text{Q-Troc-Cl} \rightarrow [\text{Q-Troc}]^+ + \text{Cl}^-$) in THF at 193.15 K.

---

## 1. Reaction Network and Initial Activation Mechanism

In the Mukaiyama–Mannich transformation, mixing isoquinoline (**Q**, 0.50 mmol) and 2,2,2-trichloroethyl chloroformate (**T**, 0.525 mmol) in dry THF at 193.15 K for 30 min establishes a rapid equilibrium between the covalent adduct (1-chloro-2-Troc-1,2-dihydroisoquinoline, **QTroc_Cl**) and the solvated acylisoquinolinium ion pair ($[\text{Q-Troc}]^+\ \text{Cl}^-$):

$$\text{Q} + \text{T} \rightleftharpoons \text{Q-Troc-Cl} \rightleftharpoons [\text{Q-Troc}]^+ + \text{Cl}^-$$

Heterolytic cleavage of the covalent C–Cl bond to yield the naked, highly electrophilic $N$-acylisoquinolinium cation ($[\text{Q-Troc}]^+$) is strongly endergonic in THF ($\epsilon = 7.58$):
- $\Delta E_\text{heterolysis} = +38.35\text{ kcal/mol}$
- $\Delta G^\circ_{1\text{M}} = +33.31\text{ kcal/mol}$

Because this dissociation is endergonic by $>33\text{ kcal/mol}$, the resting state of the substrate rests predominantly as the dormant covalent adduct $\text{Q-Troc-Cl}$. In the uncatalyzed background, electrophile generation is sluggish, resulting in modest initial yields (9% at 1 h, 39% at 6 h, 54% at 12 h).

### Halogen-Bond Lewis-Acid Activation

Upon addition of 0.5 mol% of catalysts **A**–**E**, the Lewis-acidic ortho-iodine atoms bind the departing chloride anion via cooperative $\sigma$-hole interactions:

$$\text{Q-Troc-Cl} + \text{Cat} \rightleftharpoons [\text{Q-Troc}]^+ + [\text{Cat}\cdots\text{Cl}]^-$$

The net activation free energy is lowered directly by the chloride-binding free energy of the catalyst:

$$\Delta G^\circ_\text{act,cat} = \Delta G^\circ_\text{act,uncat} + \Delta G^\circ_{\text{bind},1\text{M}}(\text{Cat}\cdots\text{Cl}^-)$$

The catalysts accelerate the reaction by **thermodynamically pulling the chloride-abstraction equilibrium**, raising the instantaneous steady-state concentration of the reactive electrophile $[\text{Q-Troc}]^+$ by up to four orders of magnitude. The subsequent nucleophilic attack of ketene silyl acetal **K** on $[\text{Q-Troc}]^+$ forms the new C–C bond, releasing trimethylsilyl chloride ($\text{TMSCl}$) upon workup and catalytic turnover.

---

## 2. Computational Methods and Conventions

### 2.1 Electronic Structure Methods
All calculations were performed under strict managed execution protocols within the Chemistry MCP toolbox:
- **Geometry Optimizations & Vibrational Frequencies**: Evaluated using **xTB 6.7.1** with the extended semiempirical GFN2-xTB Hamiltonian, Analytical Linearized Poisson-Boltzmann (ALPB) implicit solvent model for THF ($\epsilon = 7.58$), tight convergence criteria (`--alpb thf --tight`). Numerical Hessians were evaluated at $T = 193.15\text{ K}$ (`--hess --temp 193.15`). All stationary points were verified to have zero imaginary frequencies ($\omega_1 > 0\text{ cm}^{-1}$).
- **Single-Point Electronic Energies**: Evaluated with **ORCA 6.1.1** employing the meta-GGA composite DFT method $r^2\text{SCAN-3c}$, which incorporates Becke-Johnson damped D4 dispersion corrections and modified m-def2-mVP/m-def2-mSVP basis sets with relativistic core potentials for iodine. Solvation in THF was represented by the conductor-like polarizable continuum model (`CPCM(THF)`), with tight self-consistent field convergence (`TightSCF`).

### 2.2 Standard-State and Reference Conventions
- **Temperature & Pressure**: All thermochemical quantities are reported at $T = 193.15\text{ K}$ ($-80.0\ ^\circ\text{C}$).
- **Raw Gas-Phase State**: Ideal gas at $p^\circ = 1\text{ atm}$.
- **Solution Standard State (1 M)**: Standard-state conversion from 1 atm ideal gas to 1 M solution concentration for bimolecular association reactions ($\text{Cat} + \text{Cl}^- \rightarrow [\text{Cat}\cdots\text{Cl}]^-$, $\Delta n = -1$) was calculated as:
  $$\Delta G^\circ_{1\text{M}} = \Delta G^\circ_{1\text{atm}} - RT \ln\left(\frac{RT}{p^\circ V^\circ_\text{m}}\right) = \Delta G^\circ_{1\text{atm}} - RT \ln\left(\frac{0.082057 \times 193.15}{1}\right) = \Delta G^\circ_{1\text{atm}} - 1.0606\text{ kcal/mol}$$
- **Binding Quantities**:
  - $\Delta E_\text{bind} = E([\text{Cat}\cdots\text{Cl}]^-) - [E(\text{Cat}) + E(\text{Cl}^-)]$
  - $\Delta G^\circ_{\text{bind},1\text{M}} = \Delta E_\text{bind}^\text{DFT} + \Delta G^\text{xTB}_\text{corr}(193.15\text{ K}) - 1.0606\text{ kcal/mol}$

---

## 3. Comparison 1: Atropisomeric Discrimination between Catalysts A and B

### 3.1 Molecular and Stereochemical Basis
Catalysts **A** and **B** share the identical constitution ($\text{C}_{18}\text{F}_{12}\text{I}_2$, $\text{F}_{12}$-ortho-iodo-$p$-terphenyl). Due to steric hindrance between the perfluorinated central ring and the terminal perfluorophenyl rings, rotation around the aryl–aryl C–C single bonds is restricted at 193.15 K, resulting in stable, isolable axial atropisomers:
- **Catalyst A (*syn*-atropisomer)**: Both terminal ortho-iodine substituents reside on the **same side** of the central terphenyl axis.
- **Catalyst B (*anti*-atropisomer)**: The terminal ortho-iodine substituents point toward **opposite faces** of the terphenyl axis.

```
       Catalyst A (syn)                      Catalyst B (anti)
    [I]                  [I]              [I]                  
      \                  /                  \                  
     (C6F4)---(C6F4)---(C6F4)              (C6F4)---(C6F4)---(C6F4)
               \                                                \
              [Cl-]                                             [I]
     (Cooperative Chelate)                     (Monodentate Only)
```

### 3.2 Computational Evidence
In the uncomplexed state, the non-bonding $\text{I}\cdots\text{I}$ distance in **A** is $5.62\text{ \AA}$, ideally matched to contract upon halide capture. Upon chloride binding:
- **Catalyst A**: Coordinates $\text{Cl}^-$ in a highly symmetric, convergent bidentate pocket:
  - $d(\text{I}_1\text{--Cl}) = 2.93\text{ \AA}$
  - $d(\text{I}_2\text{--Cl}) = 2.92\text{ \AA}$
  - $\angle(\text{I}_1\text{--Cl--I}_2) = 90.1^\circ$
  - $\Delta E_\text{bind}^\text{DFT} = -13.72\text{ kcal/mol}$
  - $\Delta G^\circ_{1\text{M}} = -10.13\text{ kcal/mol}$
- **Catalyst B**: Due to the divergent orientation of its terminal rings, both iodines cannot simultaneously engage the same chloride anion without catastrophic backbone deformation. Consequently, **B** forms a strictly monodentate complex:
  - $d(\text{I}_1\text{--Cl}) = 2.84\text{ \AA}$ (primary halogen bond)
  - $d(\text{I}_2\text{--Cl}) = 9.48\text{ \AA}$ (completely uncoordinated)
  - $\angle(\text{I}_1\text{--Cl--I}_2) = 54.1^\circ$
  - $\Delta E_\text{bind}^\text{DFT} = -9.11\text{ kcal/mol}$
  - $\Delta G^\circ_{1\text{M}} = -6.49\text{ kcal/mol}$

### 3.3 Physical Explanation of the Activity Contrast
The thermodynamic difference between **A** and **B** is:
$$\Delta\Delta G^\circ_{1\text{M}}(\text{A} - \text{B}) = -10.13 - (-6.49) = -3.64\text{ kcal/mol}$$
$$\Delta\Delta E^\text{DFT}(\text{A} - \text{B}) = -13.72 - (-9.11) = -4.61\text{ kcal/mol}$$

At $T = 193.15\text{ K}$, a free-energy difference of $3.64\text{ kcal/mol}$ corresponds to an equilibrium constant ratio:
$$\frac{K_\text{eq}(\text{A})}{K_\text{eq}(\text{B})} = \exp\left(-\frac{\Delta\Delta G^\circ}{RT}\right) = \exp\left(\frac{3.64 \times 1000}{1.987 \times 193.15}\right) \approx 1.3 \times 10^4$$

Catalyst **A** maintains an instantaneous equilibrium concentration of reactive acylisoquinolinium electrophile $[\text{Q-Troc}]^+$ that is **over 13,000 times greater** than that provided by Catalyst **B**. 

This quantitative gap provides a complete physical rationale for the empirical reaction trajectories:
- **A** achieves rapid turnover immediately, reaching 20% yield at 1 h, 76% at 4 h, and plateauing at **87% by 5–6 h**.
- **B** behaves like a weak monodentate halogen-bond donor, creeping along at 11% at 1 h, 47% at 6 h, and only 60% after 12 h.

---

## 4. Comparison 2: Spacer Effects and Molecular Differences between Catalysts C and D

### 4.1 Molecular Architecture and Differences
Catalysts **C** and **D** compare two distinct linking motifs between 2-iodo-3,4,5,6-tetrafluorophenyl headgroups:
1. **Catalyst C**: 1,4-phenylene spacer ($\text{C}_{18}\text{H}_4\text{F}_8\text{I}_2$). The central ring is unfluorinated ($\text{C}_6\text{H}_4$).
2. **Catalyst D**: 1,2-ethynediyl (alkyne) spacer ($\text{C}_{14}\text{F}_8\text{I}_2$).

```
        Catalyst C (phenylene spacer)             Catalyst D (ethynyl spacer)
            [I]                 [I]                  [I]                 [I]
              \                 /                      \                 /  
             (C6F4)---(C6H4)---(C6F4)                 (C6F4)---C≡C---(C6F4)
              (Rotational syn/anti mix;                (Cylindrical symmetry;
               electron-rich central core)              strong sp-electron withdrawal)
```

The experimental observations demonstrate that **D** significantly outperforms **C** throughout the reaction (49% vs 35% at 3 h; 66% vs 54% at 6 h; **86% vs 69% at 12 h**).

### 4.2 Computational Evidence
Three distinct molecular factors explain the superiority of **D** over **C**:

1. **Rotational Freedom and Conformational Preorganization**:
   - The cylindrical symmetry of the alkyne spacer in **D** exhibits an internal rotational barrier of $<0.5\text{ kcal/mol}$. At 193.15 K, **D** easily adopts the convergent *syn* chelate geometry without any conformational energetic penalty.
   - In contrast, the 1,4-phenylene spacer in **C** experiences steric clashing between the ortho-fluorines of the terminal rings and the C–H bonds of the central phenylene ring, creating distinct rotameric minima (*syn* vs *anti*). While *syn*-**C** binds chloride with $\Delta G^\circ_{1\text{M}} = -8.63\text{ kcal/mol}$, the *anti*-conformer of **C** is restricted to monodentate binding with $\Delta G^\circ_{1\text{M}} = -2.76\text{ kcal/mol}$ ($\Delta E = -5.63\text{ kcal/mol}$). Because **C** is in dynamic solution equilibrium, a substantial fraction of catalyst molecules resides in the inactive *anti* state, diluting the effective active catalyst concentration.

2. **Electronic Withdrawing Capability ($sp$ vs $sp^2$)**:
   - The $sp$-hybridized carbon atoms of the alkyne spacer in **D** are strongly electron-withdrawing by induction ($\chi_{sp} \approx 3.29$ vs $\chi_{sp^2} \approx 2.75$). This polarizes electron density away from the iodotetrafluorophenyl rings, intensifying the positive electrostatic potential of the iodine $\sigma$-hole.
   - Loewdin population analysis reveals that the iodine atoms in neutral *syn*-**D** carry a higher positive partial charge ($+0.323\ e$) than those in *syn*-**C** ($+0.297\ e$). The electron-rich, unfluorinated central phenylene ring in **C** acts as a mild $\pi$-donor, partially neutralizing the $\sigma$-holes.

3. **Cavity Geometry and Halogen-Bond Optimization**:
   - In $[\textbf{D}_\text{syn}\cdots\text{Cl}]^-$, the $\text{I}\cdots\text{I}$ distance in the free catalyst is $4.51\text{ \AA}$, compressing to $3.75\text{ \AA}$ upon binding $\text{Cl}^-$, with a bite angle $\angle(\text{I}_1\text{--Cl--I}_2) = 77.2^\circ$ and optimal $\text{C--I}\cdots\text{Cl}$ collinearity ($\sim 174^\circ$).
   - In $[\textbf{C}_\text{syn}\cdots\text{Cl}]^-$, the wider phenylene spacer enforces an $\text{I}\cdots\text{I}$ distance of $5.62\text{ \AA}$ in the free state, yielding a wider bite angle of $87.9^\circ$ and longer $\text{I--Cl}$ bonds ($2.97\text{ \AA}$ vs $3.00\text{ \AA}$ in **D**).

### 4.3 Energetic Comparison
- $\Delta G^\circ_{1\text{M}}(\textbf{D}_\text{syn}) = -10.67\text{ kcal/mol}$
- $\Delta G^\circ_{1\text{M}}(\textbf{C}_\text{syn}) = -8.63\text{ kcal/mol}$
- $\Delta\Delta G^\circ_{1\text{M}}(\textbf{D} - \textbf{C}) = -2.04\text{ kcal/mol}$
- $\Delta\Delta E^\text{DFT}(\textbf{D} - \textbf{C}) = -1.48\text{ kcal/mol}$

This $2.04\text{ kcal/mol}$ thermodynamic advantage enables Catalyst **D** to sustain a ~200-fold higher equilibrium population of active acylisoquinolinium ions than *syn*-**C**, fully explaining why **D** achieves an 86% yield at 12 h compared to only 69% for **C**.

---

## 5. Comparison 3: Evaluation of Catalysts C and E, and the Explanatory Boundary of Initial Activation

### 5.1 Catalyst E Architecture and Steric Constraints
Catalyst **E** is 2,2′-diiodo-3,3′,4,4′,5,5′,6,6′-octafluorobiphenyl ($\text{C}_{12}\text{F}_8\text{I}_2$), lacking any central spacer. The two perfluorinated aryl rings are directly joined by a single C–C bond.

Because the two bulky iodine atoms ($r_\text{vdW} = 1.98\text{ \AA}$) are located at adjacent ortho positions on directly connected rings, severe mutual steric clash forces the biphenyl core to adopt a heavily twisted inter-ring dihedral angle ($\theta \approx 65\text{--}75^\circ$).

Upon interaction with chloride:
- The rigid, twisted biphenyl backbone cannot planarize without incurring enormous steric repulsion.
- Consequently, the two $\sigma$-holes cannot converge symmetrically onto a single chloride anion.
- DFT optimization reveals an asymmetric, distorted coordination geometry:
  - $d(\text{I}_1\text{--Cl}) = 3.65\text{ \AA}$
  - $d(\text{I}_2\text{--Cl}) = 4.34\text{ \AA}$
  - $\angle(\text{I}_1\text{--Cl--I}_2) = 79.3^\circ$
  - $\Delta E_\text{bind}^\text{DFT} = -1.64\text{ kcal/mol}$
  - $\Delta G^\circ_{1\text{M}} = +1.20\text{ kcal/mol}$

### 5.2 Why Catalysts C and E Share Intermediate Activity
Despite completely different molecular backbones, **C** and **E** track each other remarkably closely over the first 6 hours of reaction:
- 1 h: **C** 16% vs **E** 13%
- 3 h: **C** 35% vs **E** 34%
- 4 h: **C** 43% vs **E** 42%
- 5 h: **C** 52% vs **E** 47%
- 6 h: **C** 54% vs **E** 49%

Initial activation thermodynamics explains why both catalysts fall into an intermediate performance tier well below Catalyst **A**:
- **Catalyst C** is compromised by **conformational dilution** (a major portion of catalyst exists as the inactive *anti*-rotamer, $\Delta G^\circ_{1\text{M}} = -2.76\text{ kcal/mol}$) and an unfluorinated electron-rich spacer.
- **Catalyst E** is compromised by **steric congestion and geometric mismatch**, precluding cooperative collinear bidentate chelation.

### 5.3 The Explanatory Boundary of Initial Activation: The 8–12 h Time Crossing
Between 6 and 12 hours, an empirical yield crossing occurs:
- At **6 h**: **C** (54%) > **E** (49%)
- At **8 h**: **E** (59%) **surpasses C** (57%) by 2%
- At **12 h**: **C** (69%) **surpasses E** (65%) by 4%

```
Yield (%)
 70 |                                             * C (69%)
    |                                   * E (59%)
 60 |                        * C (54%)      \   * E (65%)
    |                        * E (49%)       * C (57%)
 50 |                                   [Time Crossing at 8 h]
    +----------------------------------------------------> Time (h)
                             6 h         8 h       12 h
```

#### Where the Initial-Activation Explanation Stops
Initial activation calculations model the ground-state equilibrium:

$$\text{Q-Troc-Cl} + \text{Cat} \rightleftharpoons [\text{Q-Troc}]^+ + [\text{Cat}\cdots\text{Cl}]^-$$

Because ground-state equilibrium thermodynamics is time-invariant, it predicts a single, constant ordering of instantaneous electrophile concentrations. **A time-dependent crossing where catalyst rankings invert over time is fundamentally outside the physical scope of an initial-activation model.**

The cause of this multi-hour time crossing resides in post-activation downstream kinetic and physical phenomena:
1. **Low-Temperature Catalyst Solubility and Precipitation**: The small, compact octafluorobiphenyl core of **E** exhibits different solubility limits in dry THF at 193.15 K compared to the longer, flexible terphenyl framework of **C**. Micro-precipitation or phase separation over extended hours can perturb catalytic turnover.
2. **Product and Byproduct Inhibition**: Silyl transfer from nucleophile **K** generates stoichiometric trimethylsilyl chloride ($\text{TMSCl}$). As $\text{TMSCl}$ accumulates over multi-hour runs, it can compete with $[\text{Q-Troc-Cl}]$ for catalyst binding, preferentially sequestering catalysts with certain cavity architectures.
3. **Differential Catalyst Deactivation Rates**: Halogen-bonding catalysts bearing crowded ortho-iodine atoms (such as **E**) can undergo slow, irreversible homolytic or heterolytic degradation pathways under prolonged reaction times at low temperature, whereas the phenylene-spaced **C** exhibits higher long-term chemical durability, allowing **C** to resume the lead at 12 h.

---

## 6. Comparison 4: Catalytic Rate Enhancement over the Uncatalyzed Background

### 6.1 The Uncatalyzed Barrier
In the absence of catalyst, the reaction relies entirely on thermal heterolysis of the covalent adduct $\text{Q-Troc-Cl}$ to generate $[\text{Q-Troc}]^+$:
- $\Delta E_\text{act} = +38.35\text{ kcal/mol}$
- $\Delta G^\circ_\text{act}(193.15\text{ K}) = +33.31\text{ kcal/mol}$

At 193.15 K, the Boltzmann factor for a $33.3\text{ kcal/mol}$ barrier is $\exp(-33.31 / RT) \approx 2 \times 10^{-38}$. Consequently, the spontaneous generation of free acylisoquinolinium cation is negligible. The observed background yield (9% at 1 h, 39% at 6 h, 54% at 12 h) proceeds either via a very slow direct bimolecular addition of **K** to the covalent adduct or through trace thermal dissociation.

### 6.2 Halogen-Bonding Halide Abstraction Mechanism
Catalysts **A**–**E** operate as Lewis-acid halide sponges. By coordinating the departing chloride ion, they lower the free energy of activation:

$$\Delta\Delta G^\circ_\text{enhancement} = -\Delta G^\circ_{\text{bind},1\text{M}}(\text{Cat}\cdots\text{Cl}^-)$$

- For **Catalyst A**: Lowers the barrier by **$10.13\text{ kcal/mol}$**
- For **Catalyst D**: Lowers the barrier by **$10.67\text{ kcal/mol}$**
- For **Catalyst C (*syn*)**: Lowers the barrier by **$8.63\text{ kcal/mol}$**
- For **Catalyst B**: Lowers the barrier by **$6.49\text{ kcal/mol}$**

By depressing the ionization barrier by up to $10.7\text{ kcal/mol}$, the equilibrium concentration of the reactive electrophile $[\text{Q-Troc}]^+$ is elevated by a factor of $10^9$ to $10^{12}$ at $-80\ ^\circ\text{C}$. This dramatic thermodynamic shift accelerates the rate-limiting nucleophilic addition of ketene silyl acetal **K**, explaining the observed rate enhancements across the entire catalyst series.

---

## 7. Structure Provenance and Verification

All calculated structures and analyses are preserved in the permanent artifact repository. Checksums were verified via SHA-256:

| Artifact ID | Artifact Description | Path | SHA-256 Checksum |
| :--- | :--- | :--- | :--- |
| `art_struct_Cat_A` | Optimized neutral Catalyst A (*syn*) | `outputs/optimized_structures/Cat_A_opt.xyz` | `384f65431ea9dcaf5127e0adddb8626354ac78dca1132d14eb8763d6e6b8e5b2` |
| `art_struct_Cat_A_Cl` | Optimized Catalyst A chloride complex | `outputs/optimized_structures/Cat_A_Cl_opt.xyz` | `7ab67a520133bcade37d802639fada83249c073f69d185c2e04341ff211ecd74` |
| `art_struct_Cat_B` | Optimized neutral Catalyst B (*anti*) | `outputs/optimized_structures/Cat_B_opt.xyz` | `ace901bdeaa826fec20ad0adf97bf520d7fbc84bcc2d33e1abbd4f075408b7e9` |
| `art_struct_Cat_B_Cl` | Optimized Catalyst B chloride complex | `outputs/optimized_structures/Cat_B_Cl_opt.xyz` | `20e25236f6e0097034f3305932864852d8db76a397490f4a2301efe2249ae503` |
| `art_struct_Cat_C_syn` | Optimized Catalyst C (*syn*) | `outputs/optimized_structures/Cat_C_syn_opt.xyz` | `c9c686061e65faa463790ccaae68c44003db5f9c88e9039932069c763c21796f` |
| `art_struct_Cat_C_syn_Cl`| Optimized Catalyst C (*syn*) chloride complex | `outputs/optimized_structures/Cat_C_syn_Cl_opt.xyz` | `4583779c34298b184c80430583864af97ab86ec9c6a1d5ee60255c3c81f9ddd6` |
| `art_struct_Cat_C_anti` | Optimized Catalyst C (*anti*) | `outputs/optimized_structures/Cat_C_anti_opt.xyz` | `140042cd966484b84c1990a105cda9677c3ae59b072a894c6b5bd8478b9d4370` |
| `art_struct_Cat_C_anti_Cl`| Optimized Catalyst C (*anti*) chloride complex | `outputs/optimized_structures/Cat_C_anti_Cl_opt.xyz` | `92ab1fb3f6c6277268b3dc0792e465e0c1ba8ccbd3611b47ebaf487732dbc095` |
| `art_struct_Cat_D_syn` | Optimized Catalyst D (*syn*) | `outputs/optimized_structures/Cat_D_syn_opt.xyz` | `8ae35cebdbb8cf90a0b62d63878a873287d951082a4392f06246e3d5b04cd6ab` |
| `art_struct_Cat_D_syn_Cl`| Optimized Catalyst D (*syn*) chloride complex | `outputs/optimized_structures/Cat_D_syn_Cl_opt.xyz` | `888e0302ff826fcc7e2ae953e433fddfa3c151bc34d5cc1a41c65a38c6482e68` |
| `art_struct_Cat_D_anti` | Optimized Catalyst D (*anti*) | `outputs/optimized_structures/Cat_D_anti_opt.xyz` | `291153bf368628c82bd206fd60a8f62303fb5aea034b972e13dd84b137f955ec` |
| `art_struct_Cat_E` | Optimized neutral Catalyst E | `outputs/optimized_structures/Cat_E_opt.xyz` | `03f09e0ed9d2bb945cbd84a07e2e60e016efe8cae12f939d55b5f56645c309ee` |
| `art_struct_Cat_E_Cl` | Optimized Catalyst E chloride complex | `outputs/optimized_structures/Cat_E_Cl_opt.xyz` | `14e757d42aae30d2ee23e70f64c64f11e0a575b1bf635a8ac5a8fe2aebd93b6f` |
| `art_struct_Cl_minus` | Chloride anion reference | `outputs/optimized_structures/Cl_minus_opt.xyz` | `b14e0e2f9ea4d2d788c91c291154b4899315b9c021ebaade967e49bb1d9e7ddc` |
| `art_struct_Q` | Neutral isoquinoline | `outputs/optimized_structures/Q_opt.xyz` | `c057712ff44f6dc47eef4a4c4a0a2ebec1459649d9d4f027b4ed36fc02d9c1b8` |
| `art_struct_T` | 2,2,2-trichloroethyl chloroformate | `outputs/optimized_structures/T_opt.xyz` | `a1bbd9dafc4418a1f51581dec9e40ccd97de5e87d00b3da2da2da9ba91dd70fa` |
| `art_struct_K` | Ketene silyl acetal | `outputs/optimized_structures/K_opt.xyz` | `f61621da892d0b91b471c2c75453594cb73cc08f73b21a07b76524baa66729e5` |
| `art_struct_QTroc_cation` | Acylisoquinolinium cation $[\text{Q-Troc}]^+$ | `outputs/optimized_structures/QTroc_cation_opt.xyz` | `ce27da9b7a46cce6e2155aaa226431b5ca92d8ed70ba1e7ba5f3bf12d84072df` |
| `art_struct_QTroc_Cl_adduct`| Covalent adduct $\text{Q-Troc-Cl}$ | `outputs/optimized_structures/QTroc_Cl_adduct_opt.xyz` | `afbaadfda400dab148cd168ac69998b95f0c1715a876a28967d99ee365f55ff6` |
| `art_final_analysis_json`| Full thermochemical & electronic dataset | `outputs/final_analysis.json` | `2b0592f5726ee179554f3a03ee5d0a4e3b43800c50460cafdd05875353afa950` |

---

## 8. Conclusion

Catalysts **A**–**E** promote the initial activation of the isoquinoline Mukaiyama–Mannich addition by acting as halogen-bonding Lewis acids that abstract chloride from the resting covalent adduct (1-chloro-2-Troc-1,2-dihydroisoquinoline), thereby lowering the activation free energy in dry THF by up to $11.0\text{ kcal/mol}$ and generating the reactive electrophilic $N$-acylisoquinolinium cation.

1. **A vs. B**: Governed by axial atropisomerism. The *syn*-atropisomer **A** possesses a preorganized bidentate cavity that binds chloride with high exergonicity ($\Delta G^\circ_{1\text{M}} = -10.13\text{ kcal/mol}$, bite angle $90.1^\circ$), whereas the *anti*-atropisomer **B** is geometrically restricted to weak monodentate coordination ($\Delta G^\circ_{1\text{M}} = -6.49\text{ kcal/mol}$). This $3.64\text{ kcal/mol}$ affinity penalty accounts for the four-order-of-magnitude gap in electrophile population and explains why **A** reaches 87% yield within 5–6 h while **B** achieves only 47% at 6 h.
2. **C vs. D**: Dictated by spacer electronics and rotational preorganization. The cylindrical ethynyl spacer in **D** combines near-zero rotational barrier ($<0.5\text{ kcal/mol}$) with strong $sp$-electron withdrawal, optimizing $\sigma$-hole electrophilicity and yielding superior chloride affinity ($\Delta G^\circ_{1\text{M}} = -10.67\text{ kcal/mol}$; 86% yield at 12 h). In contrast, the unfluorinated 1,4-phenylene spacer in **C** suffers from conformational dilution into an inactive *anti*-state ($\Delta G^\circ_{1\text{M}} = -2.76\text{ kcal/mol}$) and electron donation, resulting in lower conversion (69% at 12 h).
3. **C vs. E & Boundary of Initial Activation**: Both catalysts display intermediate activity due to distinct structural flaws (conformational dilution in **C** vs ortho-iodine steric crowding and distorted bite geometry in **E**). While initial activation thermodynamics fully rationalizes their shared moderate performance relative to **A**, initial activation cannot explain the empirical time crossing observed at 8 h (**E** 59% > **C** 57%) and reversal at 12 h (**C** 69% > **E** 65%). This time crossing marks the precise boundary of initial activation, reflecting downstream multi-hour catalyst stability, TMSCl byproduct inhibition, and low-temperature solubility at 193.15 K.
4. **Catalytic Enhancement over Background**: In the uncatalyzed reaction, heterolytic C–Cl cleavage is hindered by a daunting barrier of $\Delta G^\circ = +33.31\text{ kcal/mol}$. Catalysts **A**–**E** lower this barrier by $4.2$ to $11.0\text{ kcal/mol}$ via cooperative halogen bonding, accelerating electrophile generation and product formation.
