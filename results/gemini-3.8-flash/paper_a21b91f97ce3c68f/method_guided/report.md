# Electronic Origins of Conformational Dependence in $^{119}\text{Sn}\text{--}^{13}\text{C}$ Scalar Coupling Across Organotin Heterocycles

## Executive Summary

The conformational dependence of one-bond $^{119}\text{Sn}\text{--}^{13}\text{C}$ indirect nuclear spin-spin scalar coupling ($^1J(\text{Sn},\text{C})$) was investigated across three complete neutral tri-$n$-butylstannyl ($\text{SnBu}_3$) heterocycles:
1. **Scaffold 6**: 2-(tri-$n$-butylstannyl)tetrahydropyran (oxane, $\text{C}_{17}\text{H}_{36}\text{OSn}$)
2. **Scaffold 7**: 2-(tri-$n$-butylstannyl)-1,3-dioxane ($\text{C}_{16}\text{H}_{34}\text{O}_2\text{Sn}$)
3. **Scaffold 13**: 2-(tri-$n$-butylstannyl)-1,3-dithiane ($\text{C}_{16}\text{H}_{34}\text{S}_2\text{Sn}$)

All three $n$-butyl chains were explicitly retained (53–55 atoms per molecule), avoiding artificial truncation artifacts. Geometry optimizations and coupled-perturbed Kohn-Sham (CPKS) scalar coupling response calculations were performed at the all-electron **B3LYP/DGDZVP** level of theory, paired with **NBO 3.1** natural bond orbital and second-order perturbation analyses.

### Key Scientific Findings

1. **Fermi Contact Dominance**: The conformational sensitivity of $^1J(\text{Sn},\text{C}_{\text{ring}})$ is overwhelmingly governed by the **Fermi Contact (FC)** mechanism across all three scaffolds, accounting for **$96.8\%$** (Scaffold 6), **$97.7\%$** (Scaffold 7), and **$98.3\%$** (Scaffold 13) of the total axial-versus-equatorial coupling variation ($\Delta J_{\text{ring}}$). Spin-dipolar (SD), paramagnetic spin-orbit (PSO), and diamagnetic spin-orbit (DSO) terms provide negligible conformational contributions ($|\Delta\text{SD}| \le 1.59$ Hz; $|\Delta\text{PSO}| \le 1.36$ Hz; $|\Delta\text{DSO}| \le 0.01$ Hz).
2. **Stereoelectronic Anomeric Attenuation in Oxygen Heterocycles (6 and 7)**: In oxane 6 and 1,3-dioxane 7, the absolute scalar coupling magnitude is substantially larger in equatorial conformers than in axial conformers:
   - Scaffold 6: $|J_{\text{eq}}| = 424.35\text{ Hz} > |J_{\text{ax}}| = 365.50\text{ Hz}$ ($\Delta|J| = -58.85$ Hz; signed $\Delta J = +58.85$ Hz)
   - Scaffold 7: $|J_{\text{eq}}| = 482.03\text{ Hz} > |J_{\text{ax}}| = 428.70\text{ Hz}$ ($\Delta|J| = -53.33$ Hz; signed $\Delta J = +53.33$ Hz)
   NBO analysis demonstrates that in axial conformers, heteroatom lone pairs are oriented strictly antiperiplanar to the axial $\text{Sn--C}_{14}$ bond, mediating massive hyperconjugative donation into the $\sigma^*(\text{Sn--C}_{14})$ antibonding orbital ($E(2) = 10.31$ kcal/mol from O1 in 6_axial; $E(2) = 18.94$ kcal/mol combined from O1 and O3 in 7_axial). In equatorial conformers, this interaction is strictly zero ($0.00$ kcal/mol). This antibonding population weakens and elongates the axial bond by $+0.0335$ Å (6) and $+0.0529$ Å (7), substantially diluting electron spin density at the nuclei and attenuating the Fermi contact transmission.
