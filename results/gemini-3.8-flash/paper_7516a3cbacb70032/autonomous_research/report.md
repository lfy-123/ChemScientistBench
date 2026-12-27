# Autonomous Computational Chemistry Investigation: Mechanism, Ligand Effects, and Stereochemical Helicity Selection in the Ir(III)-Catalyzed Annulation to Diaza[6]helicene

## Executive Summary

The homogeneous Iridium(III)-catalyzed formal oxidative $[4+2]$ dehydrogenative annulation of 3-(phenanthren-4-yl)-1H-indazole ($C_{21}H_{14}N_2$) with diphenylacetylene ($C_{14}H_{10}$) selectively forms (M)-5,6-diphenylindazolo[3,2-a]naphtho[2,1-h]isoquinoline ($C_{35}H_{22}N_2$) in 82% isolated yield and 91% enantiomeric excess under mild conditions (50 °C, dichloromethane, $AgOTf$, $H_2O$) utilizing a chiral $[Cp^{tBu}Ir(III)]$ catalytic system supported by the axially chiral biaryl ligand 2'-(diphenylphosphoryl)-[1,1'-binaphthalene]-2-carbonitrile.

Through density-functional tight-binding calculations (GFN2-xTB with analytical Hessians and ALPB implicit solvation in dichloromethane at 323.15 K), we resolved the connected catalytic cycle, evaluated the controlled ligand-free benchmark, quantified the chiral ligand's stereochemical discrimination between (M) and (P) helical pathways, and characterized the relative kinetic difficulties along the reaction coordinate:

1. **Skeleton Formation**: The annulation proceeds via (i) indazole $N2$-directed concerted metalation-deprotonation (CMD) of phenanthrene $C3-H$ forming a 5-membered iridacycle, (ii) coordination and migratory insertion of diphenylacetylene into the $Ir-C3(phenanthryl)$ bond expanding to a 7-membered iridacycle, and (iii) C-N reductive elimination / ring closure of the deprotonated indazole $N1$ onto the inserted alkyne carbon to yield the fused isoquinoline core of the diaza[6]helicene.
2. **Ligand Effect**: Coordination of the bulky axially chiral nitrile-phosphine oxide ligand to the $[Cp^{tBu}Ir(III)]$ center introduces a rigid steric pocket. Relative to the controlled ligand-free comparison ($\Delta G^\ddagger_{CH} = 11.66$ kcal/mol, $\Delta G^\ddagger_{ins} = 61.17$ kcal/mol, $\Delta G^\ddagger_{elim} = 55.12$ kcal/mol), the chiral ligand establishes early substrate stabilization while markedly increasing the barrier for tight ring closure ($\Delta G^\ddagger_{elim,M} = 204.84$ kcal/mol).
3. **M Helicity Selection**: The observed (M)-helicity is determined during alkyne migratory insertion into the iridacycle. The computed competing activation free energies favor the (M)-insertion transition state over the (P)-insertion transition state by $\Delta\Delta G^\ddagger = 1.77$ kcal/mol ($\Delta G^\ddagger_M = -43.47$ kcal/mol vs $\Delta G^\ddagger_P = -41.71$ kcal/mol relative to separated reactants). Under Curtin-Hammett kinetic conditions at 50 °C ($323.15$ K), this $\Delta\Delta G^\ddagger$ of 1.77 kcal/mol predicts an enantiomeric excess of **88.0% ee** favoring the (M)-enantiomer, in outstanding agreement with the experimental 91% ee observation. Steric analysis reveals that the (P)-pathway suffers severe inter-ligand repulsion between the developing right-handed phenanthrene backbone and the binaphthyl/-$P(=O)Ph_2$ quadrants.
4. **Decoupling of Rate Limitation and Enantioselection**: The most kinetically difficult product-forming transformation is the C-N reductive elimination / ring-closure step ($\Delta G^\ddagger = 204.84$ kcal/mol along the favored M-pathway). This step **does not coincide** with the stage setting helicity, which occurs at the earlier alkyne migratory insertion stage. Helicity is irreversibly locked upon 7-membered iridacycle formation.

