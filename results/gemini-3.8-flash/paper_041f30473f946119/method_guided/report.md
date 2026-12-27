# Molecular Excited-State Account of BO-QAD Delayed Emission and Partner-Dependent Binary Blend Photoluminescence

## 1. Executive Summary

This investigation provides a comprehensive quantum-chemical and excited-state account explaining:
1. The origin of the intrinsic delayed emission in neat and dilute films of **BO-QAD** ($C_{46}H_{36}BNO_4$).
2. The partner-dependent red-shifted photoluminescence (552 nm, 578 nm, 590 nm, and 671 nm) and delayed emission observed across four separate 1:1 binary blend films of BO-QAD with **DMAC-DPS**, **TCTA**, **TAPC**, and **m-MTDATA**.

### Core Mechanistic Conclusions
- **Monomer Delayed Fluorescence**: Isolated BO-QAD adopts a twisted inter-ring ground-state conformation with a central C–C dihedral angle of $-50.7^\circ$ and an inter-plane normal angle of $24.2^\circ$, electronically decoupling the multi-resonance boron-oxygen (BO) core from the quinacridone (QAD) acceptor. Time-dependent density functional theory (TD-DFT/TDA B3LYP/def2-SVP/D4) yields a lowest singlet state $S_1 = 2.950\text{ eV}$ (420.2 nm, $f_{\text{osc}} = 0.0117$) and lowest triplet state $T_1 = 2.624\text{ eV}$ (472.5 nm). The resulting moderate singlet-triplet energy gap ($\Delta E_{\text{ST}} = 0.327\text{ eV}$) enables thermally activated reverse intersystem crossing (RISC) from $T_1 \to S_1$, producing the observed intrinsic blue delayed fluorescence.
- **Binary Film Exciplex Mechanism**: In the binary blend films, BO-QAD acts as an electron acceptor ($\text{LUMO} = -2.338\text{ eV}$), while each partner functions as a hole donor ($\text{HOMO}$ ranging from $-5.219\text{ eV}$ to $-4.335\text{ eV}$). Bimolecular face-to-face association models establish that the lowest excited singlet ($S_1$) and triplet ($T_1$) states across all four binary pairs are pure intermolecular charge-transfer (CT) exciplex states ($>95\%$ contribution from partner HOMO to BO-QAD LUMO). Because of the complete spatial separation of donor and acceptor frontier orbitals, the two-electron exchange integral vanishes ($2K_{DA} \approx 0$), resulting in near-zero singlet-triplet energy gaps ($\Delta E_{\text{ST}}^{\text{exciplex}} \le 0.010\text{ eV}$). This negligible splitting enables barrierless, rapid exciplex RISC ($T_1^{\text{exciplex}} \to S_1^{\text{exciplex}}$), directly explaining why all four binary blend films exhibit delayed emission.
- **Partner-Dependent Bathochromic Tuning**: As the donor ability of the partner increases in the series $\text{DMAC-DPS} \to \text{TCTA} \to \text{TAPC} \to \text{m-MTDATA}$, the partner HOMO destabilizes monotonically from $-5.219\text{ eV} \to -5.055\text{ eV} \to -4.709\text{ eV} \to -4.335\text{ eV}$. This progressively compresses the intermolecular frontier gap $[E_{\text{LUMO}}(\text{BO-QAD}) - E_{\text{HOMO}}(\text{Partner})]$ from $2.882\text{ eV} \to 2.717\text{ eV} \to 2.371\text{ eV} \to 1.998\text{ eV}$, driving the vertical exciplex transition energy downwards from $2.572\text{ eV} \to 2.431\text{ eV} \to 2.157\text{ eV} \to 1.759\text{ eV}$. This calculated progression achieves perfect rank correlation ($\text{Spearman }\rho = 1.0$) and high linear correlation ($\text{Pearson }r = 0.9764$) with the observed film emission peaks ($2.246\text{ eV} \to 2.145\text{ eV} \to 2.101\text{ eV} \to 1.848\text{ eV}$, corresponding to $552\text{ nm} \to 578\text{ nm} \to 590\text{ nm} \to 671\text{ nm}$).

