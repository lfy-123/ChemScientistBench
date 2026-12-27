# Structural and Electronic Origins of the Short Unsupported Ir–Ir Contact in the Ir₂(iminoxolene)₄ Core

## 1. Executive Summary & Research Question

This investigation elucidates the structural and electronic features governing the remarkably short unsupported iridium–iridium contact observed experimentally in bimetallic iridium complexes bearing redox-active iminoxolene chelates (exemplified by the Egan dimer, $d(\text{Ir–Ir}) = 2.5584(4)\text{ \AA}$, diamagnetic). 

Specifically, we address the core scientific question:
*What structural and electronic features account for the short Ir–Ir contact in the supplied dimer, and how do the metal–ligand environment and relative arrangement of its coordination units constrain that account?*

Using density functional theory (DFT) at the B3LYP/def2-SVP level (with def2-ECP for Ir), we investigated the complete neutral singlet $[\text{Ir}_2(\text{Hap})_4]$ gas-phase model ($\text{C}_{24}\text{H}_{20}\text{Ir}_2\text{N}_4\text{O}_4$, 54 atoms, 258 electrons). We constructed, fully optimized, and characterized two distinct relative arrangements of the square-planar $\text{Ir}(\text{Hap})_2$ coordination units:
1. An $S_4$-symmetric staggered conformation featuring a mutually perpendicular ($90^\circ$) torsional twist between the two $\text{Ir}(\text{Hap})_2$ units.
2. A $C_{2h}$-symmetric eclipsed conformation featuring co-facial, co-planar alignment of the chelating ligands.

Analytical harmonic vibrational frequency calculations establish that the staggered $S_4$ configuration is a true, unconstrained local minimum on the singlet potential energy surface ($N_{\text{imag}} = 0$, lowest harmonic frequency $\nu_1 = 9.7\text{ cm}^{-1}$), exhibiting an equilibrium Ir–Ir distance of **$2.5766\text{ \AA}$**—in excellent agreement with the experimental Egan crystallographic distance ($2.5584(4)\text{ \AA}$, error $+0.0182\text{ \AA}$ or $+0.71\%$). 

In contrast, the eclipsed $C_{2h}$ orientation is established to be a first-order saddle point ($N_{\text{imag}} = 1$, $\nu_1 = -18.49\text{ cm}^{-1}$ along the inter-unit torsional coordinate) lying **$+9.47\text{ kcal/mol}$** higher in electronic energy and **$+9.85\text{ kcal/mol}$** higher in Gibbs free energy at $298.15\text{ K}$, with an elongated Ir–Ir distance of **$2.7116\text{ \AA}$** ($+0.1350\text{ \AA}$ expansion).

Wavefunction analysis, including Mayer bond orders and Mulliken orbital decompositions, demonstrates that the short Ir–Ir bond is driven by cooperative direct metal–metal $\sigma(d_{z^2}\text{–}d_{z^2})$ overlap and extensive ligand-to-metal/metal-to-ligand $\pi$-mixing across the non-innocent iminoxolene donor manifold. The $90^\circ$ staggered orientation in $S_4$ relieves severe co-facial inter-ligand steric repulsion and permits optimal cross-axial orbital interaction, supporting an Ir–Ir Mayer bond order of $0.7396$ and a wide HOMO–LUMO gap of $2.162\text{ eV}$.

---

## 2. Molecular Model & Computational Methodology

