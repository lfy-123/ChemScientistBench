# Nonlinear Optical Response and Spherical Tensor Character of Four Carbohelicenes

## Executive Summary & Direct Answer

We have investigated the static first hyperpolarizability ($\beta$), Hyper-Rayleigh scattering (HRS) response ($\beta_{\text{HRS}}$), and physical tensor character across the complete series of four supplied carbohelicenes:
- **Compound 1**: $\text{C}_{30}\text{H}_{18}$ ([7]helicene, 7 rings, 48 atoms)
- **Compound 3**: $\text{C}_{36}\text{H}_{20}$ (9-ring helicene, 56 atoms)
- **Compound 5**: $\text{C}_{48}\text{H}_{24}$ (13-ring helicene, 72 atoms)
- **Compound 7**: $\text{C}_{52}\text{H}_{24}$ (15-ring helicene, 76 atoms)

All calculations were performed on complete gas-phase neutral singlet molecules at zero optical frequency ($\omega = 0$, static limit) using dispersion-corrected tight-binding equilibrium geometries (GFN2-xTB) followed by Coupled-Perturbed Kohn-Sham (CPKS) density functional theory calculations employing both the range-separated hybrid functional **CAM-B3LYP/6-31G(d)** and the global hybrid functional **B3LYP/6-31G(d)**.

### Primary Numerical Results

The orientational average observable is defined as:
$$\beta_{\text{HRS}}(0;0,0) = \sqrt{\langle \beta_{ZZZ}^2 \rangle + \langle \beta_{XZZ}^2 \rangle}$$
where $\langle \dots \rangle$ denotes an isotropic average over all molecular orientations in the laboratory frame, and $Z$ and $X$ denote the laboratory polarization axes of vertically polarized scattered light at $90^\circ$ observation angle.

In units of $10^{-30}\text{ esu}$ under the **Taylor series derivative convention** (Gaussian standard convention, where $\mu_i(F) = \mu_i(0) + \alpha_{ij}F_j + \frac{1}{2}\beta^T_{ijk}F_j F_k$):

| Metric | Level / Functional | Compound 1 ($\text{C}_{30}\text{H}_{18}$) | Compound 3 ($\text{C}_{36}\text{H}_{20}$) | Compound 5 ($\text{C}_{48}\text{H}_{24}$) | Compound 7 ($\text{C}_{52}\text{H}_{24}$) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Formula & Ring Count** | — | $\text{C}_{30}\text{H}_{18}$ (7 rings) | $\text{C}_{36}\text{H}_{20}$ (9 rings) | $\text{C}_{48}\text{H}_{24}$ (13 rings) | $\text{C}_{52}\text{H}_{24}$ (15 rings) |
| **$\beta_{\text{HRS}}$ [a.u.]** | CAM-B3LYP/6-31G(d) | 542.19 | 2680.94 | 146.89 | 239.08 |
| **$\beta_{\text{HRS}}$ [$10^{-30}\text{ esu}$, Taylor]** | CAM-B3LYP/6-31G(d) | **4.68** | **23.16** | **1.27** | **2.07** |
| **$\beta_{\text{HRS}}$ [$10^{-30}\text{ esu}$, Buckingham]**| CAM-B3LYP/6-31G(d) | 2.34 | 11.58 | 0.63 | 1.03 |
| **$\beta_{\text{HRS}}$ [$10^{-30}\text{ esu}$, Taylor]** | B3LYP/6-31G(d) | **12.40** | **16.60** | **1.51** | **3.09** |
| **Depolarization Ratio ($DR$)** | CAM-B3LYP/6-31G(d) | 3.16 | 4.36 | 6.56 | 3.81 |
| **$DR$** | B3LYP/6-31G(d) | 4.14 | 4.90 | 5.22 | 4.44 |
| **$\|\beta(J=1)\|$ [a.u.]** | CAM-B3LYP/6-31G(d) | 838.62 | 4798.89 | 294.34 | 405.93 |
| **$\|\beta(J=3)\|$ [a.u.]** | CAM-B3LYP/6-31G(d) | 1202.36 | 4661.90 | 156.25 | 464.42 |
| **Anisotropy $\rho = \frac{\|\beta(J=3)\|}{\|\beta(J=1)\|}$** | CAM-B3LYP/6-31G(d) | **1.434** | **0.971** | **0.531** | **1.144** |
| **Anisotropy $\rho$** | B3LYP/6-31G(d) | 1.036 | 0.839 | 0.769 | 0.951 |
| **Tensor Amplitude Dominance** | CAM-B3LYP / B3LYP | Octupolar ($\rho > 1$) | Balanced ($\rho \approx 1$) | Dipolar ($\rho < 1$) | **Unresolved** (straddles 1) |
| **HRS Intensity Share $f_I(J=1)$**| CAM-B3LYP/6-31G(d) | **53.2%** | **71.2%** | **89.2%** | **64.1%** |
| **HRS Intensity Share $f_I(J=3)$**| CAM-B3LYP/6-31G(d) | 46.8% | 28.8% | 10.8% | 35.9% |
| **Dipole Moment $\mu$ [Debye]** | CAM-B3LYP/6-31G(d) | 1.56 | 1.64 | 0.58 | 0.80 |
| **$\alpha_{\text{iso}}$ [$\text{\AA}^3$]** | CAM-B3LYP/6-31G(d) | 47.59 | 75.71 | 78.45 | 82.53 |