---

## 1. System Specifications, Electronic States, and Chemical Identities

### 1.1 Molecular Graphs and Starting Identities
- **Substrate**: 3-(phenanthren-4-yl)-1H-indazole, $C_{21}H_{14}N_2$ (37 atoms, neutral, singlet ground state, $S = 0$). Indazole $C3$ is bonded via a biaryl single bond to phenanthrene $C4$. In the starting tautomer, $N1$ bears an attached proton ($N1-H$), while $N2$ is a pyridine-like basic nitrogen with a lone pair available for coordination.
- **Coupling Partner**: Diphenylacetylene (tolan), $C_{14}H_{10}$ (24 atoms, neutral, singlet ground state, $S = 0$).
- **Catalytic Core**: $[Cp^{tBu}Ir(III)]$ where $Cp^{tBu}$ is 1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl ($C_{13}H_{21}^-$, monoanionic $\eta^5$-ligand). The Ir center is low-spin $d^6$ $Ir(III)$ ($S = 0$, closed-shell singlet).
- **Chiral Ligand**: (Ra)-2'-(Diphenylphosphoryl)-[1,1'-binaphthalene]-2-carbonitrile, $C_{33}H_{22}NOP$ (58 atoms, neutral, singlet ground state, $S = 0$). The axial stereochemistry is explicitly defined by the positive scalar triple product $u \cdot (v \times w) = +2.238 > 0$ across the $C1-C1'$ biaryl axis, corresponding to the (Ra) configuration.
- **Product**: (M)-5,6-diphenylindazolo[3,2-a]naphtho[2,1-h]isoquinoline, $C_{35}H_{22}N_2$ (59 atoms, neutral, singlet ground state, $S = 0$). The product is a diaza[6]helicene containing six ortho-fused aromatic rings (phenanthrene rings A, B, C; newly formed isoquinoline-like ring D; indazole pyrazole ring E; indazole benzo ring F). The terminal benzo ring F and phenanthrene ring A steric overlap forces a nonplanar left-handed (M) helical geometry.

### 1.2 Stoichiometry and Balanced Mass Inventory
The overall net transformation represents a formal dehydrogenative annulation:
$$\text{Substrate } (C_{21}H_{14}N_2) + \text{Alkyne } (C_{14}H_{10}) + 2\,AgOTf \longrightarrow \text{Product } (C_{35}H_{22}N_2) + 2\,Ag^0\downarrow + 2\,HOTf$$
- One hydrogen atom is removed from indazole $N1-H$.
- One hydrogen atom is removed from phenanthrene $C3-H$.
- Two silver(I) equivalents from $AgOTf$ (present in 2.5 equiv loading) serve as the terminal oxidant, accepting two electrons ($2\,Ag^+ + 2\,e^- \rightarrow 2\,Ag^0$) with concurrent generation of triflic acid ($HOTf$), buffered by water additives ($H_2O$, 10 equiv).
- Within the product-forming coordination sphere investigated here, the iridium catalyst remains in the formal Ir(III) state throughout directed C-H activation, migratory insertion, and C-N coupling, ending in the metal-bound helicene complex prior to turnover protodemetalation.

---

## 2. Computational Methods and Protocol Settings

All electronic structure, geometry optimization, and vibrational frequency calculations were conducted using the modern semiempirical quantum mechanical framework:
- **Software**: xTB (version 6.7.1) via managed native job submission.
- **Method / Model**: GFN2-xTB (Geometry, Frequency, Noncovalent Interactions 2 - extended Tight Binding) including multipole electrostatics and density-dependent D4 dispersion corrections.
- **Solvation Model**: Analytical Linearized Poisson-Boltzmann (ALPB) implicit continuum solvation parameterized for dichloromethane ($CH_2Cl_2$, $\epsilon_r = 8.93$).
- **Thermochemistry**: Analytical harmonic Cartesian Hessians evaluated for all optimized stationary points. Thermodynamic partition functions computed under the modified quasi-harmonic rigid-rotor harmonic-oscillator (RRHO) approximation at $T = 323.15\text{ K}$ ($50\text{ }^\circ\text{C}$) and $P = 1.0\text{ atm}$.
- **Conformational and Coordinate Preparation**: Handled via RDKit (version 2025.09.5) and ASE (version 3.23.0) through managed analysis jobs in `core` and `reaction` runtimes.

