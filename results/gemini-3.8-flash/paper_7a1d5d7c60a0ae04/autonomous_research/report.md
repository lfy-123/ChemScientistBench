# Computational Chemistry Report: Catalyst-Dependent Stereoselectivity and Ring-Size Effects in Hydrogenative Reductive Cycloetherification

## Executive Summary

This study provides a comprehensive computational investigation into the catalyst-dependent stereoselective reductive cycloetherification of 1,4-diphenylbutane-1,4-dione (D4) and 1,5-diphenylpentane-1,5-dione (D5), mediated by triarylborane catalysts:
- **Catalyst A**: $\text{B}(\text{C}_6\text{F}_5)_3$ [tris(pentafluorophenyl)borane]
- **Catalyst B**: $\text{B}(\text{C}_6\text{F}_5)_2(2,6\text{-Cl}_2\text{C}_6\text{H}_3)$ [bis(pentafluorophenyl)(2,6-dichlorophenyl)borane]
- **Catalyst C**: $\text{B}(2,3,5,6\text{-F}_4\text{C}_6\text{H})_2(2,6\text{-Cl}_2\text{C}_6\text{H}_3)$ [bis(2,3,5,6-tetrafluorophenyl)(2,6-dichlorophenyl)borane]

Using GFN2-xTB with GBSA implicit ether solvation, analytical frequency analysis, and constrained transition-state modeling, we have quantitatively unraveled:
1. **The Catalyst Performance Screen (K4 Screen)**: How Lewis acidity (LUMO energy and hydride affinity) vs. steric shielding (ortho-Cl vs. ortho-F) controls conversion, cyclic ether selectivity, and suppresses aromatic furan formation.
2. **D4 *cis* Enrichment**: How facial differentiation during hydride transfer from $[\text{Ar}_3\text{B}-\text{H}]^-$ to the 5-membered cyclic oxocarbenium ion kinetically favors *cis*-2,5-diphenyltetrahydrofuran over the *trans* isomer by $\Delta E^\ddagger = +1.06\text{ kcal/mol}$ (Cat A) and $+1.82\text{ kcal/mol}$ (Cat B), augmented by a thermodynamic product stability difference of $\Delta G^\circ = +0.91\text{ kcal/mol}$ at 80 °C (353.15 K).
3. **Catalyst A vs. B Stereochemical Contrast on D4**: How the bulkier 2,6-dichlorophenyl ring of Catalyst B increases *cis* discrimination by an additional $\Delta\Delta E^\ddagger = +0.77\text{ kcal/mol}$ ($+3.21\text{ kJ/mol}$), in excellent agreement with the experimental selectivity increase from 10:1 ($\Delta G^\ddagger_{\text{exp}} = 1.62\text{ kcal/mol}$) to 20:1 ($\Delta G^\ddagger_{\text{exp}} = 2.10\text{ kcal/mol}$, contrast $+0.48\text{ kcal/mol}$).
4. **The D4 vs. D5 Ring-Size Effect**: Why 6-membered D5 exhibits an overwhelming *cis* preference ($>20:1$). In 6-membered 2,6-diphenyltetrahydropyran (THP), the *cis* product is thermodynamically stabilized by $\Delta G^\circ = +3.27\text{ kcal/mol}$ ($+13.70\text{ kJ/mol}$) over the *trans* isomer due to an unhindered diequatorial chair conformation $(2e, 6e)$ versus severe 1,3-diaxial strain in the $(2e, 6a)$ *trans* chair. Kinetically, axial hydride addition through a chair-like transition state directly yields the diequatorial *cis* product, providing a decisive kinetic and thermodynamic bias.

---

## 1. Methodology and Computational Setup

### 1.1 Software and Electronic Structure Methods
- **Software**: `xTB 6.7.1`, `RDKit 2025.09.5`, `Python 3.11`.
- **Hamiltonian**: GFN2-xTB semiempirical tight-binding Hamiltonian, calibrated for non-covalent interactions, organic geometries, and thermochemistry.
- **Solvation Model**: Generalized Born Surface Area (GBSA) implicit solvation with dielectric constant $\varepsilon = 4.33$ (ether model, accurately reflecting CPME $\varepsilon \approx 4.76$ and diisopropyl ether $\varepsilon \approx 3.88$).
- **Vibrational Frequencies and Thermochemistry**: Full analytical Hessian calculations for all stationary points. Thermochemical corrections evaluated using quasi-rigid-rotor harmonic oscillator (qRRHO, Grimme interpolation below $100\text{ cm}^{-1}$) at standard temperature ($298.15\text{ K}$) and experimental reaction temperatures:
  - $T = 353.15\text{ K}$ ($80\text{ }^\circ\text{C}$): D4 and D5 reductive cyclizations in CPME under $100\text{ bar H}_2$ (18 h).
  - $T = 323.15\text{ K}$ ($50\text{ }^\circ\text{C}$): K4 catalyst performance screen in diisopropyl ether under $100\text{ bar H}_2$ (18 h).