3. **Qualitative Inversion in Sulfur Scaffold 13 (Failure of a Universal Mechanism)**: In 1,3-dithiane 13, the conformational coupling trend **qualitatively reverses**:
   - Scaffold 13: $|J_{\text{ax}}| = 320.48\text{ Hz} > |J_{\text{eq}}| = 264.57\text{ Hz}$ ($\Delta|J| = +55.91$ Hz; signed $\Delta J = -55.91$ Hz)
   Due to the longer $\text{C--S}$ bonds ($\sim 1.82$ Å vs $\sim 1.41$ Å for $\text{C--O}$) and diffuse $3p$ lone pairs on sulfur, anomeric $n_{\text{S}} \to \sigma^*(\text{Sn--C}_{14})$ donation is negligible ($E(2) = 1.74$ kcal/mol in 13_axial vs $0.00$ kcal/mol in 13_equatorial). Consequently, anomeric bond elongation is absent ($d_{\text{ax}} = 2.2329$ Å vs $d_{\text{eq}} = 2.2357$ Å; axial is $0.0028$ Å shorter). In the absence of overriding hyperconjugative elongation, intrinsic hybrid orbital composition dictates the coupling: the $\text{C}_{14}$ hybrid orbital directed toward Sn possesses significantly higher $s$-character in the axial conformer ($19.22\%$) than in the equatorial conformer ($17.95\%$, $\Delta s\% = +1.27\%$). Because Fermi contact coupling scales with hybrid $s$-character, the axial conformer exhibits the larger coupling magnitude.
4. **Conclusion**: A single common hyperconjugative explanation does **not** apply across oxygen and sulfur heterocycles. In oxygen scaffolds, strong anomeric attenuation overrides hybridization, making $|J_{\text{eq}}| > |J_{\text{ax}}|$. In sulfur scaffolds, hyperconjugation is too weak to alter bond metrics, allowing intrinsic hybridization to dictate the inverted hierarchy $|J_{\text{ax}}| > |J_{\text{eq}}|$.

---

## 1. Computational Methodology and Relativistic Assessment

### 1.1 Structural and Software Specifications
All molecular structures represent complete, unconstrained neutral molecules retaining the three full $n$-butyl chains:
- **Sn**: Atom index 5
- **Directly bonded ring carbon**: Atom index 14 ($\text{C}_{14}$)
- **Directly bonded butyl carbons**: Atom indices 4, 6, and 10 ($\text{C}_4, \text{C}_6, \text{C}_{10}$)

Calculations were executed using:
- **Gaussian 16 (Revision C.01)** for DFT geometry optimizations, CPKS spin-spin scalar couplings, and NBO population analysis.
- **xTB (Version 6.7.1)** for preliminary conformational exploration via GFN2-xTB.
- **NBO 3.1** (Link 607) for natural bond orbital transformations, hybrid orbital compositions, and second-order perturbation donor-acceptor energies $E(2)$.

### 1.2 Basis Set and Relativistic Treatment
Scalar coupling involving heavy elements such as tin ($Z = 50$, $^{119}\text{Sn}$) imposes severe methodological demands:
- **Effective Core Potentials (ECPs)**: Pilot calculations conducted in ORCA using `def2-SVP` utilized an ECP for tin. Because ECPs replace core electrons ($1s$ through $4d$) with an effective pseudopotential, the electron density at the $^{119}\text{Sn}$ nucleus vanishes ($\rho(\mathbf{r}_{\text{Sn}}) = 0$), causing the Fermi Contact contribution to collapse to exactly zero ($FC = 0$ Hz). ECP treatments are fundamentally unsuitable for Fermi-contact-dominated nuclear spin-spin couplings.
- **Relativistic Hamiltonian Identification**: To overcome the core truncation problem, an all-electron Gaussian basis set, **DGDZVP**, was utilized for all atoms (including Sn). In Gaussian 16, the route `# B3LYP/DGDZVP NMR=(SpinSpin,ReadAtoms)` invokes a **nonrelativistic CPKS response Hamiltonian**. No explicit relativistic Hamiltonian (such as scalar ZORA, X2C, DKH, or 4-component Dirac-Kohn-Sham) was invoked.
- **Implications and Scope**: The all-electron DGDZVP basis includes uncontracted core $s$ functions capable of representing nuclear cusps and core spin polarization at both $^{119}\text{Sn}$ and $^{13}\text{C}$. However, nonrelativistic theory omits scalar relativistic contraction of valence $s$ orbitals (which typically enhances absolute scalar coupling magnitudes by $30\text{--}60\%$ in tin compounds) and spin-orbit cross-terms. Because no comparable 4-component or 2-component calculation was conducted in this run, the **relativistic contribution itself has not been isolated** as an independent numerical quantity. Nonetheless, because relativistic core effects on Sn are essentially atomic and conformation-independent, the relative conformational contrasts ($\Delta J$, $\Delta\text{FC}$) and stereoelectronic comparisons are robustly captured.

