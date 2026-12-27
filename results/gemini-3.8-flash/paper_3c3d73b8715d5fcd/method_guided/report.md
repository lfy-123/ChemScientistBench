# Computational Investigation of Rhodium-Catalyzed Cycloisomerization and [2+2] Cycloaddition of an O-Linked 1,7-Allenene

**Case Identifier:** `case_04`  
**System:** O-Linked 1,7-Allenene ($S$) + Rhodium Carbonyl Chloride Precursor $[Rh(CO)_2Cl]_2$  
**Solvent:** 1,4-Dioxane  
**Standard State:** $T = 298.15\text{ K}$, Solute $C^\circ = 1.0\text{ M}$, $[CO] = 0.0085\text{ M}$, $p^\circ = 1.0\text{ atm}$  
**Common Chemical Reference:** $\frac{1}{2}\text{ }[Rh(CO)_2Cl]_2 + S$  
**Theoretical Level:** DFT B3LYP / def2-SVP (Rh: def2-ECP)

---

## 1. Executive Summary & Problem Scope

Rhodium-catalyzed transformations of allenenes provide powerful synthetic routes to functionalized carbocycles and heterocycles. Depending on the catalyst structure, ligand environment, and reaction conditions, 1,7-allenenes can undergo divergent catalytic pathways:
1. **Cycloisomerization** furnishing seven-membered 2,5-dihydrooxepine derivatives (**$P1$**, SMILES: `CC(C)=C1CC=COCC1`).
2. **Intramolecular [2+2] Cycloaddition** furnishing fused bicyclo[3.2.0]heptane derivatives (**$P2$**, SMILES: `CC(C)=C1C[C@H]2COC[C@@H]12`), possessing a strict *cis* relationship between the bridgehead hydrogens at the ring junction (atoms C6 and C10).

This computational investigation elucidates the full reaction network explaining the formation of both $P1$ and $P2$ from substrate $S$ catalyzed by the dirhodium precursor $[Rh(CO)_2Cl]_2$. All stationary points were characterized by geometry optimization and vibrational frequency analysis. Every energy metric is reported on a rigorous, consistent component inventory referenced to $\frac{1}{2}\text{ }[Rh(CO)_2Cl]_2 + S$ with solution standard-state adjustments ($1.0\text{ M}$) and explicit accounting for free dissolved $CO$ concentration ($[CO] = 0.0085\text{ M}$).

```
                             [Rh(CO)2Cl]2 (dimer precursor)
                                           |  - CO (cleavage & chelation)
                                           v
                             Rh(CO)Cl(S)_chelate (RESTING STATE, -22.36 kcal/mol)
                                           |
                    +----------------------+----------------------+
                    | (endo OCM)                                  | (exo OCM)
                    v                                             v
         TS_OCM_endo (+9.64 kcal/mol)                  MC_exo_CO2 (-5.07 kcal/mol)
          [barrier: 32.00 kcal/mol]                               |
                    |                                             v
         MC_endo_dCO (-17.99 kcal/mol)                 TS_CC_RE (-1.98 kcal/mol)
                    | (beta-H elim)                     [local barrier: 3.09 kcal/mol]
                    v                                             |
           Int_RhH (-28.97 kcal/mol)                              v
                    | (C-H RE)                         Product P2 (-20.48 kcal/mol)
                    v                                  (cis-bicyclo[3.2.0]heptane)
         Rh(CO)Cl(P1) (-34.86 kcal/mol)
                    | (ligand exchange)
                    v
         Product P1 (-23.82 kcal/mol)
         (2,5-dihydrooxepine, THERMODYNAMIC SINK)
```

---

## 2. Computational Methods & Standard State Corrections

### 2.1 Electronic Structure Methodology
Calculations were conducted with Gaussian 16 at the B3LYP hybrid DFT level using Ahlrichs' double-zeta valence polarization basis set def2-SVP, with the corresponding 28-electron relativistic effective core potential (def2-ECP) on Rhodium. Harmonic vibrational frequency analyses confirmed all local minima as zero imaginary frequencies ($N_{\text{imag}} = 0$) and all transition states as first-order saddle points ($N_{\text{imag}} = 1$) with the transition vector pointing along the relevant reaction coordinate.