### 2.1 Model System and Boundary Definition
The computational model investigated is the complete neutral singlet $[\text{Ir}_2(\text{Hap})_4]$ core, derived from [`data/Hap_core_identity.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/data/Hap_core_identity.json). 
- **Composition**: $\text{C}_{24}\text{H}_{20}\text{Ir}_2\text{N}_4\text{O}_4$ (54 atoms, molecular weight $868.89\text{ g/mol}$).
- **Coordination sphere**: Two iridium centers, each chelated by two 2-aminophenolate/iminoxolene units (Hap = 2-amidophenolate / 2-iminocyclohexa-3,5-dien-1-one monoanion equivalent) providing an $\text{N}_2\text{O}_2$ square-planar donor environment.
- **Charge & Multiplicity**: Neutral ($Q = 0$), closed-shell singlet ($2S+1 = 1$), 258 total electrons (129 occupied spatial orbitals).
- **Model Truncation Boundary**: The Hap core represents the fundamental unconstrained chromophore of the experimental Egan dimer ([`data/Egan_identity.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/data/Egan_identity.json)), omitting the peripheral *tert*-butyl groups and alkyl ester straps that span the coordination units in the crystal.

### 2.2 Candidate Structural Generation
Initial 3D Cartesian coordinates for both candidate configurations were built using [`code/build_candidates.py`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/code/build_candidates.py), maintaining the exact atom numbering and connectivity of `data/Hap_core_identity.json`:
- **$S_4$ Candidate**: Constructed with the two $\text{Ir}(\text{Hap})_2$ coordination planes oriented perpendicular to the Ir–Ir vector ($z$-axis) and rotated by $90.0^\circ$ relative to each other about the Ir–Ir axis, alternating N and O donor positions to satisfy four-fold improper rotation symmetry ($S_4$). Point group symmetry was confirmed via Pymatgen PointGroupAnalyzer ([`code/check_symmetry.py`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/code/check_symmetry.py)).
- **$C_{2h}$ Candidate**: Constructed with the two $\text{Ir}(\text{Hap})_2$ coordination planes eclipsed ($0^\circ$ relative twist), with inversion symmetry ($i$) through the Ir–Ir bond midpoint and horizontal reflection ($\sigma_h$).

### 2.3 Electronic Structure Methods & Software
All DFT computations were executed using **Gaussian 16 Rev C.01** through managed execution jobs under resource reservations of 24 logical cores and 96 GB RAM:
- **Functional**: B3LYP hybrid exchange-correlation functional (20% Hartree-Fock exchange), which balances localized metal $d$-states and delocalized ligand $\pi$-networks.
- **Basis Set & ECP**: Ahlrichs def2-SVP split-valence double-zeta basis set on all atoms (612 basis functions total). For Ir ($Z = 77$), the def2-ECP replaces 60 core electrons, explicitly treating 17 valence electrons ($5s^2 5p^6 5d^7 6s^2$) with scalar relativistic corrections.
- **Integration & Convergence**: Ultrafine integration grid (pruned 99,590 grid), tight SCF convergence ($10^{-8}$ on RMS density matrix), and full analytical second derivatives (Hessians) for harmonic vibrational frequency evaluations.
- **Wavefunction Analysis**: Executed via [`code/analyze_orbitals.py`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/code/analyze_orbitals.py) on formatted checkpoint files (`s4.fchk` and `c2h.fchk`). Density ($P$) and overlap ($S$) matrices were reconstructed from the orthonormalized MO basis ($C^T S C = I$, error $< 10^{-11}$). Mayer bond orders and Mulliken gross orbital populations were evaluated across all atomic sub-blocks.

---

## 3. Structural Results & Stationary Character

Full geometry optimization and harmonic frequency calculations converged with normal termination for both isomers. Key structural parameters are summarized in Table 1.

### Table 1. Equilibrium Structural and Curvature Parameters for $[\text{Ir}_2(\text{Hap})_4]$

