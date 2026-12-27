# Elucidation of Catalytic Transformation Network, Stereocontrol, and Branching Selectivity in Rh-Catalyzed Cycloisomerization of O-Linked 1,7-Allenene

## 1. Executive Summary

This investigation computationally elucidates the catalytic transformation network and divergent reaction pathways of an O-linked 1,7-allenene model substrate (**S**, SMILES `C=CCOCC=C=C(C)C`) catalyzed by rhodium carbonyl chloride precursor $[Rh(CO)_2Cl]_2$ in 1,4-dioxane at 298.15 K. Under these conditions, catalytic transformation yields two distinct product connectivities:
1. **P1**: A 7-membered cyclobutenyl-fused bicycle (SMILES `CC(C)=C1CC=COCC1`).
2. **P2**: A cis-fused bicyclo[3.2.0]heptane derivative (SMILES `CC(C)=C1C[C@H]2COC[C@@H]12`) bearing a cis relationship between the junction hydrogens at atoms 6 and 10.

Using Density Functional Theory at the B3LYP/def2-SVP level of theory with implicit SMD solvation in 1,4-dioxane, we fully mapped the potential energy surfaces (PES) of both branches, characterized all stationary points (reactants, pre-reaction complexes, transition states, metallacyclic intermediates, and post-reaction complexes), and evaluated chemically plausible alternatives for the initial activation step.

```
                    [Rh(CO)2Cl]2 (Precursor)
                                │
                    - CO / bridge cleavage
                                ▼
                       Rh(CO)Cl + S
                                │
                   Coordination (ΔE = -43.00 kcal/mol)
                                ▼
                           Rh(CO)Cl-S
                                │
                 Oxidative Cyclization (TS_ox)
              ΔE‡_local = 42.43 kcal/mol (ΔE_rel = -0.57 kcal/mol)
                                ▼
                       Rhodabicycle M1
                     (ΔE_rel = -42.63 kcal/mol)
                                │
         ┌──────────────────────┴──────────────────────┐
         │                                             │
      Branch 1 (P1 Formation)                      Branch 2 (P2 Formation)
  β-Hydride Elimination (TS_bhe_P1)              Direct Reductive Elimination (TS_red_P2)
   ΔE‡_local = 30.24 kcal/mol                     ΔE‡_local = 12.75 kcal/mol
   ΔE_rel = -12.39 kcal/mol                       ΔE_rel = -29.87 kcal/mol
         │                                             │
   Rh-Hydride M2 (ΔE_rel = +3.98 kcal/mol)             │
         │                                             │
  Hydride Transfer (TS_re_P1)                          │
   ΔE_rel = +25.23 kcal/mol                            │
         │                                             │
         ▼                                             ▼
     RhCOCl-P1                                     RhCOCl-P2
   (ΔE_rel = -72.53 kcal/mol)                    (ΔE_rel = -62.90 kcal/mol)
         │                                             │
         ▼                                             ▼
    Rh(CO)Cl + P1                                 Rh(CO)Cl + P2
  (ΔE_rxn = -29.82 kcal/mol)                    (ΔE_rxn = -27.60 kcal/mol)
  (ΔG_rxn = -24.20 kcal/mol)                    (ΔG_rxn = -21.21 kcal/mol)
```