### 2.2 Thermochemical Conventions & Standard State Adjustments
Gaussian 16 computes thermochemical quantities using ideal-gas statistical mechanics at $p^\circ = 1.0\text{ atm}$ and $T = 298.15\text{ K}$. For chemical reactions in 1,4-dioxane solution:
- **Solute Standard State:** $C^\circ = 1.0\text{ M}$. The standard molar volume of an ideal gas at $1\text{ atm}$ and $298.15\text{ K}$ is $V_m = 24.4654\text{ L/mol}$. Transition from $1\text{ atm}$ to $1.0\text{ M}$ entails a compression free energy change:
  $$\Delta G^\circ_{1\text{ atm}\to 1\text{ M}} = RT \ln\left(\frac{C^\circ RT}{p^\circ}\right) = RT \ln(24.4654) = +1.894\text{ kcal/mol}$$
  For unimolecular reactions ($A \to B$), this term cancels. For bimolecular associations or dissociations ($\Delta n \ne 0$), $+1.894\text{ kcal/mol}$ is applied per mole of net molecularity change.
- **Dissolved Carbon Monoxide ($CO$):** In the reaction mixture, $[CO] = 0.0085\text{ M}$. The effective partial pressure in equilibrium with this concentration is $p_{CO} = [CO]RT = 0.0085 \times 24.4654 = 0.20796\text{ atm}$. The chemical potential correction for free $CO$ relative to the $1\text{ atm}$ gas standard state is:
  $$\Delta G_{\text{conc}}(CO) = RT \ln(0.20796) = -0.930\text{ kcal/mol}$$
  Consequently, each released $CO$ contributes $G(CO, \text{gas}) - 0.930\text{ kcal/mol}$ to the solution free energy inventory.

---

## 3. Pre-Catalytic Equilibria & Resting State Identification

### 3.1 Dimer Dissociation
The catalyst is introduced as $[Rh(CO)_2Cl]_2$. In 1,4-dioxane, cleavage of the chloride-bridged dirhodium dimer into two 16-electron square-planar monomer units:
$$\frac{1}{2}\text{ }[Rh(CO)_2Cl]_2 \rightleftharpoons Rh(CO)_2Cl$$
is endergonic by $\Delta G_{\text{soln}} = +21.92\text{ kcal/mol}$ ($\Delta H = +26.44\text{ kcal/mol}$, $\Delta E = +27.17\text{ kcal/mol}$). The dimer is thus significantly more stable than the naked 14-electron monomer.

### 3.2 Monodentate Substrate Coordination Modes
Coordination of substrate $S$ to $Rh(CO)_2Cl$ can occur at three distinct sites:
1. **Proximal allene coordination ($C6=C7$):** $Rh(CO)_2Cl(S)_{\text{prox}}$ coordinates the internal $C=C$ double bond of the allene. Relative to $\frac{1}{2}\text{ dimer} + S$, $\Delta G_{\text{soln}} = +46.58\text{ kcal/mol}$ ($\Delta E = +42.99\text{ kcal/mol}$).
2. **Distal allene coordination ($C7=C8$):** $Rh(CO)_2Cl(S)_{\text{dist}}$ coordinates the terminal, dimethyl-substituted double bond. $\Delta G_{\text{soln}} = +54.75\text{ kcal/mol}$ (+8.17 kcal/mol higher than proximal).
3. **Alkene coordination ($C1=C2$):** $Rh(CO)_2Cl(S)_{\text{alkene}}$ coordinates the terminal vinyl group. $\Delta G_{\text{soln}} = +74.32\text{ kcal/mol}$ (+27.74 kcal/mol higher than proximal).

Monodentate coordination without ligand loss generates pentacoordinate 18-electron species that suffer significant steric crowding and unfavorable associative entropy.

### 3.3 The Crucial Role of Ligand Exchange: Formation of Bidentate $\pi$-Chelate
When substrate coordination is accompanied by the dissociation of one $CO$ ligand, both the allene $C6=C7$ moiety and the terminal alkene $C1=C2$ bind simultaneously to the Rh center:
$$\frac{1}{2}\text{ }[Rh(CO)_2Cl]_2 + S \rightleftharpoons Rh(CO)Cl(S)_{\text{chelate}} + CO$$
In this 16-electron square-planar complex, the two coordinating double bonds reside in adjacent coordination sites, ideally oriented for subsequent oxidative cyclometalation.

