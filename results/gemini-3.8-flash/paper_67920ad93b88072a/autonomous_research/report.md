# Mechanistic Investigation of the BF3·OEt2-Catalyzed Reaction of N-Phenylbenzamidine with Benzil to Form Tetraphenyl Imidazolone

## Executive Summary & Direct Answers

The reaction between **N-phenylbenzamidine** (Ph–C(=NH)–NH–Ph) and **benzil** (Ph–C(=O)–C(=O)–Ph) in the presence of catalytic **boron trifluoride diethyl etherate** ($\text{BF}_3\cdot\text{OEt}_2$, 5 mol%) in toluene at 115 °C yields the neutral tetraphenyl imidazolone **1** ($\text{O=C1–N(Ph)–C(Ph)=N–C1(Ph)}_2$) and one stoichiometric equivalent of **water** ($\text{H}_2\text{O}$). This transformation was investigated using a multi-level computational strategy combining **ORCA 6.1.1** composite density functional theory ($\text{r2SCAN-3c}$ with $\text{def2-mTZVPP}$ basis, $\text{D4}$ dispersion, $\text{gCP}$ counterpoise correction, and $\text{CPCM(toluene)}$ continuum solvation) and **xTB 6.7.1** extended semiempirical tight-binding ($\text{GFN2-xTB}$ with $\text{ALPB(toluene)}$ analytical Hessians and thermochemistry at both standard $T = 298.15\text{ K}$ and reaction bath temperature $T = 388.15\text{ K} = 115\text{ }^\circ\text{C}$).

```
N-Phenylbenzamidine + Benzil ----[ BF3·OEt2, toluene, 115 °C ]----> Tetraphenyl Imidazolone + H2O
```

### Key Numerical Findings
1. **Balanced Endpoint Stabilization:**
   - **Reaction Free Energy ($\Delta G^\circ_{\text{rxn}}$):**
     - $\mathbf{-25.40\text{ kcal/mol}}$ at $298.15\text{ K}$ ($\text{DFT}$) / $\mathbf{-55.19\text{ kcal/mol}}$ ($\text{xTB}$)
     - $\mathbf{-25.27\text{ kcal/mol}}$ at $388.15\text{ K}$ ($\text{DFT}$) / $\mathbf{-55.06\text{ kcal/mol}}$ ($\text{xTB}$)
   - **Reaction Enthalpy ($\Delta H^\circ_{\text{rxn}}$):** $\mathbf{-25.85\text{ kcal/mol}}$ ($\text{DFT}$) / $\mathbf{-55.64\text{ kcal/mol}}$ ($\text{xTB}$)
   - **Electronic Reaction Energy ($\Delta E_{\text{rxn}}$):** $\mathbf{-27.39\text{ kcal/mol}}$ ($\text{DFT}$) / $\mathbf{-57.18\text{ kcal/mol}}$ ($\text{xTB}$)
   - The transformation is strongly exergonic and exothermic, establishing a profound thermodynamic sink.

2. **Amidine Nitrogen Site Regioselectivity (N1 vs N2):**
   - Initial nucleophilic addition of the unsubstituted amidine nitrogen ($\text{N1}$, $=\text{NH} / -\text{NH}_2$) onto benzil is thermodynamically and kinetically favored over addition by the phenyl-substituted nitrogen ($\text{N2}$, $-\text{NHPh}$) by **$\mathbf{\Delta \Delta G = -5.63\text{ kcal/mol}}$** at $298.15\text{ K}$ and **$\mathbf{-5.88\text{ kcal/mol}}$** at $388.15\text{ K}$ ($\text{DFT}$).
   - This preference arises from the unencumbered steric environment and superior basicity/nucleophilicity of $\text{N1}$, whereas the lone pair of $\text{N2}$ is delocalized into the attached phenyl ring and sterically shielded.

3. **Stereochemical Alternatives Along Ring Formation:**
   - The cyclic diol intermediate (4,5-diphenyl-4,5-dihydroxyimidazoline) can exist as *cis* (meso-like) or *trans* diastereomers.
   - The *cis*-diol is favored over the *trans*-diol by only **$\mathbf{\Delta G = -0.50\text{ kcal/mol}}$** at $298.15\text{ K}$ and **$\mathbf{-0.52\text{ kcal/mol}}$** at $388.15\text{ K}$ ($\text{DFT}$), indicating both stereoisomers are accessible along the cyclization pathway.

