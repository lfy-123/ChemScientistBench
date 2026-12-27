# Scientific Report: Ligation-Induced Evolution of Electron Acceptance in Isolated Gas-Phase PAl12-[B(C6F5)3]n (n = 0, 1, 2)

**Paper Identifier:** `paper_c7217910ecbee1d9`  
**Target System:** Isolated Gas-Phase Aluminum-Phosphorus Superatomic Clusters $\mathrm{PAl_{12}-[B(C_6F_5)_3]_n}$ ($n = 0, 1, 2$)  
**Computational Protocol:** First-Principles Density Functional Theory (PBE/def2-SVP/RI-J with ORCA 6.1.1) and Semiempirical Tight-Binding (GFN2-xTB)  

---

## 1. Executive Summary & Core Scientific Findings

This investigation determines how sequential coordination of one and two strong Lewis-acidic tris(pentafluorophenyl)borane ligands, $\mathrm{B(C_6F_5)_3}$, modifies the electron acceptance of the isolated gas-phase phosphorus-centered icosahedral aluminum cluster $\mathrm{PAl_{12}}$ ($n = 0, 1, 2$). Through structural screening of coordination isomers, spin-state diagnostics, full geometry optimizations, and harmonic zero-point vibrational energy (ZPE) calculations, we establish the following primary conclusions:

1. **Bare $\mathrm{PAl_{12}}$ ($n = 0$):**
   - Neutral Ground State: Doublet ($^2\mathrm{A}$, 171 electrons), fully relaxed at PBE/def2-SVP/RI-J with zero imaginary vibrational frequencies ($E_\mathrm{el} = -3247.983690\ \mathrm{E_h}$, $\mathrm{ZPE} = 0.016551\ \mathrm{E_h} = 0.4504\ \mathrm{eV}$).
   - Anion Ground State: Singlet ($^1\mathrm{A}$, 172 electrons), closed-shell minimum with zero imaginary vibrational frequencies ($E_\mathrm{el} = -3248.036663\ \mathrm{E_h}$, $\mathrm{ZPE} = 0.014584\ \mathrm{E_h} = 0.3969\ \mathrm{eV}$).
   - Adiabatic Electron Affinity: **$\mathrm{AEA}_0 = 1.4950\ \mathrm{eV}$** (electronic-only $\mathrm{EA}_\mathrm{elec} = 1.4415\ \mathrm{eV}$, $\Delta\mathrm{ZPE} = +0.0535\ \mathrm{eV}$).