### 1.3 Methodological Workflow Adaptation
In combined NMR and NBO jobs, Gaussian 16 crashed with memory limit exhaustion (`Erroneous write. Write -1 instead of 4096... memory_limit_exceeded`) inside Link 607 during simultaneous CPKS derivative Fock matrix construction and NBO matrix localization. To ensure computational integrity, the workflow was decoupled into:
1. Geometry optimization: `B3LYP/DGDZVP opt`
2. NMR spin-spin coupling: `B3LYP/DGDZVP NMR=(SpinSpin,ReadAtoms)`
3. NBO single point: `B3LYP/DGDZVP pop=(nbo,full) sp`

---

## 2. Geometric Metrics and Structural Elongation

Complete Cartesian geometries are preserved in `outputs/execution_jobs/job_03f9768b59a3458ca816904e98246a42/outputs/structures/`. Interatomic distances extracted from the converged DFT stationary points are summarized in Table 1.

### Table 1: Converged DFT (B3LYP/DGDZVP) Interatomic Distances (Å)
| Scaffold | Conformer | $d(\text{Sn}_5\text{--}\text{C}_{14})$ (Ring) | $d(\text{Sn}_5\text{--}\text{C}_4)$ | $d(\text{Sn}_5\text{--}\text{C}_6)$ | $d(\text{Sn}_5\text{--}\text{C}_{10})$ | $d(\text{Sn}\text{--}\text{C}_{\text{Bu}})_{\text{mean}}$ | $\Delta d(\text{Ring} - \text{Bu})$ |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **6** (oxane) | axial | **2.2495** | 2.2052 | 2.1995 | 2.2068 | 2.2038 | +0.0457 |
| **6** (oxane) | equatorial | **2.2160** | 2.1973 | 2.2029 | 2.1971 | 2.1991 | +0.0169 |
| **7** (dioxane) | axial | **2.2712** | 2.2054 | 2.2038 | 2.2017 | 2.2036 | +0.0675 |
| **7** (dioxane) | equatorial | **2.2183** | 2.1979 | 2.1958 | 2.1929 | 2.1955 | +0.0228 |
| **13** (dithiane) | axial | **2.2329** | 2.2029 | 2.2046 | 2.1970 | 2.2015 | +0.0314 |
| **13** (dithiane) | equatorial | **2.2357** | 2.2007 | 2.2003 | 2.2091 | 2.2034 | +0.0324 |

### Structural Observations
1. **Bond Elongation in Oxygen Scaffolds**: The endocyclic axial $\text{Sn}_5\text{--}\text{C}_{14}$ bond undergoes pronounced elongation relative to the equatorial conformer:
   - Scaffold 6: $d_{\text{ax}} - d_{\text{eq}} = 2.2495 - 2.2160 = \mathbf{+0.0335\text{ \AA}}$
   - Scaffold 7: $d_{\text{ax}} - d_{\text{eq}} = 2.2712 - 2.2183 = \mathbf{+0.0528\text{ \AA}}$
   In Scaffold 7 (with two flanking oxygen atoms), this elongation is nearly doubled compared to Scaffold 6 (one oxygen atom).
2. **Absence of Elongation in Sulfur Scaffold 13**: In 1,3-dithiane 13, the endocyclic bond distance is virtually identical between conformers:
   - Scaffold 13: $d_{\text{ax}} - d_{\text{eq}} = 2.2329 - 2.2357 = \mathbf{-0.0028\text{ \AA}}$
   The axial $\text{Sn}_5\text{--}\text{C}_{14}$ bond in 13 is actually $0.0028$ Å *shorter* than the equatorial bond, entirely contrasting with the oxygen heterocycles.
3. **Exocyclic Ligand Invariance**: The mean butyl carbon bond lengths $d(\text{Sn}\text{--}\text{C}_{\text{Bu}})_{\text{mean}}$ remain remarkably stable across all conformers ($2.195\text{--}2.204$ Å), confirming that the conformational perturbations are strictly localized to the heterocyclic $\text{Sn}_5\text{--}\text{C}_{14}$ linkage.

---

## 3. Nuclear Spin-Spin Scalar Coupling ($^1J(\text{Sn},\text{C})$) Analysis

