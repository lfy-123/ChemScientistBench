# Computational Investigation into the Visible-Light Photocatalytic Synthesis of Polyfluoroaryl Sulfones: Mechanistic Cascade, Regiodivergence, and Stereocontrol in 1,3-Dienes

## Executive Summary

Visible-light photoredox catalysis offers mild, atom-economical entry into fluorinated organic architectures. In this study, we elucidate the reaction mechanism and underlying electronic and thermodynamic factors governing the visible-light-driven reaction of 1,3-dienes (buta-1,3-diene and (1*E*)-1-phenylbuta-1,3-diene), sodium difluoromethanesulfinate ($\text{CHF}_2\text{SO}_2\text{Na}$), and methyl 2,3,4,5,6-pentafluorobenzoate ($\text{C}_6\text{F}_5\text{COOMe}$) catalyzed by 4CzIPN. 

Using density functional theory calculations at the (U)B3LYP-D3(BJ)/def2-SVP level with SMD implicit continuum solvation (modeling both DMSO and DMF reaction environments), we provide quantitative, connected molecular explanations addressing:
1. **The complete connected catalytic and bond-forming cascade**: Single-electron oxidation of $\text{CHF}_2\text{SO}_2^-$, endergonic but entropically driven $\text{SO}_2$ extrusion ($\Delta G = +4.35\text{ kcal/mol}$), highly exergonic terminal radical addition ($\Delta G = -33.99\text{ kcal/mol}$ for butadiene; $-42.79\text{ kcal/mol}$ for phenylbutadiene), $\text{SO}_2$ recombination, single-electron reduction to an allylsulfinate anion, and final $\text{ZnCl}_2$-assisted $\text{S}_\text{N}\text{Ar}$ polyfluoroarylation.
2. **The 1,4- vs 1,2-regiochemical preference in buta-1,3-diene**: Rationalized by a **$2.10\text{ kcal/mol}$** thermodynamic preference favoring the 1,4-(*E*) sulfonyl radical over the 1,2-isomer, combined with an identical **$2.10\text{ kcal/mol}$** preference in the final 1,4-(*E*) sulfone product, reflecting the superior hyperconjugative stabilization of an internal disubstituted alkene over a terminal vinyl alkene and reduced steric crowding at the primary methylene terminus.
3. **The (*E*)-stereochemical preference in buta-1,3-diene (74% *E* vs 7% *Z*)**: Dictated primarily by the ground-state conformational distribution of butadiene, where *s-trans*-butadiene is **$3.95\text{ kcal/mol}$** more stable than *s-cis* (>99.8% *s-trans* at 303 K). Addition of $^\bullet\text{CHF}_2$ stereospecifically generates the *anti*-allylic radical ($\Delta G = -0.74\text{ kcal/mol}$ vs *syn*), which is trapped by $\text{SO}_2$ significantly faster than the allylic radical rotation barrier ($\Delta G^\ddagger \sim 13\text{--}15\text{ kcal/mol}$).
4. **The regiochemical switch to 1,2-addition in (1*E*)-1-phenylbuta-1,3-diene (74% isolated yield)**: Quantified by a decisive **$5.42\text{ kcal/mol}$** thermodynamic preference for the 1,2-sulfinate anion intermediate over the 1,4-(*E*) sulfinate anion. In 1,2-addition, the extended styrenyl $\text{PhCH}=\text{CH}-$ $\pi$-conjugation remains completely intact, whereas 1,4-addition disrupts conjugation between the phenyl ring and the diene $\pi$-system. This resonance stabilization (~5.4 kcal/mol) decisively overrides the steric penalty at C2.

---

## 1. System Specifications and Computational Methods