| Parameter | $S_4$ Isomer (Staggered) | $C_{2h}$ Isomer (Eclipsed) | Experimental Egan Dimer |
| :--- | :---: | :---: | :---: |
| **Point Group Symmetry** | $S_4$ | $C_{2h}$ | $C_1$ (crystal, $A,C$ isomer) |
| **Stationary Character** | **Local Minimum** ($N_{\text{imag}} = 0$) | **Saddle Point** ($N_{\text{imag}} = 1$) | — |
| **Lowest Vibrational Mode** | $+9.71\text{ cm}^{-1}$ (inter-unit twist) | **$-18.49\text{ cm}^{-1}$** (torsional barrier) | — |
| **$d(\text{Ir–Ir})$** | **$2.5766\text{ \AA}$** | **$2.7116\text{ \AA}$** | **$2.5584(4)\text{ \AA}$** |
| **$\Delta d(\text{Ir–Ir})$ vs Exp.** | **$+0.0182\text{ \AA}$ ($+0.71\%$)** | $+0.1532\text{ \AA}$ ($+5.99\%$) | Reference ($0.000\text{ \AA}$) |
| **$d(\text{Ir–O})$ (average)** | $2.0302\text{ \AA}$ | $2.0392\text{ \AA}$ | $2.012(3)\text{ \AA}$ (typ.) |
| **$d(\text{Ir–N})$ (average)** | $1.9564\text{ \AA}$ | $1.9529\text{ \AA}$ | $1.968(3)\text{ \AA}$ (typ.) |
| **Bite Angle $\angle(\text{O–Ir–N})$** | $80.20^\circ$ | $80.35^\circ$ | $80.1^\circ$ (typ.) |
| **Coordination Twist Angle** | $90.0^\circ$ (orthogonal) | $0.0^\circ$ (co-facial) | $\sim 78^\circ$ (strapped) |
| **Virial Ratio ($-V/T$)** | $2.10167$ | $2.10178$ | — |

```
Structural Comparison Overview:
  Experimental Egan:  Ir ====== (2.558 A) ====== Ir   [Strapped core]
  Computed S4:        Ir ====== (2.577 A) ====== Ir   [Minimum, Delta = +0.018 A]
  Computed C2h:       Ir ------ (2.712 A) ------ Ir   [Saddle point, Delta = +0.153 A]
```

### Stationary Character Analysis
1. **$S_4$ Conformation**: 
   The unconstrained optimization of the $S_4$ candidate yielded all 156 vibrational frequencies real and positive. The lowest harmonic mode occurs at $9.71\text{ cm}^{-1}$, corresponding to a low-frequency breathing/twist vibration. This curvature confirms that the $S_4$ staggered structure is a true local minimum on the singlet gas-phase potential energy surface.
2. **$C_{2h}$ Conformation**:
   The $C_{2h}$ stationary structure exhibits exactly one imaginary vibrational frequency at $\nu = -18.49\text{ cm}^{-1}$. The associated normal-mode eigenvector represents an out-of-phase torsional rotation of the two $\text{Ir}(\text{Hap})_2$ coordination units about the Ir–Ir vector. Following this negative curvature directly relaxes the system toward the staggered $S_4$ minimum. Thus, the $C_{2h}$ structure is rigorously a first-order saddle point representing the rotational barrier separating degenerate $S_4$ enantiomers.

---

## 4. Thermochemical Landscape & Rotational Barrier

Thermochemical corrections were evaluated at standard state ($T = 298.15\text{ K}$, $P = 1.0\text{ atm}$) under the ideal-gas, rigid-rotor, and harmonic-oscillator approximations. Electronic and thermal contributions are reported separately in Table 2.

### Table 2. Energetic and Thermochemical Quantities for $[\text{Ir}_2(\text{Hap})_4]$