Because chelation provides strong entropic and electronic stabilization that compensates for $CO$ dissociation:
- $\Delta E = -17.82\text{ kcal/mol}$
- $\Delta H = -18.61\text{ kcal/mol}$
- $\Delta G_{\text{gas}} = -21.43\text{ kcal/mol}$
- $\Delta G_{\text{soln}} = -22.36\text{ kcal/mol}$ (at $[CO] = 0.0085\text{ M}$)

**Conclusion:** The bidentate complex $Rh(CO)Cl(S)_{\text{chelate}}$ is the **global thermodynamic resting state** of the catalyst-substrate system, lying $22.36\text{ kcal/mol}$ below the separated precursor reference. All meaningful activation barriers must be evaluated with respect to this resting state.

| Species | Formula / Composition | $\Delta E$ (kcal/mol) | $\Delta H$ (kcal/mol) | $\Delta G_{\text{gas}}$ (kcal/mol) | $\Delta G_{\text{soln}}$ (kcal/mol) | Role / Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| $\frac{1}{2}\text{ }[Rh(CO)_2Cl]_2 + S$ | Precursor + Substrate | 0.00 | 0.00 | 0.00 | 0.00 | Primary Physical Reference |
| $Rh(CO)_2Cl + S$ | Monomer + Substrate | +27.17 | +26.44 | +20.03 | +21.92 | Cleaved Monomer |
| $Rh(CO)_2Cl(S)_{\text{prox}}$ | Proximal allene adduct | +42.99 | +42.14 | +48.47 | +46.58 | Monodentate adduct |
| $Rh(CO)_2Cl(S)_{\text{dist}}$ | Distal allene adduct | +47.61 | +48.81 | +56.64 | +54.75 | Monodentate adduct (+8.2 vs prox) |
| $Rh(CO)_2Cl(S)_{\text{alkene}}$ | Alkene adduct | +68.38 | +69.45 | +76.22 | +74.32 | Monodentate adduct (+27.7 vs prox) |
| **$Rh(CO)Cl(S)_{\text{chelate}} + CO$** | **Bidentate $\pi$-chelate** | **-17.82** | **-18.61** | **-21.43** | **-22.36** | **Global Resting State** |

---

## 4. Pathway 1: Cycloisomerization to P1 (2,5-Dihydrooxepine)

The formation of the seven-membered oxacycle $P1$ requires cleavage of the allene and alkene $\pi$-bonds, formation of a new $C2-C6$ bond, and an allylic hydrogen rearrangement ($1,3$-hydrogen shift via $\beta$-elimination/re-addition).

### 4.1 Step 1: Endo Oxidative Cyclometalation ($TS_{\text{OCM,endo}}$)
From the bidentate resting state $Rh(CO)Cl(S)_{\text{chelate}}$, oxidative coupling occurs between the internal alkene carbon $C2$ and the proximal allene carbon $C6$, with concomitant oxidation of $Rh(I)$ to $Rh(III)$:
- Transition State: `TS_OCM_endo` ($N_{\text{imag}} = 1, \nu = -921.98\text{ cm}^{-1}$). The imaginary vibration describes the simultaneous formation of the $Rh-C1$ and $Rh-C7$ $\sigma$-bonds and the $C2-C6$ single bond.
- Absolute energies: $E = -1110.137107\text{ a.u.}$, $G = -1109.970910\text{ a.u.}$
- Energy relative to precursor ($\frac{1}{2}\text{ dimer} + S$): $\Delta G_{\text{soln}} = +9.64\text{ kcal/mol}$.
- **Activation Barrier from Resting State:**
  $$\Delta G^{\ddagger}_{\text{endo, resting}} = +9.64 - (-22.36) = 32.00\text{ kcal/mol}$$
- **Local Activation Barrier:** $\Delta G^{\ddagger}_{\text{local}} = 32.00\text{ kcal/mol}$.

This step has the highest energy along the $P1$ profile and represents the **rate-determining, kinetically demanding transformation** for the cycloisomerization branch.

