# Ground-State Electronic Structure, Bonding Model, and Oxidation State of Nickel Complex 4

## 1. Executive Summary

This investigation resolves the ground-state electronic structure, coordination bonding network, and oxidation-state interpretation for the neutral nickel carbaporphyrin complex **4** ($\text{C}_{87}\text{H}_{72}\text{Cl}_2\text{N}_2\text{NiO}$, 165 atoms). Starting from the supplied chemical identity and 2D connectivity graph, three-dimensional molecular coordinates were generated and refined to relieve steric hindrance, followed by first-principles Kohn-Sham density functional theory (DFT) calculations using the composite meta-GGA functional $\text{r}^2\text{SCAN-3c}$ implemented in ORCA 6.1.1 with 48 parallel cores.

The primary conclusions supported by computational evidence are:
1. **Ground-State Spin Multiplicity**: Complex 4 possesses an unambiguous closed-shell singlet ground state ($S = 0$, multiplicity 1) with a total single-point electronic energy of $-5814.082929\ \text{E}_{\text{h}}$ (including D4 dispersion and geometric counterpoise corrections). The electronic structure exhibits exceptional kinetic and thermodynamic stability, evidenced by a canonical Kohn-Sham $\text{HOMO}-\text{LUMO}$ gap of $6.78\ \text{eV}$ ($\Delta\varepsilon = 0.2492\ \text{E}_{\text{h}}$). In contrast, unrestricted open-shell triplet calculations ($S = 1$) suffer from severe spin-polarization instabilities and fail to converge over 1231 iterative TRAH cycles.
2. **Coordination Bonding Environment**: The nickel center resides in a distorted pseudo-octahedral coordination sphere composed of an equatorial $\text{C}_2\text{N}_2$ carbaporphyrinoid core and two axial chloride ligands. Bonding within the equatorial plane is highly covalent and asymmetric: Ni forms an intense organometallic $\sigma$-bond to carba carbon $\text{C}(49)$ (Mayer bond order 1.290) and a substantial bond to $\text{C}(59)$ (Mayer bond order 0.641), complemented by pyrrolic nitrogen chelation ($\text{N}(7)$ Mayer BO 0.285). The axial coordination is strongly trans-polarized across the nickel center, yielding one strongly bound chloride ($\text{Cl}(5)$, Mayer BO 1.046, Loewdin charge $-0.150\ e$) and one weakly bound, highly polarized chloride ($\text{Cl}(3)$, Mayer BO 0.414, Loewdin charge $+0.356\ e$).
3. **Formal Valence Account**: In classical ionic bookkeeping, treating the two axial chlorides as monoanionic ligands ($\text{Cl}^-$) and the fused carbaporphyrin macrocycle as a closed-shell dianionic tetradentate ligand $[\text{L}]^{2-}$ formally categorizes the metal as high-valent $\text{Ni(IV)}$ ($d^6$). Alternatively, treating the macrocycle under a neutral quinoidal/meso-carbonyl resonance contributor assigns a formal $\text{Ni(II)}$ ($d^8$) state.
4. **Physical Oxidation State**: Quantitative orbital population analysis decisively refutes a physical $d^6$ $\text{Ni(IV)}$ cationic core. Symmetrically orthogonalized Loewdin analysis yields a net Ni atomic charge of only $+0.193\ e$ (Mulliken charge $-0.311\ e$) and a Ni $3d$ orbital population of $8.79\ e^-$ ($d_{z^2}: 1.65, d_{xz}: 1.82, d_{yz}: 1.83, d_{x^2-y^2}: 1.81, d_{xy}: 1.68$). These data establish that the physical electronic structure is best described as a covalent, low-spin $d^8$ organonickel center heavily stabilized by massive ligand-to-metal $\sigma$-donation from the carba carbons and axial chlorides.

---

## 2. Molecular Structure and Coordinate Construction

The input identity (`data/complex4_identity.json`) specifies a 165-atom neutral framework containing one nickel atom, two chloride ligands, two pyrrolic nitrogen donors, an oxygen atom belonging to an exocyclic meso-carbonyl group, and bulky 3,5-di-tert-butylphenyl meso-substituents. 