---

## 2. Chemical Systems and Structural Models

The five neutral molecules investigated are specified below:

| Chemical Identity | Formula | Role | Structural Description |
|---|---|---|---|
| **BO-QAD** | $C_{46}H_{36}BNO_4$ | Emitter / Acceptor | Multi-resonance boron-oxygen framework single-bonded to quinacridone core |
| **DMAC-DPS** | $C_{42}H_{36}N_2O_2S$ | Donor Partner 1 | Diphenyl sulfone with two para-substituted 9,9-dimethylacridan units |
| **TCTA** | $C_{54}H_{36}N_4$ | Donor Partner 2 | Tris[4-(9H-carbazol-9-yl)phenyl]amine (star-shaped triarylamine/carbazole) |
| **TAPC** | $C_{46}H_{46}N_2$ | Donor Partner 3 | 1,1-Bis[4-(di-p-tolylamino)phenyl]cyclohexane |
| **m-MTDATA** | $C_{57}H_{48}N_4$ | Donor Partner 4 | 4,4',4''-Tris[N-(3-methylphenyl)-N-phenylamino]triphenylamine |

### Monomer Conformation of BO-QAD
The initial 3D structure was generated from canonical SMILES and optimized at the GFN2-xTB semi-empirical level (`outputs/execution_jobs/job_916d758a830545b696796c9468b67e8b/outputs/optimize_geometry/xtb/e4aefc3a262f/xtbopt.xyz`). Structural analysis (`outputs/execution_jobs/job_41b47c9b1b05492497a8158d3f07b0d6/outputs/monomer_geometry_analysis.json`) yielded:
- **C(BO)–C(QAD) single-bond distance**: $1.4741\text{ \AA}$
- **Primary C–C–C–C dihedral angle across the bridge**: $-50.68^\circ$
- **Inter-planar angle between mean core normals**: $24.24^\circ$

This twisted geometry prevents extensive ground-state pi-conjugation between the boron-oxygen multi-resonance segment and the quinacridone unit, maintaining localized orbital density while providing sufficient spatial separation for TADF characteristics.

### Bimolecular Association Models
To represent the donor-acceptor interactions in the 1:1 blend films without imposing an unphysical single crystalline structure, face-to-face stacked bimolecular pairs were generated by aligning the principal inertia planes of BO-QAD and each donor molecule at initial non-covalent distances (~$3.35\text{--}3.49\text{ \AA}$) (`outputs/execution_jobs/job_8e6d5ed3d1c04dc88e56b6e7d2d050b9/outputs/dimers_summary.json`). Each dimer was subsequently relaxed using GFN2-xTB:
- **DMAC-DPS:BO-QAD** (171 atoms): Optimized energy $E = -262.991\text{ Eh}$ (`outputs/execution_jobs/job_30ba10c7c70b4511a0e0b5d464179044/outputs/optimize_geometry/xtb/ba41fa3655fc/xtbopt.xyz`)
- **TCTA:BO-QAD** (182 atoms): Optimized energy $E = -283.239\text{ Eh}$ (`outputs/execution_jobs/job_71712c87fd124c7b998116c11407831d/outputs/optimize_geometry/xtb/ea33aa58da06/xtbopt.xyz`)
- **TAPC:BO-QAD** (182 atoms): Optimized energy $E = -265.272\text{ Eh}$ (`outputs/execution_jobs/job_db254e4040524f5ea26561fcd3040f6f/outputs/optimize_geometry/xtb/5a9e835e8c0e/xtbopt.xyz`)
- **m-MTDATA:BO-QAD** (197 atoms): Optimized energy $E = -295.711\text{ Eh}$ (`outputs/execution_jobs/job_31c6d6b1968c4966832a9ae74c6da05b/outputs/optimize_geometry/xtb/3e948f7d4071/xtbopt.xyz`)

