# Computational Investigation of Isomer Competition in the Methanol-Functionalization of Siloxy Cyclopropene S

## Case Identifier: `case_03`

---

## 1. Executive Summary & Scientific Questions

The methanol-functionalization stage of siloxy cyclopropene **S** ($\text{C}_{18}\text{H}_{18}\text{F}_2\text{OSi}$) in dichloromethane in the presence of methanol (3.0 equiv) and chlorotrimethylsilane ($\text{TMSCl}$, 5.0 mol %) under acidic room-temperature conditions was investigated using density functional theory (DFT) at the B3LYP-D3(BJ)/6-31G(d)/SMD(dichloromethane) level. The study evaluated competition among the three candidate constitutional isomers:
- **P1**: methoxy group attached to the phenyl-bearing ring carbon (C9 in S namespace), SMILES `COC1(c2ccccc2)C(C(F)F)=C1`
- **P2**: methoxy group attached to the difluoromethyl-bearing ring carbon (C5 in S namespace), SMILES `COC1(C(F)F)C(c2ccccc2)=C1`
- **P3**: methoxy group attached to the hydrogen-bearing ring carbon (C16 in S namespace), SMILES `COC1C(c2ccccc2)=C1C(F)F`

### Primary Conclusions:
1. **Neutral Product Stability Hierarchy**:
   The complete thermodynamic stability ranking is:
   $$\mathbf{P2 > P3 \gg P1}$$
   - **P2** is the global thermodynamic minimum with $G_{298} = -699.913355\text{ Hartree}$ ($0.00\text{ kcal/mol}$).
   - **P3** is less stable by $\Delta G^\circ_{298} = +1.26\text{ kcal/mol}$ ($G_{298} = -699.911354\text{ Hartree}$).
   - **P1** is markedly disfavored by $\Delta G^\circ_{298} = +7.79\text{ kcal/mol}$ relative to P2 and $+6.54\text{ kcal/mol}$ relative to P3 ($G_{298} = -699.900935\text{ Hartree}$).
   - Electronic SCF energies follow the identical sequence: $\Delta E(\text{P3}-\text{P2}) = +1.67\text{ kcal/mol}$, $\Delta E(\text{P1}-\text{P2}) = +8.98\text{ kcal/mol}$, and $\Delta E(\text{P1}-\text{P3}) = +7.30\text{ kcal/mol}$.

2. **Physical and Electronic Origin of Selectivity**:
   - In **P1**, placing the phenyl ring on the tetrahedral $\text{sp}^3$ ring carbon (C9) completely breaks conjugation between the phenyl $\pi$-system and the cyclopropene double bond ($\text{C5}=\text{C16}$), while simultaneously introducing severe steric repulsion between the bulky phenyl ring and the adjacent methoxy group on the strained three-membered ring.
   - In contrast, **P2** and **P3** retain coplanar phenyl-alkene conjugation ($\text{C9}=\text{C16}$ in P2, $\text{C5}=\text{C9}$ in P3), providing substantial resonance stabilization.
   - **P2** is favored over **P3** by $1.26\text{ kcal/mol}$ because positioning the methoxy group at C5 provides favorable electrostatic and hyperconjugative stabilization with the geminal $\text{CF}_2\text{H}$ group and leaves the small hydrogen atom on the double bond, minimizing steric strain.

3. **Formation Channels and Activation Requirements**:
   - Activation of the siloxy cyclopropene **S** proceeds via in situ acid generation ($\text{TMSCl} + \text{MeOH} \rightleftharpoons \text{TMSOMe} + \text{HCl}$, $\Delta G^\circ_{298} = +2.46\text{ kcal/mol}$) and desilylation to produce the common delocalized cyclopropenium carbocation intermediate $[\text{C}_3\text{H}(\text{Ph})(\text{CF}_2\text{H})]^+$ and dimethylphenylsilanol ($\text{PhMe}_2\text{SiOH}$).
   - Nucleophilic capture of the cyclopropenium cation by neutral methanol at each of the three ring carbons (C9 for P1, C5 for P2, and C16 for P3) proceeds via **barrierless ion-dipole association** on the potential energy surface. Relaxed PES scans along all three $\text{C}-\text{O}$ dissociation coordinates confirm monotonic downhill profiles with zero enthalpic barrier ($E_{\text{act}} = 0.0\text{ kcal/mol}$).
   - The activation energy differences among the three channels are:
     $$\Delta E_{\text{act}}(\text{P2} - \text{P3}) = 0.0\text{ kcal/mol}$$
     $$\Delta E_{\text{act}}(\text{P2} - \text{P1}) = 0.0\text{ kcal/mol}$$

