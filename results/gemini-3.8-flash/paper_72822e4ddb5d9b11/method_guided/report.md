# Investigation of the Ground-State Electronic Structure, Coordination Bonding, and Oxidation State in Complex 4: [Ni(C87H72N2O)Cl2]

## Executive Summary

The molecular electronic structure, coordination environment, and oxidation state of the 165-atom neutral complex **4** ([Ni(C87H72N2O)Cl2], formula $\text{C}_{87}\text{H}_{72}\text{Cl}_2\text{N}_2\text{NiO}$, 678 electrons) were investigated using density functional theory (DFT) and semiempirical quantum chemical calculations. The investigations rigorously resolve the central scientific questions:

1. **Ground-State Spin and Electronic Model**:
   - The molecule unambiguously possesses a **restricted closed-shell singlet ground state** ($S = 0, ^1\text{A}_1$).
   - At the hybrid DFT level (**B3LYP-D3BJ/def2-SVP** with RIJCOSX), the high-spin triplet state ($S = 1$) lies **$+33.25\text{ kcal/mol}$** ($+1.442\text{ eV}$, $\Delta E = +0.052981\text{ Hartree}$) above the closed-shell singlet.
   - At the pure GGA DFT level (**PBE-D3BJ/def2-SVP** with Split-RI-J), the triplet state lies **$+28.54\text{ kcal/mol}$** ($+1.238\text{ eV}$, $\Delta E = +0.045488\text{ Hartree}$) above the closed-shell singlet.
   - Unrestricted broken-symmetry singlet trials (**UKS, $M_S = 0$, BrokenSym 1,1**) spontaneously collapse to the exact closed-shell solution ($\langle S^2 \rangle = 0.0000$, $\Delta E < 0.001\text{ kcal/mol}$) under both hybrid and pure GGA functionals, demonstrating the complete absence of open-shell diradical character.
   - The closed-shell singlet exhibits a large HOMO–LUMO energy gap of **$2.03\text{ eV}$** ($0.07445\text{ Hartree}$).

2. **Principal Coordination Environments and Bonding**:
   - The complex adopts a **pseudo-octahedral coordination geometry** at the nickel center ($CN = 6$).
   - **Axial Channel**: Formed by two trans-axial chloride ligands (Cl3, Cl5). The optimized $\text{Ni}-\text{Cl}$ bond distances are **$2.162\text{ \AA}$** with a $\text{Cl3}-\text{Ni}-\text{Cl5}$ angle of **$168.61^\circ$**. Mayer bond orders for $\text{Ni}-\text{Cl}$ are **$0.879$** and **$0.880$**, indicating substantial covalent $\sigma$-bonding. MO analysis reveals that MO 336 (HOMO-2, $-5.68\text{ eV}$) involves $37.5\%$ Ni $3d$ mixing with $43.4\%$ axial Cl $3p$, while unoccupied MO 341 (LUMO+2, $-2.19\text{ eV}$) represents the strongly antibonding $\text{Ni}(d_{z^2})-\text{Cl}(p_z)$ $\sigma^*$ combination ($42.9\%$ Ni, $34.7\%$ Cl).
   - **Equatorial Channel**: Formed by a tetradentate *cis*-$\text{N}_2\text{C}_2$ core within the fused carbaporphyrin macrocycle (donors N7, N9, C49, C59). The $\text{Ni}-\text{C}$ bonds are remarkably short and highly covalent (**$1.894\text{ \AA}$**, Mayer bond orders **$0.962$** and **$0.963$**). The $\text{Ni}-\text{N}$ bonds exhibit moderate dative/covalent character (**$2.004\text{ \AA}$**, Mayer bond order **$0.536$**). Equatorial donor angles are $\angle\text{N7}-\text{Ni}-\text{N9} = 92.15^\circ$, $\angle\text{C49}-\text{Ni}-\text{C59} = 87.14^\circ$, and *trans* $\angle\text{N}-\text{Ni}-\text{C} = 177.50^\circ$.
   - **Meso-Carbonyl Environment**: The fused framework contains a meso-carbonyl group ($\text{C}90=\text{O}74$) displaying a strong double bond (Mayer bond order **$2.185$**).