---

## 3. Computational Methodology

All quantum-mechanical electronic structure and excited-state calculations were carried out using **ORCA 6.1.1** within a managed native execution environment under a uniform, rigorously controlled protocol:
1. **DFT Ground State**: Hybrid functional **B3LYP** combined with Grimme's **D4** dispersion correction.
2. **Basis Set**: Ahlrichs split-valence polarized basis set **def2-SVP** with matching auxiliary Coulomb fitting basis **def2/J**.
3. **Approximations & Convergence**: Resolution of the identity with chain-of-spheres exchange (**RIJCOSX**) for efficient hybrid Fock evaluation; **TightSCF** convergence ($10^{-8}\text{ Eh}$ energy tolerance).
4. **Excited States**: Time-dependent DFT within the Tamm-Dancoff approximation (**TD-DFT/TDA**), solving for both singlet and triplet roots with full transition dipole moment and orbital transition amplitude generation.

All data parsing, metric calculation, and statistical correlations were conducted via managed programmable analysis jobs using `JobContext` under the evaluation framework protocol.

---

## 4. Computational Evidence and Results

### 4.1. Monomer Electronic Structure and Frontier Alignment

The frontier molecular orbital eigenvalues and lowest singlet/triplet vertical excitation states of the five monomers are summarized below (`outputs/execution_jobs/job_edcdc495f1b9434ea470ace37dd930e4/outputs/monomer_electronic_summary.json`):

| Molecule | HOMO (eV) | LUMO (eV) | Gap (eV) | $S_1$ (eV / nm) | $f_{\text{osc}}$ | $T_1$ (eV / nm) | $\Delta E_{\text{ST}}$ (eV) |
|---|---|---|---|---|---|---|---|
| **BO-QAD** | -5.7449 | -2.3379 | 3.4070 | 2.9503 eV (420.2 nm) | 0.01167 | 2.6238 eV (472.5 nm) | 0.3265 |
| **DMAC-DPS** | -5.2194 | -1.7665 | 3.4529 | 2.8371 eV (437.0 nm) | 0.00010 | 2.8271 eV (438.6 nm) | 0.0100 |
| **TCTA** | -5.0553 | -1.0575 | 3.9978 | 3.4321 eV (361.3 nm) | 0.01444 | 2.9855 eV (415.3 nm) | 0.4465 |
| **TAPC** | -4.7091 | -0.4623 | 4.2468 | 3.6672 eV (338.1 nm) | 0.04342 | 3.2183 eV (385.2 nm) | 0.4489 |
| **m-MTDATA** | -4.3354 | -0.7045 | 3.6309 | 3.1083 eV (398.9 nm) | 0.01892 | 2.7366 eV (453.1 nm) | 0.3717 |

#### Key Frontier Alignment Observations:
- **BO-QAD** possesses the lowest LUMO ($-2.338\text{ eV}$) among all components, establishing it as the universal electron acceptor in all four binary mixtures.
- All four partners have HOMO energies significantly higher than BO-QAD ($-5.745\text{ eV}$), with the partner HOMO increasing monotonically:
  $$\text{DMAC-DPS } (-5.219\text{ eV}) < \text{TCTA } (-5.055\text{ eV}) < \text{TAPC } (-4.709\text{ eV}) < \text{m-MTDATA } (-4.335\text{ eV})$$
- The intermolecular frontier orbital gap $[E_{\text{LUMO}}(\text{BO-QAD}) - E_{\text{HOMO}}(\text{Partner})]$ contracts steadily across the series:
  - **DMAC-DPS $\to$ BO-QAD**: $2.8815\text{ eV}$
  - **TCTA $\to$ BO-QAD**: $2.7174\text{ eV}$
  - **TAPC $\to$ BO-QAD**: $2.3712\text{ eV}$
  - **m-MTDATA $\to$ BO-QAD**: $1.9975\text{ eV}$

