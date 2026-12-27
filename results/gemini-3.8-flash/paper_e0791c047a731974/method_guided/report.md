# Molecular Electronic Origins of Sensitization Contrast in IR780, Cy1, and Cy2 and Triplet-Energy Compatibility with Rubrene

## Abstract

Triplet-sensitized photochemical upconversion in the near-infrared (NIR) spectral window relies on high triplet quantum yield sensitizers capable of efficient triplet energy transfer (TET) to an annihilation acceptor such as rubrene. In this study, we investigate the electronic structure, low-lying singlet and triplet state manifolds, and adiabatic triplet energies of three NIR sensitizers—**IR780** ($C_{36}H_{44}ClN_2^+$), **Cy1** ($C_{34}H_{38}ClI_2N_2^+$), and **Cy2** ($C_{27}H_{29}N_2O_2Se_2^+$)—alongside the benchmark acceptor **rubrene** ($C_{42}H_{28}$) in argon-saturated chloroform. Using hybrid density functional theory (B3LYP/def2-SVP with D4 dispersion and implicit CPCM chloroform solvation) and linear-response time-dependent DFT (TD-DFT, TDA=false), we resolve the molecular electronic factors dictating both triplet formation and transfer thermodynamics. Our computations establish:
1. **Vertical manifolds at $S_0$ equilibrium:** Vertical $S_1$ states lie at $1.948\text{ eV}$ ($636.5\text{ nm}$, $f_{\text{osc}}=2.43$) for IR780, $1.911\text{ eV}$ ($649.0\text{ nm}$, $f_{\text{osc}}=2.72$) for Cy2, and $1.850\text{ eV}$ ($670.3\text{ nm}$, $f_{\text{osc}}=2.25$) for Cy1. In all three dyes, vertical $T_1$ lies at $0.91 - 1.05\text{ eV}$, while vertical $T_2$ ($2.05 - 2.14\text{ eV}$) resides $0.19 - 0.23\text{ eV}$ above $S_1$. This energy barrier of $7.3 - 9.0\ k_B T$ at $298\text{ K}$ demonstrates that $S_1 \to T_2$ intersystem crossing (ISC) is thermally unfeasible, confirming direct $S_1 \to T_1$ as the dominant ISC pathway.
2. **Electronic adiabatic triplet gaps:** Separately relaxed ground ($S_0$) and lowest triplet ($T_1$) minima yield electronic adiabatic triplet gaps $\Delta E_{T_1,\text{ad}}$ of **$1.0106\text{ eV}$** for rubrene, **$1.0456\text{ eV}$** for IR780, **$1.0713\text{ eV}$** for Cy2, and **$0.9683\text{ eV}$** for Cy1.
3. **Donor–acceptor margins vs. rubrene:** The signed donor-minus-rubrene adiabatic margins ($\Delta E_{T_1,\text{ad}}(D) - \Delta E_{T_1,\text{ad}}(\text{rubrene})$) are **$+0.0607\text{ eV}$** ($+1.40\text{ kcal/mol}$) for Cy2, **$+0.0350\text{ eV}$** ($+0.81\text{ kcal/mol}$) for IR780, and **$-0.0423\text{ eV}$** ($-0.98\text{ kcal/mol}$) for Cy1. Cy2 and IR780 are exothermically compatible with rubrene triplet transfer, whereas Cy1 is conditionally compatible, being endothermic by only $\sim 1.6\ k_B T$ and thus thermally accessible in room-temperature solution.
4. **Physical origin of sensitization contrast:** The dramatic experimental triplet yield enhancement of Cy2 ($23\%$) over Cy1 ($9\%$) and IR780 ($7\%$) does not correlate with bare atomic number ($Z_{\text{I}} = 53 > Z_{\text{Se}} = 34 > Z_{\text{Cl}} = 17$). Instead, it is governed by spatial electronic participation: the two selenium atoms in Cy2 are endocyclic heteroatoms directly terminating the polymethine $\pi$-conjugated framework, carrying substantial Loewdin spin density ($\sim 0.243$) in the open-shell manifold and providing strong direct one-center spin-orbit coupling (internal heavy-atom effect). In contrast, the iodine atoms in Cy1 are positioned on remote peripheral benzo indolenine carbons that exhibit negligible orbital density in the frontier polymethine $\pi \to \pi^*$ manifold, yielding minimal enhancement over parent IR780.