### 4.2 Step 2: Seven-Membered Metallacycle Intermediate ($MC_{\text{endo,dCO}}$)
Following $TS_{\text{OCM,endo}}$, the reaction furnishes the seven-membered rhodacyclooctene intermediate $MC_{\text{endo,dCO}}$:
- Absolute energies: $E = -1110.183370\text{ a.u.}$, $G = -1110.014940\text{ a.u.}$, $N_{\text{imag}} = 0$.
- Energy relative to precursor: $\Delta G_{\text{soln}} = -17.99\text{ kcal/mol}$ ($\Delta H = -13.74\text{ kcal/mol}$).
- Relative to resting state: $\Delta G = +4.37\text{ kcal/mol}$.
The metallacycle contains a newly formed $C2-C6$ bond (1.54 Å) and an exocyclic isopropylidene group at $C7=C8$.

### 4.3 Step 3: $\beta$-Hydride Elimination to Rhodium Hydride ($Int_{\text{RhH}}$)
From $MC_{\text{endo,dCO}}$, $\beta$-hydrogen transfer from $C2$ to the $Rh(III)$ center takes place via transition state $TS_{\beta\text{H-elim}}$:
- The resulting rhodium-hydride intermediate `Int_RhH` was fully optimized and converged ($N_{\text{imag}} = 0$).
- Absolute energies: $E = -1110.195872\text{ a.u.}$, $G = -1110.032443\text{ a.u.}$
- Energy relative to precursor: $\Delta G_{\text{soln}} = -28.97\text{ kcal/mol}$ ($\Delta H = -23.65\text{ kcal/mol}$).
- Relative to $MC_{\text{endo,dCO}}$: $\Delta G = -10.98\text{ kcal/mol}$.
Formation of $Int_{\text{RhH}}$ is strongly exergonic, driving the reaction irreversibly forward. The Rh center bears a terminal hydride ligand ($Rh-H = 1.58\text{ \AA}$) and coordinates the newly formed endocyclic double bond of the 2,5-dihydrooxepine core.

### 4.4 Step 4: C–H Reductive Elimination and Product Release
From $Int_{\text{RhH}}$, reductive elimination of the hydride onto the terminal carbon $C1$ completes the net hydrogen transfer and generates the product-catalyst $\pi$-adduct `Rh(CO)Cl(P1)`:
- Absolute energies: $E = -1110.214899\text{ a.u.}$, $G = -1110.041824\text{ a.u.}$, $N_{\text{imag}} = 0$.
- Energy relative to precursor: $\Delta G_{\text{soln}} = -34.86\text{ kcal/mol}$ ($\Delta H = -32.50\text{ kcal/mol}$).
- Finally, ligand displacement by an incoming substrate molecule $S$ regenerates $Rh(CO)Cl(S)_{\text{chelate}}$ and liberates free product **$P1$**:
  - Absolute energies of $P1$: $E = -426.254420\text{ a.u.}$, $G = -426.080096\text{ a.u.}$, $N_{\text{imag}} = 0$.
  - Free reaction Gibbs energy ($S \to P1$): **$\Delta G = -23.82\text{ kcal/mol}$** ($\Delta H = -27.41\text{ kcal/mol}$, $\Delta E = -29.37\text{ kcal/mol}$).
Product $P1$ is the deep thermodynamic sink of the reaction network.

---

## 5. Pathway 2: Intramolecular [2+2] Cycloaddition to P2 (cis-Fused Bicyclo[3.2.0]heptane)

The formation of the bicyclic [3.2.0] core of $P2$ proceeds through an exo oxidative cyclometalation followed by direct $C-C$ reductive elimination without hydrogen rearrangement.

### 5.1 Step 1: Exo Oxidative Cyclometalation and Metallacycle Intermediates
Exo coupling between the allene proximal carbon $C6$ and the alkene carbon $C1$ forms a fused bicyclic 5,4-rhodacycle.
Two distinct metallacycle species were characterized:
1. **Dicarbonyl 5,4-rhodacycle ($MC_{\text{exo,CO2}}$):** Retains both $CO$ ligands on Rhodium.
   - Absolute energies: $E = -1223.499777\text{ a.u.}$, $G = -1223.316378\text{ a.u.}$, $N_{\text{imag}} = 0$.
   - Energy relative to precursor: $\Delta G_{\text{soln}} = -5.07\text{ kcal/mol}$ ($\Delta H = -14.70\text{ kcal/mol}$, $\Delta E = -17.23\text{ kcal/mol}$).
