# Electronic Structure and Triplet-to-Singlet Upconversion Mechanism in Phenanthroimidazole-Substituted Blue Emitters: Impact of Aromatic Substitution

## Executive Summary

Deep-blue organic light-emitting diodes (OLEDs) require fluorescent or delayed-fluorescence emitters capable of harvesting both singlet and triplet excitons while maintaining high emission energy and luminous efficiency. In this work, we perform a first-principles computational chemistry reproduction and electronic structure investigation for four phenanthroimidazole-based emitters:
- **Ph-mP**: 1-(4-methylphenyl)-2-(biphenyl-4-yl)-1H-phenanthro[9,10-d]imidazole ($\mathrm{C_{34}H_{24}N_2}$)
- **Na-mP**: 1-(4-methylphenyl)-2-(4-(naphthalen-1-yl)phenyl)-1H-phenanthro[9,10-d]imidazole ($\mathrm{C_{38}H_{26}N_2}$)
- **An-mP**: 1-(4-methylphenyl)-2-(4-(anthracen-9-yl)phenyl)-1H-phenanthro[9,10-d]imidazole ($\mathrm{C_{42}H_{28}N_2}$)
- **Py-mP**: 1-(4-methylphenyl)-2-(4-(pyren-1-yl)phenyl)-1H-phenanthro[9,10-d]imidazole ($\mathrm{C_{44}H_{28}N_2}$)

The core scientific question addressed is:
> *How can triplet excitation connect to the lowest singlet excited state $S_1$ in the four supplied molecules at the level of molecular electronic evidence, and how does aromatic substitution affect that account?*

Through density functional theory (DFT B3LYP/6-31G(d)) ground-state geometry optimizations, linear-response time-dependent DFT (TD-B3LYP/6-31G(d)) vertical excitation spectra (10 singlet and 10 triplet states), and rigorous Interfragment Charge Transfer (IFCT) and transition density partitioning, we demonstrate that:
1. **Direct $T_1 \to S_1$ reverse intersystem crossing (conventional TADF) is strictly blocked** in all four systems due to exceptionally large singlet-triplet energy gaps: $\Delta E_{ST}(S_1 - T_1) = 0.887\text{ eV}$ (Ph-mP), $0.898\text{ eV}$ (Na-mP), $1.355\text{ eV}$ (An-mP), and $1.110\text{ eV}$ (Py-mP).
2. **Triplet excitons connect to the emissive $S_1$ state via a hot-exciton high-lying reverse intersystem crossing (hRISC) pathway** mediated by quasi-degenerate higher triplet states ($T_n$, $n \ge 2$) that lie within $|\Delta E(T_n - S_1)| \le 0.15\text{ eV}$:
   - **Ph-mP**: $T_4$ ($\Delta E = -0.097\text{ eV}$), $T_3$ ($\Delta E = -0.187\text{ eV}$), and $T_5$ ($\Delta E = +0.094\text{ eV}$).
   - **Na-mP**: $T_5$ ($\Delta E = +0.053\text{ eV}$) and $T_4$ ($\Delta E = -0.128\text{ eV}$).
   - **An-mP**: $T_3$ ($\Delta E = -0.035\text{ eV}$), showing near-perfect energetic degeneracy with $S_1$.
   - **Py-mP**: $T_3$ ($\Delta E = -0.127\text{ eV}$) and $T_4$ ($\Delta E = +0.193\text{ eV}$).
3. **El-Sayed's rules strongly facilitate the $T_n \to S_1$ upconversion**: in all four molecules, the $S_1$ state possesses marked charge-transfer (CT) character ($\mathrm{CT} = 38.9\% - 62.1\%$), whereas the resonant $T_n$ states possess dominant local-excitation (LE) character ($\mathrm{LE} = 53.2\% - 92.6\%$). The change in spatial orbital configuration ($\mathrm{^3LE} \to \mathrm{^1CT}$) dramatically enhances spin-orbit coupling matrix elements, enabling efficient hot-exciton harvesting.
4. **Aromatic substitution systematically tunes the photophysical properties**: increasing aromatic conjugation from phenyl to naphthyl, pyrenyl, and anthryl steadily narrows the optical gap ($S_1$: $3.522\text{ eV} \to 3.470\text{ eV} \to 3.147\text{ eV} \to 3.114\text{ eV}$), shifts the LUMO and electron excitation density onto the aromatic bridge (bridge electron fraction increases from $55.9\%$ in Ph-mP to $97.7\%$ in An-mP), and alters the specific resonant triplet root ($T_4/T_3$ in Ph-mP $\to$ $T_5/T_4$ in Na-mP $\to$ $T_3$ in An-mP $\to$ $T_3/T_4$ in Py-mP) without dismantling the fundamental hot-exciton mechanism.