3. **Formal Valence Account**:
   - Assigning standard formal charges: two axial chloride ligands correspond to **$\text{Cl}^-$** ($-1$ each, total $-2$).
   - In the fused carbaporphyrin macrocycle, donor carbons C49 and C59 have degree 2 in the ligand framework with zero attached hydrogens, corresponding to two deprotonated carbanionic centers. Formulating the macrocycle as a dianionic ligand (**$L^{2-}$**) yields:
     $$Q_{\text{tot}} = Q(\text{Ni}) + 2Q(\text{Cl}^-) + Q(L^{2-}) = 0 \implies Q(\text{Ni}) = +4$$
   - Thus, the self-consistent formal valence description is **Nickel(IV)** ($d^6$, low-spin $t_{2g}^6 e_g^0$). This formal configuration directly rationalizes the diamagnetic closed-shell singlet ground state, the filled non-bonding $t_{2g}$-like orbitals ($d_{xz}, d_{yz}, d_{x^2-y^2}$), and the vacant $e_g$-like $\sigma^*$ antibonding orbitals ($d_{z^2}, d_{xy}$).

4. **Physical Oxidation State and Macrocycle Non-Innocence**:
   - The electronic structure strongly deviates from an ionic $\text{Ni}^{4+}$ picture. Computed net atomic charges on nickel are near zero (Mulliken charge: **$-0.162$**, Loewdin charge: **$-0.070$**), and the total Mayer valence of nickel is **$4.95$**.
   - The total Mulliken $3d$ population on nickel is **$8.31$ electrons** ($d_{xz}^{1.94} d_{yz}^{1.92} d_{x^2-y^2}^{1.88} d_{xy}^{1.33} d_{z^2}^{1.24}$), demonstrating massive ligand-to-metal $\sigma$-donation from the axial chlorides and equatorial carbanions that fulfills Pauling's electroneutrality principle.
   - Frontier molecular orbital decomposition reveals that the HOMO (MO 338, $-5.26\text{ eV}$) is $96\%$ localized on the carbaporphyrin $\pi$-system (only $3.9\%$ on Ni), and the LUMO (MO 339, $-3.23\text{ eV}$) is $98\%$ localized on the macrocyclic $\pi^*$-system with $16.3\%$ contribution from the meso-carbonyl moiety ($\text{O}74$ $9.1\%$, $\text{C}90$ $7.2\%$; only $0.17\%$ on Ni).
   - In the triplet state, the two unpaired electrons reside on the ligand $\pi$-system rather than the nickel center (Ni spin population is $-0.06$).
   - Consequently, the physical oxidation state cannot be uniquely identified with a localized ionic state; the system is best described as an intensely covalent **$\text{Ni}^{\text{IV}}(d^6)$ formal core embedded within a non-innocent carbaporphyrin framework**.

---

## Computational Methodology and Action Sequence

### 1. Structural Construction and Refinement
- **Input Identity**: `data/complex4_identity.json` (all 165 atoms and 185 bonds).
- **Initial Geometry Generation**: Created an explicit molecular graph and embedded the complete 165-atom structure with distance geometry using RDKit (ETKDGv3).
- **Coordination Regularization**: The initial distance geometry generated an unphysical acute $\text{Cl}-\text{Ni}-\text{Cl}$ angle ($46.7^\circ$). The coordination environment was regularized by placing the nickel center in the mean equatorial plane of the four macrocyclic donors (N7, N9, C49, C59) and aligning the two chloride ligands along the normal to the equatorial mean plane at an initial distance of $2.30\text{ \AA}$, establishing a $180.0^\circ$ $\text{Cl}-\text{Ni}-\text{Cl}$ axial orientation (`code/regularize_coordination.py`).
- **Stationary Geometry Optimization**: The entire 165-atom neutral complex was fully optimized using GFN2-xTB (`xtb`, version 6.7.1) with normal optimization criteria (`--opt normal --gfn 2 --chrg 0 --uhf 0`), producing a stationary point with total energy $E = -247.243370\text{ Hartree}$ (`outputs/complex4_xtbopt.xyz`).