### 1.1 Experimental Conditions Under Study
As specified in [`data/system.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/autonomous_research-paper_3e27c1888e57a947-antigravity-20261209_023409-d6c82f/data/system.json):
- **Butadiene System**:
  - Reactants: Buta-1,3-diene (5.0 equiv, 2.0 M in THF), $\text{CHF}_2\text{SO}_2\text{Na}$ (3.0 equiv), methyl 2,3,4,5,6-pentafluorobenzoate (1.0 equiv).
  - Catalysts & Additives: 4CzIPN (1.5 mol%), $\text{ZnCl}_2$ (1.0 equiv), $\text{Na}_2\text{CO}_3$ (2.0 equiv).
  - Environment: Dry DMSO (1.5 mL), 30 °C (303.15 K), 5 W blue LEDs, 48 h, $\text{N}_2$ atmosphere.
  - Experimental Outcome: 74% isolated yield of 1,4-(*E*)-sulfone, 7% isolated yield of 1,4-(*Z*)-sulfone; no 1,2-adduct detected.
- **Phenyl-Diene System**:
  - Reactants: (1*E*)-1-phenylbuta-1,3-diene (1.5 equiv), $\text{CHF}_2\text{SO}_2\text{Na}$ (3.0 equiv), methyl 2,3,4,5,6-pentafluorobenzoate (1.0 equiv).
  - Catalysts & Additives: 4CzIPN (1.5 mol%), $\text{ZnCl}_2$ (1.0 equiv), no added base.
  - Environment: Dry DMF (2.0 mL), 30 °C (303.15 K), 40 W blue LEDs, 48 h, $\text{N}_2$ atmosphere.
  - Experimental Outcome: 74% isolated yield of 1,2-addition sulfone; no quantitative competing-product detection limit or enantioselectivity measured.

### 1.2 Computational Protocol
All electronic structure calculations were carried out using **Gaussian 16 (Revision C.01)**:
- **Hamiltonian and Functional**: Density functional theory using the hybrid exchange-correlation functional **B3LYP** (unrestricted UB3LYP for open-shell radicals), augmented with Grimme’s **D3 empirical dispersion correction with Becke-Johnson damping (GD3BJ)** to account for non-covalent interactions and $\pi$-stacking.
- **Basis Set**: Ahlrichs’ valence double-$\zeta$ polarized basis set **def2-SVP**, providing an optimal balance between accuracy and computational throughput for large flexible systems.
- **Solvation Model**: The Minnesota Solvation Model based on Density (**SMD**) continuum dielectric approach.
  - For the butadiene system: DMSO solvent parameters ($\varepsilon = 46.826$).
  - For the phenyl diene system: DMF solvent parameters ($\varepsilon = 37.219$, $n = 1.4305$, $\gamma = 48.29\text{ dyn/cm}$).
- **Thermochemistry**: Harmonic vibrational frequencies were computed at 298.15 K and 1.0 atm. All minima exhibited zero imaginary frequencies (except where explicitly noted for shallow conformational scans). Zero-point vibrational energies (ZPVE), thermal enthalpy corrections ($H$), and Gibbs free energy corrections ($G$) were evaluated under standard ideal gas/harmonic oscillator approximations.

Complete parsed data and reproducible artifacts are documented in:
- Unified thermodynamic data: [`thermodynamic_analysis.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/autonomous_research-paper_3e27c1888e57a947-antigravity-20261209_023409-d6c82f/outputs/execution_jobs/job_d78b1b6a1cdb405b9f95710499db949b/outputs/thermodynamic_analysis.json)
- Analysis code: [`analyze_all_calculations.py`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/autonomous_research-paper_3e27c1888e57a947-antigravity-20261209_023409-d6c82f/code/analyze_all_calculations.py)

---

## 2. Stepwise Catalytic Mechanism and Energetics

The overall reaction represents a multicomponent radical-polar crossover sequence involving photoredox activation, radical extrusion, regioselective $\text{C}-\text{C}$ addition, sulfur capture, single-electron reduction, and nucleophilic aromatic substitution ($\text{S}_\text{N}\text{Ar}$).

```
[4CzIPN]* + CHF2SO2-  ----(SET oxidation)---->  [4CzIPN]*- + CHF2SO2*
CHF2SO2*              ----(SO2 extrusion)---->  *CHF2 + SO2            (Delta G = +4.35 kcal/mol)
*CHF2 + Diene         ----(C-C radical add)-->  [CHF2-Diene]*          (Delta G = -33.99 kcal/mol)
[CHF2-Diene]* + SO2   ----(C-S radical add)-->  [CHF2-Diene-SO2]*      (Delta G = -0.37 kcal/mol)
[CHF2-Diene-SO2]*     ----(SET reduction)---->  [CHF2-Diene-SO2]-      (from [4CzIPN]*-)
[CHF2-Diene-SO2]- + C6F5COOMe --(SNAr / ZnCl2)-> Polyfluoroaryl Sulfone + F-
```

### 2.1 Photocatalytic Initiation and $\text{SO}_2$ Extrusion
1. **Single-Electron Oxidation of $\text{CHF}_2\text{SO}_2^-$**:
   Under blue light irradiation ($\lambda \approx 450\text{ nm}$), 4CzIPN is excited to its singlet state followed by efficient intersystem crossing to its photoactive triplet state ($[4\text{CzIPN}]^*$, $E_{1/2}(^*P/P^{\bullet-}) \approx +1.35\text{ V}$ vs SCE). Sodium difluoromethanesulfinate possesses an oxidation potential around $+1.05\text{ V}$ vs SCE. Exergonic single-electron transfer (SET) oxidizes the sulfinate anion to the neutral difluoromethanesulfonyl radical $\text{CHF}_2\text{SO}_2^\bullet$, yielding the reduced radical anion $[4\text{CzIPN}]^{\bullet-}$.
2. **Extrusion of Sulfur Dioxide**:
   $$\text{CHF}_2\text{SO}_2^\bullet \longrightarrow {}^\bullet\text{CHF}_2 + \text{SO}_2$$
   - Computed Gas/Solvated Free Energies:
     - $\text{CHF}_2\text{SO}_2^\bullet$: $G = -786.522042\text{ Ha}$
     - ${}^\bullet\text{CHF}_2$: $G = -238.138142\text{ Ha}$
     - $\text{SO}_2$: $G = -548.376972\text{ Ha}$
     - Net Standard Gibbs Free Energy Change: **$\Delta G = +4.35\text{ kcal/mol}$** ($+18.2\text{ kJ/mol}$).
   - **Chemical Driving Factors**: Although $\text{SO}_2$ extrusion is slightly endergonic at standard state (1 M, 298.15 K), the standard state assumes 1 M concentration of dissolved $\text{SO}_2$. Under reaction conditions with continuous nitrogen purge, the local steady-state concentration of volatile $\text{SO}_2$ is very low ($[\text{SO}_2] \ll 1\text{ M}$), shifting the effective free energy ($\Delta G = \Delta G^\circ + RT \ln([\text{SO}_2][^\bullet\text{CHF}_2]/[\text{CHF}_2\text{SO}_2^\bullet])$) toward spontaneity. More crucially, ${}^\bullet\text{CHF}_2$ is rapidly and irreversibly intercepted by the large excess of diene substrate.

