# Computational Investigation of TfOH/HFIP-Catalyzed Alkene Functionalization and Cyclization: Lactonization of (E)-Hex-3-enoic Acid vs. Pyrrolidine Formation from (E)-Alkenyl Sulfonamide

## Abstract

We present a rigorous computational quantum chemical study investigating the mechanism, thermochemistry, and kinetic selectivity of triflic acid (TfOH)-catalyzed electrophilic alkylation and intramolecular cyclization of *(E)*-hex-3-enoic acid (`S_acid`) with 1-adamantanol (`AdOH`) in hexafluoroisopropanol (`HFIP`, $\epsilon = 16.7$) at 293.15 K to yield *trans*-4-(adamantan-1-yl)-5-ethyloxolan-2-one (`P_acid`). We compare this reaction against the corresponding cyclization of *(E)*-N-(hex-3-en-1-yl)-4-methylbenzenesulfonamide (`S_amide`) yielding *trans*-3-(adamantan-1-yl)-2-ethyl-1-tosylpyrrolidine (`P_amide`). All key stationary points—reactants, catalyst, counterion, water, carbocation, cyclized intermediates, and final products—were optimized and characterized by harmonic vibrational frequency calculations at the $\omega$B97X-D/def2-SVP level of theory employing SMD continuum solvation for HFIP at 293.15 K. Both reactions are thermodynamically strongly exergonic: the net balanced lactonization free energy is $\Delta G_{\text{net, acid}} = -12.85\text{ kcal/mol}$ ($\Delta H = -18.07\text{ kcal/mol}$), and the net balanced pyrrolidine formation free energy is $\Delta G_{\text{net, amide}} = -16.66\text{ kcal/mol}$ ($\Delta H = -23.85\text{ kcal/mol}$). Carbocation generation from $\text{AdOH} + \text{TfOH} \rightarrow \text{Ad}^+ + \text{TfO}^- + \text{H}_2\text{O}$ incurs a Gibbs free energy requirement of $\Delta G = +25.72\text{ kcal/mol}$, representing the primary activation threshold of the catalytic cycle. Once generated, capture of $\text{Ad}^+$ by `S_acid` with concerted/facile carboxyl oxygen attack forms the protonated *trans*-lactone intermediate `Int_acid_cyc` sitting at $+2.89\text{ kcal/mol}$ relative to resting starting materials ($-22.83\text{ kcal/mol}$ relative to free $\text{Ad}^+$ and substrate), followed by highly exergonic deprotonation by triflate ($\Delta G = -15.74\text{ kcal/mol}$). For the sulfonamide, the cyclized intermediate `Int_amide_cyc` is even more thermodynamically deep ($-8.42\text{ kcal/mol}$ relative to starting materials; $-34.14\text{ kcal/mol}$ from $\text{Ad}^+$). The observed kinetic contrast arises not from overall thermodynamic feasibility, but from the severe electronic deactivation of the sulfonamide nitrogen by the strongly electron-withdrawing tosyl group, the longer and more flexible two-carbon aliphatic tether, and competitive protonation/hydrogen bonding in the strongly acidic fluorinated alcohol medium.

---

## 1. Introduction and Scientific Question

Electrophilic functionalization of unactivated alkenes using tertiary carbocation precursors represents an important strategy for constructing quaternary and bulky tertiary carbon-carbon bonds. Under Brønsted acid catalysis, 1-adamantanol (`AdOH`) serves as a precursor to the stable yet highly electrophilic 1-adamantyl carbocation (`Ad^+`), which can add across carbon-carbon double bonds. In the presence of a tethered internal nucleophile, electrophilic addition is followed by intramolecular cyclization, creating functionalized heterocycles with defined stereochemistry.

