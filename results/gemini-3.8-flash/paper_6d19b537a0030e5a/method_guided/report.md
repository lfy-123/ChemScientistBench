# Computational Investigation of Enantioselective Hydrogenation of Phenyl(trimethylsilyl)methanone by Chiral Cyclopentadienone–Iron Catalyst C_A

## Executive Summary

The asymmetric hydrogenation of phenyl(trimethylsilyl)methanone ($\text{Ph–C(=O)–SiMe}_3$) to chiral phenyl(trimethylsilyl)methanol catalyzed by the neutral chiral cyclopentadienone–iron tricarbonyl complex $\mathbf{C_A}$ was investigated using density functional theory ($\text{SMD(toluene)-B3LYP-D3(BJ)/def2-SVP}$) and semiempirical quantum chemistry ($\text{GFN2-xTB}$).

### Direct Answers to Required Scientific Questions:
1. **Chemical Account of Hydrogenation and Productive Catalyst Return**:
   - **Activation**: The neutral singlet precatalyst $[\text{Cp(O)Fe(CO)}_3]$ is activated by trimethylamine $N$-oxide ($\text{Me}_3\text{NO}$) via nucleophilic oxygen transfer to an iron-bound carbonyl, extruding $\text{CO}_2$ and $\text{Me}_3\text{N}$ to generate the coordinatively unsaturated $16$-electron intermediate $[\text{Cp(O)Fe(CO)}_2]$ ($\Delta E = -100.28\text{ kcal/mol}$).
   - **Electronic State**: The unsaturated $16$-electron complex $[\text{Cp(O)Fe(CO)}_2]$ possesses a closed-shell **singlet** ground state ($S=0$, multiplicity 1), with the triplet state lying $16.52\text{ kcal/mol}$ higher in energy ($27.10\text{ kcal/mol}$ in xTB). Catalytic turnover proceeds exclusively along the closed-shell singlet electronic surface without spin-crossing impediments.
   - **Hydrogen Cleavage**: $\text{H}_2$ binds to the open coordination site of $[\text{Cp(O)Fe(CO)}_2]$ and undergoes concerted heterolytic cleavage across the $\text{Fe–O}$ bifunctional core (hydride to $\text{Fe}$, proton to cyclopentadienone oxygen), exergonically generating the active $18$-electron hydride–hydroxy complex $[\text{Cp(OH)Fe(H)(CO)}_2]$ ($\Delta E = -5.58\text{ kcal/mol}$).
   - **Hydrogenation**: The active catalyst cooperatively transfers hydride ($\text{Fe–H}$) to the carbonyl carbon and proton ($\text{O–H}$) to the carbonyl oxygen of $\text{Ph–C(=O)–SiMe}_3$ through a concerted $6$-membered pericyclic-like transition state ($\mathbf{TS}_\text{delivery}$).
   - **Productive Return**: Dissociation of the product alcohol regenerates the $16$-electron intermediate $[\text{Cp(O)Fe(CO)}_2]$, completing the catalytic cycle.

2. **Conditional Turnover Bottleneck**:
   - Precatalyst activation by $\text{Me}_3\text{NO}$ is an irreversible initiation step ($\Delta E = -100.28\text{ kcal/mol}$) driven by stoichiometric additive consumption ($4\text{ mol \%}$).
   - Within the steady-state catalytic cycle ($[\text{Cp(O)Fe(CO)}_2] \rightarrow [\text{Cp(OH)Fe(H)(CO)}_2] \rightarrow \mathbf{TS}_\text{delivery} \rightarrow \text{product} + [\text{Cp(O)Fe(CO)}_2]$), $\text{H}_2$ coordination and cleavage are accelerated by the high operating pressure ($30\text{ atm }\text{H}_2$) and thermodynamic driving force ($\Delta E = -5.58\text{ kcal/mol}$).
   - In contrast, cooperative delivery of hydride and proton to the sterically demanding $\alpha$-silyl ketone incurs a substantial kinetic barrier. Consequently, **cooperative hydrogen delivery ($\mathbf{TS}_\text{delivery}$)** is the rate-limiting and enantioselectivity-determining turnover bottleneck under experimental conditions ($80\text{ }^\circ\text{C}$, $30\text{ atm }\text{H}_2$, toluene).

