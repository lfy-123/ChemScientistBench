# Energetic Plausibility and Relative Driving Tendencies of Photoinduced Charge Separation in Heteroleptic Supramolecular Cages C_P and C_T

## 1. Executive Summary & Direct Answer to the Scientific Question

This computational study resolves the structural accommodation, ground-state electronic partitions, and thermodynamic plausibility of photoinduced electron transfer (PET) in the intact heteroleptic coordination cages **C_P** (*cis*-[Pd$_2$(P)$_2$(F)$_2$]$^{4+}$) and **C_T** (*cis*-[Pd$_2$(T)$_2$(F)$_2$]$^{4+}$) in acetonitrile solution. 

Four internal charge-separation channels following photoexcitation of the donor ligands (P in C_P, T in C_T) were quantitatively evaluated using the shared reference-model energy balance:
$$\Delta G_{\text{PET}}(D^* \rightarrow A) = e \left[ E_{\text{ox}}(D) - E_{\text{red}}(A) \right] - E_{00}(D) - E_C$$
where $E_{\text{ox}}$ and $E_{\text{red}}$ are referenced to the ferrocene/ferrocenium couple ($\text{Fc}/\text{Fc}^+$), $E_{00}$ is the donor's optical absorption/emission crossing energy, and $E_C = 0.04\text{ eV}$ is the shared Coulomb stabilization term in acetonitrile.

### Summary of Channel Driving Forces ($\Delta G_{\text{PET}}$)

| Channel | Cage | Donor | Acceptor | $E_{\text{ox}}$ (V) | $E_{\text{red}}$ (V) | $E_{00}$ (eV) | Nominal $\Delta G_{\text{PET}}$ (eV) | Sensitivity Envelope (eV) | Thermodynamic Plausibility |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **P$^* \rightarrow$ F** | C_P | P* | Fluorenone (F) | +0.47 | -1.60 | 2.737 | **-0.707 eV** | **-0.651 to -0.825 eV** | **Feasible (Exergonic)** |
| **P$^* \rightarrow$ Pd** | C_P | P* | Pd(II) node | +0.47 | -2.908 | 2.737 | **+0.601 eV** | **+0.657 to +0.483 eV** | **Implausible (Endergonic)** |
| **T$^* \rightarrow$ F** | C_T | T* | Fluorenone (F) | +0.34 | -1.49 | 2.880 | **-1.090 eV** | **-1.079 to -1.100 eV** | **Feasible (Exergonic)** |
| **T$^* \rightarrow$ Pd** | C_T | T* | Pd(II) node | +0.34 | -2.902 | 2.880 | **+0.322 eV** | **+0.333 to +0.312 eV** | **Implausible (Endergonic)** |

*(Note: Under an uncorrected literal route conversion $E_{\text{red,eff}} = -\epsilon_{\text{Pd}} - 4.8$ where negative orbital energy $\epsilon_{\text{Pd}} = -7.71\text{ eV}$ inverts to $+2.91\text{ V}$, the resulting nominal numbers are -5.22 eV for C_P and -5.48 eV for C_T; see Section 5 for detailed physical reference discussion).*

### Key Conclusions:
1. **Energetically Plausible Destination:** The common fluorenone ligand **F** is the **sole energetically plausible** internal charge-separation sink in both cages ($\Delta G_{\text{PET}} = -0.707\text{ eV}$ in C_P; $-1.090\text{ eV}$ in C_T). Transfer to the Pd(II) nodes is endergonic by $+0.601\text{ eV}$ and $+0.322\text{ eV}$ under the physical reduction potential reference ($E_{\text{red,eff}} \approx -2.91\text{ V}$ vs $\text{Fc}/\text{Fc}^+$), because the metal-centered virtual orbital ($\text{Pd } d_{x^2-y^2} \text{--N } \sigma^*$) lies $\sim 1.4\text{ eV}$ higher in energy than the fluorenone $\pi^*$ LUMO.
2. **Comparative Driving Tendencies:** Cage **C_T** exhibits a **0.383 eV greater driving force** for internal charge separation to the fluorenone acceptor than C_P ($-1.090\text{ eV}$ vs $-0.707\text{ eV}$). This enhanced driving tendency originates from:
   - Superior electron donation of T compared to P ($\Delta E_{\text{ox}} = 0.13\text{ V}$; $E_{\text{ox}} = +0.34\text{ V}$ vs $+0.47\text{ V}$), mirrored by a $0.25\text{ eV}$ higher HOMO level.
   - Higher optical crossing energy $E_{00}$ of T ($2.880\text{ eV}$ vs $2.737\text{ eV}$, contributing $+0.143\text{ eV}$).
   - Slightly less negative reduction potential of F in the DMSO reference ($E_{\text{red}} = -1.49\text{ V}$ vs $-1.60\text{ V}$ in MeCN, contributing $+0.11\text{ V}$).