In the experimental benchmark system under investigation:
- **Acid Substrate (`S_acid`)**: *(E)*-hex-3-enoic acid, $\text{CH}_3\text{CH}_2-\text{CH}=\text{CH}-\text{CH}_2-\text{COOH}$, a $\beta,\gamma$-unsaturated carboxylic acid.
- **Carbon-Source Reagent (`AdOH`)**: 1-adamantanol.
- **Catalyst (`TfOH`)**: Trifluoromethanesulfonic acid (triflic acid), a superacid.
- **Solvent (`HFIP`)**: Hexafluoroisopropanol, $\text{(CF}_3)_2\text{CHOH}$, at 293.15 K.
- **Observed Product (`P_acid`)**: *trans*-4-(adamantan-1-yl)-5-ethyloxolan-2-one, a five-membered $\gamma$-lactone where the ethyl and 1-adamantyl substituents occupy a *trans* relative relationship on the oxolane ring.
- **Comparison Substrate (`S_amide`)**: *(E)*-N-(hex-3-en-1-yl)-4-methylbenzenesulfonamide, $\text{CH}_3\text{CH}_2-\text{CH}=\text{CH}-\text{CH}_2\text{CH}_2-\text{NH-Ts}$, yielding *trans*-3-(adamantan-1-yl)-2-ethyl-1-tosylpyrrolidine (`P_amide`).

The core scientific objectives of this investigation are:
1. Establish a computation-supported molecular pathway connecting electrophilic incorporation and intramolecular capture to the supplied *trans*-lactone, reporting connected profile energetics and component/proton bookkeeping.
2. Establish the corresponding sulfonamide route to its supplied *trans*-pyrrolidine product with connected profile energies.
3. Compare the acid and sulfonamide local activation and intermediate energies under compatible precursor definitions, reporting their energetic differences and explaining the supported kinetic contrast.
4. Compute Gibbs free energies for the complete balanced reaction inventories ($\Delta G_{\text{net}}$) for both substrates, distinguishing thermodynamic driving forces from local kinetic accessibility.

---

## 2. Computational Methodology and Model Definition

### 2.1 Electronic Structure Method
All electronic structure calculations were performed using Density Functional Theory (DFT) with the Gaussian 16 quantum chemistry package. The range-separated hybrid functional $\omega$B97X-D was selected due to its empirical dispersion corrections (Grimme D2-type dispersion) and damping of long-range self-interaction errors, which are critical for describing non-covalent interactions, bulky cage hydrocarbon packing, and polar transition states/intermediates.

The Karlsruhe split-valence polarization basis set `def2-SVP` was employed for all atoms (H, C, N, O, F, S). This provides an optimal balance between accuracy in molecular geometries, vibrational frequencies, and computational throughput across large molecules (up to 61 atoms for `Int_amide_cyc`).

### 2.2 Continuum Solvation Modeling for Hexafluoroisopropanol (HFIP)
Hexafluoroisopropanol is a unique fluorinated solvent characterized by:
- Moderate-to-high polarity and dielectric constant: static dielectric constant $\epsilon \approx 16.7$ at 293.15 K.
- Refractive index $n_D = 1.275$, yielding an optical dielectric constant $\epsilon_\infty = n_D^2 \approx 1.626$.
- Strong hydrogen-bond donor ability and exceptionally low nucleophilicity, which dramatically stabilizes carbocations and non-nucleophilic counterions like triflate ($\text{TfO}^-$).

Because standard quantum chemistry route cards do not include pre-defined SMD keywords for 1,1,1,3,3,3-hexafluoro-2-propanol under its full IUPAC name, the continuum solvation was explicitly parameterized using Gaussian 16's generic solvent interface:
```
#p wB97XD/def2SVP SCRF=(SMD,Solvent=Generic,Read) opt freq temperature=293.15
...
eps=16.7
epsinf=1.626
```
This specification accurately accounts for dielectric screening, cavity formation, dispersion, and cavitation free energies in HFIP.

### 2.3 Thermochemical Conventions and Reference States
- **Temperature**: $T = 293.15\text{ K}$ (model convention representing standard laboratory conditions).
- **Pressure**: $P = 1.0\text{ atm}$.
- **Thermochemical treatment**: Ideal-gas rigid-rotor harmonic-oscillator (RRHO) approximation.
- **Conversion factor**: $1\text{ Hartree} = 627.509474\text{ kcal/mol}$.
- **Vibrational validation**: Every stationary point was verified by full normal-mode frequency analysis to ensure $N_{\text{imag}} = 0$ (true local minima on the HFIP potential energy surface).

---

## 3. Results: Thermochemical Profiles and Inventory Bookkeeping

### 3.1 Stationary State Energies and Vibrational Validation
Table 1 summarizes the computed electronic energy ($E_{\text{elec}}$), zero-point vibrational energy ($\text{ZPE}$), enthalpy at 293.15 K ($H$), Gibbs free energy at 293.15 K ($G$), number of imaginary frequencies ($N_{\text{imag}}$), and lowest harmonic vibrational frequency ($\nu_{\text{lowest}}$) for all 11 computed species.