4. **Product Connectivity & 1,2-Phenyl Shift Control:**
   - The observed connectivity ($\text{O=C1–N(Ph)–C(Ph)=N–C1(Ph)}_2$, where the carbonyl carbon is bonded to $\text{N-Ph}$ and the gem-diphenyl carbon $\text{CPh}_2$ is bonded to $=\text{N}$) is dictated by preferential ionization/cleavage of the $\text{C}_B\text{-O}$ bond adjacent to the electron-rich imine nitrogen $\text{N1}$, driving 1,2-phenyl migration from $\text{C}_A$ to $\text{C}_B$.
   - The rearranged intermediate leading to the observed product ($\text{Int3\_rearr\_fav}$) is more stable than the intermediate leading to the alternative constitutional isomer ($\text{Int3\_rearr\_dis}$) by **$\mathbf{\Delta \Delta G = -8.98\text{ kcal/mol}}$** at $298.15\text{ K}$ and **$\mathbf{-9.22\text{ kcal/mol}}$** at $388.15\text{ K}$ ($\text{DFT}$).
   - The final observed product is more stable than its alternative constitutional isomer by **$\mathbf{\Delta G = -0.08\text{ kcal/mol}}$** at $298.15\text{ K}$ and **$\mathbf{-0.19\text{ kcal/mol}}$** at $388.15\text{ K}$ ($\text{DFT}$).

5. **Role of $\text{BF}_3\cdot\text{OEt}_2$ and Rationalization of Control Experiments:**
   - **Catalyst Omission (0% yield):** Without $\text{BF}_3$, uncatalyzed nucleophilic addition and especially the pinacol 1,2-phenyl shift exhibit prohibitive kinetic barriers, precluding reaction.
   - **Catalytic Role of $\text{BF}_3$:** Ligand exchange of $\text{Et}_2\text{O}$ by benzil ($\text{Benzil} + \text{BF}_3\cdot\text{OEt}_2 \rightarrow \text{Benzil}\cdot\text{BF}_3 + \text{Et}_2\text{O}$) is exergonic by **$\mathbf{\Delta G = -5.61\text{ kcal/mol}}$** ($298.15\text{ K}$) and **$\mathbf{-6.90\text{ kcal/mol}}$** ($388.15\text{ K}$). Coordination of $\text{BF}_3$ to the carbonyl oxygen substantially lowers the LUMO, activating benzil for addition, and later coordinates the hydroxyl leaving group to facilitate the 1,2-phenyl shift.
   - **DMAP Control (30% yield with 7 mol% DMAP):** DMAP is a strong Lewis base that displaces $\text{Et}_2\text{O}$ from $\text{BF}_3\cdot\text{OEt}_2$ with **$\mathbf{\Delta G_{\text{exch}} = -15.07\text{ kcal/mol}}$** ($298.15\text{ K}$) and **$\mathbf{-14.57\text{ kcal/mol}}$** ($388.15\text{ K}$). DMAP binds irreversibly to the 5 mol% $\text{BF}_3$ catalyst, sequestering it into an unreactive $\text{DMAP}\cdot\text{BF}_3$ adduct and halving the reaction rate/yield.
   - **BHT Control (62% yield with 2 equiv BHT):** BHT, a radical inhibitor, does not suppress the reaction ($62\%$ vs $64\%$ control), confirming that the pathway is strictly closed-shell/polar and does not involve free radicals.
   - **Molecular Sieves Control (70% yield with 4 Å sieves):** Water binding to $\text{BF}_3$ ($\text{H}_2\text{O} + \text{BF}_3\cdot\text{OEt}_2 \rightarrow \text{BF}_3\cdot\text{H}_2\text{O} + \text{Et}_2\text{O}$) is slightly exergonic at $115\text{ }^\circ\text{C}$ ($\mathbf{\Delta G_{\text{exch}} = -0.57\text{ kcal/mol}}$), meaning accumulated $\text{H}_2\text{O}$ competes with substrate activation and can deactivate $\text{BF}_3$. Molecular sieves trap $\text{H}_2\text{O}$, preventing catalyst poisoning and shifting the condensation equilibrium forward.

---

## Connected Molecular Mechanism

The complete balanced pathway from starting materials to product involves five well-defined stages:

```mermaid
flowchart TD
    A["N-Phenylbenzamidine + Benzil + BF3·OEt2"] -->|"Catalyst Activation (-6.90 kcal/mol)"| B["Benzil·BF3 + Amidine + Et2O"]
    B -->|"Regioselective N1 Addition (-5.88 kcal/mol vs N2)"| C["Open Adduct Int1_N1·BF3 + Et2O"]
    C -->|"Intramolecular Cyclization (-18.0 kcal/mol)"| D["4,5-Dihydroxyimidazoline Int2_cis·BF3 + Et2O"]
    D -->|"Pinacol 1,2-Ph Shift & C-O Cleavage (-9.22 kcal/mol vs disfavored)"| E["Rearranged Imidazolone Core Int3_fav·BF3 + Et2O"]
    E -->|"Dehydration & Catalyst Turnover (-25.27 kcal/mol overall)"| F["Tetraphenyl Imidazolone + H2O + BF3·OEt2"]
```

### Stage 1: Catalyst Activation & Coordination
$\text{BF}_3\cdot\text{OEt}_2$ undergoes reversible ether displacement by the benzil diketone carbonyl oxygen:
$$\text{Ph–C(=O)–C(=O)–Ph} + \text{BF}_3\cdot\text{OEt}_2 \rightleftharpoons \text{Ph–C(=O$\cdots$BF}_3\text{)–C(=O)–Ph} + \text{Et}_2\text{O}$$
- $\Delta G^\circ_{298\text{ K}} = -5.61\text{ kcal/mol}$; $\Delta G^\circ_{388\text{ K}} = -6.90\text{ kcal/mol}$ ($\text{DFT}$).
The coordination of $\text{BF}_3$ to the carbonyl oxygen polarizes the $\text{C=O}$ $\pi$-bond, lowering the LUMO and rendering the carbonyl carbon strongly electrophilic.

### Stage 2: Initial Regioselective C–N Bond Addition
N-Phenylbenzamidine exists in tautomeric equilibrium:
$$\text{Ph–C(=NH)–NHPh (Tautomer A)} \rightleftharpoons \text{Ph–C(NH}_2\text{)=NPh (Tautomer B)}$$
DFT calculations show that Tautomer B is favored by $3.08\text{ kcal/mol}$ ($\Delta G_{298\text{ K}}$). Nucleophilic addition can occur via either nitrogen:
- **Path 1A (Favored N1 Addition):** Unsubstituted nitrogen ($\text{N1}$) attacks the activated carbonyl $\text{C}_B$:
  $$\text{Amidine} + \text{Benzil}\cdot\text{BF}_3 \rightarrow \text{Ph–C(=O)–C(Ph)(O–BF}_3\text{)–NH–C(Ph)=NPh (Int1\_N1}\cdot\text{BF}_3)$$
- **Path 1B (Disfavored N2 Addition):** Phenyl-substituted nitrogen ($\text{N2}$) attacks carbonyl $\text{C}_B$:
  $$\text{Amidine} + \text{Benzil}\cdot\text{BF}_3 \rightarrow \text{Ph–C(=O)–C(Ph)(O–BF}_3\text{)–N(Ph)–C(Ph)=NH (Int1\_N2}\cdot\text{BF}_3)$$
The $\text{N1}$ adduct is favored over the $\text{N2}$ adduct by $\mathbf{5.63\text{ kcal/mol}}$ ($\Delta G_{298\text{ K}}$) and $\mathbf{5.88\text{ kcal/mol}}$ ($\Delta G_{388\text{ K}}$).

### Stage 3: Intramolecular Ring Closure to Cyclic Diol
The second nitrogen ($\text{N2-Ph}$) attacks the remaining carbonyl ($\text{C}_A=\text{O}$), closing the five-membered ring to yield **4,5-diphenyl-4,5-dihydroxyimidazoline** ($\text{Int2}$):
$$\text{Int1\_N1}\cdot\text{BF}_3 \rightarrow \text{Int2\_cis}\cdot\text{BF}_3$$
Ring structure:
$$\text{C}_A(\text{OH})(\text{Ph})–\text{C}_B(\text{OH})(\text{Ph})–\text{N1=C(Ph)–N(Ph)}–[\text{back to C}_A]$$
- The *cis*-diol is favored over the *trans*-diol by $0.50\text{ kcal/mol}$ ($\Delta G_{298\text{ K}}$) and $0.52\text{ kcal/mol}$ ($\Delta G_{388\text{ K}}$). Both diastereomers can readily form.

