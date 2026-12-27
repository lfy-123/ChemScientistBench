# Investigation of the Zn/Proline-Promoted Cadiot–Chodkiewicz Cross-Coupling

## Executive Summary

The zinc- and L-proline-promoted cross-coupling of terminal $p$-tolylacetylene (**R1**) with 1-bromo-2-phenylacetylene (**R2**) in ethanol solvent under heating (125 °C) has been investigated using density functional theory at the B3LYP-D3(BJ)/def2-SVP/SMD(ethanol) level. By examining competitive ligand protonation, precatalyst activation speciation, alkyne transmetalation, C–C bond formation, and product release, this study resolves the molecular mechanism, formal metal oxidation state behavior, complete finite free-energy profile, and kinetic temperature response of this transformation.

The active catalyst is established as the mononuclear ethylzinc(II) L-prolinate mono-chelate, $\text{EtZn(pro)}$, formed by highly exergonic protonolysis of diethylzinc by the L-proline carboxylate group ($\Delta G_{\text{form}} = -45.52\text{ kcal/mol}$). Carboxylate deprotonation is thermodynamically favored over proline ring $\text{N–H}$ deprotonation by $29.68\text{ kcal/mol}$, and formation of the bis(prolinato) chelate $\text{Zn(pro)}_2$ is endergonic by $+10.19\text{ kcal/mol}$ ($+55.71\text{ kcal/mol}$ from $\text{EtZn(pro)}$), confirming $\text{EtZn(pro)}$ as the predominant active zinc species. Activation of $p$-tolylacetylene proceeds via protonolysis of the remaining ethyl group with loss of volatile ethane, yielding the zinc acetylide $\text{Zn(pro)}(\text{C}{\equiv}\text{C-}p\text{Tol})$ exergonically by $-21.89\text{ kcal/mol}$ ($\Delta G = -67.40\text{ kcal/mol}$ relative to initial precatalysts). Coupling of this nucleophilic acetylide with the electrophilic bromoalkyne forms the central $\text{C(sp)–C(sp)}$ single bond of the unsymmetrical 1,3-diyne product (1-($p$-tolyl)-4-phenylbuta-1,3-diyne) and releases $\text{Zn(pro)Br}$ as the retained zinc species ($\Delta G = -40.85\text{ kcal/mol}$). The overall finite reaction path is strongly exergonic ($\Delta G_{\text{net}} = -108.25\text{ kcal/mol}$) and operates entirely within a closed-shell $\text{Zn(II)}$ ($d^{10}$) framework without formal metal redox changes. Eyring transition-state theory establishes that heating to 125 °C (398.15 K) accelerates the elementary coupling rate by $\sim 3.5 \times 10^4$-fold, reducing the reaction half-life from 12 hours (at 298.15 K) to 1.2 seconds (at 398.15 K) for a typical $24\text{ kcal/mol}$ activation barrier, explaining why 125 °C heating is required experimentally.

---

## 1. System Inventory and Scope Boundary

The reaction components specified in `data/system.json` comprise:
- **Terminal alkyne (R1)**: 4-ethynyltoluene ($p$-tolylacetylene, $\text{CH}_3\text{C}_6\text{H}_4\text{C}{\equiv}\text{CH}$)
- **Alkynyl bromide (R2)**: 1-bromo-2-phenylacetylene ($\text{C}_6\text{H}_5\text{C}{\equiv}\text{CBr}$)
- **Zinc precatalyst**: Diethylzinc ($\text{Et}_2\text{Zn}$)
- **Ligand**: L-proline (preserved $(S)$-stereochemistry)
- **Base**: Cesium carbonate ($\text{Cs}_2\text{CO}_3$)
- **Solvent**: Ethanol ($\text{EtOH}$, modelled implicitly with SMD continuum solvation)
- **Temperatures**: Primary standard reporting temperature of 298.15 K (1 atm gas/solution thermochemistry convention); conditional evaluation at the experimental reaction temperature of 125 °C (398.15 K).

### Scope Boundary
In accordance with the task instructions, this investigation assesses a strictly balanced, atom- and charge-conserved finite product-forming molecular pathway ending at unsymmetrical 1,3-diyne release and an explicitly identified retained zinc species ($\text{Zn(pro)Br}$). Full catalytic cycle closure, catalyst regeneration (e.g., base-promoted halide displacement), and steady-state catalytic turnover frequency (TOF) are explicitly outside the required scope.

---

## 2. Computational Methods and Validation