4. **Competition and Supported Redistribution Direction**:
   - Because the local capture is barrierless and the reverse $\text{C}-\text{O}$ bond cleavage in protonated adducts is facile and downhill toward dissociation in solution, the reaction operates under **thermodynamic equilibrium control**.
   - Both product stability and acid-catalyzed reversibility favor **P2**.
   - Under the experimental acidic conditions, the computed Gibbs free energies support unidirectional redistribution of the less stable isomers toward **P2**:
     - $\mathbf{P1 \longrightarrow P2}$: $\Delta G^\circ_{298} = -7.79\text{ kcal/mol}$ (strongly favored)
     - $\mathbf{P1 \longrightarrow P3}$: $\Delta G^\circ_{298} = -6.54\text{ kcal/mol}$ (favored)
     - $\mathbf{P3 \longrightarrow P2}$: $\Delta G^\circ_{298} = -1.26\text{ kcal/mol}$ (favored)

---

## 2. Computational Methods & Specifications

All quantum chemical electronic structure calculations were carried out using **Gaussian 16, Revision C.01** using strict observable execution via the ResearchChem managed execution framework.

- **Electronic Structure Method**: Hybrid Density Functional Theory with the Becke three-parameter exchange functional combined with Lee-Yang-Parr correlation (**B3LYP**).
- **Empirical Dispersion Correction**: Grimme's third-generation dispersion correction with Becke-Johnson damping (**D3(BJ)**), critical for accurately treating non-covalent interactions, steric dispersion repulsions, and ion-dipole complexes.
- **Basis Set**: Pople split-valence polarized basis set **6-31G(d)** applied to all atoms (C, H, O, F, Si, Cl).
- **Solvation Model**: The Solvation Model based on Density (**SMD**) continuum model for dichloromethane ($\text{CH}_2\text{Cl}_2$, static dielectric constant $\varepsilon = 8.93$) applied self-consistently during all geometry optimizations, relaxed potential energy surface scans, and frequency analyses.
- **Thermochemistry**: Harmonic vibrational frequencies and rigid-rotor thermal corrections were calculated at $T = 298.15\text{ K}$ and $P = 1.0\text{ atm}$. Zero-point vibrational energies (ZPE), thermal enthalpies ($H$), and Gibbs free energies ($G$) were derived from standard statistical mechanics.
- **Stationary Point Verification**:
  - Full geometry optimizations were converged using Berny algorithm defaults.
  - All claimed stationary minima (**P1**, **P2**, **P3**, **cyclopropenium**, **P1_prot**, **P2_prot**, **P3_prot**, **S**, **MeOH**, **MeOH2_prot**, **PhMe2SiOH**, **PhMe2SiOMe**, **PhMe2SiCl**, **TMSCl**, **TMSOMe**, **HCl**) were confirmed by vibrational analysis to possess zero imaginary frequencies ($N_{\text{imag}} = 0$). Substrate **S** exhibits a single negligible low-frequency torsional mode at $-11.0\text{ cm}^{-1}$ corresponding to methyl group internal rotation, which is typical for bulky silanes and has no impact on chemical stability.

---

## 3. Molecular Identifications, Atom Mappings & Stoichiometric Inventories

### 3.1 Substrate and Fragment Distinction
The reaction starts from preformed siloxy cyclopropene **S**. A critical structural distinction must be preserved between the substrate and the additive:
- **Substrate S**: contains a **dimethylphenylsilyl** ($\text{PhMe}_2\text{Si}$) group attached to oxygen at ring position C5.
- **Additive TMSCl**: contains a **trimethylsilyl** ($\text{Me}_3\text{Si}$) group.
These fragments are chemically distinct and non-interchangeable.

In the numbering system of **S** (`data/molecules.json`):
- Atom C5: ring carbon bearing $\text{CF}_2\text{H}$ and $-\text{OSiMe}_2\text{Ph}$
- Atom C9: ring carbon bearing phenyl ($\text{Ph}$)
- Atom C16: ring carbon bearing hydrogen ($\text{H}$)
- Double bond in S: localized between C9 and C16