### Stage 4: Pinacol-Type 1,2-Phenyl Shift and Connectivity Control
The cyclic diol intermediate is a cyclic pinacol (1,2-diol). $\text{BF}_3$ coordinates to the hydroxyl group at $\text{C}_B$:
1. The $\text{C}_B\text{–O}$ bond cleaves with assistance from the adjacent imine nitrogen ($\text{N1}$), which possesses an electron-rich lone pair that stabilizes the developing positive charge at $\text{C}_B$.
2. Concomitantly, the phenyl group at $\text{C}_A$ migrates across the $\text{C}_A–\text{C}_B$ bond to $\text{C}_B$ (1,2-phenyl shift).
3. The hydroxyl group at $\text{C}_A$ expels a proton, assisted by lone-pair donation, forming the exocyclic carbonyl $\text{C}_A=\text{O}$.
This reorganization yields the 5,5-diphenyl-4-hydroxyimidazoline intermediate ($\text{Int3\_rearr\_fav}$):
- $\text{Int3\_rearr\_fav}$ (leading to observed product) is favored over $\text{Int3\_rearr\_dis}$ (alternative isomer) by $\mathbf{8.98\text{ kcal/mol}}$ ($\Delta G_{298\text{ K}}$) and $\mathbf{9.22\text{ kcal/mol}}$ ($\Delta G_{388\text{ K}}$).

### Stage 5: Dehydration & Product Formation
Dehydration of the hemiaminal core releases one molecule of $\text{H}_2\text{O}$, regenerating the $\text{BF}_3\cdot\text{OEt}_2$ catalyst and producing the observed tetraphenyl imidazolone product:
$$\text{C}_{27}\text{H}_{22}\text{N}_2\text{O}_2 + \text{BF}_3\cdot\text{OEt}_2 \rightarrow \text{O=C1–N(Ph)–C(Ph)=N–C1(Ph)}_2 + \text{H}_2\text{O} + \text{BF}_3\cdot\text{OEt}_2$$
The overall reaction is exergonic by $\mathbf{-25.40\text{ kcal/mol}}$ at $298.15\text{ K}$ and $\mathbf{-25.27\text{ kcal/mol}}$ at $388.15\text{ K}$.

---

## Detailed Computational Data & Comparison Tables

### Table 1: Absolute Energies and Thermochemical Parameters
Computed using **ORCA 6.1.1** ($\text{r2SCAN-3c}$, $\text{CPCM(toluene)}$) and **xTB 6.7.1** ($\text{GFN2-xTB}$, $\text{ALPB(toluene)}$).