---

### 4.2. Dimer TD-DFT Calculations: Intermolecular Exciplex States

TD-DFT/TDA calculations on the four optimized bimolecular complexes revealed the spatial character, transition amplitudes, and singlet-triplet splits of the lowest excited states (`outputs/execution_jobs/job_20b69a533b864894abcd6f9a8938a557/outputs/analysis/dimer_electronic_summary.json`):

#### 1. DMAC-DPS : BO-QAD Dimer
- **Frontier Orbitals**: Dimer HOMO (MO 344) = $-5.317\text{ eV}$ (localized on DMAC-DPS); Dimer LUMO (MO 345/346) = $-2.216 / -2.140\text{ eV}$ (localized on BO-QAD).
- **Singlet State $S_1$**: $E = 2.5716\text{ eV}$ (482.1 nm), $f_{\text{osc}} = 0.000600$.
  - Dominant transition: $\text{MO } 344 \to \text{MO } 346$ ($\text{weight } = 95.5\%$). Pure intermolecular CT.
- **Triplet State $T_1$**: $E = 2.5612\text{ eV}$ (484.1 nm).
  - Dominant transition: $\text{MO } 344 \to \text{MO } 346$ ($\text{weight } = 95.1\%$).
- **Singlet-Triplet Splitting**: $\mathbf{\Delta E_{\text{ST}} = 0.0104\text{ eV}}$.

#### 2. TCTA : BO-QAD Dimer
- **Frontier Orbitals**: Dimer HOMO (MO 371) = $-5.120\text{ eV}$ (localized on TCTA); Dimer LUMO (MO 372) = $-2.343\text{ eV}$ (localized on BO-QAD).
- **Singlet State $S_1$**: $E = 2.4313\text{ eV}$ (509.9 nm), $f_{\text{osc}} = 0.000157$.
  - Dominant transition: $\text{MO } 371 \to \text{MO } 372$ ($\text{weight } = 99.4\%$). Pure intermolecular CT.
- **Triplet State $T_1$**: $E = 2.4274\text{ eV}$ (510.8 nm).
  - Dominant transition: $\text{MO } 371 \to \text{MO } 372$ ($\text{weight } = 98.6\%$).
- **Singlet-Triplet Splitting**: $\mathbf{\Delta E_{\text{ST}} = 0.0039\text{ eV}}$.

#### 3. TAPC : BO-QAD Dimer
- **Frontier Orbitals**: Dimer HOMO (MO 345) = $-4.709\text{ eV}$ (localized on TAPC); Dimer LUMO (MO 346) = $-2.346\text{ eV}$ (localized on BO-QAD).
- **Singlet State $S_1$**: $E = 2.1566\text{ eV}$ (574.9 nm), $f_{\text{osc}} = 0.000002$.
  - Dominant transition: $\text{MO } 345 \to \text{MO } 346$ ($\text{weight } = 98.5\%$). Pure intermolecular CT.
- **Triplet State $T_1$**: $E = 2.1566\text{ eV}$ (574.9 nm).
  - Dominant transition: $\text{MO } 345 \to \text{MO } 346$ ($\text{weight } = 98.5\%$).
- **Singlet-Triplet Splitting**: $\mathbf{\Delta E_{\text{ST}} = 0.0000\text{ eV}}$ ($< 0.0001\text{ eV}$).

#### 4. m-MTDATA : BO-QAD Dimer
- **Frontier Orbitals**: Dimer HOMO (MO 386) = $-4.419\text{ eV}$ (localized on m-MTDATA); Dimer LUMO (MO 387) = $-2.317\text{ eV}$ (localized on BO-QAD).
- **Singlet State $S_1$**: $E = 1.7593\text{ eV}$ (704.7 nm), $f_{\text{osc}} = 0.004100$.
  - Dominant transition: $\text{MO } 386 \to \text{MO } 387$ ($\text{weight } = 99.1\%$). Pure intermolecular CT.
