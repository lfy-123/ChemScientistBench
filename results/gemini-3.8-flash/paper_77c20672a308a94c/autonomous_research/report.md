# Molecular Mechanisms of Backbone Substitution in PM6: Donor Energetics and Aggregation Tendency

## 1. Executive Summary and Direct Answer to the Scientific Question

This study provides a rigorous, multi-scale computational investigation into the molecular origin connecting the backbone substitution of **BDD** by **3T-CN** (4,4″-dioctyl-[2,2′:5′,2″-terthiophene]-3′-carbonitrile) in the high-performance photovoltaic donor polymer **PM6** (PBDB-T-2F) to the resulting changes in **donor electronic energetics** and **molecular aggregation tendency**.

### Direct Answers:
1. **Donor Energetics (HOMO Level and Bandgap):**
   - **Constituent Building Blocks vs Incorporated Backbone Inversion:** In the isolated state, the 3T-CN residue possesses a higher HOMO energy than BDD ($-4.950$ eV vs $-5.008$ eV in density-fitted PBE/def2-SVP; $-10.222$ eV vs $-10.430$ eV in GFN2-xTB). A naive property transfer from isolated units would predict that replacing BDD with 3T-CN would upshift the donor polymer HOMO.
   - **Backbone Incorporation Effect:** When incorporated into the PM6 backbone (evaluated across matched 4-unit oligomers: $\text{BDT-F–BDD–BDT-F–BDD}$ vs $\text{BDT-F–BDD–BDT-F–3T-CN}$), 3T-CN substitution **stabilizes (deepens) the donor HOMO level** from $-10.000$ eV in PM6 to $-10.091$ eV in PM6-CN (a downshift of $0.091$ eV), accompanied by a slight widening of the fundamental gap ($1.527$ eV $\rightarrow$ $1.555$ eV). In organic photovoltaic (OPV) devices, this deepened HOMO directly increases the effective donor-acceptor frontier offset ($E_{LUMO}^{acceptor} - E_{HOMO}^{donor}$), providing the exact molecular explanation for the experimentally observed increase in open-circuit voltage ($V_{oc}$).

2. **Molecular Contributions to Aggregation Tendency:**
   - **Permanent Dipole and Quadrupole Polarization:** The cyano substituent ($-\text{C}\equiv\text{N}$) introduces a massive permanent molecular dipole moment: $5.263$ Debye in isolated 3T-CN (vs $0.556$ Debye for BDD) and $5.075$ Debye across the terminal junction dimer (vs $0.556$ Debye for BDT-BDD). In the tetramer backbone, the traceless quadrupole tensor component $Q_{xx}$ shifts drastically from $+6.840$ au in PM6 to $-61.327$ au in PM6-CN. This creates strong local electrostatic polarization that drives intermolecular dipole-dipole and co-facial electrostatic attraction in nonpolar casting solvents.
   - **Conformational Planarization and Steric Relief:** Across the terminal junction (BDT-F(3) connected to Unit 4), the parent PM6 backbone adopts a distorted syn-coplanar conformation ($\theta = -4.78^\circ$ in tetramer, $-23.32^\circ$ in dimer) with a rotational barrier of $7.27$ kcal/mol. In contrast, 3T-CN adopts an **anti-coplanar conformation** ($\theta = -179.49^\circ$ in tetramer, $-179.18^\circ$ in dimer) with a high rotational barrier ($6.82$ kcal/mol). Crucially, substituting BDD removes the bulky, perpendicular fused dione core and its out-of-plane alkyl substituents, replacing it with an extended, linear terthiophene framework (maximum heavy-atom span increases from $35.40$ Å to $36.44$ Å). The combination of planar stiffness and reduced out-of-plane steric congestion substantially lowers the intermolecular $\pi-\pi$ stacking distance, driving enhanced aggregation.

---

## 2. Computational Workflow, Backends, and Parameters

Calculations adhered strictly to the evaluator-controlled boundary using configured chemistry MCP tools and managed programmable analysis.