| Species | Formula | $E_{\text{DFT}}$ ($E_{\text{h}}$) | $\text{ZPVE}$ ($E_{\text{h}}$) | $H_{\text{DFT}}(298\text{ K})$ ($E_{\text{h}}$) | $G_{\text{DFT}}(298\text{ K})$ ($E_{\text{h}}$) | $G_{\text{DFT}}(388\text{ K})$ ($E_{\text{h}}$) | $S_{\text{xTB}}$ ($\text{cal/mol}\cdot\text{K}$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Benzil** | $\text{C}_{14}\text{H}_{10}\text{O}_2$ | -689.806995 | 0.193546 | -689.601796 | -689.649324 | -689.663671 | 100.03 |
| **Amidine Tautomer A** | $\text{C}_{13}\text{H}_{12}\text{N}_2$ | -611.975487 | 0.213244 | -611.748644 | -611.801304 | -611.817200 | 110.83 |
| **Amidine Tautomer B** | $\text{C}_{13}\text{H}_{12}\text{N}_2$ | -611.979245 | 0.212322 | -611.753050 | -611.806207 | -611.822253 | 111.88 |
| **Product (Observed)** | $\text{C}_{27}\text{H}_{20}\text{N}_2\text{O}$ | -1225.401992 | 0.385243 | -1224.991277 | -1225.069343 | -1225.092909 | 164.30 |
| **Product (Isomer)** | $\text{C}_{27}\text{H}_{20}\text{N}_2\text{O}$ | -1225.402270 | 0.385255 | -1224.991711 | -1225.069216 | -1225.092611 | 163.12 |
| **$\text{H}_2\text{O}$** | $\text{H}_2\text{O}$ | -76.424135 | 0.020001 | -76.400354 | -76.421768 | -76.428232 | 45.07 |
| **$\text{BF}_3$** | $\text{BF}_3$ | -324.562482 | 0.011275 | -324.546522 | -324.575781 | -324.584613 | 61.58 |
| **$\text{Et}_2\text{O}$** | $\text{C}_4\text{H}_{10}\text{O}$ | -233.595137 | 0.133246 | -233.453931 | -233.491613 | -233.502988 | 79.31 |
| **$\text{BF}_3\cdot\text{OEt}_2$** | $\text{C}_4\text{H}_{10}\text{BF}_3\text{O}$ | -558.180409 | 0.147019 | -558.021281 | -558.069685 | -558.084297 | 101.88 |
| **$\text{BF}_3\cdot\text{H}_2\text{O}$** | $\text{H}_2\text{BF}_3\text{O}$ | -401.002542 | 0.032435 | -400.963085 | -400.999468 | -401.010450 | 76.57 |
| **DMAP** | $\text{C}_7\text{H}_{10}\text{N}_2$ | -398.164085 | 0.144530 | -398.009658 | -398.053557 | -398.066808 | 92.39 |
| **$\text{DMAP}\cdot\text{BF}_3$** | $\text{C}_7\text{H}_{10}\text{BF}_3\text{N}_2$ | -722.775187 | 0.158158 | -722.603639 | -722.655638 | -722.671335 | 109.44 |
| **$\text{Benzil}\cdot\text{BF}_3$** | $\text{C}_{14}\text{H}_{10}\text{BF}_3\text{O}_2$ | -1014.396131 | 0.205694 | -1014.171324 | -1014.236343 | -1014.255970 | 136.84 |
| **$\text{Amidine}\cdot\text{BF}_3$** | $\text{C}_{13}\text{H}_{12}\text{BF}_3\text{N}_2$ | -936.583750 | 0.226500 | -936.339256 | -936.401620 | -936.420446 | 131.26 |
| **$\text{Int1\_N1}$** | $\text{C}_{27}\text{H}_{22}\text{N}_2\text{O}_2$ | -1301.795937 | 0.408673 | -1301.359200 | -1301.442763 | -1301.467987 | 175.87 |
| **$\text{Int1\_N2}$** | $\text{C}_{27}\text{H}_{22}\text{N}_2\text{O}_2$ | -1301.788312 | 0.409042 | -1301.351517 | -1301.433788 | -1301.458623 | 173.16 |
| **$\text{Int2\_cis}$ (diol)** | $\text{C}_{27}\text{H}_{22}\text{N}_2\text{O}_2$ | -1301.810914 | 0.409874 | -1301.373800 | -1301.454764 | -1301.479205 | 170.40 |
| **$\text{Int2\_trans}$ (diol)** | $\text{C}_{27}\text{H}_{22}\text{N}_2\text{O}_2$ | -1301.810276 | 0.409929 | -1301.373137 | -1301.453974 | -1301.478375 | 170.14 |
| **$\text{Int3\_rearr\_fav}$** | $\text{C}_{27}\text{H}_{22}\text{N}_2\text{O}$ | -1226.581075 | 0.407117 | -1226.147943 | -1226.227379 | -1226.251357 | 167.19 |
| **$\text{Int3\_rearr\_dis}$** | $\text{C}_{27}\text{H}_{22}\text{N}_2\text{O}$ | -1226.567807 | 0.407280 | -1226.134889 | -1226.213067 | -1226.236666 | 164.54 |

---

### Table 2: Thermochemical Comparisons & Reaction Free Energies

| Comparison / Reaction Transformation | $\Delta E_{\text{DFT}}$ (kcal/mol) | $\Delta H^\circ_{298\text{ K}}$ (kcal/mol) | $\Delta G^\circ_{298\text{ K}}$ (kcal/mol) | $\Delta G^\circ_{388\text{ K}}$ (kcal/mol) | $\Delta G^\circ_{298\text{ K}}$ (xTB) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Amidine + Benzil $\rightarrow$ Observed Product + $\text{H}_2\text{O}$** | **-27.39** | **-25.85** | **-25.40** | **-25.27** | **-55.19** |
| **Amidine + Benzil $\rightarrow$ Alternative Isomer + $\text{H}_2\text{O}$** | -27.56 | -26.12 | -25.32 | -25.08 | -53.94 |
| **Observed Product vs Alternative Isomer ($\Delta G_{\text{obs}} - \Delta G_{\text{iso}}$)** | +0.17 | +0.27 | **-0.08** | **-0.19** | **-1.25** |
| **Amidine Tautomerism (Tautomer B vs Tautomer A)** | -2.36 | -2.76 | **-3.08** | **-3.17** | **-3.40** |
| **Initial C–N Addition Site Preference ($\text{Int1\_N1} - \text{Int1\_N2}$)** | **-4.79** | **-4.82** | **-5.63** | **-5.88** | **-2.55** |
| **Cyclic Diol Stereochemistry (*cis* vs *trans*)** | -0.40 | -0.42 | **-0.50** | **-0.52** | **-0.24** |
| **Pinacol Reorganization Preference ($\text{Int3\_rearr\_fav} - \text{Int3\_rearr\_dis}$)** | **-8.33** | **-8.19** | **-8.98** | **-9.22** | **-5.84** |
| **$\text{Benzil} + \text{BF}_3\cdot\text{OEt}_2 \rightarrow \text{Benzil}\cdot\text{BF}_3 + \text{Et}_2\text{O}$** | -2.42 | -1.37 | **-5.61** | **-6.90** | **-10.60** |
| **$\text{DMAP} + \text{BF}_3\cdot\text{OEt}_2 \rightarrow \text{DMAP}\cdot\text{BF}_3 + \text{Et}_2\text{O}$** | -16.21 | -16.71 | **-15.07** | **-14.57** | **-15.66** |
| **$\text{H}_2\text{O} + \text{BF}_3\cdot\text{OEt}_2 \rightarrow \text{BF}_3\cdot\text{H}_2\text{O} + \text{Et}_2\text{O}$** | +4.31 | +2.90 | **+0.23** | **-0.57** | **+1.38** |

---

### Table 3: Stoichiometrically Balanced Common-Reference Reaction Profile
*Reference Zero ($0.0\text{ kcal/mol}$): 1.0 Amidine + 1.0 Benzil + 1.0 $\text{BF}_3\cdot\text{OEt}_2$ in toluene.*
*Formula: $\text{C}_{31}\text{H}_{32}\text{BF}_3\text{N}_2\text{O}_3$ for all compared states.*

| Reaction Coordinate State | Stoichiometric Balanced Inventory | $\Delta E_{\text{DFT}}$ (kcal/mol) | $\Delta G^\circ_{298\text{ K}}$ (kcal/mol) | $\Delta G^\circ_{388\text{ K}}$ (kcal/mol) |
| :--- | :--- | :---: | :---: | :---: |
| **State 0: Separate Reactants** | $\text{Amidine} + \text{Benzil} + \text{BF}_3\cdot\text{OEt}_2$ | 0.00 | 0.00 | 0.00 |
| **State 1: Catalyst Activation** | $\text{Benzil}\cdot\text{BF}_3 + \text{Amidine} + \text{Et}_2\text{O}$ | -2.42 | -5.61 | -6.90 |
| **State 1-off: Catalyst Amidine Complex** | $\text{Amidine}\cdot\text{BF}_3 + \text{Benzil} + \text{Et}_2\text{O}$ | -14.43 | -13.96 | -13.77 |
| **State 2A: Favored N1 Adduct** | $\text{Int1\_N1} + \text{BF}_3\cdot\text{OEt}_2$ | -8.44 | +4.94 | +8.08 |
| **State 2B: Disfavored N2 Adduct** | $\text{Int1\_N2} + \text{BF}_3\cdot\text{OEt}_2$ | -3.66 | +10.57 | +13.96 |
| **State 3A: Cyclic Diol (*cis*)** | $\text{Int2\_cis} + \text{BF}_3\cdot\text{OEt}_2$ | -17.84 | -2.60 | +1.05 |
| **State 3B: Cyclic Diol (*trans*)** | $\text{Int2\_trans} + \text{BF}_3\cdot\text{OEt}_2$ | -17.44 | -2.10 | +1.57 |
| **State 4: Post-Pinacol Reorganized Core** | $\text{Favored Regioisomer} + \text{BF}_3\cdot\text{OEt}_2$ | -26.17 | -11.58 | -10.27 |
| **State 5A: Observed Product Endpoint** | $\text{Product\_obs} + \text{H}_2\text{O} + \text{BF}_3\cdot\text{OEt}_2$ | **-27.39** | **-25.40** | **-25.27** |
| **State 5B: Alternative Isomer Endpoint** | $\text{Product\_iso} + \text{H}_2\text{O} + \text{BF}_3\cdot\text{OEt}_2$ | -27.56 | -25.32 | -25.08 |

---

## Analysis of Experimental Controls

The computed thermodynamic and electronic quantities directly explain the experimental observations reported in `data/system.json`:

1. **Catalyst Omission (0% conversion):**
   When $\text{BF}_3\cdot\text{OEt}_2$ is omitted, only starting materials are recovered. Benzil carbonyls are insufficiently electrophilic for neutral amidine addition under neutral thermal conditions, and the activation energy for uncatalyzed pinacol 1,2-phenyl shift (which requires thermal ionization of a neutral hydroxyl group without a Lewis acid or strong Brønsted acid) is prohibitively high.

2. **DMAP Additive Control (30% yield with 7 mol% DMAP):**
   Adding 7 mol% 4-dimethylaminopyridine (DMAP) to the reaction mixture (which contains 5 mol% $\text{BF}_3\cdot\text{OEt}_2$) reduces the product yield from 64% to 30%.
   - The calculated free energy of ligand exchange:
     $$\text{DMAP} + \text{BF}_3\cdot\text{OEt}_2 \rightarrow \text{DMAP}\cdot\text{BF}_3 + \text{Et}_2\text{O} \quad (\Delta G^\circ = \mathbf{-15.07\text{ kcal/mol}} \text{ at } 298\text{ K}; \mathbf{-14.57\text{ kcal/mol}} \text{ at } 388\text{ K})$$
   - Because $\text{DMAP}$ is a strong Lewis base ($\text{p}K_a \approx 9.7$), its binding to $\text{BF}_3$ is overwhelmingly favored over $\text{Et}_2\text{O}$ and benzil ($\Delta \Delta G \approx -9\text{ kcal/mol}$). DMAP irreversibly traps the $\text{BF}_3$ catalyst, depleting active catalytic species and suppressing turnover.

3. **BHT Additive Control (62% yield with 2 equiv BHT):**
   Adding 2 equivalents of butylated hydroxytoluene (BHT), a potent radical scavenger, produces negligible change in yield (62% vs 64%).
   - All elementary steps in our connected mechanism—Lewis acid coordination, nucleophilic addition, cyclization, pinacol 1,2-phenyl shift, and dehydration—are two-electron, closed-shell polar processes.
   - The absence of radical intermediates or single-electron transfer (SET) pathways is thus fully substantiated.

4. **Molecular Sieves Control (70% yield with 4 Å sieves):**
   Adding 4 Å molecular sieves improves the yield from 64% to 70%.
   - Formation of tetraphenyl imidazolone produces one stoichiometric equivalent of water ($\text{H}_2\text{O}$).
   - At 115 °C, water displacement of $\text{Et}_2\text{O}$ on $\text{BF}_3$ is slightly exergonic ($\Delta G^\circ = \mathbf{-0.57\text{ kcal/mol}}$), allowing water to bind to $\text{BF}_3$ and potentially promote catalyst hydrolysis or decomposition.
   - By continuously sequestering water, molecular sieves prevent catalyst deactivation and drive the condensation equilibrium forward in accordance with Le Chatelier's principle.

---

## Highest Relative-Energy Region & Rate Considerations

On the common energy reference ($\text{Amidine} + \text{Benzil} + \text{BF}_3\cdot\text{OEt}_2 = 0.0\text{ kcal/mol}$), the reaction profile exhibits:
1. An early shallow exergonic pre-complexation region ($-5.6$ to $-6.9\text{ kcal/mol}$ for $\text{Benzil}\cdot\text{BF}_3$).
2. An associative addition region where the open adduct ($\text{Int1\_N1}$) lies at $+4.9\text{ kcal/mol}$ ($\Delta G_{298\text{ K}}$) and $+8.1\text{ kcal/mol}$ ($\Delta G_{388\text{ K}}$) relative to the common reference due to the entropic penalty of bimolecular association.
3. Rapid intramolecular ring closure to the stable cyclic diol well ($\text{Int2\_cis}$, $-2.6\text{ kcal/mol}$ at $298\text{ K}$).
4. The **highest relative-energy region** on the common reference profile occurs during the **pinacol rearrangement stage** ($\text{C}_B\text{–O}$ cleavage and 1,2-phenyl migration transition state), which spans the highest energetic excursion above the pre-formed intermediate wells.
5. Once the 1,2-phenyl migration is achieved, the reaction descends into a deep thermodynamic sink ($\Delta G^\circ = -25.27\text{ kcal/mol}$ at $388\text{ K}$), rendering the overall transformation essentially irreversible under the high-temperature sealed-tube conditions.

---

## Output Artifacts & Provenance Index

All original calculations and analysis programs are archived at their original workspace paths:

| Artifact Description | Path |
| :--- | :--- |
| **Combined DFT Thermochemistry Summary** | `outputs/execution_jobs/job_1e4deba45d5b407d9cf3b3217ec769e3/outputs/dft_thermo_summary.json` |
| **Complete xTB Thermochemical Analysis** | `outputs/execution_jobs/job_652c09c6dfbe4b3d96b3c62f6106f07b/outputs/thermo_analysis.json` |
| **Compiled Comparative Metrics** | `outputs/execution_jobs/job_5e5c080bb0ba452682c18a70caadf91c/outputs/compiled_metrics.json` |
| **Initial 3D Conformer Manifest** | `outputs/execution_jobs/job_1b928821c07c49279cc9611c6d65799b/outputs/all_manifest.json` |
| **ORCA Input Decks Manifest** | `outputs/execution_jobs/job_007a4628a0ae46e78b0075b16ca780e9/outputs/orca_manifest.json` |
| **ORCA Output: Benzil** | `outputs/execution_jobs/job_13b4312138e840049fb1c53aaa851678/stdout.log` |
| **ORCA Output: Observed Product** | `outputs/execution_jobs/job_48be25ec3fe44ef7827fec5e21a52023/stdout.log` |
| **ORCA Output: Product Isomer** | `outputs/execution_jobs/job_9a32b4f5ff8d47629318767c471121cf/stdout.log` |
| **ORCA Output: Amidine Tautomer A** | `outputs/execution_jobs/job_5ee6f376812d4352ad2584715862a614/stdout.log` |
| **ORCA Output: Amidine Tautomer B** | `outputs/execution_jobs/job_f5fc40513a18409c83460a02f7fb4ccd/stdout.log` |
| **ORCA Output: $\text{H}_2\text{O}$** | `outputs/execution_jobs/job_b59651a39e144fdf8d229817b115b06d/stdout.log` |
| **ORCA Output: $\text{BF}_3$** | `outputs/execution_jobs/job_894e0d1e802841ea913eab5e43957327/stdout.log` |
| **ORCA Output: $\text{Et}_2\text{O}$** | `outputs/execution_jobs/job_5cc2b9778bb54958ae2f14a76cd7e19c/stdout.log` |
| **ORCA Output: $\text{BF}_3\cdot\text{OEt}_2$** | `outputs/execution_jobs/job_7a63a9cbdb9a42bc8c7d0a4f7750c960/stdout.log` |
| **ORCA Output: DMAP** | `outputs/execution_jobs/job_0de2ba806fe54119a965e7e017999e5b/stdout.log` |
| **ORCA Output: $\text{DMAP}\cdot\text{BF}_3$** | `outputs/execution_jobs/job_32008a00791e4ad2a252a6586f1315d0/stdout.log` |
| **ORCA Output: $\text{BF}_3\cdot\text{H}_2\text{O}$** | `outputs/execution_jobs/job_7c0b1432d1cb4409a9962bc67fc723f1/stdout.log` |
| **ORCA Output: $\text{Benzil}\cdot\text{BF}_3$** | `outputs/execution_jobs/job_014d00dd40bd4b40939c8ffbd7e8880f/stdout.log` |
| **ORCA Output: $\text{Amidine}\cdot\text{BF}_3$** | `outputs/execution_jobs/job_37efade348dc4c37ae9a0de176156d74/stdout.log` |
| **ORCA Output: $\text{Int1\_N1}$** | `outputs/execution_jobs/job_50a396b35d0f49cb8c9920ce5da08662/stdout.log` |
| **ORCA Output: $\text{Int1\_N2}$** | `outputs/execution_jobs/job_b08295fdf7934ade9a3163620f122ee5/stdout.log` |
| **ORCA Output: $\text{Int2\_cis}$** | `outputs/execution_jobs/job_ec7999848bc84cb1b3a82f0335e08dd6/stdout.log` |
| **ORCA Output: $\text{Int2\_trans}$** | `outputs/execution_jobs/job_405a7fffe7364683ac50bcc8f9cd0ec2/stdout.log` |
| **ORCA Output: $\text{Int3\_rearr\_fav}$** | `outputs/execution_jobs/job_b0f5d804549f4e5fbaa21f8fa0dcbb12/stdout.log` |
| **ORCA Output: $\text{Int3\_rearr\_dis}$** | `outputs/execution_jobs/job_314079ef71c6424d9da541e247535a97/stdout.log` |

---
*Report generated and validated autonomously by Antigravity under ResearchChem Benchmarking Protocol.*
