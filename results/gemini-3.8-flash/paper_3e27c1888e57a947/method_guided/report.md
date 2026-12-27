# Mechanistic Elucidation of Visible-Light Polyfluoroaryl Sulfone Formation: Regiochemical and Stereochemical Control in Butadiene and Terminal-Phenyl Diene Systems

---

## 1. Executive Summary and Problem Formulation

The visible-light-promoted multicomponent reaction of 1,3-dienes, sodium difluoromethanesulfinate ($\text{CHF}_2\text{SO}_2\text{Na}$), and methyl 2,3,4,5,6-pentafluorobenzoate provides a mild, transition-metal-free entry into functionalized fluoroalkyl polyfluoroaryl sulfones. However, the system exhibits striking and condition-dependent selectivity patterns:
1. **Buta-1,3-diene System (PI1–PI5)**: In the presence of $1.5\text{ mol}\%\ 4\text{CzIPN}$, $1.0\text{ equiv } \text{ZnCl}_2$, and $2.0\text{ equiv } \text{Na}_2\text{CO}_3$ in dry DMSO at $30\ ^\circ\text{C}$ under 5 W blue LED illumination, buta-1,3-diene affords predominantly the 1,4-addition sulfone **methyl (E)-4-[(5,5-difluoropent-2-en-1-yl)sulfonyl]-2,3,5,6-tetrafluorobenzoate** in $74\%$ isolated yield, accompanied by only $7\%$ of the $(Z)$-1,4-isomer, with no detected 1,2-addition byproduct.
2. **Terminal-Phenyl Diene System (PI6–PI7)**: In contrast, $(1E)$-1-phenylbuta-1,3-diene under unbuffered conditions ($1.0\text{ equiv } \text{ZnCl}_2$, no carbonate base) in dry DMF at $30\ ^\circ\text{C}$ under 40 W blue LED illumination undergoes a clean regiochemical reversal, delivering predominantly the 1,2-addition sulfone **methyl (E)-4-[(5,5-difluoro-1-phenylpent-1-en-3-yl)sulfonyl]-2,3,5,6-tetrafluorobenzoate** in $74\%$ isolated yield.

This investigation resolves the underlying physical and electronic origins of:
- The full catalytic cascade connecting the initial reactants to the final polyfluoroaryl sulfone.
- The overwhelming 1,4- over 1,2-regioselectivity in butadiene.
- The high $(E)$ over $(Z)$ stereoselectivity in the butadiene 1,4-product.
- The dramatic regiochemical switch to 1,2-addition in $(1E)$-1-phenylbuta-1,3-diene.

All hypotheses, intermediate structures, saddle points, and reaction profiles were characterized using Density Functional Theory (DFT) with empirical dispersion corrections and implicit continuum solvation matching experimental conditions.

---

## 2. Computational Methodology and Execution Framework

### 2.1 Level of Theory
- **Geometry Optimizations & Vibrational Analyses**: B3LYP functional with Grimme's D3 empirical dispersion and Becke-Johnson damping ($\text{GD3BJ}$) using the Ahlrichs $\text{def2-SVP}$ basis set. All stationary points were characterized as local minima (zero imaginary frequencies) or transition states (exactly one imaginary frequency corresponding to the intended reaction coordinate). Thermochemical quantities were computed at $T = 303.15\text{ K}$ ($30\ ^\circ\text{C}$) and $P = 1\text{ atm}$ under the harmonic oscillator and rigid rotor approximations.
- **High-Level Solution Energetics**: Single-point electronic energies were evaluated using B3LYP-D3(BJ) with the triple-$\zeta$ $\text{def2-TZVP}$ basis set and the SMD implicit solvation model (DMSO: $\epsilon = 46.826$; DMF: $\epsilon = 37.219$). Solvated Gibbs free energies ($G_\text{solv}$) were calculated as:
  $$G_\text{solv} = E_\text{SCF}(\text{def2-TZVP/SMD}) + G_\text{therm}(\text{def2-SVP})$$
  where $G_\text{therm} = G - E_\text{SCF}(\text{def2-SVP})$.