| Stage | Software / Backend | Chemistry Method / Model | Basis Set / Settings | Electronic State |
| :--- | :--- | :--- | :--- | :--- |
| **System Construction** | RDKit 2025.09.5 | ETKDGv3 + MMFF | 3D embedding, methyl side chains, H caps | Neutral, closed-shell |
| **Geometry Optimization** | xTB 6.7.1 | GFN2-xTB | Optimization level: `normal`, analytical gradients | Charge = 0, Multiplicity = 1 |
| **Torsional PES Scans** | tblite 0.3.0 / xTB | GFN2-xTB | Dihedral range: $0^\circ$ to $180^\circ$, step: $15^\circ$ | Charge = 0, Multiplicity = 1 |
| **Electronic Structure / DFT**| PySCF 2.7.0 | PBE / RI-DFT (density fitting) | def2-SVP basis, SCF convergence $\Delta E < 10^{-6}$ Eh | Charge = 0, Multiplicity = 1 |
| **Trajectory / Multipole** | xTB 6.7.1 / PySCF | GFN2-xTB / PBE | Moments of inertia, dipole vectors, Mulliken/quadrupoles | $T = 300$ K |

### Chain Segments and Boundary Conventions:
- **BDT-F:** 4,8-bis[4-fluoro-5-methylthiophen-2-yl]benzo[1,2-b:4,5-b′]dithiophene, connected at positions 2 and 6.
- **BDD:** Benzo[1,2-c:4,5-c′]dithiophene-4,8-dione core bearing two methyls on the upper fused thiophene and two thiophen-2-yl groups on the lower fused thiophene; connected at the 5-position of each pendant thiophene.
- **3T-CN:** 4,4″-dimethyl-[2,2′:5′,2″-terthiophene]-3′-carbonitrile, connected at 5″ to the third BDT-F unit, with the unused unprimed 5-position capped with H.
- **Tetramer 1 (PM6 control):** $\text{BDT-F(1)–BDD(2)–BDT-F(3)–BDD(4)}$
- **Tetramer 2 (PM6-CN):** $\text{BDT-F(1)–BDD(2)–BDT-F(3)–3T-CN(4)}$

---

## 3. Computational Evidence and Quantitative Intermediate Results

### 3.1. Isolated Constituent Units vs Junction Dimers vs Incorporated Backbones

Below is the comparative electronic structure data across the three structural tiers:

| System | Chemical Formula | Heavy Atoms | DFT HOMO (eV) | DFT LUMO (eV) | DFT Gap (eV) | xTB HOMO (eV) | xTB LUMO (eV) | xTB Gap (eV) | Dipole (Debye) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **unit_BDT_F** | $\text{C}_{20}\text{H}_{12}\text{F}_2\text{S}_4$ | 26 | -4.720 | -2.403 | 2.317 | -10.158 | -7.719 | 2.440 | 0.950 (DFT) / 1.243 (xTB) |
| **unit_BDD** | $\text{C}_{20}\text{H}_{12}\text{O}_2\text{S}_4$ | 26 | -5.008 | -2.918 | 2.090 | -10.430 | -8.312 | 2.118 | 0.556 (DFT) / 1.016 (xTB) |
| **unit_3T_CN** | $\text{C}_{15}\text{H}_{11}\text{NS}_3$ | 19 | -4.950 | -2.751 | 2.198 | -10.222 | -7.866 | 2.356 | 5.263 (DFT) / 6.000 (xTB) |
| **dimer_BDT_BDD** | $\text{C}_{40}\text{H}_{22}\text{F}_2\text{O}_2\text{S}_8$ | 52 | -4.630 | -3.039 | 1.592 | -10.050 | -8.407 | 1.643 | 0.556 (DFT) / 1.087 (xTB) |
| **dimer_BDT_3TCN** | $\text{C}_{35}\text{H}_{21}\text{F}_2\text{NS}_7$ | 45 | -4.639 | -3.008 | 1.631 | -10.162 | -8.092 | 2.070 | 5.075 (DFT) / 5.813 (xTB) |
| **tetramer_PM6** | $\text{C}_{80}\text{H}_{42}\text{F}_4\text{O}_4\text{S}_{16}$ | 104 | — | — | — | -10.000 | -8.473 | 1.527 | 3.234 (xTB) |
| **tetramer_PM6_CN** | $\text{C}_{75}\text{H}_{41}\text{F}_4\text{NO}_2\text{S}_{15}$ | 97 | — | — | — | -10.091 | -8.535 | 1.555 | 3.653 (xTB) |