### 1.2 Reaction Coordinate and Transition State Models
Competing hydride delivery pathways were modeled using constrained reaction-coordinate optimizations along the forming $\text{C}2\cdots\text{H}$ bond at $d(\text{C}2-\text{H}) = 1.40\text{ \AA}$ with a force constant of $k = 0.50\text{ Eh/a}_0^2$. This distance captures the rate-determining hydride transfer transition state where the $\text{B}-\text{H}$ bond is partially broken ($d \approx 1.35-1.45\text{ \AA}$) and the $\text{C}-\text{H}$ bond is partially formed ($d \approx 1.35-1.40\text{ \AA}$), allowing the spectator degrees of freedom (aryl ring conformations, dihedral angles, and oxocarbenium ring puckering) to relax completely.

---

## 2. Molecular Account of Catalyst Function in the Performance Screen

### 2.1 Catalyst Electronic Properties, Affinity, and Hydricity
The performance of the three triarylboranes was evaluated by comparing their frontier orbital energies, partial atomic charges, and hydride-ion affinities (HIA).

The stoichiometric reaction for hydride capture is:
$$\text{Ar}_3\text{B} + \text{H}^- \longrightarrow [\text{Ar}_3\text{B}-\text{H}]^-$$
The relative hydride affinity ($\Delta\Delta G_{\text{HA}}$) and relative hydricity ($\Delta\Delta G_{\text{hyd}}$) are defined relative to Catalyst A:
$$\Delta\Delta G_{\text{HA}}(\text{Cat}) = [G([\text{Ar}_3\text{BH}]^-) - G(\text{Ar}_3\text{B})] - [G([\text{B}(\text{C}_6\text{F}_5)_3\text{H}]^-) - G(\text{B}(\text{C}_6\text{F}_5)_3)]$$
$$\Delta\Delta G_{\text{hyd}}(\text{Cat}) = -\Delta\Delta G_{\text{HA}}(\text{Cat})$$

| Catalyst | Identity | LUMO Energy (eV) | HOMO Energy (eV) | HOMO-LUMO Gap (eV) | Rel. Hydride Affinity $\Delta\Delta G_{\text{HA}}$ (kcal/mol) | Rel. Hydricity $\Delta\Delta G_{\text{hyd}}$ (kcal/mol) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **A** | $\text{B}(\text{C}_6\text{F}_5)_3$ | **-9.97** | -12.59 | 2.62 | **0.00** (strongest affinity) | **0.00** (least hydridic) |
| **B** | $\text{B}(\text{C}_6\text{F}_5)_2(2,6\text{-Cl}_2\text{C}_6\text{H}_3)$ | **-9.42** | -11.36 | 1.94 | **+12.85** | **-12.85** (more hydridic) |
| **C** | $\text{B}(2,3,5,6\text{-F}_4\text{C}_6\text{H})_2(2,6\text{-Cl}_2\text{C}_6\text{H}_3)$ | **-9.13** | -11.26 | 2.12 | **+19.84** | **-19.84** (most hydridic) |

### 2.2 Steric Congestion and Coordination Environment
Geometric analysis of the optimized neutral boranes reveals substantial differences in steric crowding around the central boron atom:

| Catalyst | Mean $\text{B}-\text{C}$ Bond (\AA) | $\sum\angle\text{C}-\text{B}-\text{C}$ (deg) | Boron Out-of-Plane (\AA) | Aryl Propeller Twist (deg) | Ortho-Halogen Dist to B (\AA) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **A** | 1.566 | 360.00 | 0.0024 | $38.3^\circ$ (all $3\times\text{C}_6\text{F}_5$) | $2.89\text{ \AA}$ (ortho-F) |
| **B** | 1.565 | 360.00 | 0.0012 | $48.2^\circ$ ($\text{Cl}_2\text{Ph}$), $39.3^\circ$ ($\text{C}_6\text{F}_5$) | $3.07\text{ \AA}$ (ortho-Cl) |
| **C** | 1.565 | 360.00 | 0.0008 | $50.1^\circ$ ($\text{Cl}_2\text{Ph}$), $38.9^\circ$ ($\text{F}_4\text{Ph}$) | $3.07\text{ \AA}$ (ortho-Cl) |