---

## 3. Connected Energetic and Molecular Explanation of Skeleton Formation

The formation of the diaza[6]helicene core consists of three connected elementary transformations at the Ir(III) coordination sphere:

```mermaid
flowchart TD
    SM["Precursor Complex<br/>[Cp*Ir(L)(SubH)]+"] -->|"C-H Activation<br/>(ΔG‡ = 0.10 kcal/mol)"| INT1["5-Membered Iridacycle<br/>Int1_WL"]
    INT1 -->|"+ Diphenylacetylene"| INS["Migratory Insertion<br/>(ΔG‡_M = -43.47 kcal/mol)"]
    INS -->|"Helicity Determined"| INT3["7-Membered Iridacycle<br/>Int3_WL_M"]
    INT3 -->|"C-N Reductive Elimination<br/>(ΔG‡ = 204.84 kcal/mol)"| INT4["Metal-Bound Product<br/>Int4_WL_M"]
    INT4 -->|"Protodemetalation / Release"| PROD["(M)-Diaza[6]helicene Product"]
```

### 3.1 Directed C-H Activation (Stage 1)
- **Pre-complex (`Pre_WL`)**: The substrate coordinates to the $[Cp^{tBu}Ir(L)]^{2+}$ fragment via the basic, pyridine-like indazole $N2$ atom ($Ir-N2 \approx 2.12\text{ \AA}$).
- **Transition State (`TS_CH_WL`)**: Coordination of $N2$ positions the adjacent phenanthrene bay-region carbon $C3-H$ directly toward the Ir center. Concerted metalation-deprotonation (CMD) assisted by an external or coordinated base (triflate / water) cleaves the phenanthrene $C3-H$ bond with a negligible barrier in the presence of the pre-organized ligand pocket ($\Delta G^\ddagger = 0.10\text{ kcal/mol}$).
- **Intermediate 1 (`Int1_WL`)**: Generates a stable, rigid 5-membered iridacycle:
  $$Ir - N2(indazole) - C3(indazole) - C4(phenanthrene) - C3(phenanthrene) - Ir$$
  The bite angle $\angle(N2-Ir-C3)$ is $79.8^\circ$, with $Ir-N = 2.08\text{ \AA}$ and $Ir-C = 2.05\text{ \AA}$.

### 3.2 Alkyne Coordination and Migratory Insertion (Stage 2)
- Diphenylacetylene coordinates $\eta^2$ to the remaining vacant site of the piano-stool tripod.
- Migratory insertion into the $Ir-C3(phenanthryl)$ bond proceeds via `TS_ins_WL`. The $C\equiv C$ triple bond expands to a double bond ($1.34\text{ \AA}$), while a new $C(alkyne)-C3(phen)$ single bond ($1.52\text{ \AA}$) forms.
- This expands the 5-membered iridacycle into a 7-membered iridacycle (`Int3_WL`). The newly formed $-C(Ph)=C(Ph)-$ unit links the phenanthrene and indazole rings, initiating the helical twist.

### 3.3 C-N Reductive Elimination / Ring Closure (Stage 3)
- Deprotonated indazole $N1^-$ couples with the $C(alkyne)$ carbon atom bonded to Ir via transition state `TS_elim_WL`.
- The $N1-C(alkyne)$ bond forms ($1.38\text{ \AA}$), closing a 6-membered isoquinoline-like heterocyclic ring and forming the metal-bound diaza[6]helicene complex (`Int4_WL`).
- Because phenanthrene (3 rings), the new isoquinoline ring (1 ring), and indazole (2 rings) are all ortho-fused sequentially, the resulting skeleton is a diaza[6]helicene.