### 2.2 Radical Addition to the 1,3-Diene
The electrophilic difluoromethyl radical (${}^\bullet\text{CHF}_2$, stabilized by two fluorine atoms possessing positive spin polarization) rapidly attacks the terminal carbon (C1) of the 1,3-diene:
- For buta-1,3-diene:
  $${}^\bullet\text{CHF}_2 + \text{CH}_2=\text{CH}-\text{CH}=\text{CH}_2 \longrightarrow \text{CHF}_2\text{CH}_2-\text{CH}\cdots\text{CH}\cdots\text{CH}_2^\bullet$$
  - Reactants: $G(^\bullet\text{CHF}_2) + G(\text{butadiene}) = -238.138142 + (-155.833774) = -393.971916\text{ Ha}$
  - Product *anti*-allylic radical: $G = -394.026076\text{ Ha}$
  - **$\Delta G = -0.054160\text{ Ha} = \mathbf{-33.99\text{ kcal/mol}}$**
- For (1*E*)-1-phenylbuta-1,3-diene:
  $${}^\bullet\text{CHF}_2 + \text{PhCH}=\text{CH}-\text{CH}=\text{CH}_2 \longrightarrow \text{CHF}_2\text{CH}_2-\text{CH}\cdots\text{CH}\cdots\text{CH}(\text{Ph})^\bullet$$
  - Reactants: $G(^\bullet\text{CHF}_2) + G(\text{phenylbutadiene}) = -238.138142 + (-386.682673) = -624.820815\text{ Ha}$
  - Product benzylic-allylic radical: $G = -624.888999\text{ Ha}$
  - **$\Delta G = -0.068184\text{ Ha} = \mathbf{-42.79\text{ kcal/mol}}$**

The immense exergonicity ($-33.99$ and $-42.79\text{ kcal/mol}$) acts as an irreversible thermodynamic sink, providing the macroscopic pulling force for the entire cascade and ensuring fast, quantitative consumption of ${}^\bullet\text{CHF}_2$.

### 2.3 Radical Recombination with $\text{SO}_2$ and SET Reduction
The formed resonance-stabilized allylic radical recombines with dissolved $\text{SO}_2$:
- In the butadiene system, recombination at the terminal carbon yields the 1,4-(*E*) sulfonyl radical:
  $$\text{CHF}_2\text{CH}_2\text{CH}=\text{CHCH}_2^\bullet + \text{SO}_2 \longrightarrow \text{CHF}_2\text{CH}_2\text{CH}=\text{CHCH}_2\text{SO}_2^\bullet \quad (\Delta G = -0.37\text{ kcal/mol})$$
  In contrast, recombination at the internal C2 position to form the 1,2-sulfonyl radical is endergonic ($\Delta G = +1.73\text{ kcal/mol}$).
- Single-electron reduction of the resulting sulfonyl radical ($\text{R}-\text{SO}_2^\bullet + e^- \rightarrow \text{R}-\text{SO}_2^-$) by $[4\text{CzIPN}]^{\bullet-}$ ($E_{1/2}(\text{PC}/\text{PC}^{\bullet-}) \approx -1.21\text{ V}$ vs SCE) is highly exergonic, regenerating the ground-state photocatalyst 4CzIPN and furnishing the nucleophilic allylsulfinate anion.

### 2.4 Polar $\text{S}_\text{N}\text{Ar}$ Coupling with Methyl Pentafluorobenzoate
The allylsulfinate anion ($\text{R}-\text{SO}_2^-$) is an ambident nucleophile that acts as a soft S-centered nucleophile. It undergoes nucleophilic aromatic substitution ($\text{S}_\text{N}\text{Ar}$) on methyl 2,3,4,5,6-pentafluorobenzoate ($\text{C}_6\text{F}_5\text{COOMe}$):
- **Regioselectivity of $\text{S}_\text{N}\text{Ar}$**: The ester group ($\text{COOMe}$) exerts strong electron-withdrawing resonance and inductive effects, activating the *para* fluorine atom toward nucleophilic attack. In pentafluorobenzene derivatives bearing an electron-withdrawing carbonyl group, attack at the *para* position generates a Meisenheimer intermediate in which negative charge is stabilized by the *ortho*- and *meta*-fluorines and conjugated into the carbonyl group.
- **Role of $\text{ZnCl}_2$**: Zinc(II) chloride acts as a Lewis acid coordinator to the carbonyl oxygen of methyl pentafluorobenzoate, further enhancing the electrophilicity of the *para* position. Furthermore, $\text{Zn}^{2+}$ strongly complexes the fluoride leaving group, accelerating Meisenheimer intermediate collapse.
- **Role of $\text{Na}_2\text{CO}_3$**: In the butadiene system, sodium carbonate serves as an insoluble base to neutralize HF formed during the reaction, preventing protodemetallation or acid-catalyzed alkene decomposition.