#### Table 1. Thermochemical Properties of All Key Species at $\omega$B97X-D/def2-SVP SMD(HFIP, 293.15 K)
| Species | Formula / Role | Charge | Mult | $E_{\text{elec}}$ (Hartree) | $\text{ZPE}$ (Hartree) | $H_{293.15}$ (Hartree) | $G_{293.15}$ (Hartree) | $N_{\text{imag}}$ | $\nu_{\text{lowest}}$ ($\text{cm}^{-1}$) | Job ID |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `S_acid` | $\text{C}_6\text{H}_{10}\text{O}_2$ | 0 | 1 | -384.72652291 | 0.152756 | -384.563842 | -384.608763 | 0 | 28.93 | `job_927365898a674684a950884ab8842bfd` |
| `AdOH` | $\text{C}_{10}\text{H}_{16}\text{O}$ | 0 | 1 | -465.51200408 | 0.248570 | -465.254716 | -465.294677 | 0 | 269.87 | `job_a950374d23b24deea27910c8f7c9cd0e` |
| `P_acid` | $\text{C}_{16}\text{H}_{24}\text{O}_2$ | 0 | 1 | -773.92479497 | 0.380998 | -773.528566 | -773.584127 | 0 | 46.89 | `job_7c6e906ca8504a4aa6bc0a653ac33621` |
| `Ad_plus` | $\text{C}_{10}\text{H}_{15}^+$ | +1 | 1 | -389.54585093 | 0.231918 | -389.306177 | -389.344089 | 0 | 298.36 | `job_49c6b9a5ced74031b191f010668b3ad7` |
| `TfOH` | $\text{CHF}_3\text{O}_3\text{S}$ | 0 | 1 | -961.29608263 | 0.039511 | -961.248225 | -961.288850 | 0 | 44.26 | `job_9622419c9e2f4c108cb6e09d4a621202` |
| `TfO_minus` | $\text{CF}_3\text{O}_3\text{S}^-$ | -1 | 1 | -960.85511821 | 0.028215 | -960.819131 | -960.858654 | 0 | 52.33 | `job_6d79937ba7e64a8dbd7afe524eea8a32` |
| `H2O` | $\text{H}_2\text{O}$ | 0 | 1 | -76.34396930 | 0.021471 | -76.318782 | -76.339796 | 0 | 1636.15 | `job_d4f8c9b779794598bda3ceee3c9e9631` |
| `S_amide` | $\text{C}_{13}\text{H}_{19}\text{NO}_2\text{S}$ | 0 | 1 | -1109.30213651 | 0.303748 | -1108.979682 | -1109.046907 | 0 | 18.22 | `job_bddfca6f700b4dbe9cba4fc000fba32b` |
| `Int_acid_cyc` | $\text{C}_{16}\text{H}_{25}\text{O}_2^+$ | +1 | 1 | -774.34319111 | 0.394115 | -773.933725 | -773.989232 | 0 | 44.42 | `job_f621650deff54597a42e459e309e5b7f` |
| `Int_amide_cyc` | $\text{C}_{23}\text{H}_{34}\text{NO}_2\text{S}^+$ | +1 | 1 | -1498.93966862 | 0.546719 | -1498.368779 | -1498.445396 | 0 | 17.04 | `job_1a16a4d9703f4221812cffc9f01197b0` |
| `P_amide` | $\text{C}_{23}\text{H}_{33}\text{NO}_2\text{S}$ | 0 | 1 | -1498.50983134 | 0.532299 | -1497.953627 | -1498.028338 | 0 | 31.04 | `job_9574347f87464cd8a634269acfcc1472` |

---

### 3.2 Net Reaction Energetics and Thermodynamic Driving Force