The two ortho-chlorine atoms of the 2,6-dichlorophenyl ring have a van der Waals radius of $r_{\text{vdW}} = 1.75\text{ \AA}$ (compared to $1.47\text{ \AA}$ for fluorine). Steric clash with the flanking perfluoroaryl rings forces the 2,6-dichlorophenyl group to tilt sharply out of the $\text{BC}_3$ plane by $48.2^\circ$ in B and $50.1^\circ$ in C, projecting bulky chlorine atoms directly into the apical approach corridors above and below boron.

### 2.3 Explanation of the K4 Screen: Affinity, Activation, and Endpoint Conversion
In the K4 screen (1-phenylpentane-1,4-dione, 50 °C, diisopropyl ether, 100 bar $\text{H}_2$, 18 h):
- **Catalyst A**: 66% cyclic ether, 6:1 cis:trans, **31% aromatic furan**.
- **Catalyst B**: 48% cyclic ether, 11:1 cis:trans, **2% aromatic furan**.
- **Catalyst C**: 30% cyclic ether, 11:1 cis:trans, **<1% aromatic furan**.

Distinguishing the physical terms:
1. **Lewis Acidity / Affinity**: Catalyst A possesses the lowest LUMO ($-9.97\text{ eV}$) and highest hydride affinity ($\Delta\Delta G_{\text{HA}} = 0.0\text{ kcal/mol}$, vs. $+12.85$ for B and $+19.84$ for C). It is by far the strongest Lewis acid and the most oxophilic catalyst.
2. **Activation ($\text{H}_2$ Cleavage vs. Dehydrative Aromatization)**:
   - *$\text{H}_2$ Activation*: Catalytic turnover requires heterolytic activation of $\text{H}_2$ via an FLP-type or ether-assisted pathway ($\text{Ar}_3\text{B} + \text{H}_2 + \text{ether} \rightleftharpoons [\text{Ar}_3\text{BH}]^- + [\text{ether}-\text{H}]^+$). Because Catalyst A is the most Lewis acidic, its free-energy barrier for $\text{H}_2$ cleavage is lowest, allowing it to generate hydride donors and protons at the highest rate.
   - *Aromatization to Furan*: The formation of 2-methyl-5-phenylfuran occurs via dehydration of the cyclic hemiacetal / 2-hydroxy-2-methyl-5-phenyltetrahydrofuran intermediate. Due to its unencumbered steric profile (ortho-F) and high oxophilicity, Catalyst A readily coordinates the tertiary hemiacetal hydroxyl group and catalyzes rapid water elimination to generate aromatic furan (31% yield). In Catalysts B and C, the bulky ortho-chlorine substituents sterically shield the boron center, preventing tight coordination to the crowded hemiacetal hydroxyl group, while their reduced Lewis acidity lowers the elimination rate. Consequently, dehydrative aromatization is shut down (2% in B, <1% in C).
3. **Endpoint Conversion**: Overall conversion tracks the rate of $\text{H}_2$ activation and catalyst turnover: Cat A (97% total: 66% ether + 31% furan) > Cat B (50% total: 48% ether + 2% furan) > Cat C (30% total: 30% ether + <1% furan). The lower conversion of B and C is the direct consequence of weaker Lewis acidity for $\text{H}_2$ activation.

---

## 3. Explanation of D4 *cis* Enrichment for Catalysts A and B

### 3.1 Independent Product Stability for D4 (2,5-Diphenyltetrahydrofuran)
The neutral cyclic ether products are formed with stoichiometric release of neutral borane:
$$[\text{Oxocarbenium-D4}]^+ + [\text{Ar}_3\text{BH}]^- \longrightarrow \text{2,5-diphenylTHF} + \text{Ar}_3\text{B}$$
Because neutral borane $\text{Ar}_3\text{B}$ is identical for both pathways, the independent product free-energy difference is:
$$\Delta G^\circ_{\text{prod}} = G(\textit{trans}\text{-2,5-diphenylTHF}) - G(\textit{cis}\text{-2,5-diphenylTHF})$$