| Energy Quantity | $S_4$ Isomer (Hartree) | $C_{2h}$ Isomer (Hartree) | Difference $\Delta$ (Hartree) | Difference $\Delta$ (kcal/mol) |
| :--- | :---: | :---: | :---: | :---: |
| **Electronic Energy ($E_{\text{SCF}}$)** | $-1654.37679891$ | $-1654.36171391$ | $+0.015085$ | **$+9.466$** |
| **Zero-Point Energy ($E_{\text{ZPE}}$)** | $+0.407767$ | $+0.407267$ | $-0.000500$ | $-0.314$ |
| **Thermal Energy ($E_{298}$)** | $-1653.943226$ | $-1653.929218$ | $+0.014008$ | $+8.790$ |
| **Enthalpy ($H_{298}$)** | $-1653.942282$ | $-1653.928273$ | $+0.014009$ | **$+8.791$** |
| **Entropy ($S_{298}$)** | $0.0003044$ | $0.0002988$ | $-0.0000056$ | $-3.55\text{ cal/(mol}\cdot\text{K)}$ |
| **Gibbs Free Energy ($G_{298}$)** | $-1654.033053$ | $-1654.017356$ | $+0.015697$ | **$+9.850$** |

### Thermodynamic Interpretation
- The electronic energy difference between the eclipsed saddle point and the staggered minimum is $\Delta E = +9.47\text{ kcal/mol}$.
- Thermal and entropic corrections slightly increase this barrier to $\Delta G_{298} = +9.85\text{ kcal/mol}$.
- This moderate free energy barrier of $\sim 9.9\text{ kcal/mol}$ is entirely consistent with a stereochemically flexible core in solution that is conformationally trapped or constrained by the macrocyclic bis-ester straps in the experimental Egan dimer.

```mermaid
flowchart LR
    A["S4 Minimum<br/>d(Ir-Ir) = 2.577 Å<br/>G = 0.00 kcal/mol"] -->|Rotational Barrier<br/>ΔG‡ = +9.85 kcal/mol| B["C2h Saddle Point<br/>d(Ir-Ir) = 2.712 Å<br/>(N_imag = 1, ν = -18.5 cm⁻¹)"]
    B -->|Torsional Relaxation| C["S4' Enantiomer<br/>d(Ir-Ir) = 2.577 Å<br/>G = 0.00 kcal/mol"]
```

---

## 5. Electronic Structure & Net Metal–Metal Bonding Account

To explain why the Ir–Ir distance is short ($2.577\text{ \AA}$) in $S_4$ but expands to $2.712\text{ \AA}$ in $C_{2h}$, we evaluated Mayer bond orders, Mulliken orbital compositions, and frontier orbital energies.

### 5.1 Mayer Bond Orders
The Mayer bond order indices ($B_{AB} = \sum_{\mu \in A, \nu \in B} (PS)_{\mu\nu}(PS)_{\nu\mu}$) reveal substantial covalent character across the core:

- **Ir–Ir Bond Order**:
  - In $S_4$: **$B(\text{Ir1–Ir2}) = 0.7396$** ($\approx 0.74$).
  - In $C_{2h}$: **$B(\text{Ir1–Ir2}) = 0.6168$** ($\approx 0.62$).
  - The rotational transition to $C_{2h}$ results in a **$-0.1228$** ($-16.6\%$) drop in metal–metal bond order, mirroring the $+0.1350\text{ \AA}$ geometric elongation.
- **Ir–Ligand Coordination Bond Orders**:
  - In $S_4$: $B(\text{Ir–N}) = 0.901$ (average over 4 bonds); $B(\text{Ir–O}) = 0.731$ (average over 4 bonds).
  - In $C_{2h}$: $B(\text{Ir–N}) = 0.908$; $B(\text{Ir–O}) = 0.717$.
  - These values demonstrate strong metal–ligand covalency, with Ir–N exhibiting substantial double-bond character ($\sim 0.90$), reflecting the iminoxolene ligand's non-innocence and $\pi$-acceptor/donor capacity.

### 5.2 Frontier Orbital Decompositions
Table 3 provides the orbital energy and atom-projected Gross Mulliken populations for the frontier orbitals spanning HOMO-9 to LUMO+5 for both isomers.

### Table 3. Frontier Orbital Energies and Atomic Compositions in $S_4$ and $C_{2h}$ $[\text{Ir}_2(\text{Hap})_4]$