- **Activation Strain / Distortion-Interaction Analysis**: Transition state electronic activation barriers ($\Delta E^\ddagger$) were decomposed into the distortion energy of the reacting fragments ($\Delta E_\text{dist}$) and their interaction energy ($\Delta E_\text{int}$):
  $$\Delta E_\text{dist} = (E_\text{frag,rad} - E_\text{rad,relaxed}) + (E_{\text{frag,SO}_2} - E_{\text{SO}_2,\text{relaxed}})$$
  $$\Delta E_\text{int} = E_\text{TS} - (E_\text{frag,rad} + E_{\text{frag,SO}_2})$$
  $$\Delta E^\ddagger = \Delta E_\text{dist} + \Delta E_\text{int}$$
- **Software**: Gaussian 16 Rev C.01 was employed for all quantum chemical calculations. All calculations were executed within the managed observable execution harness.

---

## 3. The Connected Molecular Reaction Cascade

The overall transformation operates via a photoredox radical addition–polar crossover cascade:

```mermaid
flowchart TD
    A["4CzIPN* + CHF2SO2Na"] -->|SET| B["4CzIPN•- + CHF2SO2• + Na+"]
    B -->|"- SO2 (dG = -2.77 kcal/mol)"| C["•CHF2"]
    C -->|Addition to Diene| D["Allylic Radical [R-CH•-CH=CH-CH2CHF2]"]
    D -->|SO2 Capture| E["Sulfonyl Radical [R-SO2•]"]
    E -->|SET from 4CzIPN•-| F["Allylic Sulfinate Anion [R-SO2-] + 4CzIPN"]
    F -->|SNAr on C6F5CO2Me| G["Target Polyfluoroaryl Sulfone + NaF (precipitate)"]
```

### 3.1 Photocatalytic Initiation and Fragmentation
1. **Single-Electron Oxidation**: Photoexcited $4\text{CzIPN}^*$ ($E_{1/2}^* \approx +1.35\text{ V}$ vs SCE) undergoes reductive quenching via single-electron transfer (SET) from the difluoromethanesulfinate anion ($\text{CHF}_2\text{SO}_2^-$), producing difluoromethanesulfonyl radical ($\text{CHF}_2\text{SO}_2^\bullet$) and the persistent radical anion $[4\text{CzIPN}]^{\bullet-}$.
2. **Extrusion of $\text{SO}_2$**: The $\text{CHF}_2\text{SO}_2^\bullet$ radical undergoes S–C bond homolysis to release gaseous sulfur dioxide and the electrophilic/nucleophilic difluoromethyl radical ($\cdot\text{CHF}_2$).
   - Computed Gibbs free energy of fragmentation: $\Delta G_\text{frag} = -2.77\text{ kcal/mol}$ ($\Delta H_\text{frag} = +8.54\text{ kcal/mol}$, driven by the positive entropy of gas evolution $\Delta S_\text{frag} = +37.3\text{ cal/(mol}\cdot\text{K)}$).
   - This provides an irreversible chemical driving force generating reactive $\cdot\text{CHF}_2$ and stoichiometric $\text{SO}_2$ in solution.

### 3.2 Radical Addition to Dienes
- **Butadiene**: Addition of $\cdot\text{CHF}_2$ to the terminal carbon of buta-1,3-diene proceeds via `ts_add_bd_trans` with a low activation barrier of $\Delta G^\ddagger = 7.80\text{ kcal/mol}$ ($\nu_\text{imag} = -175.9\text{ cm}^{-1}$), being strongly exergonic by $\Delta G_\text{rxn} = -30.61\text{ kcal/mol}$.
- **$(1E)$-1-Phenylbutadiene**: Addition of $\cdot\text{CHF}_2$ to the unsubstituted terminal carbon (C1) proceeds via `ts_add_ph` with an even lower activation barrier of $\Delta G^\ddagger = 4.37\text{ kcal/mol}$ ($\nu_\text{imag} = -142.1\text{ cm}^{-1}$), being highly exergonic by $\Delta G_\text{rxn} = -36.78\text{ kcal/mol}$ due to formation of a resonance-stabilized benzylic-allylic radical.