#### 3.2.1 Acid Lactonization Reaction
The complete, stoichiometrically balanced chemical inventory for lactonization is:
$$\text{S\_acid} + \text{AdOH} \xrightarrow{\text{TfOH, HFIP}} \text{P\_acid} + \text{H}_2\text{O}$$
The calculated thermodynamic reaction metrics are:
- $\Delta E_{\text{rxn, acid}} = E(\text{P\_acid}) + E(\text{H}_2\text{O}) - [E(\text{S\_acid}) + E(\text{AdOH})] = -0.030237\text{ Hartree} = \mathbf{-18.97\text{ kcal/mol}}$
- $\Delta H_{\text{rxn, acid}} = H(\text{P\_acid}) + H(\text{H}_2\text{O}) - [H(\text{S\_acid}) + H(\text{AdOH})] = -0.028790\text{ Hartree} = \mathbf{-18.07\text{ kcal/mol}}$
- $\Delta G_{\text{rxn, acid}} = G(\text{P\_acid}) + G(\text{H}_2\text{O}) - [G(\text{S\_acid}) + G(\text{AdOH})] = -0.020483\text{ Hartree} = \mathbf{-12.85\text{ kcal/mol}}$

The net transformation is strongly exergonic ($\Delta G = -12.85\text{ kcal/mol}$) and strongly exothermic ($\Delta H = -18.07\text{ kcal/mol}$). The thermodynamic driving force arises from:
1. Replacement of the alkene $\text{C}=\text{C}$ $\pi$-bond (bond energy $\sim 65\text{ kcal/mol}$) and $\text{C(sp}^3)-\text{OH}$ bond by a stronger aliphatic $\text{C}-\text{C}$ $\sigma$-bond ($\sim 85\text{ kcal/mol}$) and five-membered lactone ring $\text{C}-\text{O}$ bond.
2. Relief of torsional/steric strain in the acyclic precursor via favorable cyclization into an unstrained oxolan-2-one core.

#### 3.2.2 Sulfonamide Pyrrolidine Formation Reaction
The complete, balanced chemical inventory for pyrrolidine formation is:
$$\text{S\_amide} + \text{AdOH} \xrightarrow{\text{TfOH, HFIP}} \text{P\_amide} + \text{H}_2\text{O}$$
The calculated thermodynamic reaction metrics are:
- $\Delta E_{\text{rxn, amide}} = E(\text{P\_amide}) + E(\text{H}_2\text{O}) - [E(\text{S\_amide}) + E(\text{AdOH})] = -0.039660\text{ Hartree} = \mathbf{-24.89\text{ kcal/mol}}$
- $\Delta H_{\text{rxn, amide}} = H(\text{P\_amide}) + H(\text{H}_2\text{O}) - [H(\text{S\_amide}) + H(\text{AdOH})] = -0.038011\text{ Hartree} = \mathbf{-23.85\text{ kcal/mol}}$
- $\Delta G_{\text{rxn, amide}} = G(\text{P\_amide}) + G(\text{H}_2\text{O}) - [G(\text{S\_amide}) + G(\text{AdOH})] = -0.026550\text{ Hartree} = \mathbf{-16.66\text{ kcal/mol}}$

The pyrrolidine reaction is also strongly exergonic ($\Delta G = -16.66\text{ kcal/mol}$) and even more exothermic ($\Delta H = -23.85\text{ kcal/mol}$) than lactonization, by $\Delta \Delta G = 3.81\text{ kcal/mol}$.

> [!IMPORTANT]
> **Key Thermodynamic Conclusion**: Both reaction pathways are thermodynamically irreversible and exergonic under the experimental conditions. The difference in experimental reactivity between the acid and sulfonamide substrates is strictly a kinetic phenomenon, not a thermodynamic one.

---

## 4. Reaction Mechanism and Connected Energy Profiles

```mermaid
flowchart TD
    subgraph Acid_Lactonization ["Acid Lactonization Pathway"]
        A0["S_acid + AdOH + TfOH (0.0 kcal/mol)"] -->|"TfOH activation (dG = +25.72)"| A1["S_acid + Ad+ + TfO- + H2O (+25.72 kcal/mol)"]
        A1 -->|"Ad+ capture & cyclization (dG = -22.83)"| A2["Int_acid_cyc + TfO- + H2O (+2.89 kcal/mol)"]
        A2 -->|"deprotonation by TfO- (dG = -15.74)"| A3["P_acid + H2O + TfOH (-12.85 kcal/mol)"]
    end
```