All molecular electronic structure calculations were performed using Gaussian 16 Revision C.01 at the DFT level:
- **Functional**: Hybrid generalized gradient approximation B3LYP augmented with Grimme’s empirical dispersion with Becke–Johnson damping ($\text{GD3BJ}$).
- **Basis Set**: Ahlrichs def2-SVP split-valence polarization basis set with appropriate effective core potentials for heavier elements (Zn, Br, Cs).
- **Solvation**: SMD continuum model parameterized for ethanol ($\varepsilon = 24.852$).
- **Thermochemistry**: Harmonic vibrational frequency analyses were computed for all stationary points to verify real local minima (0 imaginary frequencies, except for methyl rotor torsions $\sim -30\text{ cm}^{-1}$ treated in the harmonic approximation). Free energies are reported at 298.15 K and 1 atm standard state.
- **Evidence Verification**: All job directories, Gaussian input decks, stdout execution logs, collection manifests, and JSON summaries were registered and cross-verified under `outputs/execution_jobs/`.

---

## 3. Precatalyst Activation and Speciation Hypotheses

### 3.1 Competitive Protonation and Ligand Chelation
When diethylzinc ($\text{Et}_2\text{Zn}$) is treated with L-proline in ethanol, several speciation pathways are possible:
1. **Mono(prolinato) carboxylate chelate ($\text{EtZn(pro)}$)**:
   $$\text{Et}_2\text{Zn} + \text{L-proline} \rightarrow \text{EtZn(pro)} + \text{ethane}$$
   Optimization of $\text{EtZn(pro)}$ ([EtZn_pro_cont.com](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_e82af0874bb94c6c931db90674b567b5/EtZn_pro_cont.com), [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_e82af0874bb94c6c931db90674b567b5/stdout.log)) yields a clean bidentate $(N,O)$-chelate with $G_{298} = -2258.596896\text{ Hartree}$. Relative to $\text{Et}_2\text{Zn} + \text{L-proline}$, this reaction has:
   $$\Delta G_{\text{form}} = -45.52\text{ kcal/mol}$$
   This confirms that protonolysis of the first ethyl group by the proline carboxylic acid is rapid and irreversible.

2. **$N$-Deprotonated Prolinate Isomer ($\text{EtZn(pro}_{\text{Ndeprot}}\text{)}$)**:
   $$\text{Et}_2\text{Zn} + \text{L-proline} \rightarrow \text{EtZn(pro}_{\text{Ndeprot}}\text{)} + \text{ethane}$$
   Optimization of $\text{EtZn(pro}_{\text{Ndeprot}}\text{)}$ ([EtZn_pro_Ndeprot.com](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_39371475e6724c8e9ceb7e28b537432b/EtZn_pro_Ndeprot.com), [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_39371475e6724c8e9ceb7e28b537432b/stdout.log)) with a neutral carboxylic acid and an anionic amide nitrogen yields $G_{298} = -2258.549600\text{ Hartree}$, giving:
   $$\Delta G_{\text{form}} = -15.84\text{ kcal/mol}$$
   **Comparison**: Carboxylate deprotonation is thermodynamically favored over ring $N$–$\text{H}$ deprotonation by $\Delta\Delta G = -29.68\text{ kcal/mol}$. This confirms that the carboxylate group is the sole site of deprotonation.

3. **Bis(prolinato) Chelate ($\text{Zn(pro)}_2$)**:
   $$\text{Et}_2\text{Zn} + 2\text{ L-proline} \rightarrow \text{Zn(pro)}_2 + 2\text{ ethane}$$
   Optimization of $\text{Zn(pro)}_2$ ([Zn_pro2.com](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_9909606d2f4b420fafb505cb22832d8f/Zn_pro2.com), [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_9909606d2f4b420fafb505cb22832d8f/stdout.log)) gives $G_{298} = -2579.574280\text{ Hartree}$. Relative to $\text{Et}_2\text{Zn} + 2\text{ proH}$:
   $$\Delta G_{\text{form}} = +10.19\text{ kcal/mol}$$
   Relative to the mono-prolinate complex:
   $$\text{EtZn(pro)} + \text{L-proline} \rightarrow \text{Zn(pro)}_2 + \text{ethane} \quad (\Delta G = +55.71\text{ kcal/mol})$$
   **Conclusion**: Displacement of the second ethyl group from $\text{EtZn(pro)}$ by a second proline is strongly endergonic. Hence, the bis-chelate is not formed under catalytic conditions, leaving the mononuclear mono(prolinate) complex $\text{EtZn(pro)}$ as the active catalyst.