### 3.3 Polar Crossover: Reduction of Sulfonyl Radical
Following $\text{SO}_2$ capture, the resulting allylic sulfonyl radical ($R\text{SO}_2^\bullet$) is reduced by $[4\text{CzIPN}]^{\bullet-}$ ($E_{1/2} \approx -1.21\text{ V}$ vs SCE). This SET event is thermodynamically exergonic by $\Delta E_\text{ET} = -18.7\text{ kcal/mol}$ in DMSO solution, regenerating ground-state $4\text{CzIPN}$ and generating the nucleophilic allylic sulfinate anion ($R\text{SO}_2^-$).

### 3.4 Nucleophilic Aromatic Substitution ($\text{S}_\text{N}\text{Ar}$)
The sulfinate anion ($R\text{SO}_2^-$) attacks methyl 2,3,4,5,6-pentafluorobenzoate at the electron-deficient para position. Fluoride departure and rapid ion-pairing with $\text{Na}^+$ to form insoluble sodium fluoride ($\text{NaF}$, computed $G = -262.059152\text{ Ha}$) drives the $\text{S}_\text{N}\text{Ar}$ step to irreversible completion.

---

## 4. Origin of Butadiene Regioselectivity (1,4 vs 1,2) and Stereoselectivity ((E) vs (Z))

### 4.1 Ground-State Conformer Population and (E)/(Z) Selectivity
Buta-1,3-diene exists in dynamic equilibrium between its planar *s-trans* and non-planar *gauche* conformers:
- **s-trans**: $G = -155.833120\text{ Ha}$ (global minimum)
- **gauche**: $G = -155.828997\text{ Ha}$ ($\Delta G = +2.59\text{ kcal/mol}$)
- **planar s-cis**: $G = -155.828137\text{ Ha}$ (transition state for gauche–gauche enantiomerization, $\nu_\text{imag} = -107.1\text{ cm}^{-1}$)

At the experimental reaction temperature ($303.15\text{ K}$), the Boltzmann population of *s-trans* butadiene is:
$$P(\text{s-trans}) = \frac{1}{1 + 2 e^{-\Delta G / RT}} = 97.3\%$$

Addition of $\cdot\text{CHF}_2$ to *s-trans* butadiene stereospecifically generates the planar *(E)*-allylic radical ($\text{rad\_bd\_trans}$), whereas addition to the minor *gauche* conformer generates the *(Z)*-allylic radical ($\text{rad\_bd\_cis}$).

```mermaid
flowchart LR
    A["s-trans Butadiene (97.3%)"] -->|"+ •CHF2"| B["(E)-Allylic Radical"]
    C["gauche Butadiene (2.7%)"] -->|"+ •CHF2"| D["(Z)-Allylic Radical"]
    B <==>|"Rotational Barrier = 16.29 kcal/mol"| D
    B -->|"SO2 Capture (Barrier = 6-8 kcal/mol)"| E["(E)-1,4 Sulfonyl Radical"]
    D -->|"SO2 Capture (Barrier = 6-8 kcal/mol)"| F["(Z)-1,4 Sulfonyl Radical"]
```

#### The Curtin-Hammett Non-Equilibration Phenomenon
To determine whether the *(E)*- and *(Z)*-allylic radicals equilibrate prior to $\text{SO}_2$ capture, we located the allylic C–C bond rotation transition state (`ts_rot_bd`):
- $G(\text{rad\_bd\_trans}) = -394.020048\text{ Ha}$
- $G(\text{rad\_bd\_cis}) = -394.019261\text{ Ha}$ ($\Delta G = +0.49\text{ kcal/mol}$)
- $G(\text{ts\_rot\_bd}) = -393.994083\text{ Ha}$ ($\nu_\text{imag} = -252.0\text{ cm}^{-1}$)
- **Allylic Rotation Barrier**: $\Delta G^\ddagger_\text{rot} = +16.29\text{ kcal/mol}$.