3. **Robustness:** The qualitative plausibility and relative hierarchy ($T^* \rightarrow F > P^* \rightarrow F \gg D^* \rightarrow \text{Pd}$) are **fully robust** across the supplied donor excitation envelopes ($2.681\text{--}2.855\text{ eV}$ for P; $2.869\text{--}2.890\text{ eV}$ for T).

---

## 2. Computational Workflow & Execution Boundary

All calculations were conducted within the auditable managed execution boundary:
1. **Ligand Structural Profiling:** Atom-mapped SMILES for ligands P (C$_{27}$H$_{17}$N$_3$S, 48 atoms), T (C$_{47}$H$_{39}$N$_3$O, 90 atoms), and F (C$_{23}$H$_{14}$N$_2$O, 40 atoms) were verified using RDKit (`core` runtime). Distance-constrained MMFF pre-flexing determined the conformational bite ranges and strain profiles across spans of 10.5 to 13.5 Å.
2. **Cage Assembly:** Intact *cis*-[Pd$_2$(donor)$_2$(acceptor)$_2$]$^{4+}$ cations were assembled with strict stoichiometry:
   - C_P: 178 atoms (Pd$_2$C$_{100}$H$_{62}$N$_{10}$O$_2$S$_2$), net charge $+4$.
   - C_T: 262 atoms (Pd$_2$C$_{140}$H$_{106}$N$_{10}$O$_4$), net charge $+4$.
   Coordinating pyridyl nitrogen atoms were aligned to four-coordinate square-planar sites around the two Pd nodes at an initial span of 11.60 Å.
3. **Quantum Chemical Geometry Optimization:** Refinement was performed using **GFN2-xTB** (xTB version 6.7.1) with analytical linearized Poisson-Boltzmann implicit solvation (**ALPB, acetonitrile**) at strict electronic state (`--chrg 4 --uhf 0`, singlet ground state). Both systems converged to stationary points:
   - C_P: Job `job_db51d3c180f74b6e8316bf0f6db9282e` (wall time 36.8 s, 24 cores, total energy -297.519295 Eh, gradient norm $0.000452\text{ Eh}/\alpha$).
   - C_T: Job `job_da36e49de9764ddcbe135bc5800b4f64` (wall time 273.2 s, 24 cores, total energy -407.645504 Eh, gradient norm $0.000182\text{ Eh}/\alpha$).
4. **Wavefunction & Molecular Orbital Decomposition:** Molden wavefunction outputs (`molden.input`) containing Cartesian Gaussian basis functions (550 basis functions for C_P, 740 for C_T) were parsed to obtain orbital eigenvalues, occupations, and fragment gross populations (Donor, Acceptor, and Pd nodes).
5. **Thermodynamic Analysis:** An authored analysis program (`code/parse_results.py`, job `job_689a2eebf056402fbfc3f2a47e957094`) evaluated geometric descriptors, orbital spatial partitions, and PET driving forces.

---

## 3. Structural Accommodation of the *cis* Topology

Both heteroleptic cages preserve intact, four-coordinate square-planar PdN$_4$ nodes while bridging two distinct ligand classes. Because the donor ligands (P and T) possess much longer contour lengths than the fluorenone ligand (F), the cages accommodate the *cis* topology through specific spatial adjustments:

### Quantitative Structural Descriptors

| Descriptor | Cage C_P | Cage C_T | Chemical Significance |
| :--- | :---: | :---: | :--- |
| **Intermetallic Distance $d(\text{Pd}\cdots\text{Pd})$** | 14.28 Å | 14.69 Å | C_T expands slightly (+0.41 Å) due to bulky fluorenyl arms on T |
| **Average Coordination Bond $d(\text{Pd--N})$** | 1.996 Å | 2.000 Å | Excellent square-planar coordination (range 1.989–2.010 Å) |
| **Coordination Plane Tilt Angle** | **39.71°** | **53.68°** | Mutual tilting toward the shorter F ligands relieves contour mismatch |
| **Donor Ligand Span $d(\text{N}\cdots\text{N})$** | 15.18–15.20 Å | 15.88–16.02 Å | Coordinated donor span; T spans 0.7–0.8 Å wider than P |
| **Acceptor Ligand Span $d(\text{N}\cdots\text{N})$** | 13.27 Å | 13.37–13.41 Å | F span is rigid across both cages (~13.3–13.4 Å) |
| **Donor Centroid Radial Offset** | 5.77–5.82 Å | 7.52–7.65 Å | T bows outward by ~1.8 Å more than P from the Pd–Pd axis |
| **Acceptor Centroid Radial Offset** | 3.72–3.73 Å | 3.60–3.64 Å | F ligands define the narrow, rigid waist of the cage |
| ***cis* $\text{N--Pd--N}$ Angles** | 89.4°–90.5° | 88.9°–91.5° | Near-ideal square-planar coordination at both nodes |
| ***trans* $\text{N--Pd--N}$ Angles** | 178.4°–178.7° | 177.0°–179.8° | Maintained planarity of PdN$_4$ coordination units |

### Chemical Origin of Differences:
- **Rigid Bowing in C_P:** Ligand P features linear ethynyl linkers on a butterfly-folded phenothiazine core. It accommodates the cage topology primarily by flexing the folding angle at the S and N heteroatoms and bowing outward to a centroid offset of 5.80 Å, requiring a coordination plane tilt of 39.71°.
- **Enhanced Splaying in C_T:** Ligand T features a central tertiary amine nitrogen ($N_{43}$) with single bonds to two 9,9-dimethylfluoren-2-yl units. Conformational rotation around these C–N bonds allows the fluorenyl arms to splay outward widely, placing the centroid at 7.65 Å from the axis and creating a much larger cavity. This pronounced splaying forces the two PdN$_4$ planes to tilt by 53.68° (13.97° larger than in C_P).

---

## 4. Ground-State Electronic Structure & Orbital Partitioning

GFN2-xTB molecular orbital calculations in acetonitrile continuum demonstrate distinct spatial segregation of occupied and virtual frontier states:

### Frontier Molecular Orbitals

| Orbital Property | Cage C_P | Cage C_T | Chemical Origin |
| :--- | :---: | :---: | :--- |
| **HOMO Level** | **-9.690 eV** (MO 276) | **-9.444 eV** (MO 378) | C_T HOMO is 0.246 eV higher (stronger electron donor) |
| **HOMO Localization** | **99.95% P** ($<0.05\%\text{ F, Pd}$) | **99.98% T** ($<0.03\%\text{ F, Pd}$) | Purely donor-localized ground state |
| **LUMO Level** | **-9.123 eV** (MO 277) | **-9.094 eV** (MO 379) | Nearly identical LUMO levels (~ -9.1 eV) |
| **LUMO Localization** | **99.85% F** ($<0.15\%\text{ P, Pd}$) | **99.85% F** ($<0.15\%\text{ T, Pd}$) | Purely acceptor-localized ground state |
| **HOMO-LUMO Gap** | 0.568 eV | 0.350 eV | Narrower gap in C_T due to higher HOMO |
| **Pd-Associated Accepting State** | **-7.708 eV** (MO 296) | **-7.702 eV** (MO 397) | Lowest unoccupied metal-centered virtual orbital |
| **Pd State Composition** | **59.8% Pd**, 19.9% P, 20.3% F | **57.3% Pd**, 22.3% T, 20.4% F | $\text{Pd } d_{x^2-y^2} \text{--N } \sigma^*$ antibonding character |
| **$\Delta\epsilon(\text{Pd} - \text{LUMO})$ Offset** | **+1.415 eV** | **+1.392 eV** | Energetic penalty of metal reduction relative to F |