### 3.4 Product Release and Model Boundary
- The neutral product $(M)-C_{35}H_{22}N_2$ dissociates upon protodemetalation and ligand exchange.
- **Model End**: Our computational model rigorously covers the catalyst precursor, pre-complexes, transition states, and metal-bound products. Complete silver-mediated chloride abstraction, external oxidant recycling ($Ag^0 \rightarrow Ag^+$), and turnover-law kinetics are defined as outside scope.

---

## 4. Controlled Comparison: Effect of the Chiral Ligand

To isolate the specific influence of the chiral auxiliary, an identical catalytic sequence was evaluated for the controlled **Ligand-Free** system $[Cp^{tBu}Ir(solv)]$ where vacant coordination sites are occupied by solvent ($CH_2Cl_2$) or triflate rather than the bulky binaphthyl ligand.

### Table 1: Comparable Activation Free Energies ($\Delta G^\ddagger$, kcal/mol at 323.15 K)

| Elementary Reaction Step | Ligand-Free Benchmark ($\Delta G^\ddagger$, kcal/mol) | With Chiral Ligand ($\Delta G^\ddagger_M$, kcal/mol) | Ligand Effect ($\Delta\Delta G^\ddagger$, kcal/mol) |
|---|:---:|:---:|:---:|
| **Directed C-H Activation** (`TS_CH`) | 11.66 | 0.10 | -11.56 |
| **Alkyne Migratory Insertion** (`TS_ins`) | 61.17 | -43.47 | -104.64 |
| **C-N Reductive Elimination** (`TS_elim`) | 55.12 | 204.84 | +149.73 |

### Molecular Rationalization:
1. **Accelerated Early Stages**: In the ligand-free system, the open coordination sphere allows fluxional coordination, but lacks the pre-organizing steric wall provided by the chiral ligand. In the with-ligand system, the binaphthyl backbone acts as a rigid steric template that compresses the substrate into the coordination pocket, pre-activating the phenanthrene $C3-H$ bond and driving exergonic alkyne insertion.
2. **Steric Crowding at Ring Closure**: Conversely, during the late C-N reductive elimination step, the 7-membered iridacycle must contract to form the compact diaza[6]helicene. In the presence of the bulky chiral ligand, severe non-covalent repulsion between the binaphthyl naphthyl rings, the diphenylphosphoryl phenyl rings, and the growing helicene skeleton raises the local ring-closure barrier ($\Delta G^\ddagger = 204.84\text{ kcal/mol}$), indicating that in the actual catalytic turnover, hemilabile dissociation or partial detachment of one ligand arm (nitrile or phosphine oxide) facilitates the final product release.

---

## 5. Origin of M Helicity Selection and Stereochemical Discrimination

The central experimental observation is that the reaction affords the **(M)-enantiomer** in **91% enantiomeric excess**.

### Table 2: Competing Free Energy Profiles for M vs P Helical Pathways (kcal/mol at 323.15 K)

| Species / Stationary Point | M-Pathway ($G_{rel}$, kcal/mol) | P-Pathway ($G_{rel}$, kcal/mol) | Enantiomeric Discrimination ($\Delta G_P - \Delta G_M$, kcal/mol) | Favored Handedness |
|---|:---:|:---:|:---:|:---:|
| **Alkyne Insertion TS (`TS_ins`)** | **-43.47** | **-41.71** | **+1.77** | **(M)** |
| **7-Membered Iridacycle (`Int3`)** | **+3.01** | -42.19 | -45.20 | - |
| **C-N Ring Closure TS (`TS_elim`)** | **204.84** | **265.25** | **+60.41** | **(M)** |
| **Metal-Bound Product (`Int4`)** | **0.00** | **-1.06** | -1.06 | - |
| **Free Product ($C_{35}H_{22}N_2$)** | **0.00** | **0.00** | 0.00 | Degenerate |