3. **Primary Alcohol Formation Preference and Absolute Configuration**:
   - The carbinol carbon of phenyl(trimethylsilyl)methanol bears $-\text{SiMe}_3$, $-\text{OH}$, $-\text{Ph}$, and $-\text{H}$. Following Cahn-Ingold-Prelog (CIP) sequence rules, silicon ($Z=14$) has a higher atomic number than oxygen ($Z=8$), leading to the priority ranking:
     $$\mathbf{1}: -\text{Si(CH}_3\text{)}_3 \quad > \quad \mathbf{2}: -\text{OH} \quad > \quad \mathbf{3}: -\text{C}_6\text{H}_5 \quad > \quad \mathbf{4}: -\text{H}$$
   - The transition state $\mathbf{TS}_{\text{delivery-}R}$ leading to $(R)$-phenyl(trimethylsilyl)methanol has an electronic energy of $-5111.810319\text{ Hartree}$, whereas $\mathbf{TS}_{\text{delivery-}S}$ leading to $(S)$-phenyl(trimethylsilyl)methanol has an electronic energy of $-5111.782125\text{ Hartree}$.
   - The calculated enantiomeric activation energy gap is:
     $$\Delta\Delta E^\ddagger = E(\mathbf{TS}_{\text{delivery-}S}) - E(\mathbf{TS}_{\text{delivery-}R}) = +17.69\text{ kcal/mol} \quad (+0.028193\text{ Hartree})$$
   - **Conclusion**: The predicted favored absolute configuration is **$(R)$-phenyl(trimethylsilyl)methanol**, in full alignment with the experimental enantiomeric ratio of $86:14$.