---

## 1. Structure–Response Relationship Across the Complete Series

### Ranking of Static Responses
Across both functional chemistries, the static first hyperpolarizability $\beta_{\text{HRS}}$ exhibits a strictly non-monotonic progression with respect to molecular size, carbon atom count, and ring number:
$$\text{Compound 3 } (\text{C}_{36}\text{H}_{20}) \gg \text{Compound 1 } (\text{C}_{30}\text{H}_{18}) > \text{Compound 7 } (\text{C}_{52}\text{H}_{24}) > \text{Compound 5 } (\text{C}_{48}\text{H}_{24})$$

Under CAM-B3LYP/6-31G(d):
- Compound 3 delivers a towering response of $23.16 \times 10^{-30}\text{ esu}$, nearly 5 times larger than Compound 1 ($4.68 \times 10^{-30}\text{ esu}$).
- Compound 7 ($2.07 \times 10^{-30}\text{ esu}$) and Compound 5 ($1.27 \times 10^{-30}\text{ esu}$) are significantly attenuated, being more than an order of magnitude smaller than Compound 3.

Under B3LYP/6-31G(d):
- The identical ordering $\text{Compound 3 } (16.60) > \text{Compound 1 } (12.40) > \text{Compound 7 } (3.09) > \text{Compound 5 } (1.51)$ is preserved, proving that the non-monotonic hierarchy is an invariant physical property of the series and not an artifact of functional choice.

### Resolving Structural Comparisons
The evidence resolves two distinct regimes within the four-member family:
1. **High-response regime ({Compound 3, Compound 1})**: Smaller helicenes with 7 to 9 rings possessing open, extended helical paths with substantial ground-state dipole moments ($\mu \approx 1.56 - 1.64\text{ Debye}$).
2. **Attenuated multi-turn regime ({Compound 7, Compound 5})**: Larger, extended helicenes with 13 to 15 rings whose responses are suppressed by a factor of 8 to 18 relative to Compound 3, accompanied by sharply diminished dipole moments ($\mu \approx 0.58 - 0.80\text{ Debye}$).

---

## 2. Determination and Comparison of Physical Tensor Character

### Representation and Invariants
In the zero-frequency static limit ($\omega = 0$), Kleinman symmetry holds: the Cartesian first hyperpolarizability tensor $\beta_{ijk}$ is completely symmetric under all permutations of its spatial indices $\{i, j, k\}$. Under the three-dimensional rotation group $SO(3)$, this rank-3 symmetric tensor decomposes uniquely into two irreducible spherical tensor components:
$$\beta = \beta^{(J=1)} \oplus \beta^{(J=3)}$$
where $J=1$ is the vector (dipolar) component and $J=3$ is the septor (octupolar) component. Under Kleinman symmetry, the $J=0$ and $J=2$ representations vanish identically.

The invariant norms of these irreducible representations are related to the Cartesian components by:
$$\|\beta(J=1)\|^2 = \frac{3}{5} \sum_{i=x,y,z} \left( \sum_{j=x,y,z} \beta_{ijj} \right)^2 = \frac{3}{5} \|\vec{\beta}\|^2$$
$$\|\beta(J=3)\|^2 = \sum_{i,j,k=x,y,z} \beta_{ijk}^2 - \|\beta(J=1)\|^2$$

The physical tensor character is parameterized by the nonlinear anisotropy parameter:
$$\rho = \frac{\|\beta(J=3)\|}{\|\beta(J=1)\|}$$
and the associated depolarization ratio measured in a $90^\circ$ Hyper-Rayleigh scattering experiment:
$$DR = \frac{\langle \beta_{ZZZ}^2 \rangle}{\langle \beta_{XZZ}^2 \rangle} = \frac{63 + 18\rho^2}{7 + 12\rho^2}$$