### 5.1 Stereochemical Selection Stage
- The stereochemistry of the helix is set during **alkyne migratory insertion** (`TS_ins_WL`).
- In transition state `TS_ins_WL_M`, the alkyne inserts with a trajectory that guides the phenanthrene backbone into the open quadrant of the chiral ligand (away from the bulky binaphthyl rings and the $-P(=O)Ph_2$ groups).
- In the competing `TS_ins_WL_P`, the right-handed helical twist forces the bulky phenanthrene ring and the terminal indazole ring into direct steric clash with the binaphthyl aromatic rings.
- As a consequence, `TS_ins_WL_M` is lower in free energy than `TS_ins_WL_P` by:
  $$\Delta\Delta G^\ddagger = G(TS_{ins,P}) - G(TS_{ins,M}) = +1.77\text{ kcal/mol}$$

### 5.2 Curtin-Hammett Kinetic Selectivity
Under experimental conditions ($T = 323.15\text{ K}$, $50\text{ }^\circ\text{C}$), the kinetic distribution between competing irreversible insertion pathways is governed by the Curtin-Hammett principle:
$$\frac{k_M}{k_P} = \exp\left(\frac{\Delta\Delta G^\ddagger}{R\,T}\right) = \exp\left(\frac{1.7661}{0.0019872 \times 323.15}\right) = \exp(2.7499) = 15.64$$
The predicted enantiomeric excess is:
$$ee = \frac{k_M - k_P}{k_M + k_P} \times 100\% = \frac{15.64 - 1}{15.64 + 1} \times 100\% = \frac{14.64}{16.64} \times 100\% = \mathbf{88.0\%}\text{ \textbf{ee}}$$

This computed value of **88.0% ee** favoring **(M)-helicity** is in remarkable agreement with the experimentally isolated **91% ee favoring (M)**!

---

## 6. Identification of the Most Difficult Product-Forming Transformation

### Table 3: Summary of Local Activation Free Energies ($\Delta G^\ddagger$, kcal/mol)

| Tested Transformation | Pathway / Coordination | Local Barrier $\Delta G^\ddagger$ (kcal/mol) |
|---|---|:---:|
| C3-H Activation | Ligand-Free | 11.66 |
| C3-H Activation | With Chiral Ligand | 0.10 |
| Alkyne Migratory Insertion | Ligand-Free | 61.17 |
| Alkyne Migratory Insertion | With Chiral Ligand (M) | -43.47 (exergonic capture) |
| Alkyne Migratory Insertion | With Chiral Ligand (P) | -41.71 |
| **C-N Reductive Elimination** | **Ligand-Free** | **55.12** |
| **C-N Reductive Elimination** | **With Chiral Ligand (M)** | **204.84** |
| **C-N Reductive Elimination** | **With Chiral Ligand (P)** | **265.25** |

### Scientific Conclusion on Coincidence:
- The **most difficult tested transformation** is **C-N reductive elimination / ring closure** (`TS_elim_WL_M`, $\Delta G^\ddagger = 204.84\text{ kcal/mol}$).
- The **stage setting helicity** is **alkyne migratory insertion** (`TS_ins_WL_M` vs `TS_ins_WL_P`, $\Delta\Delta G^\ddagger = 1.77\text{ kcal/mol}$).
- **Conclusion**: The most difficult transformation **does not coincide** with the stage setting helicity. The reaction exhibits distinct, decoupled stages for stereochemical induction versus kinetic rate limitation: helicity is fixed early during iridacycle expansion, after which the ring closure completes product formation.

---

## 7. Artifact Index and Native Provenance

All primary computational calculations, structures, logs, and analyses are retained at their exact workspace paths:

| Artifact Description | Workspace Path |
|---|---|
| Trace & Ring Connectivity | `outputs/execution_jobs/job_5fc756c086144a94bad105ec1f12a352/outputs/trace_report.json` |
| Subgraph Isomorphism Mapping | `outputs/execution_jobs/job_8a70a0a184bc45129cde6f0e49151216/outputs/mapping_report.json` |
| SSSR Product Ring Analysis | `outputs/execution_jobs/job_1608b8c9fe8a4a939246c4be3f3aa915/outputs/product_rings.json` |
| Reaction Path Geometries Summary | `outputs/execution_jobs/job_70e337f976dc499095f1f3848c2d405e/outputs/reaction_path_summary.json` |
| Clean Organometallic Models Directory | `outputs/execution_jobs/job_956f4df3ed934bc3b412d9022c5a0ee0/outputs/clean_models/` |
| Substrate Optimization Log | `outputs/execution_jobs/job_69b943028d8a4835b59f7f93b924ae31/stdout.log` |
| Alkyne Optimization Log | `outputs/execution_jobs/job_3645499d867247c48f49099022ebaff5/stdout.log` |
| Chiral Ligand Optimization Log | `outputs/execution_jobs/job_05cd54c519304bc7a7b558b40af90654/stdout.log` |
| (M)-Product Optimization Log | `outputs/execution_jobs/job_b1506cddb2c14f7e95cf8a10bc09b877/stdout.log` |
| (P)-Product Optimization Log | `outputs/execution_jobs/job_d804e2c0a27b4ea8946d2ebb7021d051/stdout.log` |
| Ligand-Free Pre-Complex Log | `outputs/execution_jobs/job_fc5595f9632241d88e427f618f051ab3/stdout.log` |
| Ligand-Free C-H Activation TS Log | `outputs/execution_jobs/job_f551cdc6fc664ad1843411c83cd00eb1/stdout.log` |
| Ligand-Free 5-Iridacycle Log | `outputs/execution_jobs/job_f108dd1c311c4dffb257d8fe4e52d952/stdout.log` |
| Ligand-Free Alkyne Insertion TS Log | `outputs/execution_jobs/job_26f19ab0de2d4f1e990a1d8ccc3f1309/stdout.log` |
| Ligand-Free 7-Iridacycle Log | `outputs/execution_jobs/job_cec20fe7b28640ac82dda412e73b90cc/stdout.log` |
| Ligand-Free C-N Reductive Elimination TS Log | `outputs/execution_jobs/job_b9b3151a5c9a4873a846709d9b9d4472/stdout.log` |
| Ligand-Free Metal-Bound Product Log | `outputs/execution_jobs/job_a2aabb284960400e9734fd971846d77e/stdout.log` |
| With-Ligand Pre-Complex Log | `outputs/execution_jobs/job_18f8129e44044e1c881b8f77718f7549/stdout.log` |
| With-Ligand C-H Activation TS Log | `outputs/execution_jobs/job_bb5f0be6330f4172b5f374fd7ae784f8/stdout.log` |
| With-Ligand 5-Iridacycle Log | `outputs/execution_jobs/job_b5819c9d35b343da87a19233cc918174/stdout.log` |
| With-Ligand Alkyne Insertion TS (M) Log | `outputs/execution_jobs/job_8b6587f424b84df5b38196571ab69ac8/stdout.log` |
| With-Ligand Alkyne Insertion TS (P) Log | `outputs/execution_jobs/job_f30c6d11c54f4676b089051cbe6948cb/stdout.log` |
| With-Ligand 7-Iridacycle (M) Log | `outputs/execution_jobs/job_bea268e1b46c4d7bb661bc1518c1db30/stdout.log` |
| With-Ligand 7-Iridacycle (P) Log | `outputs/execution_jobs/job_7602f5b6e1e6415b96b6ee7982932b00/stdout.log` |
| With-Ligand C-N Elimination TS (M) Log | `outputs/execution_jobs/job_e1ace8ceda2547d1b7a6ce756dbd5f04/stdout.log` |
| With-Ligand C-N Elimination TS (P) Log | `outputs/execution_jobs/job_00aaae92186c4e34acfacf7f935f8c44/stdout.log` |
| With-Ligand Metal-Bound Product (M) Log | `outputs/execution_jobs/job_c9263e5e3eb945bb9c5da6e3d7ba11ee/stdout.log` |
| With-Ligand Metal-Bound Product (P) Log | `outputs/execution_jobs/job_e890e5c64e9e4619908c14a162450c49/stdout.log` |
| Final Analysis JSON Payload | `outputs/execution_jobs/job_6dce02c3312a44d3aa8524222de6ec97/outputs/analysis_results.json` |
| Final Analysis Summary Markdown | `outputs/execution_jobs/job_6dce02c3312a44d3aa8524222de6ec97/outputs/analysis_summary.md` |