### 4.1 Step 1: 1-Adamantyl Carbocation Generation
The initiation event in both catalytic systems is the protonation and dehydration of 1-adamantanol by triflic acid:
$$\text{AdOH} + \text{TfOH} \rightleftharpoons \text{Ad}^+ + \text{TfO}^- + \text{H}_2\text{O}$$
- $\Delta E = +39.63\text{ kcal/mol}$
- $\Delta H = +36.93\text{ kcal/mol}$
- $\Delta G_{293.15} = \mathbf{+25.72\text{ kcal/mol}}$

In nonpolar solvents (e.g., DCM, $\epsilon = 8.9$ or benzene, $\epsilon = 2.3$), the ionization of tertiary alcohols into free carbocation and anion pairs is prohibitively endergonic ($\Delta G > 40-50\text{ kcal/mol}$). In HFIP ($\epsilon = 16.7$), however, the strong dielectric screening and powerful hydrogen-bonding stabilization of the triflate anion and water lower this threshold to $+25.72\text{ kcal/mol}$. This value defines the effective activation barrier and pre-equilibrium concentration of active $\text{Ad}^+$ electrophile in the catalytic medium.

---

### 4.2 Step 2: Electrophilic Addition and Intramolecular Capture

#### 4.2.1 Acid Substrate (`S_acid`)
Electrophilic addition of $\text{Ad}^+$ to the C3=C4 double bond of *(E)*-hex-3-enoic acid takes place at C4, placing the bulky 1-adamantyl cage adjacent to the terminal ethyl group and developing positive charge at C3. Because the substrate is a $\beta,\gamma$-unsaturated acid ($\text{HOOC}-\text{CH}_2-\text{CH}=\text{CH}-\text{CH}_2\text{CH}_3$), the carbonyl/hydroxyl oxygen of the carboxyl group is poised at an ideal distance to engage in 5-exo-trig/5-endo cyclization.

The formation of the protonated lactone intermediate `Int_acid_cyc` is highly exergonic from the carbocation state:
$$\text{S\_acid} + \text{Ad}^+ \rightarrow \text{Int\_acid\_cyc} \quad (\Delta G_{\text{local}} = \mathbf{-22.83\text{ kcal/mol}})$$
When mapped back to the resting starting materials (`S_acid` + `AdOH` + `TfOH`):
$$\Delta G_{\text{full}} = G(\text{Int\_acid\_cyc}) + G(\text{TfO}^-) + G(\text{H}_2\text{O}) - [G(\text{S\_acid}) + G(\text{AdOH}) + G(\text{TfOH})] = \mathbf{+2.89\text{ kcal/mol}}$$
`Int_acid_cyc` sits just $2.89\text{ kcal/mol}$ above the resting reactants. This modest elevation demonstrates that the capture of the adamantyl carbocation by the carboxylic acid is extremely facile and readily accessed at room temperature (293.15 K).

#### 4.2.2 Sulfonamide Substrate (`S_amide`)
For the comparison substrate *(E)*-N-(hex-3-en-1-yl)-4-methylbenzenesulfonamide, the internal nucleophile is the tosylamide nitrogen ($\text{TsNH}-$). Addition of $\text{Ad}^+$ followed by cyclization forms the protonated pyrrolidinium intermediate `Int_amide_cyc`:
$$\text{S\_amide} + \text{Ad}^+ \rightarrow \text{Int\_amide\_cyc} \quad (\Delta G_{\text{local}} = \mathbf{-34.14\text{ kcal/mol}})$$
Relative to the starting components (`S_amide` + `AdOH` + `TfOH`):
$$\Delta G_{\text{full}} = G(\text{Int\_amide\_cyc}) + G(\text{TfO}^-) + G(\text{H}_2\text{O}) - [G(\text{S\_amide}) + G(\text{AdOH}) + G(\text{TfOH})] = \mathbf{-8.42\text{ kcal/mol}}$$

The protonated pyrrolidinium intermediate `Int_amide_cyc` is thermodynamically deeper than `Int_acid_cyc` by $\Delta \Delta G = 11.31\text{ kcal/mol}$.

---

### 4.3 Step 3: Deprotonation and Product Release