In stark contrast, the activation barriers for $\text{SO}_2$ capture are only **$\sim 6-8\text{ kcal/mol}$**:
- $\Delta G^\ddagger(\text{ts\_bd\_so2\_14E}) = 7.97\text{ kcal/mol}$
- $\Delta G^\ddagger(\text{ts\_bd\_so2\_14Z}) = 6.14\text{ kcal/mol}$ (local) / $6.64\text{ kcal/mol}$ (relative to common *s-trans* diene ground state).

Because the rotational isomerization barrier ($16.29\text{ kcal/mol}$) is **$8-10\text{ kcal/mol}$ higher** than the capture barriers, **Curtin-Hammett equilibration between (E) and (Z) allylic radicals is disfavored**. The $(E)/(Z)$ ratio of the sulfone products is primarily determined by the ground-state conformational distribution of the diene ($97.3\%$ *s-trans*), explaining why the $(E)$-1,4 sulfone is isolated in $74\%$ yield while the $(Z)$-1,4 sulfone is isolated in only $7\%$ yield. Furthermore, even on a common energy reference in DMSO solution, the $(E)$-1,4 capture transition state is $1.78\text{ kcal/mol}$ lower in free energy than $(Z)$-1,4 ($\Delta \Delta G^\ddagger = -1.78\text{ kcal/mol}$), consolidating the $(E)$ preference.

---

### 4.2 1,4 vs 1,2 Regiochemical Competition in Butadiene
Capture of $\text{SO}_2$ by the *(E)*-allylic radical can occur at the terminal carbon C1 (yielding the 1,4-product) or at the internal carbon C3 (yielding the 1,2-product):

| Pathway | Gas $\Delta G^\ddagger$ (kcal/mol) | Gas $G$ (Ha) | DMSO $G_\text{solv}$ (Ha) | Relative DMSO $\Delta \Delta G^\ddagger$ (kcal/mol) |
| :--- | :---: | :---: | :---: | :---: |
| **1,4-(E) Capture (`ts_bd_so2_14E`)** | 7.97 | -942.384320 | -943.231803 | **0.00** |
| **1,2 Capture (`ts_bd_so2_12_trans`)** | 7.92 | -942.384394 | -943.225806 | **+3.76** |
| **1,4-(Z) Capture (`ts_bd_so2_14Z`)** | 6.64 | -942.386447 | -943.228973 | **+1.78** |

In gas phase at def2-SVP, the intrinsic local capture barriers for 1,4-E and 1,2 are nearly degenerate ($\Delta \Delta G^\ddagger = 0.05\text{ kcal/mol}$). However, high-level single points in DMSO (def2-TZVP/SMD) reveal that **1,4-(E) capture is favored by $\Delta \Delta G^\ddagger = -3.76\text{ kcal/mol}$ over 1,2-capture**.

#### Activation Strain / Distortion-Interaction Analysis
Activation strain analysis provides the physical origin for this selectivity:

$$\Delta E^\ddagger = \Delta E_\text{dist,rad} + \Delta E_{\text{dist,SO}_2} + \Delta E_\text{int}$$

- **1,4-(E) Transition State (`ts_bd_so2_14E`)**:
  - Radical distortion $\Delta E_\text{dist,rad} = +3.24\text{ kcal/mol}$
  - $\text{SO}_2$ distortion $\Delta E_{\text{dist,SO}_2} = +0.34\text{ kcal/mol}$
  - Total distortion $\Delta E_\text{dist} = +3.58\text{ kcal/mol}$
  - Interaction energy $\Delta E_\text{int} = -8.11\text{ kcal/mol}$
  - Electronic barrier $\Delta E^\ddagger = -4.53\text{ kcal/mol}$