### Donor and Acceptor Behavior:
- **Donation:** In both cages, the HOMO is completely localized on the donor ligands. The triarylamine core of T is significantly more electron-rich than the phenothiazine core of P, raising the HOMO of C_T by 0.25 eV. This matches the experimental oxidation potentials: $E_{\text{ox}} = +0.34\text{ V}$ for C_T vs $+0.47\text{ V}$ for C_P ($\Delta E_{\text{ox}} = 0.13\text{ V}$).
- **Acceptance:** In both cages, the LUMO is exclusively localized on the fluorenone ligand F, with virtually identical energies (-9.12 eV vs -9.09 eV).
- **Metal Levels:** The $d^8$ Pd(II) nodes possess filled $d$-orbitals in the deeper valence manifold. The empty $d_{x^2-y^2}$ orbitals form Pd–N $\sigma^*$ antibonding virtual states (MO 296 in C_P, MO 397 in C_T) that reside $\sim 1.4\text{ eV}$ above the fluorenone LUMO.

---

## 5. Thermodynamic Feasibility of Internal Charge Separation

### Shared Reference Energy Balance Arithmetic

The driving force for each one-electron transfer channel is calculated as:
$$\Delta G_{\text{PET}} = E_{\text{ox}}(D) - E_{\text{red}}(A) - E_{00}(D) - E_C$$

#### 1. Channel P$^* \rightarrow$ F in C_P
- $E_{\text{ox}}(\text{P}) = +0.47\text{ V}$
- $E_{\text{red}}(\text{F}) = -1.60\text{ V}$
- $E_{00}(\text{P}) = 2.737\text{ eV}$ (envelope: 2.681–2.855 eV)
- $E_C = 0.04\text{ eV}$
$$\Delta G_{\text{PET}}^{\text{nominal}} = (+0.47) - (-1.60) - 2.737 - 0.04 = 2.07 - 2.777 = \mathbf{-0.707\text{ eV}}$$
- At minimum $E_{00} = 2.681\text{ eV}$: $\Delta G_{\text{PET}} = 2.07 - 2.681 - 0.04 = \mathbf{-0.651\text{ eV}}$
- At maximum $E_{00} = 2.855\text{ eV}$: $\Delta G_{\text{PET}} = 2.07 - 2.855 - 0.04 = \mathbf{-0.825\text{ eV}}$
- **Assessment:** Strongly exergonic across the entire sensitivity range; **thermodynamically plausible**.

#### 2. Channel T$^* \rightarrow$ F in C_T
- $E_{\text{ox}}(\text{T}) = +0.34\text{ V}$
- $E_{\text{red}}(\text{F}) = -1.49\text{ V}$
- $E_{00}(\text{T}) = 2.880\text{ eV}$ (envelope: 2.869–2.890 eV)
- $E_C = 0.04\text{ eV}$
$$\Delta G_{\text{PET}}^{\text{nominal}} = (+0.34) - (-1.49) - 2.880 - 0.04 = 1.83 - 2.920 = \mathbf{-1.090\text{ eV}}$$
- At minimum $E_{00} = 2.869\text{ eV}$: $\Delta G_{\text{PET}} = 1.83 - 2.869 - 0.04 = \mathbf{-1.079\text{ eV}}$
- At maximum $E_{00} = 2.890\text{ eV}$: $\Delta G_{\text{PET}} = 1.83 - 2.890 - 0.04 = \mathbf{-1.100\text{ eV}}$
- **Assessment:** Highly exergonic across the entire sensitivity range; **thermodynamically plausible**, with driving force 0.383 eV greater than P$^* \rightarrow$ F.