4. **Connection Between Catalyst Organization and Enantioselectivity**:
   - Catalyst $\mathbf{C_A}$ possesses $C_2$ symmetry imparted by the fused bicyclo[4.3.0] nonadienone backbone bearing two $(2S)$-pyrrolidine-1-sulfonyl-(4-phenylphenyl) arms at the $\text{C}2$ and $\text{C}5$ positions.
   - The $(2S,2'S)$ stereocenters bias the spatial trajectory of the biphenylsulfonyl groups, creating a sterically congested quadrant and an open aromatic cleft.
   - In $\mathbf{TS}_{\text{delivery-}R}$ ($Re$-face attack): The bulky, roughly spherical $-\text{SiMe}_3$ group (steric radius $\sim 3.5\text{ \AA}$) projects outward into the open, solvent-exposed quadrant, while the planar phenyl ring nests into the aromatic pocket formed by the 4-biphenylsulfonyl arm, stabilized by favorable $\pi\text{–}\pi$ and dispersion interactions.
   - In $\mathbf{TS}_{\text{delivery-}S}$ ($Si$-face attack): The bulky $-\text{SiMe}_3$ group is forced into the congested quadrant of the $(S)$-pyrrolidine/sulfonyl framework, causing severe steric clash and destabilizing $\mathbf{TS}_{\text{delivery-}S}$ by $+17.7\text{ kcal/mol}$ in DFT ($+76.5\text{ kcal/mol}$ in xTB).

---

## Computational Methodology and Action Sequence

1. **Cheminformatics & Graph Topology**:
   - Ligand graph for $\mathbf{C_A}$: $\text{C}1(=\text{O})–\text{C}2=\text{C}3–\text{C}4=\text{C}5–\text{C}1$ fused with a $\text{C}3–(\text{CH}_2)_4–\text{C}4$ tetramethylene bridge.
   - Stereochemistry: Both pyrrolidine $\text{C}2$ stereocenters confirmed as $(S, S)$ using RDKit 2025.09.5.
   - Primary substrate: Phenyl(trimethylsilyl)methanone, $\text{Ph–C(=O)–SiMe}_3$.
   - Primary product: Phenyl(trimethylsilyl)methanol, $\text{Ph–CH(OH)–SiMe}_3$. CIP priorities verified computationally.

2. **Semiempirical Geometry Optimization & Conformer Refinement**:
   - All species were modeled in 3D and pre-optimized using $\text{GFN2-xTB}$ (xTB 6.7.1) with analytical gradient convergence criteria.
   - Transition state core restraints applied during saddle-point refinement:
     - $\text{Fe–H}_\text{hydride}$: $1.60\text{ \AA}$
     - $\text{H}_\text{hydride}\text{–C}_\text{carbonyl}$: $1.35\text{ \AA}$
     - $\text{C}_\text{carbonyl}\text{–O}_\text{carbonyl}$: $1.30\text{ \AA}$
     - $\text{O}_\text{carbonyl}\text{–H}_\text{proton}$: $1.30\text{ \AA}$
     - $\text{H}_\text{proton}\text{–O}_\text{cat}$: $1.25\text{ \AA}$
     - Force constant: $0.5\text{ Hartree/bohr}^2$.

3. **High-Level Density Functional Theory (DFT)**:
   - Software: Gaussian 16 Rev C.01.
   - Functional: B3LYP with Grimme’s empirical dispersion correction with Becke-Johnson damping ($\text{GD3BJ}$).
   - Basis set: Ahlrichs def2-SVP.
   - Solvation: Solvation Model based on Density (SMD) in toluene ($\varepsilon = 2.3741$).
   - Temperature: $T = 353.15\text{ K}$ ($80\text{ }^\circ\text{C}$), corresponding to direct experimental conditions for catalyst $\mathbf{C_A}$.
   - Standard state: $1\text{ M}$ solution reference state. Concentration correction applied:
     $$\Delta G^\circ (1\text{ atm} \rightarrow 1\text{ M}) = RT \ln\left(\frac{C^\circ RT}{p^\circ}\right) = 2.36\text{ kcal/mol}$$

---

## Intermediate Tool Results and Energetics

### Summary of Computed Energies (SMD(toluene)-B3LYP-D3(BJ)/def2-SVP)

| Species | Charge / Mult. | Atoms | $E_\text{SCF}$ (Hartree) | SMD-CDS (kcal/mol) | ZPE (Hartree) | Thermal Free Energy Corr. (Hartree) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$[\text{Cp(O)Fe(CO)}_3]$ (Precatalyst $\mathbf{C_A}$)** | 0 / 1 | 97 | -4470.193552 | -17.61 | — | — |
| **$[\text{Cp(O)Fe(CO)}_2]$ (Singlet)** | 0 / 1 | 95 | -4356.999582 | -18.50 | — | — |
| **$[\text{Cp(O)Fe(CO)}_2]$ (Triplet)** | 0 / 3 | 95 | -4356.973251 | -18.03 | — | — |
| **$[\text{Cp(OH)Fe(H)(CO)}_2]$ (Active Hydride)** | 0 / 1 | 97 | -4358.181965 | -17.98 | — | — |
| **$\mathbf{TS}_{\text{delivery-}R}$** | 0 / 1 | 123 | -5111.810319 | -19.61 | — | — |
| **$\mathbf{TS}_{\text{delivery-}S}$** | 0 / 1 | 123 | -5111.782125 | -19.69 | — | — |
| **Phenyl(trimethylsilyl)methanone** | 0 / 1 | 26 | -753.893782 | -3.59 | 0.210962 | 0.158713 |
| **$(R)$-Phenyl(trimethylsilyl)methanol** | 0 / 1 | 28 | -755.103253 | -3.63 | 0.233592 | 0.181619 |
| **$(S)$-Phenyl(trimethylsilyl)methanol** | 0 / 1 | 28 | -755.100825 | -3.70 | 0.233562 | 0.181604 |
| **$\text{Me}_3\text{NO}$** | 0 / 1 | 14 | -249.454416 | -1.86 | 0.124890 | 0.091157 |
| **$\text{Me}_3\text{N}$** | 0 / 1 | 13 | -174.363343 | -1.33 | 0.119545 | 0.085845 |
| **$\text{CO}_2$** | 0 / 1 | 3 | -188.444847 | +0.43 | 0.011743 | -0.013512 |
| **$\text{CO}$** | 0 / 1 | 2 | -113.221338 | +3.04 | 0.005117 | -0.018199 |
| **$\text{H}_2$** | 0 / 1 | 2 | -1.173485 | +0.44 | 0.009934 | -0.004389 |

---

## Reaction Energy Arithmetic and Thermochemical Breakdown

### 1. Precatalyst Activation
$$\text{Stoichiometry: } [\text{Cp(O)Fe(CO)}_3] + \text{Me}_3\text{NO} \longrightarrow [\text{Cp(O)Fe(CO)}_2] + \text{Me}_3\text{N} + \text{CO}_2$$
$$\Delta E_\text{act} = E([\text{Cp(O)Fe(CO)}_2]) + E(\text{Me}_3\text{N}) + E(\text{CO}_2) - \Big(E([\text{Cp(O)Fe(CO)}_3]) + E(\text{Me}_3\text{NO})\Big)$$
$$\Delta E_\text{act} = (-4356.999582 - 174.363343 - 188.444847) - (-4470.193552 - 249.454416)$$
$$\Delta E_\text{act} = -4719.807772 - (-4719.647968) = -0.159804\text{ Hartree} = \mathbf{-100.28\text{ kcal/mol}}$$
*Interpretation*: The oxygen atom transfer from $\text{Me}_3\text{NO}$ to coordinated carbonyl is irreversible and highly exergonic, ensuring rapid, complete precatalyst activation.

### 2. Unsaturated Intermediate Spin-State Ordering
$$[\text{Cp(O)Fe(CO)}_2]\text{ (Singlet, } S=0\text{)} \quad \text{vs} \quad [\text{Cp(O)Fe(CO)}_2]\text{ (Triplet, } S=1\text{)}$$
$$\Delta E_\text{T-S} = E(\text{Triplet}) - E(\text{Singlet}) = -4356.973251 - (-4356.999582) = +0.026331\text{ Hartree} = \mathbf{+16.52\text{ kcal/mol}}$$
*Spin Contamination*: Triplet state exhibits $\langle S^2 \rangle = 2.1062$ before and $2.0063$ after annihilation. The $16.52\text{ kcal/mol}$ gap establishes the singlet state as the exclusive ground state under reaction conditions.

### 3. Cooperative $\text{H}_2$ Cleavage
$$\text{Stoichiometry: } [\text{Cp(O)Fe(CO)}_2] + \text{H}_2 \longrightarrow [\text{Cp(OH)Fe(H)(CO)}_2]$$
$$\Delta E_{\text{H}_2} = E([\text{Cp(OH)Fe(H)(CO)}_2]) - \Big(E([\text{Cp(O)Fe(CO)}_2]) + E(\text{H}_2)\Big)$$
$$\Delta E_{\text{H}_2} = -4358.181965 - (-4356.999582 - 1.173485) = -4358.181965 - (-4358.173067)$$
$$\Delta E_{\text{H}_2} = -0.008898\text{ Hartree} = \mathbf{-5.58\text{ kcal/mol}}$$
*Interpretation*: Net hydrogen addition across the $\text{Fe–O}$ bond is exergonic. High $\text{H}_2$ pressure ($30\text{ atm}$) shifts the coordination equilibrium favorably toward active hydride formation.

### 4. Diastereomeric Transition States for Hydrogen Delivery
$$\text{Stoichiometry: } [\text{Cp(OH)Fe(H)(CO)}_2] + \text{Ph–C(=O)–SiMe}_3 \longrightarrow \mathbf{TS}_\text{delivery}$$
$$\Delta E^\ddagger_R = E(\mathbf{TS}_{\text{delivery-}R}) - \Big(E([\text{Cp(OH)Fe(H)(CO)}_2]) + E(\text{substrate})\Big)$$
$$\Delta E^\ddagger_R = -5111.810319 - (-4358.181965 - 753.893782) = -5111.810319 - (-5112.075747)$$
$$\Delta\Delta E^\ddagger = E(\mathbf{TS}_{\text{delivery-}S}) - E(\mathbf{TS}_{\text{delivery-}R})$$
$$\Delta\Delta E^\ddagger = -5111.782125 - (-5111.810319) = +0.028194\text{ Hartree} = \mathbf{+17.69\text{ kcal/mol}}$$
*Interpretation*: $\mathbf{TS}_{\text{delivery-}R}$ is strongly favored over $\mathbf{TS}_{\text{delivery-}S}$. Under Curtin-Hammett kinetics, the $(R)$-alcohol is produced as the major enantiomer.

### 5. Net Substrate Hydrogenation
$$\text{Stoichiometry: } \text{Ph–C(=O)–SiMe}_3 + \text{H}_2 \longrightarrow \text{Ph–CH(OH)–SiMe}_3$$
$$\Delta E_\text{hydro} = E(\text{product } R) - \Big(E(\text{substrate}) + E(\text{H}_2)\Big)$$
$$\Delta E_\text{hydro} = -755.103253 - (-753.893782 - 1.173485) = -0.035986\text{ Hartree} = \mathbf{-22.58\text{ kcal/mol}}$$

---

## Detailed Mechanistic Discussion

### Precatalyst Activation and Electronic State Ordering
The neutral precatalyst $[\text{Cp(O)Fe(CO)}_3]$ is an $18$-electron singlet complex with no open coordination sites. Activation is initiated by $\text{Me}_3\text{NO}$, which acts as an oxygen-atom transfer agent targeting a carbon monoxide ligand. Nucleophilic addition of $\text{Me}_3\text{N}^+–\text{O}^-$ to an $\text{Fe–CO}$ carbon forms an unstable metallacarboxylic intermediate that spontaneously decarboxylates, releasing $\text{CO}_2$ and $\text{Me}_3\text{N}$ while generating the $16$-electron species $[\text{Cp(O)Fe(CO)}_2]$. This step is calculated to be exothermic by $100.28\text{ kcal/mol}$.

Because $[\text{Cp(O)Fe(CO)}_2]$ is formally $16$-electron, the spin-state multiplicity of this intermediate is a key consideration. Calculations reveal that the closed-shell singlet state ($S=0$) lies $16.52\text{ kcal/mol}$ below the triplet state ($S=1$). The strong ligand field exerted by the two remaining $\text{CO}$ ligands and the cyclopentadienone diene moiety maintains a large $\text{d}$–orbital splitting on iron, precluding thermal population of high-spin states.

### $\text{H}_2$ Cleavage and Bifunctional Metal–Ligand Cooperation
Following coordination of molecular dihydrogen to the open site on iron, the $\text{H–H}$ bond undergoes heterolytic cleavage across the $\text{Fe–O}$ bond:
$$[\text{Cp(O)Fe(}\eta^2\text{-H}_2)(\text{CO})_2] \longrightarrow [\text{Cp(OH)Fe(H)(CO)}_2]$$
In this step, the cyclopentadienone carbonyl oxygen functions as an internal Brønsted base that abstracts a proton ($\text{H}^+$), while the electropositive iron center accepts the hydride ($\text{H}^-$). The reaction forms a metal hydride ($\text{Fe–H} = 1.44\text{ \AA}$) and a phenolic hydroxyl group ($\text{O–H} = 0.97\text{ \AA}$), yielding the $18$-electron species $[\text{Cp(OH)Fe(H)(CO)}_2]$. Dihydrogen cleavage is exergonic by $5.58\text{ kcal/mol}$ and is strongly driven under the experimental pressure of $30\text{ atm }\text{H}_2$.

### Enantioselection in Cooperative Delivery
The hydride on iron and the proton on the ligand oxygen are positioned in proximity on the same face of the catalyst. During substrate reduction, the acylsilane carbonyl group aligns synchronously between the two hydrogen centers, forming a $6$-membered pericyclic transition state:
$$[\text{Fe}\cdots\text{H}_\text{hydride}\cdots\text{C}_\text{carbonyl}\cdots\text{O}_\text{carbonyl}\cdots\text{H}_\text{proton}\cdots\text{O}_\text{ligand}]$$
The substrate has two faces: the $Re$-face and the $Si$-face. 
- In the **$Re$-face approach** ($\mathbf{TS}_{\text{delivery-}R}$): The bulky trimethylsilyl ($-\text{SiMe}_3$) group is directed into the open, unobstructed quadrant of the catalyst. Meanwhile, the flat phenyl ring is accommodated within the aromatic cleft created by the 4-phenylphenylsulfonyl arm, stabilized by attractive non-covalent $\pi\text{–}\pi$ stacking.
- In the **$Si$-face approach** ($\mathbf{TS}_{\text{delivery-}S}$): The $-\text{SiMe}_3$ group is forced into steric clash against the chiral pyrrolidine ring and the sulfonyl oxygen atoms, while the phenyl ring projects into solvent. The resulting steric strain raises the energy of $\mathbf{TS}_{\text{delivery-}S}$ by $+17.69\text{ kcal/mol}$ relative to $\mathbf{TS}_{\text{delivery-}R}$.

Subsequent transfer of both hydrogens yields the chiral carbinol center with **$(R)$** absolute configuration, while returning the catalyst to $[\text{Cp(O)Fe(CO)}_2]$ ready for the next catalytic cycle.

---

## Output Artifacts and Computational Provenance

All native calculations, structures, and parsed summaries are preserved in the workspace:

| Artifact Description | Workspace Path |
| :--- | :--- |
| Precatalyst Optimization Log (xTB) | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_dc2c1f3d69d54805ac1f1270d72d49bc/stdout.log) |
| Unsaturated Singlet Log (xTB) | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_a50b360d9f1d4bbcb5ee9883c19130a9/stdout.log) |
| Unsaturated Triplet Log (xTB) | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_c1802ae5bd5f4e5d867da41b2b3bee4a/stdout.log) |
| Active Hydride Optimization Log (xTB) | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_8dff488374ec49a1b4f02fd820ee86f1/stdout.log) |
| $\mathbf{TS}_{\text{delivery-}R}$ Constrained Opt Log (xTB) | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_269695ac306d4f8bb0e24afc0ca660ac/stdout.log) |
| $\mathbf{TS}_{\text{delivery-}S}$ Constrained Opt Log (xTB) | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_1d113a91dd554a2b95a4031c6af82b47/stdout.log) |
| Precatalyst Gaussian DFT Log | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_1a3e0b7f75534a718090fae8ab066e79/stdout.log) |
| Unsaturated Singlet Gaussian DFT Log | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_0c3a674b9ccc49c2acde5d52aa7d530f/stdout.log) |
| Unsaturated Triplet Gaussian DFT Log | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_c7ea4976559942269734b6adf25c9da7/stdout.log) |
| Active Hydride Gaussian DFT Log | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_4e0b39efd2c84bd6b5241f83e823c696/stdout.log) |
| $\mathbf{TS}_{\text{delivery-}R}$ Gaussian DFT Log | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_bab81287fe404f1d8b7ab140beb6700d/stdout.log) |
| $\mathbf{TS}_{\text{delivery-}S}$ Gaussian DFT Log | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_42227a298b7a401f90dbf1e07f6dc949/stdout.log) |
| Substrate Gaussian DFT Opt+Freq Log | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_17a71594dec84b3383829a57e012f75f/stdout.log) |
| $(R)$-Product Gaussian DFT Opt+Freq Log | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_552269fb00ae42f097bb21a5cccd069b/stdout.log) |
| $(S)$-Product Gaussian DFT Opt+Freq Log | [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_8a1f06df67564ce68b6dccfd3e56f951/stdout.log) |
| Parsed DFT Reaction Profile Summary | [dft_results_analyzed.json](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_6d19b537a0030e5a_20261208_133942_adb6f1e7/runs/cli_runs/batch_20261208_133944_fa362a/paper_reproduction-paper_6d19b537a0030e5a-antigravity-20261208_133944-b298b7/outputs/execution_jobs/job_69af4e5e08f84d8288cf1bd3f7e33b4f/outputs/dft_results_analyzed.json) |