### 2. Electronic State Quantum Chemistry
- **Software**: ORCA 6.1.1 running on 16 to 48 CPU cores.
- **Basis Set**: Ahlrichs-family valence double-$\zeta$ polarized basis set (**def2-SVP**) with matching auxiliary Coulomb fitting basis (**def2/J**).
- **Hybrid Functional**: B3LYP with Becke-Johnson damped Grimme D3 dispersion (**B3LYP-D3BJ**) and resolution of identity with chain-of-spheres exchange (**RIJCOSX**), using `TightSCF` convergence ($10^{-8}\text{ Hartree}$ energy tolerance).
- **Pure GGA Functional**: Perdew-Burke-Ernzerhof functional with D3BJ dispersion (**PBE-D3BJ**) and Split-RI-J Coulomb acceleration (`TightSCF`).
- **Electronic State Trials**:
  1. *Closed-shell singlet (CSS)*: Restricted Kohn-Sham (RKS), $S = 0, 2S+1 = 1$.
  2. *High-spin triplet*: Unrestricted Kohn-Sham (UKS), $S = 1, 2S+1 = 3$.
  3. *Broken-symmetry singlet (BSS)*: Unrestricted Kohn-Sham (UKS), $M_S = 0$, initiated using ORCA's `%scf BrokenSym 1,1 end` protocol.
- **Wavefunction Decomposition**: Detailed Mulliken and Loewdin population analyses, Mayer bond order calculations, and molecular orbital coefficient extractions were performed on the converged ground-state wavefunctions.

---

## Detailed Computational Results and Discussion

### 1. Ground-State Spin and Electronic State Distinction

A quantitative comparison of the electronic energy states across both hybrid (B3LYP-D3BJ) and pure GGA (PBE-D3BJ) functionals is presented in Table 1.

#### Table 1: Electronic Energies and Spin Properties for Candidate States of Complex 4

| Method / State | Total Energy ($E_{\text{elec}} + E_{\text{disp}}$, Hartree) | Dispersion $E_{\text{disp}}$ (Hartree) | $\Delta E$ (Hartree) | $\Delta E$ (kcal/mol) | $\Delta E$ (eV) | $\langle S^2 \rangle$ | Converged State Character |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **B3LYP-D3BJ** | | | | | | | |
| Closed-Shell Singlet (CSS) | **$-5967.414931$** | $-0.514895$ | $0.000000$ | **$0.00$** | **$0.000$** | $0.0000$ | Diamagnetic closed-shell ($^1\text{A}_1$) |
| Broken-Symmetry Singlet (BSS) | **$-5967.414932$** | $-0.514895$ | $-0.000001$ | **$-0.001$** | **$-0.000$** | $0.0000$ | Spontaneously collapsed to CSS |
| Triplet ($S = 1$) | **$-5967.361950$** | $-0.514895$ | $+0.052981$ | **$+33.25$** | **$+1.442$** | $2.0542$ | Ligand-centered triplet ($^3\text{A}$) |
| **PBE-D3BJ** | | | | | | | |
| Closed-Shell Singlet (CSS) | **$-5964.610092$** | $-0.308609$ | $0.000000$ | **$0.00$** | **$0.000$** | $0.0000$ | Diamagnetic closed-shell ($^1\text{A}_1$) |
| Broken-Symmetry Singlet (BSS) | **$-5964.610092$** | $-0.308609$ | $+0.000000$ | **$+0.000$** | **$+0.000$** | $0.0000$ | Spontaneously collapsed to CSS |
| Triplet ($S = 1$) | **$-5964.564604$** | $-0.308609$ | $+0.045488$ | **$+28.54$** | **$+1.238$** | $2.0115$ | Ligand-centered triplet ($^3\text{A}$) |