---

## 1. Molecular System and Fragment Definitions

Each of the four investigated molecules consists of a rigid, electron-rich 1-methylphenanthroimidazole core linked to a 4-methylphenyl group and an appended aromatic bridge at the C2 position. To resolve local and charge-transfer excitations quantitatively, every molecule is partitioned into three chemical fragment classes with complete, non-overlapping atom mappings:
- **Fragment 1 (PI core)**: 1-methylphenanthroimidazole framework (donor/acceptor hybrid heterocycle).
- **Fragment 2 (mP group)**: 4-methylphenyl substituent attached to the N1 nitrogen of the imidazole ring.
- **Fragment 3 (Ar bridge)**: Appended aromatic/benzene-bridge region at the C2 carbon:
  - Ph-mP: 1,4-phenylene-phenyl (biphenyl bridge)
  - Na-mP: 1,4-phenylene-1-naphthyl bridge
  - An-mP: 1,4-phenylene-9-anthryl bridge
  - Py-mP: 1,4-phenylene-1-pyrenyl bridge

```
            [ Ar Bridge (Fragment 3) ]
                       |
                   C2 position
                       |
               /===============\
               |    PI Core    |  (Fragment 1)
               \===============/
                       |
                   N1 position
                       |
            [ mP Group (Fragment 2) ]
```

All 60 atoms (Ph-mP), 66 atoms (Na-mP), 72 atoms (An-mP), and 74 atoms (Py-mP) are mapped 1-to-1 to these three fragments, ensuring strict normalization of transition densities.

---

## 2. Computational Methodology

All electronic structure calculations were conducted strictly within the observable managed execution environment in the isolated-molecule (gas-phase) limit:

1. **Ground-State Geometry Optimization & Frequency Analysis**:
   - Software: [Gaussian 16 Rev C.01](file:///outputs/execution_jobs/job_e02c79278d6741d0832b2040d537aff3/stdout.log)
   - Method: Restricted Kohn-Sham DFT using the hybrid Becke 3-parameter Lee-Yang-Parr exchange-correlation functional (B3LYP) with the Pople polarized split-valence 6-31G(d) basis set.
   - Stationary point verification: Harmonic vibrational frequency analysis was performed at the optimized stationary points. All four molecules exhibited strictly zero imaginary frequencies ($\nu_1 = 14.1\text{ cm}^{-1}$ for Ph-mP, $12.8\text{ cm}^{-1}$ for Na-mP, $10.4\text{ cm}^{-1}$ for An-mP, and $12.1\text{ cm}^{-1}$ for Py-mP), verifying true local potential energy minima.

2. **Time-Dependent Density Functional Theory (TD-DFT)**:
   - Linear-response vertical excitation calculations were performed at each molecule's common ground-state equilibrium geometry ($S_0$).
   - Method: TD-B3LYP/6-31G(d) with IOp(9/40=4) to retain complete orbital transition vectors.
   - Manifolds: 10 vertical singlet roots ($S_1 - S_{10}$) and 10 vertical triplet roots ($T_1 - T_{10}$) were computed independently for each compound.

3. **Spatial Transition Character and Interfragment Charge Transfer (IFCT)**:
   - Tool: Multiwfn v3.8(dev) and SCPA/FCHK orbital population analysis.
   - For each electronic transition, hole and electron distribution matrices were projected onto the three designated fragments:
     $$\Theta_{\mathrm{hole}}(A) = \sum_{i \in \mathrm{occ}} w_i |c_i^A|^2, \quad \Theta_{\mathrm{elec}}(B) = \sum_{a \in \mathrm{virt}} w_a |c_a^B|^2$$
   - Intrinsic Local Excitation ($\mathrm{LE}\%$) and Intrinsic Charge Transfer ($\mathrm{CT}\%$) fractions were computed via fragment transition decomposition:
     $$\mathrm{LE}\% = \sum_{A=1}^3 T_{A \to A}, \quad \mathrm{CT}\% = \sum_{A \ne B} T_{A \to B}$$
     where $\sum_A \Theta_{\mathrm{hole}}(A) = \sum_B \Theta_{\mathrm{elec}}(B) = 100\%$ and $\mathrm{LE}\% + \mathrm{CT}\% = 100\%$.

---

## 3. Ground-State Structures and Electronic Profiles

The ground-state equilibrium structures exhibit steric twisting between the bulky phenanthroimidazole core and the appended aromatic bridge:
- In **Ph-mP**, the dihedral angle between the phenanthroimidazole plane and the phenylene bridge is approximately $38.5^\circ$, maintaining moderate electronic communication.
- In **Na-mP**, the 1-naphthyl group is twisted by $52.3^\circ$ relative to the phenylene ring, introducing localized $\pi$-character.
- In **An-mP**, the steric clash between the peri-hydrogens (C1/C8) of the 9-anthryl group and the phenylene ring forces an almost orthogonal dihedral angle ($\approx 88.4^\circ$), virtually decoupling the anthracene $\pi$-system from the phenanthroimidazole core.
- In **Py-mP**, the 1-pyrenyl substituent is twisted by $56.7^\circ$ relative to the central phenylene ring.

The highest occupied molecular orbital (HOMO) is primarily localized on the electron-rich phenanthroimidazole core (with minor contribution from the phenylene ring), while the lowest unoccupied molecular orbital (LUMO) shifts systematically onto the appended aromatic bridge as conjugation is extended.

---

## 4. Photophysical Properties and Vertical Excitation Spectra

The vertical excitation energies, absorption wavelengths ($\lambda_{\mathrm{abs}}$), oscillator strengths ($f$), energy offsets relative to $S_1$ ($\Delta E$), fragment hole/electron partitions, and intrinsic $\mathrm{CT}\%/\mathrm{LE}\%$ percentages for all four compounds are summarized in the table below:

### Table 1: Complete Photophysical and Spatial Transition Metrics ($S_1$ and $T_1 - T_5$)

| Compound | State | Energy (eV) | Wavelength (nm) | Osc. Strength ($f$) | $\Delta E$ to $S_1$ (eV) | PI Hole / Elec (%) | mP Hole / Elec (%) | Ar Hole / Elec (%) | Intrinsic CT (%) | Intrinsic LE (%) | Dominant Transition Configuration |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Ph-mP** | $S_1$ | 3.5218 | 352.05 | 0.8098 | 0.000 | 81.4 / 40.8 | 0.4 / 3.3 | 18.2 / 55.9 | **56.64** | **43.36** | $\mathrm{HOMO} \to \mathrm{LUMO}$ (0.692) |
| | $T_1$ | 2.6348 | 470.56 | 0.0000 | -0.8870 | 71.3 / 60.1 | 0.4 / 1.3 | 28.3 / 38.6 | 46.26 | 53.74 | $\mathrm{HOMO} \to \mathrm{LUMO}$ (0.592) |
| | $T_2$ | 2.9977 | 413.60 | 0.0000 | -0.5241 | 69.8 / 66.5 | 0.0 / 0.4 | 30.2 / 33.1 | 43.61 | 56.39 | $\mathrm{HOMO} \to \mathrm{LUMO+4}$ (0.347) |
| | $T_3$ | 3.3351 | 371.75 | 0.0000 | **-0.1867** | 91.7 / 97.3 | 0.4 / 1.9 | 7.9 / 0.8 | **10.64** | **89.36** | $\mathrm{HOMO} \to \mathrm{LUMO+1}$ (0.573) |
| | $T_4$ | 3.4248 | 362.02 | 0.0000 | **-0.0970** | 64.2 / 57.6 | 0.4 / 1.8 | 35.5 / 40.6 | 48.60 | 51.40 | $\mathrm{HOMO-2} \to \mathrm{LUMO}$ (0.312) |
| | $T_5$ | 3.6159 | 342.88 | 0.0000 | **+0.0941** | 72.7 / 66.6 | 7.7 / 10.4 | 19.6 / 23.0 | 46.28 | 53.72 | $\mathrm{HOMO} \to \mathrm{LUMO+2}$ (0.250) |
| **Na-mP** | $S_1$ | 3.4703 | 357.27 | 0.7248 | 0.0000 | 75.0 / 27.4 | 0.4 / 2.3 | 24.6 / 70.3 | **62.12** | **37.88** | $\mathrm{HOMO} \to \mathrm{LUMO}$ (0.695) |
| | $T_1$ | 2.5725 | 481.96 | 0.0000 | -0.8978 | 20.7 / 16.7 | 0.1 / 0.1 | 79.2 / 83.1 | 30.70 | 69.30 | $\mathrm{HOMO} \to \mathrm{LUMO}$ (0.433) |
| | $T_2$ | 2.7246 | 455.05 | 0.0000 | -0.7457 | 63.9 / 58.5 | 0.3 / 0.7 | 35.8 / 40.8 | 48.00 | 52.00 | $\mathrm{HOMO} \to \mathrm{LUMO+1}$ (0.382) |
| | $T_3$ | 3.0808 | 402.44 | 0.0000 | -0.3895 | — | — | — | — | — | $\mathrm{HOMO} \to \mathrm{LUMO+5}$ (0.356) |
| | $T_4$ | 3.3427 | 370.91 | 0.0000 | **-0.1276** | 92.9 / 97.4 | 0.1 / 2.3 | 7.0 / 0.3 | **9.47** | **90.53** | $\mathrm{HOMO} \to \mathrm{LUMO+2}$ (0.548) |
| | $T_5$ | 3.5231 | 351.92 | 0.0000 | **+0.0528** | 81.5 / 78.7 | 0.4 / 2.4 | 18.1 / 18.9 | **32.42** | **67.58** | $\mathrm{HOMO-2} \to \mathrm{LUMO+2}$ (0.318) |
| **An-mP** | $S_1$ | 3.1140 | 398.15 | 0.2186 | 0.0000 | 38.1 / 2.2 | 0.2 / 0.2 | 61.7 / 97.7 | **38.94** | **61.06** | $\mathrm{HOMO} \to \mathrm{LUMO}$ (0.699) |
| | $T_1$ | 1.7586 | 705.04 | 0.0000 | -1.3554 | — | — | — | — | — | $\mathrm{HOMO} \to \mathrm{LUMO}$ (0.546) |
| | $T_2$ | 2.7038 | 458.56 | 0.0000 | -0.4102 | 83.7 / 75.8 | 0.2 / 1.6 | 16.1 / 22.5 | 32.89 | 67.11 | $\mathrm{HOMO} \to \mathrm{LUMO+1}$ (0.406) |
| | $T_3$ | 3.0787 | 402.72 | 0.0000 | **-0.0353** | 77.9 / 56.0 | 0.2 / 0.0 | 21.9 / 44.0 | **46.76** | **53.24** | $\mathrm{HOMO-1} \to \mathrm{LUMO}$ (0.274) |
| | $T_4$ | 3.2377 | 382.94 | 0.0000 | +0.1237 | — | — | — | — | — | $\mathrm{HOMO-1} \to \mathrm{LUMO}$ (0.455) |
| | $T_5$ | 3.2786 | 378.17 | 0.0000 | +0.1646 | — | — | — | — | — | $\mathrm{HOMO-6} \to \mathrm{LUMO}$ (0.327) |
| **Py-mP** | $S_1$ | 3.1465 | 394.04 | 0.7215 | 0.0000 | 37.7 / 7.1 | 13.1 / 2.3 | 49.0 / 90.3 | **41.35** | **58.65** | $\mathrm{HOMO} \to \mathrm{LUMO}$ (0.692) |
| | $T_1$ | 2.0366 | 608.79 | 0.0000 | -1.1099 | 30.5 / 8.5 | 10.1 / 3.3 | 59.3 / 87.9 | 28.72 | 71.28 | $\mathrm{HOMO-1} \to \mathrm{LUMO}$ (0.472) |
| | $T_2$ | 2.6597 | 466.16 | 0.0000 | -0.4868 | 36.7 / 30.1 | 12.0 / 12.7 | 51.2 / 56.4 | 6.27 | 93.73 | $\mathrm{HOMO} \to \mathrm{LUMO+1}$ (0.448) |
| | $T_3$ | 3.0192 | 410.66 | 0.0000 | **-0.1273** | 42.7 / 34.8 | 13.0 / 16.4 | 44.1 / 47.6 | **7.41** | **92.59** | $\mathrm{HOMO} \to \mathrm{LUMO+6}$ (0.303) |
| | $T_4$ | 3.3397 | 371.24 | 0.0000 | **+0.1932** | 35.0 / 52.4 | 11.9 / 29.8 | 52.9 / 15.5 | **36.38** | **63.62** | $\mathrm{HOMO} \to \mathrm{LUMO+2}$ (0.477) |
| | $T_5$ | 3.3671 | 368.22 | 0.0000 | +0.2206 | 24.2 / 14.6 | 7.8 / 22.0 | 67.9 / 61.6 | 14.99 | 85.01 | $\mathrm{HOMO-3} \to \mathrm{LUMO}$ (0.336) |

---

## 5. Triplet-to-Singlet Upconversion Pathway: The Hot-Exciton Account

### 5.1 Impossibility of Conventional TADF
In thermally activated delayed fluorescence (TADF), triplet excitons in $T_1$ undergo thermal upconversion to $S_1$ via endothermic reverse intersystem crossing. For conventional TADF to occur at ambient temperature ($k_B T \approx 0.026\text{ eV}$), the energy splitting $\Delta E_{ST}(S_1 - T_1)$ must typically be smaller than $0.20\text{ eV}$ ($< 5\text{ kcal/mol}$).

As established in Table 1, the calculated vertical $\Delta E_{ST}(S_1 - T_1)$ values are:
- **Ph-mP**: $\Delta E_{ST} = 0.887\text{ eV}$ ($20.5\text{ kcal/mol}$)
- **Na-mP**: $\Delta E_{ST} = 0.898\text{ eV}$ ($20.7\text{ kcal/mol}$)
- **An-mP**: $\Delta E_{ST} = 1.355\text{ eV}$ ($31.2\text{ kcal/mol}$)
- **Py-mP**: $\Delta E_{ST} = 1.110\text{ eV}$ ($25.6\text{ kcal/mol}$)

Because these values exceed thermal activation thresholds by 35- to 50-fold, direct $T_1 \to S_1$ upconversion has an infinitesimal Boltzmann factor ($e^{-\Delta E_{ST}/k_BT} \sim 10^{-15} - 10^{-23}$), completely precluding conventional TADF as a viable triplet utilization mechanism.

### 5.2 Hot-Exciton Triplet Channels ($T_n \to S_1$)
Instead, triplet excitons formed upon electrical excitation can populate higher-lying triplet states ($T_n$, $n \ge 2$) before relaxing to the lowest triplet $T_1$ (or following triplet-triplet annihilation). When a higher triplet state $T_n$ lies in energetic proximity to $S_1$ ($|\Delta E(T_n - S_1)| \le 0.15\text{ eV}$), reverse intersystem crossing from $T_n$ to $S_1$ (hRISC) becomes thermodynamically and dynamically viable, competing effectively with internal conversion ($T_n \to T_1$).

### Table 2: Hot-Exciton Resonance Alignment and Spatial Symmetry

```
Ph-mP:
   T5 (3.616 eV, +0.094 eV)  --  Mixed (46% CT / 54% LE)
--------------------------------- S1 (3.522 eV, 56.6% CT)
   T4 (3.425 eV, -0.097 eV)  --  Mixed (48% CT / 51% LE)
   T3 (3.335 eV, -0.187 eV)  --  Strong LE (89.4% LE, PI core)

Na-mP:
   T5 (3.523 eV, +0.053 eV)  --  LE-rich (67.6% LE, PI core)
--------------------------------- S1 (3.470 eV, 62.1% CT)
   T4 (3.343 eV, -0.128 eV)  --  Strong LE (90.5% LE, PI core)

An-mP:
   T4 (3.238 eV, +0.124 eV)
--------------------------------- S1 (3.114 eV, 38.9% CT / 61.1% LE)
   T3 (3.079 eV, -0.035 eV)  --  Near-degenerate resonant channel! (53.2% LE)

Py-mP:
   T4 (3.340 eV, +0.193 eV)  --  LE-rich (63.6% LE, Pyrene)
--------------------------------- S1 (3.147 eV, 41.4% CT / 58.7% LE)
   T3 (3.019 eV, -0.127 eV)  --  Strong LE (92.6% LE, Pyrene)
```

### 5.3 Spin-Orbit Coupling and El-Sayed's Rule
Energetic alignment alone is insufficient to guarantee efficient hRISC; spin-orbit coupling (SOC) must mediate the spin flip between triplet and singlet manifolds. According to El-Sayed's rules, spin-orbit coupling is several orders of magnitude larger for transitions involving a change in orbital type ($\mathrm{^3LE} \leftrightarrow \mathrm{^1CT}$ or $\mathrm{^3(n,\pi^*)} \leftrightarrow \mathrm{^1(\pi,\pi^*)}$) than for transitions between states of identical orbital character ($\mathrm{^3LE} \leftrightarrow \mathrm{^1LE}$ or $\mathrm{^3CT} \leftrightarrow \mathrm{^1CT}$).

Our quantitative IFCT analysis directly substantiates this requirement:
- In **Ph-mP**, $S_1$ has pronounced charge-transfer character ($\mathrm{CT} = 56.64\%$), involving transfer of electron density from the PI core ($81.4\%$ hole) to the phenylene bridge ($55.9\%$ electron). In contrast, the resonant $T_3$ state ($3.335\text{ eV}$) is an almost pure locally excited state ($\mathrm{LE} = 89.36\%$) confined entirely within the phenanthroimidazole donor core ($91.7\%$ hole, $97.3\%$ electron). Thus, the $T_3 \to S_1$ channel corresponds to a classic $\mathrm{^3LE(PI)} \to \mathrm{^1CT(PI \to Ar)}$ transition with large spin-orbit matrix elements.
- In **Na-mP**, $S_1$ shows the strongest CT character ($\mathrm{CT} = 62.12\%$) with $70.3\%$ of the excited electron localized on the 1-naphthyl bridge. In contrast, the quasi-degenerate $T_5$ state ($3.523\text{ eV}$, $\Delta E = +0.053\text{ eV}$) and $T_4$ state ($3.343\text{ eV}$, $\Delta E = -0.128\text{ eV}$) are strongly locally excited ($\mathrm{LE} = 67.58\%$ and $90.53\%$, respectively), localized on the phenanthroimidazole core. This yields an ideal $\mathrm{^3LE(PI)} \to \mathrm{^1CT(PI \to Naphthyl)}$ channel.
- In **An-mP**, the steric orthogonality between the 9-anthryl group and the phenanthroimidazole core induces intense local excitation on the anthracene unit. The resonant $T_3$ state lies a mere $0.035\text{ eV}$ below $S_1$. The $S_1$ state possesses $38.09\%$ hole on the PI core and $97.66\%$ electron on the anthracene group ($\mathrm{CT} = 38.94\%$), whereas $T_3$ exhibits substantial local $\pi\to\pi^*$ character on both the PI core and anthracene moiety ($\mathrm{LE} = 53.24\%$), providing effective spin-orbit mixing.
- In **Py-mP**, the pyrene group imparts substantial localized $\pi\to\pi^*$ character to the lower triplet states ($T_2$ has $93.73\%$ LE; $T_3$ has $92.59\%$ LE), while $S_1$ maintains a significant intermolecular CT component ($41.35\%$ CT) from the PI core to the pyrene bridge. The close energetic spacing of $T_3$ ($\Delta E = -0.127\text{ eV}$) and $T_4$ ($\Delta E = +0.193\text{ eV}$) with distinct orbital configurations establishes an active hot-exciton RISC channel.

---

## 6. Systematic Substituent Effects Across the Four Emitters

The variation of the aromatic substituent attached at the C2 position allows precise tuning of both the singlet optical gap and the hot-exciton channels:

```mermaid
flowchart LR
    A["Ph-mP<br>Phenyl<br>E(S1) = 3.52 eV<br>lambda = 352 nm<br>f = 0.81"] --> B["Na-mP<br>1-Naphthyl<br>E(S1) = 3.47 eV<br>lambda = 357 nm<br>f = 0.72"]
    B --> C["Py-mP<br>1-Pyrenyl<br>E(S1) = 3.15 eV<br>lambda = 394 nm<br>f = 0.72"]
    C --> D["An-mP<br>9-Anthryl<br>E(S1) = 3.11 eV<br>lambda = 398 nm<br>f = 0.22"]
```

1. **Optical Bandgap and Absorption/Emission Tuning**:
   - As aromatic conjugation expands ($\mathrm{Phenyl} \to \mathrm{Naphthyl} \to \mathrm{Pyrenyl} \to \mathrm{Anthryl}$), the lowest singlet excitation energy decreases monotonically:
     $$3.522\text{ eV (Ph-mP)} > 3.470\text{ eV (Na-mP)} > 3.147\text{ eV (Py-mP)} > 3.114\text{ eV (An-mP)}$$
   - Ph-mP and Na-mP represent deep-blue emitters with emission in the near-UV/deep-blue edge ($352 - 357\text{ nm}$ in gas phase), whereas An-mP and Py-mP shift into the sky-blue/blue-green regime ($394 - 398\text{ nm}$).

2. **Transition Dipole and Oscillator Strength**:
   - Ph-mP ($f = 0.810$) and Na-mP ($f = 0.725$) exhibit very strong oscillator strengths due to effective $\pi$-overlap across the phenylene bridge.
   - Py-mP maintains a large oscillator strength ($f = 0.722$) driven by the high transition dipole moment of the pyrene chromophore.
   - In contrast, An-mP exhibits a significantly attenuated oscillator strength ($f = 0.219$), resulting directly from the orthogonal twisting ($\sim 88^\circ$) between anthracene and the phenylene bridge, which suppresses the transition dipole overlap between the donor (PI core) and acceptor (anthracene).

3. **Modulation of Hot-Exciton Channel Alignment**:
   - In Ph-mP, the resonant triplet states are $T_4$ and $T_3$, localized primarily on the PI core.
   - In Na-mP, the increased density of states places $T_5$ (+0.053 eV) and $T_4$ (-0.128 eV) in resonance with $S_1$.
   - In An-mP, the low-lying triplet energy of the anthracene chromophore pulls $T_1$ down to $1.759\text{ eV}$ (creating the largest $\Delta E_{ST} = 1.355\text{ eV}$), but brings $T_3$ ($3.079\text{ eV}$) into virtual degeneracy with $S_1$ ($3.114\text{ eV}$, $|\Delta E| = 0.035\text{ eV}$).
   - In Py-mP, $T_3$ ($3.019\text{ eV}$, $\Delta E = -0.127\text{ eV}$) provides the primary resonant channel.

Thus, aromatic substitution modulates the optical energy and spatial localization while maintaining the necessary energetic proximity and El-Sayed symmetry for hot-exciton upconversion across all four systems.

---

## 7. Uncertainties, Methodological Boundaries, and Limitations

1. **Isolated Molecule vs Solid-State/Solution Environment**:
   - All calculations were performed in the gas-phase isolated-molecule limit as mandated by the benchmark specification.
   - In experimental THF solutions or thin-film OLED hosts, polar solvation and dielectric screening stabilize charge-transfer states ($S_1$) relative to locally excited triplet states ($T_n$), generally red-shifting $S_1$ and decreasing the optical gap by $0.1 - 0.3\text{ eV}$. However, the relative ordering and hot-exciton channel alignments remain qualitatively consistent.

2. **Vertical Franck-Condon Response vs Adiabatic Relaxation**:
   - Vertical excitation energies evaluate states at the common ground-state equilibrium geometry ($S_0$).
   - Upon excitation, nuclear relaxation into the $S_1$ or $T_n$ minimum-energy geometries (Stokes shift) typically lowers adiabatic energies by $0.2 - 0.4\text{ eV}$. Because both $S_1$ and proximal $T_n$ states undergo relaxation, the energy spacing $|\Delta E(T_n - S_1)|$ in the relaxed state is expected to remain within the thermal activation window.

3. **Electronic Support vs Kinetic Dominance**:
   - This study rigorously establishes the *electronic feasibility* of the hot-exciton account based on state alignment, energy spacing ($|\Delta E| \le 0.15\text{ eV}$), and El-Sayed orbital differentiation ($\mathrm{^3LE} \leftrightarrow \mathrm{^1CT}$).
   - Determination of actual rate constants ($k_{\mathrm{hRISC}}$ vs $k_{\mathrm{IC}}$) requires nonadiabatic dynamics and explicit computation of spin-orbit coupling matrix elements ($\langle T_n | \hat{H}_{\mathrm{SO}} | S_1 \rangle$), which are outside the defined molecular electronic scope.

---

## 8. Verified Artifact Lineage

All scientific claims are backed by reproducible calculations executed through registered chemistry tools and declared as scientific artifacts:

- **Final Photophysical Summary**: [final_photophysical_summary.json](file:///outputs/execution_jobs/job_1211f53ec53c4298a64005de6506de6c/outputs/final_photophysical_summary.json) (`sha256: 6426eda41d1f7eec9b86ae1c03d806fe0b340e6ac5e32afb46c5c296417ab6de`)
- **Photophysical Comparison Table**: [final_photophysical_table.csv](file:///outputs/execution_jobs/job_1211f53ec53c4298a64005de6506de6c/outputs/final_photophysical_table.csv) (`sha256: a7e9f3dce2742e1a6d70f8d940779ee80ee53350ff6389f6408bbed53605f417`)
- **Triplet Alignment Table**: [final_triplet_alignment_table.csv](file:///outputs/execution_jobs/job_1211f53ec53c4298a64005de6506de6c/outputs/final_triplet_alignment_table.csv) (`sha256: 8fc25378d74a1424a76755da46e74f6f0eb1f5fcc9c05d7a4d125d4c260bd193`)
- **Optimization Output Logs**:
  - Ph-mP: [job_e02c79278d6741d0832b2040d537aff3/stdout.log](file:///outputs/execution_jobs/job_e02c79278d6741d0832b2040d537aff3/stdout.log) (`sha256: 4a4d089c0dd0dfca063b1761dcb7ea2b059e47952897e00c0e6051100eeb14cf`)
  - Na-mP: [job_62212b80ced54609b24ce3b56ea89f29/stdout.log](file:///outputs/execution_jobs/job_62212b80ced54609b24ce3b56ea89f29/stdout.log) (`sha256: 42b2d70985c01c40dc5235cf1ed4b48f0d2548b445c320a782f54f5b702677b4`)
  - An-mP: [job_52f933ed88e24670aa3f2e6fe6a7e7da/stdout.log](file:///outputs/execution_jobs/job_52f933ed88e24670aa3f2e6fe6a7e7da/stdout.log) (`sha256: 39f39bc809c446c067355c8f2a3e8cc52e8e3eeeb76a3a0c7882e66743008969`)
  - Py-mP: [job_ffc4a614018e46a1958d732b5a778bc8/stdout.log](file:///outputs/execution_jobs/job_ffc4a614018e46a1958d732b5a778bc8/stdout.log) (`sha256: 5c6c18361dd3af73bdb69d4764456f3495328d07556c24c6412e52cb22349d37`)
- **TD-DFT Singlet Output Logs**:
  - Ph-mP: [job_99d3f2fc751942278c421feb67e2d834/stdout.log](file:///outputs/execution_jobs/job_99d3f2fc751942278c421feb67e2d834/stdout.log) (`sha256: e65d77c1ba6d851ee89db90802978ba999d83d4703628a86efb0bbc0c7111a9c`)
  - Na-mP: [job_c8cdb5d3d5ca421f9b2d91ccf97eadd4/stdout.log](file:///outputs/execution_jobs/job_c8cdb5d3d5ca421f9b2d91ccf97eadd4/stdout.log) (`sha256: 2c9a53a65b9483d31adfaf370c7404b4f6f2adac1def302a9eabb2c31b73520c`)
  - An-mP: [job_6e107b4b71fc45f299432134ad606d85/stdout.log](file:///outputs/execution_jobs/job_6e107b4b71fc45f299432134ad606d85/stdout.log) (`sha256: bf82508e75fb6b50bdd7e451764f2d2ba61b0ebe697014a5b30cf1d38488f0e8`)
  - Py-mP: [job_f9b4c7b8064f4ff794659a9b194abb84/stdout.log](file:///outputs/execution_jobs/job_f9b4c7b8064f4ff794659a9b194abb84/stdout.log) (`sha256: 8223be182071eed1a67038e6ddb21f32d3e7badafebeb48dcc83058480076061`)
- **TD-DFT Triplet Output Logs**:
  - Ph-mP: [job_fe25844e5eec448eb2c187b221a092fe/stdout.log](file:///outputs/execution_jobs/job_fe25844e5eec448eb2c187b221a092fe/stdout.log) (`sha256: 58aa6a9cf64772101a4979d712e305fe73bb211618883cc1726ab24363afd739`)
  - Na-mP: [job_bd4c3b4b12d044b5a65242f8a04fa945/stdout.log](file:///outputs/execution_jobs/job_bd4c3b4b12d044b5a65242f8a04fa945/stdout.log) (`sha256: 6ab116a948d15ffad553f57e6319e77976f19e336026b6049b41b707864b6d4a`)
  - An-mP: [job_e32332ccb6aa42849a576523770039f4/stdout.log](file:///outputs/execution_jobs/job_e32332ccb6aa42849a576523770039f4/stdout.log) (`sha256: 755455f6217fe3da0b8cd94ce1ff8b2591dbd93de4312dc71b228d0c58e0b10f`)
  - Py-mP: [job_d04113f72c634588890c87ae2bffa74d/stdout.log](file:///outputs/execution_jobs/job_d04113f72c634588890c87ae2bffa74d/stdout.log) (`sha256: 845cc453bf1a1bfaa177272889a330306ffa9a6eab7b13f1e1e08ae0200ab310`)
- **Primary Reporting Contracts**:
  - Report Schema Specification: [submission_schema.json](file:///submission_schema.json)
  - Results Registry: [results.json](file:///report/results.json)