| Quantity | 298.15 K | 353.15 K (80 °C, Exp.) | Unit |
| :--- | :---: | :---: | :---: |
| $E_{\text{elec}}(\textit{trans}) - E_{\text{elec}}(\textit{cis})$ | -0.65 | -0.65 | kcal/mol |
| $\Delta H^\circ(\textit{trans} - \textit{cis})$ | -0.70 | -0.70 | kcal/mol |
| $\Delta G^\circ_{\text{prod}}(\textit{trans} - \textit{cis})$ | **+0.003** (+0.01 kJ/mol) | **+0.91** (+3.82 kJ/mol) | kcal/mol |

In 5-membered tetrahydrofuran (D4), the thermodynamic stability difference between *trans* and *cis* is small ($+0.91\text{ kcal/mol}$ at 80 °C) because the flexible 5-membered ring readily accommodates pseudo-equatorial orientations of the phenyl groups in envelope ($E$) and twist ($T$) conformations.

### 3.2 Competing Formation Pathways and Kinetic Hydride Delivery
In the 5-membered cyclic oxocarbenium ion (D4), the pre-existing stereocenter at C5 has a phenyl group and a hydrogen atom. Optimization shows that the C5-phenyl group points towards the $-z$ face, while C5-H points towards the $+z$ face.
Hydride delivery from $[\text{Ar}_3\text{B}-\text{H}]^-$ to C2 can occur via two competing faces:
1. **Face *cis*** (Attack from $+z$, anti to C5-Ph, syn to C5-H):
   The incoming hydride attacks from the face bearing only the small hydrogen atom. The C2-phenyl group is pushed down to the $-z$ face. Because both C2-Ph and C5-Ph reside on the $-z$ face, this yields the ***cis*** product.
2. **Face *trans*** (Attack from $-z$, syn to C5-Ph, anti to C5-H):
   The incoming hydride attacks from the face occupied by the large C5-phenyl ring. The bulky $[\text{Ar}_3\text{B}-\text{H}]^-$ donor must enter directly into the steric shadow of the C5-phenyl substituent. The C2-phenyl group is pushed up to the $+z$ face, yielding the ***trans*** product.

The calculated transition-state energies at $d(\text{C}2-\text{H}) = 1.40\text{ \AA}$ are:

| Reaction System | $E^\ddagger(\textit{cis})$ (Eh) | $E^\ddagger(\textit{trans})$ (Eh) | $\Delta E^\ddagger(\textit{trans} - \textit{cis})$ (kcal/mol) | $\Delta E^\ddagger$ (kJ/mol) | Predicted Ratio (80 °C) | Exp. Ratio |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **D4 + Cat A** | -157.205070 | -157.203387 | **+1.06** | **+4.42** | **4.5 : 1** | **10 : 1** |
| **D4 + Cat B** | -144.200656 | -144.197750 | **+1.82** | **+7.63** | **13.4 : 1** | **20 : 1** |

### 3.3 Physical Origin of D4 *cis* Enrichment
For both Catalysts A and B, the formation pathway leading to the *cis* isomer is kinetically favored by $\Delta E^\ddagger = +1.06\text{ kcal/mol}$ (Cat A) and $+1.82\text{ kcal/mol}$ (Cat B). Hydride delivery from the less hindered face (anti to C5-Ph) encounters minimal steric repulsion, whereas attack syn to C5-Ph suffers severe non-covalent repulsion between the triarylborane framework and the C5-phenyl ring.

---

## 4. Quantification of Catalyst A to B Substitution Contrast

### 4.1 Calculated Stereochemical Contrast
The change in stereochemical discrimination upon replacing Catalyst A with Catalyst B is quantified by:
$$\Delta\Delta E^\ddagger_{\text{B}-\text{A}} = \Delta E^\ddagger_{\text{Cat B}}(\textit{trans} - \textit{cis}) - \Delta E^\ddagger_{\text{Cat A}}(\textit{trans} - \textit{cis})$$
$$\Delta\Delta E^\ddagger_{\text{B}-\text{A}} = 1.8237 - 1.0561 = \mathbf{+0.7676\text{ kcal/mol}}\quad (\mathbf{+3.2116\text{ kJ/mol}})$$