#### Analysis of State Stability and Spin Behavior
- **Absence of Open-Shell Diradical Character**: When an unrestricted broken-symmetry singlet guess was provided (`BrokenSym 1,1`), the SCF optimization in both B3LYP and PBE iterations converged smoothly back to the symmetric, spin-paired closed-shell singlet wavefunction ($\langle S^2 \rangle = 0.0000$). The energy difference between the BSS trial and the restricted CSS is $-0.0009\text{ kcal/mol}$ (B3LYP) and $+0.0002\text{ kcal/mol}$ (PBE), which represents numerical convergence noise. This unequivocally confirms that the singlet wavefunction is electronically stable against spin-symmetry breaking and that no diradicaloid or open-shell singlet minimum exists.
- **Energy Penalty for Triplet Excitation**: Excitation to the triplet state is strongly endothermic by $+33.25\text{ kcal/mol}$ ($1.44\text{ eV}$) at the B3LYP-D3BJ level and $+28.54\text{ kcal/mol}$ ($1.24\text{ eV}$) at the PBE-D3BJ level. The close agreement between hybrid and GGA functionals demonstrates that the singlet ground state assignment is robust and insensitive to the fraction of exact Hartree-Fock exchange.
- **Nature of the Triplet State**: Analysis of the atomic spin densities in the converged triplet state demonstrates that the unpaired electrons are not localized in metal $d$-orbitals (the net spin population on nickel is merely $-0.0638$). Instead, the spin density is distributed across the conjugated carbon skeleton of the fused carbaporphyrin ring (e.g., C17 has $+0.27$, C58 has $+0.20$, C33 has $-0.10$). Thus, the lowest triplet state corresponds to a ligand-centered $\pi \to \pi^*$ diradical rather than a metal-centered $d \to d$ excitation.

---

### 2. Principal Coordination Environments and Metal–Ligand Bonding

The structural parameters and bonding metrics characterizing the pseudo-octahedral coordination center are summarized in Table 2.

#### Table 2: Geometric and Mayer Bonding Metrics for the Nickel Coordination Center

| Coordination Channel | Coordinating Atoms | Bond Distance ($\text{\AA}$) | Bond Angle ($^\circ$) | Mayer Bond Order | Covalent / Dative Description |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Axial Channel** | $\text{Ni}-\text{Cl}3$ | $2.1624$ | — | $0.8791$ | Strong covalent $\sigma$-bonding |
| | $\text{Ni}-\text{Cl}5$ | $2.1619$ | — | $0.8797$ | Strong covalent $\sigma$-bonding |
| | $\text{Cl}3-\text{Ni}-\text{Cl}5$ | — | $168.61$ | — | Trans-axial orientation (slight ruffling tilt) |
| **Equatorial Channel** | $\text{Ni}-\text{C}49$ | $1.8945$ | — | $0.9622$ | Highly covalent carbanion $\sigma$-bond |
| | $\text{Ni}-\text{C}59$ | $1.8942$ | — | $0.9625$ | Highly covalent carbanion $\sigma$-bond |
| | $\text{Ni}-\text{N}7$ | $2.0045$ | — | $0.5357$ | Moderate covalent/dative imine bond |
| | $\text{Ni}-\text{N}9$ | $2.0041$ | — | $0.5358$ | Moderate covalent/dative imine bond |
| | $\text{N}7-\text{Ni}-\text{N}9$ | — | $92.15$ | — | Cis-nitrogen equatorial bite angle |
| | $\text{C}49-\text{Ni}-\text{C}59$ | — | $87.14$ | — | Cis-carbon equatorial bite angle |
| | $\text{N}9-\text{Ni}-\text{C}49$ | — | $90.36$ | — | Adjacent N-C equatorial angle |
| | $\text{N}7-\text{Ni}-\text{C}59$ | — | $90.36$ | — | Adjacent N-C equatorial angle |
| | *trans* $\text{N}7-\text{Ni}-\text{C}49$ | — | $177.50$ | — | Near-linear trans equatorial axis |
| | *trans* $\text{N}9-\text{Ni}-\text{C}59$ | — | $177.49$ | — | Near-linear trans equatorial axis |
| **Macrocycle Carbonyl** | $\text{C}90=\text{O}74$ | $1.228$ | — | $2.1854$ | Localized meso-carbonyl double bond |
| **Total Nickel Valence** | $\text{Ni}$ Center | — | — | **$4.9465$** | Total Mayer bonded valence |