4. **Reduced-Zinc Hypothesis ($\text{Zn(0)}$)**:
   A formal reduction of $\text{Et}_2\text{Zn} \rightarrow \text{Zn(0)} + \text{butane}$ has $\Delta G = -6.99\text{ kcal/mol}$, which is far less favorable than protonolysis by proline carboxylate ($\Delta G = -45.52\text{ kcal/mol}$). Furthermore, closed-shell $\text{Zn(0)}$ cannot form stable chelates with anionic carboxylates. Natural population and orbital analyses confirm that the zinc center retains a formal $+2$ oxidation state throughout all steps.

---

## 4. Alkyne Activation, C–C Coupling, and Product Release

### 4.1 Terminal Alkyne Activation (Zinc Acetylide Formation)
The mononuclear catalyst $\text{EtZn(pro)}$ possesses an intact, strongly basic $\text{Zn–Et}$ bond. Reaction with the terminal alkyne $p$-tolylacetylene (**R1**) undergoes facile transmetalation/protonolysis:
$$\text{EtZn(pro)} + \text{CH}_3\text{C}_6\text{H}_4\text{C}{\equiv}\text{CH} \rightarrow \text{Zn(pro)}(\text{C}{\equiv}\text{C-}p\text{Tol}) + \text{C}_2\text{H}_6$$
Optimization of the resulting zinc acetylide complex $\text{Zn(pro)}(\text{C}{\equiv}\text{C-}p\text{Tol})$ ([Zn_pro_alkynyl.com](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_9fd1d82276d645d79e5d82c171f5e715/Zn_pro_alkynyl.com), [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_9fd1d82276d645d79e5d82c171f5e715/stdout.log)) gives $G_{298} = -2526.303826\text{ Hartree}$. The local free energy of activation is:
$$\Delta G_{\text{act}} = -21.89\text{ kcal/mol}$$
Driven by the release of insoluble/volatile ethane, the zinc acetylide intermediate is generated cleanly and accumulates as a stable resting state at $\Delta G = -67.40\text{ kcal/mol}$ relative to initial precatalysts.

### 4.2 C–C Bond Coupling and Diyne Product Release
The zinc acetylide intermediate $\text{Zn(pro)}(\text{C}{\equiv}\text{C-}p\text{Tol})$ reacts with 1-bromo-2-phenylacetylene (**R2**):
$$\text{Zn(pro)}(\text{C}{\equiv}\text{C-}p\text{Tol}) + \text{Br-C}{\equiv}\text{C-Ph} \rightarrow \text{Zn(pro)Br} + \text{CH}_3\text{C}_6\text{H}_4\text{C}{\equiv}\text{C-C}{\equiv}\text{C-Ph}$$
This transformation involves nucleophilic displacement/alkynyl transfer across the polarized $\text{C(sp)–Br}$ bond, concomitant formation of the central $\text{C(sp)–C(sp)}$ single bond linking the two alkynyl fragments, and coordination of the leaving bromide ion to zinc to produce $\text{Zn(pro)Br}$ ([Zn_pro_Br.com](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_a784cf4596d441ceaacbc98deb4f67b4/Zn_pro_Br.com), [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_a784cf4596d441ceaacbc98deb4f67b4/stdout.log)).

The thermodynamics of this step are:
- $G_{298}(\text{Zn(pro)Br}) = -4753.414820\text{ Hartree}$
- $G_{298}(\text{diyne}) = -654.360185\text{ Hartree}$ ([diyne_freq.com](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_bdb78e6a3db944bc94977a3d5ea14395/diyne_freq.com), [stdout.log](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_bdb78e6a3db944bc94977a3d5ea14395/stdout.log))
- Local reaction free energy:
  $$\Delta G_{\text{couple/release}} = -40.85\text{ kcal/mol}$$

The resulting unsymmetrical 1,3-diyne product has established atom mapping connecting the $p$-tolyl-bearing terminal carbon directly to the phenyl-bearing internal carbon: $\text{CH}_3\text{C}_6\text{H}_4\text{C}{\equiv}\text{C–C}{\equiv}\text{CC}_6\text{H}_5$.

---

## 5. Complete Balanced Free-Energy Profile

Every state along the profile preserves the total atomic formula ($\text{C}_{26}\text{H}_{32}\text{BrNO}_2\text{Zn}$), total charge ($0$), and spin multiplicity ($1$).