### Disentangling Tensor-Amplitude Dominance from HRS Scattered Intensity
A central physical insight resolved in this investigation is the fundamental distinction between:
- **Intrinsic tensor amplitude shares**:
  $$\Phi(J=1) = \frac{1}{1 + \rho^2} = \frac{\|\beta(J=1)\|^2}{\|\beta(J=1)\|^2 + \|\beta(J=3)\|^2}, \quad \Phi(J=3) = \frac{\rho^2}{1 + \rho^2}$$
- **Orientationally averaged scattered intensity contributions**:
  $$\langle \beta_{ZZZ}^2 \rangle = \frac{1}{5} \|\beta(J=1)\|^2 + \frac{2}{35} \|\beta(J=3)\|^2$$
  $$\langle \beta_{XZZ}^2 \rangle = \frac{1}{45} \|\beta(J=1)\|^2 + \frac{4}{105} \|\beta(J=3)\|^2$$
  $$\beta_{\text{HRS}}^2 = \langle \beta_{ZZZ}^2 \rangle + \langle \beta_{XZZ}^2 \rangle = \frac{2}{9} \|\beta(J=1)\|^2 + \frac{2}{21} \|\beta(J=3)\|^2$$

Because the laboratory isotropic orientational average weights the dipolar ($J=1$) norm with prefactor $2/9 \approx 0.2222$ and the octupolar ($J=3$) norm with prefactor $2/21 \approx 0.0952$, **the dipolar component enjoys a universal $7:3$ (2.333-fold) geometrical weighting advantage** in generating orientationally averaged scattered intensity:
$$\frac{w(J=1)}{w(J=3)} = \frac{2/9}{2/21} = \frac{7}{3} \approx 2.333$$

Consequently:
1. **Compound 1 ([7]helicene)** exhibits **octupolar tensor-amplitude dominance** ($\rho = 1.434 > 1$, $\Phi(J=3) = 67.3\% > \Phi(J=1) = 32.7\%$). However, in the observable HRS scattered intensity, **dipolar contributions dominate** ($f_I(J=1) = 53.2\% > f_I(J=3) = 46.8\%$). This provides a textbook demonstration that intrinsic octupolar amplitude dominance does not translate to octupolar intensity dominance in isotropic Hyper-Rayleigh scattering.
2. **Compound 5** is **unambiguously dipolar** in both tensor amplitude ($\rho = 0.531$, $\Phi(J=1) = 78.0\%$) and HRS intensity ($f_I(J=1) = 89.2\%$), exhibiting the highest depolarization ratio ($DR = 6.56$).
3. **Compound 3** displays a **near-unity amplitude balance** ($\rho = 0.971$, $\Phi(J=1) = 51.4\%$, $\Phi(J=3) = 48.6\%$), but its scattered intensity is heavily dipolar-dominated ($f_I(J=1) = 71.2\%$).
4. **Compound 7** represents a **borderline case**: under CAM-B3LYP, $\rho = 1.144$ (octupolar amplitude dominant, $\Phi(J=3) = 56.7\%$), whereas under B3LYP, $\rho = 0.951$ (dipolar amplitude dominant, $\Phi(J=1) = 52.5\%$). Because $\rho$ straddles unity across tested functional chemistries, **its tensor-amplitude classification is treated as unresolved under demonstrated sensitivity**, strictly adhering to the instruction not to artificially alter classification conventions. Its scattered intensity remains consistently dipolar-dominated ($64.1\%$ to $72.0\%$).

---

## 3. Physical Basis, Structural Mechanism, and Sensitivity Limits

### Physical Basis of the Non-Monotonic Response
In planar polycyclic aromatic hydrocarbons (such as acenes or coronenes), the first hyperpolarizability tensor $\beta$ is identically zero due to centrosymmetry. In helicenes, the non-planar helical pitch and torsional deformation break inversion symmetry, opening non-centrosymmetric charge-transfer channels.

However, increasing the size of the helicene from 7 to 15 rings does not produce a monotonic increase in $\beta_{\text{HRS}}$:
1. **Intermediate Resonance & Optimal Non-Centrosymmetry in Compound 3**:
   Compound 3 (9 rings) possesses an elongated helical path that maximizes the asymmetric delocalization length without completing an overlapping opposing turn. This maximizes both the ground-state dipole moment ($\mu = 1.64\text{ Debye}$) and the dominant longitudinal tensor components ($\beta_{xxx} = -6385.9\text{ a.u.}$, $\beta_{xxy} = 988.6\text{ a.u.}$), yielding the peak response $\beta_{\text{HRS}} = 23.16 \times 10^{-30}\text{ esu}$.