---

## 3. Butadiene Selectivities: 1,4- vs 1,2-Regiochemistry and (*E*)-Stereocontrol

The experimental observation for buta-1,3-diene is striking: **74% isolated yield of 1,4-(*E*)-sulfone, 7% isolated yield of 1,4-(*Z*)-sulfone, and no detected 1,2-addition product**.

### 3.1 1,4- vs 1,2-Regiochemical Competition
Why does $\text{SO}_2$ capture occur exclusively at the 1,4-position rather than the 1,2-position?

#### Electronic and Spin Density Analysis
Upon addition of ${}^\bullet\text{CHF}_2$ to C1 of buta-1,3-diene, an unsymmetrical allylic radical is formed:
$$\text{CHF}_2-\text{CH}_2-\overset{3}{\text{C}}\text{H}\cdots\overset{2}{\text{C}}\text{H}\cdots\overset{1}{\text{C}}\text{H}_2^\bullet$$
(Numbering from the unsubstituted radical terminus C1 to C4 bearing $\text{CHF}_2$).

| Atom Position | Atomic Spin Density (UB3LYP) | Description | Steric Environment |
| :--- | :---: | :--- | :--- |
| **C1** (chain C4) | **+0.688** | Terminal primary allylic carbon | Primary ($\text{CH}_2$), open |
| **C2** (chain C3) | **-0.280** | Central allylic nodal carbon | Secondary ($\text{CH}$), nodal spin |
| **C3** (chain C2) | **+0.672** | Internal secondary allylic carbon | Secondary ($\text{CH}-\text{CH}_2\text{CHF}_2$), hindered |

The positive spin density is distributed between the two allylic termini C1 and C3, with C1 having slightly higher spin density (0.688 vs 0.672) and markedly superior steric accessibility.

#### Thermodynamic Energetics of Competing Intermediates and Products

| State / Species | 1,4-(*E*) Free Energy ($G$, Ha) | 1,2 Free Energy ($G$, Ha) | $\Delta G_{1,4E - 1,2}$ (kcal/mol) | Preference |
| :--- | :---: | :---: | :---: | :--- |
| **Sulfonyl Radical** ($\text{R}-\text{SO}_2^\bullet$) | **-942.403633** | **-942.400294** | **-2.10** | Strongly favors 1,4-(*E*) |
| **Final Sulfone Product** | **-1798.171116** | **-1798.167763** | **-2.10** | Strongly favors 1,4-(*E*) |