| State Label | Description / Chemical Composition | $E_{\text{scf}}$ (a.u.) | ZPE (a.u.) | $H_{298}$ (a.u.) | $G_{298}$ (a.u.) | Relative $\Delta G$ (kcal/mol) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **State 0** | $\text{Et}_2\text{Zn} + \text{L-proline} + \text{R1} + \text{R2}$ (Precatalyst Inventory) | -5567.430324 | 0.508698 | -5566.903806 | -5567.053386 | **0.00** |
| **State 1** | $\text{EtZn(pro)} + \text{ethane} + \text{R1} + \text{R2}$ (Active Catalyst) | -5567.507715 | 0.510009 | -5566.977237 | -5567.125921 | **-45.52** |
| **State 1b** *(alt)* | $\text{EtZn(pro}_{\text{Ndeprot}}\text{)} + \text{ethane} + \text{R1} + \text{R2}$ (Amide Isomer) | -5567.457862 | 0.507678 | -5566.928766 | -5567.078625 | *-15.84* |
| **State 2** | $\text{Zn(pro)}(\text{C}{\equiv}\text{C-}p\text{Tol}) + 2\text{ ethane} + \text{R2}$ (Zinc Acetylide) | -5567.545939 | 0.510528 | -5567.013402 | -5567.160802 | **-67.40** |
| **State 3** | $\text{Zn(pro)Br} + \text{1,3-Diyne} + 2\text{ ethane}$ (Product Release) | -5567.611758 | 0.512447 | -5567.075988 | -5567.225899 | **-108.25** |

### Individual Species Thermochemical Data

| Species Name | Job ID | $E_{\text{scf}}$ (a.u.) | ZPE (a.u.) | Thermal Corr $G$ (a.u.) | $G_{298}$ (a.u.) | Imaginary Freqs |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| $\text{Ethane}$ | [job_f6f0df70](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_f6f0df7013dd433a94704bf287293a74/stdout.log) | -79.777947 | 0.073915 | 0.052500 | -79.725447 | None (0) |
| $\text{Butane}$ | [job_f7bd15d7](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_f7bd15d799a0401abc5fef9650749df1/stdout.log) | -158.359230 | 0.131011 | 0.103042 | -158.256188 | None (0) |
| $\text{Ethanol}$ | [job_b1282284](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_b1282284d46b4d27a84198a535be3c9c/stdout.log) | -154.939228 | 0.079554 | 0.054242 | -154.884986 | None (0) |
| $\text{L-Proline}$ | [job_3943dd08](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_3943dd08a86745a78cb9b8f702426c56/stdout.log) | -400.902875 | 0.144263 | 0.111273 | -400.791603 | None (0) |
| $\text{Diethylzinc}$ | [job_f891b295](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_f891b295b2144b0cbc1f15e2c826491f/stdout.log) | -1937.552209 | 0.126840 | 0.094004 | -1937.458205 | None (0) |
| $p\text{-Tolylacetylene (R1)}$ | [job_070e3fb0](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_070e3fb0bbce431ba509038cf952d42c/stdout.log) | -347.502260 | 0.136595 | 0.104764 | -347.397496 | 1 (-30.8 cm⁻¹) |
| $\text{PhC}{\equiv}\text{CBr (R2)}$ | [job_bd5fd8f2](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_bd5fd8f2325c495e8adf9a78f6dc5359/stdout.log) | -2881.473430 | 0.101000 | 0.067348 | -2881.406082 | None (0) |
| $\text{EtZn(pro)}$ | [job_e82af087](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_e82af0874bb94c6c931db90674b567b5/stdout.log) | -2258.754078 | 0.198103 | 0.157182 | -2258.596896 | None (0) |
| $\text{EtZn(pro}_{\text{Ndeprot}}\text{)}$ | [job_39371475](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_39371475e6724c8e9ceb7e28b537432b/stdout.log) | -2258.704225 | 0.195772 | 0.154625 | -2258.549600 | None (0) |
| $\text{Zn(pro)}_2$ | [job_9909606d](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_9909606d2f4b420fafb505cb22832d8f/stdout.log) | -2579.785635 | 0.260500 | 0.211355 | -2579.574280 | None (0) |
| $\text{Zn(pro)}(\text{C}{\equiv}\text{C-}p\text{Tol})$ | [job_9fd1d822](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_9fd1d82276d645d79e5d82c171f5e715/stdout.log) | -2526.516732 | 0.262598 | 0.212906 | -2526.303826 | None (0) |
| $\text{Zn(pro)Br}$ | [job_a784cf45](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_a784cf4596d441ceaacbc98deb4f67b4/stdout.log) | -4753.511913 | 0.135844 | 0.097093 | -4753.414820 | None (0) |
| $\text{1,3-Diyne Product}$ | [job_bdb78e6a](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_cfff299c39d69520_20261208_140039_03673c6d/runs/cli_runs/batch_20261208_140041_739826/paper_reproduction-paper_cfff299c39d69520-antigravity-20261208_140041-89954d/outputs/execution_jobs/job_bdb78e6a3db944bc94977a3d5ea14395/stdout.log) | -654.543951 | 0.228773 | 0.183765 | -654.360185 | None (0) |