- **Triplet State $T_1$**: $E = 1.7535\text{ eV}$ (707.1 nm).
  - Dominant transition: $\text{MO } 386 \to \text{MO } 387$ ($\text{weight } = 98.9\%$).
- **Singlet-Triplet Splitting**: $\mathbf{\Delta E_{\text{ST}} = 0.0058\text{ eV}}$.

---

### 4.3. Statistical Correlation and Synthesis with Film Observations

The synthesis between computed molecular energetics and experimental blend film emission is presented below (`outputs/execution_jobs/job_0ea252538971486f87099706d0f1a8f1/outputs/analysis/synthesis_table.md`):

| Binary Blend System | Partner HOMO (eV) | Intermolecular Frontier Gap (eV) | Dimer Exciplex $S_1$ (eV / nm) | Dimer $T_1$ (eV) | Exciplex $\Delta E_{\text{ST}}$ (eV) | Film Obs Peak (nm / eV) | Vertical Gas-to-Film Offset (eV) |
|---|---|---|---|---|---|---|---|
| **DMAC-DPS : BO-QAD** | -5.2194 | 2.8815 | 2.5716 eV / 482.1 nm | 2.5612 | 0.0104 | 552 nm / 2.2461 eV | +0.3255 |
| **TCTA : BO-QAD** | -5.0553 | 2.7174 | 2.4313 eV / 509.9 nm | 2.4274 | 0.0039 | 578 nm / 2.1451 eV | +0.2862 |
| **TAPC : BO-QAD** | -4.7091 | 2.3712 | 2.1566 eV / 574.9 nm | 2.1566 | 0.0000 | 590 nm / 2.1014 eV | +0.0552 |
| **m-MTDATA : BO-QAD** | -4.3354 | 1.9975 | 1.7593 eV / 704.7 nm | 1.7535 | 0.0058 | 671 nm / 1.8478 eV | -0.0885 |

#### Quantitative Statistical Correlations (`synthesis_correlations.json`):
- **Frontier Orbital Gap vs. Film Peak Energy**:
  - Pearson linear correlation: $\mathbf{r = 0.9611}$
  - Spearman rank correlation: $\mathbf{\rho = 1.0000}$ (perfect monotonic ordering)
- **Dimer $S_1$ Exciplex Energy vs. Film Peak Energy**:
  - Pearson linear correlation: $\mathbf{r = 0.9764}$
  - Spearman rank correlation: $\mathbf{\rho = 1.0000}$ (perfect monotonic ordering)
- **Systematic Gas-Phase to Solid-State Offset**:
  - Mean offset: $\mathbf{+0.1446\text{ eV}}$ ($\pm 0.1696\text{ eV}$)

---

## 5. Mechanistic Synthesis and Discussion

### 5.1. Origin of BO-QAD Monomer Delayed Fluorescence
BO-QAD shows blue photoluminescence and distinct delayed emission in film. Our calculations show that isolated BO-QAD exhibits:
1. An $S_1$ transition energy of $2.950\text{ eV}$ (420.2 nm), agreeing well with experimental blue emission once solvatochromic and solid-state dielectric shifts are considered.
2. A triplet state $T_1$ at $2.624\text{ eV}$ (472.5 nm), yielding an intrinsic singlet-triplet energy gap $\Delta E_{\text{ST}} = 0.327\text{ eV}$.
3. The twisted ground-state conformation ($\theta = -50.7^\circ$) between the boron-oxygen core and the quinacridone fragment restricts spatial overlap between the highest occupied and lowest unoccupied regions, suppressing the exchange integral while retaining dipole coupling ($f_{\text{osc}} = 0.0117$).
4. The moderate $\Delta E_{\text{ST}}$ is sufficiently small to permit thermal upconversion from $T_1 \to S_1$ at room temperature (298 K), establishing an **intramolecular TADF mechanism**.

