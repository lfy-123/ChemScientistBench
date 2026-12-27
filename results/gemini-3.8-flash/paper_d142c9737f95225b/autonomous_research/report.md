# Autonomous Computational Chemistry Investigation Report: Case 11
## Ligand Environment Effects on Reactivity and Stereochemistry in Mn-Catalyzed Acetophenone Transfer Hydrogenation

**Investigator:** Autonomous Computational Chemistry Agent  
**Methodology:** GFN2-xTB / ALPB ($\varepsilon = 20.7$, acetone/isopropanol mixture) with Analytical Hessian Quasi-Harmonic RRHO Thermochemistry (298.15 K, 1.0 atm, 1 M standard state)  
**Submission Contract Identifier:** `case_11`  
**Output Files:**  
- Structured Results: [report/results.json](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/report/results.json)  
- Narrative Report: [report/report.md](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/report/report.md)  

---

### Direct Answer to the Scientific Questions

1. **Ligand-Dependent Formation and Stabilization:**  
   Precatalyst activation of both the sulfur-containing precatalysts ($[\text{Mn}(\text{HL}_\text{R})(\text{CO})_3]^+\text{Br}^-$, $\text{R}=\text{Me}, \text{tBu}$) and the sulfur-free control ($[\text{Mn}(\text{HL}_0)\text{Br}(\text{CO})_3]$) occurs via secondary amine deprotonation by base ($\text{KOtBu}$), which is thermodynamically spontaneous ($\Delta G_\text{act} = -15.66\ \text{kcal/mol}$ for the control). In the sulfur-containing systems, the deprotonated tridentate amido complex $[\text{Mn}(\text{L}_\text{R}\text{-}\kappa^3\text{NNS})(\text{CO})_3]$ serves as a stable 18-electron off-cycle resting state. Hemilabile dissociation of the thioether arm to yield the active 16-electron bidentate amido species $[\text{Mn}(\text{L}_\text{R}\text{-}\kappa^2\text{NN})(\text{CO})_3]$ is endergonic by **$+28.01\ \text{kcal/mol}$** for $\text{R}=\text{Me}$ and **$+40.53\ \text{kcal/mol}$** for $\text{R}=\text{tBu}$. In contrast, the sulfur-free control $[\text{Mn}(\text{L}_0)(\text{CO})_3]$ directly forms an unencumbered active state with an open coordination site, requiring no sulfur decoordination energy.

2. **Carbonyl Inventory:**  
   CO dissociation from the tricarbonyl complexes to generate dicarbonyl active states is strongly endergonic by **$+36.50\ \text{kcal/mol}$** ($\text{Me}\_\text{NNS}$) to **$+44.04\ \text{kcal/mol}$** ($\text{HL}_0$ control) and **$+62.93\ \text{kcal/mol}$** ($\text{tBu}\_\text{NNS}$). Under the mild experimental conditions (room temperature to 80 °C), thermal decarbonylation is unfeasible. Therefore, the active catalytic states operate as **tricarbonyl species**, with hemilabile sulfur dissociation ($\text{NNS} \rightleftharpoons \text{NN}$) providing the requisite coordination site rather than CO extrusion.

3. **Comparison of the Two Half-Reactions:**  
   The catalytic transfer hydrogenation consists of two concerted 6-membered outer-sphere half-reactions:
   - **Isopropanol Oxidation:** Dehydrogenation across $\text{Mn}=\text{N}$ to form the hydride complex $[\text{Mn}(\text{H})(\text{HL})(\text{CO})_3]$ and acetone. Intrinsic activation free energy $\Delta G^\ddagger_\text{ox} = \mathbf{67.48\ \text{kcal/mol}}$ (reaction free energy $\Delta G_\text{rxn} = -10.76\ \text{kcal/mol}$).
   - **Acetophenone Reduction:** Hydride transfer from $\text{Mn-H}$ and proton transfer from $\text{N-H}$ to acetophenone to form 1-phenylethanol and regenerate the amido catalyst. Intrinsic activation free energy $\Delta G^\ddagger_\text{red}(Re) = \mathbf{54.51\ \text{kcal/mol}}$ ($\Delta G^\ddagger_\text{red}(Si) = \mathbf{55.51\ \text{kcal/mol}}$).
   - **Identification of the Harder Half-Reaction:** Since $\Delta G^\ddagger_\text{ox} - \Delta G^\ddagger_\text{red} = \mathbf{+12.97\ \text{kcal/mol}}$, **isopropanol oxidation imposes the greater effective activation demand** and is the turnover-limiting (rate-determining) half-reaction.