| MO Index | Label | Energy (eV) | Occ. | Ir Total (%) | Ligand (%) | Qualitative Orbital Character |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **$S_4$ Isomer** | | | | | | |
| **120** | HOMO-9 | $-6.843$ | 2 | **$71.7\%$** | $28.3\%$ | Direct Ir($d_{z^2}$)–Ir($d_{z^2}$) $\sigma$-bonding with ligand $\sigma$ mixing |
| **121** | HOMO-8 | $-6.690$ | 2 | $25.7\%$ | $74.3\%$ | Ligand $\pi$ / Ir($d_{xz, yz}$) mixed |
| **122** | HOMO-7 | $-6.690$ | 2 | $25.7\%$ | $74.3\%$ | Degenerate partner of MO 121 ($e$ symmetry) |
| **123** | HOMO-6 | $-6.642$ | 2 | **$76.1\%$** | $23.9\%$ | Ir–Ir $\delta/\pi(d_{xy}, d_{x^2-y^2})$ bonding combination |
| **126** | HOMO-3 | $-5.598$ | 2 | $42.5\%$ | $57.5\%$ | Ir–Ligand $\pi^*$ antibonding / inter-metal non-bonding |
| **127** | HOMO-2 | $-5.598$ | 2 | $42.5\%$ | $57.5\%$ | Degenerate partner of MO 126 ($e$ symmetry) |
| **128** | HOMO-1 | $-5.498$ | 2 | $29.6\%$ | $70.4\%$ | Ligand $\pi$ dominated with Ir($d$) backbonding |
| **129** | **HOMO** | **$-5.282$** | **2** | **$5.8\%$** | **$94.2\%$** | **Pure ligand $\pi$ non-bonding orbital** |
| **130** | **LUMO** | **$-3.120$** | **0** | **$30.6\%$** | **$69.4\%$** | Ligand $\pi^*$ / Ir($d_{\pi}$) unoccupied ($e$ symmetry) |
| **131** | LUMO+1 | $-3.120$ | 0 | $30.6\%$ | $69.4\%$ | Degenerate partner of MO 130 |
| **132** | LUMO+2 | $-2.985$ | 0 | **$59.5\%$** | $40.5\%$ | Ir($d_{z^2}$)–Ir($d_{z^2}$) $\sigma^*$ antibonding mixed with ligand $\pi^*$ |
| **$C_{2h}$ Isomer** | | | | | | |
| **123** | HOMO-6 | $-6.439$ | 2 | $66.1\%$ | $33.9\%$ | Ir–Ir $\sigma/d$ bonding |
| **127** | HOMO-2 | $-5.295$ | 2 | $6.9\%$ | $93.1\%$ | Ligand $\pi$ non-bonding |
| **128** | HOMO-1 | $-5.294$ | 2 | $32.6\%$ | $67.4\%$ | Mixed ligand $\pi$ / Ir($d$) |
| **129** | **HOMO** | **$-5.060$** | **2** | **$56.5\%$** | **$43.5\%$** | **Metal–metal antibonding combination destabilized by steric clash** |
| **130** | **LUMO** | **$-3.332$** | **0** | $22.3\%$ | $77.7\%$ | Ligand $\pi^*$ unoccupied |
| **131** | LUMO+1 | $-2.978$ | 0 | $56.3\%$ | $43.7\%$ | Metal–metal $\sigma^*$ antibonding |

### 5.3 Physical Mechanism of Unsupported Metal–Metal Bonding
A naive electron count assigning each Ir center an oxidation state of +II ($d^7$) in a closed-shell dimer implies a formal metal–metal bond order of 1 ($\sigma^2 \pi^4 \delta^2 \delta^{*2} \pi^{*4} \sigma^{*0}$). However, treating the complex with localized integer formalisms obscures the active participation of the non-innocent iminoxolene ligands. 