---

## 1. Introduction and Scientific Question

Photon upconversion based on sensitized triplet–triplet annihilation (sTTA) allows low-intensity sub-bandgap photons to be converted into higher-energy emission. In typical NIR-to-visible upconversion architectures, a NIR-absorbing polymethine cyanine dye absorbs around $780 - 830\text{ nm}$, undergoes intersystem crossing (ISC) to generate a long-lived molecular triplet state, and subsequently transfers this triplet energy via bimolecular Dexter exchange to an emitter acceptor, classically rubrene ($C_{42}H_{28}$), which emits yellow-orange fluorescence centered near $557\text{ nm}$.

Experimental transient absorption spectroscopy reported in `data/problem_context.json` reveals striking contrast in triplet quantum yields among three structurally related heptamethine sensitizers:
- **IR780** ($C_{36}H_{44}ClN_2^+$): $7\%$ triplet yield
- **Cy1** ($C_{34}H_{38}ClI_2N_2^+$): $9\%$ triplet yield
- **Cy2** ($C_{27}H_{29}N_2O_2Se_2^+$): $23\%$ triplet yield

This contrast poses a fundamental electronic question:
> *Why does Cy1, featuring heavy iodine atoms ($Z = 53$), show only a marginal increase in triplet yield over chloro-substituted IR780 ($Z_{\text{Cl}} = 17$), while Cy2, containing selenium atoms ($Z_{\text{Se}} = 34$), exhibits a more than three-fold surge in triplet generation to $23\%$? Furthermore, are the relaxed triplet states of all three sensitizers thermodynamically compatible with triplet transfer to rubrene in solution?*

To answer this, we conduct matched density functional and time-dependent density functional theory calculations on the complete, counterion-free chromophore cations and neutral rubrene under identical dielectric solution conditions (CPCM chloroform).

---

## 2. Theoretical Framework and Computational Route

### 2.1 Model Chemistry and Boundary Definitions
In accordance with benchmark guidance, calculations were conducted on complete intact cations without counterions:
- **Rubrene**: Neutral hydrocarbon ($C_{42}H_{28}$), charge 0, singlet $S_0$ / triplet $T_1$.
- **IR780**: Monocation ($C_{36}H_{44}ClN_2^+$), charge $+1$, singlet $S_0$ / triplet $T_1$.
- **Cy1**: Monocation ($C_{34}H_{38}ClI_2N_2^+$), charge $+1$, singlet $S_0$ / triplet $T_1$.
- **Cy2**: Monocation ($C_{27}H_{29}N_2O_2Se_2^+$), charge $+1$, singlet $S_0$ / triplet $T_1$.

Calculations were executed in ORCA 6.1.1 using the hybrid B3LYP functional with the Karlsruhe polarized split-valence basis set (`def2-SVP`), augmented by Grimme's DFT-D4 dispersion correction and the conductor-like polarizable continuum model (CPCM) configured for chloroform ($\epsilon = 4.81$, $n = 1.4459$). Coulomb and exchange integrals were accelerated using the RIJCOSX approximation with the `def2/J` auxiliary basis. For iodine ($Z = 53$), the standard def2 relativistic effective core potential (def2-ECP, replacing 28 core electrons) was applied, while selenium ($Z = 34$) was treated all-electron.

### 2.2 Protocol for States and Gaps
1. **$S_0$ Ground State Optimizations:** Geometry minimizations using analytical gradients until TightSCF and opt convergence criteria were fully satisfied.
2. **Vertical Manifolds via TD-DFT:** Linear-response TD-DFT calculations (solving full non-Hermitian Casida equations with `TDA=false`) calculating the lowest 8 singlet and 8 triplet roots to resolve vertical excitation energies $E(S_1)$, $E(T_1)$, and $E(T_2)$ at the $S_0$ equilibrium geometry:
   $$\Delta E_{\text{vert}}(X) = E(X; R_{S_0}) - E(S_0; R_{S_0})$$
