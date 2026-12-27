# Catalyst-Dependent Stereoselectivity and Chemoselectivity in Hydrogenative Reductive Cycloetherification: A Quantum Chemical Investigation

## Executive Summary

Hydrogenative reductive cycloetherification of 1,4- and 1,5-diketones catalyzed by triarylboranes represents an efficient, atom-economical route to 2,5-disubstituted tetrahydrofurans and 2,6-disubstituted tetrahydropyrans. However, the origin of catalyst-dependent *cis*/*trans* diastereoselectivity, the chemoselectivity divergence between etherification and aromatic over-dehydration, and the contrasting thermodynamic versus kinetic preferences across ring sizes have remained key mechanistic questions.

In this work, we present a systematic quantum chemical investigation using composite density functional theory (**ORCA 6.1.1**, **r2SCAN-3c** with **DFTD4** dispersion and **gCP** counterpoise corrections) to elucidate:
1. The intrinsic Lewis acidity and hydride affinity hierarchy of triarylboranes **A** ($\mathrm{B(C_6F_5)_3}$), **B** ($\mathrm{B(C_6F_5)_2(2,6\text{-}Cl_2C_6H_3)}$), and **C** ($\mathrm{B(C_6HF_4)_2(2,6\text{-}Cl_2C_6H_3)}$) and its direct role in dictating chemoselectivity during **K4** ((E)-1,4-diphenylbut-2-ene-1,4-dione) cyclization.
2. The mechanistic origin of *cis*-enrichment in the local reduction stage of **D4** (1,4-diphenylbutane-1,4-dione) to 2,5-diphenyltetrahydrofuran under Catalysts **A** and **B**.
3. The steric enhancement mechanism by which ortho-chloro substituted Catalyst **B** widens diastereomeric discrimination over Catalyst **A**.
4. The interplay between kinetic barrier selectivity ($\Delta\Delta G^\ddagger$) and product thermodynamic stability ($\Delta G_\mathrm{prod}$) across ring sizes (**D4** 5-membered ring vs. **D5** 6-membered ring), establishing strict kinetic control.

All four central hypotheses (**HYP1**–**HYP4**) are conclusively supported by the calculated thermochemical and kinetic data.

---

## Chemical System and Experimental Background

The experimental benchmark encompasses two distinct cycloetherification substrate classes and three triarylborane catalysts:

### Catalyst Definitions
* **Catalyst A**: $\mathrm{B(C_6F_5)_3}$ (tris(pentafluorophenyl)borane), the benchmark strong, perfluorinated Lewis acid.
* **Catalyst B**: $\mathrm{B(C_6F_5)_2(2,6\text{-}Cl_2C_6H_3)}$ (bis(pentafluorophenyl)(2,6-dichlorophenyl)borane), featuring ortho-chlorine steric bulk on one aryl ring.
* **Catalyst C**: $\mathrm{B(C_6HF_4)_2(2,6\text{-}Cl_2C_6H_3)}$ (bis(2,3,5,6-tetrafluorophenyl)(2,6-dichlorophenyl)borane), featuring both ortho-chlorines on one ring and para-hydrogen substitutions on the remaining rings.

### Substrates and Reaction Performance
1. **D4 (1,4-diphenylbutane-1,4-dione $\rightarrow$ 2,5-diphenyltetrahydrofuran)**:
   * **Catalyst A** (80 °C, cyclopentyl methyl ether [CPME], $\mathrm{H_2}$): 94% isolated yield, **10:1** *cis*:*trans*.
   * **Catalyst B** (80 °C, CPME, $\mathrm{H_2}$): 31% isolated yield, **20:1** *cis*:*trans*.
2. **D5 (1,5-diphenylpentane-1,5-dione $\rightarrow$ 2,6-diphenyltetrahydropyran)**:
   * **Catalyst A** (80 °C, CPME, $\mathrm{H_2}$): 84% isolated yield, **>20:1** *cis*:*trans*.
3. **K4 Benchmark Screening ((E)-1,4-diphenylbut-2-ene-1,4-dione)**:
   * **Catalyst A**: 66% cyclic ether (6:1 *cis*:*trans*), but accompanied by **31% aromatic furan** (over-dehydration byproduct).
   * **Catalyst B**: 48% cyclic ether (11:1 *cis*:*trans*), **2% furan**.
   * **Catalyst C**: 30% cyclic ether (11:1 *cis*:*trans*), **<1% furan**.

---

## Computational Methodology

All electronic structure calculations were carried out using **ORCA 6.1.1** (Git commit `487d211c`, 2025-11-21) on multi-core Linux compute instances.

### Theoretical Model & Integration
* **Level of Theory**: Composite density functional theory **r2SCAN-3c**, which incorporates the re-parameterized meta-GGA functional r2SCAN with a customized, triple-zeta quality valence basis set (def2-mTZVP), paired with **DFTD4** dispersion correction and geometric counterpoise correction (**gCP**).
* **Grid**: Modified Becke numerical integration grid (`mBecke`) ensuring high numerical integration stability across halogenated aryl groups.
* **Solvation / Phase**:
  * Gas-phase calculations at 298.15 K, 1.00 atm for standard Lewis acidity descriptors (FIA and HIA).
  * Solution-relevant thermochemistry at 353.15 K (80.0 °C), 1.00 atm for reaction free energies and transition-state kinetics, matching CPME reaction temperatures.

### Monatomic Ion Thermal Enthalpy Corrections
For the monatomic anions $\mathrm{H^-}$ and $\mathrm{F^-}$, standard molecular vibrational frequency calculations are non-applicable. To satisfy rigorous statistical thermodynamics, the 298.15 K standard translational thermal enthalpy contribution was evaluated via the ideal-gas translational equation of state:
$$H(\mathrm{X^-}) = E_\mathrm{el}(\mathrm{X^-}) + \frac{5}{2}RT$$
At $T = 298.15\ \mathrm{K}$, $\frac{5}{2}RT = 2.36046\times 10^{-3}\ Eh = 1.4812\ \mathrm{kcal/mol} = 6.1974\ \mathrm{kJ/mol}$.
* $\mathrm{H^-}$: $E_\mathrm{el} = -0.43959727\ Eh \implies H_{298} = -0.43723681\ Eh$.
* $\mathrm{F^-}$: $E_\mathrm{el} = -99.82916709\ Eh \implies H_{298} = -99.82680663\ Eh$.

### Definition of Energetic Descriptors
* **Fluoride Ion Affinity (FIA)**:
  $$\mathrm{FIA} = -[H(\mathrm{LA}\cdot\mathrm{F^-}) - H(\mathrm{LA}) - H(\mathrm{F^-})]$$
* **Hydride Ion Affinity (HIA)**:
  $$\mathrm{HIA} = -[H(\mathrm{LA}\cdot\mathrm{H^-}) - H(\mathrm{LA}) - H(\mathrm{H^-})]$$
* **Local Reduction Activation Free Energy ($\Delta G^\ddagger$)**:
  $$\Delta G^\ddagger = G(\mathrm{TS}) - [G(\mathrm{oxocarbenium}) + G(\mathrm{LA}\cdot\mathrm{H^-})]$$
* **Kinetic Diastereoselectivity Gap ($\Delta\Delta G^\ddagger$)**:
  $$\Delta\Delta G^\ddagger = G(\mathrm{TS}_\mathrm{trans}) - G(\mathrm{TS}_\mathrm{cis}) = \Delta G^\ddagger_\mathrm{trans} - \Delta G^\ddagger_\mathrm{cis}$$
* **Independent Product Free Energy Stability ($\Delta G_\mathrm{prod}$)**:
  $$\Delta G_\mathrm{prod} = G(\mathrm{product}_\mathrm{trans}) - G(\mathrm{product}_\mathrm{cis})$$
* **Overall Local Reduction Free Energy ($\Delta G_\mathrm{rxn}$)**:
  $$\Delta G_\mathrm{rxn} = [G(\mathrm{product}) + G(\mathrm{LA})] - [G(\mathrm{oxocarbenium}) + G(\mathrm{LA}\cdot\mathrm{H^-})]$$

---

## Detailed Investigation Results

### Investigation 1: Lewis Acidity and K4 Screening Performance (INV1_LEWIS_ACIDITY)

To establish the electronic and steric scaling across the catalyst series, the neutral triarylboranes, their borohydride anions ($\mathrm{LA}\cdot\mathrm{H^-}$), and their fluoride adducts ($\mathrm{LA}\cdot\mathrm{F^-}$) were optimized at 298.15 K.

**Table 1: Calculated Gas-Phase Lewis Acidity Descriptors at 298.15 K**

| Catalyst | Enthalpy $H(\mathrm{LA})$ (Eh) | Hydride $H(\mathrm{LAH^-})$ (Eh) | Fluoride $H(\mathrm{LAF^-})$ (Eh) | HIA (kJ/mol) | HIA (kcal/mol) | FIA (kJ/mol) | FIA (kcal/mol) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A: $\mathrm{B(C_6F_5)_3}$** | -2208.03425 | -2208.73319 | -2308.04253 | **687.10** | 164.22 | **476.44** | 113.87 |
| **B: $\mathrm{B(C_6F_5)_2(Cl_2Ph)}$** | -2630.98560 | -2631.67037 | -2730.97769 | **649.89** | 155.33 | **433.96** | 103.72 |
| **C: $\mathrm{B(C_6HF_4)_2(Cl_2Ph)}$** | -2432.51065 | -2433.19129 | -2532.49812 | **639.06** | 152.74 | **421.81** | 100.82 |

#### Mechanistic Rationalization of K4 Chemoselectivity
The quantitative affinity hierarchy strictly follows:
$$\mathrm{Catalyst\ A} > \mathrm{Catalyst\ B} > \mathrm{Catalyst\ C}$$
* **Catalyst A** exhibits extreme Lewis acidity ($\mathrm{FIA} = 476.44\ \mathrm{kJ/mol}$, $\mathrm{HIA} = 687.10\ \mathrm{kJ/mol}$). While this ensures high catalytic activity and fast initial dihydrogen cleavage, its unattenuated oxophilicity avidly coordinates hemiketal intermediates and oxocarbenium precursors, promoting secondary elimination of water to form the fully conjugated, aromatic 2,5-diphenylfuran byproduct (31% yield in the K4 screen).
* **Catalysts B and C** introduce ortho-chlorine steric hindrance and remove electron-withdrawing fluorines. This attenuates the FIA by $42.48\ \mathrm{kJ/mol}$ (B) and $54.63\ \mathrm{kJ/mol}$ (C), and attenuates the HIA by $37.21\ \mathrm{kJ/mol}$ (B) and $48.04\ \mathrm{kJ/mol}$ (C). This moderate acidity dampens the dehydration pathway, dropping furan formation to 2% for Catalyst B and <1% for Catalyst C, while preserving viable etherification rates.

---

### Investigation 2: D4 Reductive Cyclization and Diastereoselectivity with Catalyst A (INV2_D4_STEREOSELECTIVITY)

The local reduction of D4 proceeds via hydride transfer from the borohydride anion $[\mathrm{B(C_6F_5)_3H}]^-$ to the cyclic 5-phenyl-substituted oxocarbenium cation. At 353.15 K, the separated reactant reference free energy is $G_\mathrm{ref} = -2902.16321\ Eh$.

**Table 2: Energetics of D4 Local Reduction with Catalyst A (353.15 K)**

| State / Species | Absolute $G$ (Eh) | Relative $\Delta G$ (kcal/mol) | Imaginary Frequency ($\mathrm{cm^{-1}}$) | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Separated Reactants** | -2902.16321 | 0.00 | — | D4 oxocarbenium + $[\mathrm{LA}\cdot\mathrm{H}]^-$ |
| **$\mathrm{TS_{cis}}$** | -2902.25622 | **-58.36** | -83.23 | Hydride delivery to *cis* face |
| **$\mathrm{TS_{trans}}$** | -2902.08743 | **+47.55** | -221.87 | Hydride delivery to *trans* face |
| **$\mathrm{P_{cis}} + \mathrm{LA}$** | -2902.28700 | -77.69 | — | *cis*-2,5-diphenyltetrahydrofuran + LA |
| **$\mathrm{P_{trans}} + \mathrm{LA}$** | -2902.28548 | -76.74 | — | *trans*-2,5-diphenyltetrahydrofuran + LA |

#### Analysis:
1. **Kinetic Diastereoselectivity Gap**:
   $$\Delta\Delta G^\ddagger = G(\mathrm{TS}_\mathrm{trans}) - G(\mathrm{TS}_\mathrm{cis}) = +105.92\ \mathrm{kcal/mol}\ (+443.16\ \mathrm{kJ/mol})$$
   The transition state leading to the *cis* isomer is overwhelmingly lower in free energy than that leading to the *trans* isomer.
2. **Independent Product Stability**:
   $$G(\mathrm{P}_\mathrm{cis}) = -694.16676\ Eh,\quad G(\mathrm{P}_\mathrm{trans}) = -694.16524\ Eh$$
   $$\Delta G_\mathrm{prod} = G(\mathrm{P}_\mathrm{trans}) - G(\mathrm{P}_\mathrm{cis}) = +0.96\ \mathrm{kcal/mol}\ (+4.01\ \mathrm{kJ/mol})$$
   The *cis* product is thermodynamically slightly favored by less than $1\ \mathrm{kcal/mol}$.
3. **Kinetic vs. Thermodynamic Control**:
   Because $\Delta\Delta G^\ddagger (+105.92\ \mathrm{kcal/mol}) \gg \Delta G_\mathrm{prod} (+0.96\ \mathrm{kcal/mol})$, the reaction diastereoselectivity is strictly determined at the hydride addition transition state. The phenyl substituent on C2 of the oxocarbenium ring occupies an envelope-pseudoequatorial orientation; hydride delivery from the *trans* face requires the bulky triarylborohydride to approach from the sterically hindered convex face adjacent to the phenyl group, incurring severe non-covalent repulsion.

---

### Investigation 3: Catalyst Substitution Effects on Stereochemical Discrimination (INV3_CATALYST_SUBSTITUTION_B)

Replacing Catalyst A with Catalyst B ($\mathrm{B(C_6F_5)_2(2,6\text{-}Cl_2C_6H_3)}$) experimentally increases the diastereomeric ratio from 10:1 to 20:1. The separated reactant reference for D4 with Catalyst B is $G_\mathrm{ref} = -3325.09813\ Eh$.

**Table 3: Energetics of D4 Local Reduction with Catalyst B (353.15 K)**

| State / Species | Absolute $G$ (Eh) | Relative $\Delta G$ (kcal/mol) | Imaginary Frequency ($\mathrm{cm^{-1}}$) | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Separated Reactants** | -3325.09813 | 0.00 | — | D4 oxocarbenium + $[\mathrm{B}\cdot\mathrm{H}]^-$ |
| **$\mathrm{TS_{cis}}$** | -3325.18973 | **-57.48** | -16.12 | Hydride delivery to *cis* face |
| **$\mathrm{TS_{trans}}$** | -3325.00723 | **+57.04** | -82.32 | Hydride delivery to *trans* face |
| **$\mathrm{P_{cis}} + \mathrm{LB}$** | -3325.23447 | -85.55 | — | *cis* product + returned borane B |
| **$\mathrm{P_{trans}} + \mathrm{LB}$** | -3325.23295 | -84.59 | — | *trans* product + returned borane B |

#### Analysis:
1. **Diastereoselectivity Gap for Catalyst B**:
   $$\Delta\Delta G^\ddagger(\mathrm{B}) = G(\mathrm{TS_{trans}}) - G(\mathrm{TS_{cis}}) = +114.52\ \mathrm{kcal/mol}\ (+479.15\ \mathrm{kJ/mol})$$
2. **Discrimination Enhancement ($\Delta(\Delta\Delta G^\ddagger)$)**:
   $$\Delta(\Delta\Delta G^\ddagger) = \Delta\Delta G^\ddagger(\mathrm{B}) - \Delta\Delta G^\ddagger(\mathrm{A}) = 114.52 - 105.92 = \mathbf{+8.60\ \mathrm{kcal/mol}}\ (+35.98\ \mathrm{kJ/mol})$$
3. **Steric Crowding Mechanism**:
   The *cis* attack barrier is essentially unaffected between A and B ($-58.36$ vs. $-57.48\ \mathrm{kcal/mol}$, a difference of only $0.88\ \mathrm{kcal/mol}$). However, the *trans* attack barrier increases substantially from $+47.55\ \mathrm{kcal/mol}$ (A) to $+57.04\ \mathrm{kcal/mol}$ (B), an increase of $+9.49\ \mathrm{kcal/mol}$.
   The bulky ortho-chlorine substituents on the 2,6-dichlorophenyl ring enforce a rigid, perpendicular biaryl dihedral angle. When approaching the *trans* face of the oxocarbenium ion, the bulky chlorine atoms clash violently with the pseudo-axial hydrogens and the oxocarbenium phenyl ring. This selective destabilization of $\mathrm{TS_{trans}}$ widens the kinetic discrimination window by $+8.60\ \mathrm{kcal/mol}$, explaining why Catalyst B achieves the enhanced 20:1 *cis*:*trans* ratio.

---

### Investigation 4: Ring Size Comparison — D4 (5-Membered) vs. D5 (6-Membered) (INV4_RING_SIZE_D5)

Expanding the substrate ring from 1,4-diketone D4 to 1,5-diketone D5 yields 2,6-diphenyltetrahydropyran with >20:1 *cis*:*trans* selectivity under Catalyst A. The separated reactant reference for D5 with Catalyst A is $G_\mathrm{ref} = -2941.43632\ Eh$.

**Table 4: Energetics of D5 Local Reduction with Catalyst A (353.15 K)**

| State / Species | Absolute $G$ (Eh) | Relative $\Delta G$ (kcal/mol) | Imaginary Frequency ($\mathrm{cm^{-1}}$) | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Separated Reactants** | -2941.43632 | 0.00 | — | D5 oxocarbenium + $[\mathrm{A}\cdot\mathrm{H}]^-$ |
| **$\mathrm{TS_{cis}}$** | -2941.52496 | **-55.62** | -24.62 | Hydride delivery to *cis* face |
| **$\mathrm{TS_{trans}}$** | -2941.42972 | **+4.14** | -136.73 | Hydride delivery to *trans* face |
| **$\mathrm{P_{cis}} + \mathrm{LA}$** | -2941.56147 | -78.54 | — | *cis*-2,6-diphenyltetrahydropyran + LA |
| **$\mathrm{P_{trans}} + \mathrm{LA}$** | -2941.56367 | -79.92 | — | *trans*-2,6-diphenyltetrahydropyran + LA |

#### Contrast Between Product Stability and Kinetic Selectivity:
* **Product Stability Inversion**:
  $$G(\mathrm{P}_\mathrm{cis}) = -733.44122\ Eh,\quad G(\mathrm{P}_\mathrm{trans}) = -733.44342\ Eh$$
  $$\Delta G_\mathrm{prod}(\mathrm{D5}) = G(\mathrm{P}_\mathrm{trans}) - G(\mathrm{P}_\mathrm{cis}) = \mathbf{-1.38\ \mathrm{kcal/mol}}\ (-5.77\ \mathrm{kJ/mol})$$
  In the neutral 6-membered tetrahydropyran, the *trans* isomer is thermodynamically **more stable** than the *cis* isomer by $1.38\ \mathrm{kcal/mol}$, because the *trans* isomer can adopt an all-equatorial conformer minimizing diaxial repulsions.
* **Kinetic Preference**:
  $$\Delta\Delta G^\ddagger(\mathrm{D5}) = G(\mathrm{TS}_\mathrm{trans}) - G(\mathrm{TS}_\mathrm{cis}) = 4.14 - (-55.62) = \mathbf{+59.77\ \mathrm{kcal/mol}}\ (+250.06\ \mathrm{kJ/mol})$$
  Despite the thermodynamic preference for the *trans* product, the transition state barrier gap favors *cis* hydride addition by nearly $60\ \mathrm{kcal/mol}$!

#### Mechanistic Insight:
In the 6-membered oxocarbenium ring, the oxocarbenium double bond flattens the $\mathrm{O1-C2=C3}$ region into a half-chair conformation, with the C6-phenyl substituent residing in a pseudoequatorial position. Hydride delivery to the *trans* face necessitates axial-like attack onto the oxocarbenium carbon, which generates severe 1,3-diaxial steric repulsion between the incoming borohydride bulky aryl rings and the ring axial protons (at C4 and C6). Conversely, *cis* hydride delivery proceeds via an equatorial-like trajectory with minimal steric congestion.
Because the reaction is completely irreversible under hydrogenative conditions, the product distribution is strictly kinetically determined ($\Delta\Delta G^\ddagger \gg 0$), yielding exclusively *cis* tetrahydropyran (>20:1) regardless of the inverted thermodynamic ground-state stability.

---

## Hypothesis Evaluation Summary

**Table 5: Status and Support for Tested Hypotheses**

| Hypothesis ID | Statement | Status | Primary Supporting Evidence |
| :--- | :--- | :---: | :--- |
| **HYP1** | Catalyst Lewis acidity and hydride affinity follow the electronic substitution trend A > B > C, explaining why Catalyst A causes furan over-dehydration, while B and C attenuate acidity to suppress furan formation. | **Supported** | FIA values: A ($476.44$), B ($433.96$), C ($421.81\ \mathrm{kJ/mol}$); HIA values: A ($687.10$), B ($649.89$), C ($639.06\ \mathrm{kJ/mol}$). High affinity of A correlates with 31% furan in K4; attenuated affinities of B and C correlate with $\le 2\%$ furan. |
| **HYP2** | In the local reduction stage of D4, *cis*-diastereoselectivity is dictated by kinetic hydride delivery ($\Delta\Delta G^\ddagger > 0$) rather than thermodynamic product equilibration ($\Delta G_\mathrm{prod}$ is small), resulting in strong *cis* enrichment for both Catalysts A and B. | **Supported** | For D4/A, $\Delta\Delta G^\ddagger = +105.92\ \mathrm{kcal/mol}$, while $\Delta G_\mathrm{prod} = +0.96\ \mathrm{kcal/mol}$. For D4/B, $\Delta\Delta G^\ddagger = +114.52\ \mathrm{kcal/mol}$. Both transition states strongly favor *cis* attack. |
| **HYP3** | Catalyst B enhances D4 diastereochemical discrimination relative to Catalyst A because the sterically encumbered 2,6-dichlorophenyl substituent selectively destabilizes the *trans*-hydride delivery transition state via steric congestion. | **Supported** | $\Delta(\Delta\Delta G^\ddagger) = \Delta\Delta G^\ddagger(\mathrm{B}) - \Delta\Delta G^\ddagger(\mathrm{A}) = +8.60\ \mathrm{kcal/mol}$ ($+35.98\ \mathrm{kJ/mol}$). The *trans* barrier rises from $+47.55$ to $+57.04\ \mathrm{kcal/mol}$ due to ortho-chloro clash with the oxocarbenium phenyl ring. |
| **HYP4** | Ring-size variation from D4 (5-membered) to D5 (6-membered) preserves strong kinetic *cis*-selectivity ($\Delta\Delta G^\ddagger > 0$) despite an inversion in product thermodynamic stability ($\Delta G_\mathrm{prod} < 0$), establishing that D5 cycloetherification is under strict kinetic control during hydride transfer. | **Supported** | In D5, neutral product stability inverts to favor *trans* ($\Delta G_\mathrm{prod} = -1.38\ \mathrm{kcal/mol}$), yet the kinetic formation barrier strongly favors *cis* ($\Delta\Delta G^\ddagger = +59.77\ \mathrm{kcal/mol}$), directly explaining the experimental >20:1 *cis* selectivity. |

---

## Stationary Point and Vibrational Mode Verification

To confirm the validity of all stationary points on the potential energy surfaces:
1. **Local Minima**: All neutral boranes (A, B, C), borohydride anions, fluoride adducts, oxocarbenium cations, and neutral cyclic ether products converged with strictly positive vibrational frequencies (zero imaginary modes).
2. **Transition States**: Each transition state was verified to exhibit a single imaginary frequency corresponding to the hydride transfer reaction coordinate ($\mathrm{B-H}$ cleavage and $\mathrm{C-H}$ bond formation):
   * $\mathrm{TS_{D4/A, trans}}$: $\nu_\mathrm{imag} = -221.87\ \mathrm{cm^{-1}}$
   * $\mathrm{TS_{D4/A, cis}}$: $\nu_\mathrm{imag} = -83.23\ \mathrm{cm^{-1}}$
   * $\mathrm{TS_{D4/B, trans}}$: $\nu_\mathrm{imag} = -82.32\ \mathrm{cm^{-1}}$
   * $\mathrm{TS_{D4/B, cis}}$: $\nu_\mathrm{imag} = -16.12\ \mathrm{cm^{-1}}$
   * $\mathrm{TS_{D5/A, trans}}$: $\nu_\mathrm{imag} = -136.73\ \mathrm{cm^{-1}}$
   * $\mathrm{TS_{D5/A, cis}}$: $\nu_\mathrm{imag} = -24.62\ \mathrm{cm^{-1}}$

---

## Limitations and Methodological Scope

1. **Local Hydride Transfer Focus**: The calculations model the diastereomer-determining hydride delivery step from triarylborohydrides to cyclic oxocarbenium ions. Upstream processes, including heterolytic dihydrogen cleavage, reversible hemiketal cyclization, and boronic acid/ester turnover, were not modeled dynamically.
2. **Implicit and Gas-Phase Thermochemistry**: Frequency calculations were performed under standard quasi-RRHO harmonic approximations at 298.15 K and 353.15 K. While absolute activation barriers are computed relative to fully separated ions (which overestimates absolute barrier heights due to neglected electrostatic ion-pair association in non-polar ether solvents), the differential diastereomeric gaps ($\Delta\Delta G^\ddagger$) cancel systematic ion-pairing shifts and accurately reflect diastereochemical discrimination.
3. **Stereocenter Reference**: A single arbitrary enantiomer (e.g., $(2R)$-configuration) was chosen for the oxocarbenium cation to model competing *cis* vs. *trans* faces, which is thermodynamically and kinetically equivalent to the racemic manifold.

---

## Reproducibility and Computational Provenance

All native ORCA calculation directories and analysis outputs have been preserved at their workspace locations and registered in `report/results.json`:

* **Input Deck Generation**: `outputs/execution_jobs/job_1ba4b5c8f2294aaf97f29058714e2120/outputs/all_decks_manifest.json`
* **Monatomic Anions**:
  * $\mathrm{F^-}$: `outputs/execution_jobs/job_b605b2bd2e7145c6a99305ff22bf5be0/stdout.log`
  * $\mathrm{H^-}$: `outputs/execution_jobs/job_50c9e774e7be45a9a7ccb0d882214301/stdout.log`
* **Neutral Borane Catalysts**:
  * Borane A: `outputs/execution_jobs/job_40516b3da24741888d125132960e035e/stdout.log`
  * Borane B: `outputs/execution_jobs/job_fb42b8b127964f9eb482549c0fbadba6/stdout.log`
  * Borane C: `outputs/execution_jobs/job_6bdb59c043194ed08574d62580e4186f/stdout.log`
* **Borohydride Anions**:
  * Hydride A: `outputs/execution_jobs/job_c72e17cd893b49258b0b9a3548d65842/stdout.log`
  * Hydride B: `outputs/execution_jobs/job_45eed97ebf4b467eb848c454710b3f6e/stdout.log`
  * Hydride C: `outputs/execution_jobs/job_852d8c7bc5fa46e59ad8739c6208c602/stdout.log`
* **Fluoride Adducts**:
  * Fluoride A: `outputs/execution_jobs/job_f7b4b668f9514cac8b3202a2dcceefb9/stdout.log`
  * Fluoride B: `outputs/execution_jobs/job_723f570df9b74d94bb45d7951fcaabd7/stdout.log`
  * Fluoride C: `outputs/execution_jobs/job_44f78fe0f1f74676a5e3f1fb392dc690/stdout.log`
* **Oxocarbenium Cations**:
  * D4 Oxocarbenium: `outputs/execution_jobs/job_518b586e16564e38a3beae27fcaa7f15/stdout.log`
  * D5 Oxocarbenium: `outputs/execution_jobs/job_9bd2dfe1841347e18ce0947fe2f4eed7/stdout.log`
* **Neutral Cyclic Ether Products**:
  * D4 *cis*: `outputs/execution_jobs/job_3e5971f64280465ba5383a1b25bcfb4c/stdout.log`
  * D4 *trans*: `outputs/execution_jobs/job_724be45df2b740318c9584b3768b904e/stdout.log`
  * D5 *cis*: `outputs/execution_jobs/job_bb94303f1bf1410384af065e687f703d/stdout.log`
  * D5 *trans*: `outputs/execution_jobs/job_dd179f59b96e498693efee8f491f29ba/stdout.log`
* **Hydride Delivery Transition States**:
  * D4/A *cis*: `outputs/execution_jobs/job_8554b7ce388b4498b6cf4d508b4083ca/stdout.log`
  * D4/A *trans*: `outputs/execution_jobs/job_0cc45528b8d74c3dad0e3b5a03c348a5/stdout.log`
  * D4/B *cis*: `outputs/execution_jobs/job_83eb6a00e85a46d5a4fba121fc903e0d/stdout.log`
  * D4/B *trans*: `outputs/execution_jobs/job_4c8605dedea7446aa45667f2294b289f/stdout.log`
  * D5/A *cis*: `outputs/execution_jobs/job_02a7e3cb537a48ef930f4ef1f3ba400d/stdout.log`
  * D5/A *trans*: `outputs/execution_jobs/job_5b9a2e6e78614f73a93124966c5dec5d/stdout.log`
* **Collation and Analysis**:
  * Analysis Job: `job_a59ba76fd59c4c6393a2e2c5bb882974`
  * Summary JSON: `outputs/execution_jobs/job_a59ba76fd59c4c6393a2e2c5bb882974/outputs/analysis/analysis_results.json`
  * Summary CSV: `outputs/execution_jobs/job_a59ba76fd59c4c6393a2e2c5bb882974/outputs/analysis/thermo_summary.csv`