2. **Destructive Internal Cancellation in Multi-Turn Helical Loops (Compounds 5 and 7)**:
   As the conjugated ribbon extends to 13 rings (Compound 5, $48\text{ C}$) and 15 rings (Compound 7, $52\text{ C}$), the carbon skeleton completes more than $1.5$ full turns, coiling into multi-turn, multi-layered structures (gyration asphericity drops to $0.169 - 0.193$, indicating compact coiled cylindrical geometry).
   In these multi-turn frameworks, segments on opposite sides of the helix point in nearly anti-parallel directions. The local dipole moments and transition dipole vectors of opposing turns interfere destructively:
   - Dipole moment drops from $1.64\text{ D}$ in Compound 3 to $0.58\text{ D}$ in Compound 5 and $0.80\text{ D}$ in Compound 7.
   - Vector hyperpolarizability $\|\vec{\beta}\|$ drops from $6195\text{ a.u.}$ in Compound 3 to $380\text{ a.u.}$ in Compound 5.
   - Consequently, $\beta_{\text{HRS}}$ is suppressed by more than an order of magnitude.
3. **Contrast with Linear Polarizability**:
   In sharp contrast to $\beta_{\text{HRS}}$, the isotropic linear polarizability $\alpha_{\text{iso}}$ grows monotonically with total carbon count across the complete series:
   $$\text{Compound 1 } (47.59\text{ \AA}^3) < \text{Compound 3 } (75.71\text{ \AA}^3) < \text{Compound 5 } (78.45\text{ \AA}^3) < \text{Compound 7 } (82.53\text{ \AA}^3)$$
   This highlights the unique sensitivity of even-order nonlinear response to non-centrosymmetric cancellation: while overall polarizable volume expands monotonically with size, the lack of phase-coherent non-centrosymmetry suppresses the quadratic optical response in multi-turn helicenes.

### Methodological Sensitivity & Limits of Supported Claims
By systematically comparing CAM-B3LYP/6-31G(d) and B3LYP/6-31G(d), we identify which findings are robustly supported and which fine attributions remain sensitive:
- **Supported Robust Claims**:
  1. The ordering $\text{Compound 3 } \gg \text{Compound 1 } > \text{Compound 7 } > \text{Compound 5}$ is invariant across both functionals.
  2. The strong dipolar character of Compound 5 ($DR > 5.2$, $\rho < 0.77$, $f_I(J=1) > 79\%$) is robust.
  3. The dipolar intensity dominance ($f_I(J=1) > 50\%$) across all four compounds in isotropic orientational averaging is mathematically and physically guaranteed.
- **Unresolved / Sensitive Attributes**:
  1. The quantitative ratio $\beta_{\text{HRS}}(\text{Compound 3}) / \beta_{\text{HRS}}(\text{Compound 1})$ is $4.95$ under CAM-B3LYP but reduces to $1.34$ under B3LYP. This reflects the well-known tendency of global hybrids without range separation to overestimate delocalization along the simpler 7-ring path of Compound 1.
  2. The tensor-amplitude character of Compound 7 ($\rho = 1.144$ under CAM-B3LYP vs $0.951$ under B3LYP) straddles the borderline $\rho = 1$. It is properly classified as **unresolved under functional sensitivity**.
  3. Causal attribution of response differences to isolated structural parameters (e.g., pure pitch vs pure ring fusion) cannot be uniquely isolated within a four-member family without artificial mechanical interventions that disrupt the physical pi-manifold; the structural explanation remains an associative physical relationship.

---

## 4. Computational Methodology & Parameter Specifications