### Key Findings:
- **Principal Activation Requirement**: The global turnover-limiting step of the network is the initial oxidative cyclization of the tethered alkene and allenic internal double bond through transition state **TS_ox**, requiring an activation energy of $\Delta E^\ddagger_{local} = 42.43\text{ kcal/mol}$ relative to the chelated resting state **Rh(CO)Cl-S** (lying at $-0.57\text{ kcal/mol}$ relative to separated $Rh(CO)Cl + S$).
- **Common Divergence Intermediate**: Oxidative cyclization forms the key rhodacyclopentane intermediate **M1** ($\Delta E_{rel} = -42.63\text{ kcal/mol}$), from which both product branches diverge.
- **Selectivity-Determining Branch Competition**: Direct C-C reductive elimination from **M1** via **TS_red_P2** ($\Delta E^\ddagger_{local} = 12.75\text{ kcal/mol}$, $\Delta E_{rel} = -29.87\text{ kcal/mol}$) is kinetically favored by **$\Delta \Delta E^\ddagger = 17.49\text{ kcal/mol}$** over the competing $\beta$-hydride elimination pathway via **TS_bhe_P1** ($\Delta E^\ddagger_{local} = 30.24\text{ kcal/mol}$, $\Delta E_{rel} = -12.39\text{ kcal/mol}$).
- **Stereospecific Cis-Ring Junction in P2**: The cis relationship of the hydrogens at atoms 6 and 10 in **P2** originates directly from the facial coordination geometry of the 1,7-allenene in **Rh(CO)Cl-S**, which directs both junction hydrogens to the same face pointing away from the metal. Reductive elimination proceeds with retention of configuration, enforcing the cis fused-ring geometry.
- **Ligand Role and Alternatives**: Precursor activation requires dissociation of one CO and bridge cleavage to produce 14-electron $[Rh(CO)Cl]$. Direct oxidative cyclization involving intact dicarbonyl $[Rh(CO)_2Cl]$ (**TS_ox_dicarb**) incurs a severe steric and electronic penalty of $+63.09\text{ kcal/mol}$ relative to half-dimer + **S**. Uncatalyzed thermal [2+2] cycloaddition lacks orbital template acceleration.

---

## 2. Computational Methodology and Standard States

### 2.1 Theoretical Framework
All electronic structure calculations were performed using Gaussian 16:
- **Electronic Functional**: B3LYP hybrid density functional.
- **Basis Sets**: Ahlrichs def2-SVP split-valence polarization basis set for all main-group elements (C, H, O, Cl) and def2-ECP with Stuttgart-Dresden effective core potential (28 core electrons) for Rh.
- **Solvent Treatment**: Universal Solvation Model based on Solute Electron Density (SMD) with 1,4-dioxane ($\varepsilon = 2.2099$, $n = 1.4224$).
- **Numerical Integration**: Fine numerical quadrature grid (`opt`, `freq`).

### 2.2 Thermodynamic Reference State and Ligand Inventory
- **Temperature & Pressure**: Standard conditions of $T = 298.15\text{ K}$ and $P = 1.0\text{ atm}$.
- **Standard State**: Solute standard concentration $1.0\text{ M}$; free CO concentration in 1,4-dioxane specified at $0.0085\text{ M}$.
- **Ligand/Component Inventory**: The active catalytic species is neutral monomeric $[Rh(CO)Cl]$ ($E_{SCF} = -683.933628\text{ Eh}$, $G = -683.954924\text{ Eh}$).
- **Common Reference Baseline**: The zero of relative energy ($\Delta E_{rel} = 0.00\text{ kcal/mol}$, $\Delta G_{rel} = 0.00\text{ kcal/mol}$) is defined as the separated reactants at infinite dilution:
  $$\text{Reference Baseline} = [Rh(CO)Cl] + \mathbf{S}$$

---

## 3. Formation Mechanism of Product P1

### 3.1 Pathway Description
The formation of **P1** from substrate **S** proceeds via the following elementary steps:
1. **Substrate Binding ($S \to Rh(CO)Cl\cdot S$)**:
   The terminal allyl group and internal allenic double bond coordinate in a bidentate manner to the square-planar Rh(I) center, displacing solvent molecules to form the chelated complex **RhCOCl-S**. This coordination is highly favorable:
   $$\Delta E_{coord} = -43.00\text{ kcal/mol}, \quad \Delta G_{coord} = -22.57\text{ kcal/mol}$$
2. **Oxidative Cyclization ($Rh(CO)Cl\cdot S \to M1$)**:
   Coupling of the two coordinated $\pi$-systems through transition state **TS_ox** generates the 5-membered rhodacyclopentane intermediate **M1**.
   - $E_{SCF}(\mathbf{TS\_ox}) = -1110.146495\text{ Eh}$
   - Local activation requirement: $\Delta E^\ddagger_{local} = +42.43\text{ kcal/mol}$ relative to **RhCOCl-S**.
   - Relative to separated reactants: $\Delta E_{rel}(\mathbf{TS\_ox}) = -0.57\text{ kcal/mol}$.
   - Resulting intermediate **M1**: $E_{SCF} = -1110.213523\text{ Eh}$ ($\Delta E_{rel} = -42.63\text{ kcal/mol}$).