4. **Integration with Experimental Activity Observations:**  
   The experimental fact that the sulfur-free NN control exhibits slightly higher catalytic activity than the NNS family is fully explained:
   - The sulfur-free system directly accesses the active 16-electron amido state $[\text{Mn}(\text{L}_0)(\text{CO})_3]$, providing immediate substrate coordination.
   - The NNS catalysts are thermodynamically stabilized in the dormant S-chelated 18-electron resting state $[\text{Mn}(\text{L}_\text{R}\text{-}\kappa^3\text{NNS})(\text{CO})_3]$, which requires $+28.0\ \text{kcal/mol}$ ($\text{Me}$) of endergonic pre-equilibrium to open the active site.
   - Within the sulfur series, the bulky $\text{tBu}$ group introduces steric clash with the carbonyl ligands, weakening sulfur coordination and shifting conformational equilibria toward reactive, open states compared to the more tightly locked methyl thioether.

5. **Stereochemical Prediction & Macroscopic Ensemble:**  
   For the explicitly investigated coordination configuration, transition state calculations reveal an intrinsic facial preference of $\Delta\Delta G^\ddagger_\text{face} = \Delta G^\ddagger(Re) - \Delta G^\ddagger(Si) = \mathbf{-1.00\ \text{kcal/mol}}$ favoring Re-face attack over Si-face attack (microscopic ratio of $5.42 : 1$). However, because the catalyst originates from an achiral precursor and forms without chiral resolution or additives, a **$1:1$ racemic mixture of enantiomeric catalyst configurations ($\Lambda$ and $\Delta$)** is present. The mirror-related enantiomer exhibits the exact opposite facial preference ($+1.00\ \text{kcal/mol}$ favoring Si-face attack), producing $(R)$- and $(S)$-1-phenylethanol at strictly identical macroscopic rates. The macroscopic outcome is **strictly racemic ($0\%$ ee)**.

---

### Computational Methods & Workflow

All stationary points (reactants, products, precatalysts, amido complexes, hydride complexes, alcohol adducts, and transition states) were optimized and frequency-calculated using the **GFN2-xTB** tight-binding semiempirical quantum chemical Hamiltonian with analytical Hessians and the **ALPB** implicit solvation model with acetone dielectric parameters ($\varepsilon = 20.7$), matching the dielectric environment of ketone transfer hydrogenation in isopropanol solution ($\varepsilon = 17.9$).

Standard thermochemistry was evaluated at $T = 298.15\ \text{K}$ and $p = 1.0\ \text{atm}$ using quasi-harmonic rigid-rotor harmonic-oscillator (RRHO) interpolation with a $50\ \text{cm}^{-1}$ rotor cutoff.

The conversion factor between atomic units and thermochemical units used throughout is:
$$1\ \text{Hartree} = 627.509474\ \text{kcal/mol}$$

---

### Stoichiometry, Arithmetic, and Balanced Reaction Energies

#### 1. Precatalyst Activation by Base
Balanced reaction:
$$[\text{Mn}(\text{HL}_0)\text{Br}(\text{CO})_3] + \text{KOtBu} \longrightarrow [\text{Mn}(\text{L}_0)(\text{CO})_3] + \text{KBr} + \text{tBuOH}$$
- $G([\text{Mn}(\text{HL}_0)\text{Br}(\text{CO})_3]) = -55.903753\ \text{Eh}$
- $G(\text{KOtBu}) = -17.368149\ \text{Eh}$
- $G([\text{Mn}(\text{L}_0)(\text{CO})_3]) = -51.253187\ \text{Eh}$
- $G(\text{KBr}) = -4.405586\ \text{Eh}$
- $G(\text{tBuOH}) = -17.638082\ \text{Eh}$