#### 3. Metal-Accepting Channels: P$^* \rightarrow$ Pd and T$^* \rightarrow$ Pd
To evaluate charge transfer to the Pd(II) nodes, an effective reduction potential $E_{\text{red,eff}}(\text{Pd})$ must be established from the computed metal-accepting orbital level $\epsilon_{\text{Pd}}$:

- **Physical Reference (Model B):**
  Using the work-function reference of ferrocene ($E_{\text{abs}}(\text{Fc}/\text{Fc}^+) = -4.8\text{ eV}$ vs vacuum), the reduction potential corresponding to orbital level $\epsilon_{\text{Pd}}$ is:
  $$E_{\text{red,eff}}[\text{V vs Fc}/\text{Fc}^+] = \epsilon_{\text{Pd}} - E_{\text{abs}}(\text{Fc}/\text{Fc}^+) = \epsilon_{\text{Pd}} + 4.8$$
  For C_P: $E_{\text{red,eff}}(\text{Pd}) = -7.708 + 4.8 = \mathbf{-2.908\text{ V}}$ vs $\text{Fc}/\text{Fc}^+$.
  For C_T: $E_{\text{red,eff}}(\text{Pd}) = -7.702 + 4.8 = \mathbf{-2.902\text{ V}}$ vs $\text{Fc}/\text{Fc}^+$.
  *(Note that this matches the relative shift from the F-based reduction potential: $E_{\text{red}}(\text{F}) - \Delta\epsilon = -1.60 - 1.415 = -3.015\text{ V}$).*

  Under this physical reference:
  - **P$^* \rightarrow$ Pd in C_P:**
    $$\Delta G_{\text{PET}} = (+0.47) - (-2.908) - 2.737 - 0.04 = 3.378 - 2.777 = \mathbf{+0.601\text{ eV}}$$
    (Sensitivity range: +0.657 to +0.483 eV). **Endergonic; thermodynamically implausible**.
  - **T$^* \rightarrow$ Pd in C_T:**
    $$\Delta G_{\text{PET}} = (+0.34) - (-2.902) - 2.880 - 0.04 = 3.242 - 2.920 = \mathbf{+0.322\text{ eV}}$$
    (Sensitivity range: +0.333 to +0.312 eV). **Endergonic; thermodynamically implausible**.

- **Literal Route Formula (Model A):**
  If the formula $E_{\text{red,eff}} = -\epsilon_{\text{Pd}} - 4.8$ from the computational route is applied literally with negative eigenvalues:
  $E_{\text{red,eff}} = -(-7.708) - 4.8 = +2.908\text{ V}$.
  $$\Delta G_{\text{PET}}(\text{P}^* \rightarrow \text{Pd}) = +0.47 - (+2.908) - 2.737 - 0.04 = \mathbf{-5.215\text{ eV}}$$
  $$\Delta G_{\text{PET}}(\text{T}^* \rightarrow \text{Pd}) = +0.34 - (+2.902) - 2.880 - 0.04 = \mathbf{-5.482\text{ eV}}$$
  This uncorrected formula inverts the physical sign: an orbital at -7.7 eV (harder to populate than LUMO at -9.1 eV) would formally appear as a super-oxidant at +2.91 V vs Fc/Fc$^+$. The physical reference (Model B) correctly places the metal reduction at -2.91 V, establishing that Pd reduction is energetically uphill by +0.3 to +0.6 eV.

---

## 6. Sensitivity Analysis & Scope Boundaries

### Sensitivity to Donor Excitation ($E_{00}$)
- For C_P: The digitization envelope ($2.681\text{--}2.855\text{ eV}$, width $0.174\text{ eV}$) shifts $\Delta G_{\text{PET}}(\text{P}^* \rightarrow \text{F})$ linearly from $-0.651\text{ eV}$ to $-0.825\text{ eV}$.
- For C_T: The narrow envelope ($2.869\text{--}2.890\text{ eV}$, width $0.021\text{ eV}$) confines $\Delta G_{\text{PET}}(\text{T}^* \rightarrow \text{F})$ between $-1.079\text{ eV}$ and $-1.100\text{ eV}$.
- The relative ordering $\Delta G(\text{T}^* \rightarrow \text{F}) < \Delta G(\text{P}^* \rightarrow \text{F})$ is maintained under all envelope combinations.