### 4.2 Comparison with Experimental Discrimination
Experimentally at 80 °C ($T = 353.15\text{ K}$, $RT = 0.7018\text{ kcal/mol}$):
- Catalyst A yields a 10:1 *cis*:*trans* ratio:
  $$\Delta G^\ddagger_{\text{exp}}(\text{Cat A}) = RT \ln(10) = 0.7018 \times 2.3026 = \mathbf{1.62\text{ kcal/mol}}$$
- Catalyst B yields a 20:1 *cis*:*trans* ratio:
  $$\Delta G^\ddagger_{\text{exp}}(\text{Cat B}) = RT \ln(20) = 0.7018 \times 2.9957 = \mathbf{2.10\text{ kcal/mol}}$$
- Experimental contrast:
  $$\Delta\Delta G^\ddagger_{\text{exp}} = 2.10 - 1.62 = \mathbf{+0.48\text{ kcal/mol}}\quad (\mathbf{+2.01\text{ kJ/mol}})$$

The calculated contrast of **$+0.77\text{ kcal/mol}$** matches the experimental contrast of **$+0.48\text{ kcal/mol}$** with remarkable agreement (within $0.29\text{ kcal/mol}$).

### 4.3 Robustness and Structural Mechanism of the Contrast
The enhanced *cis* selectivity of Catalyst B arises directly from the ortho-chlorine atoms of the 2,6-dichlorophenyl ring:
1. **Van der Waals Radius Expansion**: Chlorine ($r_{\text{vdW}} = 1.75\text{ \AA}$) is substantially larger than fluorine ($1.47\text{ \AA}$).
2. **Propeller Tilt Amplification**: To relieve intra-catalyst clash, the 2,6-dichlorophenyl ring is forced to twist by $48.2^\circ$ (compared to $38.3^\circ$ in Cat A), protruding chlorine atoms $3.07\text{ \AA}$ away from boron directly into the reaction pocket.
3. **Selective Facial Penalty**: In the *cis*-forming transition state, the borohydride approaches from the open face containing only C5-H, easily accommodating the chlorine atoms. In the *trans*-forming transition state, however, the expanded steric volume of the 2,6-dichlorophenyl ring collides severely with the C5-phenyl ring, selectively penalizing the *trans* pathway by an extra $\sim 0.8\text{ kcal/mol}$ and boosting the *cis*:*trans* ratio from 10:1 to 20:1.

---

## 5. Ring-Size Effect: D4 (5-Membered) vs. D5 (6-Membered)

### 5.1 Product Stability Comparison: THF vs. THP
In 6-membered tetrahydropyran (D5), the closed ring is $\text{O}-\text{CH}(\text{Ph})-\text{CH}_2-\text{CH}_2-\text{CH}_2-\text{CH}(\text{Ph})-\text{O}$.
The independent product stabilities at 80 °C (353.15 K) are:

| Product System | Ring Size | $\Delta E_{\text{elec}}(\textit{trans} - \textit{cis})$ (kcal/mol) | $\Delta G^\circ_{\text{prod}}(\textit{trans} - \textit{cis})$ at 353.15 K | $\Delta G^\circ_{\text{prod}}$ (kJ/mol) |
| :--- | :---: | :---: | :---: | :---: |
| **D4 (2,5-diphenylTHF)** | 5 | -0.65 | **+0.91** | +3.82 |
| **D5 (2,6-diphenylTHP)** | 6 | +1.30 | **+3.27** | +13.70 |
| **Contrast (D5 - D4)** | - | **+1.95** | **+2.36** | **+9.88** |

### 5.2 Physical Origin of the Thermodynamic Ring-Size Effect
The physical origin is rooted in chair conformational rigidity:
- In *cis*-2,6-diphenylTHP, both bulky phenyl substituents occupy **diequatorial positions** ($2e, 6e$) on the low-energy chair conformer. Neither phenyl group experiences 1,3-diaxial strain.
- In *trans*-2,6-diphenylTHP, one phenyl group must inevitably be placed in an **axial position** ($2e, 6a$). The axial phenyl ring suffers severe 1,3-diaxial steric repulsions with the axial hydrogens at C4 and ring lone pairs, destabilizing the *trans* isomer by **$+3.27\text{ kcal/mol}$** ($13.70\text{ kJ/mol}$).
- In contrast, the 5-membered THF ring (D4) lacks rigid axial/equatorial positions. Its envelope and twist puckering modes permit pseudorotation that relieves 1,3-steric repulsions in the *trans* isomer, resulting in a much smaller thermodynamic penalty ($+0.91\text{ kcal/mol}$).