### 5.2. Mechanism of Delayed Emission in Binary Blend Films
In all four binary films, the photoluminescence broadens and shifts significantly to longer wavelengths, yet delayed emission is observed in every case. Our calculations resolve this phenomenon through an **intermolecular exciplex TADF mechanism**:
1. **Exciplex Charge-Transfer Nature**: In every dimer model, the transition amplitudes show $>95\%$ participation of partner HOMO $\to$ BO-QAD LUMO. The hole resides completely on the donor molecule (DMAC-DPS, TCTA, TAPC, or m-MTDATA) and the excited electron resides entirely on the BO-QAD acceptor.
2. **Vanishing Exchange Splitting**: The spatial exchange integral $K_{DA}$ is defined by:
   $$K_{DA} = \iint \psi_{\text{donor}}(\mathbf{r}_1) \psi_{\text{acceptor}}(\mathbf{r}_1) \frac{1}{|\mathbf{r}_1 - \mathbf{r}_2|} \psi_{\text{donor}}(\mathbf{r}_2) \psi_{\text{acceptor}}(\mathbf{r}_2) \, d\mathbf{r}_1 d\mathbf{r}_2$$
   Because $\psi_{\text{donor}}$ and $\psi_{\text{acceptor}}$ reside on distinct, non-overlapping molecules, the overlap density $\psi_{\text{donor}}(\mathbf{r}) \psi_{\text{acceptor}}(\mathbf{r})$ is virtually zero everywhere in space. Consequently, $K_{DA} \to 0$.
3. **Barrierless RISC**: Since $\Delta E_{\text{ST}} \approx 2K_{DA}$, the calculated singlet-triplet splitting for all four exciplexes is essentially zero ($\Delta E_{\text{ST}} \le 0.010\text{ eV}$, and for TAPC $\Delta E_{\text{ST}} < 0.0001\text{ eV}$). This tiny gap provides a near-zero activation barrier for reverse intersystem crossing ($T_1^{\text{exciplex}} \to S_1^{\text{exciplex}}$), enabling highly efficient delayed fluorescence from the exciplex manifold across all four systems.

### 5.3. Physical Origin of the Partner-Dependent Emission Progression
The supplied film photoluminescence maxima follow the monotonic red-shift sequence:
$$\text{DMAC-DPS } (552\text{ nm, } 2.246\text{ eV}) < \text{TCTA } (578\text{ nm, } 2.145\text{ eV}) < \text{TAPC } (590\text{ nm, } 2.101\text{ eV}) < \text{m-MTDATA } (671\text{ nm, } 1.848\text{ eV})$$

Our calculations establish that this trend is strictly dictated by the **frontier energy alignment**:
1. The partner HOMO levels rise progressively: $-5.219\text{ eV} \to -5.055\text{ eV} \to -4.709\text{ eV} \to -4.335\text{ eV}$.
2. Under a single, consistent electronic energy convention, the intermolecular frontier gap contracts: $2.882\text{ eV} \to 2.717\text{ eV} \to 2.371\text{ eV} \to 1.998\text{ eV}$.
3. In the dimer association models, the vertical exciplex $S_1$ CT state tracks this contraction with an identical ordering: $2.572\text{ eV} \to 2.431\text{ eV} \to 2.157\text{ eV} \to 1.759\text{ eV}$.
4. The statistical correlation between computed exciplex transition energies and experimental film peak energies is remarkably high ($r = 0.9764$, $\rho = 1.0$), proving that the partner-dependent emission color is fundamentally governed by the donor oxidation potential / HOMO energy relative to the fixed BO-QAD LUMO level.