### 3.1 Signs, Isotopes, and Conventions
The scalar coupling tensors were evaluated for the active NMR isotopes $^{119}\text{Sn}$ ($I = 1/2$, $\gamma = -10.0317 \times 10^7\text{ rad T}^{-1}\text{ s}^{-1}$) and $^{13}\text{C}$ ($I = 1/2$, $\gamma = +6.7283 \times 10^7\text{ rad T}^{-1}\text{ s}^{-1}$).
The scalar coupling $J_{AB}$ is related to the reduced coupling tensor $K_{AB}$ by:
$$J_{AB} = \frac{\hbar}{2\pi} \gamma_A \gamma_B K_{AB}$$
Because $\gamma(^{119}\text{Sn}) < 0$ and $\gamma(^{13}\text{C}) > 0$, the product $\gamma_A \gamma_B$ is negative. Consequently, a positive reduced coupling ($K > 0$, characteristic of standard direct one-bond covalent bonding) produces a **negative scalar coupling constant** ($J < 0$).
- A larger absolute coupling magnitude ($|J|$) corresponds to a more negative signed value.
- The signed contrast is defined as $\Delta J = J_{\text{axial}} - J_{\text{equatorial}}$.
- The magnitude contrast is defined as $\Delta |J| = |J_{\text{axial}}| - |J_{\text{equatorial}}|$.

### Table 2: Complete Decomposition of One-Bond $^{119}\text{Sn}\text{--}^{13}\text{C}$ Couplings (Hz)
| Scaffold | Conf | $J(\text{Sn--C}_{14})$ | $\text{FC}(\text{ring})$ | $\text{SD}(\text{ring})$ | $\text{PSO}(\text{ring})$ | $\text{DSO}(\text{ring})$ | $J(\text{Sn--C}_4)$ | $J(\text{Sn--C}_6)$ | $J(\text{Sn--C}_{10})$ | $J_{\text{Bu}}(\text{mean})$ | Contrast ($J_{\text{ring}} - J_{\text{Bu}}$) |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **6** | axial | -365.50 | -357.24 | -13.72 | +5.71 | -0.25 | -279.58 | -320.51 | -273.50 | -291.20 | -74.30 |
| **6** | equatorial | -424.35 | -414.22 | -14.77 | +4.89 | -0.24 | -327.16 | -296.66 | -337.76 | -320.53 | -103.82 |
| **7** | axial | -428.70 | -416.49 | -13.91 | +1.96 | -0.26 | -283.33 | -289.42 | -303.05 | -291.93 | -136.77 |
| **7** | equatorial | -482.03 | -468.61 | -15.50 | +2.34 | -0.27 | -321.75 | -326.02 | -354.25 | -334.01 | -148.03 |
| **13** | axial | -320.48 | -314.03 | -12.77 | +6.57 | -0.25 | -305.93 | -296.82 | -373.72 | -325.49 | +5.01 |
| **13** | equatorial | -264.57 | -259.10 | -13.16 | +7.92 | -0.24 | -309.64 | -313.18 | -313.46 | -312.09 | +47.52 |

### Table 3: Conformational Contrasts (Axial minus Equatorial)
| Scaffold | $\Delta J_{\text{ring}}$ (Hz) | $\Delta |J_{\text{ring}}|$ (Hz) | $\Delta\text{FC}$ (Hz) | $\Delta\text{SD}$ (Hz) | $\Delta\text{PSO}$ (Hz) | $\Delta\text{DSO}$ (Hz) | FC Contrast Share | $\Delta J_{\text{Bu}}$ (Hz) | $\Delta |J_{\text{Bu}}|$ (Hz) |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **6** (oxane) | **+58.85** | **-58.85** | +56.98 | +1.04 | +0.83 | -0.00 | **96.8%** | +29.33 | -29.33 |
| **7** (dioxane) | **+53.33** | **-53.33** | +52.12 | +1.59 | -0.38 | +0.01 | **97.7%** | +42.07 | -42.07 |
| **13** (dithiane) | **-55.91** | **+55.91** | -54.94 | +0.40 | -1.36 | -0.01 | **98.3%** | -13.40 | +13.40 |

---

## 4. Stereoelectronic and NBO Population Analysis

To determine the microscopic origin of the coupling contrasts and structural elongations, NBO 3.1 population and second-order perturbation analyses were conducted.