#### Spatial Orbital Mixing and Molecular Orbital Decomposition
The frontier molecular orbitals were analyzed by projecting their canonical wavefunction coefficients onto the atomic centers (Table 3).

#### Table 3: Molecular Orbital Energy and Percentage Composition for Frontier MOs (B3LYP-D3BJ)

| MO Index | Orbital Label | Occ. | Energy (eV) | $\% \text{Ni}$ | $\% \text{Cl}_{\text{ax}}$ (total) | $\% \text{N}_{\text{eq}}$ (total) | $\% \text{C}_{\text{eq}}$ (total) | $\% \text{O}74$ | Dominant Character and Physical Assignment |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **336** | HOMO-2 | $2.0$ | $-5.68$ | $37.5\%$ | $43.4\%$ | $0.1\%$ | $1.4\%$ | $1.0\%$ | **Axial $\text{Ni}(3d)-\text{Cl}(3p)$ bonding $\sigma/\pi$ channel** ($d_{x^2-y^2}/d_{xz}$) |
| **337** | HOMO-1 | $2.0$ | $-5.39$ | $17.9\%$ | $5.3\%$ | $1.1\%$ | $1.6\%$ | $1.2\%$ | **Metal–macrocycle mixed $\pi$-bonding channel** |
| **338** | **HOMO** | $2.0$ | $-5.26$ | **$3.9\%$** | $1.9\%$ | $0.1\%$ | $8.6\%$ | $0.0\%$ | **Pure macrocyclic $\pi$-system** (delocalized over fused aryl rings) |
| **339** | **LUMO** | $0.0$ | $-3.23$ | **$0.2\%$** | $3.6\%$ | $10.9\%$ | $5.7\%$ | **$9.1\%$** | **Ligand $\pi^*$-system** with significant meso-$\text{C}=\text{O}$ participation ($\text{C}90: 7.2\%$) |
| **340** | LUMO+1 | $0.0$ | $-2.94$ | $1.9\%$ | $0.8\%$ | $4.0\%$ | $7.0\%$ | $0.0\%$ | **Macrocyclic $\pi^*$-orbital** delocalized over carbaporphyrin perimeter |
| **341** | LUMO+2 | $0.0$ | $-2.19$ | **$42.9\%$** | **$34.7\%$** | $2.7\%$ | $8.1\%$ | $0.0\%$ | **$\text{Ni}(e_g^*)-\text{Ligand}$ $\sigma^*$ antibonding**: $\text{Ni}(d_{xy}) + \text{Ni}(d_{z^2})$ |