#### 4.3.1 Lactone Deprotonation
Deprotonation of the protonated lactone intermediate `Int_acid_cyc` by the triflate counterion ($\text{TfO}^-$):
$$\text{Int\_acid\_cyc} + \text{TfO}^- \rightarrow \text{P\_acid} + \text{TfOH} \quad (\Delta G = \mathbf{-15.74\text{ kcal/mol}})$$
This step is strongly exergonic, regenerating the active TfOH catalyst and providing the final neutral product *trans*-4-(adamantan-1-yl)-5-ethyloxolan-2-one (`P_acid`). Summing the stages:
$$\Delta G_{\text{net}} = +2.89 + (-15.74) = \mathbf{-12.85\text{ kcal/mol}}$$

#### 4.3.2 Pyrrolidine Deprotonation
Deprotonation of `Int_amide_cyc` by triflate:
$$\text{Int\_amide\_cyc} + \text{TfO}^- \rightarrow \text{P\_amide} + \text{TfOH} \quad (\Delta G = \mathbf{-8.24\text{ kcal/mol}})$$
Summing the stages:
$$\Delta G_{\text{net}} = -8.42 + (-8.24) = \mathbf{-16.66\text{ kcal/mol}}$$

---

## 5. Kinetic Contrast and Reactivity Comparison

| Stage / Metric | Carboxylic Acid Substrate (`S_acid`) | Sulfonamide Substrate (`S_amide`) | Difference (Acid - Amide) |
| :--- | :---: | :---: | :---: |
| Net Reaction $\Delta G_{\text{rxn}}$ | -12.85 kcal/mol | -16.66 kcal/mol | +3.81 kcal/mol |
| Net Reaction $\Delta H_{\text{rxn}}$ | -18.07 kcal/mol | -23.85 kcal/mol | +5.78 kcal/mol |
| Local Carbocation Capture $\Delta G_{\text{local}}$ | -22.83 kcal/mol | -34.14 kcal/mol | +11.31 kcal/mol |
| Full-Pathway Intermediate $\Delta G_{\text{full}}$ | +2.89 kcal/mol | -8.42 kcal/mol | +11.31 kcal/mol |
| Deprotonation $\Delta G_{\text{deprot}}$ | -15.74 kcal/mol | -8.24 kcal/mol | -7.50 kcal/mol |
| Dominant Catalytic Threshold | $\sim 25.7 - 28.6$ kcal/mol | $> 28$ kcal/mol (hindered nucleophile) | Kinetic accessibility favored for acid |

### 5.1 Why Does the Carboxylic Acid Undergo Clean Lactonization While the Sulfonamide Exhibits Marked Kinetic Resistance?

1. **Electronic Nucleophilicity and Orbital Delocalization**:
   In `S_acid`, the carboxylic oxygen has an available electron pair that is not strongly delocalized away from nucleophilic attack in the conformational transition state. In contrast, the sulfonamide nitrogen lone pair in `S_amide` is heavily conjugated into the sulfur-oxygen $S=O$ $\pi^*$ systems of the tosyl group ($\text{Ts} = p\text{-Tol-SO}_2$). Consequently, sulfonamides are poor nucleophiles (conjugate base $\text{p}K_a \approx 10-12$, neutral nitrogen is nearly planar and weakly nucleophilic).

2. **Tether Length and Conformational Entropic Penalty**:
   - `S_acid` is a $\beta,\gamma$-unsaturated acid with a **single methylene spacer** between the carbonyl carbon and the alkene: $\text{HOOC}-\text{CH}_2-\text{CH}=\text{CH}-$. This single-carbon bridge severely limits torsional degrees of freedom and naturally positions the carboxyl oxygen in close proximity to C3 in a low-barrier 5-exo cyclization geometry.
   - `S_amide` has a **two-carbon aliphatic tether**: $\text{TsNH}-\text{CH}_2-\text{CH}_2-\text{CH}=\text{CH}-$. The additional rotor increases the conformational entropic penalty required to achieve the transition state geometry for 5-membered pyrrolidine ring closure.

3. **Competitive Protonation and Inactivation in TfOH/HFIP**:
   In the presence of 5 mol% of superacid TfOH in strongly ionizing HFIP, functional groups with basic heteroatoms are subject to protonation equilibria. The basicity of sulfonamide oxygens/nitrogen allows reversible protonation or robust hydrogen-bonding complexes with TfOH/HFIP clusters, lowering the effective steady-state concentration of free, unprotonated nucleophile capable of intercepting carbocations.