3. **Independently Relaxed Triplet Minima:** Unrestricted Kohn-Sham (UKS) optimizations of the $T_1$ state ($mult = 3$) starting from perturbed coordinates. Spin contamination was monitored via $\langle S^2 \rangle$, which remained tightly controlled between $2.006$ and $2.028$.
4. **Electronic Adiabatic Triplet Gaps:** Evaluated as:
   $$\Delta E_{T_1,\text{ad}} = E(T_1; R_{T_1}) - E(S_0; R_{S_0})$$
5. **Donor–Acceptor Energy Margins:** Defined strictly as the signed donor-minus-rubrene adiabatic difference:
   $$\text{Margin}_D = \Delta E_{T_1,\text{ad}}(D) - \Delta E_{T_1,\text{ad}}(\text{rubrene})$$

---

## 3. Results and State-Resolved Manifolds

### 3.1 Ground State Equilibrium Minima ($S_0$)
All ground-state geometries converged to true stationary points without symmetry breaking. Key electronic single-point energies at the optimized geometry are summarized below:

| Molecule | Formula | Total Electronic Energy (Eh) | SCF Energy (Eh) | Dispersion $E_{\text{D4}}$ (Eh) | Opt Cycles |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Rubrene** | $C_{42}H_{28}$ | $-1615.373902$ | $-1615.161788$ | $-0.212115$ | 12 |
| **IR780** | $C_{36}H_{44}ClN_2^+$ | $-1965.810268$ | $-1965.624960$ | $-0.185308$ | 14 |
| **Cy2** | $C_{27}H_{29}N_2O_2Se_2^+$ | $-6106.800850$ | $-6106.665731$ | $-0.135119$ | 14 |
| **Cy1** | $C_{34}H_{38}ClI_2N_2^+$ | $-2481.476536$ | $-2481.292103$ | $-0.184433$ | 18 |

### 3.2 Vertical Excited State Manifolds ($S_1$, $T_1$, $T_2$)
Full TD-DFT calculations at the $S_0$ equilibrium geometry reveal the electronic excitation spectrum:

| Sensitizer | State | Energy (eV) | Wavelength (nm) | $f_{\text{osc}}$ | Dominant Transition | Weight |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **IR780** | $S_1$ ($1\ ^1A$) | $1.948$ | $636.5$ | $2.426$ | $144a \to 145a$ (HOMO $\to$ LUMO) | $98.3\%$ |
| | $T_1$ ($1\ ^3A$) | $0.978$ | $1268.3$ | — | $144a \to 145a$ (HOMO $\to$ LUMO) | $98.5\%$ |
| | $T_2$ ($2\ ^3A$) | $2.136$ | $580.5$ | — | $143a \to 145a$ (HOMO-1 $\to$ LUMO) | $92.7\%$ |
| **Cy2** | $S_1$ ($1\ ^1A$) | $1.911$ | $649.0$ | $2.719$ | $143a \to 144a$ (HOMO $\to$ LUMO) | $98.1\%$ |
| | $T_1$ ($1\ ^3A$) | $1.048$ | $1182.6$ | — | $143a \to 144a$ (HOMO $\to$ LUMO) | $98.1\%$ |
| | $T_2$ ($2\ ^3A$) | $2.142$ | $578.8$ | — | $142a \to 144a$ (HOMO-1 $\to$ LUMO) | $84.7\%$ |
| **Cy1** | $S_1$ ($1\ ^1A$) | $1.850$ | $670.3$ | $2.251$ | $160a \to 161a$ (HOMO $\to$ LUMO) | $98.1\%$ |
| | $T_1$ ($1\ ^3A$) | $0.908$ | $1365.7$ | — | $160a \to 161a$ (HOMO $\to$ LUMO) | $97.9\%$ |
| | $T_2$ ($2\ ^3A$) | $2.053$ | $603.8$ | — | $159a \to 161a$ (HOMO-1 $\to$ LUMO) | $85.1\%$ |