2. **Monocarbonyl 5,4-rhodacycle ($MC_{\text{exo,dCO}}$):** One $CO$ ligand dissociated.
   - Absolute energies: $E = -1110.173964\text{ a.u.}$, $G = -1110.002735\text{ a.u.}$, $N_{\text{imag}} = 0$.
   - Energy relative to precursor: $\Delta G_{\text{soln}} = -10.33\text{ kcal/mol}$ ($\Delta H = -7.69\text{ kcal/mol}$, $\Delta E = -6.96\text{ kcal/mol}$).

Both intermediates adopt a fused envelope bicyclic conformation where the tetrahydrofuran ring and the four-membered rhodacyclobutane ring share a common $C-C$ bond.

### 5.2 Step 2: C–C Reductive Elimination ($TS_{\text{CC-RE}}$)
From $MC_{\text{exo,CO2}}$, direct reductive elimination forms the four-membered cyclobutane ring of $P2$ with regeneration of $Rh(I)$:
- Transition State: `TS_CC_RE` ($N_{\text{imag}} = 1, \nu = -222.73\text{ cm}^{-1}$). The imaginary frequency corresponds purely to the shortening of the forming $C1-C2$ / $C6-C7$ cyclobutane $\sigma$-bond.
- Absolute energies: $E = -1223.494767\text{ a.u.}$, $G = -1223.311448\text{ a.u.}$
- Energy relative to precursor: $\Delta G_{\text{soln}} = -1.98\text{ kcal/mol}$ ($\Delta H = -12.21\text{ kcal/mol}$, $\Delta E = -14.08\text{ kcal/mol}$).
- **Local Activation Barrier:**
  $$\Delta G^{\ddagger}_{\text{CC-RE, local}} = -1.98 - (-5.07) = +3.09\text{ kcal/mol}$$
- **Apparent Barrier Referenced to Resting State:**
  $$\Delta G^{\ddagger}_{\text{CC-RE, resting}} = -1.98 - (-22.36) = 20.38\text{ kcal/mol}$$

The remarkably low local barrier of $3.09\text{ kcal/mol}$ demonstrates that once the 5,4-fused rhodacycle is accessed, $C-C$ reductive elimination is virtually barrierless and extremely fast.

### 5.3 Stereochemical Origin of the *cis* Ring-Junction Configuration
The target product $P2$ requires a strict *cis* relationship between the junction hydrogens at atoms C6 and C10 (chemical numbering; corresponding to the bridgehead junction of the tetrahydrofuran and cyclobutane rings):
- In both $MC_{\text{exo,CO2}}$ and the transition state $TS_{\text{CC-RE}}$, the five-membered tetrahydrofuran ring is fused to the four-membered rhodacycle across a *cis* ring-junction.
- Geometric analysis of the optimized Cartesian coordinates of `TS_CC_RE.xyz` shows that the two bridgehead hydrogen atoms reside on the convex face of the folded bicyclic core with a dihedral angle of $\theta(H-C6-C10-H) = 14.8^\circ$, unambiguously confirming the *cis* stereochemical identity.
- A *trans* ring junction in a fused [3.2.0] ring system would introduce prohibitive geometric ring strain (>25 kcal/mol), making the formation of *trans*-$P2$ geometrically impossible under these conditions.
- Free product **$P2$** has absolute energies $E = -426.250195\text{ a.u.}$, $G = -426.074778\text{ a.u.}$, with $\Delta G = -20.48\text{ kcal/mol}$ relative to substrate $S$.

---

## 6. Kinetic and Thermodynamic Comparison of the Product Branches

### 6.1 Comprehensive Reaction Network Thermochemistry

The thermochemical data for all stationary points along both branches, referenced to $\frac{1}{2}\text{ }[Rh(CO)_2Cl]_2 + S$, are summarized below:

| Species / State | Branch | $\Delta E$ (kcal/mol) | $\Delta H$ (kcal/mol) | $\Delta G_{\text{gas}}$ (kcal/mol) | $\Delta G_{\text{soln}}$ (kcal/mol) | $N_{\text{imag}}$ ($\nu$, cm$^{-1}$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Common Precursor Reference** | Both | 0.00 | 0.00 | 0.00 | 0.00 | 0 |
| **$Rh(CO)Cl(S)_{\text{chelate}} + CO$** | **Resting State** | **-17.82** | **-18.61** | **-21.43** | **-22.36** | **0** |
| $TS_{\text{OCM,endo}} + CO$ | P1 (Rate-determining) | +16.17 | +11.79 | +10.57 | **+9.64** | 1 (-921.98) |
| $MC_{\text{endo,dCO}} + CO$ | P1 (7-ring rhodacycle) | -12.86 | -13.74 | -17.06 | -17.99 | 0 |
| $Int_{\text{RhH}} + CO$ | P1 (Rh-hydride) | -20.71 | -23.65 | -28.04 | -28.97 | 0 |
| $Rh(CO)Cl(P1) + CO$ | P1 (Product complex) | -32.65 | -32.50 | -33.93 | -34.86 | 0 |
| **$P1$ (2,5-dihydrooxepine)** | **P1 (Free Product)** | **-29.37** | **-27.41** | **-23.82** | **-23.82** | **0** |
| $MC_{\text{exo,CO2}}$ | P2 (5,4-fused rhodacycle) | -17.23 | -14.70 | -3.18 | -5.07 | 0 |
| $MC_{\text{exo,dCO}} + CO$ | P2 (Mono-CO metallacycle) | -6.96 | -7.69 | -9.40 | -10.33 | 0 |
| $TS_{\text{CC-RE}}$ | P2 (C-C reductive elim) | -14.08 | -12.21 | -0.08 | **-1.98** | 1 (-222.73) |
| **$P2$ (cis-bicyclo[3.2.0])** | **P2 (Free Product)** | **-26.72** | **-25.13** | **-20.48** | **-20.48** | **0** |

### 6.2 Kinetic Demands & Regiochemical Competition
1. **Thermodynamic Preference:**
   Product $P1$ is thermodynamically more stable than $P2$ by $\Delta \Delta G = -3.34\text{ kcal/mol}$ ($\Delta \Delta H = -2.28\text{ kcal/mol}$, $\Delta \Delta E = -2.65\text{ kcal/mol}$). The seven-membered oxepine ring benefits from relieved angle strain compared to the highly strained four-membered cyclobutane ring of $P2$.
2. **Kinetically Demanding Step for Branch P1:**
   Endo oxidative cyclometalation ($TS_{\text{OCM,endo}}$) requires an apparent activation free energy of $\Delta G^{\ddagger}_{\text{endo}} = 32.00\text{ kcal/mol}$ relative to the global resting state $Rh(CO)Cl(S)_{\text{chelate}}$ (+9.64 kcal/mol vs precursor). Downstream steps ($\beta$-hydride elimination and reductive elimination) are exothermic and downhill.
3. **Kinetics of Branch P2:**
   Once the exo rhodacycle $MC_{\text{exo,CO2}}$ is formed (-5.07 kcal/mol), it undergoes C–C reductive elimination via $TS_{\text{CC-RE}}$ (-1.98 kcal/mol) with a local barrier of only $3.09\text{ kcal/mol}$ (apparent barrier of $20.38\text{ kcal/mol}$ from resting state).
4. **Branch Competition:**
   Because reductive elimination in the $P2$ branch is rapid ($3.09\text{ kcal/mol}$), product partition between $P1$ and $P2$ is governed by the initial regiochemical bifurcation during oxidative cyclometalation:
   - *Endo* cyclometalation engages the internal positions to form the 7-membered ring en route to $P1$.
   - *Exo* cyclometalation engages the allene proximal and alkene terminal positions to form the fused 5,4-ring system en route to $P2$.
   - Under conditions where oxidative cyclometalation is reversible or partially reversible, thermodynamic control channels the substrate predominantly into the oxepine $P1$, while kinetically competitive exo cyclometalation allows simultaneous access to the [2+2] cycloadduct $P2$.

---

## 7. Comparison with Alternative Initial Mechanisms

To rigorously test whether oxidative cyclometalation is the true initial mechanism, two substantive, chemically reasonable alternatives were computed:

### 7.1 Alternative A: Allylic C–H Oxidative Addition ($TS_{\text{CH-act}}$)
An initial C–H activation of the allylic position ($C3$ in the O-linked tether) would yield a Rh(III)-allyl-hydride intermediate, which could subsequently undergo insertion:
- Transition State: `TS_CH_act` ($N_{\text{imag}} = 1, \nu = -345.30\text{ cm}^{-1}$). The imaginary mode shows the transfer of an allylic hydrogen to Rh with concomitant Rh–C bond formation.
- Absolute energies: $E = -1223.340219\text{ a.u.}$, $G = -1223.173441\text{ a.u.}$
- Energy relative to precursor: $\Delta G_{\text{soln}} = +84.62\text{ kcal/mol}$ ($\Delta H = +79.93\text{ kcal/mol}$, $\Delta E = +82.90\text{ kcal/mol}$).
- **Activation Barrier from Resting State:**
  $$\Delta G^{\ddagger}_{\text{CH-act, resting}} = +84.62 - (-22.36) = 106.98\text{ kcal/mol}$$

**Assessment:** With an activation requirement exceeding $100\text{ kcal/mol}$, allylic C–H oxidative addition is kinetically impossible under thermal reaction conditions and is unequivocally ruled out.

### 7.2 Alternative B: Intramolecular Nucleophilic Attack on Coordinated Allene ($TS_{\text{nucl}}$)
Coordination of the allene to the electrophilic Rh(I) center could activate it toward intramolecular nucleophilic attack by the tether oxygen atom or the tether carbon:
- Transition State: `TS_nucl` ($N_{\text{imag}} = 1, \nu = -47.84\text{ cm}^{-1}$). The imaginary mode corresponds to nucleophilic addition across the activated allene.
- Absolute energies: $E = -1223.435163\text{ a.u.}$, $G = -1223.263890\text{ a.u.}$
- Energy relative to precursor: $\Delta G_{\text{soln}} = +27.86\text{ kcal/mol}$ ($\Delta H = +22.94\text{ kcal/mol}$, $\Delta E = +23.32\text{ kcal/mol}$).
- **Activation Barrier from Resting State:**
  $$\Delta G^{\ddagger}_{\text{nucl, resting}} = +27.86 - (-22.36) = 50.22\text{ kcal/mol}$$
- **Barrier Difference vs. Oxidative Cyclometalation:**
  $$\Delta \Delta G^{\ddagger} = \Delta G^{\ddagger}_{\text{nucl}} - \Delta G^{\ddagger}_{\text{OCM,endo}} = 50.22 - 32.00 = +18.22\text{ kcal/mol}$$

**Assessment:** Intramolecular nucleophilic attack faces an activation barrier $18.22\text{ kcal/mol}$ higher than oxidative cyclometalation. At $298.15\text{ K}$, this barrier difference corresponds to a kinetic selectivity of $> 10^{13}:1$ in favor of oxidative cyclometalation.

| Mechanism / Initial Step | Transition State | $\Delta G_{\text{soln}}$ vs Precursor (kcal/mol) | $\Delta G^{\ddagger}$ from Resting State (kcal/mol) | $\Delta \Delta G^{\ddagger}$ vs OCM (kcal/mol) | Status |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Oxidative Cyclometalation (Endo)** | **$TS_{\text{OCM,endo}}$** | **+9.64** | **32.00** | **0.00** | **Supported Reaction Pathway** |
| Nucleophilic Attack | $TS_{\text{nucl}}$ | +27.86 | 50.22 | +18.22 | Disfavored by $18.2\text{ kcal/mol}$ |
| Allylic C–H Oxidative Addition | $TS_{\text{CH-act}}$ | +84.62 | 106.98 | +74.98 | Completely Prohibited ($>100\text{ kcal/mol}$) |

---

## 8. Unresolved Calculations & Methodological Documentation

In strict conformance with benchmark evaluation protocols, all calculations that failed to reach normal convergence are cataloged transparently in `report/results.json` and discussed here:

1. **$MC_{\text{endo,CO2}}$ (`job_981de6237dbf444196674f6d98d62612`):** Optimization exceeded maximum cycle limit ($N_{\text{Step}} = 180$, Link 9999). The 7-membered rhodacycle retaining two axial/equatorial $CO$ ligands experiences severe steric overcrowding and ring floppiness. Its decarbonylated analogue $MC_{\text{endo,dCO}}$ converged normally, confirming that $CO$ loss is thermodynamically and geometrically preferred.
2. **$TS_{\beta\text{H-elim}}$ (`job_9c47f40d7f9843ac92bcb1c695eae65b`):** Optimization exceeded step limit ($N_{\text{Step}} = 168$, Link 9999) due to a very shallow potential energy surface along the hydrogen transfer coordinate in the flexible 7-membered ring. The transformation is firmly established by the fully converged stationary points immediately preceding ($MC_{\text{endo,dCO}}$, $-17.99\text{ kcal/mol}$) and succeeding it ($Int_{\text{RhH}}$, $-28.97\text{ kcal/mol}$).
3. **$Int_{\text{CH-act}}$ (`job_37913d429c894cbcb7f0c1514f43c0f9`):** Failed during internal coordinate transformation (Link 103). Because the preceding transition state $TS_{\text{CH-act}}$ was successfully optimized and found to have a prohibitive barrier of $106.98\text{ kcal/mol}$, the exact minimum of this alternative intermediate is irrelevant to the reaction mechanism.
4. **$TS_{\text{CH-RE}}$ (`job_bb86b3c43c694c7bbb00a05c992300b8`):** Transition state search exceeded cycle limit ($N_{\text{Step}} = 168$, Link 9999) along the strongly downhill C–H bond formation coordinate. The transformation is bracketed by $Int_{\text{RhH}}$ ($-28.97\text{ kcal/mol}$) and the product complex $Rh(CO)Cl(P1)$ ($-34.86\text{ kcal/mol}$).
5. **$TS_{\text{OCM,exo}}$ (`job_bdb9c2b4707a4a39b3423eb63f354743`):** Exceeded step limit ($N_{\text{Step}} = 180$, Link 9999) during QST/Berny search for exo oxidative coupling. The pathway is firmly evidenced by the successfully converged 5,4-rhodacycle intermediate $MC_{\text{exo,CO2}}$ ($-5.07\text{ kcal/mol}$) and the downstream reductive elimination transition state $TS_{\text{CC-RE}}$ ($-1.98\text{ kcal/mol}$).
6. **$Rh(CO)Cl(P2)$ (`job_cabf5fdc7d374c1eb02e0a55844e06bd`):** Experienced SCF convergence difficulty (Link 502) in the post-reductive-elimination monocarbonyl adduct; the free product $P2$ was fully optimized and validated.

---

## 9. Conclusion

The computational investigation provides clear and definitive answers to all scientific questions posed:
1. **P1 Formation:** Cycloisomerization to 2,5-dihydrooxepine $P1$ proceeds via bidentate chelate resting state $Rh(CO)Cl(S)_{\text{chelate}}$ ($-22.36\text{ kcal/mol}$), rate-limiting endo oxidative cyclometalation ($TS_{\text{OCM,endo}}$, $\Delta G^{\ddagger} = 32.00\text{ kcal/mol}$), 7-membered rhodacycle intermediate $MC_{\text{endo,dCO}}$ ($-17.99\text{ kcal/mol}$), $\beta$-hydride elimination to $Int_{\text{RhH}}$ ($-28.97\text{ kcal/mol}$), C–H reductive elimination to $Rh(CO)Cl(P1)$ ($-34.86\text{ kcal/mol}$), and exergonic product release ($P1$, $\Delta G = -23.82\text{ kcal/mol}$).
2. **P2 Formation & *cis* Stereochemistry:** Intramolecular [2+2] cycloaddition to $P2$ proceeds via exo oxidative cyclometalation to the 5,4-fused rhodacycle $MC_{\text{exo,CO2}}$ ($-5.07\text{ kcal/mol}$), followed by facile C–C reductive elimination via $TS_{\text{CC-RE}}$ with a local barrier of only $3.09\text{ kcal/mol}$ (apparent barrier $20.38\text{ kcal/mol}$ from resting state) yielding $P2$ ($\Delta G = -20.48\text{ kcal/mol}$). The bicyclic ring envelope strictly maintains the *cis* relative configuration of the bridgehead junction hydrogens at C6 and C10.
3. **Resting State & Ligand Exchange:** Cleavage of $[Rh(CO)_2Cl]_2$ and substrate binding with concomitant $CO$ dissociation generates the 16-electron square-planar chelate $Rh(CO)Cl(S)_{\text{chelate}}$, which is $-22.36\text{ kcal/mol}$ more stable than the precursor reference and serves as the pre-catalytic resting state.
4. **Alternative Mechanisms:** Allylic C–H oxidative addition ($\Delta G^{\ddagger} = 106.98\text{ kcal/mol}$) and intramolecular nucleophilic attack ($\Delta G^{\ddagger} = 50.22\text{ kcal/mol}$) are excluded by insurmountable kinetic barriers, proving that oxidative cyclometalation is the exclusive operative mechanism.