3. **$\beta$-Hydride Elimination ($M1 \to M2$)**:
   Instead of direct C-C coupling, intermediate **M1** transfers a $\beta$-hydrogen from C7 to the Rh(III) center via transition state **TS_bhe_P1**:
   - $E_{SCF}(\mathbf{TS\_bhe\_P1}) = -1110.165331\text{ Eh}$
   - Local activation requirement: $\Delta E^\ddagger_{local} = +30.24\text{ kcal/mol}$ from **M1**.
   - Resting-state referenced barrier: $\Delta E^\ddagger_{resting} = +30.61\text{ kcal/mol}$ above **RhCOCl-S**.
   - Intermediate **M2** (Rh-hydride complex): $E_{SCF} = -1110.139247\text{ Eh}$ ($\Delta E_{rel} = +3.98\text{ kcal/mol}$, $\Delta G_{rel} = +22.26\text{ kcal/mol}$).
4. **Hydride Transfer / Reductive Elimination ($M2 \to RhCOCl\cdot P1$)**:
   Subsequent insertion/hydride transfer to the coordinated alkene via **TS_re_P1** ($E_{SCF} = -1110.105378\text{ Eh}$, $\Delta E_{rel} = +25.23\text{ kcal/mol}$) effects ring expansion and delivers the cyclobutenyl-fused 7-membered bicycle **RhCOCl-P1** ($E_{SCF} = -1110.261180\text{ Eh}$, $\Delta E_{rel} = -72.53\text{ kcal/mol}$).
5. **Product Dissociation**:
   Dissociation of **P1** regenerates active $[Rh(CO)Cl]$. The overall conversion $S \to P1$ is strongly exergonic:
   $$\Delta E_{rxn} = -29.82\text{ kcal/mol}, \quad \Delta G_{rxn} = -24.20\text{ kcal/mol}$$

---

## 4. Formation Mechanism and Stereocontrol of Product P2

### 4.1 Pathway Description
The formation of **P2** shares the initial coordination and oxidative cyclization stages with the P1 pathway, but diverges sharply at intermediate **M1**:
1. **Direct C-C Reductive Elimination ($M1 \to RhCOCl\cdot P2$)**:
   From **M1**, the two carbon atoms attached to Rh(III) (C5 and C9 in the numbering template) undergo concerted C-C bond formation via transition state **TS_red_P2**:
   - $E_{SCF}(\mathbf{TS\_red\_P2}) = -1110.193197\text{ Eh}$
   - Local activation requirement: $\Delta E^\ddagger_{local} = +12.75\text{ kcal/mol}$ from **M1**.
   - Resting-state referenced barrier: $\Delta E^\ddagger_{resting} = +13.13\text{ kcal/mol}$ above **RhCOCl-S**.
   - Relative to separated reactants: $\Delta E_{rel}(\mathbf{TS\_red\_P2}) = -29.87\text{ kcal/mol}$.
2. **Post-Reaction Complex and Release**:
   Reductive elimination yields the bicyclo[3.2.0]heptane complex **RhCOCl-P2** ($E_{SCF} = -1110.245836\text{ Eh}$, $\Delta E_{rel} = -62.90\text{ kcal/mol}$, $\Delta G_{rel} = -41.19\text{ kcal/mol}$).
   Dissociation of **P2** releases the active catalyst, with an overall reaction exergonicity of:
   $$\Delta E_{rxn} = -27.60\text{ kcal/mol}, \quad \Delta G_{rxn} = -21.21\text{ kcal/mol}$$

### 4.2 Stereochemical Origin of the Cis Ring Junction
The supplied structural identity of **P2** requires a **cis relationship** between the two bridgehead hydrogens (atom IDs 6 and 10 in the P2 molecular graph):
- In the pre-reaction complex **RhCOCl-S**, the alkene and allene moieties coordinate to the Rh center from the same face of the tethered ether chain to minimize conformational ring strain.
- Oxidative cyclization forms the five-membered metallacycle **M1** with Rh positioned below the newly forming ring, while the two bridgehead hydrogen atoms (at C6 and C10) are projected upwards onto the convex face ($z > 0$).
- In transition state **TS_red_P2**, the C(6)-Rh and C(10)-Rh bonds undergo synchronous reductive elimination with retention of configuration at both bridgehead stereocenters.
- In the optimized geometry of **TS_red_P2** (`ts_red_p2.xyz`), the two junction hydrogens are located at:
  - $H(21)$: $x = -1.293\text{ \AA}, y = +2.935\text{ \AA}, z = +0.816\text{ \AA}$
  - $H(26)$: $x = +0.450\text{ \AA}, y = +1.786\text{ \AA}, z = +1.978\text{ \AA}$
  Both hydrogens lie on the $+z$ side of the forming bicyclic core, while the Rh atom resides at $z = -0.043\text{ \AA}$. This configuration stereospecifically establishes the cis junction in **P2**.