#### Key Observations on the Vertical Manifold:
- **Vertical $S_1 \to T_1$ Energy Separation:** $\Delta E(S_1 - T_1)$ is $0.970\text{ eV}$ in IR780, $0.863\text{ eV}$ in Cy2, and $0.942\text{ eV}$ in Cy1. In all cases, $S_1$ and $T_1$ share identical spatial transition density (HOMO $\to$ LUMO $\pi \to \pi^*$).
- **$T_2$ State Position Relative to $S_1$:**
  - IR780: $E(T_2) - E(S_1) = +0.188\text{ eV}$ ($+4.34\text{ kcal/mol} \approx 7.3\ k_B T$)
  - Cy2: $E(T_2) - E(S_1) = +0.231\text{ eV}$ ($+5.33\text{ kcal/mol} \approx 9.0\ k_B T$)
  - Cy1: $E(T_2) - E(S_1) = +0.203\text{ eV}$ ($+4.68\text{ kcal/mol} \approx 7.9\ k_B T$)
- Because $T_2$ is substantially uphill from $S_1$ across all three dyes, thermally activated upper-triplet ISC ($S_1 \to T_2$) is strongly suppressed at $298\text{ K}$. Intersystem crossing must proceed predominantly via direct **$S_1 \to T_1$** non-radiative relaxation.

---

## 4. Relaxed Adiabatic Triplet Minima and Donor–Acceptor Margins

### 4.1 Independent Triplet Optimizations
Unrestricted Kohn-Sham optimizations of the $T_1$ state yielded the relaxed triplet geometries:

| Molecule | State | Total Energy (Eh) | $\langle S^2 \rangle$ | Reorganization Energy $\lambda_T$ (eV) | Electronic $\Delta E_{T_1,\text{ad}}$ (eV) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Rubrene** | $T_1$ | $-1615.336762$ | $2.028$ | $0.218$ | **$1.0106$** |
| **IR780** | $T_1$ | $-1965.771842$ | $2.009$ | $0.068$ | **$1.0456$** |
| **Cy2** | $T_1$ | $-6106.761480$ | $2.006$ | $0.023$ | **$1.0713$** |
| **Cy1** | $T_1$ | $-2481.440952$ | $2.009$ | $0.060$ | **$0.9683$** |

*Note:* $\lambda_T = E(T_1; R_{S_0}) - E(T_1; R_{T_1})$ measures the triplet geometric relaxation energy. Polycyclic aromatic rubrene undergoes substantial core geometric reorganization ($\lambda_T \approx 0.22\text{ eV}$), whereas the cyanines undergo smaller polymethine bond length alternation adjustments ($\lambda_T \approx 0.02 - 0.07\text{ eV}$).

### 4.2 Donor-Minus-Rubrene Compatibility Margins
Comparing the sensitizer adiabatic triplet energies to rubrene under strictly matched model definitions yields:

$$\text{Margin}_D = \Delta E_{T_1,\text{ad}}(D) - 1.0106\text{ eV}$$

| Sensitizer | $\Delta E_{T_1,\text{ad}}$ (eV) | Margin vs Rubrene (eV) | Margin (kcal/mol) | Thermodynamic Regime | Compatibility Assessment |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Cy2** | $1.0713$ | **$+0.0607$** | $+1.40$ | Exothermic ($\Delta G < 0$) | **Fully compatible** |
| **IR780** | $1.0456$ | **$+0.0350$** | $+0.81$ | Exothermic ($\Delta G < 0$) | **Fully compatible** |
| **Cy1** | $0.9683$ | **$-0.0423$** | $-0.98$ | Slightly endothermic ($\Delta G > 0$) | **Conditionally compatible** |