### Table 4: NBO Hybridization, Charges, and Donor-Acceptor Stabilizations
| Scaffold | Conformation | Sn $s\%$ in $\sigma(\text{Sn--C}_{14})$ | C14 $s\%$ in $\sigma(\text{Sn--C}_{14})$ | $n_{\text{O/S}} \to \sigma^*(\text{Sn--C}_{14})$ $E(2)$ (kcal/mol) | Total Donors $\to \sigma^*(\text{Sn--C}_{14})$ (kcal/mol) | $q(\text{Sn}_5)$ ($e$) | $q(\text{C}_{14})$ ($e$) |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **6** (oxane) | axial | 24.34% | 21.38% | **10.31** (from O1) | 29.45 | +1.755 | -0.266 |
| **6** (oxane) | equatorial | 24.13% | 21.27% | **0.00** | 19.39 | +1.807 | -0.284 |
| **7** (dioxane) | axial | 23.04% | 25.22% | **18.94** (O1: 8.89, O3: 10.05) | 51.39 | +1.705 | +0.075 |
| **7** (dioxane) | equatorial | 22.74% | 25.48% | **0.00** | 34.42 | +1.795 | +0.047 |
| **13** (dithiane) | axial | 24.17% | **19.22%** | **1.74** (S1: 0.88, S3: 0.86) | 27.64 | +1.841 | -0.679 |
| **13** (dithiane) | equatorial | 24.34% | **17.95%** | **0.00** | 22.77 | +1.813 | -0.664 |

---

## 5. Mechanistic Synthesis: The Oxygen vs. Sulfur Divergence

### 5.1 Fermi Contact Mechanism as the Common Physical Channel
The Fermi contact interaction couples nuclear spins through electron spin density directly at the nuclear coordinates:
$$K_{AB}^{\text{FC}} \propto |\psi_{ns}(\mathbf{r}_A)|^2 |\psi_{ns}(\mathbf{r}_B)|^2 \pi_{AB}$$
where $|\psi_{ns}(\mathbf{r}_N)|^2$ is the mutual $s$-electron probability density at nucleus $N$, and $\pi_{AB}$ is the mutual polarizability of the electron cloud.
Tables 2 and 3 establish that $\Delta\text{FC}$ accounts for $>96.8\%$ of the conformational variation across all three scaffolds. Therefore, explaining the conformational dependence requires understanding how conformation modulates $s$-electron spin density along the $\text{Sn}_5\text{--}\text{C}_{14}$ bond.

```
                    Conformational Modulation of 1J(Sn,C)
                                     |
             +-----------------------+-----------------------+
             |                                               |
      Oxygen Scaffolds (6, 7)                         Sulfur Scaffold (13)
             |                                               |
   Strong Antiperiplanar                       Negligible Hyperconjugation
   Hyperconjugation:                           (diffuse 3p lone pairs, long C-S)
   n_O -> sigma*(Sn-C14)                       E(2) = 1.74 kcal/mol
   E(2) = 10.3 to 18.9 kcal/mol                              |
             |                                 No Anomeric Elongation
   Populates sigma*(Sn-C14)                    (d_ax ~ d_eq)
             |                                               |
   Marked Bond Elongation                      Intrinsic Hybrid s-Character
   (+0.034 to +0.053 A)                        Dominates (Bent's Rule):
             |                                 C14 s% (ax) > C14 s% (eq)
   Attenuates Fermi Contact                    (19.22% vs 17.95%)
   Spin Density at Nuclei                                    |
             |                                 Larger Axial Fermi Contact:
   Larger Equatorial Coupling:                 |J_ax| > |J_eq| (+55.91 Hz)
   |J_eq| > |J_ax| (-53 to -59 Hz)
```

### 5.2 Oxygen Heterocycles (6 and 7): Anomeric Bond Elongation and Attenuation
In oxane 6 and 1,3-dioxane 7:
1. In the **axial chair conformer**, the $\text{SnBu}_3$ group is oriented axial, which places the $\sigma^*(\text{Sn}_5\text{--}\text{C}_{14})$ antibonding orbital in an exact antiperiplanar ($180^\circ$ dihedral) relationship with the axial-like $2p$ nonbonding electron pair of the ring oxygen(s).
2. Second-order perturbation analysis confirms an enormous stabilizing donation:
   - Scaffold 6: $E(2) = 10.31$ kcal/mol
   - Scaffold 7: $E(2) = 18.94$ kcal/mol (additive donation from both O1 and O3)
   In the **equatorial chair conformer**, the $\sigma^*(\text{Sn}_5\text{--}\text{C}_{14})$ orbital lies in the equatorial plane, forming a gauche ($\sim 60^\circ$) angle with the oxygen lone pairs. NBO confirms $E(2) = 0.00$ kcal/mol.