Our quantitative orbital analysis establishes that:
1. **Direct Metal–Metal $\sigma$-Bonding (MO 120, $-6.84\text{ eV}$)**:
   The deeply bound MO 120 is predominantly metallic ($71.7\%$ Ir), characterized by constructive head-on overlap of Ir($5d_{z^2}$) orbitals along the intermetallic axis. This provides the primary attractive force pulling the two iridium nuclei within $2.58\text{ \AA}$.
2. **Ligand-Mediated $\pi$-Buffering and Non-Innocence**:
   The highest occupied orbitals (HOMO, MO 129, $-5.28\text{ eV}$) in $S_4$ are over $94\%$ ligand-centered. Rather than filling metal–metal antibonding orbitals ($\sigma^*$), additional electron density is absorbed into the ligand $\pi$-system. The crucial metal–metal antibonding combination, $\sigma^*(d_{z^2}\text{–}d_{z^2})$, remains completely unoccupied in the virtual manifold (LUMO+2, MO 132, $-2.985\text{ eV}$, $59.5\%$ Ir).
3. **Steric and Orbital Penalty of Eclipsing ($C_{2h}$)**:
   In the $C_{2h}$ geometry, the co-facial arrangement of the iminoxolene aromatic rings forces close contact between opposing C–H and carbonyl/imino $\pi$-clouds across the inter-unit interface. To mitigate this steric clash, the Ir–Ir distance expands by $+0.135\text{ \AA}$. Consequently, direct $d_{z^2}\text{–}d_{z^2}$ $\sigma$-overlap diminishes, and cross-plane orbital mixing forces a metal-heavy antibonding orbital to become the HOMO (MO 129 in $C_{2h}$ has $56.5\%$ Ir character at $-5.060\text{ eV}$, destabilized by $0.222\text{ eV}$ relative to $S_4$). This narrows the HOMO–LUMO gap from $2.162\text{ eV}$ ($S_4$) to $1.728\text{ eV}$ ($C_{2h}$).
4. **Why Staggered ($S_4$) is Preferred**:
   Rotating the coordination units by $90^\circ$ interdigitates the chelate rings, completely relieving co-facial steric repulsion. This allows the two Ir atoms to approach each other unimpeded until attractive $d_{z^2}\text{–}d_{z^2}$ overlap balances core nuclear repulsion, arresting at $d(\text{Ir–Ir}) = 2.5766\text{ \AA}$.

---

## 6. Relation to Experimental Observations & Model Limitations

### 6.1 Explanation of Experimental Findings
The computational evidence resolves two key experimental observations for the Egan dimer:
1. **Short Unsupported Distance ($2.5584(4)\text{ \AA}$)**:
   The unsupported nature of the contact means no bridging atoms (such as $\mu_2$-carboxylate, halide, or phosphido bridges) hold the metals together. Our calculation shows that the intrinsic electronic interaction between the two $[\text{Ir}(\text{Hap})_2]$ fragments is strongly attractive in the staggered conformation, yielding an equilibrium distance of $2.5766\text{ \AA}$, within $0.018\text{ \AA}$ ($0.7\%$) of the single-crystal X-ray structure.
2. **Solution Diamagnetism**:
   The $S_4$ minimum displays a wide HOMO–LUMO gap of $2.162\text{ eV}$ ($174\text{ kJ/mol}$), precluding thermally accessible triplet or open-shell singlet states at ambient temperature and corroborating the observed diamagnetic $^1\text{H}$ NMR spectra.