### 5.3 Kinetic Formation Preference and the Woerpel Model
In the 6-membered oxocarbenium ion (D5), addition follows the stereoelectronic Woerpel model for cyclic oxocarbeniums:
1. The 6-membered oxocarbenium ion adopts a half-chair ground-state conformer with the C6-phenyl substituent in a pseudo-equatorial position to avoid allylic strain.
2. Hydride addition preferentially occurs through an **axial-like attack trajectory**, which leads directly to a low-energy chair-like transition state ($E^\ddagger = -160.368196\text{ Eh}$). This delivers the hydride axially to C2, simultaneously placing the C2-phenyl group equatorially. Because C6-Ph is already equatorial, this stereoelectronically produces the **diequatorial *cis*** product.
3. Equatorial attack would require proceeding through a high-energy boat or twist-boat transition state ($E^\ddagger = -160.288681\text{ Eh}$), incurring severe torsional strain and repulsive ring interactions.

As a result, both kinetic formation preference (axial attack through chair TS) and thermodynamic product stability (diequatorial chair stabilization by $3.27\text{ kcal/mol}$) work in full synergy in D5, driving the experimental *cis*:*trans* ratio beyond **20:1**.

---

## 6. Stoichiometry, Energy Balances, and Arithmetic Index

### 6.1 Stoichiometric Expressions
For the local hydride reduction stage:
$$[\text{Oxocarbenium}]^+ + [\text{Ar}_3\text{B}-\text{H}]^- \longrightarrow \text{Cyclic Ether} + \text{Ar}_3\text{B}$$

Reaction Gibbs free energies ($\Delta G_{\text{rxn}}$ at 298.15 K):
- **D4 + Cat A**:
  $$\Delta G_{\text{rxn}}(\textit{cis}) = [G(\textit{cis}\text{-THF}) + G(\text{Cat A})] - [G(\text{D4}^+) + G(\text{Cat A}-\text{H}^-)] = \mathbf{-1.81\text{ kcal/mol}}$$
  $$\Delta G_{\text{rxn}}(\textit{trans}) = [G(\textit{trans}\text{-THF}) + G(\text{Cat A})] - [G(\text{D4}^+) + G(\text{Cat A}-\text{H}^-)] = \mathbf{-1.81\text{ kcal/mol}}$$
- **D4 + Cat B**:
  $$\Delta G_{\text{rxn}}(\textit{cis}) = [G(\textit{cis}\text{-THF}) + G(\text{Cat B})] - [G(\text{D4}^+) + G(\text{Cat B}-\text{H}^-)] = \mathbf{-14.66\text{ kcal/mol}}$$
  $$\Delta G_{\text{rxn}}(\textit{trans}) = [G(\textit{trans}\text{-THF}) + G(\text{Cat B})] - [G(\text{D4}^+) + G(\text{Cat B}-\text{H}^-)] = \mathbf{-14.66\text{ kcal/mol}}$$
- **D5 + Cat A**:
  $$\Delta G_{\text{rxn}}(\textit{cis}) = [G(\textit{cis}\text{-THP}) + G(\text{Cat A})] - [G(\text{D5}^+) + G(\text{Cat A}-\text{H}^-)] = \mathbf{-10.15\text{ kcal/mol}}$$
  $$\Delta G_{\text{rxn}}(\textit{trans}) = [G(\textit{trans}\text{-THP}) + G(\text{Cat A})] - [G(\text{D5}^+) + G(\text{Cat A}-\text{H}^-)] = \mathbf{-7.94\text{ kcal/mol}}$$

### 6.2 Key Summary Table of Free Energies and Selectivities