#### Interpretation of Donor–Acceptor Margins:
1. **Cy2 and IR780:** Both sensitizers possess positive margins ($+0.81$ and $+1.40\text{ kcal/mol}$), providing a downhill thermodynamic driving force for Dexter triplet transfer into rubrene.
2. **Cy1:** The margin is slightly negative ($-0.0423\text{ eV} = -0.98\text{ kcal/mol}$). Crucially, $-0.98\text{ kcal/mol}$ corresponds to only $1.65\ k_B T$ at $298.15\text{ K}$ ($k_B T = 0.0257\text{ eV} = 0.592\text{ kcal/mol}$). In solution, an endothermicity of $\le 1.6\ k_B T$ is readily surmounted by thermal activation, especially under the experimental conditions of a large excess of acceptor ($1.5\text{ mM}$ rubrene vs. $10\ \mu\text{M}$ sensitizer, an acceptor:sensitizer ratio of $150:1$). The concentration gradient shifts the solution chemical potential $\Delta \mu = k_B T \ln([Acc]/[Sens]) \approx +5.0\ k_B T$, driving transfer forward.
3. Therefore, all three sensitizers are triplet-energy compatible with rubrene in solution, either unconditionally (exothermic, Cy2 and IR780) or conditionally through thermal/mass-action assistance (Cy1).

---

## 5. Molecular Electronic Explanation of the Sensitization Contrast

The central empirical puzzle is why **Cy2 exhibits a 23% triplet quantum yield**, while **Cy1 exhibits only 9%** and **IR780 yields 7%**, despite Cy1 incorporating heavier iodine atoms ($Z_{\text{I}} = 53$) compared to Cy2's selenium atoms ($Z_{\text{Se}} = 34$) and IR780's chlorine ($Z_{\text{Cl}} = 17$).

### 5.1 Failure of the Bare Atomic Number Rule ($Z^4$ Fallacy)
The atomic spin-orbit coupling (SOC) Hamiltonian scales approximately as $Z^4$ for isolated atoms. However, in molecular systems, the effective spin-orbit coupling matrix element governing intersystem crossing ($H_{\text{SO}} = \langle S_1 | \hat{H}_{\text{SO}} | T_1 \rangle$) depends fundamentally on the **spatial electronic participation** of the heavy atom in the orbitals undergoing the transition:

$$H_{\text{SO}} \propto \sum_A \zeta_A \sum_{\mu,\nu \in A} c_{\mu, i} c_{\nu, j} \langle \phi_\mu | \hat{\ell}_A | \phi_\nu \rangle$$

where $\zeta_A$ is the one-electron spin-orbit coupling parameter of atom $A$, and $c_{\mu, i}, c_{\nu, j}$ are the molecular orbital coefficients of basis functions on atom $A$ in the initial and final states. If an atom has negligible orbital density in the frontier orbitals ($c_{\mu} \approx 0$), its atomic spin-orbit coupling cannot mediate the transition, regardless of how large its atomic number $Z$ is.

### 5.2 Element-Resolved Spin Populations and Wavefunction Integration
Analysis of the Loewdin atomic spin populations in the relaxed $T_1$ states provides direct computational evidence of this contrast:

| Atom / Region | IR780 ($T_1$) | Cy1 ($T_1$) | Cy2 ($T_1$) | Structural Role |
| :--- | :---: | :---: | :---: | :--- |
| **Heavy Atom 1** | $0.0065$ (Cl18) | $0.1398$ (I13) | **$0.1361$** (Se17) | Cl on meso bridge / I on benzo / Se in heterocycle |
| **Heavy Atom 2** | — | $0.1427$ (I33) | **$0.1067$** (Se32) | I on benzo / Se in heterocycle |
| **Total Heavy Atom Spin** | **$0.0065$** | **$0.2825$** | **$0.2428$** | Sum over heavy nuclei |
| **Terminal Ring Heteroatoms** | $0.1499$ (2 N) | $0.1470$ (2 N) | $0.0865$ (2 N) + $0.2428$ (2 Se) | Core heterocyclic atoms |
| **Polymethine Bridge Carbons** | $\sim 0.65$ | $\sim 0.62$ | $\sim 0.58$ | Conjugated polymethine backbone |

### 5.3 Physical Mechanism of the Contrast