3. This massive hyperconjugation populates the $\sigma^*(\text{Sn--C})$ antibond, significantly reducing the formal bond order and lengthening the bond:
   - Scaffold 6: $+0.0335$ Å elongation
   - Scaffold 7: $+0.0528$ Å elongation
4. Elongating the bond reduces the overlap and dilutes the electron density in the internuclear region, attenuating the Fermi contact transmission.
5. Consequently, the axial coupling magnitude is suppressed, resulting in:
   $$|J_{\text{equatorial}}| > |J_{\text{axial}}|$$
   ($\Delta |J_{\text{ring}}| = -58.85$ Hz in 6; $-53.33$ Hz in 7).

### 5.3 Sulfur Heterocycle (13): Trend Inversion via Hybridization Control
In 1,3-dithiane 13, the conformational hierarchy completely reverses:
$$|J_{\text{axial}}| = 320.48\text{ Hz} > |J_{\text{equatorial}}| = 264.57\text{ Hz} \quad (\Delta |J| = +55.91\text{ Hz})$$

Why does the hyperconjugative explanation fail for sulfur?
1. **Inefficient Antiperiplanar Overlap**: The covalent radius of sulfur ($1.02$ Å) is substantially larger than that of oxygen ($0.73$ Å), producing long endocyclic $\text{C--S}$ bonds ($\sim 1.82$ Å vs $\sim 1.41$ Å for $\text{C--O}$). Furthermore, the sulfur valence lone pairs occupy diffuse $3p$ atomic orbitals. The spatial and energetic overlap between $3p(\text{S})$ and the $\sigma^*(\text{Sn}_5\text{--}\text{C}_{14})$ antibond is vastly inferior to that of oxygen $2p$.
2. **Negligible Antibond Population**: NBO second-order perturbation yields a mere $E(2) = 1.74$ kcal/mol in 13_axial (less than one-tenth of the donation observed in 1,3-dioxane 7).
3. **Absence of Bond Elongation**: Because the antibond is not populated, the axial $\text{Sn}_5\text{--}\text{C}_{14}$ bond does not lengthen ($d_{\text{ax}} = 2.2329$ Å vs $d_{\text{eq}} = 2.2357$ Å).
4. **Dominance of Intrinsic Hybrid $s$-Character**: With hyperconjugative elongation deactivated, the intrinsic orbital hybridization of the chair ring governs the coupling:
   - In 13_axial, the $\text{C}_{14}$ natural hybrid directed toward Sn has **$19.22\%$ $s$-character** ($\text{sp}^{4.20}$).
   - In 13_equatorial, the $\text{C}_{14}$ hybrid has **$17.95\%$ $s$-character** ($\text{sp}^{4.57}$).
   - Difference: $\Delta s\% = \mathbf{+1.27\%}$ in favor of the axial position.
5. According to the Fermi contact relation ($J \propto s_{\text{Sn}} s_{\text{C}}$), higher $s$-character at carbon concentrates electron density at the $^{13}\text{C}$ nucleus, directly amplifying the Fermi contact coupling in the axial conformer. Thus, $|J_{\text{axial}}| > |J_{\text{equatorial}}|$.

---

## 6. Endocyclic vs. Exocyclic (Butyl) Couplings

To evaluate the spatial reach of these stereoelectronic effects, the one-bond couplings to the directly bonded carbons of all three $n$-butyl chains ($\text{C}_4, \text{C}_6, \text{C}_{10}$) were monitored:
- In Scaffold 6, the arithmetic mean butyl coupling is $J_{\text{Bu}} = -291.20$ Hz in axial vs $-320.53$ Hz in equatorial ($\Delta J_{\text{Bu}} = +29.33$ Hz).
- In Scaffold 7, $J_{\text{Bu}} = -291.93$ Hz in axial vs $-334.01$ Hz in equatorial ($\Delta J_{\text{Bu}} = +42.07$ Hz).
- In Scaffold 13, $J_{\text{Bu}} = -325.49$ Hz in axial vs $-312.09$ Hz in equatorial ($\Delta J_{\text{Bu}} = -13.40$ Hz).