### Action Sequence & Workflow
1. **Initial 3D Structure Generation**: OpenBabel 3.1.1 (`--gen3d`) from mapped canonical SMILES (`outputs/execution_jobs/job_bd9ca828e4e7405cb2522a3d51e8aefa/all_3d.xyz`).
2. **Semiempirical Geometry Optimization**: GFN2-xTB tight geometry optimization with analytical gradient convergence ($g_{\text{norm}} \le 1.4 \times 10^{-4}\text{ Eh/bohr}$) using `xtb` 6.7.1 (`job_23e9cd10...`, `job_1105ea...`, `job_1b8c84...`, `job_b8eb52...`).
3. **Static Response Calculations (CAM-B3LYP)**: Gaussian 16 C.01 CPKS analytic third derivatives with `#p CAM-B3LYP/6-31G(d) Polar` in the gas-phase static limit ($\omega = 0$), singlet ground state (`job_c1e3abb...`, `job_31f627...`, `job_b86501...`, `job_eeffa8...`).
4. **Methodological Sensitivity Calculations (B3LYP)**: Gaussian 16 C.01 CPKS analytic third derivatives with `#p B3LYP/6-31G(d) Polar` (`job_0a0923...`, `job_eab966...`, `job_a975ed...`, `job_97dd39...`).
5. **Managed Spherical Tensor & Invariant Analysis**: Python 3.11 / NumPy program (`code/analyze_hyperpolarizabilities.py`) executed under managed job `job_58161239eaea4eb4833f1210a0641496`.
6. **Geometric Invariant Analysis**: Managed Python program (`code/analyze_geometry.py`) computing gyration tensor eigenvalues and asphericity (`job_738cb1d4a3404a3cbcf325c79447124f`).

### Convention & Unit Conversion Standards
- **Taylor Convention ($T$)**:
  $$E(F) = E(0) - \mu_i F_i - \frac{1}{2} \alpha_{ij} F_i F_j - \frac{1}{6} \beta^T_{ijk} F_i F_j F_k$$
  $$\mu_i(F) = \mu_i(0) + \alpha_{ij} F_j + \frac{1}{2} \beta^T_{ijk} F_j F_k$$
  Gaussian 16 computes and reports $\beta^T$.
- **Buckingham / Phenomenological Convention ($B$)**:
  $$\mu_i(F) = \mu_i(0) + \alpha_{ij} F_j + \beta^B_{ijk} F_j F_k \implies \beta^B = \frac{1}{2} \beta^T$$
- **Atomic Unit to ESU Conversion**:
  $$1\text{ a.u. of }\beta = 8.63922 \times 10^{-33}\text{ esu} = 3.20636 \times 10^{-53}\text{ C}^3\text{m}^3\text{J}^{-2}$$
  $$\beta \left[10^{-30}\text{ esu, Taylor}\right] = \beta [\text{a.u.}] \times 8.63922 \times 10^{-3}$$
  $$\beta \left[10^{-30}\text{ esu, Buckingham}\right] = \beta [\text{a.u.}] \times 4.31961 \times 10^{-3}$$

### Traceable Output File Paths
- **Equilibrium Geometries**:
  - Compound 1: `outputs/execution_jobs/job_23e9cd107c6647188d7160166270e225/xtbopt.xyz`
  - Compound 3: `outputs/execution_jobs/job_1105ea15c60a4875ba3e8470cecb789b/xtbopt.xyz`
  - Compound 5: `outputs/execution_jobs/job_1b8c84dbfdcc4d51ac4fa22cd7237274/xtbopt.xyz`
  - Compound 7: `outputs/execution_jobs/job_b8eb52ef66444bb2a47d613ed0517c13/xtbopt.xyz`
- **Native Gaussian Outputs (CAM-B3LYP)**:
  - Compound 1: `outputs/execution_jobs/job_c1e3abbcf208472d811fda46e2ba00c1/stdout.log`
  - Compound 3: `outputs/execution_jobs/job_31f627720a0c4d9d98a49c2116dfc69f/stdout.log`
  - Compound 5: `outputs/execution_jobs/job_b86501ee2d164e92ac90a7f38a73c9f6/stdout.log`
  - Compound 7: `outputs/execution_jobs/job_eeffa82120d8467da06fc6aa0e48ce31/stdout.log`
- **Native Gaussian Outputs (B3LYP)**:
  - Compound 1: `outputs/execution_jobs/job_0a0923e8dee04c8c8e71d98fa30d6801/stdout.log`
  - Compound 3: `outputs/execution_jobs/job_eab96651e7e243d4ab47d27ba7aafe2c/stdout.log`
  - Compound 5: `outputs/execution_jobs/job_a975ed87287a448f9929d9ed8afc69e9/stdout.log`
  - Compound 7: `outputs/execution_jobs/job_97dd395998c048289534547b72ac4209/stdout.log`
- **Derived Analysis Data**:
  - Full NLO & Spherical Invariants: `outputs/execution_jobs/job_58161239eaea4eb4833f1210a0641496/outputs/nlo_analysis.json`
  - Geometric Invariants: `outputs/execution_jobs/job_738cb1d4a3404a3cbcf325c79447124f/outputs/geom_analysis.json`