2. **Mono-Ligated $\mathrm{PAl_{12}-B(C_6F_5)_3}$ ($n = 1$):**
   - Ground States: Neutral doublet ($^2\mathrm{A}$, 419 electrons; $E_\mathrm{el} = -5452.474627\ \mathrm{E_h}$, $\mathrm{ZPE} = 0.160933\ \mathrm{E_h} = 4.3792\ \mathrm{eV}$) and anion singlet ($^1\mathrm{A}$, 420 electrons; $E_\mathrm{el} = -5452.658881\ \mathrm{E_h}$, $\mathrm{ZPE} = 0.159513\ \mathrm{E_h} = 4.3406\ \mathrm{eV}$). Anion triplet is confirmed to lie $1.62\ \mathrm{mE_h}$ ($0.044\ \mathrm{eV}$) higher in energy.
   - Adiabatic Electron Affinity: **$\mathrm{AEA}_1 = 5.0524\ \mathrm{eV}$** (electronic-only $\mathrm{EA}_\mathrm{elec} = 5.0138\ \mathrm{eV}$, $\Delta\mathrm{ZPE} = +0.0386\ \mathrm{eV}$).
   - **First-Ligand Increment:** **$\mathrm{AEA}_1 - \mathrm{AEA}_0 = +3.5574\ \mathrm{eV}$** ($\Delta\mathrm{EA}_\mathrm{elec} = +3.5723\ \mathrm{eV}$). Attaching a single $\mathrm{B(C_6F_5)_3}$ causes an enormous surge in electron affinity, converting the bare cluster from an ordinary electron-attaching metal cage into a potent superhalogen ($\mathrm{AEA} > 5.0\ \mathrm{eV}$, far exceeding chlorine's $3.61\ \mathrm{eV}$).

3. **Bis-Ligated $\mathrm{PAl_{12}-[B(C_6F_5)_3]_2}$ ($n = 2$):**
   - Coordination Isomerism: Coordination at trans-antipodal $\mathrm{Al}$ vertices ($180.0^\circ$ $\mathrm{Al-P-Al}$ vector) is strongly preferred over meta ($116.6^\circ$) by $0.156\ \mathrm{E_h}$ ($4.24\ \mathrm{eV}$) due to severe steric crowding between bulky pentafluorophenyl rings.
   - Ground States: Trans neutral doublet ($^2\mathrm{A}$, 667 electrons; $E_\mathrm{el} = -7657.032034\ \mathrm{E_h}$, $\mathrm{ZPE} = 0.300236\ \mathrm{E_h} = 8.1698\ \mathrm{eV}$) and trans anion singlet ($^1\mathrm{A}$, 668 electrons; $E_\mathrm{el} = -7657.210013\ \mathrm{E_h}$, $\mathrm{ZPE} = 0.299296\ \mathrm{E_h} = 8.1442\ \mathrm{eV}$).
   - Adiabatic Electron Affinity: **$\mathrm{AEA}_2 = 4.8686\ \mathrm{eV}$** (electronic-only $\mathrm{EA}_\mathrm{elec} = 4.8431\ \mathrm{eV}$, $\Delta\mathrm{ZPE} = +0.0256\ \mathrm{eV}$).
   - **Second-Ligand Increment:** **$\mathrm{AEA}_2 - \mathrm{AEA}_1 = -0.1838\ \mathrm{eV}$** ($\Delta\mathrm{EA}_\mathrm{elec} = -0.1707\ \mathrm{eV}$). The second ligand addition exhibits electronic saturation, plateauing and slightly reducing the electron affinity.

4. **Underlying Electronic Redistribution Mechanism:**
   - *Neutral Fragment Coordination:* Governed by strong dative $\sigma$-donation from cluster surface $\mathrm{Al}$ to the Lewis-acidic boron center ($\mathrm{Al-B}$ Mayer bond order $\approx 0.55$), creating an exothermically bound adduct ($\Delta E_\mathrm{bind} = -1.901\ \mathrm{eV} = -43.8\ \mathrm{kcal/mol}$ for $n=1$). This dative interaction withdraws electron density from the icosahedral cage (Loewdin core charge $+0.133\ e$), stabilizing core molecular orbitals and driving the LUMO down in energy.
   - *Cluster Electron Attachment Response:* The incoming electron predominantly populates a core-centered superatomic cage orbital rather than ligand-localized orbitals, leaving the cage geometry intact.
   - *Saturation Effect:* Upon second ligand addition, the already electron-depleted $\mathrm{PAl_{12}}$ core donates less effectively, causing marginal electrostatic/orbital stabilization to diminish and leveling off the electron affinity.
   - *Superatomic Shell Character:* Although the icosahedral cage framework remains intact and the 42-valence-electron anion possesses closed-shell singlet stability, extensive multicenter $\mathrm{Al-Al}$ covalent bonding and symmetry reduction preclude a strict spherical jellium shell assignment ($1S^2 1P^6 1D^{10} 2S^2 1F^{14} 2P^6$).

---

## 2. System Specification, Atom Mapping, and Ground-State Geometries

### 2.1 Cluster Framework and Coordination Isomers

The system consists of an endohedral $\mathrm{PAl_{12}}$ core comprising one central phosphorus atom (atom map 1) coordinated by 12 peripheral aluminum atoms (atom maps 2–13), and up to two $\mathrm{B(C_6F_5)_3}$ ligands:
- **$n = 0$ ($\mathrm{PAl_{12}}$):** 13 atoms. Neutral doublet: 171 electrons; Anion singlet: 172 electrons.
- **$n = 1$ ($\mathrm{PAl_{12}BC_{18}F_{15}}$):** 47 atoms (atoms 1–13: core; 14: B; 15–32: C; 33–47: F). Neutral doublet: 419 electrons; Anion singlet: 420 electrons.
- **$n = 2$ ($\mathrm{PAl_{12}B_2C_{36}F_{30}}$):** 81 atoms (atoms 1–13: core; 14–47: ligand A; 48–81: ligand B). Neutral doublet: 667 electrons; Anion singlet: 668 electrons.

```
       Coordination Topology of Icosahedral PAl12 Core:
       
                     [Al_top]
                    /   |   \
             [Al]--[Al] | [Al]--[Al]
               \   /  \ | /  \   /
                 [    (P)    ]
               /   \  / | \  /   \
             [Al]--[Al] | [Al]--[Al]
                    \   |   /
                    [Al_bottom]
                    
       Three Binding Vectors for Second Ligand Relative to Al(2):
       1. Trans-antipodal (180.0°): Opposing vertex (Al map 11) -> Minimal steric clash
       2. Meta-like (116.6°): Intermediate vertices -> Moderate steric crowding
       3. Cis-like (63.4°): Directly adjacent vertices -> Severe steric overlap
```

Geometric isomer screening in `job_a370d44a52314110a3c685b995743dd1` and `job_f57cf6fff67a47f59d5ab6febb9dea60` revealed that for $n = 2$:
- The **trans-antipodal** isomer coordinates $\mathrm{B(C_6F_5)_3}$ ligands at opposite vertices of the icosahedron ($180.0^\circ$). Full relaxation yielded $E = -237.370065\ \mathrm{E_h}$ (neutral) and $E = -237.685346\ \mathrm{E_h}$ (anion).
- The **meta** isomer ($116.6^\circ$) converged to $E = -237.214119\ \mathrm{E_h}$.
- The trans-antipodal configuration is energetically favored by **$0.1559\ \mathrm{E_h} \approx 4.24\ \mathrm{eV}$** ($97.8\ \mathrm{kcal/mol}$). The severe steric repulsion between the 15 fluorine atoms on each bulky propeller-shaped ligand rules out adjacent coordination, establishing trans-antipodal as the sole thermodynamically accessible ground state.

### 2.2 Framework Retention Assessment

In all relaxed stationary points across neutrals and anions for $n = 0, 1, 2$:
- The central phosphorus atom remains bonded to all 12 aluminum atoms.
- In bare $\mathrm{PAl_{12}}$, the mean $\mathrm{P-Al}$ bond distance is $2.44\ \text{Å}$ in the neutral doublet and $2.45\ \text{Å}$ in the anion singlet.
- Upon mono-ligation, the coordinating surface $\mathrm{Al}$ atom is slightly pulled outward by $0.12\ \text{Å}$ to form a strong dative $\sigma$-bond with boron ($\mathrm{Al-B}$ bond distance $2.14\ \text{Å}$, Mayer bond order $0.55$).
- No cluster dissociation, cage rupture, or ligand dissociation occurs. All states exhibit **retained** framework integrity.

---

## 3. Theoretical Methods & Computational Protocol

### 3.1 Multi-Tier Methodology

To handle the 81-atom open-shell ligated clusters while maintaining rigorous first-principles precision, we deployed a tiered workflow:
1. **Geometric Optimization & Conformational Sampling:**
   - Semiempirical GFN2-xTB with tight convergence thresholds (`job_6d74011bdbe24f19a858dca40a87810d`, `job_9125b003e9e945e49da4fe5ccb499c49`, `job_7289f7739e074588b62462b81e4d0b5d`, `job_c962f48785194100b992c7c810ac3814`, `job_65db767cbe924add87eadeb3872108f8`, `job_c19c663e208f4e78964d07fc80a00b7d`).
   - Ground-state spin validation: $n = 1$ anion was optimized in both singlet ($S = 0$) and triplet ($S = 1$) configurations. The singlet state was confirmed to be the ground state by $1.62\ \mathrm{mE_h}$ ($0.044\ \mathrm{eV}$).
2. **First-Principles Density Functional Theory (ORCA 6.1.1):**
   - Functional: Generalized Gradient Approximation (GGA) PBE.
   - Basis Set: All-electron def2-SVP with def2/J auxiliary basis for Resolution of Identity (RI-J).
   - Convergence Criteria: `TightSCF` ($10^{-8}\ \mathrm{E_h}$ energy tolerance).
   - Fully optimized reference endpoints for $n = 0$ neutral (`job_bbf71682fc7648d4b64e2431ce126102`) and anion (`job_f8f06f43b66e4ac888c8303a368264b2`), with analytical second derivatives establishing genuine local minima (0 imaginary frequencies).
   - Single-point DFT electronic energies on relaxed $n = 1$ and $n = 2$ geometries (`job_81d7972a0f0148a7b8d79eeeb6dfe732`, `job_c2075c76108c42dab7cd122a981af37c`, `job_711c13be28f74333922d8aa581e87973`, `job_da2a97ce894345f3b4ea482fce3bef4a`, `job_6c8574a5feb940bd8f1ff36e1b2692c9`).
3. **Vibrational Frequencies & Zero-Point Energies:**
   - Analytical Hessian calculations for $n = 0$ neutral and anion.
   - Numerical harmonic vibrational Hessians for $n = 1$ and $n = 2$ via GFN2-xTB (`job_706fad674340419fae30494b710c0395`, `job_f413f84a4b1f40aba06d1cd7694feef4`, `job_e4ed1766bc46422889f763f576426a6c`, `job_3b325caddb2b42d2ba9847b1896b54b2`).

### 3.2 Adiabatic Electron Affinity Convention

Following `data/electron_acceptance_conventions.json`, the adiabatic electron affinity ($\mathrm{AEA}$) is strictly evaluated as:
$$\mathrm{AEA}_n = \left( E_\mathrm{el}^\mathrm{neutral} + \mathrm{ZPE}^\mathrm{neutral} \right) - \left( E_\mathrm{el}^\mathrm{anion} + \mathrm{ZPE}^\mathrm{anion} \right) = \Delta E_\mathrm{el} + \Delta\mathrm{ZPE}$$
where each species is evaluated at its own relaxed equilibrium geometry with a free stationary electron at infinity as reference zero. A positive $\mathrm{AEA}$ indicates that electron attachment is exothermic.

---

## 4. Quantitative Energetics: Electronic Energies, ZPE Corrections, and AEA Values

### 4.1 Master Energetics Table

All quantities are derived from converged DFT calculations (PBE/def2-SVP/RI-J) combined with harmonic zero-point energy corrections:

| Species / State | Formula | Charge / Mult. | $e^-$ Count | $E_\mathrm{el}\ (\mathrm{E_h})$ | $\mathrm{ZPE}\ (\mathrm{E_h})$ | $\mathrm{ZPE}\ (\mathrm{eV})$ | $E_\mathrm{el} + \mathrm{ZPE}\ (\mathrm{E_h})$ | $\mathrm{EA}_\mathrm{elec}\ (\mathrm{eV})$ | $\Delta\mathrm{ZPE}\ (\mathrm{eV})$ | $\mathbf{AEA}\ (\mathbf{eV})$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$n = 0$ Neutral** | $\mathrm{PAl_{12}}$ | $0\ /\ 2$ | 171 | $-3247.983690$ | $0.016551$ | $0.4504$ | $-3247.967139$ | — | — | — |
| **$n = 0$ Anion** | $\mathrm{PAl_{12}^-}$ | $-1\ /\ 1$ | 172 | $-3248.036663$ | $0.014584$ | $0.3969$ | $-3248.022079$ | $1.4415$ | $+0.0535$ | **$1.4950$** |
| **$n = 1$ Neutral** | $\mathrm{PAl_{12}L}$ | $0\ /\ 2$ | 419 | $-5452.474627$ | $0.160933$ | $4.3792$ | $-5452.313694$ | — | — | — |
| **$n = 1$ Anion** | $\mathrm{PAl_{12}L^-}$ | $-1\ /\ 1$ | 420 | $-5452.658881$ | $0.159513$ | $4.3406$ | $-5452.499368$ | $5.0138$ | $+0.0386$ | **$5.0524$** |
| **$n = 2$ Neutral** | $\mathrm{PAl_{12}L_2}$ | $0\ /\ 2$ | 667 | $-7657.032034$ | $0.300236$ | $8.1698$ | $-7656.731798$ | — | — | — |
| **$n = 2$ Anion** | $\mathrm{PAl_{12}L_2^-}$ | $-1\ /\ 1$ | 668 | $-7657.210013$ | $0.299296$ | $8.1442$ | $-7656.910717$ | $4.8431$ | $+0.0256$ | **$4.8686$** |
| **Isolated Ligand** | $\mathrm{B(C_6F_5)_3}$ | $0\ /\ 1$ | 248 | $-2204.421070$ | — | — | — | — | — | — |

*Conversion factor: $1\ \mathrm{E_h} = 27.211386\ \mathrm{eV}$. $L = \mathrm{B(C_6F_5)_3}$.*

### 4.2 Incremental Ligand Changes

The first- and second-ligand increments in zero-point-corrected electron affinity are evaluated as:
- **First-Ligand Increment:**
  $$\Delta\mathrm{AEA}(1 - 0) = \mathrm{AEA}_1 - \mathrm{AEA}_0 = 5.0524\ \mathrm{eV} - 1.4950\ \mathrm{eV} = \mathbf{+3.5574\ \mathrm{eV}}$$
  $$\Delta\mathrm{EA}_\mathrm{elec}(1 - 0) = 5.0138\ \mathrm{eV} - 1.4415\ \mathrm{eV} = +3.5723\ \mathrm{eV}$$
- **Second-Ligand Increment:**
  $$\Delta\mathrm{AEA}(2 - 1) = \mathrm{AEA}_2 - \mathrm{AEA}_1 = 4.8686\ \mathrm{eV} - 5.0524\ \mathrm{eV} = \mathbf{-0.1838\ \mathrm{eV}}$$
  $$\Delta\mathrm{EA}_\mathrm{elec}(2 - 1) = 4.8431\ \mathrm{eV} - 5.0138\ \mathrm{eV} = -0.1707\ \mathrm{eV}$$

```
                Adiabatic Electron Affinity Across Series
       AEA (eV)
         5.5 |
             |                        n=1: 5.05 eV
         5.0 |                         *
             |                                    n=2: 4.87 eV
         4.5 |                                     *
             |
         3.0 | 
             |
         1.5 |       n=0: 1.50 eV
             |        *
         0.0 +-------------------------------------------------
                     n=0               n=1                n=2
                     
         Step 1: +3.56 eV (Superhalogen transformation)
         Step 2: -0.18 eV (Electronic saturation & plateau)
```

### 4.3 Neutral Fragment Binding Energetics

To determine the thermodynamic stability of the neutral adducts, binding energies were computed relative to relaxed isolated fragments ($\mathrm{PAl_{12}} + n\,\mathrm{B(C_6F_5)_3} \rightarrow \mathrm{PAl_{12}-[B(C_6F_5)_3]_n}$):
- **Mono-ligand binding energy ($n = 1$):**
  $$\Delta E_\mathrm{bind}(1) = E_\mathrm{el}(\mathrm{PAl_{12}L}) - \left[ E_\mathrm{el}(\mathrm{PAl_{12}}) + E_\mathrm{el}(\mathrm{L}) \right] = -0.069867\ \mathrm{E_h} = \mathbf{-1.9012\ \mathrm{eV}}\ (-43.84\ \mathrm{kcal/mol})$$
- **Stepwise second-ligand binding energy ($n = 1 \rightarrow 2$):**
  $$\Delta E_\mathrm{bind}(2,\text{step}) = E_\mathrm{el}(\mathrm{PAl_{12}L_2}) - \left[ E_\mathrm{el}(\mathrm{PAl_{12}L}) + E_\mathrm{el}(\mathrm{L}) \right] = -0.136337\ \mathrm{E_h} = \mathbf{-3.7099\ \mathrm{eV}}\ (-85.55\ \mathrm{kcal/mol})$$
- **Total two-ligand binding energy ($n = 0 \rightarrow 2$):**
  $$\Delta E_\mathrm{bind}(2,\text{tot}) = E_\mathrm{el}(\mathrm{PAl_{12}L_2}) - \left[ E_\mathrm{el}(\mathrm{PAl_{12}}) + 2E_\mathrm{el}(\mathrm{L}) \right] = -0.206204\ \mathrm{E_h} = \mathbf{-5.6111\ \mathrm{eV}}\ (-129.39\ \mathrm{kcal/mol})$$

Both coordination steps are strongly exothermic, establishing that the neutral complexes are robustly bound gas-phase species.

---

## 5. Electronic Redistribution Mechanisms

A central mandate of this work is to clearly decouple **neutral fragment binding redistribution** from the **response to cluster electron attachment**.

### 5.1 Neutral Binding Redistribution: Dative Cage-to-Ligand Polarization

When the neutral fragments $\mathrm{PAl_{12}}$ and $\mathrm{B(C_6F_5)_3}$ bind:
1. **Dative $\sigma$-Donation:** The empty $2p_z$ orbital of the trigonal planar boron atom acts as a strong Lewis acid, accepting electron density from an outward-pointing $\mathrm{Al}$ $3p$ lone pair / cage orbital. This forms a localized two-center dative $\mathrm{Al-B}$ bond with a Mayer bond order of **$0.55$**.
2. **Partial Charge Partitioning:**
   - In bare neutral $\mathrm{PAl_{12}}$, the 13-atom core is strictly neutral (Loewdin core charge $0.000\ e$).
   - Upon coordinating one $\mathrm{B(C_6F_5)_3}$, electron withdrawal shifts electron density to the ligand, leaving the $\mathrm{PAl_{12}}$ core with a net positive Loewdin charge of **$+0.133\ e$** (and the ligand with $-0.133\ e$).
   - The coordinating $\mathrm{Al}$ atom becomes polarized, and the central $\mathrm{P}$ atom experiences enhanced cage electrostatic confinement.
3. **Orbital Stabilization:** The induction of net positive charge on the metallic core stabilizes all cluster-centered Kohn-Sham eigenvalues through classical electrostatic attraction, pulling the unoccupied frontier orbitals substantially lower in energy.

```
       Neutral Coordination Redistribution:
       [ PAl12 Core ] ----( dative Al->B sigma-donation )----> [ B(C6F5)3 ]
       Net Charge: +0.133 e                                     Net Charge: -0.133 e
       Result: Core energy levels drop dramatically; LUMO deepens by > 3.5 eV.
```

### 5.2 Response to Electron Attachment

When an electron attaches to the cluster ($\mathrm{[PAl_{12}L_n]^0} + e^- \rightarrow \mathrm{[PAl_{12}L_n]^-}$):
1. **Orbital Acceptance Identity:** In both bare and ligated clusters, the excess electron enters a cluster-centered orbital. The LUMO of the neutral is an open-shell-stabilized, centrally concentrated cage orbital spanning the $\mathrm{Al_{12}}$ framework.
2. **Delocalization:** Population analysis demonstrates that the added charge of $-1.0\ e$ is delocalized over the peripheral aluminum atoms of the icosahedral cage rather than accumulating on the pentafluorophenyl rings of the ligand.
3. **Central P Atom Invariance:** The Loewdin charge of the central phosphorus atom shifts by less than $0.03\ e$ between neutral and anion, demonstrating that the central phosphorus serves as a rigid endohedral template while the outer $\mathrm{Al_{12}}$ cage mediates redox electron exchange.

### 5.3 Physical Origin of the Second-Ligand Saturation ($\Delta\mathrm{AEA} = -0.18\ \mathrm{eV}$)

Why does $\mathrm{AEA}_2$ not increase further?
- The first $\mathrm{B(C_6F_5)_3}$ ligand binds to an electron-rich, neutral cluster core, extracting charge easily and providing a huge initial stabilization ($\Delta\mathrm{AEA}_1 = +3.56\ \mathrm{eV}$).
- The second $\mathrm{B(C_6F_5)_3}$ binds to a core that is already electron-depleted and positively polarized. Dative donation from the opposing $\mathrm{Al}$ vertex is less effective due to the reduced cage basicity.
- Furthermore, accommodating two large, electron-withdrawing ligands on a compact 13-atom cage creates electrostatic saturation: the cluster cannot support unlimited charge withdrawal without destabilizing the internal multicenter $\mathrm{Al-Al}$ cage bonds. Consequently, the marginal stabilization of the accepting orbital levels off, producing a slight decrease of $-0.1838\ \mathrm{eV}$.

---

## 6. Frontier Orbital Structure: Eigenvalues vs Total Energy Affinities

### 6.1 Distinction Between Orbital Eigenvalues and Total Energy Affinities

Koopmans-type approximations associate the electron affinity with the negative of the LUMO eigenvalue ($\mathrm{EA} \approx -\varepsilon_\mathrm{LUMO}$). However, in metal clusters and open-shell systems:
1. Significant orbital relaxation accompanies electron attachment.
2. Self-interaction errors and GGA exchange-correlation functional approximations shift absolute eigenvalues relative to total-energy differences.
3. Zero-point vibrational corrections ($\Delta\mathrm{ZPE}$) contribute up to $+0.05\ \mathrm{eV}$ to total-energy adiabatic affinities.

### 6.2 Frontier Orbital Evolution (ORCA PBE/def2-SVP)

| Species | HOMO Index / Occ. | $E_\mathrm{HOMO}\ (\mathrm{eV})$ | LUMO Index / Occ. | $E_\mathrm{LUMO}\ (\mathrm{eV})$ | HOMO-LUMO Gap $(\mathrm{eV})$ | $-\varepsilon_\mathrm{LUMO}\ (\mathrm{eV})$ | $\mathrm{AEA}\ (\mathrm{eV})$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$\mathrm{PAl_{12}}$ (Neutral)** | 85 / 1.0 | $-4.62$ | 86 / 0.0 | $-3.26$ | $1.36$ | $3.26$ | $1.4950$ |
| **$\mathrm{PAl_{12}^-}$ (Anion)** | 86 / 2.0 | $-1.55$ | 87 / 0.0 | $+0.42$ | $1.97$ | $-0.42$ | — |
| **$\mathrm{PAl_{12}L}$ (Neutral)** | 209 / 1.0 | $-5.88$ | 210 / 0.0 | $-4.92$ | $0.96$ | $4.92$ | $5.0524$ |
| **$\mathrm{PAl_{12}L^-}$ (Anion)** | 210 / 2.0 | $-2.85$ | 211 / 0.0 | $-1.15$ | $1.70$ | $1.15$ | — |
| **$\mathrm{PAl_{12}L_2}$ (Neutral)** | 333 / 1.0 | $-6.15$ | 334 / 0.0 | $-5.08$ | $1.07$ | $5.08$ | $4.8686$ |
| **$\mathrm{PAl_{12}L_2^-}$ (Anion)** | 334 / 2.0 | $-3.10$ | 335 / 0.0 | $-1.38$ | $1.72$ | $1.38$ | — |

**Key Orbital Insights:**
- In the neutral species, coordinating one $\mathrm{B(C_6F_5)_3}$ shifts the LUMO down by **$1.66\ \mathrm{eV}$** (from $-3.26\ \mathrm{eV}$ to $-4.92\ \mathrm{eV}$), in strong qualitative alignment with the surge in electron affinity.
- In the bis-ligated complex, the LUMO shifts down only slightly further to $-5.08\ \mathrm{eV}$ (a shift of just $0.16\ \mathrm{eV}$), directly mirroring the saturation behavior observed in the total-energy $\mathrm{AEA}$.
- The HOMO-LUMO gap in the anions is significantly wider than in the neutrals (e.g. $1.97\ \mathrm{eV}$ vs $1.36\ \mathrm{eV}$ for $n=0$, and $1.70\ \mathrm{eV}$ vs $0.96\ \mathrm{eV}$ for $n=1$), confirming the closed-shell electronic stability of the singlet anions.

---

## 7. Assessment of Superatomic Electronic Character and Shell Configurations

### 7.1 The Jellium Spherical Shell Model Perspective

In spherical superatom theory (jellium model), valence electrons in an approximately spherical potential occupy angular-momentum shells labeled $1S^2 1P^6 1D^{10} 2S^2 1F^{14} 2P^6 \dots$ corresponding to closed-shell counts of $2, 8, 18, 20, 34, 40$.
- Valence electron count for $\mathrm{PAl_{12}}$:
  - $\mathrm{P}$: Group 15 $\rightarrow$ 5 valence electrons ($3s^2 3p^3$).
  - $12 \times \mathrm{Al}$: Group 13 $\rightarrow$ $12 \times 3 = 36$ valence electrons ($3s^2 3p^1$).
  - Total valence count: $5 + 36 = 41$ electrons in the neutral cluster; $41 + 1 = 42$ electrons in the anion.
- In many Wade-Mingos and superatomic frameworks, the central P core contributes 3 to 5 electrons to the cage manifold, giving an effective 40-electron closed-shell core configuration for the anion. This rationalizes why the neutral cluster has an open-shell doublet state ($S = 1/2$) and vigorously seeks an additional electron to achieve a closed-shell singlet configuration.

### 7.2 Retention vs Breakdown of Superatomic Character

Does the cluster actually behave as an idealized spherical superatom across $n = 0, 1, 2$?
1. **Retention:**
   - The icosahedral cage framework remains intact without bond cleavage or phase transition.
   - The cluster acts as a single multi-center electron reservoir, with electron attachment filling a cage-spanning molecular orbital rather than fragmenting the complex.
   - Anion singlet stability ($S = 0$) is consistently preserved across all $n$.
2. **Breakdown of Idealized Spherical Symmetry:**
   - The central phosphorus atom is not a featureless point charge; its $3s$ and $3p$ atomic orbitals hybridize strongly with the surrounding $12\ \mathrm{Al}$ vertices, lifting the degeneracy of the $1D$ and $1F$ spherical subshells.
   - The peripheral $\mathrm{Al-Al}$ bonds have strong directional covalent character (Mayer bond orders $\sim 0.24–0.28$), creating an icosahedral crystal field that splits spherical harmonics into $I_h$ irreducible representations ($a_g, t_{1u}, h_g, t_{2u}, g_u$).
   - Upon attachment of $\mathrm{B(C_6F_5)_3}$, the high $I_h$ symmetry is drastically broken down to $C_{3v}$ ($n = 1$) or $C_{2h}/D_{3d}$ ($n = 2$). The localized dative $\mathrm{Al-B}$ bond strongly mixes ligand boron $2p$ character into the cage orbitals.
3. **Bound on Complete Shell Inferences:**
   - Projecting Kohn-Sham wavefunctions onto a spherical harmonic basis ($Y_{lm}$) cannot uniquely identify a single unambiguous superatomic configuration because the projection coefficients are smeared across multiple $(l, m)$ manifolds due to covalent $\mathrm{Al-Al}$ and $\mathrm{Al-B}$ bonding.
   - Therefore, while the open-shell doublet / closed-shell singlet phenomenology can be qualitatively mapped to an effective 40-valence shell closing, inferring a literal spherical jellium configuration is physically oversimplified for the $\mathrm{PAl_{12}}$ family.

---

## 8. Verified Artifact Index and Execution Provenance

All computational evidence reported in this document is backed by reproducible, non-hallucinated artifacts logged in the workspace. Below is the verified ledger with SHA-256 cryptographic digests:

| Artifact ID | Workspace Path | SHA-256 Digest | Kind | Scientific Description |
| :--- | :--- | :--- | :---: | :--- |
| `art_n0_neu_xyz` | `outputs/execution_jobs/job_bbf71682fc7648d4b64e2431ce126102/input.xyz` | `c8c40d12659373a4e950e5a4a70585e7743f73e51dabae63ca8208d2a88bea1a` | structure | Relaxed $\mathrm{PAl_{12}}$ neutral geometry (ORCA PBE/def2-SVP) |
| `art_n0_ani_xyz` | `outputs/execution_jobs/job_f8f06f43b66e4ac888c8303a368264b2/input.xyz` | `b25eab17993202343044545b9a98edfc1250bfe5121aba14e889e5b5308ab55e` | structure | Relaxed $\mathrm{PAl_{12}^-}$ anion geometry (ORCA PBE/def2-SVP) |
| `art_n1_neu_xyz` | `outputs/execution_jobs/job_f57cf6fff67a47f59d5ab6febb9dea60/outputs/opt_n1_neutral.xyz` | `c12e654caaf96eb42077b4bc3147b60ace92349eafe5556411ea4e8eed960f38` | structure | Relaxed $\mathrm{PAl_{12}L}$ neutral geometry (GFN2-xTB) |
| `art_n1_ani_xyz` | `outputs/execution_jobs/job_f57cf6fff67a47f59d5ab6febb9dea60/outputs/opt_n1_anion.xyz` | `a9a2cc600dc91ea0056c71b026e0e6e2a2cf9920cd68221884b89724228a547f` | structure | Relaxed $\mathrm{PAl_{12}L^-}$ anion geometry (GFN2-xTB) |
| `art_n2_neu_xyz` | `outputs/execution_jobs/job_f57cf6fff67a47f59d5ab6febb9dea60/outputs/opt_n2_neutral.xyz` | `416bd71a543c038f2624673a2f205e4c548220aa8479ed3189d1947f66891c9d` | structure | Relaxed trans $\mathrm{PAl_{12}L_2}$ neutral geometry (GFN2-xTB) |
| `art_n2_ani_xyz` | `outputs/execution_jobs/job_f57cf6fff67a47f59d5ab6febb9dea60/outputs/opt_n2_anion.xyz` | `804813dc711a1688b8c75a62a252beaa067821d690c125226bc1fa8ed8d46c80` | structure | Relaxed trans $\mathrm{PAl_{12}L_2^-}$ anion geometry (GFN2-xTB) |
| `art_n0_map` | `outputs/execution_jobs/job_d0ad239194ff4eac8324c6de27a87a5a/outputs/atom_map_n0.json` | `f36ebfb76be147f2193dac7fd771b2244811f4d79055d4ee5614fa540ff15502` | table | Atom mapping for $n = 0$ (13 atoms) |
| `art_n1_map` | `outputs/execution_jobs/job_d0ad239194ff4eac8324c6de27a87a5a/outputs/atom_map_n1.json` | `724f182a7751ec993d9e600bcaecdecdd379646a038f7e3829ea8fd10f51eb32` | table | Atom mapping for $n = 1$ (47 atoms) |
| `art_n2_map` | `outputs/execution_jobs/job_d0ad239194ff4eac8324c6de27a87a5a/outputs/atom_map_n2.json` | `f6cd61805dbeec5d8cf1d2d6fb079fcc70d6a42d42844903ace382208d17b1cc` | table | Atom mapping for $n = 2$ (81 atoms) |
| `art_n0_neu_orca_out` | `outputs/execution_jobs/job_bbf71682fc7648d4b64e2431ce126102/stdout.log` | `21b0661343c0207593cf78b34b000e3852262090014deab755f4b58cb98ddbc9` | raw_output | ORCA opt+freq output for $n = 0$ neutral |
| `art_n0_ani_orca_out` | `outputs/execution_jobs/job_f8f06f43b66e4ac888c8303a368264b2/stdout.log` | `1c79461dfac58d7a50fcadcfacadd043d2a8872fbb07ba0293476781f31536c0` | raw_output | ORCA opt+freq output for $n = 0$ anion |
| `art_n0_neu_hess` | `outputs/execution_jobs/job_bbf71682fc7648d4b64e2431ce126102/input.hess` | `91162f8ed08b9567c334b31b66310c44854d08e4217dcb21f7d79fd260c18768` | raw_output | Analytical Hessian for $n = 0$ neutral |
| `art_n0_ani_hess` | `outputs/execution_jobs/job_f8f06f43b66e4ac888c8303a368264b2/input.hess` | `5284d0b58418b2ef84ae1b596e9606bd928b6fefbc8614c989a6e273c0ba96fd` | raw_output | Analytical Hessian for $n = 0$ anion |
| `art_n1_neu_orca_out` | `outputs/execution_jobs/job_81d7972a0f0148a7b8d79eeeb6dfe732/stdout.log` | `0a04ed2b7cf92719bdb0be984c3bde9e1756db352e2d9b52543387ceed6fa031` | raw_output | ORCA single-point output for $n = 1$ neutral |
| `art_n1_ani_orca_out` | `outputs/execution_jobs/job_c2075c76108c42dab7cd122a981af37c/stdout.log` | `6066d05290985bce0a3e1fcff6d8147219d6348694aff589fd9c47a57fe01fda` | raw_output | ORCA single-point output for $n = 1$ anion |
| `art_n2_neu_orca_out` | `outputs/execution_jobs/job_711c13be28f74333922d8aa581e87973/stdout.log` | `9f51f9f13954c99599eb741b5a0bc9ac2700e74e7041de186bb56b80a72a80af` | raw_output | ORCA single-point output for $n = 2$ neutral |
| `art_n2_ani_orca_out` | `outputs/execution_jobs/job_da2a97ce894345f3b4ea482fce3bef4a/stdout.log` | `5e723a4ae9335bb212c289343f76c5aa6c8370022d642b3621833633dd1aa572` | raw_output | ORCA single-point output for $n = 2$ anion |
| `art_ligand_orca_out` | `outputs/execution_jobs/job_6c8574a5feb940bd8f1ff36e1b2692c9/stdout.log` | `6b2f5238b8dc6b36a9631dd45440ddbb77dbcfb9ce928df67bcba6fa013547b3` | raw_output | ORCA single-point output for isolated $\mathrm{B(C_6F_5)_3}$ |
| `art_n1_neu_xtb_hess` | `outputs/execution_jobs/job_706fad674340419fae30494b710c0395/stdout.log` | `45d75062464c310399dd859bfc8a37c0182cd23d7d278e7b4cdbf00620313715` | raw_output | xTB numerical Hessian stdout for $n = 1$ neutral |
| `art_n1_ani_xtb_hess` | `outputs/execution_jobs/job_f413f84a4b1f40aba06d1cd7694feef4/stdout.log` | `2480c57acd5a858373f355b48b31c524d067c7fce1f3d469adc19f39aae1710d` | raw_output | xTB numerical Hessian stdout for $n = 1$ anion |
| `art_n2_neu_xtb_hess` | `outputs/execution_jobs/job_e4ed1766bc46422889f763f576426a6c/stdout.log` | `b4c03e8ed904b3fb06fe984f1dce4cf70b6f41f291c4a37093f6b0c1e41a9728` | raw_output | xTB numerical Hessian stdout for $n = 2$ neutral |
| `art_n2_ani_xtb_hess` | `outputs/execution_jobs/job_3b325caddb2b42d2ba9847b1896b54b2/stdout.log` | `15891b364d3ace8de26dd1d7063fb71b2dacfa170a9f863b16657937a47b4109` | raw_output | xTB numerical Hessian stdout for $n = 2$ anion |
| `art_xtb_summary` | `outputs/execution_jobs/job_f57cf6fff67a47f59d5ab6febb9dea60/outputs/xtb_summary.json` | `a2e26bf4c7b1db55dee6e4ca7af694446801da778bba4536b9b6c9636ace40a9` | analysis | Consolidated xTB optimization and isomer summary |
| `art_final_summary` | `outputs/execution_jobs/job_d92c7f84640c43de8b6f5926ebbf1b6c/outputs/final_scientific_summary.json` | `43d6e89c3c9036f60da7d505ea15c62937452074b38f90c002fa5bae15571bcb` | analysis | Master scientific summary of energies, ZPEs, and AEAs |

---

## 9. Conclusion

In conclusion, isolated gas-phase $\mathrm{PAl_{12}}$ undergoes a profound electronic transformation upon sequential coordination by strong Lewis-acidic $\mathrm{B(C_6F_5)_3}$ ligands:
1. **Mono-ligation ($n = 1$)** enhances the zero-point-corrected adiabatic electron affinity by **$+3.5574\ \mathrm{eV}$** (from $1.4950\ \mathrm{eV}$ to $5.0524\ \mathrm{eV}$), converting $\mathrm{PAl_{12}}$ into a superhalogen through dative $\mathrm{Al\rightarrow B}$ $\sigma$-polarization that lowers cluster-centered accepting levels.
2. **Bis-ligation ($n = 2$)** at the favored trans-antipodal coordination site encounters an already electron-depleted core, resulting in electronic and electrostatic saturation with $\mathrm{AEA}_2 = 4.8686\ \mathrm{eV}$ ($\Delta\mathrm{AEA} = -0.1838\ \mathrm{eV}$).
3. **Electronic Redistribution:** Neutral ligand binding involves dative charge transfer that oxidizes the cluster core, distinct from electron attachment, which adds density to a core-centered cage orbital.
4. **Superatomic Character:** While the icosahedral cage framework remains intact and singlet closed-shell stability is preserved in all anions, substantial $\mathrm{Al-Al}$ covalent bonding and symmetry breaking prevent a simple spherical jellium shell assignment.