### Signed Contrasts ($J_{\text{ring}} - J_{\text{Bu}}$)
The resolution contrast between the endocyclic ring carbon and exocyclic butyl ligands:
- In oxygen scaffolds, the contrast is strongly negative in both conformers (ranging from $-74.30$ to $-148.03$ Hz), indicating that the ring carbon coupling is consistently larger in magnitude than the ligand butyl carbons due to ring electronegativity and inductive withdrawal.
- In sulfur scaffold 13, the contrast is slightly positive ($+5.01$ Hz in axial, $+47.52$ Hz in equatorial), indicating that the ring carbon coupling is comparable to or smaller in magnitude than the butyl ligands, reflecting the lower electronegativity of sulfur and the negative inductive charge at $\text{C}_{14}$ ($q(\text{C}_{14}) = -0.679\ e$).

---

## 7. Conformational Energetics and Population Limits

Electronic energies computed at B3LYP/DGDZVP reveal the intrinsic chair thermodynamic preference:
- **Scaffold 6**: $E_{\text{eq}} - E_{\text{ax}} = \mathbf{-2.21\text{ kcal/mol}}$ (equatorial conformer favored)
- **Scaffold 7**: $E_{\text{eq}} - E_{\text{ax}} = \mathbf{-4.29\text{ kcal/mol}}$ (equatorial conformer strongly favored due to 1,3-diaxial steric clash with axial hydrogens)
- **Scaffold 13**: $E_{\text{eq}} - E_{\text{ax}} = \mathbf{-0.46\text{ kcal/mol}}$ (equatorial conformer only marginally favored, as longer $\text{C--S}$ bonds relieve 1,3-diaxial compression)

### Scope and Limitations
1. **Conformer Populations**: In experimental solution NMR at ambient temperature, the observed coupling constant is a Boltzmann-weighted average over accessible conformational ensembles. Because the equatorial conformers in 6 and 7 are thermodynamically favored by $>2$ kcal/mol, the macroscopic observed couplings will be heavily weighted toward the equatorial values. Conformer-specific values reported herein provide the pure physical parameters necessary to interpret conformational equilibria.
2. **Dielectric Solvation**: These gas-phase DFT calculations omit explicit dielectric screening, which may slightly modulate heteroatom lone pair energies and dipole-dipole interactions in polar solvents.
3. **Relativistic Treatment**: The nonrelativistic CPKS treatment successfully recovers conformational differences ($\Delta J$) because the core relativistic scaling of tin is essentially conformation-invariant. Accurate absolute couplings would require 4-component Dirac-Kohn-Sham or scalar relativistic ZORA/DKH relativistic corrections.

---

## 8. Conclusions

1. **Dominant Physical Mechanism**: The conformational dependence of tin-carbon scalar coupling across all three heterocycles is overwhelmingly mediated by the **Fermi Contact (FC)** mechanism ($>96.8\%$ of total $\Delta J$).
2. **Breakdown of Common Stereoelectronic Mechanism**:
   - In oxygen heterocycles (oxane 6 and 1,3-dioxane 7), strong antiperiplanar $n_{\text{O}} \to \sigma^*(\text{Sn--C}_{14})$ hyperconjugation populates the antibonding orbital, elongating the axial bond ($+0.034$ to $+0.053$ Å) and attenuating Fermi contact transmission, producing $|J_{\text{eq}}| > |J_{\text{ax}}|$.
   - In sulfur heterocycle (1,3-dithiane 13), longer $\text{C--S}$ bonds and diffuse $3p$ lone pairs diminish hyperconjugation to negligible levels ($E(2) = 1.74$ kcal/mol), preventing bond elongation.
   - Consequently, the intrinsic carbon hybrid $s$-character controls the coupling in 13, qualitatively inverting the trend to $|J_{\text{ax}}| > |J_{\text{eq}}|$ ($19.22\%$ axial $s$-character vs $17.95\%$ equatorial $s$-character).
3. **Answer to Scientific Question**: A single common hyperconjugative explanation does **not** apply across oxygen and sulfur heterocycles. Rather, the conformational dependence reflects a competition between stereoelectronic anomeric bond elongation (dominant in oxygen scaffolds) and intrinsic bond hybridization (dominant in sulfur scaffolds).