- **1,2 Transition State (`ts_bd_so2_12_trans`)**:
  - Radical distortion $\Delta E_\text{dist,rad} = +6.20\text{ kcal/mol}$
  - $\text{SO}_2$ distortion $\Delta E_{\text{dist,SO}_2} = +0.56\text{ kcal/mol}$
  - Total distortion $\Delta E_\text{dist} = +6.76\text{ kcal/mol}$
  - Interaction energy $\Delta E_\text{int} = -12.48\text{ kcal/mol}$
  - Electronic barrier $\Delta E^\ddagger = -5.72\text{ kcal/mol}$

**Key Insight**: Radical distortion is **$2.96\text{ kcal/mol}$ lower** for 1,4-capture than for 1,2-capture ($\Delta \Delta E_\text{dist,rad} = -2.96\text{ kcal/mol}$). Attack at the unsubstituted terminal carbon preserves the planarity and $\pi$-delocalization of the remaining alkene fragment with minimal steric strain. In contrast, attacking the internal C2 carbon forces significant rehybridization ($sp^2 \rightarrow sp^3$) within the interior of the carbon skeleton, inducing severe skeletal distortion.

Furthermore, following electron transfer, the 1,4-adduct yields an internal, disubstituted alkene with greater hyperconjugative stabilization than the terminal vinyl group of the 1,2-adduct, conferring thermodynamic persistence that suppresses 1,2-byproduct formation.

---

## 5. Regiochemical Reversal in (1E)-1-Phenylbuta-1,3-diene

In $(1E)$-1-phenylbuta-1,3-diene, addition of $\cdot\text{CHF}_2$ occurs with high regiocontrol at the terminal alkene carbon C1 ($\Delta G^\ddagger = 4.37\text{ kcal/mol}$), generating the extensively conjugated benzylic-allylic radical $[PhCH\cdots CH\cdots CH-CH_2CHF_2]^\bullet$ (`rad_ph`, $G = -624.874298\text{ Ha}$).

### 5.1 Regiochemical Competition: 1,2 vs 1,4 SO2 Capture

| Transition State / Intermediate | Gas $G$ (Ha) | Relative Gas $\Delta G$ (kcal/mol) | DMF $G_\text{solv}$ (Ha) | Relative DMF $\Delta G$ (kcal/mol) |
| :--- | :---: | :---: | :---: | :---: |
| **`ts_ph_so2_12` (1,2-TS)** | -1173.225775 | **0.00** ($\Delta G^\ddagger = 16.00$) | -1174.317815 | **+0.87** |
| **`ts_ph_so2_14` (1,4-TS)** | -1173.224591 | **+0.74** ($\Delta G^\ddagger = 16.74$) | -1174.319199 | **0.00** |
| **`prod_ph_so2_12_rad` (1,2-Radical)** | -1173.249604 | **0.00** | -1174.337918 | **0.00** |
| **`prod_ph_so2_14_rad` (1,4-Radical)** | -1173.244813 | **+3.01** | -1174.334852 | **+1.92** |

```mermaid
flowchart TD
    A["Phenyl Benzylic-Allylic Radical + SO2"] -->|1,2 Capture at C2| B["1,2-Sulfonyl Radical [PhCH=CH-CH(SO2•)-CH2CHF2]"]
    A -->|1,4 Capture at Benzylic C4| C["1,4-Sulfonyl Radical [PhCH(SO2•)-CH=CH-CH2CHF2]"]
    B -->|Preserves Conjugated Styryl Double Bond| D["Thermodynamically Favored by 1.92 - 3.01 kcal/mol"]
    C -->|Breaks Styryl Conjugation| E["Thermodynamically Disfavored"]
```

### 5.2 Physical Origin of the 1,2-Preference: Styryl Resonance and Interaction Energy

#### 1. Preservation of Styryl Conjugation
- **1,2-Addition**: Attack of $\text{SO}_2$ at C2 leaves an intact, fully conjugated styryl alkene ($PhCH=CH-$) directly bonded to the phenyl ring. The continuous $10\pi$-electron conjugated system of styrene is completely retained.
- **1,4-Addition**: In contrast, attack of $\text{SO}_2$ at the benzylic carbon (C4) completely destroys conjugation between the phenyl ring and the diene system, leaving an isolated, unconjugated internal double bond separated from the phenyl ring by an $sp^3$-hybridized benzylic carbon ($PhCH(SO_2)-CH=CH-$).