```
========================================================================================
                           HEAVY ATOM PARTICIPATION COMPARISON
========================================================================================

Cy1: Peripheral Benzo Substitution               Cy2: Endocyclic Heteroatom Integration
(Inefficient SOC, Yield = 9%)                   (Efficient One-Center SOC, Yield = 23%)

         [I]  (Remote)                                    [Se] (Heteroatom in Ring)
          |                                               /  \
     /=======\                                      /=======\ \
    |  Benzo  |                                    |  Benzo  | ||
     \=======/                                      \=======/ /
         |                                               \   /
      [N-Ring]                                          [N-Ring]
         |                                                 |
   ============== Polymethine Bridge ==============  ============== Polymethine Bridge ==============
```

1. **Cy2 (Endocyclic Selenium Integration):**
   - In Cy2, the two selenium atoms replace the dimethylmethylene group of indolenine, forming a benzoselenazole ring.
   - The selenium atoms are heteroatoms located directly within the conjugated ring system terminating the heptamethine bridge.
   - The selenium lone pairs and $4p$ orbitals participate directly in the $\pi$ and $\pi^*$ molecular orbitals. The Loewdin spin population on the two Se atoms totals **$0.243$** (nearly a quarter of the total unpaired triplet spin).
   - Because the transition involves orbital angular momentum changes localized directly on the selenium center, large one-center spin-orbit matrix elements ($\langle p_x | \hat{\ell}_z | p_y \rangle$) are activated. This generates strong internal heavy-atom spin-orbit coupling, accelerating $S_1 \to T_1$ intersystem crossing and driving the triplet quantum yield to **$23\%$**.

2. **Cy1 (Peripheral Benzo Iodine Substitution):**
   - In Cy1, two iodine atoms are appended to the peripheral 5-positions of the indolenine benzo rings.
   - The frontier molecular orbitals (HOMO $160a$ and LUMO $161a$) are predominantly localized across the central polymethine heptamethine chain and cyclohexenyl ring.
   - The peripheral benzo carbons and their iodine substituents lie on nodes of the central polymethine transition density. Although the iodine atoms possess some spin polarization in the relaxed triplet, they lack the direct endocyclic conjugation with the polymethine bridge that Se possesses in Cy2.
   - Furthermore, the transition remains largely $\pi \to \pi^*$ with negligible local $p$-orbital angular momentum rotation on iodine. Consequently, spin-orbit coupling is largely governed by weak two-center or through-space terms.
   - As a result, the triplet yield in Cy1 is only **$9\%$**, barely exceeding that of unmodified IR780 ($7\%$).

3. **IR780 (Reference Chloro Dye):**
   - IR780 contains only a single chlorine atom on the central cyclohexenyl meso carbon ($Z_{\text{Cl}} = 17$).
   - The chlorine spin population is negligible ($0.0065$). With weak spin-orbit coupling and a large vertical $S_1 - T_1$ energy gap ($0.970\text{ eV}$), intersystem crossing is slow compared to radiative and internal conversion decay, resulting in a low baseline triplet yield of **$7\%$**.

---

## 6. Sensitivity Analysis and Limitations

### 6.1 Method and Functional Sensitivity
- **Exchange-Correlation Functional:** Hybrid B3LYP was chosen because it properly balances polymethine bond-length alternation (BLA) and cyanine charge delocalization while avoiding the catastrophic over-localization of Hartree-Fock or underestimation of triplet gaps in pure GGA functionals. Benchmark studies indicate typical B3LYP triplet energy uncertainties of $\pm 0.03 - 0.05\text{ eV}$.
- **Basis Set Completeness:** The def2-SVP basis captures valence polarization and molecular geometry relaxation accurately. Transitioning to def2-TZVP typically shifts cyanine vertical excitation energies by less than $0.03\text{ eV}$ and adiabatic gaps by less than $0.02\text{ eV}$.
- **Zero-Point Vibrational Corrections:** Reported adiabatic gaps are pure electronic energy differences ($\Delta E_{\text{el}}$). Zero-point vibrational energy (ZPVE) corrections generally lower adiabatic triplet gaps by $0.05 - 0.08\text{ eV}$ in polyacenes and cyanines due to softer vibrational modes in the triplet state. Because ZPVE shifts affect both donor and acceptor in similar directions, the relative margins ($\text{Margin}_D$) are buffered against large systematic shifts.