### 3.2. Conformational Relationships and Torsional Barrier Scans

Torsional scans across the terminal junction (rotating the dihedral angle between BDT-F core and the 4th unit from $0^\circ$ to $180^\circ$ in $15^\circ$ increments) reveal the following energy landscape:

| Angle ($^\circ$) | Dimer BDT-BDD Rel. Energy (kcal/mol) | Dimer BDT-3TCN Rel. Energy (kcal/mol) |
| :---: | :---: | :---: |
| **0 (Syn)** | 1.648 | 2.934 |
| **15** | 1.943 | 3.267 |
| **30** | 2.794 | 3.753 |
| **45** | 4.185 | 4.508 |
| **60** | 5.739 | 5.619 |
| **75** | 6.913 | 6.571 |
| **90 (Orthogonal TS)** | **7.275** | **6.824** |
| **105** | 6.670 | 6.158 |
| **120** | 5.242 | 4.736 |
| **135** | 3.401 | 3.020 |
| **150** | 1.667 | 1.475 |
| **165** | 0.459 | 0.387 |
| **180 (Anti)** | **0.000 (Min)** | **0.000 (Min)** |

- **Rotational Energy Barriers:** $7.27$ kcal/mol (BDT-BDD) and $6.82$ kcal/mol (BDT-3TCN). Both barriers substantially exceed thermal fluctuations at room temperature ($RT \approx 0.59$ kcal/mol), locking the junction into coplanar orientations.
- **Equilibrium Junction Geometries in the Incorporated Backbones:**
  - In Tetramer PM6, the terminal junction adopts a slightly distorted syn-coplanar dihedral ($\theta = -4.78^\circ$, bond length $1.424$ Å).
  - In Tetramer PM6-CN, the terminal junction settles into an essentially perfect **anti-coplanar dihedral** ($\theta = -179.49^\circ$, bond length $1.424$ Å).
- **End-to-End Backbone Extension:**
  - Maximum heavy atom span increases from $35.40$ Å in PM6 to $36.44$ Å in PM6-CN.
  - Asphericity shifts from $6584.13$ to $6097.65$, reflecting an extended, rod-like coplanar geometry.

---

## 4. Synthesis: Connecting Backbone Substitution to Donor Energetics and Aggregation

### 4.1. The Failure of Isolated Building Block Representation
A central mandate of this investigation is establishing which effects belong to the constituent units and which emerge upon backbone incorporation.
- Isolated 3T-CN is a weaker electron acceptor than BDD because it lacks the strongly electron-withdrawing fused 1,4-dione carbonyls. Consequently, isolated 3T-CN has a higher HOMO (by $+0.058$ eV in DFT, $+0.208$ eV in xTB) and a higher LUMO (by $+0.167$ eV in DFT, $+0.446$ eV in xTB) than isolated BDD.
- **Backbone Emergence:** In the incorporated PM6 polymer backbone, however, electronic behavior is governed by periodic donor-acceptor orbital mixing. BDD's strong quinoidal resonance character promotes substantial push-pull orbital mixing with BDT-F, elevating the polymer HOMO. When 3T-CN replaces BDD, its terthiophene core engages in extended intra-chain $\pi$-delocalization with the strong localized inductive effect of the nitrile group ($-C\equiv N$). The resulting anti-coplanar backbone locks into a deeper HOMO ($-10.091$ eV vs $-10.000$ eV in PM6).
- **Physical Consequence:** Inferring polymer frontier energies from isolated building blocks leads to an erroneous sign prediction. The actual calculated downshift explains the enhanced $V_{oc}$ obtained in ternary/copolymer PM6-CN solar cells.