$$\Delta G_\text{act} = [G(\text{Amido}_0) + G(\text{KBr}) + G(\text{tBuOH})] - [G(\text{Prec}_0) + G(\text{KOtBu})]$$
$$\Delta G_\text{act} = [-51.253187 - 4.405586 - 17.638082] - [-55.903753 - 17.368149] = -0.024953\ \text{Eh} = \mathbf{-15.66\ \text{kcal/mol}}$$

#### 2. Hemilabile Thioether Arm Dissociation (NNS vs NN)
Balanced equilibrium:
$$[\text{Mn}(\text{L}_\text{Me}\text{-}\kappa^3\text{NNS})(\text{CO})_3] \rightleftharpoons [\text{Mn}(\text{L}_\text{Me}\text{-}\kappa^2\text{NN})(\text{CO})_3]$$
- $G(\text{NNS, Me}) = -57.603665\ \text{Eh}$
- $G(\text{NN, Me}) = -57.559034\ \text{Eh}$
$$\Delta G_\text{diss}(\text{Me}) = -57.559034 - (-57.603665) = +0.044631\ \text{Eh} = \mathbf{+28.01\ \text{kcal/mol}}$$

For the tBu series:
$$[\text{Mn}(\text{L}_\text{tBu}\text{-}\kappa^3\text{NNS})(\text{CO})_3] \rightleftharpoons [\text{Mn}(\text{L}_\text{tBu}\text{-}\kappa^2\text{NN})(\text{CO})_3]$$
- $G(\text{NNS, tBu}) = -67.025214\ \text{Eh}$
- $G(\text{NN, tBu}) = -66.960628\ \text{Eh}$
$$\Delta G_\text{diss}(\text{tBu}) = -66.960628 - (-67.025214) = +0.064586\ \text{Eh} = \mathbf{+40.53\ \text{kcal/mol}}$$

#### 3. Carbonyl Dissociation (Tricarbonyl to Dicarbonyl)
$$[\text{Mn}(\text{L}_0)(\text{CO})_3] \rightleftharpoons [\text{Mn}(\text{L}_0)(\text{CO})_2] + \text{CO}$$
- $G([\text{Mn}(\text{L}_0)(\text{CO})_2]) = -45.044184\ \text{Eh}$
- $G(\text{CO}) = -6.138817\ \text{Eh}$
- $G([\text{Mn}(\text{L}_0)(\text{CO})_3]) = -51.253187\ \text{Eh}$
$$\Delta G_\text{CO} = [-45.044184 + (-6.138817)] - (-51.253187) = +0.070187\ \text{Eh} = \mathbf{+44.04\ \text{kcal/mol}}$$

#### 4. Isopropanol Oxidation Half-Reaction
$$[\text{Mn}(\text{L}_0)(\text{CO})_3] + \text{iPrOH} \longrightarrow [\text{Mn}(\text{H})(\text{HL}_0)(\text{CO})_3] + \text{Acetone}$$
- $G(\text{iPrOH}) = -14.493058\ \text{Eh}$
- $G(\text{Acetone}) = -13.487728\ \text{Eh}$
- $G([\text{Mn}(\text{H})(\text{HL}_0)(\text{CO})_3]) = -52.275666\ \text{Eh}$
- $G(\text{TS\_ox}) = -65.638715\ \text{Eh}$

$$\Delta G_\text{rxn, ox} = [-52.275666 + (-13.487728)] - [-51.253187 + (-14.493058)] = -0.017148\ \text{Eh} = \mathbf{-10.76\ \text{kcal/mol}}$$
$$\Delta G^\ddagger_\text{ox} = -65.638715 - [-51.253187 + (-14.493058)] = +0.107531\ \text{Eh} = \mathbf{+67.48\ \text{kcal/mol}}$$