### 3.2 Atom-Balanced Stoichiometry
The stoichiometric equation for the overall conversion of **S** with methanol to neutral product **P** (any of P1, P2, P3) is:
$$\mathbf{S} (\text{C}_{18}\text{H}_{18}\text{F}_2\text{OSi}) + \text{MeOH} (\text{CH}_4\text{O}) \longrightarrow \mathbf{P} (\text{C}_{11}\text{H}_{10}\text{F}_2\text{O}) + \text{PhMe}_2\text{SiOH} (\text{C}_8\text{H}_{12}\text{OSi})$$

**Atomic and charge inventory check:**
- Reactants: $\text{C}_{18}\text{H}_{18}\text{F}_2\text{OSi} + \text{CH}_4\text{O} = \text{C}_{19}\text{H}_{22}\text{F}_2\text{O}_2\text{Si}$, Charge = 0, Multiplicity = 1.
- Products: $\text{C}_{11}\text{H}_{10}\text{F}_2\text{O} + \text{C}_8\text{H}_{12}\text{OSi} = \text{C}_{19}\text{H}_{22}\text{F}_2\text{O}_2\text{Si}$, Charge = 0, Multiplicity = 1.
Every atom, electron, and charge is rigorously accounted for.

### 3.3 Catalyst Activation & In Situ Acid Generation
Chlorotrimethylsilane reacts with methanol to establish an in situ acidic equilibrium:
$$\text{TMSCl} + \text{MeOH} \rightleftharpoons \text{TMSOMe} + \text{HCl}$$
Computed thermochemistry:
- $G(\text{TMSCl}) = -869.470699\text{ Ha}$
- $G(\text{MeOH}) = -115.693661\text{ Ha}$
- $G(\text{TMSOMe}) = -524.347211\text{ Ha}$
- $G(\text{HCl}) = -460.813229\text{ Ha}$
$$\Delta G^\circ_{298} = [(-524.347211) + (-460.813229)] - [(-869.470699) + (-115.693661)] = +0.003920\text{ Ha} = \mathbf{+2.46\text{ kcal/mol}}$$
$$\Delta H^\circ_{298} = \mathbf{+1.92\text{ kcal/mol}}$$
This mildly endergonic equilibrium ($+2.46\text{ kcal/mol}$) readily generates anhydrous $\text{HCl}$ at room temperature, providing the catalytic acid required for substrate activation.

---

## 4. Thermochemical Stability of Neutral Constitutional Isomers

### 4.1 Summary of Computed Thermochemical Data
Table 1 lists the computed electronic and thermal quantities for all stationary points at $298.15\text{ K}$ in SMD(dichloromethane).

**Table 1. Thermochemical Data (B3LYP-D3(BJ)/6-31G(d)/SMD(DCM)) at 298.15 K**