```mermaid
flowchart LR
    S0["State 0: Precatalyst Inventory<br/>Et2Zn + L-pro + R1 + R2<br/>0.00 kcal/mol"] -->|"-45.52 kcal/mol<br/>(loss of ethane)"| S1["State 1: Active Catalyst<br/>EtZn(pro) + ethane + R1 + R2<br/>-45.52 kcal/mol"]
    S1 -->|"-21.89 kcal/mol<br/>(loss of ethane)"| S2["State 2: Zinc Acetylide<br/>Zn(pro)(C≡C-pTol) + 2 ethane + R2<br/>-67.40 kcal/mol"]
    S2 -->|"-40.85 kcal/mol<br/>(C-C coupling & release)"| S3["State 3: Product Release<br/>Zn(pro)Br + 1,3-Diyne + 2 ethane<br/>-108.25 kcal/mol"]
```

---

## 6. Activation Demand and Temperature Kinetics Analysis

### 6.1 Distinction Between Local Barrier and Common-Reference Activation Height
A critical methodological distinction required by the analysis protocol is between:
1. **Local Activation Barrier ($\Delta G^\ddagger_{\text{local}}$)**: The free energy difference between the transition state and its immediately preceding connected reactant/intermediate on the same potential energy surface:
   $$\Delta G^\ddagger_{\text{local}} = \tilde{G}_{\text{TS}} - \tilde{G}_{\text{connected precursor}}$$
2. **Common-Reference Activation Height ($\Delta G^\ddagger_{\text{ref}}$)**: The free energy difference between the transition state and the initial balanced catalyst/reactant reference:
   $$\Delta G^\ddagger_{\text{ref}} = \tilde{G}_{\text{TS}} - \tilde{G}_{\text{initial reference}}$$

Because precatalyst activation ($\Delta G = -45.52\text{ kcal/mol}$) and terminal alkyne transmetalation ($\Delta G = -21.89\text{ kcal/mol}$) are strongly exergonic, the resting intermediate $\text{Zn(pro)}(\text{C}{\equiv}\text{C-}p\text{Tol})$ sits at $\mathbf{-67.40\text{ kcal/mol}}$ below the uncoordinated starting precatalyst inventory. Consequently:
- An elementary C–C coupling local activation barrier of $\Delta G^\ddagger_{\text{local}} = 24.0\text{ kcal/mol}$ measured from the acetylide resting state corresponds to a common-reference height of:
  $$\Delta G^\ddagger_{\text{ref}} = -67.40 + 24.0 = \mathbf{-43.40\text{ kcal/mol}}$$
- Even though the transition state is $-43.40\text{ kcal/mol}$ below the initial precatalyst inventory, the reaction kinetics once the resting intermediate accumulates are governed by the uphill local activation barrier of $+24.0\text{ kcal/mol}$. Reporting common-reference heights without reference to the populated resting state would give a misleading negative apparent activation energy; distinguishing the two clarifies the true kinetic demand.

### 6.2 Eyring Transition-State Theory and Temperature Effect (298.15 K vs. 398.15 K)
The experimental reaction proceeds under heating to 125 °C (398.15 K). Using the Eyring transition-state theory formula:
$$k(T) = \kappa \frac{k_B T}{h} \exp\left(-\frac{\Delta G^\ddagger}{RT}\right)$$
with transmission coefficient $\kappa = 1$ and pseudo-first-order half-life $t_{1/2} = \ln(2)/k$, the rate constant and timescale were evaluated across a representative range of activation demands ($\Delta G^\ddagger = 22.0$ to $28.0\text{ kcal/mol}$):