Key physical insights from orbital analysis:
1. **Axial Channel Participation**: The axial chlorides participate heavily in molecular bonding. MO 336 (HOMO-2) contains $43.4\%$ axial chloride character and $37.5\%$ nickel character, representing a strong covalent $\sigma/\pi$ interaction. The unoccupied counterpart, MO 341 (LUMO+2), represents the strongly antibonding $\text{Ni}(e_g^*)$ channel, where the nickel $d_{z^2}$ ($9.6\%$) and $d_{xy}$ ($26.1\%$) orbitals mix antibondingly with axial Cl $3p$ ($34.7\%$) and equatorial donor orbitals ($10.8\%$).
2. **Equatorial Channel Participation**: The equatorial $\text{Ni}-\text{C}$ bonds (Mayer BO $= 0.962$) are much stronger than the $\text{Ni}-\text{N}$ bonds (Mayer BO $= 0.536$). The two carbanionic donors (C49, C59) form strong $\sigma$-bonds with nickel $d$-orbitals in deep occupied valence MOs.
3. **Meso-Carbonyl Role**: The meso-carbonyl $\pi^*_{C=O}$ orbital mixes prominently into the LUMO (MO 339), providing an effective low-energy electron acceptor reservoir for the conjugated macrocycle.

---

### 3. Formal Valence Account vs. Calculated Electronic Structure

To establish a self-consistent formal valence account, the total molecular charge ($Q_{\text{tot}} = 0$) must equal the algebraic sum of the formal oxidation states of the metal and ligands:
$$Q_{\text{tot}} = q_{\text{formal}}(\text{Ni}) + \sum q_{\text{formal}}(\text{ligands})$$

#### Ligand Classification and Valence Bookkeeping
1. **Axial Chloride Ligands**: Chlorides are universally treated as standard closed-shell anionic ligands ($\text{Cl}^-$, formal charge $-1$ each, donating 2 electrons as an X-type ligand). The two axial chlorides contribute a combined formal charge of $-2$.
2. **Equatorial Fused Carbaporphyrin Framework**:
   - The organic fragment has composition $\text{C}_{87}\text{H}_{72}\text{N}_2\text{O}$.
   - Degree analysis of the coordination donors reveals that both donor carbons C49 and C59 have degree 2 in the organic framework with zero attached hydrogens. In a classical closed-shell organic skeleton, each 2-coordinate carbon requires two electrons to complete its valence shell, corresponding to two deprotonated carbanions ($C^-$).
   - The two nitrogen donors (N7, N9) are connected to two carbon neighbors each (C10/C40 and C34/C42) and act as neutral 2-electron imine/pyridine-type donors (L-type).
   - Consequently, the fused carbaporphyrin ligand is formally an **$L_2X_2$ dianionic macrocycle ($L^{2-}$, formal charge $-2$)**.
3. **Formal Nickel Oxidation State**:
   $$0 = q_{\text{formal}}(\text{Ni}) + 2(-1) + (-2) \implies q_{\text{formal}}(\text{Ni}) = +4$$
   This yields a formal **Nickel(IV)** assignment with a $d^6$ valence electron count ($[\text{Ar}]3d^6$).

#### Relation to the Calculated Electronic Structure
- In an octahedral ligand field ($O_h$ or its $C_{2v}$ subgroup), a $d^6$ configuration can adopt either a high-spin ($t_{2g}^4 e_g^2$, $S = 2$) or low-spin ($t_{2g}^6 e_g^0$, $S = 0$) configuration.
- The strong-field ligand environment provided by the two carbanions and the tetradentate macrocycle induces a very large crystal-field splitting ($\Delta_o$).
- As predicted by crystal field theory for low-spin $d^6$, all six valence electrons occupy the lower-lying $t_{2g}$-like orbitals, yielding a diamagnetic closed-shell singlet ground state ($S = 0, ^1\text{A}_1$) with completely empty $e_g$-like $\sigma^*$ antibonding orbitals.
- The computed electronic structure perfectly matches this model: the lowest unoccupied metal-centered orbital (MO 341, LUMO+2) is precisely the $e_g$-like $\sigma^*$ orbital with $42.9\%$ Ni character ($d_{xy} + d_{z^2}$), while the lower metal $d$-orbitals are fully occupied.

---

### 4. Physical Oxidation State Limitations and Macrocycle Non-Innocence