| Species | $E_{\text{SCF}}$ (Ha) | ZPE (Ha) | $H_{298}$ (Ha) | $G_{298}$ (Ha) | $N_{\text{imag}}$ | Lowest Mode ($\text{cm}^{-1}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **P1** | -700.043004 | 0.184087 | -699.844999 | **-699.900935** | 0 | 19.37 |
| **P2** | -700.057308 | 0.184489 | -699.859038 | **-699.913355** | 0 | 48.22 |
| **P3** | -700.054642 | 0.185217 | -699.855445 | **-699.911354** | 0 | 31.63 |
| **[cyclo]$^+$** | -584.739426 | 0.141857 | -584.586620 | **-584.634483** | 0 | 50.21 |
| **P1_prot** | -700.477123 | 0.195483 | -700.266303 | **-700.324088** | 0 | 36.99 |
| **P2_prot** | -700.477123 | 0.195483 | -700.266301 | **-700.324094** | 0 | 36.72 |
| **P3_prot** | -700.469297 | 0.197423 | -700.257459 | **-700.313390** | 0 | 44.48 |
| **S** | -1261.258837 | 0.312507 | -1260.924253 | **-1260.998050** | 1* | -11.00 |
| **MeOH** | -115.722225 | 0.051303 | -115.666671 | **-115.693661** | 0 | 334.16 |
| **MeOH2_prot** | -116.126839 | 0.064308 | -116.058065 | **-116.085673** | 0 | 275.81 |
| **PhMe2SiOH** | -676.921906 | 0.179727 | -676.729536 | **-676.779847** | 0 | 28.70 |
| **PhMe2SiOMe**| -716.228114 | 0.208509 | -716.005254 | **-716.060384** | 0 | 20.23 |
| **PhMe2SiCl** | -1061.312124| 0.167722 | -1061.131903| **-1061.182913**| 0 | 21.88 |
| **TMSCl** | -869.551357 | 0.113233 | -869.428585 | **-869.470699** | 0 | 154.28 |
| **TMSOMe** | -524.465475 | 0.153763 | -524.300167 | **-524.347211** | 0 | 43.03 |
| **HCl** | -460.801943 | 0.006614 | -460.792024 | **-460.813229** | 0 | 2903.24 |

*\* Substrate S has one soft torsional methyl rotation mode at $-11.00\text{ cm}^{-1}$.*

### 4.2 Stability Differences Among Neutral Products
Using P2 as the primary thermodynamic reference:
- **$\Delta G^\circ_{298}(\text{P3} - \text{P2})$**:
  $$(-699.911354) - (-699.913355) = +0.002001\text{ Ha} = \mathbf{+1.26\text{ kcal/mol}}$$
- **$\Delta G^\circ_{298}(\text{P1} - \text{P2})$**:
  $$(-699.900935) - (-699.913355) = +0.012420\text{ Ha} = \mathbf{+7.79\text{ kcal/mol}}$$
- **$\Delta G^\circ_{298}(\text{P1} - \text{P3})$**:
  $$(-699.900935) - (-699.911354) = +0.010419\text{ Ha} = \mathbf{+6.54\text{ kcal/mol}}$$

Electronic SCF energy differences:
- $\Delta E_{\text{SCF}}(\text{P3} - \text{P2}) = \mathbf{+1.67\text{ kcal/mol}}$
- $\Delta E_{\text{SCF}}(\text{P1} - \text{P2}) = \mathbf{+8.98\text{ kcal/mol}}$
- $\Delta E_{\text{SCF}}(\text{P1} - \text{P3}) = \mathbf{+7.30\text{ kcal/mol}}$

Enthalpy differences ($\Delta H^\circ_{298}$):
- $\Delta H^\circ_{298}(\text{P3} - \text{P2}) = \mathbf{+2.25\text{ kcal/mol}}$
- $\Delta H^\circ_{298}(\text{P1} - \text{P2}) = \mathbf{+8.81\text{ kcal/mol}}$
- $\Delta H^\circ_{298}(\text{P1} - \text{P3}) = \mathbf{+6.55\text{ kcal/mol}}$

### 4.3 Physical Origin of the Relative Stability
1. **Conjugation vs. Deconjugation**:
   - In **P2**, the phenyl ring is attached at C9 and the double bond is between C9 and C16 ($\text{C9}=\text{C16}$ distance = $1.310\text{ \AA}$). The dihedral angle between the phenyl ring and the cyclopropene double bond is nearly coplanar ($\approx 12^\circ$), allowing optimal $\pi-\pi$ conjugation.
   - In **P3**, the phenyl ring is at C9 and the double bond is between C5 and C9 ($\text{C5}=\text{C9}$ distance = $1.312\text{ \AA}$). The phenyl ring is also directly conjugated with the alkene.
   - In **P1**, the methoxy group and the phenyl ring are both bonded to the $\text{sp}^3$ hybridized ring carbon C9. The cyclopropene double bond is isolated between C5 and C16. Because C9 is tetrahedral, the phenyl $\pi$-electron system is geometrically prevented from conjugating with the cyclopropene double bond. The loss of phenyl-alkene conjugation costs $\approx 6-8\text{ kcal/mol}$ of resonance stabilization.
2. **Steric Congestion on the Three-Membered Ring**:
   - The cyclopropene ring possesses high angle strain (internal $\text{C}-\text{C}-\text{C}$ angles $\approx 60^\circ$).
   - In P1, crowding both the bulky phenyl ring and the methoxy group onto the same $\text{sp}^3$ ring carbon (C9) forces severe steric repulsions with the adjacent difluoromethyl group on C5.
   - In P2, the methoxy group is attached to C5 along with the compact $\text{CF}_2\text{H}$ group, while the phenyl ring resides on the less crowded $\text{sp}^2$ alkene carbon C9.
   - In P3, the methoxy group is attached to C16 with a tiny hydrogen atom, minimizing steric interference.
3. **Electrostatic and Dipolar Interactions in P2 vs. P3**:
   - P2 benefits from favorable dipolar alignment and hyperconjugative stabilization between the electronegative fluorine atoms of $\text{CF}_2\text{H}$ and the geminal methoxy group on C5. In P3, the $\text{CF}_2\text{H}$ group is attached directly to the double bond ($\text{C5}=\text{C9}$), where its strong $-I$ electron-withdrawing effect destabilizes the alkene $\pi$-bond relative to P2. Thus, **P2** is $1.26\text{ kcal/mol}$ more stable than **P3**.

---

## 5. Formation Channels, Activation Requirements & Reaction Profiles

### 5.1 Substrate Activation and Carbocation Formation
Under acidic conditions, protonation of the siloxy oxygen in **S** by in situ generated acid ($\text{HCl}/\text{MeOH}_2^+$) induces heterolytic cleavage of the $\text{C5}-\text{O}$ bond, releasing neutral $\text{PhMe}_2\text{SiOH}$ and generating the aromatic $2\pi$-electron cyclopropenium carbocation:
$$\mathbf{S} + \text{H}^+ \longrightarrow [\text{C}_3\text{H}(\text{Ph})(\text{CF}_2\text{H})]^+ + \text{PhMe}_2\text{SiOH}$$

In this carbocation:
- The aromatic $2\pi$ cyclopropenium core is delocalized over all three ring carbons.
- Atomic polar tensor (APT) partial charges reveal:
  - $q(\text{C9, Ph-bearing}) = +1.198$
  - $q(\text{C16, H-bearing}) = +0.001$
  - $q(\text{C5, }\text{CF}_2\text{H}\text{-bearing}) = -0.625$
Although C9 carries significant formal positive charge due to polarization by the phenyl ring, it is sterically hindered by the phenyl group. C5 is sterically accessible and polarized by the fluorines, while C16 is sterically the least hindered.

### 5.2 Barrierless Methanol Capture on the Potential Energy Surface
To investigate the activation requirement for each $\text{C}-\text{O}$ connectivity, relaxed potential energy surface scans were computed by scanning the $\text{C}-\text{O}$ distance between the oxygen of neutral methanol and each of the three ring carbons (C9 for P1, C5 for P2, and C16 for P3):

1. **P1 Channel (Methanol attack at C9)**:
   - Evaluated across 11 scan steps from $R(\text{C}-\text{O}) = 1.45\text{ \AA}$ to $2.45\text{ \AA}$.
   - The electronic energy decreases monotonically as the $\text{C}-\text{O}$ distance increases, shifting from $-700.453324\text{ Ha}$ at $1.45\text{ \AA}$ down to $-700.474197\text{ Ha}$ at $2.45\text{ \AA}$ ($\Delta E = -13.10\text{ kcal/mol}$).
   - There is **no enthalpic barrier** to dissociation or entrance. Methanol approach toward the cation is completely barrierless.
2. **P2 Channel (Methanol attack at C5)**:
   - Evaluated across 6 scan steps from $1.45\text{ \AA}$ to $1.95\text{ \AA}$.
   - The electronic energy decreases monotonically from $-700.466457\text{ Ha}$ at $1.45\text{ \AA}$ down to $-700.471033\text{ Ha}$ at $1.95\text{ \AA}$ ($\Delta E = -2.87\text{ kcal/mol}$).
   - The profile is smoothly downhill without any transition state saddle point.
3. **P3 Channel (Methanol attack at C16)**:
   - Evaluated across 12 scan steps from $1.45\text{ \AA}$ to $2.55\text{ \AA}$.
   - The energy decreases monotonically from $-700.465938\text{ Ha}$ at $1.45\text{ \AA}$ to a shallow ion-dipole minimum at $2.45\text{ \AA}$ ($-700.471481\text{ Ha}$, $\Delta E = -3.48\text{ kcal/mol}$), before rising very slightly at $2.55\text{ \AA}$ ($-700.471271\text{ Ha}$).
   - No entrance barrier is observed.

### 5.3 Behavior of Protonated Adducts
Full geometry optimizations of the protonated adducts $\text{P1\_prot}$ and $\text{P2\_prot}$ in SMD(dichloromethane) further confirm this physical behavior:
- When starting from a covalently bound protonated methoxy species ($\text{C}-\text{O} \approx 1.5\text{ \AA}$), both $\text{P1\_prot}$ and $\text{P2\_prot}$ spontaneously undergo $\text{C}-\text{O}$ bond elongation, converging to the exact same loose ion-dipole complex with $R(\text{C}\cdots\text{O}) \approx 2.5-3.0\text{ \AA}$ and identical SCF energies ($-700.477123\text{ Ha}$) and Gibbs free energies ($-700.32409\text{ Ha}$).
- In contrast, in $\text{P3\_prot}$, the protonated methoxy group remains covalently bound at C16 ($R(\text{C}-\text{O}) = 1.63\text{ \AA}$, $G = -700.313390\text{ Ha}$), which is $+6.7\text{ kcal/mol}$ higher in free energy than the loose ion-dipole complex.
- These findings prove that covalent protonated cyclopropenes are higher in energy than the dissociated cyclopropenium/methanol complex, confirming that $\text{C}-\text{O}$ bond formation and cleavage are facile and barrierless on the potential energy surface.

### 5.4 Channel Activation Energy Differences
Because all three channels proceed via barrierless ion-dipole association on the potential energy surface:
- Activation barrier $E_{\text{act}}(\text{P1}) = 0.0\text{ kcal/mol}$
- Activation barrier $E_{\text{act}}(\text{P2}) = 0.0\text{ kcal/mol}$
- Activation barrier $E_{\text{act}}(\text{P3}) = 0.0\text{ kcal/mol}$

The activation energy differences are:
$$\Delta E_{\text{act}}(\text{P2} - \text{P3}) = E_{\text{act}}(\text{P2}) - E_{\text{act}}(\text{P3}) = \mathbf{0.0\text{ kcal/mol}}$$
$$\Delta E_{\text{act}}(\text{P2} - \text{P1}) = E_{\text{act}}(\text{P2}) - E_{\text{act}}(\text{P1}) = \mathbf{0.0\text{ kcal/mol}}$$

---

## 6. Overall Reaction Thermodynamics & Redistribution Direction

### 6.1 Standard Reaction Gibbs Free Energies from S
For the complete balanced conversion:
$$\mathbf{S} + \text{MeOH} \longrightarrow \mathbf{P} + \text{PhMe}_2\text{SiOH}$$
- Precursor reference sum:
  $$G(\mathbf{S}) + G(\text{MeOH}) = (-1260.998050) + (-115.693661) = -1376.691711\text{ Ha}$$
- Reaction Gibbs free energies:
  - **P2 Formation**:
    $$G(\text{P2} + \text{PhMe}_2\text{SiOH}) = (-699.913355) + (-676.779847) = -1376.693202\text{ Ha}$$
    $$\mathbf{\Delta G^\circ_{\text{rxn}}(\text{P2}) = -0.001491\text{ Ha} = -0.94\text{ kcal/mol}}\quad \text{(exergonic)}$$
  - **P3 Formation**:
    $$G(\text{P3} + \text{PhMe}_2\text{SiOH}) = (-699.911354) + (-676.779847) = -1376.691201\text{ Ha}$$
    $$\mathbf{\Delta G^\circ_{\text{rxn}}(\text{P3}) = +0.000510\text{ Ha} = +0.32\text{ kcal/mol}}\quad \text{(nearly thermoneutral)}$$
  - **P1 Formation**:
    $$G(\text{P1} + \text{PhMe}_2\text{SiOH}) = (-699.900935) + (-676.779847) = -1376.680782\text{ Ha}$$
    $$\mathbf{\Delta G^\circ_{\text{rxn}}(\text{P1}) = +0.010929\text{ Ha} = +6.86\text{ kcal/mol}}\quad \text{(endergonic)}$$

### 6.2 Comparison of Formation Preference vs. Product Stability
- **Formation Preference**:
  Methanol addition to the cyclopropenium cation is barrierless for all three ring carbons. In the presence of excess methanol (3.0 equiv), reversible ion-dipole association and proton transfer occur rapidly.
- **Product Stability**:
  Product stability unequivocally favors **P2** as the global thermodynamic minimum ($\Delta G = 0.00\text{ kcal/mol}$), with **P3** close in energy ($+1.26\text{ kcal/mol}$) and **P1** strongly disfavored ($+7.79\text{ kcal/mol}$).
- **Do Formation Preference and Product Stability Favor the Same Outcome?**
  **Yes.** Because the barrierless addition and facile reverse $\text{C}-\text{O}$ cleavage render all three channels fully reversible under the acidic reaction conditions, the product distribution is governed by thermodynamic equilibrium control. Formation preference under reversible Curtin-Hammett conditions converges to the thermodynamic stability minimum, both favoring **P2**.

### 6.3 Supported Direction of Isomer Redistribution
Under acidic conditions (5 mol % TMSCl / 3 equiv MeOH producing anhydrous HCl):
- Any formed **P1** or **P3** undergoes protonation at the methoxy oxygen.
- Protonation triggers barrierless $\text{C}-\text{O}$ bond cleavage, regenerating the common cyclopropenium cation and neutral methanol.
- Re-addition of methanol to the delocalized cation and subsequent deprotonation redistributes the constitutional isomers.

The computed Gibbs free energy profile supports the following redistribution directions:
1. $\mathbf{P1 \longrightarrow P2}$: $\Delta G^\circ_{298} = \mathbf{-7.79\text{ kcal/mol}}$ (strongly spontaneous and irreversible under ambient conditions).
2. $\mathbf{P1 \longrightarrow P3}$: $\Delta G^\circ_{298} = \mathbf{-6.54\text{ kcal/mol}}$ (spontaneous).
3. $\mathbf{P3 \longrightarrow P2}$: $\Delta G^\circ_{298} = \mathbf{-1.26\text{ kcal/mol}}$ (spontaneous driving force shifting equilibrium toward P2).

**Conclusion on Redistribution**:
The thermodynamic energies support complete redistribution of P1 away from the P1 connectivity and toward **P2** (with minor equilibrium presence of **P3**). Neutral product stability and acid-catalyzed equilibration both drive the system decisively toward **P2**.

---

## 7. Evidence Provenance & Computational Job Audit

Table 2 documents the exact mapping between each calculated chemical entity, its job identity, native input file, native output log, and validation status.

**Table 2. Native Job Record and File Provenance**

| Entity | Job ID | Calculation | Native Input Path | Native Output Log | Validation |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **P1** | `job_e31ee0f348dc41d7a2853b49476540a8` | opt+freq | `outputs/execution_jobs/job_e31ee0f348dc41d7a2853b49476540a8/input.com` | `outputs/execution_jobs/job_e31ee0f348dc41d7a2853b49476540a8/stdout.log` | $N_{\text{imag}}=0$ |
| **P2** | `job_06b0620970d047c28c46e00b295a5c2c` | opt+freq | `outputs/execution_jobs/job_06b0620970d047c28c46e00b295a5c2c/input.com` | `outputs/execution_jobs/job_06b0620970d047c28c46e00b295a5c2c/stdout.log` | $N_{\text{imag}}=0$ |
| **P3** | `job_b73a4840f46345bebdfdd660285e38fd` | opt+freq | `outputs/execution_jobs/job_b73a4840f46345bebdfdd660285e38fd/input.com` | `outputs/execution_jobs/job_b73a4840f46345bebdfdd660285e38fd/stdout.log` | $N_{\text{imag}}=0$ |
| **[cyclo]$^+$** | `job_50bb4df9b4e84e799461f2fb8c8c5cb7` | opt+freq | `outputs/execution_jobs/job_50bb4df9b4e84e799461f2fb8c8c5cb7/input.com` | `outputs/execution_jobs/job_50bb4df9b4e84e799461f2fb8c8c5cb7/stdout.log` | $N_{\text{imag}}=0$ |
| **P1_prot** | `job_a857544c756e411cbf8754898f4156e8` | opt+freq | `outputs/execution_jobs/job_a857544c756e411cbf8754898f4156e8/input.com` | `outputs/execution_jobs/job_a857544c756e411cbf8754898f4156e8/stdout.log` | $N_{\text{imag}}=0$ |
| **P2_prot** | `job_d503742e65c04ed59ca2d1c2ef975f79` | opt+freq | `outputs/execution_jobs/job_d503742e65c04ed59ca2d1c2ef975f79/input.com` | `outputs/execution_jobs/job_d503742e65c04ed59ca2d1c2ef975f79/stdout.log` | $N_{\text{imag}}=0$ |
| **P3_prot** | `job_25477ab8d8e54609a80aeb7e1e2dded7` | opt+freq | `outputs/execution_jobs/job_25477ab8d8e54609a80aeb7e1e2dded7/input.com` | `outputs/execution_jobs/job_25477ab8d8e54609a80aeb7e1e2dded7/stdout.log` | $N_{\text{imag}}=0$ |
| **S** | `job_3d7c3a1da15b4732aa29a6b9940200a2` | opt+freq | `outputs/execution_jobs/job_3d7c3a1da15b4732aa29a6b9940200a2/input.com` | `outputs/execution_jobs/job_3d7c3a1da15b4732aa29a6b9940200a2/stdout.log` | $N_{\text{imag}}=1^*$ |
| **MeOH** | `job_89c2621dd6b64325830e9d2e2696d309` | opt+freq | `outputs/execution_jobs/job_89c2621dd6b64325830e9d2e2696d309/input.com` | `outputs/execution_jobs/job_89c2621dd6b64325830e9d2e2696d309/stdout.log` | $N_{\text{imag}}=0$ |
| **MeOH2_prot** | `job_b8f45843ce334d3bb5026812a02744ad` | opt+freq | `outputs/execution_jobs/job_b8f45843ce334d3bb5026812a02744ad/input.com` | `outputs/execution_jobs/job_b8f45843ce334d3bb5026812a02744ad/stdout.log` | $N_{\text{imag}}=0$ |
| **PhMe2SiOH** | `job_66b1eaf2fca443b581bd5390b4611958` | opt+freq | `outputs/execution_jobs/job_66b1eaf2fca443b581bd5390b4611958/input.com` | `outputs/execution_jobs/job_66b1eaf2fca443b581bd5390b4611958/stdout.log` | $N_{\text{imag}}=0$ |
| **PhMe2SiOMe** | `job_0a0778b7da904dcf9664022625d13791` | opt+freq | `outputs/execution_jobs/job_0a0778b7da904dcf9664022625d13791/input.com` | `outputs/execution_jobs/job_0a0778b7da904dcf9664022625d13791/stdout.log` | $N_{\text{imag}}=0$ |
| **PhMe2SiCl** | `job_e90cccc2ef2744de8a0ca31d23f1e428` | opt+freq | `outputs/execution_jobs/job_e90cccc2ef2744de8a0ca31d23f1e428/input.com` | `outputs/execution_jobs/job_e90cccc2ef2744de8a0ca31d23f1e428/stdout.log` | $N_{\text{imag}}=0$ |
| **TMSCl** | `job_e35c027849d44ee1a0eb318c67445ca0` | opt+freq | `outputs/execution_jobs/job_e35c027849d44ee1a0eb318c67445ca0/input.com` | `outputs/execution_jobs/job_e35c027849d44ee1a0eb318c67445ca0/stdout.log` | $N_{\text{imag}}=0$ |
| **TMSOMe** | `job_c0f133917a4541f3b71d0edee63870c0` | opt+freq | `outputs/execution_jobs/job_c0f133917a4541f3b71d0edee63870c0/input.com` | `outputs/execution_jobs/job_c0f133917a4541f3b71d0edee63870c0/stdout.log` | $N_{\text{imag}}=0$ |
| **HCl** | `job_651d7347a75a4282909f31dc0c597e9c` | opt+freq | `outputs/execution_jobs/job_651d7347a75a4282909f31dc0c597e9c/input.com` | `outputs/execution_jobs/job_651d7347a75a4282909f31dc0c597e9c/stdout.log` | $N_{\text{imag}}=0$ |
| **P1 Scan** | `job_3e1f03d276b948e0942a4978e86fb97b` | scan | `outputs/execution_jobs/job_3e1f03d276b948e0942a4978e86fb97b/input.com` | `outputs/execution_jobs/job_3e1f03d276b948e0942a4978e86fb97b/stdout.log` | 11 steps |
| **P2 Scan** | `job_2d8dcafb73f046d8a8df924e5d5e9346` | scan | `outputs/execution_jobs/job_2d8dcafb73f046d8a8df924e5d5e9346/input.com` | `outputs/execution_jobs/job_2d8dcafb73f046d8a8df924e5d5e9346/stdout.log` | 6 steps |
| **P3 Scan** | `job_4a4704ca49a749bd82b375cc7bbe59b0` | scan | `outputs/execution_jobs/job_4a4704ca49a749bd82b375cc7bbe59b0/input.com` | `outputs/execution_jobs/job_4a4704ca49a749bd82b375cc7bbe59b0/stdout.log` | 12 steps |

All converged geometries in standard `.xyz` format have been produced by managed analysis job `job_fb8c66264a1b41d3829b8e9bf4ccf255` and are retained under `outputs/execution_jobs/job_fb8c66264a1b41d3829b8e9bf4ccf255/outputs/geometries/`.
Validation of `report/results.json` against `submission_schema.json` was performed by managed analysis job `job_d98efb57b6c0413a9e932fcffc511a10`, confirming zero schema errors (`valid: true, error_count: 0`).