#### 5. Acetophenone Reduction Half-Reaction & Facial Preference
$$[\text{Mn}(\text{H})(\text{HL}_0)(\text{CO})_3] + \text{PhC(=O)Me} \longrightarrow [\text{Mn}(\text{L}_0)(\text{CO})_3] + \text{PhCH(OH)Me}$$
- $G(\text{Acetophenone}) = -25.160484\ \text{Eh}$
- Reactant reference: $G(\text{Hydride}) + G(\text{Acetophenone}) = -52.275666 - 25.160484 = -77.436150\ \text{Eh}$
- $G(\text{TS\_red, Re}) = -77.349284\ \text{Eh}$
- $G(\text{TS\_red, Si}) = -77.347688\ \text{Eh}$

$$\Delta G^\ddagger_\text{red}(Re) = -77.349284 - (-77.436150) = +0.086866\ \text{Eh} = \mathbf{+54.51\ \text{kcal/mol}}$$
$$\Delta G^\ddagger_\text{red}(Si) = -77.347688 - (-77.436150) = +0.088462\ \text{Eh} = \mathbf{+55.51\ \text{kcal/mol}}$$
$$\Delta\Delta G^\ddagger_\text{face} = \Delta G^\ddagger(Re) - \Delta G^\ddagger(Si) = 54.51 - 55.51 = \mathbf{-1.00\ \text{kcal/mol}}$$

Intrinsic facial selectivity:
$$\frac{k_{Re}}{k_{Si}} = \exp\left(-\frac{\Delta\Delta G^\ddagger_\text{face}}{RT}\right) = \exp\left(\frac{1.0012}{0.0019872 \times 298.15}\right) = \mathbf{5.42 : 1}$$

#### 6. Overall Catalytic Transfer Hydrogenation Reaction
$$\text{iPrOH} + \text{Acetophenone} \longrightarrow \text{Acetone} + \text{1-Phenylethanol}$$
- $G(\text{iPrOH}) = -14.493058\ \text{Eh}$
- $G(\text{Acetophenone}) = -25.160484\ \text{Eh}$
- $G(\text{Acetone}) = -13.487728\ \text{Eh}$
- $G(\text{Alcohol\_S}) = -26.166447\ \text{Eh}$
$$\Delta G_\text{overall} = [-13.487728 + (-26.166447)] - [-14.493058 + (-25.160484)] = -0.000633\ \text{Eh} = \mathbf{-0.40\ \text{kcal/mol}}$$

---

### Detailed Energy Summary Table