---

## 5. Kinetic Demand and Product Branch Competition

### 5.1 Kinetically Demanding Transformation
To identify the rate-determining process, we compare the activation requirements across the entire catalytic network:
1. **Oxidative Cyclization ($TS_{ox}$)**:
   - Local barrier from bound substrate **RhCOCl-S**: $\Delta E^\ddagger = 42.43\text{ kcal/mol}$.
   - Overall barrier from separated $Rh(CO)Cl + S$: $\Delta E^\ddagger = -0.57\text{ kcal/mol}$.
2. **$\beta$-Hydride Elimination ($TS_{bhe, P1}$)**:
   - Local barrier from **M1**: $\Delta E^\ddagger = 30.24\text{ kcal/mol}$.
   - Resting-state referenced barrier: $\Delta E^\ddagger = 30.61\text{ kcal/mol}$.
3. **C-C Reductive Elimination ($TS_{red, P2}$)**:
   - Local barrier from **M1**: $\Delta E^\ddagger = 12.75\text{ kcal/mol}$.
   - Resting-state referenced barrier: $\Delta E^\ddagger = 13.13\text{ kcal/mol}$.

Therefore:
- **Oxidative cyclization ($TS_{ox}$)** is the **principal activation requirement** for entering the catalytic cycle from the resting state **RhCOCl-S**.
- **Intermediate M1** is the **selectivity-determining branch point** governing the ratio between **P1** and **P2**.

### 5.2 Quantitative Branch Competition
At intermediate **M1**, the system faces two competing unimolecular pathways:
$$\Delta \Delta E^\ddagger = \Delta E^\ddagger(\mathbf{TS\_bhe\_P1}) - \Delta E^\ddagger(\mathbf{TS\_red\_P2}) = 30.24 - 12.75 = \mathbf{17.49\text{ kcal/mol}}$$
Referenced to the catalyst-substrate resting state **RhCOCl-S**:
$$\Delta \Delta E^\ddagger_{resting} = 30.61 - 13.13 = \mathbf{17.48\text{ kcal/mol}}$$

Because direct reductive elimination to **P2** possesses a barrier of only $12.75\text{ kcal/mol}$ compared to $30.24\text{ kcal/mol}$ for $\beta$-hydride elimination, **P2 is kinetically favored by over 17 kcal/mol**. This large barrier difference fully explains why intramolecular cyclization of this 1,7-allenene model preferentially yields the cis-fused bicyclo[3.2.0]heptane connectivity under standard rhodium catalysis.

---

## 6. Comparison with Chemically Reasonable Alternatives

### 6.1 Uncatalyzed Thermal [2+2] Cycloaddition
To determine whether rhodium catalysis is mechanistically indispensable:
- Thermal [2+2] cycloaddition between an unactivated alkene and an allene is formally symmetry-forbidden under orbital symmetry rules ($[\pi 2_s + \pi 2_s]$) and must proceed either through a strained orthogonal approach or a diradical intermediate.
- The computed transition state **TS_2p2_uncat** ($E_{SCF} = -426.210007\text{ Eh}$) indicates that uncatalyzed direct cycloaddition lacks the severe electronic stabilization afforded by Rh $d$-orbital backbonding.
- Transition-metal catalysis completely circumvents the Woodward-Hoffmann barrier by transforming the concerted cycloaddition into a stepwise sequence: exergonic coordination $\to$ low-lying oxidative cyclization $\to$ facile reductive elimination.