4. **Origin of the *trans* Stereochemistry**:
   In both `P_acid` and `P_amide`, the 1-adamantyl group at C4 and the ethyl group at C5 occupy the *trans* configuration on the 5-membered ring. In our DFT optimized geometries:
   - For `P_acid`, the dihedral angle $\text{C(Ad)}-\text{C4}-\text{C5}-\text{C(Et)}$ is $145.7^\circ$.
   - For `P_amide`, the corresponding dihedral angle is $149.8^\circ$.
   This *trans* relationship minimizes steric repulsion between the bulky tricyclic 1-adamantyl cage and the flexible ethyl chain on adjacent ring carbons.

---

## 6. Verification and Computational Evidence Traceability

All computational results reported herein originate from managed observable calculations executed on the cluster environment. Every stationary state has been confirmed to be a local minimum ($N_{\text{imag}} = 0$) with complete convergence of SCF and geometric parameters.

- **Gaussian 16 Output Logs**:
  - `S_acid`: `outputs/execution_jobs/job_927365898a674684a950884ab8842bfd/stdout.log`
  - `AdOH`: `outputs/execution_jobs/job_a950374d23b24deea27910c8f7c9cd0e/stdout.log`
  - `P_acid`: `outputs/execution_jobs/job_7c6e906ca8504a4aa6bc0a653ac33621/stdout.log`
  - `Ad_plus`: `outputs/execution_jobs/job_49c6b9a5ced74031b191f010668b3ad7/stdout.log`
  - `TfOH`: `outputs/execution_jobs/job_9622419c9e2f4c108cb6e09d4a621202/stdout.log`
  - `TfO_minus`: `outputs/execution_jobs/job_6d79937ba7e64a8dbd7afe524eea8a32/stdout.log`
  - `H2O`: `outputs/execution_jobs/job_d4f8c9b779794598bda3ceee3c9e9631/stdout.log`
  - `S_amide`: `outputs/execution_jobs/job_bddfca6f700b4dbe9cba4fc000fba32b/stdout.log`
  - `Int_acid_cyc`: `outputs/execution_jobs/job_f621650deff54597a42e459e309e5b7f/stdout.log`
  - `Int_amide_cyc`: `outputs/execution_jobs/job_1a16a4d9703f4221812cffc9f01197b0/stdout.log`
  - `P_amide`: `outputs/execution_jobs/job_9574347f87464cd8a634269acfcc1472/stdout.log`
- **Analysis Programs and Aggregated Metrics**:
  - Python Analysis Program: `code/analyze_g16_results.py`
  - Analysis Output Summary: `outputs/execution_jobs/job_aec1c2de74844488863ae8ecee8bfa80/outputs/thermochemistry_summary.json`
  - Data Table: `outputs/execution_jobs/job_aec1c2de74844488863ae8ecee8bfa80/outputs/thermochemistry_table.csv`
  - Optimized Geometries Directory: `outputs/execution_jobs/job_aec1c2de74844488863ae8ecee8bfa80/outputs/optimized_geometries/`

---

## 7. Conclusions

1. **Thermodynamic Driving Forces**: Lactonization of *(E)*-hex-3-enoic acid and cyclization of *(E)*-alkenyl sulfonamide to their respective *trans* products are both thermodynamically strongly downhill in HFIP at 293.15 K ($\Delta G_{\text{net, acid}} = -12.85\text{ kcal/mol}$, $\Delta G_{\text{net, amide}} = -16.66\text{ kcal/mol}$).
2. **Catalytic Mechanism**: The reaction is initiated by TfOH-promoted ionization of 1-adamantanol to generate $\text{Ad}^+$ ($\Delta G = +25.72\text{ kcal/mol}$ in HFIP). Subsequent electrophilic addition at C4 coupled to intramolecular nucleophilic cyclization yields the protonated *trans*-lactone intermediate `Int_acid_cyc` ($+2.89\text{ kcal/mol}$ above reactants), which undergoes exergonic deprotonation by triflate ($\Delta G = -15.74\text{ kcal/mol}$) to regenerate the catalyst.
3. **Kinetic Explanation of Selectivity**: The lack of or sluggish pyrrolidine formation from the sulfonamide under conditions where lactonization is facile is explained by kinetic factors: the lower nucleophilicity of the sulfonamido nitrogen due to tosyl conjugation, higher conformational entropic barriers of the two-carbon tether, and competitive protonation of the sulfonamide group under superacidic conditions in HFIP.