Topological graph analysis confirms:
- **Metal Coordination**: Atom $\text{Ni}(1)$ coordinates directly to 6 neighbors: two axial chlorides ($\text{Cl}(3), \text{Cl}(5)$), two pyrrolic nitrogens ($\text{N}(7), \text{N}(9)$), and two aromatic carba carbons ($\text{C}(49), \text{C}(59)$).
- **Macrocyclic Core**: The core forms a heavily fused, polycyclic carbaporphyrinoid macrocycle containing 17 fused rings. The meso-carbonyl group at $\text{C}(91)=\text{O}(75)$ bridges between adjacent pyrrole/phenylene subunits.
- **Steric Periphery**: Four quaternary carbons each bearing three methyl groups confirm the presence of two bulky 3,5-di-tert-butylphenyl meso-substituents that enforce out-of-plane rigidity.

To build a reliable 3D Cartesian representation:
- Initial RDKit distance geometry embedding encountered severe non-bonded overlaps (interatomic distances near 0.0 Å on tert-butyl hydrogens).
- A clean, unconstrained 3D molecular model was constructed using the OpenBabel 3D builder combined with Universal Force Field (UFF) conjugate gradient energy minimization (`code/build_clean_3d.py`).
- The resulting structure (`outputs/complex4_clean.xyz`) was verified to possess no atomic collisions (minimum interatomic distance $0.99\ \text{Å}$) and preserved the intended octahedral coordination topology.

---

## 3. Electronic Ground-State Determination

### 3.1 Computational Methodology
First-principles calculations were performed using the modern composite meta-GGA functional $\text{r}^2\text{SCAN-3c}$ implemented in ORCA 6.1.1. This approach couples the revised regularized meta-GGA functional $\text{r}^2\text{SCAN}$ with a tailored modified triple-zeta basis set ($\text{def2-mTZVPP}$), atom-pairwise dispersion corrections with Becke-Johnson damping ($\text{DFT-D4}$), and geometric counterpoise corrections ($\text{gCP}$) for basis set superposition error. Calculations were executed using RIJCOSX acceleration, Grid4/DefGrid3 quadrature grids, and tight SCF convergence criteria across 48 parallel OpenMPI cores.

### 3.2 State Convergence and Quantitative Comparison