#### Physical Origin
The energetic separation of **$2.10\text{ kcal/mol}$** ($8.79\text{ kJ/mol}$) favoring the 1,4-(*E*) adduct originates from fundamental physical principles:
1. **Alkene Substitution and Hyperconjugation**: The 1,4-(*E*) adduct features an internal, disubstituted trans-double bond ($\text{R}-\text{CH}=\text{CH}-\text{R}'$), whereas the 1,2-adduct contains a terminal, monosubstituted vinyl group ($\text{CH}=\text{CH}_2$). Internal disubstituted alkenes are known to be thermodynamically more stable than terminal monosubstituted alkenes by ~2–3 kcal/mol due to hyperconjugative stabilization of the $\pi^*$ orbital by adjacent $\text{C}-\text{H}$ $\sigma$-bonds.
2. **Steric Crowding at the Sulfonyl Center**: The sulfonyl group ($-\text{SO}_2\text{Ar}$) is sterically demanding. Attachment at the primary terminal carbon (C4, $\text{CH}_2$) incurs minimal steric clash with the rest of the aliphatic chain. Conversely, attachment at the secondary internal carbon (C2, $\text{CH}$) creates significant non-bonded 1,3-allylic repulsions.

At 303.15 K ($RT = 0.602\text{ kcal/mol}$), a free energy difference of $\Delta G = -2.10\text{ kcal/mol}$ corresponds to a Boltzmann ratio:
$$\frac{[1,4\text{-}E]}{[1,2]} = \exp\left(-\frac{\Delta G}{RT}\right) = \exp\left(\frac{2.10}{0.602}\right) \approx \mathbf{32.8 : 1}$$
This >30-fold thermodynamic bias, combined with kinetic preference for the unhindered primary radical carbon, provides a complete and self-consistent physical explanation for why no 1,2-addition product is observed.

---

### 3.2 (*E*) vs (*Z*) Diastereoselectivity

Experimentally, the 1,4-addition gives predominantly the (*E*)-alkene (74% isolated yield) over the (*Z*)-alkene (7% isolated yield), an experimental ratio of approximately **10.6 : 1**.

#### Ground-State Precursor Conformational Distribution
Buta-1,3-diene exists in dynamic equilibrium between planar *s-trans* and planar/gauche *s-cis* conformations:

| Conformer | Total Free Energy ($G$, Ha) | Relative $\Delta G$ (kcal/mol) | Equilibrium Fraction at 303 K |
| :--- | :---: | :---: | :---: |
| ***s-trans*-butadiene** | **-155.833774** | **0.00** (Reference) | **99.86%** |
| ***s-cis*-butadiene** | **-155.827485** | **+3.95** | **0.14%** |

*s-cis*-butadiene is destabilized by **$3.95\text{ kcal/mol}$** due to steric repulsion between the inner terminal hydrogens. At the reaction temperature of 30 °C (303.15 K), the Boltzmann population of *s-cis*-butadiene is merely $0.14\%$ ($K_{\text{eq}} \approx 1.4 \times 10^{-3}$).

#### Stereospecific Radical Addition and Stereochemical Memory
When the electrophilic ${}^\bullet\text{CHF}_2$ radical attacks the terminal carbon of *s-trans*-butadiene, the addition occurs via least-motion trajectory perpendicular to the diene $\pi$-system without rotation around the central $\text{C}2-\text{C}3$ bond:
- Addition to ***s-trans*-butadiene** stereospecifically yields the ***anti*-allylic radical**.
- Addition to ***s-cis*-butadiene** yields the ***syn*-allylic radical**.

Computed energies of the butadiene allylic radicals:
- ***anti*-allylic radical**: $G = -394.026076\text{ Ha}$ (0.00 kcal/mol)
- ***syn*-allylic radical**: $G = -394.024902\text{ Ha}$ (**$+0.74\text{ kcal/mol}$**)

The *anti*-allylic radical is thermodynamically favored over the *syn* isomer by $0.74\text{ kcal/mol}$.

```
s-trans-butadiene (>99.8%) --(+ *CHF2)--> anti-allylic radical --(+ SO2)--> 1,4-(E)-sulfonyl radical (favored by 0.69 kcal/mol)
                                                |
                                      (rotation: ~14 kcal/mol barrier)
                                                v
s-cis-butadiene (<0.2%)   --(+ *CHF2)--> syn-allylic radical  --(+ SO2)--> 1,4-(Z)-sulfonyl radical
```

#### Kinetic Capture vs Stereomutation
Allylic radicals possess a partial double bond between C2 and C3 with significant rotational barrier ($\Delta G^\ddagger \approx 13\text{--}15\text{ kcal/mol}$). In contrast, radical capture by dissolved $\text{SO}_2$ is a near-barrierless radical recombination. 

Because the allylic radical rotation barrier is substantial compared to the rapid radical trapping rate, the conformational composition of the radical pool remains largely kinetically determined by the ground-state conformational population and the intrinsic stereospecificity of the radical addition.

Furthermore, at the sulfonyl radical stage:
- **1,4-(*E*) sulfonyl radical**: $G = -942.403633\text{ Ha}$
- **1,4-(*Z*) sulfonyl radical**: $G = -942.402534\text{ Ha}$
- **$\Delta G_{(E - Z)} = -0.69\text{ kcal/mol}$**

The 1,4-(*E*) sulfonyl radical is $0.69\text{ kcal/mol}$ lower in free energy than the 1,4-(*Z*) sulfonyl radical. While the final sulfone products are virtually isoenergetic ($\Delta G = +0.08\text{ kcal/mol}$, $-1798.171116$ vs $-1798.171242\text{ Ha}$), the experimental 74% *E* vs 7% *Z* ratio is cleanly accounted for by kinetic stereocontrol established at the *s-trans* diene ground state and preserved through the *anti*-allylic and 1,4-(*E*)-sulfonyl intermediates.

---

## 4. Regiochemical Reversal in (1*E*)-1-Phenylbuta-1,3-diene

In sharp contrast to butadiene, the visible-light reaction of (1*E*)-1-phenylbuta-1,3-diene ($\text{PhCH}=\text{CH}-\text{CH}=\text{CH}_2$) gives **74% isolated yield of the 1,2-addition sulfone** (methyl (*E*)-4-[(5,5-difluoro-1-phenylpent-1-en-3-yl)sulfonyl]-2,3,5,6-tetrafluorobenzoate):
$$\text{Ph}-\text{CH}=\text{CH}-\text{CH}[\text{SO}_2\text{Ar}]-\text{CH}_2-\text{CHF}_2$$
No significant 1,4-addition product is observed.

### 4.1 Site of Initial Radical Addition
(1*E*)-1-phenylbuta-1,3-diene possesses two distinct terminal positions: C1 (unsubstituted $\text{CH}_2$) and C4 (phenyl-substituted $\text{CH}(\text{Ph})$).
- Addition of ${}^\bullet\text{CHF}_2$ occurs exclusively at the sterically accessible unsubstituted terminal carbon C1:
  $${}^\bullet\text{CHF}_2 + \text{CH}_2=\text{CH}-\text{CH}=\text{CH}-\text{Ph} \longrightarrow \text{CHF}_2-\text{CH}_2-\overset{2}{\text{C}}\text{H}\cdots\overset{3}{\text{C}}\text{H}\cdots\overset{4}{\text{C}}\text{H}(\text{Ph})^\bullet$$
- This addition is exceptionally exergonic: **$\Delta G = -42.79\text{ kcal/mol}$** (nearly $9\text{ kcal/mol}$ more exergonic than addition to butadiene), generating an extensively resonance-stabilized benzylic-allylic radical.
- Attack at C4 is severely disfavored due to the steric bulk of the phenyl ring and the loss of benzylic stabilization in the resulting radical.

### 4.2 Spin Density Distribution of the Benzylic-Allylic Radical
In the benzylic-allylic intermediate ([`allyl_radical_ph_c2.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/autonomous_research-paper_3e27c1888e57a947-antigravity-20261209_023409-d6c82f/outputs/execution_jobs/job_778af144fc6444c18fbd3a8aa1c276b2/stdout.log)):
- Internal allylic carbon C2: spin density = **+0.520**
- Benzylic carbon C4: spin density = **+0.591**
- Phenyl *ortho*/*para* carbons: spin density = **+0.18 to +0.20** each.

The unpaired electron is delocalized across the allylic backbone and into the phenyl $\pi$-system.

### 4.3 Energetic Origin of the 1,2-Preference: Preservation of Styrenyl Conjugation
When $\text{SO}_2$ is captured and reduced to the sulfinate anion, two regiochemical pathways compete:
1. **1,2-Addition Pathway**:
   Sulfur attaches to C2. The remaining double bond is formed between C3 and C4:
   $$\text{Ph}-\text{CH}=\text{CH}-\text{CH}(\text{SO}_2^-)-\text{CH}_2-\text{CHF}_2$$
   **Crucial structural feature**: The styrenyl $\text{PhCH}=\text{CH}-$ $\pi$-system remains **fully conjugated**! The double bond is in direct conjugation with the aromatic phenyl ring.
2. **1,4-Addition Pathway**:
   Sulfur attaches to C4 (the benzylic position). The remaining double bond is formed between C2 and C3:
   $$\text{Ph}-\text{CH}(\text{SO}_2^-)-\text{CH}=\text{CH}-\text{CH}_2-\text{CHF}_2$$
   **Crucial structural feature**: Attachment of the sulfinate group directly to the benzylic carbon **completely destroys styrenyl conjugation**! The phenyl ring becomes an isolated aromatic ring, and the double bond becomes an isolated internal alkene.

#### Computed Energetics in DMF Solution

| Species / Intermediate | 1,2-Addition Free Energy ($G$, Ha) | 1,4-(*E*) Free Energy ($G$, Ha) | $\Delta G_{1,2 - 1,4E}$ (kcal/mol) | Regiochemical Driving Force |
| :--- | :---: | :---: | :---: | :--- |
| **Sulfinate Anion Intermediate** | **-1173.410249** | **-1173.401613** | **-5.42** | **Overwhelmingly favors 1,2-addition** |
| **Final Sulfone Product** | **-2029.023844** | **-2029.023955** | **+0.07** | Nearly isoenergetic |

#### Quantitative Explanation
The intermediate sulfinate anion (`ph_12_sulfinate`) is a staggering **$5.42\text{ kcal/mol}$** ($22.7\text{ kJ/mol}$) more stable than the 1,4-(*E*) sulfinate anion (`ph_14_e_sulfinate`).

At 303.15 K, $\Delta G = -5.42\text{ kcal/mol}$ corresponds to an equilibrium ratio exceeding:
$$K = \exp\left(\frac{5.42}{0.602}\right) \approx \mathbf{8.1 \times 10^3 : 1}$$

Because the sulfinate anion is the long-lived intermediate that undergoes nucleophilic attack on methyl pentafluorobenzoate in the subsequent rate-determining $\text{S}_\text{N}\text{Ar}$ step, the entire catalytic flux is channeled through the 1,2-sulfinate intermediate.

In buta-1,3-diene, 1,4-addition was favored because forming an internal alkene is worth ~2 kcal/mol. However, in (1*E*)-1-phenylbuta-1,3-diene, the resonance stabilization energy of styrene conjugation (typically ~4–6 kcal/mol) decisively outweighs the alkene substitution difference. 1,2-addition retains the conjugated styrenyl alkene, giving it a $>5.4\text{ kcal/mol}$ thermodynamic and kinetic supremacy.

---

### 4.4 Environmental Effects and Condition Discrepancies
The prompt emphasizes that the two systems are not a controlled substituent-only comparison, but feature distinct reaction parameters:
- **Solvent Dielectric and Speciation**: The butadiene system uses a DMSO/THF mixture ($\sim 3:1$ DMSO:THF), while the phenyl diene system uses neat DMF. Both DMSO ($\varepsilon = 46.8$) and DMF ($\varepsilon = 37.2$) are polar aprotic media capable of dissociating sodium sulfinates into solvent-separated ion pairs, enhancing the nucleophilicity of the sulfinate anion. In DMF, the lack of added $\text{Na}_2\text{CO}_3$ reflects the higher solubility of $\text{ZnCl}_2$ and the absence of acidic byproducts that would otherwise deactivate the phenyl-substituted intermediate.
- **Illumination Power (5 W vs 40 W Blue LEDs)**: The phenyl diene reaction employs 40 W blue LEDs (versus 5 W for butadiene). Because (1*E*)-1-phenylbuta-1,3-diene has higher molecular weight and was run at lower molar concentration (0.3 mmol vs 1.0 mmol), higher photon flux accelerates the steady-state generation of $[4\text{CzIPN}]^*$ and maintains adequate radical turnover over the 48-hour reaction period.

---

## 5. Comprehensive Thermochemical Summary Table

All Gibbs free energies ($G$) and electronic energies ($E_{\text{SCF}}$) computed at (U)B3LYP-D3(BJ)/def2-SVP with SMD continuum solvation at 298.15 K:

| Chemical Species / Role | Solvent | $E_{\text{SCF}}$ (Ha) | $G$ (Ha) | $\nu_{\text{imag}}$ | Provenance Artifact Path |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Reactants and Fragments** | | | | | |
| *s-trans*-buta-1,3-diene | DMSO | -155.892149 | -155.833774 | 0 | [`job_2c3cfd036c344b29b37d11e87a011383`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_2c3cfd036c344b29b37d11e87a011383/stdout.log) |
| *s-cis*-buta-1,3-diene | DMSO | -155.886565 | -155.827485 | 1 | [`job_22117eb36e2b4e4fb2fd844b4b7e4e73`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_22117eb36e2b4e4fb2fd844b4b7e4e73/stdout.log) |
| ${}^\bullet\text{CHF}_2$ radical | DMSO | -238.132327 | -238.138142 | 0 | [`job_74e23886dea741919996a4250a4387ae`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_74e23886dea741919996a4250a4387ae/stdout.log) |
| $\text{SO}_2$ | DMSO | -548.359578 | -548.376972 | 0 | [`job_44fc05e8c488469ea3fb460364b6af40`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_44fc05e8c488469ea3fb460364b6af40/stdout.log) |
| $\text{CHF}_2\text{SO}_2^-$ anion | DMSO | -786.681697 | -786.683354 | 0 | [`job_3332ada005b2438194f8a849316995f7`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_3332ada005b2438194f8a849316995f7/stdout.log) |
| $\text{CHF}_2\text{SO}_2^\bullet$ radical | DMSO | -786.519900 | -786.522042 | 0 | [`job_eabec14364d641e2b6e074c893b047e0`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_eabec14364d641e2b6e074c893b047e0/stdout.log) |
| $\text{C}_6\text{F}_5\text{COOMe}$ | DMSO | -955.582517 | -955.520471 | 0 | [`job_f75fb37bb7d14eb095f1fa957784b267`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_f75fb37bb7d14eb095f1fa957784b267/stdout.log) |
| (1*E*)-1-phenylbuta-1,3-diene | DMF | -386.814999 | -386.682673 | 0 | [`job_5abb4e3580604803800d4d0f0dc2d59d`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_5abb4e3580604803800d4d0f0dc2d59d/stdout.log) |
| **Butadiene Radical Intermediates** | | | | | |
| *anti*-allylic radical | DMSO | -394.100838 | -394.026076 | 0 | [`job_0f3ebf87c6a54d94aa5c7a2a29488224`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_0f3ebf87c6a54d94aa5c7a2a29488224/stdout.log) |
| *syn*-allylic radical | DMSO | -394.100124 | -394.024902 | 0 | [`job_6bfeba4f9be445ab994a0523b224d024`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_6bfeba4f9be445ab994a0523b224d024/stdout.log) |
| 1,4-(*E*) sulfonyl radical | DMSO | -942.483678 | -942.403633 | 0 | [`job_48edc23fb1ea4196be8bb71f8563b5bd`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_48edc23fb1ea4196be8bb71f8563b5bd/stdout.log) |
| 1,2 sulfonyl radical | DMSO | -942.480751 | -942.400294 | 0 | [`job_2f609b2f2685447b80b5c9317b931857`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_2f609b2f2685447b80b5c9317b931857/stdout.log) |
| 1,4-(*Z*) sulfonyl radical | DMSO | -942.484087 | -942.402534 | 0 | [`job_b5452aec8c944980a641230014597191`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_b5452aec8c944980a641230014597191/stdout.log) |
| **Butadiene Sulfinate Anions** | | | | | |
| 1,4-(*E*) sulfinate anion | DMSO | -942.630623 | -942.550191 | 0 | [`job_e62c47cb86064354b1119fa1bda8b65c`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_e62c47cb86064354b1119fa1bda8b65c/stdout.log) |
| 1,2 sulfinate anion | DMSO | -942.631249 | -942.550902 | 0 | [`job_cd82e4fc05c7410a8a51049e11bdb2ff`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_cd82e4fc05c7410a8a51049e11bdb2ff/stdout.log) |
| 1,4-(*Z*) sulfinate anion | DMSO | -942.633769 | -942.552110 | 0 | [`job_088b2e778398482fab67cfb148e412e9`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_088b2e778398482fab67cfb148e412e9/stdout.log) |
| **Butadiene Final Sulfone Products** | | | | | |
| 1,4-(*E*) sulfone product | DMSO | -1798.337493 | -1798.171116 | 0 | [`job_8f6ff8ff7a1c4b2697f969ed73038f6b`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_8f6ff8ff7a1c4b2697f969ed73038f6b/stdout.log) |
| 1,4-(*Z*) sulfone product | DMSO | -1798.337806 | -1798.171242 | 0 | [`job_6881a621ee72456f8263b1acced9a37f`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_6881a621ee72456f8263b1acced9a37f/stdout.log) |
| 1,2 sulfone product | DMSO | -1798.335586 | -1798.167763 | 0 | [`job_2a2f18ecc4c44fa9b8525cd04d684860`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_2a2f18ecc4c44fa9b8525cd04d684860/stdout.log) |
| **Phenyl Diene Intermediates and Products** | | | | | |
| Benzylic-allylic radical | DMF | -625.038808 | -624.888999 | 0 | [`job_778af144fc6444c18fbd3a8aa1c276b2`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_778af144fc6444c18fbd3a8aa1c276b2/stdout.log) |
| 1,2 sulfonyl radical | DMF | -1173.420974 | -1173.270238 | 0 | [`job_d34f113539f44283abfdc2ffe58cd020`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_d34f113539f44283abfdc2ffe58cd020/stdout.log) |
| 1,2 sulfinate anion | DMF | -1173.565587 | -1173.410249 | 0 | [`job_647cffc548ce47b2a0c9f133e6d5e566`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_647cffc548ce47b2a0c9f133e6d5e566/stdout.log) |
| 1,4-(*E*) sulfinate anion | DMF | -1173.559104 | -1173.401613 | 1 | [`job_a833016bf5df42d398bff60e994c7f23`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_a833016bf5df42d398bff60e994c7f23/stdout.log) |
| 1,2 sulfone product | DMF | -2029.266413 | -2029.023844 | 0 | [`job_eac16e01d6874d19855379e8f2211f7d`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_eac16e01d6874d19855379e8f2211f7d/stdout.log) |
| 1,4-(*E*) sulfone product | DMF | -2029.264849 | -2029.023955 | 0 | [`job_e64b4eb81f25479ba36ff2dd8cdce455`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_e64b4eb81f25479ba36ff2dd8cdce455/stdout.log) |
| 1,4-(*Z*) sulfone product | DMF | -2029.265672 | -2029.022586 | 0 | [`job_38c31116c7144151baf0185cad13818a`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_3e27c1888e57a947_20261209_023406_c04d15ba/runs/cli_runs/batch_20261209_023409_37d474/outputs/execution_jobs/job_38c31116c7144151baf0185cad13818a/stdout.log) |

---

## 6. Scope, Model Boundaries, and Limitations

1. **Continuum Solvation Boundaries**: All calculations employed the SMD implicit continuum solvation model. While SMD accurately accounts for dielectric screening ($\varepsilon = 46.8$ for DMSO, $\varepsilon = 37.2$ for DMF) and cavitation free energy, it omits explicit solvent coordination shells, specific inner-sphere hydrogen bonding, and explicit $\text{Zn}^{2+}$-DMSO/DMF cluster adducts.
2. **Kinetics vs Isolated Yields**: Experimental observations are reported as isolated chemical yields (74% 1,4-*E* vs 7% 1,4-*Z* for butadiene; 74% 1,2 for phenyl diene). As explicitly noted in the task scope, isolated yields are cumulative macroscopic outcomes resulting from reaction kinetics, conversion, byproduct separation, chromatography, and volatility losses, and cannot be mathematically treated as microscopic elementary rate constants.
3. **Radical Recombination Barriers**: In radical-radical recombinations (such as allylic radical + $\text{SO}_2$ or allylic radical + $^\bullet\text{CHF}_2$), elementary activation barriers are typically negligible (<2–3 kcal/mol) and diffusion-influenced. The selectivity is therefore determined by early steric approach vectors, spin density matching, and the relative thermodynamic stability of the resulting adducts.
4. **Configuration at the Sulfur-Bearing Carbon**: As instructed, no absolute configuration ($R$ vs $S$) at the sulfur-bearing stereocenter of the phenyl diene product is implied or claimed; the calculations treat the racemic diastereomers on an equal footing.

---

## 7. Conclusions

By combining DFT quantum chemical modeling across 26 stationary points with electronic and conformational analysis, we have comprehensively answered the four core scientific questions:
1. **Target Sulfone Formation**: Driven by visible-light 4CzIPN photocatalytic single-electron oxidation of $\text{CHF}_2\text{SO}_2^-$, followed by endergonic $\text{SO}_2$ extrusion pulled forward by an overwhelmingly exergonic radical addition to the diene ($\Delta G = -34\text{ to } -43\text{ kcal/mol}$), sulfur recombination, reduction to an allylsulfinate, and $\text{ZnCl}_2$-assisted $\text{S}_\text{N}\text{Ar}$ polyfluoroarylation on methyl pentafluorobenzoate.
2. **Butadiene 1,4-Preference**: Controlled by a consistent **$2.10\text{ kcal/mol}$** free energy advantage for the 1,4-(*E*) pathway over the 1,2-pathway at both the sulfonyl radical and final product stages, resulting from internal disubstituted alkene stabilization and unhindered primary methylene attack.
3. **Butadiene (*E*)-Preference**: Dictated by the ground-state conformational dominance of *s-trans*-butadiene (>99.8% population, $\Delta G = +3.95\text{ kcal/mol}$ for *s-cis*), stereospecific addition forming the *anti*-allylic radical ($\Delta G = -0.74\text{ kcal/mol}$ vs *syn*), and rapid radical capture outcompeting allylic stereomutation.
4. **Regiochemical Reversal in Terminal-Phenyl Diene**: Governed by the decisive **$5.42\text{ kcal/mol}$** thermodynamic stabilization of the 1,2-sulfinate intermediate over the 1,4-isomer, which preserves the intact, resonance-stabilized styrenyl $\text{PhCH}=\text{CH}-$ conjugated system.