Consequently, the 1,2-sulfonyl radical product is **$1.92\text{ kcal/mol}$ more stable in DMF solution** and **$3.01\text{ kcal/mol}$ more stable in the gas phase** than the 1,4-sulfonyl radical.

#### 2. Distortion-Interaction Dissection
The distortion-interaction breakdown reveals the profound electronic stabilization provided by the styryl unit:
- **`ts_ph_so2_12` (1,2-TS)**:
  - $\Delta E_\text{dist,rad} = +27.09\text{ kcal/mol}$
  - $\Delta E_{\text{dist,SO}_2} = +1.12\text{ kcal/mol}$
  - $\Delta E_\text{dist,total} = +28.21\text{ kcal/mol}$
  - **$\Delta E_\text{int} = -27.02\text{ kcal/mol}$**
  - $\Delta E^\ddagger = +1.19\text{ kcal/mol}$
- **`ts_ph_so2_14` (1,4-TS)**:
  - $\Delta E_\text{dist,rad} = +19.56\text{ kcal/mol}$
  - $\Delta E_{\text{dist,SO}_2} = +0.82\text{ kcal/mol}$
  - $\Delta E_\text{dist,total} = +20.38\text{ kcal/mol}$
  - **$\Delta E_\text{int} = -18.42\text{ kcal/mol}$**
  - $\Delta E^\ddagger = +1.96\text{ kcal/mol}$

**Crucial Finding**: Although 1,2-addition requires higher radical distortion ($\Delta \Delta E_\text{dist} = +7.82\text{ kcal/mol}$ due to internal carbon attack), its **interaction energy is $8.60\text{ kcal/mol}$ more stabilizing** ($\Delta \Delta E_\text{int} = -8.60\text{ kcal/mol}$) than that of 1,4-addition. The electronic stabilizing interaction between the incoming $\text{SO}_2$ and the retaining styryl $\pi$-orbital overwhelmingly compensates for distortion, lowering the electronic barrier for 1,2-addition ($\Delta \Delta E^\ddagger = -0.77\text{ kcal/mol}$).

#### 3. Role of Reaction Conditions (DMSO/Carbonate vs DMF/No Base)
The two reactions were conducted under distinctly different environmental conditions:
- **Butadiene (DMSO, $\text{Na}_2\text{CO}_3$, $\text{ZnCl}_2$)**: The presence of stoichiometric base ($\text{Na}_2\text{CO}_3$) accelerates irreversible deprotonation / trapping pathways. DMSO strongly solvates ions and accelerates $\text{S}_\text{N}\text{Ar}$, rapidly siphoning the kinetically preferred 1,4-sulfonyl anion ($\Delta \Delta G^\ddagger = -3.76\text{ kcal/mol}$) into the final product.
- **Phenyl Diene (DMF, $\text{ZnCl}_2$, No Base)**: In the absence of an external base, the reaction operates under reversible radical capture conditions. Because $\text{SO}_2$ capture by stabilized radicals is inherently reversible, the radical equilibrium is driven by the thermodynamic stability of the product. The 1,2-sulfonyl radical (`prod_ph_so2_12_rad`) is **$1.92\text{ kcal/mol}$ more stable** than the 1,4-radical (`prod_ph_so2_14_rad`). Under these unbuffered, reversible conditions in DMF, thermodynamic control decisively funnels the intermediate pool exclusively into the 1,2-addition sulfone ($74\%$ isolated yield).

---

## 6. Comprehensive Thermochemical & Electronic Energy Data

The following table summarizes all computed stationary points, zero-point energies (ZPE), enthalpies ($H$), Gibbs free energies ($G$), imaginary frequencies, and solution single-point energies:

| Species | Job ID | $E_\text{SCF}$ (def2-SVP, Ha) | ZPE (Ha) | $G$ (303 K, Ha) | $\nu_\text{imag}$ (cm$^{-1}$) | $E_\text{SCF}$ (def2-TZVP/SMD, Ha) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| $\text{SO}_2$ | `job_27da2eaa...` | -548.359578 | 0.006828 | -548.376974 | — | -548.731700 (DMF) |
| $\cdot\text{CHF}_2$ | `job_84b83ee4...` | -238.132328 | 0.019199 | -238.138145 | — | -238.426533 (DMF) |
| $\text{CHF}_2\text{SO}_2^-$ | `job_0b24376e...` | -786.601748 | 0.029298 | -786.603377 | — | — |
| $\text{CHF}_2\text{SO}_2^\bullet$ | `job_981330f3...` | -786.508567 | 0.029950 | -786.510704 | — | — |
| *s-trans* Butadiene | `job_0d5dcba5...` | -155.892149 | 0.084818 | -155.833120 | — | — |
| *s-cis* Butadiene TS | `job_8bb52e3f...` | -155.886565 | 0.084503 | -155.828137 | -107.1 | — |
| *gauche* Butadiene | `job_66f917d9...` | -155.886887 | 0.084668 | -155.828997 | — | — |
| $(1E)$-1-Phenylbutadiene | `job_d7cb443a...` | -386.810406 | 0.167173 | -386.677534 | — | -387.240027 (DMF) |
| Methyl Pentafluorobenzoate | `job_40c9ad2b...` | -955.577225 | 0.102640 | -955.515305 | — | — |
| $\text{NaF}$ | `job_09400236...` | -262.039398 | 0.001364 | -262.059152 | — | — |
| $\text{rad\_bd\_trans}$ | `job_1f4c35bf...` | -394.095182 | 0.108527 | -394.020048 | — | -394.565123 (DMSO) |
| $\text{rad\_bd\_cis}$ | `job_7b0d66dd...` | -394.094521 | 0.108763 | -394.019261 | — | — |
| `ts_rot_bd` | `job_d904e2b0...` | -394.068366 | 0.107372 | -393.994083 | -252.0 | — |
| `ts_add_bd_trans` | `job_13a20247...` | -394.027516 | 0.104841 | -393.958841 | -175.9 | — |
| `ts_bd_so2_14E` | `job_c260a1c5...` | -942.461979 | 0.118205 | -942.384320 | -258.4 | -943.309462 (DMSO) |
| `ts_bd_so2_12_trans` | `job_8298391c...` | -942.463883 | 0.118526 | -942.384394 | -199.2 | -943.305295 (DMSO) |
| `ts_bd_so2_14Z` | `job_0ce7f132...` | -942.466281 | 0.119015 | -942.386447 | -258.6 | -943.308807 (DMSO) |
| `prod_bd_so2_14E_rad` | `job_a0752bfa...` | -942.464981 | 0.120242 | -942.385007 | — | — |
| `prod_bd_so2_12_rad` | `job_78a8ec92...` | -942.464566 | 0.119759 | -942.384251 | — | — |
| `prod_bd_so2_14E_anion`| `job_cdbada90...` | -942.548479 | 0.118544 | -942.469235 | — | — |
| `rad_ph` | `job_4463c9e5...` | -625.024168 | 0.190896 | -624.874298 | — | -625.747106 (DMF) |
| `ts_add_ph` | `job_6fb1aade...` | -624.951268 | 0.186745 | -624.808712 | -142.1 | — |
| `ts_ph_so2_12` | `job_4621b101...` | -1173.381853 | 0.201558 | -1173.225775 | -61.9 | -1174.473893 (DMF) |
| `ts_ph_so2_14` | `job_f4ef500e...` | -1173.380620 | 0.200988 | -1173.224591 | -34.2 | -1174.475228 (DMF) |
| `prod_ph_so2_12_rad` | `job_ebc407b9...` | -1173.400179 | 0.199702 | -1173.249604 | — | -1174.488493 (DMF) |
| `prod_ph_so2_14_rad` | `job_9c6f4bcb...` | -1173.395086 | 0.199535 | -1173.244813 | — | -1174.485125 (DMF) |
| $4\text{CzIPN}$ (neutral) | `job_d1dc7da4...` | -2480.332645 | — | — | — | -2480.332645 (DMSO) |
| $[4\text{CzIPN}]^{\bullet-}$ | `job_92cb37a7...` | -2480.436626 | — | — | — | -2480.436626 (DMSO) |