While formal charge bookkeeping unambiguously assigns $\text{Ni(IV)}$ ($d^6$), fundamental physical and computational limitations prevent equating this formal number with an actual physical oxidation state:

1. **Fractional Atomic Charges vs. Formal Oxidation Numbers**:
   - Formal oxidation state is an idealized bookkeeping concept based on the hypothetical heterolytic cleavage of all metal-ligand bonds.
   - In stark contrast, physical atomic populations reflect real-space electron densities:
     - **Nickel Loewdin charge**: **$-0.070$**
     - **Nickel Mulliken charge**: **$-0.162$**
     - **Axial Chloride Loewdin charge**: **$-0.118$**
     - **Axial Chloride Mulliken charge**: **$-0.218$**
     - **Equatorial Carbon Loewdin charge**: **$+0.011$**
   - The nickel atom carries a virtually neutral (or slightly negative) net charge rather than $+4.0$. This is a direct manifestation of **Pauling's electroneutrality principle**: in complexes containing highly polarizable, strong-donor ligands (such as carbanions and chlorides), massive $\sigma$-electron density is donated into the metal center, neutralizing the positive charge.

2. **Total $d$-Electron Occupation and Covalency**:
   - The total Mulliken $3d$ electron population on nickel is **$8.31$ electrons**, far greater than the formal $d^6$ count.
   - The individual $d$-orbital populations are:
     $$d_{xz}^{1.94} \quad d_{yz}^{1.92} \quad d_{x^2-y^2}^{1.88} \quad d_{xy}^{1.33} \quad d_{z^2}^{1.24}$$
   - The $t_{2g}$-like orbitals ($d_{xz}, d_{yz}, d_{x^2-y^2}$) hold nearly 2.0 electrons each, while the $\sigma$-bonding counterparts ($d_{xy}, d_{z^2}$) hold substantial electron density ($1.24$–$1.33$) due to strong covalent mixing with the chloride $3p$ and carbanion $2p$ orbitals.
   - The total nickel Mayer valence of **$4.95$** quantitatively proves that the six coordination bonds are predominantly covalent sharing networks rather than electrostatic ionic contacts.

3. **Macrocyclic Ligand Non-Innocence**:
   - The frontier orbitals are decisively ligand-centered:
     - **HOMO (MO 338)**: $96.1\%$ ligand $\pi$, $3.9\%$ Ni.
     - **LUMO (MO 339)**: $98.1\%$ ligand $\pi^*$, $0.2\%$ Ni.
   - Redox chemistry in this complex is energetically buffered by the fused carbaporphyrin macrocycle: one-electron oxidation would remove an electron from the ligand-based HOMO, generating a ligand $\pi$-cation radical rather than a $\text{Ni(V)}$ center. Likewise, one-electron reduction would add an electron into the ligand-based LUMO (with meso-carbonyl stabilization), generating a ligand $\pi$-anion radical rather than a $\text{Ni(III)}$ center.
   - The carbaporphyrin framework acts as a **redox-non-innocent ligand** that stabilizes the formally high-valent $\text{Ni(IV)}$ core through extensive covalent back-donation and buffer capacity.

---

## Traceability to Generated Artifacts

Every claim, quantity, and interpretation in this report is traceable to verifiable calculation outputs in the workspace:

1. **Supplied Input Identity**:
   - `data/complex4_identity.json` (SHA256: `7f3651174cf9a9a74ceaf30eca09e511f22a5632dc8f3de8fe69c301adc70c0b`)
2. **Optimized Stationary Geometry**:
   - `outputs/complex4_xtbopt.xyz` (SHA256: `d42baa05c0a59dee11d0b3fe37cd6ae68dd46c7715dd3930558dd07f83948649`)
   - `outputs/execution_jobs/job_1c88a769d8a24878b0a9e18590ed3cec/outputs/coordination_analysis.json` (SHA256: `250dd6140a75e0bf4330905b519784d11cf1e78c100759d511dd1e1d6e9736f0`)