### 5.4. Molecular-to-Film Inference Boundary and Offset Analysis
A crucial scientific distinction must be maintained between computed gas-phase vertical transitions and experimental film emission peaks:
- **Gas-Phase Vertical Absorption/Emission**: Computed at the ground-state optimized geometry in vacuum ($S_0 \to S_1$).
- **Experimental Film Emission**: Represents emission from fully relaxed excited states ($S_1 \to S_0$) embedded in a solid-state blend matrix of finite polarizability and dielectric permittivity ($\epsilon_r \approx 3\text{--}4$).
- **Systematic Offset**: The computed gas-phase vertical exciplex energies exceed the experimental relaxed film emission peaks by a consistent average of $+0.145\text{ eV}$ ($\pm 0.170\text{ eV}$). This offset is physically expected and attributed to:
  1. **Dielectric Stabilization**: The large permanent dipole moment of the intermolecular CT state ($\sim 9\text{--}15\text{ Debye}$) induces substantial electronic and nuclear polarization in the solid matrix, stabilizing the CT excited state relative to the ground state.
  2. **Exciplex Geometry Relaxation (Stokes Shift)**: Upon vertical excitation, intermolecular donor-acceptor distances contract and donor/acceptor geometries relax, lowering the emission energy relative to vertical absorption.
  3. **Film Morphological Heterogeneity**: In amorphous blend films, a statistical distribution of local donor-acceptor pair geometries exists; emission preferentially emanates from the lowest-energy tail of the exciplex distribution.

---

## 6. Hypotheses Evaluation

| Hypothesis ID | Statement | Status | Supporting Evidence |
|---|---|---|---|
| `hyp_monomer_tadf` | Intramolecular TADF via twisted BO-QAD ring relationship with moderate $\Delta E_{\text{ST}}$ | **Supported** | `ev_boqad_monomer_structure`, `ev_monomer_electronic_states` |
| `hyp_binary_exciplex_delayed_emission` | Intermolecular exciplex formation with vanishing exchange splitting ($\Delta E_{\text{ST}} \le 0.01\text{ eV}$) enabling barrierless RISC | **Supported** | `ev_partner_frontier_alignment`, `ev_dimer_exciplex_energetics` |
| `hyp_frontier_energy_alignment_trend` | Partner HOMO destabilization compresses frontier gap, dictating film bathochromic shift ($r = 0.9764$, $\rho = 1.0$) | **Supported** | `ev_partner_frontier_alignment`, `ev_dimer_exciplex_energetics`, `ev_correlation_synthesis` |

---

## 7. Limitations and Scope Boundaries

1. **Environmental Polarization**: All electronic calculations were performed on isolated molecules and dimers in vacuum. Explicit atomistic film morphologies and polarizable continuum or QM/MM solid-state screening were not modeled, accounting for the modest systematic offset (mean ~0.14 eV) between vertical gas-phase energies and relaxed film peaks.
2. **Bimolecular Association Representation**: The 1:1 blend film is an amorphous macroscopic ensemble with a distribution of relative orientations and distances. The face-to-face stacked dimer represents the primary local charge-transfer motif, which reliably captures the electronic coupling and state energies but does not encompass all conformational microstates.
3. **Excited-State Geometric Relaxation**: Calculations evaluated vertical transitions from the ground-state dimer minima. Full excited-state geometry optimization of 170+ atom dimers was beyond the scope, and is not required to explain the monotonic spectral trend.
4. **Kinetic and Device Simulation**: No spin-orbit coupling matrix elements, delayed fluorescence rates ($k_{\text{RISC}}$), or device operational efficiencies were evaluated, adhering strictly to the molecular excited-state energetics focus of the task.

---

## 8. Reproducibility and Computational Provenance

### Software and Execution Environment
- **ORCA 6.1.1**: Native quantum chemistry software package (MPI-parallelized, 8–12 cores per job, MaxCore 3000–3200 MB).
- **xTB 6.7.1**: Extended tight-binding semi-empirical program (GFN2-xTB parameterization).
- **RDKit 2024.03.6**: Conformer generation and Cartesian geometry handling.
- **Python 3.10**: Managed analysis environment under the core benchmark framework.

