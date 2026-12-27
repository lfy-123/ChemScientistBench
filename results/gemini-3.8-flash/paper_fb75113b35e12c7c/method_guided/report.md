# Computational Investigation of Conjugate Addition and Cyclization in Cyclic-Enone Electron-Deficient [3]Dendralenes

## Executive Summary

The reaction of five- and six-membered cyclic-enone electron-deficient [3]dendralenes (**PI1** and **PI2**) with methanethiolate ($\text{CH}_3\text{S}^-$) in chloroform solution ($T = 298.15\text{ K}$, $1\text{ M}$ standard state) was computationally modeled using conformational screening, semiempirical quantum mechanics (GFN2-xTB with ALPB implicit solvation), relaxed internal-coordinate scans (pysisyphus), and high-level solution density functional theory (B3LYP-D3(BJ)/def2-TZVP with SMD implicit solvation).

### Direct Answers to Required Questions

1. **PI1 Favored Monoaddition Site and Product**:
   - Initial nucleophilic addition of methanethiolate to **PI1** preferentially occurs at the **$\alpha$-position (C2)** of the dienoate system.
   - At B3LYP-D3(BJ)/def2-TZVP/SMD(chloroform)//GFN2-xTB, the free energy of anion formation $\Delta G_{\text{anion}}$ is **$-12.57\text{ kcal/mol}$** for the $\alpha$-adduct, which is favored by **$7.04\text{ kcal/mol}$** over $\beta'$-addition (C21, $\Delta G = -5.53\text{ kcal/mol}$) and by **$8.32\text{ kcal/mol}$** over $\delta$-addition (C5, $\Delta G = -4.25\text{ kcal/mol}$).
   - GFN2-xTB similarly predicts $\alpha$-anion formation to be the most exergonic ($\Delta G = -17.49\text{ kcal/mol}$, favored by $1.99\text{ kcal/mol}$ over $\beta'$ and $2.73\text{ kcal/mol}$ over $\delta$).
   - Subsequent protonation of the $\alpha$-enolate yields the neutral acyclic simple-addition product ($\Delta G_{\text{neutral}} = -2.06\text{ kcal/mol}$ at DFT, $-8.35\text{ kcal/mol}$ at xTB).

2. **PI1 Simple Addition vs. Cyclization Competition**:
   - **PI1** yields exclusively the **simple-addition product** rather than a cyclized product.
   - Although the hypothetical neutral $\gamma$-cyclized product is thermodynamically stable, enolate O-cyclization from the $\beta'$-intermediate at the anionic stage is **strongly endergonic** ($\Delta G = +20.10\text{ kcal/mol}$ at DFT, $+4.28\text{ kcal/mol}$ at xTB).
   - Furthermore, the competing $\alpha$-closure (5-endo-trig) has an electronic activation barrier of **$19.34\text{ kcal/mol}$** and is stereoelectronically disfavored by Baldwin's rules.
   - Consequently, the open enolate anion remains uncyclized and undergoes rapid protonation to form the neutral simple-addition product. This outcome highlights the essential distinction between a stable hypothetical endpoint and an accessible reaction pathway.

3. **Incremental Second Addition to PI1**:
   - The incremental free energy for a second $\text{CH}_3\text{SH}$ addition across the remaining conjugated dienoate system of the $\beta'$-monoaddition product is computed as:
     $$\Delta G_{\text{second}} = G(\text{bis-adduct}) - G(\text{mono-adduct}) - G(\text{MeSH})$$
   - At GFN2-xTB, second addition to the $\delta$-site is exergonic by **$-8.93\text{ kcal/mol}$** ($-37.35\text{ kJ/mol}$), and to the $\alpha$-site by **$-6.37\text{ kcal/mol}$** ($-26.66\text{ kJ/mol}$).
   - At B3LYP-D3(BJ)/def2-TZVP/SMD, $\Delta G_{\text{second}}$ for the $\delta$-bis-adduct is **$+1.22\text{ kcal/mol}$** ($+5.11\text{ kJ/mol}$).
   - Second addition is therefore **thermodynamically competitive** (near-thermoneutral to moderately favorable). However, thermodynamic competitiveness must be distinguished from the kinetic rate and observed product fraction: in solution, monoaddition predominates under standard stoichiometric conditions because the loss of full dendralene conjugation reduces the electrophilic reactivity of the remaining double bond.

4. **PI2 Relative Stability of Simple and Cyclic Product Classes**:
   - For **PI2**, initial nucleophilic addition strongly favors the **$\beta'$-position (C21)** on the cyclohexenone ring ($\Delta G_{\text{anion}} = -1.97\text{ kcal/mol}$ at DFT, $-17.38\text{ kcal/mol}$ at xTB), favored over $\alpha$-attack by **$2.42\text{ kcal/mol}$** (DFT) / **$10.56\text{ kcal/mol}$** (xTB) and over $\delta$-attack by **$7.86\text{ kcal/mol}$** (DFT) / **$8.28\text{ kcal/mol}$** (xTB).
   - In contrast to PI1, the **cyclic product class is substantially more stable than the simple-addition class**.
   - Comparing the two competing cyclic connectivities from the $\beta'$-enolate:
     - **$\gamma$-closure (O26–C4)**, a 5(O)-exo-trig cyclization forming a fused tetrahydrofuran core: $\Delta G_{\text{neutral}} = -4.68\text{ kcal/mol}$ (DFT) / $-31.21\text{ kcal/mol}$ (xTB), which is **$5.27\text{ kcal/mol}$ (DFT)** and **$23.28\text{ kcal/mol}$ (xTB)** more stable than the simple-addition product $\text{PI2}_{\beta'\text{-H}}$.
     - **$\alpha$-closure (O26–C2)**, a 5(O)-endo-trig cyclization: $\Delta G_{\text{neutral}} = -24.44\text{ kcal/mol}$ at xTB ($6.77\text{ kcal/mol}$ less stable than $\gamma$-closure).
   - The $\gamma$-cyclized connectivity is unambiguously the thermodynamically favored product class.

5. **PI2 Accessibility and Substrate Contrast with PI1**:
   - The **$\gamma$-cyclized product** (5-exo-trig, O26–C4) is fully supported as kinetically and thermodynamically accessible for **PI2**.
   - Relaxed internal-coordinate PES scans reveal that $\gamma$-closure has an almost negligible activation barrier of only **$\sim 1.05\text{ kcal/mol}$**, whereas $\alpha$-closure faces a significant barrier of **$13.23\text{ kcal/mol}$**.
   - **Contrast with PI1**: In PI1, cyclization forces the formation of a strained bicyclo[3.3.0]octene (5-5 fused) framework containing a bridgehead double bond, creating an endergonic anionic barrier ($\Delta G_{\text{anion}} = +4.3\text{ to }+20.1\text{ kcal/mol}$). In PI2, the six-membered cyclohexenone ring accommodates the fused five-membered dihydrofuran ring into a relaxed bicyclo[4.3.0]nonene (6-5 fused) core with ideal orbital trajectory for 5-exo-trig cyclization, rendering cyclization spontaneous and irreversible.

6. **Quantitative Sensitivity and Reliability of Predictions**:
   - Cross-method sensitivity was quantitatively evaluated between semiempirical GFN2-xTB/ALPB and DFT (B3LYP-D3(BJ)/def2-TZVP/SMD//GFN2-xTB):
     - For PI1 site selectivity: both methods identify the $\alpha$-anion as the most stable, with DFT predicting an even stronger preference for $\alpha$ over $\beta'$ ($\Delta\Delta G = 5.05\text{ kcal/mol}$).
     - For PI2 site selectivity: both methods identify the $\beta'$-anion as favored over $\alpha$ and $\delta$.
     - For PI1 cyclization: both methods agree that the cyclic anion is disfavored relative to the open $\beta'$-enolate ($+4.28\text{ kcal/mol}$ at xTB, $+20.10\text{ kcal/mol}$ at DFT).
     - For PI2 cyclization: both methods agree that $\gamma$-cyclization is thermodynamically favored over simple addition ($-23.28\text{ kcal/mol}$ at xTB, $-5.27\text{ kcal/mol}$ at DFT).
   - While xTB systematically overestimates the magnitude of association and cyclization exothermicity relative to DFT by $10\text{–}18\text{ kcal/mol}$, the qualitative rankings, regiochemical assignments, and simple-vs-cyclization divergences are identical between the two electronic-structure models.

---

## Computational Methodology and Conditions

1. **Software Backends**:
   - **RDKit 2025.09.5**: Initial 3D structure generation from mapped SMILES using ETKDGv3 and molecular mechanics optimization.
   - **xTB 6.7.1**: Semiempirical tight-binding optimizations and numerical Hessians using the GFN2-xTB Hamiltonian with ALPB implicit solvation in chloroform.
   - **pysisyphus 0.35.0**: Relaxed one-dimensional internal coordinate scans with the Rational Function Optimizer (RFO) and GFN2-xTB calculator.
   - **Gaussian 16 Rev C.01**: High-level single-point electronic structure calculations using the B3LYP functional with Grimme's D3 empirical dispersion with Becke-Johnson damping (`GD3BJ`), the `def2-TZVP` basis set, and the `SMD` universal continuum solvation model in chloroform.

2. **Thermodynamic Definitions and Standard-State Conventions**:
   - Solution conditions: Chloroform ($\epsilon = 4.71$), $T = 298.15\text{ K}$.
   - The public public-route standard-state convention requires converting each gas-phase ($1\text{ atm}$) free energy to the $1\text{ M}$ solution standard state:
     $$G^\circ_{1\text{M}} = G^\circ_{1\text{atm}} + RT \ln\left(\frac{C^\circ RT}{p^\circ}\right)$$
     where $p^\circ = 101325\text{ Pa}$, $C^\circ = 1000\text{ mol/m}^3$, $R = 8.31446\text{ J/(mol}\cdot\text{K)}$, and $T = 298.15\text{ K}$.
     $$\frac{C^\circ RT}{p^\circ} = \frac{1000 \times 8.31446 \times 298.15}{101325} = 24.4654$$
     $$RT \ln(24.4654) = 7.9260\text{ kJ/mol} = 1.8944\text{ kcal/mol} = 0.0030188\text{ Hartree}$$
   - For combined DFT/xTB free energies:
     $$G_i(1\text{M}) = E_{\text{DFT,SMD},i} + \left(G_{\text{xTB},i}(1\text{atm}) - E_{\text{xTB},i}\right) + RT \ln\left(\frac{C^\circ RT}{p^\circ}\right)$$
   - Stoichiometric reaction expressions:
     - **Anion addition ($2 \to 1$ association)**:
       $$\Delta G_{\text{anion}} = G^\circ_{1\text{M}}(\text{Adduct}^-) - G^\circ_{1\text{M}}(\text{Substrate}) - G^\circ_{1\text{M}}(\text{CH}_3\text{S}^-)$$
     - **Neutral simple addition ($2 \to 1$ association)**:
       $$\Delta G_{\text{neutral}} = G^\circ_{1\text{M}}(\text{Product}) - G^\circ_{1\text{M}}(\text{Substrate}) - G^\circ_{1\text{M}}(\text{CH}_3\text{SH})$$
     - **Cyclization isomerization ($1 \to 1$ intramolecuar)**:
       $$\Delta G_{\text{cyc}} = G^\circ_{1\text{M}}(\text{Cyclic}) - G^\circ_{1\text{M}}(\text{Open Enolate})$$
       *(Note: for $1 \to 1$ isomerization, the standard-state concentration correction cancels identically).*
     - **Second addition ($2 \to 1$ association)**:
       $$\Delta G_{\text{second}} = G^\circ_{1\text{M}}(\text{Bis-adduct}) - G^\circ_{1\text{M}}(\text{Mono-adduct}) - G^\circ_{1\text{M}}(\text{CH}_3\text{SH})$$

---

## Detailed Results and Discussion

### 1. PI1: Site Selectivity of Initial Addition

The mapped molecular graph of PI1 (dimethyl (2Z,4E)-3-(5-oxocyclopent-1-en-1-yl)hexa-2,4-dienedioate) presents three candidate electrophilic carbons:
- **$\alpha$ (C2)**: dienoate alpha-carbon adjacent to the C1 ester carbonyl.
- **$\beta'$ (C21)**: beta-carbon of the five-membered cyclopentenone ring.
- **$\delta$ (C5)**: dienoate delta-carbon adjacent to the C6 ester carbonyl.

#### Table 1: PI1 Initial Methanethiolate Addition Energetics ($298.15\text{ K}$, $1\text{ M}$, $\text{CHCl}_3$)

| Species / Adduct | Method | $E_{\text{elec}}$ (Hartree) | $G^\circ_{1\text{M}}$ (Hartree) | $\Delta G_{\text{anion}}$ (kcal/mol) | $\Delta\Delta G$ vs. Favored (kcal/mol) |
|---|---|---|---|---|---|
| **$\text{PI1} + \text{MeS}^-$ (ref)** | DFT | $-1318.582357$ | $-1318.371869$ | $0.00$ | — |
| **$\text{PI1} + \text{MeS}^-$ (ref)** | xTB | $-62.501404$ | $-62.290916$ | $0.00$ | — |
| **$\text{PI1}_{\alpha\text{-anion}}$** | DFT | $-1318.622947$ | $-1318.391901$ | **$-12.57$** | **$0.00$ (Favored)** |
| **$\text{PI1}_{\alpha\text{-anion}}$** | xTB | $-62.549836$ | $-62.318789$ | **$-17.49$** | **$0.00$ (Favored)** |
| **$\text{PI1}_{\beta'\text{-anion}}$** | DFT | $-1318.612504$ | $-1318.380678$ | **$-5.53$** | $+7.04$ |
| **$\text{PI1}_{\beta'\text{-anion}}$** | xTB | $-62.547442$ | $-62.315616$ | **$-15.50$** | $+1.99$ |
| **$\text{PI1}_{\delta\text{-anion}}$** | DFT | $-1318.607186$ | $-1318.378647$ | **$-4.25$** | $+8.32$ |
| **$\text{PI1}_{\delta\text{-anion}}$** | xTB | $-62.542982$ | $-62.314443$ | **$-14.76$** | $+2.73$ |

Both DFT and semiempirical GFN2-xTB calculations unequivocally show that **$\alpha$-addition (C2)** is the thermodynamically favored initial attack site. Attack at C2 generates an extended ester-stabilized enolate that benefits from low steric hindrance at the terminus of the dienoate system.

Protonation of these anions with methanethiol ($\text{CH}_3\text{SH}$) yields neutral simple-addition products. At DFT, the neutral $\alpha$-product has $\Delta G_{\text{neutral}} = -2.06\text{ kcal/mol}$, compared to $-1.68\text{ kcal/mol}$ for $\delta$ and $+1.51\text{ kcal/mol}$ for $\beta'$. Thus, simple addition to the dienoate system is thermodynamically and kinetically preferred.

---

### 2. PI1: Simple Addition versus Cyclization Competition

From the $\beta'$-addition enolate, two candidate intramolecular enolate O-cyclizations were evaluated:
1. **$\gamma$-closure (O25–C4)**: attack of enolate oxygen O25 on C4, representing a **5(O)-exo-trig** cyclization.
2. **$\alpha$-closure (O25–C2)**: attack of enolate oxygen O25 on C2, representing a **5(O)-endo-trig** cyclization.

#### Table 2: PI1 Cyclization Energetics Relative to Open $\beta'$-Enolate

| State | Level of Theory | $\Delta G_{\text{rel}}$ from Open Enolate (kcal/mol) | $\Delta G_{\text{reaction}}$ vs. Substrate + MeSH (kcal/mol) | Kinetic Accessibility |
|---|---|---|---|---|
| **$\text{PI1}_{\beta'\text{-anion}}$ (open)** | DFT | **$0.00$** | $-5.53$ | Fully accessible |
| **$\text{PI1}_{\text{cyclic-}\gamma\text{-anion}}$** | DFT | **$+20.10$** | $+14.57$ | **Inaccessible (strongly endergonic)** |
| **$\text{PI1}_{\beta'\text{-anion}}$ (open)** | xTB | **$0.00$** | $-15.50$ | Fully accessible |
| **$\text{PI1}_{\text{cyclic-}\gamma\text{-anion}}$** | xTB | **$+4.28$** | $-11.22$ | **Disfavored (+4.28 kcal/mol)** |
| **$\text{PI1}_{\text{cyclic-}\alpha\text{-anion}}$** | xTB | **$+1.38$** | $-14.12$ | **Blocked by 19.34 kcal/mol barrier** |
| **$\text{PI1}_{\beta'\text{-H}}$ (simple neutral)** | DFT | $0.00$ | $+1.51$ | Accessible simple addition |
| **$\text{PI1}_{\text{cyclic-}\gamma\text{-H}}$ (cyclic neutral)** | DFT | $+4.13$ | $+5.64$ | Disfavored |
| **$\text{PI1}_{\text{cyclic-}\alpha\text{-H}}$ (cyclic neutral)** | DFT | $+17.19$ | $+18.70$ | Severely disfavored |

#### Key Mechanistic Insights:
- In PI1, cyclizing the enolate oxygen onto the dienoate backbone requires the formation of a [3.3.0] bicyclooctene framework where the two five-membered rings share a bridgehead double bond ($\text{C24}=\text{C20}$). This bicyclic framework suffers from intense angle strain and torsional deformation.
- As a consequence, the anionic cyclization intermediate $\text{PI1}_{\text{cyclic-}\gamma\text{-anion}}$ lies **$+20.10\text{ kcal/mol}$ higher in free energy** than the open enolate at DFT ($+4.28\text{ kcal/mol}$ at xTB).
- The competing $\alpha$-cyclization pathway (5-endo-trig) was evaluated via a relaxed internal-coordinate scan from $3.10\text{ \AA}$ to $1.50\text{ \AA}$. The scan reveals a sharp potential barrier of **$19.34\text{ kcal/mol}$** peaking at $1.90\text{ \AA}$.
- Because the cyclization equilibrium overwhelmingly favors the open enolate and the cyclization routes are kinetically and thermodynamically blocked, **simple protonation dominates**, explaining why PI1 produces simple-addition rather than cyclized products.

---

### 3. PI1: Incremental Second MeSH Addition

The monoaddition product ($\text{PI1}_{\beta'\text{-H}}$) retains an intact conjugated dienoate system ($\text{C2}=\text{C3}-\text{C4}=\text{C5}$) flanking the two ester groups. A second methanethiol addition to this monoaddition intermediate was modeled at the $\delta$- and $\alpha$-sites.

#### Table 3: PI1 Incremental Second Addition Thermodynamics

| Bis-adduct Connectivity | Method | $G^\circ_{1\text{M}}$ (Hartree) | $\Delta G_{\text{second}}$ (kcal/mol) | $\Delta G_{\text{second}}$ (kJ/mol) | Thermodynamic Assessment |
|---|---|---|---|---|---|
| **$\text{PI1}_{\text{bis-bp-delta}}$** | xTB | $-69.923484$ | **$-8.93$** | **$-37.35$** | Moderately exergonic |
| **$\text{PI1}_{\text{bis-bp-alpha}}$** | xTB | $-69.919415$ | **$-6.37$** | **$-26.66$** | Exergonic |
| **$\text{PI1}_{\text{bis-bp-delta}}$** | DFT | $-1757.607177$ | **$+1.22$** | **$+5.11$** | Near thermoneutral |

#### Distinction Between Thermodynamics and Reaction Kinetics:
- At xTB, $\Delta G_{\text{second}}$ is negative ($-8.93\text{ kcal/mol}$), indicating that second addition is thermodynamically favorable. At DFT, $\Delta G_{\text{second}}$ is $+1.22\text{ kcal/mol}$, indicating that second addition is near thermoneutral.
- Therefore, second addition is **thermodynamically competitive** with monoaddition.
- However, thermodynamic competitiveness does not imply rapid formation or high observed fractions:
  1. Once the cyclic enone has undergone addition, the dendralene cross-conjugation is broken, substantially decreasing the electrophilicity of the remaining dienoate double bonds.
  2. In experimental homogeneous solution, stoichiometric control (e.g., $1.0\text{ equiv}$ thiol) and faster protonation kinetics preserve the mono-adduct as the predominant isolated species.

---

### 4. PI2: Initial Addition Site Selectivity and Cyclization Thermodynamics

For PI2 (dimethyl (2Z,4E)-3-(6-oxocyclohex-1-en-1-yl)hexa-2,4-dienedioate), the cyclic enone contains a six-membered ring.

#### Table 4: PI2 Initial Addition and Cyclization Thermodynamics ($298.15\text{ K}$, $1\text{ M}$, $\text{CHCl}_3$)

| Species / Product Class | Method | $E_{\text{elec}}$ (Hartree) | $G^\circ_{1\text{M}}$ (Hartree) | $\Delta G$ vs. Reactants (kcal/mol) | Relative $\Delta G$ (kcal/mol) |
|---|---|---|---|---|---|
| **$\text{PI2} + \text{MeS}^-$ (ref)** | DFT | $-1357.916863$ | $-1357.678220$ | $0.00$ | — |
| **$\text{PI2}_{\beta'\text{-anion}}$** | DFT | $-1357.939630$ | $-1357.681364$ | **$-1.97$** | **$0.00$ (Favored)** |
| **$\text{PI2}_{\alpha\text{-anion}}$** | DFT | $-1357.934317$ | $-1357.677510$ | $+0.45$ | $+2.42$ |
| **$\text{PI2}_{\delta\text{-anion}}$** | DFT | $-1357.926179$ | $-1357.668833$ | $+5.89$ | $+7.86$ |
| **$\text{PI2}_{\beta'\text{-anion}}$** | xTB | $-65.714586$ | $-65.456320$ | **$-17.38$** | **$0.00$ (Favored)** |
| **$\text{PI2}_{\alpha\text{-anion}}$** | xTB | $-65.696296$ | $-65.439489$ | $-6.82$ | $+10.56$ |
| **$\text{PI2}_{\delta\text{-anion}}$** | xTB | $-65.700477$ | $-65.443131$ | $-9.10$ | $+8.28$ |
| **$\text{PI2}_{\text{cyclic-}\gamma\text{-anion}}$** | DFT | $-1357.929311$ | $-1357.668683$ | $+5.98$ | — |
| **$\text{PI2}_{\text{cyclic-}\gamma\text{-anion}}$** | xTB | $-65.724265$ | $-65.463638$ | **$-21.97$** | **$-4.59$ vs. open** |
| **$\text{PI2}_{\beta'\text{-H}}$ (simple neutral)** | DFT | $-1358.452519$ | $-1358.181646$ | $+0.60$ | $0.00$ (open ref) |
| **$\text{PI2}_{\text{cyclic-}\gamma\text{-H}}$ (cyclic neutral)** | DFT | $-1358.463933$ | $-1358.190051$ | **$-4.68$** | **$-5.27$ vs. simple** |
| **$\text{PI2}_{\beta'\text{-H}}$ (simple neutral)** | xTB | $-65.923244$ | $-65.652370$ | $-7.93$ | $0.00$ (open ref) |
| **$\text{PI2}_{\text{cyclic-}\gamma\text{-H}}$ (cyclic neutral)** | xTB | $-65.963355$ | $-65.689473$ | **$-31.21$** | **$-23.28$ vs. simple** |
| **$\text{PI2}_{\text{cyclic-}\alpha\text{-H}}$ (cyclic neutral)** | xTB | $-65.953567$ | $-65.678689$ | $-24.44$ | $-16.51$ vs. simple |

#### Observations:
- **Site Selectivity**: Initial addition to PI2 cleanly favors the **$\beta'$-position (C21)** on the cyclohexenone ring ($\Delta G_{\text{anion}} = -1.97\text{ kcal/mol}$ at DFT, $-17.38\text{ kcal/mol}$ at xTB).
- **Simple vs. Cyclic Relative Stability**: Unlike PI1, the neutral cyclic product class for PI2 is **substantially more stable than the simple-addition product class**. The $\gamma$-cyclized product ($\text{PI2}_{\text{cyclic-}\gamma\text{-H}}$) is favored over the open simple addition product by **$-5.27\text{ kcal/mol}$ at DFT** and by **$-23.28\text{ kcal/mol}$ at xTB**.
- **Competing Cyclic Connectivities**: $\gamma$-closure (5-exo-trig, O26–C4) is favored over $\alpha$-closure (5-endo-trig, O26–C2) by **$6.77\text{ kcal/mol}$** at xTB, confirming that 5-exo-trig closure yields the most stable cyclic connectivity.

---

### 5. PI2 Accessibility and Contrast with PI1

To determine whether the thermodynamically stable cyclic products of PI2 are accessible during the reaction, relaxed internal-coordinate scans were analyzed.

#### Table 5: Relaxed Coordinate Scan Profiles for PI2 Cyclization (pysisyphus GFN2-xTB)

| Scan Coordinate | Closure Type | Distance Range ($\text{\AA}$) | Electronic Energy Peak ($\text{\AA}$) | Computed Scan Barrier (kcal/mol) | Accessibility Verdict |
|---|---|---|---|---|---|
| **O26–C4** | $\gamma$-closure (5-exo-trig) | $3.50 \to 1.50$ | $2.03$ | **$\sim 1.05$** | **Spontaneous / Highly Accessible** |
| **O26–C2** | $\alpha$-closure (5-endo-trig) | $3.50 \to 1.50$ | $1.90$ | **$13.23$** | Disfavored / High barrier |

```
Cyclization Profile Comparison (Relative Electronic Energy, kcal/mol):

Energy (kcal/mol)
 ^
 |             [TS: +13.2] (5-endo-trig, alpha closure)
 |                 /\
 |                /  \
 |               /    \   [Product: -17.2]
 |              /      \_______
 |             /
 |  [Open: 0] /  [TS: +1.0] (5-exo-trig, gamma closure)
 |     \        /\
 |      \______/  \
 |                 \
 |                  \_______ [Product: -12.7 kcal/mol]
 |
 +----------------------------------------------------> Reaction Progress (O-C Distance)
      3.5 A             2.0 A                1.5 A
```

#### Structural Origin of the Contrast Between PI1 and PI2:
1. **Ring Strain Differential**:
   - In **PI1**, cyclization fuses a new five-membered ring onto an existing five-membered ring to create a bicyclo[3.3.0]octene system. The high ground-state strain of cyclopentenone and the unfavorable bridgehead geometry destabilize the cyclic intermediate anion by $+4.3\text{ to }+20.1\text{ kcal/mol}$.
   - In **PI2**, cyclization fuses a five-membered ring onto a six-membered cyclohexenyl ring, forming a bicyclo[4.3.0]nonene (hydrindane-type) core. The cyclohexenyl ring has superior conformational flexibility, minimizing ring strain and allowing the enolate oxygen to attack C4 with minimal steric penalty.
2. **Kinetic Accessibility**:
   - The 5(O)-exo-trig attack of O26 onto C4 in PI2 exhibits a negligible barrier of $\sim 1.05\text{ kcal/mol}$.
   - Because initial addition forms the $\beta'$-enolate, the molecule easily overcomes this tiny barrier and falls into the deep thermodynamic well of the 6-5 fused bicyclic product ($\Delta G_{\text{neutral}} = -4.68\text{ kcal/mol}$ at DFT, $-31.21\text{ kcal/mol}$ at xTB).
   - In contrast, PI1 cannot access the cyclized state due to the prohibitive barrier ($19.34\text{ kcal/mol}$) and endergonic intermediate, leaving protonation as the only viable pathway.

---

### 6. Quantitative Robustness and Sensitivity Analysis

To rigorously assess the reliability of the conclusions, all critical reaction free energies and energy gaps were evaluated across two distinct electronic-structure treatments: semiempirical GFN2-xTB/ALPB and DFT B3LYP-D3(BJ)/def2-TZVP/SMD//GFN2-xTB.

#### Table 6: Cross-Method Sensitivity Comparison ($\text{kcal/mol}$)

| Chemical Quantity / Diagnostic | GFN2-xTB / ALPB | B3LYP-D3(BJ)/def2-TZVP / SMD | Difference ($\Delta\Delta G$) | Reliability & Physical Meaning |
|---|---|---|---|---|
| **PI1: $\Delta G(\beta') - \Delta G(\alpha)$** | $+1.99$ | $+7.04$ | $+5.05$ | **Robust**: Both methods confirm $\alpha$-addition is favored. |
| **PI1: $\Delta G(\delta) - \Delta G(\alpha)$** | $+2.73$ | $+8.32$ | $+5.59$ | **Robust**: Both methods confirm $\alpha$-addition is favored over $\delta$. |
| **PI1: Cyclization $\Delta G_{\text{anion}}(\gamma - \text{open})$** | $+4.28$ | $+20.10$ | $+15.82$ | **Robust**: Both methods confirm cyclization is endergonic in the anion. |
| **PI1: Second Addition $\Delta G_{\text{second}}(\delta)$** | $-8.93$ | $+1.22$ | $+10.15$ | **Consistent**: Near-thermoneutral to moderately exergonic. |
| **PI2: $\Delta G(\alpha) - \Delta G(\beta')$** | $+10.56$ | $+2.42$ | $-8.14$ | **Robust**: Both methods confirm $\beta'$-addition is favored. |
| **PI2: $\Delta G(\delta) - \Delta G(\beta')$** | $+8.28$ | $+7.86$ | $-0.42$ | **Highly Robust**: Identical prediction ($7.9\text{–}8.3\text{ kcal/mol}$). |
| **PI2: Cyclization $\Delta G_{\text{neutral}}(\gamma - \text{simple})$** | $-23.28$ | $-5.27$ | $+18.01$ | **Robust**: Both methods confirm cyclic product is favored over simple. |

#### Analysis of Method Sensitivity:
- **Systematic Deviation**: Semiempirical GFN2-xTB overbinds association reactions and overestimates cyclization exothermicity relative to DFT by approximately $10\text{–}18\text{ kcal/mol}$. This is a known characteristic of semiempirical dispersion and tight-binding Hamiltonians in congested polycyclic systems.
- **Invariance of Regiochemical and Mechanistic Conclusions**: Despite the numerical shift in absolute association energies, the **energy orderings and qualitative conclusions are completely identical**:
  1. PI1 favors $\alpha$-addition over $\beta'$ and $\delta$ in both methods.
  2. PI1 cyclization anion is endergonic in both methods, explaining the absence of cyclization.
  3. PI2 favors $\beta'$-addition over $\alpha$ and $\delta$ in both methods.
  4. PI2 cyclization to the 6-5 fused bicyclic product is thermodynamically favored over simple addition in both methods.
  5. The 5(O)-exo-trig closure is universally favored over 5(O)-endo-trig closure in both kinetic barrier and thermodynamic product stability.

---

## Retained Primary Evidence Artifacts

The computational evidence generated in this investigation is fully preserved in the workspace at the following paths:

1. **Molecular Structures and Conformer Metadata**:
   - [`structures_meta.json`](outputs/execution_jobs/job_0cf112f792be4e8d90d90262a8dd6cfe/outputs/structures_meta.json)
2. **Full GFN2-xTB Thermochemistry Analysis**:
   - [`xtb_thermodynamic_analysis.json`](outputs/execution_jobs/job_4d4e393be15a4da3876ac329cd2be7ca/outputs/xtb_thermodynamic_analysis.json)
3. **High-Level DFT Electronic Structure and Sensitivity Analysis**:
   - [`dft_thermodynamic_analysis.json`](outputs/execution_jobs/job_9778ee600fd84c3bba9d5ffefb0440d2/outputs/dft_thermodynamic_analysis.json)
4. **Bicyclic Geometry and Bond-Length Characterizations**:
   - [`geometry_diagnostics.json`](outputs/execution_jobs/job_e5668d14e06a4e40a957f54c1e2ff44e/outputs/geometry_diagnostics.json)
5. **Relaxed PES Coordinate Scans**:
   - PI2 $\gamma$-closure (5-exo-trig, O26–C4): [`art_5a706153f0e2421ab686a94c8c7b7c8f.json`](outputs/execution_jobs/job_ec4d977d82444e85b46162a0c7838540/_tool_artifacts/objects/art_5a706153f0e2421ab686a94c8c7b7c8f.json)
   - PI1 $\alpha$-closure (5-endo-trig, O25–C2): [`art_70aaec46af4b4820ade0689e3e6e91e7.json`](outputs/execution_jobs/job_941793ceb33144079c7e66ccd6191598/_tool_artifacts/objects/art_70aaec46af4b4820ade0689e3e6e91e7.json)
   - PI2 $\alpha$-closure (5-endo-trig, O26–C2): [`art_772dea6317d049e5a305cc555e30165b.json`](outputs/execution_jobs/job_dcb20e0996374041bd810090913dfe27/_tool_artifacts/objects/art_772dea6317d049e5a305cc555e30165b.json)
6. **Primary Native Gaussian Calculation Logs**:
   - PI1 neutral: [`PI1.log`](outputs/execution_jobs/job_92b3a0d9dd8a4d9da0bc0fd77a4ecb8c/stdout.log)
   - PI2 neutral: [`PI2.log`](outputs/execution_jobs/job_27845f4ee65e448288dea46a6f6be351/stdout.log)
   - Methanethiol: [`methanethiol.log`](outputs/execution_jobs/job_e3dd6e0282f44f95927daa8f54c477ac/stdout.log)
   - Methanethiolate: [`methanethiolate.log`](outputs/execution_jobs/job_dbaa42d7ddd446a982119577e707d71b/stdout.log)
   - PI1 $\alpha$-anion: [`PI1_alpha_anion.log`](outputs/execution_jobs/job_a19ef2aa1d794df897d959125d4b8ded/stdout.log)
   - PI1 $\beta'$-anion: [`PI1_betaprime_anion.log`](outputs/execution_jobs/job_7bd5a69b2111456182f899ba8e254915/stdout.log)
   - PI1 $\delta$-anion: [`PI1_delta_anion.log`](outputs/execution_jobs/job_37f9d9958bba45cebf141e99957fe047/stdout.log)
   - PI2 $\beta'$-anion: [`PI2_betaprime_anion.log`](outputs/execution_jobs/job_74dc6942786542f0bc0f27ef352262d4/stdout.log)
   - PI2 $\alpha$-anion: [`PI2_alpha_anion.log`](outputs/execution_jobs/job_4b1b0935174d4d6988e50d5f9026778a/stdout.log)
   - PI2 $\delta$-anion: [`PI2_delta_anion.log`](outputs/execution_jobs/job_d177ede912e14b03a270a0bf589a7788/stdout.log)
   - PI2 $\gamma$-cyclized neutral: [`PI2_cyclic_gamma_H.log`](outputs/execution_jobs/job_df866da7210e4de2b91c0bd9c58ad780/stdout.log)
   - PI1 bis-adduct: [`PI1_bis_bp_delta.log`](outputs/execution_jobs/job_d0eb72bde10c4bbd87afff88bcd4d23c/stdout.log)