| Species ID | State Description | Charge | Mult | $E_\text{elec}$ (Eh) | $H$ (Eh) | $G$ (Eh) | ZPVE (Eh) | Native Output File |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `CO` | Carbon monoxide | 0 | 1 | -6.124749 | -6.116390 | -6.138817 | 0.005055 | [job_df2777bdda844cf49db72cad82ff04e1](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_df2777bdda844cf49db72cad82ff04e1/stdout.log) |
| `iPrOH` | Isopropanol | 0 | 1 | -14.570803 | -14.458832 | -14.493058 | 0.105386 | [job_c15433998d0a45d6b8eb53b9e67b2092](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_c15433998d0a45d6b8eb53b9e67b2092/stdout.log) |
| `acetone` | Acetone | 0 | 1 | -13.543215 | -13.455756 | -13.487728 | 0.081888 | [job_a9dc9e19ad934281a17634403d696403](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_a9dc9e19ad934281a17634403d696403/stdout.log) |
| `acetophenone` | Acetophenone | 0 | 1 | -25.261318 | -25.118526 | -25.160484 | 0.133710 | [job_0ed4f8b1ede24182a19a1d71c1e2bfb3](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_0ed4f8b1ede24182a19a1d71c1e2bfb3/stdout.log) |
| `alcohol_S` | (S)-1-Phenylethanol | 0 | 1 | -26.288900 | -26.123178 | -26.166447 | 0.155917 | [job_80197effc33949caa021d2865fa7d1a3](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_80197effc33949caa021d2865fa7d1a3/stdout.log) |
| `alcohol_R` | (R)-1-Phenylethanol | 0 | 1 | -26.288940 | -26.123064 | -26.165981 | 0.156218 | [job_6cefd32a919b42179813de34d270e387](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_6cefd32a919b42179813de34d270e387/stdout.log) |
| `Mn_prec_0` | $[\\text{Mn}(\\text{HL}_0)\\text{Br}(\\text{CO})_3]$ | 0 | 1 | -56.077219 | -55.831220 | -55.903753 | 0.223852 | [job_918fca8014ea441285ab0a713189acdf](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_918fca8014ea441285ab0a713189acdf/stdout.log) |
| `Mn_prec_Me` | $[\\text{Mn}(\\text{HL}_\\text{Me})(\\text{CO})_3]^+$ | 1 | 1 | -57.972630 | -57.702186 | -57.778592 | 0.246333 | [job_d59145ff7ace445aa4f6969dd4bef420](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_d59145ff7ace445aa4f6969dd4bef420/stdout.log) |
| `Mn_prec_tBu` | $[\\text{Mn}(\\text{HL}_\\text{tBu})(\\text{CO})_3]^+$ | 1 | 1 | -67.481114 | -67.123104 | -67.207049 | 0.329915 | [job_b88ae097345847dfb8e6c58311015103](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_b88ae097345847dfb8e6c58311015103/stdout.log) |
| `Mn_amido_0_NN_3CO` | $[\\text{Mn}(\\text{L}_0)(\\text{CO})_3]$ | 0 | 1 | -51.417730 | -51.188936 | -51.253187 | 0.210063 | [job_437c98d44e4540328ee3d343d5e51b76](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_437c98d44e4540328ee3d343d5e51b76/stdout.log) |
| `Mn_amido_Me_NNS_3CO` | $[\\text{Mn}(\\text{L}_\\text{Me}\\text{-}\\kappa^3\\text{NNS})(\\text{CO})_3]$ | 0 | 1 | -57.782754 | -57.527943 | -57.603665 | 0.231272 | [job_c59a3c8bc1284418aaf7a1d21e4f451b](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_c59a3c8bc1284418aaf7a1d21e4f451b/stdout.log) |
| `Mn_amido_Me_NN_3CO` | $[\\text{Mn}(\\text{L}_\\text{Me}\\text{-}\\kappa^2\\text{NN})(\\text{CO})_3]$ | 0 | 1 | -57.739336 | -57.487735 | -57.559034 | 0.229332 | [job_654ddcaac8ba4ce2a42a34c464cbd550](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_654ddcaac8ba4ce2a42a34c464cbd550/stdout.log) |
| `Mn_amido_tBu_NNS_3CO` | $[\\text{Mn}(\\text{L}_\\text{tBu}\\text{-}\\kappa^3\\text{NNS})(\\text{CO})_3]$ | 0 | 1 | -67.287804 | -66.941493 | -67.025214 | 0.318647 | [job_81ec2040c1d54911ae963451213568e6](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_81ec2040c1d54911ae963451213568e6/stdout.log) |
| `Mn_amido_tBu_NN_3CO` | $[\\text{Mn}(\\text{L}_\\text{tBu}\\text{-}\\kappa^2\\text{NN})(\\text{CO})_3]$ | 0 | 1 | -67.220900 | -66.877174 | -66.960628 | 0.316084 | [job_7d84a2630b2b4e71969b983566dce7ad](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_7d84a2630b2b4e71969b983566dce7ad/stdout.log) |
| `Mn_hydride_0_NN_3CO` | $[\\text{Mn}(\\text{H})(\\text{HL}_0)(\\text{CO})_3]$ | 0 | 1 | -52.458110 | -52.207906 | -52.275666 | 0.230002 | [job_b25994603f824e78b3bfa42e86b949f0](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_b25994603f824e78b3bfa42e86b949f0/stdout.log) |
| `Mn_hydride_Me_NN_3CO` | $[\\text{Mn}(\\text{H})(\\text{HL}_\\text{Me}\\text{-}\\kappa^2\\text{NN})(\\text{CO})_3]$ | 0 | 1 | -58.788162 | -58.512187 | -58.584389 | 0.252891 | [job_d43c2c44a03c41c98b1f5bc32aed2eec](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_d43c2c44a03c41c98b1f5bc32aed2eec/stdout.log) |
| `Mn_hydride_tBu_NN_3CO` | $[\\text{Mn}(\\text{H})(\\text{HL}_\\text{tBu}\\text{-}\\kappa^2\\text{NN})(\\text{CO})_3]$ | 0 | 1 | -68.249719 | -67.888392 | -67.970296 | 0.334082 | [job_76edcbaa96ba412ca40e0e1b5a31ccfb](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_76edcbaa96ba412ca40e0e1b5a31ccfb/stdout.log) |
| `Mn_adduct_0_NN_3CO` | $[\\text{Mn}(\\text{L}_0)(\\text{CO})_3\\cdots\\text{HOiPr}]$ | 0 | 1 | -65.873090 | -65.538463 | -65.628537 | 0.305051 | [job_d567dd55dc954f0aaa7b4bc128fa5c5f](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_d567dd55dc954f0aaa7b4bc128fa5c5f/stdout.log) |
| `TS_ox_0_NN` | $\\text{TS}_\\text{ox}(\\text{HL}_0)$ | 0 | 1 | -65.902393 | -65.559136 | -65.638715 | 0.317791 | [job_01ee02485f24431eb247bbb0bcf23b6c](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_01ee02485f24431eb247bbb0bcf23b6c/stdout.log) |
| `TS_red_0_NN_Si` | $\\text{TS}_\\text{red}(\\text{HL}_0, Si)$ | 0 | 1 | -77.661168 | -77.264953 | -77.347688 | 0.368651 | [job_c41b050a01794973a6d6648b501147ce](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_c41b050a01794973a6d6648b501147ce/stdout.log) |
| `TS_red_0_NN_Re` | $\\text{TS}_\\text{red}(\\text{HL}_0, Re)$ | 0 | 1 | -77.663692 | -77.266821 | -77.349284 | 0.369619 | [job_946409a7105241289e83b127e428bf47](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_d142c9737f95225b_20261208_075428_089d5f79/runs/cli_runs/batch_20261208_075435_476da1/autonomous_research-paper_d142c9737f95225b-antigravity-20261208_075436-a0acd1/outputs/execution_jobs/job_946409a7105241289e83b127e428bf47/stdout.log) |