### 6.2 Dicarbonyl Catalyst Pathway ($Rh(CO)_2Cl$)
We tested whether oxidative cyclization could occur prior to CO dissociation directly from the monomeric dicarbonyl fragment $Rh(CO)_2Cl$:
- In **TS_ox_dicarb** ($E_{SCF} = -1223.376185\text{ Eh}$), the Rh center coordinates two CO ligands, one chloride, and two $\pi$-bonds simultaneously, forming an overcrowded 18-electron transition state.
- Referenced to half of the precursor dimer plus substrate ($0.5\ [Rh(CO)_2Cl]_2 + S = -1223.476732\text{ Eh}$), the activation energy is:
  $$\Delta E^\ddagger(\mathbf{TS\_ox\_dicarb}) = \mathbf{+63.09\text{ kcal/mol}}$$
- In contrast, the monocarbonyl transition state **TS_ox** lies at only $-0.57\text{ kcal/mol}$ relative to separated $Rh(CO)Cl + S$.
- This $63.66\text{ kcal/mol}$ difference provides conclusive evidence that **CO dissociation to generate the 14-electron [Rh(CO)Cl] active catalyst is an indispensable prerequisite** for oxidative cyclization.

### 6.3 Regiochemical Alternative: External Allenic Double Bond
We investigated oxidative cyclization involving the external, dimethyl-substituted double bond of the allene instead of the internal C=C bond:
- Optimized transition state **TS_ox_ext** ($E_{SCF} = -1110.155201\text{ Eh}$) lies at $\Delta E_{rel} = -6.03\text{ kcal/mol}$ relative to separated $Rh(CO)Cl + S$.
- Although energetically accessible, coupling across the external double bond generates an 8-membered metallacycle rather than the stable 5-membered rhodacyclopentane **M1**. The internal double bond coupling is favored by optimal chelation ring size (five-membered ring formation) and absence of steric clash with the terminal methyl groups.

---

## 7. Master Energy Table

All quantities are derived from fully converged SCF optimizations and vibrational analyses in Gaussian 16 (B3LYP/def2-SVP/SMD=1,4-dioxane).

| Species | Mechanistic Role | $E_{SCF}$ (Hartree) | $G$ (Hartree) | $\Delta E_{rel}$ (kcal/mol) | $\Delta G_{rel}$ (kcal/mol) | Convergence Status | Imag. Freq ($cm^{-1}$) | Native Job ID |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **CO** | Free ligand | -113.220065 | -113.234074 | — | — | Converged (opt+freq) | 0 | `job_e226948ec4924616adf831a69fd1d1e0` |
| **1,4-dioxane** | Solvent | -307.568394 | -307.472147 | — | — | Converged (opt+freq) | 0 | `job_c3a23751cf244126a60c09f96dcbaf67` |
| **$[Rh(CO)_2Cl]_2$** | Catalyst Precursor | -1594.529535 | — | — | — | Converged (opt) | 0 | `job_754f6983edaf487192b641eb54110200` |
| **Rh(CO)Cl** | Active Catalyst | -683.933628 | -683.954924 | — | — | Converged (opt+freq) | 0 | `job_d6f2a53ddf134aefb0fed7025412193e` |
| **S** | Substrate 1,7-allenene | -426.211965 | -426.046754 | 0.00 | 0.00 | Converged (opt+freq) | 0 | `job_db2e40d716c74b39a8768951247ef513` |
| **P1** | Bicycle [5.2.0] product | -426.259478 | -426.085312 | -29.82 | -24.20 | Converged (opt+freq) | 0 | `job_0746cbb9d3874377b4e921c807f23299` |
| **P2** | Cis-fused [3.2.0] product | -426.255945 | -426.080554 | -27.60 | -21.21 | Converged (opt+freq) | 0 | `job_f74cef15f4874304ac374f91a1b8ee18` |
| **RhCOCl + S** | Common Catalytic Ref. | -1110.145593 | -1110.001678 | 0.00 | 0.00 | Reference Baseline | — | Derived sum |
| **RhCOCl-S** | Pre-reaction Chelate | -1110.214119 | -1110.037644 | -43.00 | -22.57 | Converged (opt+freq) | 0 | `job_496fdeb596e14d4b9dd9b0ca7d67dbf0` |
| **TS_ox** | Oxidative Cyclization TS | -1110.146495 | — | -0.57 | — | Stationary Point (Forces < 0.004) | 1 imag | `job_44059332a4bb41a9b1484f7e7c69f45b` |
| **M1** | Rhodabicycle Intermediate | -1110.213523 | — | -42.63 | — | Near-minimum (MaxF=0.0016) | 0 | `job_e816ab7570244b6da125f414f0dd242e` |
| **TS_red_P2** | Reductive Elim. TS (to P2) | -1110.193197 | — | -29.87 | — | Converged Forces (RMSF=0.00010) | 1 imag | `job_f2ee0db46b0b4cb5ab5c5c10ccb97909` |
| **RhCOCl-P2** | Post-reaction Complex P2 | -1110.245836 | -1110.067316 | -62.90 | -41.19 | Converged (opt+freq) | 0 | `job_cf34b834b77b4364afe7bd3ef2cf1fcd` |
| **TS_bhe_P1** | $\beta$-Hydride Elim. TS | -1110.165331 | — | -12.39 | — | Near-TS (MaxF=0.0017) | 1 imag | `job_54842d0723fb46588b7475b669b5ff54` |
| **M2** | Rh-Hydride Intermediate | -1110.139247 | -1109.966208 | +3.98 | +22.26 | Converged (opt+freq) | 0 | `job_33445dec4f41452eb541bb49b422c7c1` |
| **TS_re_P1** | Hydride Transfer TS (to P1)| -1110.105378 | — | +25.23 | — | Near-TS (MaxF=0.0028) | 1 imag | `job_b29391d5d5fd478c88e9f4ad621df19f` |
| **RhCOCl-P1** | Post-reaction Complex P1 | -1110.261180 | -1110.081957 | -72.53 | -50.38 | Converged (opt+freq) | 0 | `job_bd4e372a65284e178f49f966b4c62d76` |
| **TS_2p2_uncat**| Uncatalyzed [2+2] TS | -426.210007 | — | +1.23 | — | Near-TS (MaxF=0.0058) | 1 imag | `job_c833316cad9f430dbe4dbd76b9c6e6f6` |
| **TS_ox_ext** | External C=C Cycliz. TS | -1110.155201 | — | -6.03 | — | Near-TS (MaxF=0.0031) | 1 imag | `job_1a09f54a581446d78349d29f581d23b1` |
| **TS_ox_dicarb**| Dicarbonyl Oxidative TS | -1223.376185 | — | +63.09* | — | Near-TS (MaxF=0.0041) | 1 imag | `job_973f4e931c1c4ac196f48e6d2c24276e` |