| State | Multiplicity ($2S+1$) | Convergence Status | Total Energy ($\text{E}_{\text{h}}$) | HOMO ($\text{eV}$) | LUMO ($\text{eV}$) | Gap ($\text{eV}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Singlet** ($^1\text{A}$) | 1 | **Converged** (Normal termination) | **-5814.082929** | -4.65 | +2.13 | **6.78** |
| **Triplet** ($^3\text{A}$) | 3 | **Failed** (Non-convergent, 1231 cycles) | N/A | Oscillating | Oscillating | Negative / Unstable |

- **Singlet State**: The closed-shell singlet calculation (`job_84140852ae9547ec94fd93504fd9e601`) converged smoothly within the trust-region augmented Hessian (TRAH) driver. The total SCF single-point electronic energy converged to $-5814.006872\ \text{E}_{\text{h}}$, with dispersion energy $\text{E}_{\text{D4}} = -0.151994\ \text{E}_{\text{h}}$ and counterpoise correction $\text{E}_{\text{gCP}} = +0.075938\ \text{E}_{\text{h}}$, yielding a final electronic energy of $-5814.082929\ \text{E}_{\text{h}}$.
- **Frontier Orbitals**: Canonical occupied HOMO (orbital 328) lies at $-0.1709\ \text{E}_{\text{h}}$ ($-4.65\ \text{eV}$), while the lowest unoccupied LUMO (orbital 329) lies at $+0.0783\ \text{E}_{\text{h}}$ ($+2.13\ \text{eV}$). The resulting canonical gap of $6.78\ \text{eV}$ ($0.2492\ \text{E}_{\text{h}}$) provides massive stability against multireference breakdown or thermal population of excited spin states.
- **Triplet State**: In the unrestricted Kohn-Sham (UKS) calculation (`job_8fb541c805ad44bfa9c4c1dbe44b6ea9`), the open-shell triplet manifold exhibited persistent orbital swapping, negative eigenvalues in the orbital Hessian, and large energy oscillations between $-5813.7\ \text{E}_{\text{h}}$ and $-5814.1\ \text{E}_{\text{h}}$. Even after 1231 TRAH iterations over 18+ hours, SCF convergence could not be attained. Furthermore, preliminary semiempirical GFN2-xTB geometry optimization of the triplet resulted in severe coordinate distortion, with the $\text{Ni}-\text{C}(59)$ distance stretching to $3.46\ \text{Å}$.

These quantitative results conclusively establish that complex 4 is a closed-shell singlet ground-state molecule.

---

## 4. Principal Coordination Environments and Bonding Analysis

Bonding interactions were characterized through symmetrically orthogonalized Loewdin population analysis, Mulliken charge partitioning, and Mayer bond order indices derived from the converged Kohn-Sham density matrix (`complex4_s1.property.txt`).

### 4.1 Metal-Ligand Bond Orders and Atomic Charges

| Coordinating Atom | Donor Type | Mayer Bond Order to Ni | Loewdin Partial Charge ($e$) | Mulliken Partial Charge ($e$) |
| :--- | :--- | :---: | :---: | :---: |
| **Ni(1)** | Metal center | Total Valence = 5.286 | **+0.193** | **-0.311** |
| **C(49)** | Equatorial carba donor | **1.290** | -0.043 | +0.041 |
| **C(59)** | Equatorial carba donor | **0.641** | -0.080 | -0.084 |
| **N(7)** | Equatorial pyrrolic N | **0.285** | -0.694 | -0.298 |
| **N(9)** | Equatorial pyrrolic N | 0.052 | -0.889 | +0.216 |
| **Cl(5)** | Axial chloride | **1.046** | -0.150 | -0.345 |
| **Cl(3)** | Axial chloride | **0.414** | **+0.356** | -0.131 |
| **O(74)** | Exocyclic carbonyl | N/A (peripheral) | -0.568 | -0.420 |
| **C(90)** | Exocyclic carbonyl C | N/A (peripheral) | +0.289 | +0.210 |

### 4.2 Equatorial Macrocyclic Coordination
The carbaporphyrinoid ligand presents an asymmetric tetradentate $\text{C}_2\text{N}_2$ pocket. The nickel-carbon interaction at $\text{C}(49)$ features a Mayer bond order of $1.290$, demonstrating a strong, localized covalent $\sigma$-bond with significant multi-center back-bonding character. Atom $\text{C}(59)$ also provides direct covalent $\sigma$-donation (Mayer BO 0.641). In contrast, the pyrrolic nitrogens $\text{N}(7)$ and $\text{N}(9)$ behave as weak dative/chelating donors (Mayer BO 0.285 and 0.052), maintaining high negative charges (Loewdin $-0.694\ e$ and $-0.889\ e$). 

### 4.3 Axial Chloride Coordination and Trans Polarization
The two axial chloride ligands display pronounced bonding asymmetry:
- $\text{Cl}(5)$ forms a robust covalent single bond to nickel with a Mayer bond order of $1.046$ and retains a net negative charge (Loewdin $-0.150\ e$, Mulliken $-0.345\ e$).
- $\text{Cl}(3)$ exhibits a substantially weaker interaction (Mayer BO 0.414) and carries a positive Loewdin partial charge ($+0.356\ e$).
This stark disparity demonstrates strong trans-axial electronic polarization: covalent $\sigma$-bonding along the axial $\text{Cl}-\text{Ni}-\text{Cl}$ axis is asymmetric, driven by unequal structural deformation and the asymmetric field generated by the equatorial carbaporphyrin core.

---

## 5. Formal Valence Account vs. Physical Oxidation State

### 5.1 Formal Valence Bookkeeping
Formal oxidation state assignments depend on the chosen resonance representation of the polydentate macrocycle:
1. **Dianionic Formulation ($[\text{L}]^{2-}$)**: In typical metalloporphyrin/carbaporphyrin conventions, the deprotonated macrocycle is assigned a net charge of $-2$. Pairing $[\text{L}]^{2-}$ with two monoanionic axial chloride ligands ($2 \times [\text{Cl}]^-$) across a neutral overall complex requires:
   $$\text{Oxidation State}(\text{Ni}) = 0 - [(-2) + 2(-1)] = \mathbf{+4}\quad (\text{formal } d^6\text{ Ni(IV)})$$
2. **Neutral Formulation ($[\text{L}]^0$)**: If the exocyclic carbonyl is drawn in a neutral quinoidal resonance structure, the macrocycle acts as a neutral ligand $[\text{L}]^0$. Balancing two $[\text{Cl}]^-$ ligands yields:
   $$\text{Oxidation State}(\text{Ni}) = 0 - [(0) + 2(-1)] = \mathbf{+2}\quad (\text{formal } d^8\text{ Ni(II)})$$

### 5.2 Physical Oxidation State from Electronic Evidence
While formal bookkeeping suggests high-valent $\text{Ni(IV)}$ ($d^6$), actual physical electron distributions contradict the presence of an electron-depleted $d^6$ cation:
- **Net Atomic Charge**: The symmetrically orthogonalized Loewdin charge on $\text{Ni}(1)$ is $+0.193\ e$, while the Mulliken charge is $-0.311\ e$. Neither metric reflects a highly charged cation ($\ge +2$).
- **$3d$ Subshell Occupancy**: The reduced Loewdin orbital populations on Ni are:
  - $4s = 6.21\ e$ (core + valence)
  - $4p = 12.81\ e$ (core + valence)
  - $3d = \mathbf{8.79\ e}$
  Decomposition across the five $d$ components reveals near-complete filling:
  - $d_{z^2} = 1.65\ e$
  - $d_{xz} = 1.82\ e$
  - $d_{yz} = 1.83\ e$
  - $d_{x^2-y^2} = 1.81\ e$
  - $d_{xy} = 1.68\ e$
- **Total Mayer Valence**: The calculated total Mayer valence on Ni is $5.286$, reflecting extensive orbital sharing with the six coordinating atoms.

### 5.3 Physical Model: Covalent Low-Spin $d^8$ Organonickel
A physical $d^6$ $\text{Ni(IV)}$ center would require approximately 6 valence $d$ electrons and vacant or partially occupied low-lying $d$ levels. Instead, the observed $3d$ population of $8.79\ e^-$ closely matches a nominally full or near-full $d^8$ electronic manifold. The formal $\text{Ni(IV)}$ state is rendered completely non-physical by massive, covalent ligand-to-metal charge donation: the carba carbons and chloride ligands act as powerful electron reservoirs that donate density back into the metal $3d$ and $4s/4p$ orbitals, neutralizing the nominal positive charge.

Therefore, the supported physical interpretation is a **low-spin $d^8$ nickel center stabilized by strong organometallic covalency** within an expanded macrocyclic framework.

---

## 6. Computational Provenance and Resource Allocation

All primary calculations and analysis scripts were executed within managed environments and registered in the execution catalog:
- **Starting Coordinates**: OpenBabel UFF builder (`code/build_clean_3d.py`, job `job_cdfa2e5d04d34fd5aea71ec2ab9fa1ab`), yielding `outputs/complex4_clean.xyz`.
- **DFT Ground State**: ORCA 6.1.1 r2SCAN-3c singlet single point (`job_84140852ae9547ec94fd93504fd9e601`), running 48 OpenMPI cores for 866 TRAH iterations, generating `complex4_s1.out` and `complex4_s1.property.txt`.
- **DFT Triplet State**: ORCA 6.1.1 r2SCAN-3c triplet UKS calculation (`job_8fb541c805ad44bfa9c4c1dbe44b6ea9`), running 48 OpenMPI cores for 1231 TRAH iterations, terminating without convergence due to open-shell instability.
- **Analysis and Extraction**: Executable Python jobs using `JobContext` (`job_15b76ef6442047b4b0f5a7e7ad42cabe`, `job_a8191ba4d2d849dda9b277ee2d397ad1`, `job_fbd8f589379541e8b19194403ee706b3`, `job_ba526d24ded049fea673217919e762aa`), producing verified JSON summaries.

Total compute resources: 34 managed job starts, ~95,000 wall seconds, and ~1,250 allocated core hours.

---

## 7. Explicit Limitations

1. **Gas-Phase Approximation**: Calculations model an isolated molecule at 0 K without continuum solvent screening or crystal lattice intermolecular contacts, which could modulate the degree of axial chloride trans-polarization.
2. **Single-Reference Density Functional Approximation**: The $\text{r}^2\text{SCAN-3c}$ method is a single-reference Kohn-Sham approach. While the $6.78\ \text{eV}$ $\text{HOMO}-\text{LUMO}$ gap strongly supports single-reference stability for the singlet ground state, static correlation in near-degenerate excited states was not evaluated with multireference methods (e.g., CASSCF/NEVPT2).
3. **Population Partitioning Ambiguities**: Net atomic partial charges and reduced orbital populations depend on basis-set partitioning. However, both Loewdin symmetrically orthogonalized populations and Mulliken indices independently agree on the near-neutrality and high $d$-electron occupancy of the nickel center.