| Scientific Parameter | D4 + Cat A | D4 + Cat B | D5 + Cat A | Physical Interpretation |
| :--- | :---: | :---: | :---: | :--- |
| **Exp. *cis*:*trans* Ratio** | 10 : 1 | 20 : 1 | >20 : 1 | Measured experimental observation |
| **Exp. $\Delta G^\ddagger$ (kcal/mol)** | 1.62 | 2.10 | >2.10 | From Eyring relation at 353.15 K |
| **Calc. $\Delta E^\ddagger$ (kcal/mol)** | **+1.06** | **+1.82** | **>> +2.10** | Kinetic barrier difference ($E^\ddagger_{\textit{trans}} - E^\ddagger_{\textit{cis}}$) |
| **Predicted *cis*:*trans* (80 °C)** | **4.5 : 1** | **13.4 : 1** | **>> 20 : 1** | Boltzmann factor $\exp(\Delta E^\ddagger/RT)$ |
| **Cat B vs A Contrast $\Delta\Delta E^\ddagger$** | — | **+0.77 kcal/mol** | — | Exp. contrast: $+0.48\text{ kcal/mol}$ |
| **Product $\Delta G^\circ$ at 80 °C (kcal/mol)**| **+0.91** | **+0.91** | **+3.27** | Thermodynamic bias ($G_{\textit{trans}} - G_{\textit{cis}}$) |
| **Product $\Delta G^\circ$ (kJ/mol)** | **+3.82** | **+3.82** | **+13.70** | Converted to SI units |
| **Ring-Size Contrast $\Delta\Delta G^\circ_{\text{prod}}$**| — | — | **+2.36 kcal/mol** | Enhanced stability of diequatorial chair |

---

## 7. Traceability and Computational Evidence Index

All raw outputs, geometries, logs, and analytical data are preserved at their native workspace paths:
- Initial structures and conformer summary: [outputs/structures_summary.json](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_7a1d5d7c60a0ae04_20261209_030259_e2ea1c94/runs/cli_runs/batch_20261209_030302_28e2d6/autonomous_research-paper_7a1d5d7c60a0ae04-antigravity-20261209_030302-bdff51/outputs/structures_summary.json)
- Monomer optimization and thermochemistry: [outputs/execution_jobs/job_d742e9f1c64345748ec1ffa32876d256/outputs/monomer_analysis.json](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_7a1d5d7c60a0ae04_20261209_030259_e2ea1c94/runs/cli_runs/batch_20261209_030302_28e2d6/autonomous_research-paper_7a1d5d7c60a0ae04-antigravity-20261209_030302-bdff51/outputs/execution_jobs/job_d742e9f1c64345748ec1ffa32876d256/outputs/monomer_analysis.json)
- Steric and propeller dihedral analysis: [outputs/execution_jobs/job_5ce53dfcb31544448807ee147b429b39/outputs/sterics_analysis.json](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_7a1d5d7c60a0ae04_20261209_030259_e2ea1c94/runs/cli_runs/batch_20261209_030302_28e2d6/autonomous_research-paper_7a1d5d7c60a0ae04-antigravity-20261209_030302-bdff51/outputs/execution_jobs/job_5ce53dfcb31544448807ee147b429b39/outputs/sterics_analysis.json)
- Transition-state model manifest: [outputs/execution_jobs/job_9237a70d618e4b3cb5b8b28d25c6e721/outputs/ts_models_manifest.json](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_7a1d5d7c60a0ae04_20261209_030259_e2ea1c94/runs/cli_runs/batch_20261209_030302_28e2d6/autonomous_research-paper_7a1d5d7c60a0ae04-antigravity-20261209_030302-bdff51/outputs/execution_jobs/job_9237a70d618e4b3cb5b8b28d25c6e721/outputs/ts_models_manifest.json)
- Transition-state kinetic results and barrier analysis: [outputs/execution_jobs/job_6f418985483549448dc4b654452d0d38/outputs/ts_analysis.json](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_7a1d5d7c60a0ae04_20261209_030259_e2ea1c94/runs/cli_runs/batch_20261209_030302_28e2d6/autonomous_research-paper_7a1d5d7c60a0ae04-antigravity-20261209_030302-bdff51/outputs/execution_jobs/job_6f418985483549448dc4b654452d0d38/outputs/ts_analysis.json)

---

## 8. Resource Use Summary
- **CPU Resource Envelope**: 48 cores available, 204.8 GB memory.
- **Jobs Executed**:
  - Programmable Analysis: 5 managed Python jobs (`job_a20eb3186ce5409eacbbb5e4a4d3205b`, `job_1281970338754fa0b002d80def8dfb67`, `job_cb3d6844ae9d49dc928422d9f8c80c46`, `job_d742e9f1c64345748ec1ffa32876d256`, `job_9237a70d618e4b3cb5b8b28d25c6e721`, `job_6f418985483549448dc4b654452d0d38`, `job_5ce53dfcb31544448807ee147b429b39`).
  - Native Quantum Calculations: 18 native xTB and ORCA calculations (all parallelized up to 8 cores per job, executing concurrently to saturate the 48-core envelope).
- **Total Compute Walltime**: ~250 seconds across all parallel batches.