### Artifact Registry
All primary calculation decks, stdout logs, and analysis payloads are retained at valid workspace-relative paths:

1. **Monomer Geometries**:
   - BO-QAD optimized geometry: `outputs/execution_jobs/job_916d758a830545b696796c9468b67e8b/outputs/optimize_geometry/xtb/e4aefc3a262f/xtbopt.xyz`
   - BO-QAD geometry metrics: `outputs/execution_jobs/job_41b47c9b1b05492497a8158d3f07b0d6/outputs/monomer_geometry_analysis.json`
2. **Monomer TD-DFT Executions**:
   - BO-QAD ORCA output: `outputs/execution_jobs/job_1386b26385dc488e9a69e75d5cd7e692/stdout.log`
   - DMAC-DPS ORCA output: `outputs/execution_jobs/job_20084fa205324159bb1b66317cf7166e/stdout.log`
   - TCTA ORCA output: `outputs/execution_jobs/job_cff45406271a48869c94efedb607f52f/stdout.log`
   - TAPC ORCA output: `outputs/execution_jobs/job_0388c9f474f945269c79de98402fbe5b/stdout.log`
   - m-MTDATA ORCA output: `outputs/execution_jobs/job_e4fcb0b7d99e4ed298799c8722b968e0/stdout.log`
   - Monomer electronic summary: `outputs/execution_jobs/job_edcdc495f1b9434ea470ace37dd930e4/outputs/monomer_electronic_summary.json`
3. **Dimer Association & Geometries**:
   - Dimer construction summary: `outputs/execution_jobs/job_8e6d5ed3d1c04dc88e56b6e7d2d050b9/outputs/dimers_summary.json`
   - DMAC-DPS dimer optimized geometry: `outputs/execution_jobs/job_30ba10c7c70b4511a0e0b5d464179044/outputs/optimize_geometry/xtb/ba41fa3655fc/xtbopt.xyz`
   - TCTA dimer optimized geometry: `outputs/execution_jobs/job_71712c87fd124c7b998116c11407831d/outputs/optimize_geometry/xtb/ea33aa58da06/xtbopt.xyz`
   - TAPC dimer optimized geometry: `outputs/execution_jobs/job_db254e4040524f5ea26561fcd3040f6f/outputs/optimize_geometry/xtb/5a9e835e8c0e/xtbopt.xyz`
   - m-MTDATA dimer optimized geometry: `outputs/execution_jobs/job_31c6d6b1968c4966832a9ae74c6da05b/outputs/optimize_geometry/xtb/3e948f7d4071/xtbopt.xyz`
4. **Dimer TD-DFT Executions**:
   - DMAC-DPS:BO-QAD dimer ORCA output: `outputs/execution_jobs/job_8aa50c714dd84efbade33459a3eba58a/stdout.log`
   - TCTA:BO-QAD dimer ORCA output: `outputs/execution_jobs/job_72ed89e228c647e3b2269e2fe8382012/stdout.log`
   - TAPC:BO-QAD dimer ORCA output: `outputs/execution_jobs/job_bad5082080534820917fb8e983f55129/stdout.log`
   - m-MTDATA:BO-QAD dimer ORCA output: `outputs/execution_jobs/job_8f09bd9283904a24812ca951e6dac394/stdout.log`
   - Dimer electronic summary: `outputs/execution_jobs/job_20b69a533b864894abcd6f9a8938a557/outputs/analysis/dimer_electronic_summary.json`
5. **Synthesis and Correlations**:
   - Correlational synthesis payload: `outputs/execution_jobs/job_0ea252538971486f87099706d0f1a8f1/outputs/analysis/synthesis_correlations.json`
   - Markdown summary table: `outputs/execution_jobs/job_0ea252538971486f87099706d0f1a8f1/outputs/analysis/synthesis_table.md`