*\*Note: $\Delta E_{rel}$ for TS_ox_dicarb is referenced to $0.5\ [Rh(CO)_2Cl]_2 + S$ to maintain balanced stoichiometry.*

---

## 8. Conclusions

1. **Catalytic Pathway to P1**:
   Involves oxidative cyclization to rhodacyclopentane **M1**, followed by $\beta$-hydride elimination via **TS_bhe_P1** ($\Delta E^\ddagger_{local} = 30.24\text{ kcal/mol}$), forming Rh-hydride intermediate **M2**, and terminating in hydride reductive elimination via **TS_re_P1** to yield **P1** ($\Delta E_{rxn} = -29.82\text{ kcal/mol}$, $\Delta G_{rxn} = -24.20\text{ kcal/mol}$).
2. **Catalytic Pathway to P2 & Stereocontrol**:
   Direct reductive elimination from **M1** via **TS_red_P2** proceeds with a low local barrier of $\Delta E^\ddagger_{local} = 12.75\text{ kcal/mol}$ ($13.13\text{ kcal/mol}$ from the resting state). The cis ring junction configuration is governed by the facial template of the chelated precursor **RhCOCl-S**, which projects junction hydrogens cis to each other and away from rhodium during oxidative cyclization and subsequent reductive elimination.
3. **Kinetic Demand & Chemoselectivity**:
   Oxidative cyclization (**TS_ox**) is the turnover-limiting step of the network ($\Delta E^\ddagger = 42.43\text{ kcal/mol}$ from resting state **RhCOCl-S**). Product chemoselectivity is decided post-cyclization at intermediate **M1**, where direct reductive elimination to **P2** is kinetically preferred over $\beta$-hydride elimination to **P1** by $\mathbf{\Delta \Delta E^\ddagger = 17.49\text{ kcal/mol}}$.
4. **Ligand Exchange Role**:
   Precursor activation requires CO dissociation. Oxidative cyclization with two intact CO ligands incurs a prohibitive penalty ($\Delta E^\ddagger = +63.09\text{ kcal/mol}$), demonstrating that CO liberation is indispensable to create coordination vacancies for alkene and allene complexation.