3. **B3LYP-D3BJ Quantum Chemistry Outputs**:
   - Closed-Shell Singlet: `outputs/execution_jobs/job_4d70c03561724a10881cc24e5b6c46bb/stdout.log` (SHA256: `23f7a831c7dbd6d18a44cc0bb81832abc00ae9ef4c455cc5650aeb492ed7931c`)
   - High-Spin Triplet: `outputs/execution_jobs/job_22a9ea74723045b6b60dbdf0585246b5/stdout.log` (SHA256: `542665de5069f0aca273a271a3c1159dc4b57e11639a364bf623412124df4298`)
   - Broken-Symmetry Singlet: `outputs/execution_jobs/job_097e430499ab404a92bccb6e1e5d5411/stdout.log` (SHA256: `4f7af259edc674bea955759a841aaa24c7d4693f74cfe1efa24bc34d7eaac0e0`)
4. **PBE-D3BJ Quantum Chemistry Outputs**:
   - Closed-Shell Singlet: `outputs/execution_jobs/job_22b3c13b89f34f778ece5af2ecaf7169/stdout.log` (SHA256: `91bfd03be30a5662d5f1464057eabeb7534c590a887f7bda809cf06d79222469`)
   - High-Spin Triplet: `outputs/execution_jobs/job_b3fd8c38dc2543a688eadb7fb00074f3/stdout.log` (SHA256: `de9dee75594ed0a554e895e1c7ae1e2893019df0be6a09f2d2f9d4b23185274d`)
   - Broken-Symmetry Singlet: `outputs/execution_jobs/job_90c9e5e633e44ddc8603b99af77945a9/stdout.log` (SHA256: `3d0db3599d3ea2544df6a848d1ef274c0a5ff56f6da9c737fc10724ff3a2c728`)
5. **Electronic State and MO Analysis Data**:
   - Electronic State Parsing: `outputs/execution_jobs/job_816ce1b45c7843d1b7d0691a1b837f91/outputs/parsed_states.json` (SHA256: `ae0545f12a8b86182477bf1a6cbd2dc256424fdb8ce11b34b3e8d9729928c03f`)
   - Frontier MO Details: `outputs/execution_jobs/job_89b79fbcf605409b8ec6313c27a7d1c9/outputs/frontier_mo_details.json` (SHA256: `324586c739e1f0567da6263795ccb6469aa470a55a52dbfed5c2c6f3b4821c43`)
6. **Structured Submission Record**:
   - `report/results.json`

---

## Explicit Scientific Limitations

1. **Environmental and Medium Approximations**:
   The calculations reflect an isolated molecule in the gas phase. In solution or crystalline phases, dielectric screening, counterion interactions, and potential coordination equilibria (e.g., dissociation of axial chloride ligands to form 5-coordinate $[Ni(L)Cl]^+$) could occur.
2. **Single-Geometry Electronic Reference**:
   The electronic state comparisons were computed as single points on the GFN2-xTB relaxed stationary geometry. While the GFN2-xTB geometry accurately reproduces characteristic pseudo-octahedral bond metrics, minor geometry relaxations in the triplet state may lower its vertical excitation energy by a few kcal/mol; however, the $>28\text{ kcal/mol}$ gap ensures the singlet remains the definitive ground state.
3. **Partitioning Conventions**:
   Mulliken, Loewdin, and Mayer indices are basis-set-dependent Hilbert-space projections. While they offer indispensable physical insight into covalent bonding trends and orbital mixing, they do not constitute quantum mechanical observables.
4. **Vibrational and Thermal Free Energy Scope**:
   Thermal vibrational free energies ($G_{\text{corr}}$) were outside scope; all reported state comparisons are strictly referenced to consistently defined electronic energies with Becke-Johnson damped D3 dispersion corrections.