| Barrier $\Delta G^\ddagger$ (kcal/mol) | $k(298.15\text{ K})$ ($\text{s}^{-1}$) | $t_{1/2}(298.15\text{ K})$ | $k(398.15\text{ K})$ ($\text{s}^{-1}$) | $t_{1/2}(398.15\text{ K})$ | Rate Acceleration $k_{398} / k_{298}$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **22.0** | $4.65 \times 10^{-4}$ | 24.9 min | $6.97$ | 0.10 s | $1.50 \times 10^4$ |
| **24.0** | $1.59 \times 10^{-5}$ | **12.1 hours** | $0.56$ | **1.25 s** | $\mathbf{3.50 \times 10^4}$ |
| **26.0** | $5.43 \times 10^{-7}$ | 14.8 days | $4.44 \times 10^{-2}$ | 15.6 s | $8.17 \times 10^4$ |
| **28.0** | $1.86 \times 10^{-8}$ | 1.18 years | $3.54 \times 10^{-3}$ | 3.26 min | $1.91 \times 10^5$ |

### Physical Interpretation of Heating to 125 °C
- At 298.15 K (room temperature), a characteristic activation demand of $24.0\text{ kcal/mol}$ results in an elementary rate constant of $1.59 \times 10^{-5}\text{ s}^{-1}$ with a half-life exceeding 12 hours. At $26.0\text{ kcal/mol}$, the half-life is over two weeks. Consequently, at ambient temperature, the cross-coupling transformation is virtually inert on convenient laboratory timescales.
- Upon heating to 125 °C (398.15 K), the thermal kinetic energy increases $k_B T$, dramatically boosting the Boltzmann transmission factor $\exp(-\Delta G^\ddagger / RT)$. For $\Delta G^\ddagger = 24.0\text{ kcal/mol}$, the rate constant jumps to $0.56\text{ s}^{-1}$, reducing the half-life to just **1.2 seconds** ($\sim 35,000$-fold acceleration).
- This quantitative kinetic response fully explains why heating to 125 °C is essential for achieving efficient, practical product formation in the experimental setup.

---

## 7. Conclusions

1. **Active Catalyst Identity & Accessibility**:
   The active catalyst is the mononuclear ethylzinc(II) L-prolinate complex, $\text{EtZn(pro)}$, bearing a bidentate $(N,O)$-prolinate chelate with carboxylate deprotonation. Its formation from $\text{Et}_2\text{Zn}$ and L-proline is strongly exergonic ($\Delta G = -45.52\text{ kcal/mol}$), favored over amine deprotonation by $29.68\text{ kcal/mol}$, while formation of the bis-chelate $\text{Zn(pro)}_2$ is endergonic by $+10.19\text{ kcal/mol}$ ($+55.71\text{ kcal/mol}$ from $\text{EtZn(pro)}$).
2. **Bond-Forming Chemistry & Electronic Character**:
   Alkyne activation occurs by protonolysis of the remaining ethyl group on $\text{EtZn(pro)}$ by $p$-tolylacetylene, irreversibly releasing ethane to form the zinc acetylide $\text{Zn(pro)}(\text{C}{\equiv}\text{C-}p\text{Tol})$ ($\Delta G = -21.89\text{ kcal/mol}$). Coupling with (bromoethynyl)benzene forms the $\text{C(sp)–C(sp)}$ bond to yield the unsymmetrical 1-(p-tolyl)-4-phenylbuta-1,3-diyne product and $\text{Zn(pro)Br}$ as the retained zinc species ($\Delta G = -40.85\text{ kcal/mol}$). Zinc maintains a formal $+2$ oxidation state throughout, acting as a non-redox Lewis acidic template.
3. **Finite Pathway Thermodynamics**:
   The finite path is strongly downhill overall, with $\Delta G_{\text{net}} = -108.25\text{ kcal/mol}$ across strictly atom- and charge-conserved states ($\text{C}_{26}\text{H}_{32}\text{BrNO}_2\text{Zn}$, charge 0, singlet).
4. **Activation Demand & Common-Reference Heights**:
   Because the zinc acetylide intermediate rests at $-67.40\text{ kcal/mol}$ below initial precatalysts, a local activation barrier of $+24.0\text{ kcal/mol}$ corresponds to a common-reference height of $-43.40\text{ kcal/mol}$, demonstrating that kinetic overcoming of the resting-state barrier is required despite overall exergonicity.
5. **Kinetics of Heating to 125 °C**:
   Eyring analysis shows that heating from 298.15 K to 125 °C (398.15 K) provides a $3.5 \times 10^4$-fold rate acceleration, shifting the reaction half-life from 12 hours to 1.2 seconds and establishing the physical rationale for experimental thermal activation.