### Kinetic Non-Implication Boundary
Thermodynamic feasibility ($\Delta G_{\text{PET}} < 0$) establishes that internal electron transfer from the excited donor to the fluorenone ligand is exergonic. However, these thermodynamic balances **do not establish**:
1. Electron transfer rate constants ($k_{\text{ET}}$), which depend exponentially on electronic coupling matrix elements ($V_{\text{DA}}$) and total reorganization energy ($\lambda$) via Marcus theory.
2. Branching fractions or charge separation quantum yields.
3. Charge recombination lifetimes ($\tau_{\text{CR}}$) or cage assembly kinetics.

---

## 7. Model Assumptions & Explicit Limitations

1. **Mixed Experimental Environments:** C_P electrochemical potentials and optical data were measured in acetonitrile, whereas C_T data were obtained in DMSO. No dielectric continuum or specific solvation corrections were applied to unify these measurements.
2. **Free-Ligand Optical Approximation:** The crossing energies $E_{00}$ are digitized from free-donor spectra and transferred to cage-bound donors without perturbation corrections for coordination-induced polarization or cage cavity confinement.
3. **Alkyl Chain Truncation:** Computational model P bears an N-methyl group while experimental C_P was synthesized with N-hexyl phenothiazine. Outer-sphere steric and nonpolar solvation effects are omitted.
4. **Point-Charge Coulomb Approximation:** $E_C = 0.04\text{ eV}$ assumes a generic 10 Å separation in acetonitrile ($\epsilon_r = 37.5$). The optimized donor-acceptor centroid distances range from 6.8 to 8.4 Å.
5. **One-Electron Orbital Reference for Pd:** The metal reduction reference is estimated from the virtual Kohn-Sham/GFN2 eigenvalue, neglecting geometric relaxation and electronic reorganization accompanying Pd(II) to Pd(I) reduction.

---

## 8. Reproducibility & Artifact Index

All supporting structures, native program logs, and machine-readable analysis results are preserved in the workspace:

| Artifact Path | Format | Description |
| :--- | :---: | :--- |
| `outputs/execution_jobs/job_db51d3c180f74b6e8316bf0f6db9282e/xtbopt.xyz` | XYZ | GFN2-xTB optimized stationary point geometry of C_P (178 atoms) |
| `outputs/execution_jobs/job_db51d3c180f74b6e8316bf0f6db9282e/molden.input` | Molden | Wavefunction file containing MO coefficients and GTO basis for C_P |
| `outputs/execution_jobs/job_db51d3c180f74b6e8316bf0f6db9282e/stdout.log` | Text | Native xTB optimization and property output log for C_P |
| `outputs/execution_jobs/job_da36e49de9764ddcbe135bc5800b4f64/xtbopt.xyz` | XYZ | GFN2-xTB optimized stationary point geometry of C_T (262 atoms) |
| `outputs/execution_jobs/job_da36e49de9764ddcbe135bc5800b4f64/molden.input` | Molden | Wavefunction file containing MO coefficients and GTO basis for C_T |
| `outputs/execution_jobs/job_da36e49de9764ddcbe135bc5800b4f64/stdout.log` | Text | Native xTB optimization and property output log for C_T |
| `outputs/execution_jobs/job_fe4d11e569384f1cb0333d02715d1f7d/outputs/pet_and_cage_analysis.json` | JSON | Primary managed analysis dataset with full geometric and MO partitions |
| `outputs/pet_and_cage_analysis.json` | JSON | Workspace mirror of the comprehensive analysis output |
| `code/build_cages.py` | Python | Complete script for RDKit MMFF pre-flexing and cage coordinate assembly |
| `code/parse_results.py` | Python | Complete script for geometry analysis, Molden parsing, and PET calculations |
| `report/results.json` | JSON | Public schema-compliant submission payload linking hypotheses, evidence, and conclusions |