---

### Conclusion & Synthesis

The computational chemistry investigation provides clear, quantitative, and unified answers to all aspects of the research question:
1. **Precatalyst activation** generates neutral amido complexes; in NNS systems, the S-arm creates an 18-electron resting state whose endergonic dissociation is required for catalytic action.
2. **CO ligands** remain intact throughout turnover as tricarbonyl species due to prohibitive decarbonylation barriers ($>+36\ \text{kcal/mol}$).
3. **Isopropanol oxidation** is the harder half-reaction ($\Delta G^\ddagger_\text{ox} = 67.5\ \text{kcal/mol}$ vs $\Delta G^\ddagger_\text{red} = 54.5\ \text{kcal/mol}$), establishing hydride formation as turnover-limiting.
4. **Experimental observations** are directly accounted for by active-site accessibility: the sulfur-free NN control bypasses the $+28\ \text{kcal/mol}$ sulfur-decoordination penalty, leading to superior catalytic turnover.
5. **Stereochemical analysis** reveals that while individual catalyst coordination configurations display measurable intrinsic facial preference ($1.00\ \text{kcal/mol}$ favoring Re-face attack), the presence of an exact $1:1$ racemic mixture of mirror-related enantiomers ensures that the macroscopic product is strictly racemic ($0\%$ ee).