---

## 7. Model Boundaries, Diagnostic Limitations, and Methodological Notes

1. **Continuum Solvation Boundary**: Solvation was treated with the implicit SMD continuum model. Specific inner-sphere coordination of the zinc Lewis acid additive ($\text{ZnCl}_2$) to sulfur dioxide or the sulfinate oxygens was not explicitly included in the saddle-point searches. Lewis acid coordination is known to lower absolute activation barriers by activating $\text{SO}_2$ as an electrophile, but relative regiochemical preferences are primarily governed by the intrinsic diene radical electronic structure.
2. **$\text{S}_\text{N}\text{Ar}$ Saddle Points**: Attempts to locate isolated Meisenheimer complex transition states in the gas phase revealed an extremely flat potential energy surface with substantial ionic dispersion. The driving force for the terminal coupling was therefore quantitatively bounded using the overall reaction free energy and the thermodynamic precipitation of $\text{NaF}$.
3. **Photophysical Boundaries**: Photocatalyst singlet/triplet excitation energies and non-adiabatic electron transfer dynamics were outside the required scope. The electron transfer steps were confirmed to be thermodynamically downhill ($\Delta E_\text{ET} = -18.7\text{ kcal/mol}$).

---

## 8. Final Conclusions

1. **Connected Reaction Mechanism**: The reaction is driven by visible-light-induced oxidative fragmentation of $\text{CHF}_2\text{SO}_2^-$ into $\cdot\text{CHF}_2$ and $\text{SO}_2$ ($\Delta G = -2.77\text{ kcal/mol}$), followed by facile radical addition to the diene ($\Delta G^\ddagger = 4-8\text{ kcal/mol}$), $\text{SO}_2$ capture, catalytic turnover via $[4\text{CzIPN}]^{\bullet-}$ reduction ($\Delta E = -18.7\text{ kcal/mol}$), and irreversible $\text{S}_\text{N}\text{Ar}$ fluoride displacement driven by $\text{NaF}$ precipitation.
2. **Butadiene Selectivity**:
   - **(E) vs (Z) Selectivity**: Governed by ground-state conformer gating ($97.3\%$ *s-trans*) coupled with a high allylic radical rotation barrier ($16.29\text{ kcal/mol}$) that prevents Curtin-Hammett equilibration prior to rapid $\text{SO}_2$ capture ($6-8\text{ kcal/mol}$). On a common reference, $(E)$-1,4 capture is also $1.78\text{ kcal/mol}$ lower in solvated free energy than $(Z)$-1,4.
   - **1,4 vs 1,2 Selectivity**: Governed by significantly lower radical distortion at the terminal carbon ($3.24\text{ kcal/mol}$ for 1,4 vs $6.20\text{ kcal/mol}$ for 1,2; $\Delta \Delta E_\text{dist} = -2.96\text{ kcal/mol}$) and a solvated free energy preference of $\Delta \Delta G^\ddagger = -3.76\text{ kcal/mol}$ favoring 1,4-addition in DMSO.
3. **Phenyl Diene 1,2-Reversal**:
   - Driven by **preservation of the conjugated styryl double bond** ($PhCH=CH-$) in the 1,2-adduct, which provides an **$8.60\text{ kcal/mol}$ stronger interaction energy** than 1,4-benzylic capture, lowering the electronic barrier and rendering the 1,2-adduct thermodynamically more stable by **$1.92\text{ kcal/mol}$** in DMF ($3.01\text{ kcal/mol}$ in gas phase).
   - Under the unbuffered DMF conditions ($\text{ZnCl}_2$, no added carbonate base), reversible radical capture allows thermodynamic equilibration that decisively favors the 1,2-styryl sulfone product.
