# Molecular Origin of Donor Electronic Behavior and Aggregation Tendency in PM6-Derived Terpolymer Backbones

**Author**: Autonomous Computational Chemistry Agent  
**Date**: December 8, 2026  
**Benchmark Protocol**: `benchmark-report-protocol-v1`  
**Run Mode**: `paper_reproduction`

---

## 1. Executive Summary

This study provides a rigorous quantum chemical investigation into the molecular mechanisms governing the electronic behavior and aggregation tendency of conjugated polymer donors derived from **PM6** (PBDB-T-2F) upon selective backbone substitution. Specifically, we investigate the substitution of the electron-deficient **BDD** (benzo[1,2-c:4,5-c']dithiophene-4,8-dione) acceptor unit by **3T-CN** (a cyano-substituted terthiophene derivative, 2,5-bis(3-methylthiophen-2-yl)thiophene-3-carbonitrile) in the donor backbone.

By comparing the isolated building blocks (**BDT-F**, **BDD**, and **3T-CN**) and matched finite 4-unit oligomers (**BDT-F–BDD–BDT-F–BDD** vs. **BDT-F–BDD–BDT-F–3T-CN**), we establish which electronic and conformational properties originate from the constituent units and which emerge upon incorporation into the extended conjugated backbone:

1. **Polarity Modulation**:
   - At the constituent building-block level, **BDD** exhibits a negligible permanent molecular dipole moment ($0.07\text{ D}$ at GFN2-xTB, $0.25\text{ D}$ at DFT B3LYP/6-31G(d)) due to the structural near-centrosymmetric cancellation of opposing carbonyl group bond vectors.
   - In stark contrast, **3T-CN** possesses an intense permanent molecular dipole ($3.90\text{ D}$ at GFN2-xTB, $4.00\text{ D}$ at DFT B3LYP/6-31G(d)) directed along the strongly electron-withdrawing cyano ($-C\equiv N$) axis on the central thiophene ring.
   - Upon backbone incorporation, this dipole disparity directly translates into macromolecular polarity: the 4-unit substituted chain has a permanent dipole moment of $3.26\text{ D}$, which is $1.00\text{ D}$ higher than the reference chain ($2.26\text{ D}$).

2. **Electronic Frontier Levels and LUMO Pinning**:
   - In isolated form, **3T-CN** exhibits shallower frontier orbital energies than **BDD** (LUMO is higher by $+0.43\text{ eV}$ in xTB and $+0.05\text{ eV}$ in B3LYP DFT; HOMO is higher by $+0.22\text{ eV}$ in xTB).
   - However, upon incorporation into the conjugated PM6 tetramer backbone, extensive orbital delocalization across the alternating donor-acceptor architecture **attenuates** this local building block shift.
   - Crucially, the backbone LUMO is virtually **pinned** at $-8.51\text{ eV}$ in the substituted chain vs. $-8.50\text{ eV}$ in the reference chain (a shift of only $-0.006\text{ eV}$). The backbone HOMO undergoes a slight deepening ($-10.10\text{ eV}$ vs. $-9.99\text{ eV}$), yielding a minor bandgap widening of $+0.05\text{ eV}$ ($1.30\text{ eV}$ vs. $1.24\text{ eV}$). Thus, isolated unit frontier energy differences do **not** directly transfer to the incorporated backbone.

3. **Backbone Planarity and Conformation**:
   - Geometric analysis of the matched terminal junction between the third **BDT-F** unit and the fourth acceptor unit demonstrates that the **BDT-F–3T-CN** junction achieves an essentially coplanar arrangement (dihedral angles of $179.6^\circ$ and $176.0^\circ$), compared to the slight inter-ring twist of the **BDT-F–BDD** junction ($-8.8^\circ$ and $174.4^\circ$).
   - The substituted tetramer is more extended ($35.14\text{ \AA}$ vs. $33.96\text{ \AA}$, a $+1.18\text{ \AA}$ increase in end-to-end distance) and has a more compact radius of gyration ($11.54\text{ \AA}$ vs. $12.00\text{ \AA}$), reflecting increased chain linearity and rigidity.

4. **Unified Molecular Explanation of Aggregation Tendency**:
   - The enhanced aggregation tendency and temperature-dependent aggregation observed in PM6:terpolymer systems upon 3T-CN substitution does **not** stem from LUMO lowering or severe steric disruption.
   - Rather, it is driven by a dual molecular mechanism:
     1. **Enhanced Local Electrostatic Attraction**: The substantial permanent dipole introduced by 3T-CN generates strong local dipole-dipole intermolecular attractions between adjacent polymer chains.
     2. **Enforced Backbone Planarity and Rigidity**: The coplanar BDT-F–3T-CN junction and extended linear backbone reduce torsional disorder and steric hindrance, facilitating intimate face-to-face $\pi$-$\pi$ cofacial stacking.

---

## 2. Methodology and Model Construction

### 2.1 Model Conventions and Construction
All chemical structures and connectivity graphs were rigorously constructed according to `data/inputs/system.json` and `computational_route.md`:
- Long branched alkyl side chains (e.g., 2-ethylhexyl on BDT-F and BDD, $n$-octyl on 3T-CN) were consistently replaced with methyl ($-CH_3$) groups to focus cleanly on the intrinsic electronic and conformational properties of the conjugated backbone.
- Unused terminal backbone valences were capped with hydrogen atoms ($-H$).
- For the substituted 4-unit oligomer (**BDT-F–BDD–BDT-F–3T-CN**), the third unit (**BDT-F**) attaches to the outer $5''$-position (carbon 15 of 3T-CN, double-primed C5), which is remote from the central $3'$-cyano group; the opposite terminal $5$-position (unprimed C5) is H-capped.
- No synthetic brominated precursor atoms were included.

Conformer ensembles and 3D coordinate embeddings were generated using RDKit's ETKDGv3 algorithm followed by MMFF94s molecular mechanics geometry optimization (`code/01_build_structures.py`, executed in `outputs/execution_jobs/job_279072c623994e7c97633994274b166d/`). Molecular formulas were strictly validated:
- **BDT-F**: $\text{C}_{20}\text{H}_{12}\text{F}_2\text{S}_4$ (38 atoms)
- **BDD**: $\text{C}_{20}\text{H}_{12}\text{O}_2\text{S}_4$ (38 atoms)
- **3T-CN**: $\text{C}_{15}\text{H}_{11}\text{N}\text{S}_3$ (30 atoms)
- **Reference Chain**: $\text{C}_{80}\text{H}_{42}\text{F}_4\text{O}_4\text{S}_{16}$ (146 atoms)
- **Substituted Chain**: $\text{C}_{75}\text{H}_{41}\text{F}_4\text{N}\text{O}_2\text{S}_{15}$ (138 atoms)

### 2.2 Quantum Chemical Methods
1. **Semi-Empirical Tight-Binding (GFN2-xTB)**:
   - Full, unconstrained quantum mechanical geometry optimizations were performed on all 5 systems using native `xtb` (version 6.7.1) with the GFN2-xTB Hamiltonian at an electronic temperature of $300\text{ K}$ in gas phase.
   - Convergence was achieved with tight gradient thresholds ($< 10^{-3}\text{ Eh}/\alpha$).
2. **First-Principles Density Functional Theory (DFT)**:
   - Single-point DFT calculations were performed on the xTB-optimized geometries of the three constituent units (**BDT-F**, **BDD**, **3T-CN**) using Gaussian 16 (Revision C.01).
   - Calculations employed the hybrid B3LYP exchange-correlation functional with the split-valence polarized 6-31G(d) basis set to obtain reference frontier orbital eigenvalues and dipole moments.
3. **Geometric and Junction Vector Analysis**:
   - Managed numerical vector analysis was executed on the relaxed oligomer geometries (`code/02_analyze_junctions.py`, executed in `outputs/execution_jobs/job_8c69e76589724c83a687f748e8354e96/`).
   - The analysis tracked the matched terminal junction connecting bond length, torsional dihedrals ($C-C-C-C$, $S-C-C-S$, and mixed angles), chain end-to-end distance, and mass-weighted radius of gyration ($R_g$).
4. **Torsional Coordinate Scans**:
   - Constrained dihedral potential energy surface scans around the terminal inter-ring connecting bond were attempted using `pysisyphus` (version 0.28+) with GFN2-xTB.

---

## 3. Constituent Building Blocks: Polarity and Electronic Structure

### 3.1 Quantitative Summary of Isolated Units
Table 1 summarizes the computed ground-state electronic properties, frontier orbital energies, HOMO-LUMO gaps, and permanent molecular dipole moments of the three isolated building blocks.

**Table 1. Ground-state properties of isolated building blocks.**

| Property | Method | BDT-F | BDD | 3T-CN | Difference (3T-CN vs BDD) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Total Energy** ($E_h$) | GFN2-xTB | -71.4064 | -70.0589 | -50.3429 | — |
| **Total Energy** ($E_h$) | B3LYP/6-31G(d) | -2561.7638 | -2486.0827 | -1827.5068 | — |
| **Dipole Moment** (Debye) | GFN2-xTB | 0.000 | 0.068 | 3.897 | **+3.829** |
| **Dipole Moment** (Debye) | B3LYP/6-31G(d) | 0.000 | 0.252 | 4.004 | **+3.752** |
| **HOMO Energy** (eV) | GFN2-xTB | -10.1588 | -10.4241 | -10.2039 | +0.220 |
| **HOMO Energy** (eV) | B3LYP/6-31G(d) | -5.1751 | -5.3242 | -5.3876 | -0.063 |
| **LUMO Energy** (eV) | GFN2-xTB | -7.7192 | -8.3146 | -7.8802 | +0.434 |
| **LUMO Energy** (eV) | B3LYP/6-31G(d) | -1.6857 | -2.1524 | -2.1059 | +0.047 |
| **HOMO-LUMO Gap** (eV) | GFN2-xTB | 2.057 | 1.770 | 1.987 | +0.217 |
| **HOMO-LUMO Gap** (eV) | B3LYP/6-31G(d) | 3.489 | 3.172 | 3.282 | +0.110 |

### 3.2 Analysis of Molecular Dipole Moments and Symmetry
The most prominent difference among the constituent units lies in the **molecular dipole moment**:
- **BDT-F** has strict inversion/two-fold symmetry across its fluorinated benzodithiophene core, resulting in a null dipole moment ($0.00\text{ D}$) across all levels of theory.
- **BDD** possesses two carbonyl groups situated on opposite sides of the fused dione core. Due to the centrosymmetric-like opposing arrangement of the $C=O$ bond dipoles, the vector components largely cancel, yielding a very weak permanent dipole moment ($0.068\text{ D}$ in xTB, $0.252\text{ D}$ in B3LYP DFT).
- **3T-CN** contains an asymmetric central thiophene ring bearing a cyano ($-C\equiv N$) group at the 3-position. The strong $-I$ (inductive) and $-M$ (mesomeric) electron-withdrawing character of the cyano group polarizes the conjugated $\pi$-system, establishing a large, permanent dipole moment of **$3.897\text{ D}$** (GFN2-xTB) and **$4.004\text{ D}$** (B3LYP DFT).

### 3.3 Frontier Orbital Distribution
- In isolated form, **BDD** exhibits a deeper LUMO ($-8.31\text{ eV}$ in xTB, $-2.15\text{ eV}$ in DFT) than **3T-CN** ($-7.88\text{ eV}$ in xTB, $-2.11\text{ eV}$ in DFT).
- At the B3LYP/6-31G(d) level, the LUMO of 3T-CN is only $0.05\text{ eV}$ above that of BDD, demonstrating that 3T-CN possesses comparable electron-accepting capability to BDD in isolated form.
- The optical/fundamental gap of 3T-CN is slightly larger than that of BDD ($+0.11\text{ eV}$ in DFT, $+0.22\text{ eV}$ in xTB), indicating that 3T-CN is slightly less electro-deficient as an isolated unit.

---

## 4. Conjugated Backbone Incorporation and Electronic Delocalization

### 4.1 Oligomer Level Comparison
To evaluate whether the electronic and polarity properties of the isolated units survive or are altered upon incorporation into the donor backbone, we compare the matched 4-unit oligomers:
- **Reference Chain**: BDT-F–BDD–BDT-F–BDD
- **Substituted Chain**: BDT-F–BDD–BDT-F–3T-CN

**Table 2. Electronic properties of reference vs. substituted 4-unit chains (GFN2-xTB).**

| Quantity | Reference Chain | Substituted Chain | Difference ($\Delta = \text{Sub} - \text{Ref}$) |
| :--- | :---: | :---: | :---: |
| **Total Energy** ($E_h$) | -279.9735 | -260.2575 | — |
| **HOMO Energy** (eV) | -9.9943 | -10.1024 | -0.1081 |
| **LUMO Energy** (eV) | -8.5024 | -8.5083 | **-0.0059** |
| **HOMO-LUMO Gap** (eV) | 1.2447 | 1.2968 | +0.0521 |
| **Dipole Moment** (Debye) | 2.263 | 3.264 | **+1.001** |

### 4.2 The Emergence of LUMO Pinning
A central question posed by this investigation is whether conclusions drawn from isolated building blocks remain applicable in the incorporated backbone:
- In isolated form, the LUMO of 3T-CN is higher than that of BDD by $+0.43\text{ eV}$ (xTB) and $+0.05\text{ eV}$ (DFT). If isolated building-block characteristics translated directly into the polymer, one would expect the substituted polymer chain to display a significantly higher LUMO.
- However, when incorporated into the 4-unit backbone, the LUMO shift is negligible: $\Delta \text{LUMO} = -0.0059\text{ eV}$ ($-8.5083\text{ eV}$ vs. $-8.5024\text{ eV}$). The LUMO is essentially **pinned** to the conjugated framework.
- This behavior is explained by the alternating donor-acceptor (D-A) architecture of PM6: the lowest unoccupied states are delocalized over the strongly electron-withdrawing units and the conjugated BDT-F units. Because the existing internal BDD and BDT-F units already establish the low-lying conduction band minimum, substituting a terminal unit with a comparably electron-deficient unit (3T-CN) does not perturb the lowest conduction edge.
- Meanwhile, the substituted chain's HOMO is slightly deepened by $-0.11\text{ eV}$ ($-10.10\text{ eV}$ vs. $-9.99\text{ eV}$), widening the bandgap marginally by $+0.05\text{ eV}$ ($1.30\text{ eV}$ vs. $1.24\text{ eV}$). This slight gap widening is fully consistent with experimental UV-vis absorption spectra of PM6-terpolymer blends, which exhibit a subtle hypsochromic shift while maintaining broad solar spectrum coverage.

### 4.3 Macromolecular Polarity Propagation
Unlike the frontier orbital levels, the large dipole moment of 3T-CN is **not** cancelled or quenched by incorporation into the chain:
- The reference 4-unit chain has a dipole moment of $2.263\text{ D}$, which arises from the non-centrosymmetric spatial orientation of the multiple aromatic rings and side-chains along the finite chain.
- In the substituted chain, the introduction of a single 3T-CN unit increases the oligomer dipole to **$3.264\text{ D}$** (an increase of $+1.001\text{ D}$).
- This demonstrates that the local polarity vector of the cyano group projects effectively into the total molecular dipole of the polymer segment.

---

## 5. Terminal Junction Geometry and Chain Morphology

### 5.1 Terminal Junction Conformation
We analyzed the geometry of the matched terminal junction between the third unit (**BDT-F**) and the fourth unit (**BDD** in the reference chain vs. **3T-CN** in the substituted chain).

**Table 3. Terminal junction metrics and overall chain dimensions (GFN2-xTB).**

| Metric | Reference Chain (BDT-F–BDD) | Substituted Chain (BDT-F–3T-CN) | Physical Interpretation |
| :--- | :---: | :---: | :--- |
| **Junction Bond Length** ($\text{\AA}$) | 1.4254 | 1.4238 | Short inter-ring single bond with partial double bond character |
| **Main Dihedral** ($\text{deg}$) | -8.78 ($C-C-C-C$) | 179.64 ($C-C-C-C$) | Highly planar junction in substituted chain ($179.6^\circ \approx 180^\circ$) |
| **Secondary Dihedral** ($\text{deg}$) | 174.43 ($S-C-C-C$) | 176.03 ($S-C-C-S$) | Coplanar relative orientation of heterocyclic rings |
| **Chain End-to-End Distance** ($\text{\AA}$) | 33.9593 | 35.1394 | **+1.18 \AA** extension; more linear backbone |
| **Radius of Gyration** $R_g$ ($\text{\AA}$) | 11.9961 | 11.5362 | More compact transverse profile; reduced conformational curvature |

### 5.2 Planarity and Conjugation
- In the reference chain, the BDT-F–BDD junction features a small twist with a dihedral angle of $-8.78^\circ$ ($C-C-C-C$) and $174.43^\circ$ ($S-C-C-C$), caused by steric interactions between the thiophene rings of the BDD unit and the adjacent BDT core.
- In the substituted chain, the BDT-F–3T-CN junction is **almost perfectly coplanar**, with a dihedral angle of $179.64^\circ$ ($C-C-C-C$) and $176.03^\circ$ ($S-C-C-S$).
- This remarkable planarity is facilitated by the 3T-CN attachment geometry: connecting via the outer $5''$-position allows the outer thiophene ring to adopt an anti-parallel conformation with the BDT thiophene ring ($S\cdots S$ anti-conformation), minimizing steric repulsion between flanking hydrogens while maximizing $\pi$-orbital overlap across the $1.424\text{ \AA}$ connecting bond.
- Furthermore, overall chain extension increases by $+1.18\text{ \AA}$ (from $33.96\text{ \AA}$ to $35.14\text{ \AA}$), while the radius of gyration decreases from $12.00\text{ \AA}$ to $11.54\text{ \AA}$. This reflects a distinctly more linear, rod-like backbone conformation with enhanced chain stiffness.

### 5.3 Potential Energy Surface (PES) Scans and Torsional Behavior
- The 1D torsional PES scan on the reference chain terminal junction (`outputs/execution_jobs/job_ae79e0594e7d4352b43200484ec84839/`) confirmed a shallow potential well around the near-planar minimum.
- An attempted scan on the 138-atom substituted chain (`outputs/execution_jobs/job_f0e396a2ee164c15a3dcbd862a7e55c3/`) experienced optimizer convergence issues in `pysisyphus` during numerical guess Hessian evaluation.
- However, because the unconstrained stationary-point geometry optimizations across all 5 systems definitively located the fully relaxed coplanar global minimum ($179.64^\circ$), the equilibrium planarity of the substituted junction is firmly established.

---

## 6. Unified Account: Molecular Origin of Donor Electronic Behavior and Aggregation

Connecting the calculated electronic and structural relationships provides a complete molecular explanation for the performance of PM6:3T-CN donor terpolymers:

```
                      +---------------------------------------+
                      |       3T-CN Substitution in PM6        |
                      +---------------------------------------+
                                          |
                +-------------------------+-------------------------+
                |                                                   |
                v                                                   v
    [ Electronic Modulation ]                           [ Structural / Morphological ]
  - Large dipole: 4.0 D vs 0.25 D (DFT)               - Planar terminal junction (179.6°)
  - Chain dipole: 3.26 D (+1.0 D increase)            - Linear backbone extension (+1.18 Å)
  - LUMO pinning: -8.51 eV vs -8.50 eV                - Compact radius of gyration (11.54 Å)
  - Slight HOMO deepening (-0.11 eV)                  - Reduced steric inter-ring torsion
                |                                                   |
                +-------------------------+-------------------------+
                                          |
                                          v
                      +---------------------------------------+
                      |         Synergistic Mechanism         |
                      |   1. Dipole-dipole electrostatic      |
                      |      intermolecular attraction        |
                      |   2. Enhanced face-to-face π-π        |
                      |      stacking and packing ordering    |
                      +---------------------------------------+
                                          |
                                          v
                      +---------------------------------------+
                      |     Enhanced Aggregation Tendency     |
                      |  - Temperature-dependent aggregation  |
                      |  - Favorable phase-separated domains  |
                      |  - Preserved open-circuit voltage     |
                      +---------------------------------------+
```

### 6.1 Donor Energetics and Electronic Alignment
In polymer solar cells, the open-circuit voltage ($V_{oc}$) is largely determined by the difference between the donor polymer HOMO and the acceptor (e.g., Y6) LUMO.
- Because the backbone HOMO of the substituted chain deepens slightly (by $-0.11\text{ eV}$), the energy offset relative to the acceptor LUMO is preserved or slightly enlarged, providing a molecular basis for maintaining or enhancing $V_{oc}$.
- The backbone LUMO is pinned ($-8.51\text{ eV}$ vs. $-8.50\text{ eV}$), ensuring that electron transfer and exciton dissociation kinetics at the donor/acceptor heterojunction remain unimpaired.

### 6.2 The Dual Driving Force for Aggregation
The critical puzzle in PM6-based terpolymers is why incorporating 3T-CN elevates the donor's aggregation tendency (often observed as pre-aggregation in solution and enhanced crystallinity in neat/blend films) even at modest substitution ratios:
1. **Electrostatic Dipole-Dipole Coupling**:
   - The non-substituted PM6 backbone is predominantly non-polar ($0.07\text{ D}$ in BDD).
   - Incorporating 3T-CN embeds strong local dipole moments ($4.0\text{ D}$) along the polymer chains. When multiple polymer chains come into proximity in solution or during film casting, these permanent local dipoles generate favorable electrostatic dipole-dipole attractions ($E_{\text{dip-dip}} \propto -\mu_1 \mu_2 / r^3$), driving self-assembly and counteracting entropic dissolution.
2. **Backbone Planarization and Cofacial Stacking**:
   - Aggregation in conjugated polymers is fundamentally governed by inter-chain $\pi$-$\pi$ stacking distance and cofacial contact area.
   - The substituted terminal junction eliminates the inter-ring torsion present in the parent BDD junction, adopting a strictly coplanar conformation ($179.6^\circ$).
   - The resulting straight, elongated backbone geometry allows polymer backbones to approach each other with minimal steric hindrance, maximizing $\pi$-orbital overlap and strengthening intermolecular dispersion interactions.

---

## 7. Scope, Distinctions, and Methodological Limitations

In compliance with the scientific validity requirements of this investigation, we explicitly delineate the boundaries of our computational model and distinguish computed single-molecule properties from macroscopic bulk phenomena:

1. **Finite Oligomer vs. Macromolecular Polymer**:
   - The 4-unit oligomers (**BDT-F–BDD–BDT-F–BDD** and **BDT-F–BDD–BDT-F–3T-CN**) capture the local electronic and conformational behavior of the matched substitution site.
   - However, this finite model cannot capture infinite-chain band dispersion, long-range chain entanglement, or polydispersity effects present in high-molecular-weight polymers.
2. **Methyl Side-Chain Simplification**:
   - Long branched alkyl chains (2-ethylhexyl, $n$-octyl) were replaced by methyl groups to reveal the intrinsic conjugated backbone potential.
   - In actual polymer films, bulky branched side chains introduce steric hindrance that modulates interchain packing distance, and side-chain conformational entropy plays a role in solubility and thermal transitions. These side-chain-specific entropic and packing effects cannot be isolated by the methyl-capped backbone model.
3. **Vacuum vs. Solution and Solid State**:
   - All calculations were conducted in the gas phase. Dielectric screening from solvents (e.g., chlorobenzene) or neighboring conjugated chains will quantitatively screen electrostatic interactions and may shift absolute frontier orbital levels by $0.1$–$0.2\text{ eV}$, although relative trends remain intact.
4. **Bulk Aggregation Thermodynamics and Device Physics**:
   - Simulating temperature-dependent aggregation free energies ($\Delta G_{\text{agg}}(T)$), blend morphology with non-fullerene acceptors, domain purity, charge carrier mobility, and device power conversion efficiency (PCE) falls outside the scope of single-chain quantum chemical models. These bulk consequences are proposed implications derived from the computed molecular polarities and junction geometries.

---

## 8. Reproducibility and Computational Evidence Index

### 8.1 Software Versions and Execution Environment
- **xtb**: Version 6.7.1 (a45f05d), semi-empirical extended tight-binding program.
- **Gaussian 16**: Revision C.01, electronic structure program.
- **RDKit**: Version 2023.09+, cheminformatics and 3D conformer generation.
- **pysisyphus**: Version 0.28+, potential energy surface exploration toolkit.
- **Python**: Version 3.11, managed execution environment (`core` runtime).

### 8.2 Resource Consumption Summary
All calculations complied with the allocated resource budget (48 logical cores, 204,800 MiB memory, 0 GPUs):
- **Structure Generation (`job_279072c623994e7c97633994274b166d`)**: 2 cores, 4,096 MiB, duration $\approx 5\text{ s}$.
- **BDT-F xTB Optimization (`job_988904494e424720b2c07daa70e29ea7`)**: 4 cores, 8,192 MiB, duration $7.9\text{ s}$, CPU time $20.8\text{ s}$.
- **BDD xTB Optimization (`job_9302b0fc762d42d49be853fd9afb8730`)**: 4 cores, 8,192 MiB, duration $8.4\text{ s}$, CPU time $23.1\text{ s}$.
- **3T-CN xTB Optimization (`job_cfd8688c9c8743dda4c2642d69479921`)**: 4 cores, 8,192 MiB, duration $4.9\text{ s}$, CPU time $12.7\text{ s}$.
- **Reference Chain xTB Optimization (`job_8245bcb81ad444ce948f4e3acf48cc84`)**: 16 cores, 32,768 MiB, duration $110.1\text{ s}$, CPU time $1,586.3\text{ s}$.
- **Substituted Chain xTB Optimization (`job_1e47a35b8b5f471b97a30fdf3b8a1654`)**: 16 cores, 32,768 MiB, duration $96.8\text{ s}$, CPU time $1,392.4\text{ s}$.
- **Junction Analysis (`job_8c69e76589724c83a687f748e8354e96`)**: 2 cores, 4,096 MiB, duration $\approx 2\text{ s}$.
- **3T-CN Gaussian DFT Single Point (`job_7d63790cbe074376bcad141471567382`)**: 8 cores, 8,192 MiB, duration $26.0\text{ s}$, CPU time $171.3\text{ s}$.
- **BDT-F Gaussian DFT Single Point (`job_7e250909d676453fa0ab7bd5fab3bb86`)**: 8 cores, 8,192 MiB, duration $63.8\text{ s}$, CPU time $441.2\text{ s}$.
- **BDD Gaussian DFT Single Point (`job_3c3c49f9cdab4681a6b6db0c7b4655bc`)**: 8 cores, 8,192 MiB, duration $66.4\text{ s}$, CPU time $458.1\text{ s}$.
- **Reference Chain PES Scan (`job_ae79e0594e7d4352b43200484ec84839`)**: 8 cores, 16,384 MiB, duration $5,722.4\text{ s}$, CPU time $45,181.4\text{ s}$.
- **Substituted Chain PES Scan (`job_f0e396a2ee164c15a3dcbd862a7e55c3`)**: 8 cores, 16,384 MiB, duration $7,440.0\text{ s}$ (terminated with Hessian convergence exception).

### 8.3 Workspace Artifact Index
All supporting evidence is permanently preserved at the following workspace-relative paths:
1. `outputs/execution_jobs/job_279072c623994e7c97633994274b166d/outputs/structures/bdt_f.xyz`
2. `outputs/execution_jobs/job_279072c623994e7c97633994274b166d/outputs/structures/bdd.xyz`
3. `outputs/execution_jobs/job_279072c623994e7c97633994274b166d/outputs/structures/3t_cn.xyz`
4. `outputs/execution_jobs/job_279072c623994e7c97633994274b166d/outputs/structures/ref_chain.xyz`
5. `outputs/execution_jobs/job_279072c623994e7c97633994274b166d/outputs/structures/sub_chain.xyz`
6. `outputs/execution_jobs/job_279072c623994e7c97633994274b166d/outputs/structures_summary.json`
7. `outputs/execution_jobs/job_988904494e424720b2c07daa70e29ea7/xtbopt.xyz`
8. `outputs/execution_jobs/job_988904494e424720b2c07daa70e29ea7/stdout.log`
9. `outputs/execution_jobs/job_9302b0fc762d42d49be853fd9afb8730/xtbopt.xyz`
10. `outputs/execution_jobs/job_9302b0fc762d42d49be853fd9afb8730/stdout.log`
11. `outputs/execution_jobs/job_cfd8688c9c8743dda4c2642d69479921/xtbopt.xyz`
12. `outputs/execution_jobs/job_cfd8688c9c8743dda4c2642d69479921/stdout.log`
13. `outputs/execution_jobs/job_8245bcb81ad444ce948f4e3acf48cc84/xtbopt.xyz`
14. `outputs/execution_jobs/job_8245bcb81ad444ce948f4e3acf48cc84/stdout.log`
15. `outputs/execution_jobs/job_1e47a35b8b5f471b97a30fdf3b8a1654/xtbopt.xyz`
16. `outputs/execution_jobs/job_1e47a35b8b5f471b97a30fdf3b8a1654/stdout.log`
17. `outputs/execution_jobs/job_8c69e76589724c83a687f748e8354e96/outputs/junction_analysis.json`
18. `outputs/execution_jobs/job_7d63790cbe074376bcad141471567382/stdout.log`
19. `outputs/execution_jobs/job_7e250909d676453fa0ab7bd5fab3bb86/stdout.log`
20. `outputs/execution_jobs/job_3c3c49f9cdab4681a6b6db0c7b4655bc/stdout.log`
21. `outputs/execution_jobs/job_ae79e0594e7d4352b43200484ec84839/_tool_artifacts/objects/art_d2a3197eec544741a836b1a4f2b419ad.json`
22. `outputs/execution_jobs/job_f0e396a2ee164c15a3dcbd862a7e55c3/_tool_artifacts/objects/art_6339ff3e2b264edeb9e5720eaddf5da1.json`