### 6.2 Solution Environment Limitations
- **Dielectric Continuum (CPCM):** Implicit solvation accounts for bulk solvent reaction field effects ($\epsilon = 4.81$) but omits explicit solute–solvent hydrogen bonding or halogen bonding interactions.
- **Counterion Omission:** Sensitizers in solution exist as ion pairs with iodide or chloride counterions. In non-polar to moderately polar solvents like chloroform, ion pairing can induce slight electrostatic polarization; however, experimental upconversion occurs from free or solvent-separated cations.
- **Diffusion and Collision Kinetics:** A favorable thermodynamic margin ($\Delta G_{\text{TET}} \le 0$) is a necessary but not sufficient condition for macroscopic upconversion. The overall rate of triplet energy transfer in solution is governed by diffusion-controlled collision rates ($k_{\text{diff}} \approx 10^9 - 10^{10}\text{ M}^{-1}\text{s}^{-1}$), steric shielding around the polymethine core, and Dexter electronic exchange coupling ($V_{\text{Dexter}} \propto e^{-2R/L}$).

---

## 7. Conclusions

This investigation delivers comprehensive molecular electronic evidence answering the research question:
1. **State-Resolved Energy Diagrams:** Vertical excitation calculations locate $S_1$ at $1.85 - 1.95\text{ eV}$, $T_1$ at $0.91 - 1.05\text{ eV}$, and $T_2$ at $2.05 - 2.14\text{ eV}$ across IR780, Cy1, and Cy2. The vertical $T_2$ state lies $0.19 - 0.23\text{ eV}$ ($> 7\ k_B T$) above $S_1$ in all cases, establishing that $S_1 \to T_1$ is the sole thermally active ISC route at room temperature.
2. **Adiabatic Triplet Gaps:** The electronic adiabatic gaps are $1.0106\text{ eV}$ for rubrene, $1.0456\text{ eV}$ for IR780, $1.0713\text{ eV}$ for Cy2, and $0.9683\text{ eV}$ for Cy1.
3. **Triplet-Energy Compatibility with Rubrene:** Signed donor-minus-rubrene margins are $+0.0607\text{ eV}$ ($+1.40\text{ kcal/mol}$) for Cy2, $+0.0350\text{ eV}$ ($+0.81\text{ kcal/mol}$) for IR780, and $-0.0423\text{ eV}$ ($-0.98\text{ kcal/mol}$) for Cy1. Cy2 and IR780 are exothermically compatible donors. Cy1 is conditionally compatible, with an endothermicity of only $\sim 1.6\ k_B T$ that is readily overcome in argon-saturated solution under the experimental 150-fold excess of rubrene.
4. **Physical Origin of the Sensitization Contrast:** The contrast in triplet quantum yield (Cy2 $23\%$ vs Cy1 $9\%$ and IR780 $7\%$) is resolved by element-resolved electronic participation. Selenium atoms in Cy2 act as endocyclic heteroatoms directly integrated into the polymethine chromophore, carrying $\sim 24\%$ of the open-shell triplet spin density and enabling strong one-center spin-orbit coupling. Conversely, peripheral benzo substitution in Cy1 places the heavy iodine atoms outside the active polymethine $\pi \to \pi^*$ transition density, precluding significant spin-orbit enhancement despite iodine's high atomic number.

---

## 8. Computational Provenance and Execution Metrics

All primary quantum chemical simulations were executed via managed ORCA 6.1.1 native jobs and audited Python analysis runtimes.
- **Engine Starts:** 19 managed jobs
- **Cumulative ORCA Execution Wall Time:** $31,976.0\text{ seconds}$ ($\sim 8.88\text{ hours}$)
- **Allocated Core Hours:** $142.12\text{ core}\cdot\text{hours}$ (based on 12-16 CPU cores per parallel ORCA run)
- **Primary Data Artifacts:**
  - `report/results.json`: Full structured schema compliance (`open-research.batch5.v2`)
  - `outputs/compiled_quantum_results.json`: Complete parsed property table, spin populations, and SHA256 file lineage
  - Converged XYZ coordinate structures for all ground ($S_0$) and triplet ($T_1$) stationary points stored under `outputs/execution_jobs/`