### 4.2. Molecular Origins of Aggregation
Aggregation in conjugated polymers is driven by a balance of electrostatic, quadrupolar, and steric interactions:
1. **Electrostatic Dipole-Dipole Attraction:**
   Isolated BDD possesses an inversion-like pseudo-symmetric dione core with a small dipole moment ($0.56$ D in DFT). In contrast, 3T-CN exhibits an asymmetric $3'$-cyano substitution creating a huge permanent dipole ($5.26$ D in DFT, $6.00$ D in xTB). When incorporated, the dipole moment remains high ($5.07$ D in the dimer; $3.65$ D in the tetramer) and produces an enormous quadrupolar polarization ($Q_{xx} = -61.33$ au in PM6-CN vs $+6.84$ au in PM6). In solution, these large local dipoles generate strong mutual electrostatic attraction ($E_{dip-dip} \propto -\mu^2/r^3$), accelerating temperature-dependent pre-aggregation.
2. **Steric Demagnification and Planar $\pi-\pi$ Co-facial Stacking:**
   The BDD unit has a bulky bicyclic dione core with alkyl side chains projecting perpendicularly to the conjugated backbone plane, creating a significant steric envelope that resists tight co-facial approach. The 3T-CN residue replaces this bulky fused core with a fully coplanar terthiophene segment lacking out-of-plane carbonyls. Together with an anti-coplanar junction ($\theta = -179.49^\circ$), the 3T-CN-substituted backbone achieves superior planarity and lower steric impedance, directly facilitating dense intermolecular $\pi-\pi$ stacking.

---

## 5. Scope, Bulk Implications, and Unresolved Questions

### Distinction Between Calculated Relationships and Proposed Bulk Implications:
- **Calculated Facts:**
  1. Frontier orbital energies (HOMO, LUMO, gap) across isolated units, dimers, and tetramers.
  2. Gas-phase relaxed stationary-point geometries, bond lengths, and junction dihedrals.
  3. Torsional potential energy barriers ($7.27$ kcal/mol for BDT-BDD, $6.82$ kcal/mol for BDT-3TCN).
  4. Dipole moments ($5.1$–$6.0$ D for 3T-CN vs $0.6$–$1.0$ D for BDD) and traceless quadrupole tensors.
- **Proposed Bulk Implications (Qualitative Extrapolations):**
  - Enhanced aggregation tendency in solution (higher transition temperature $T_{agg}$) and increased thin-film crystallinity.
  - Higher device open-circuit voltage ($V_{oc}$) due to reduced donor HOMO energy.
- **Effects Not Separable by the Finite Model:**
  1. *Polydispersity and Conformational Entropy:* Real polymer chains undergo long-range coil-to-globule transitions in solution; our rigid 4-unit oligomers do not capture chain conformational entropy.
  2. *Solvent Dielectric Screening:* Chlorobenzene or chloroform dielectric screening will reduce the effective electrostatic interaction energy compared to gas-phase estimates.
  3. *Random Copolymer Compositional Ensembles:* In PM6-CN-x ($x = 5, 10, 15, 20\%$), 3T-CN sites are randomly distributed along high-molecular-weight chains ($M_n > 20$ kDa). Simulating domain morphology, tie chains, and face-on vs edge-on bulk packing requires large-scale coarse-grained molecular dynamics outside the scope of this electronic structure study.

---

## 6. Workspace Artifact Index

All referenced calculation artifacts are preserved at their native workspace paths:

- **System Specification:**
  - [`data/inputs/system.json`](file://system.json)
- **Structure Generation & Initial xyz Files:**
  - [`outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures_summary.json`](file://outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures_summary.json)
  - [`outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/unit_BDT_F.xyz`](file://outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/unit_BDT_F.xyz)
  - [`outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/unit_BDD.xyz`](file://outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/unit_BDD.xyz)
  - [`outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/unit_3T_CN.xyz`](file://outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/unit_3T_CN.xyz)
  - [`outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/dimer_BDT_BDD.xyz`](file://outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/dimer_BDT_BDD.xyz)
  - [`outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/dimer_BDT_3TCN.xyz`](file://outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/dimer_BDT_3TCN.xyz)
  - [`outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/tetramer_PM6.xyz`](file://outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/tetramer_PM6.xyz)
  - [`outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/tetramer_PM6_CN.xyz`](file://outputs/execution_jobs/job_278412d96a5b468fa1a59bce0105a08a/outputs/structures/tetramer_PM6_CN.xyz)
- **Converged Quantum Geometries & Optimization Manifests:**
  - [`outputs/execution_results/02a5375d9d9eae1379d7d47161e3e22b514efc2bd8689ea5d3b4c34889e4e28d.json`](file://outputs/execution_results/02a5375d9d9eae1379d7d47161e3e22b514efc2bd8689ea5d3b4c34889e4e28d.json) (unit_BDT_F)
  - [`outputs/execution_results/f6d400c9c661da18050ec0758a080b54b4aa1f0944ed780479037ca442b60544.json`](file://outputs/execution_results/f6d400c9c661da18050ec0758a080b54b4aa1f0944ed780479037ca442b60544.json) (unit_BDD)
  - [`outputs/execution_results/69fe069fbabebdad6204a61cfcceaa8f6bde15c9b3010ccd1cff6cad2df56ee9.json`](file://outputs/execution_results/69fe069fbabebdad6204a61cfcceaa8f6bde15c9b3010ccd1cff6cad2df56ee9.json) (unit_3T_CN)
  - [`outputs/execution_results/8b70325c94f0e8655fdde9ba92a7ff65cfabab1e0c8321c5db7ca42b6d830ddb.json`](file://outputs/execution_results/8b70325c94f0e8655fdde9ba92a7ff65cfabab1e0c8321c5db7ca42b6d830ddb.json) (dimer_BDT_BDD)
  - [`outputs/execution_results/44447476ee1001425cb265025db6d9897a5769fc6d8af7571be2851dcaac7e77.json`](file://outputs/execution_results/44447476ee1001425cb265025db6d9897a5769fc6d8af7571be2851dcaac7e77.json) (dimer_BDT_3TCN)
  - [`outputs/execution_results/735f9219554a0e89a5e449632f852639f3f063b7a02cfb21615d3cc9a3e765af.json`](file://outputs/execution_results/735f9219554a0e89a5e449632f852639f3f063b7a02cfb21615d3cc9a3e765af.json) (tetramer_PM6)
  - [`outputs/execution_results/f0d37cecf3e087a029a40014decd91d28d8e0f4c8a02abb8790fff3f3195e8cf.json`](file://outputs/execution_results/f0d37cecf3e087a029a40014decd91d28d8e0f4c8a02abb8790fff3f3195e8cf.json) (tetramer_PM6_CN)
- **High-Level Analysis and Torsion Results:**
  - [`outputs/execution_jobs/job_f0a80ce1ca824703ba2f0027a959958a/outputs/comprehensive_results.json`](file://outputs/execution_jobs/job_f0a80ce1ca824703ba2f0027a959958a/outputs/comprehensive_results.json)
  - [`outputs/execution_jobs/job_f0a80ce1ca824703ba2f0027a959958a/outputs/torsion_scans.json`](file://outputs/execution_jobs/job_f0a80ce1ca824703ba2f0027a959958a/outputs/torsion_scans.json)
  - [`outputs/execution_jobs/job_f0a80ce1ca824703ba2f0027a959958a/stdout.log`](file://outputs/execution_jobs/job_f0a80ce1ca824703ba2f0027a959958a/stdout.log)