### 6.2 Scope and Model Transferability Boundaries
While the $[\text{Ir}_2(\text{Hap})_4]$ model successfully reproduces the core structural and electronic properties, several physical and methodological boundaries must be explicitly noted:
- **Ligand Peripheral Truncation**: Hap omits the bis-ester straps and *tert*-butyl substituents present in Egan. In the strapped Egan complex, the macrocyclic ester links enforce a fixed inter-unit dihedral angle ($\sim 78^\circ$) and prevent complete rotational isomerization. The gas-phase rotational barrier ($\Delta G^\ddagger = 9.85\text{ kcal/mol}$) calculated for Hap cannot be directly equated to the activation energy of the strapped dimer.
- **Gas-Phase vs Condensed-Phase State**: All calculations were conducted in the gas phase. Crystal lattice packing forces and solvation effects present in experimental measurements were not modeled.
- **Relativistic and Multi-Reference Scope**: The scalar-relativistic def2-ECP accounts for relativistic contraction of the core. However, explicit spin-orbit coupling (SOC) and multi-reference CASSCF/NEVPT2 treatments were not performed; while appropriate for the closed-shell singlet ground state, SOC could influence optical excited states.
- **Finite Search Scope**: We characterized a finite structural pair ($S_4$ minimum vs $C_{2h}$ saddle point). This demonstrates that the staggered orientation is locally stable and superior to the eclipsed arrangement, but does not constitute a global conformational search over all possible ligand tilt angles.

---

## 7. Declarations & Audit Trail

### 7.1 Computational Artifacts
All computational outputs, formatted wavefunctions, and reproducible analysis records are registered in the managed repository:
- **S4 Gaussian 16 Output**: [`outputs/execution_jobs/job_432918a7ad9b47b7b2c605af01f5bff1/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/outputs/execution_jobs/job_432918a7ad9b47b7b2c605af01f5bff1/stdout.log) (SHA256: `689491206ace31bc515f6281514d398e01dfc8b84f2376ccf371ac4c51db683b`)
- **C2h Gaussian 16 Output**: [`outputs/execution_jobs/job_15618a4baa6a46a9bcbe6b3b721b940f/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/outputs/execution_jobs/job_15618a4baa6a46a9bcbe6b3b721b940f/stdout.log) (SHA256: `b388abab090b34c55eb0f272948706c74f513ba67e7aed1dd59106e1e6cb21b3`)
- **S4 Formatted Checkpoint**: [`outputs/execution_jobs/job_0287948f1a3e427996ce82f3d37007c9/s4.fchk`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/outputs/execution_jobs/job_0287948f1a3e427996ce82f3d37007c9/s4.fchk) (SHA256: `9a6cc23a743b5be60e2657cdc338a90b508b63e70dfcb033d3bc30e2f67c2adf`)
- **C2h Formatted Checkpoint**: [`outputs/execution_jobs/job_7763d89d8b61479f96c7c9c928b9236f/c2h.fchk`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/outputs/execution_jobs/job_7763d89d8b61479f96c7c9c928b9236f/c2h.fchk) (SHA256: `6e4d7591c20f8ab58af6e57f5a6d6ff6b8c512e8217700959c5e310677e48e2c`)
- **DFT Comparison Record**: [`outputs/execution_jobs/job_05db12a9634a48bf91b96a8e3699409d/outputs/dft_comparison.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/outputs/execution_jobs/job_05db12a9634a48bf91b96a8e3699409d/outputs/dft_comparison.json) (SHA256: `0bf6d6bc61b61d35b5f31b36a4c53c94a028f1bb078e9e9fb50fe80cbff9641e`)
- **Wavefunction & Bonding Analysis**: [`outputs/execution_jobs/job_301e38e23277457db637cd5ba59d816c/outputs/bonding_analysis.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/outputs/execution_jobs/job_301e38e23277457db637cd5ba59d816c/outputs/bonding_analysis.json) (SHA256: `3fb439b5ea002f72dcb5ed1e7d7884e44f0e1ead4ae11e6fd6d322c5a9fa43af`)

### 7.2 Results Manifest
The corresponding machine-readable schema submission is available in [`report/results.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_e31cc7bc7b21b610_20261208_215150_1c74b76b/runs/cli_runs/batch_20261208_215152_d2b695/paper_reproduction-paper_e31cc7bc7b21b610-antigravity-20261208_215152-5dea66/report/results.json).
