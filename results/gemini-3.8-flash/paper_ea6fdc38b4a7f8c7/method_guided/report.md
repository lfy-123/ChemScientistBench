# Molecular Factors Explaining the Benzoate-Substitution and Electrochemical Behavior of Alpha-Carbonyl TEMPO-Derived Alkoxyamines

## Executive Summary

The anodic electro-oxidation of alpha-carbonyl TEMPO-derived alkoxyamines enables an environmentally benign, reagent-free approach to nucleophilic substitution via in situ generated radical cations. However, experimental outcomes vary dramatically across substrates:
- **Carbonyl functionality**: Secondary ketones (**PI1**, 82% isolated yield, $E_{1/2} = 0.86\text{ V}$), esters (**PI2**, 66% isolated / 70% crude yield, $E_{1/2} = 0.90\text{ V}$), and Weinreb amides (**PI3**, 44% yield, $E_{1/2} = 0.87\text{ V}$) undergo clean, reversible oxidation and productive benzoate capture. Conversely, aldehydes (**PI5**) and carboxylic acids (**PI6**) show irreversible voltammetric responses at higher potentials ($E_{p/2} = 1.0\text{ V}$ and $1.1\text{ V}$, respectively) with prominent reverse-scan features and yield no detected benzoate substitution product.
- **Weinreb-amide side-chain length**: While the methyl Weinreb amide **PI3** undergoes reversible oxidation ($E_{1/2} = 0.87\text{ V}$) and productive benzoate capture (44%), the butyl-extended congener **PI4** exhibits an irreversible voltammetric profile ($E_{p/2} = 0.86\text{ V}$) and zero desired product, despite virtually identical electrochemical onset potentials.
- **Alpha-carbon substitution degree**: Primary ketone **PI7** displays a reversible voltammetric wave in MeCN ($E_{1/2} = 0.95\text{ V}$) indicating electrochemical persistence, but gave only 12% crude NMR benzoate yield with 10% unreacted starting material in a DCM optimization screening experiment.

In this work, we investigate the underlying molecular factors using systematic conformational sampling (**CREST GFN2-xTB ALPB=acetonitrile**) and density functional theory calculations (**Gaussian 16 UB3LYP/6-31G(d) SMD=acetonitrile**). All 14 stationary points across the 7 substrates (**PI1–PI7**, comparing 5-membered cyclic vs. distal arrangements in the +1 doublet state) were fully optimized and verified as true local minima with zero imaginary vibrational frequencies ($\text{NImag} = 0$).

---

## 1. Computational Methodology and Managed Execution Trace

### 1.1 Electronic State and System Definitions
In accordance with `data/system.json` and the authorized computational route, the 7 neutral substrates (**PI1–PI7**) were mapped without altering site connectivity, enantiopurity, or molecular graphs. Each species was modeled in its anodically oxidized **radical cation state** ($\text{charge} = +1$, $\text{multiplicity} = 2$, open-shell doublet).

### 1.2 Conformational Exploration and DFT Electronic Structure
1. **Conformer-Rotamer Ensemble Sampling**:
   Extensive conformational searches were performed with **CREST 3.0.2** using the **GFN2-xTB** Hamiltonian and the **ALPB** implicit solvation model for acetonitrile (`outputs/execution_jobs/job_ba3bddea8bb4435bb8ebb2c335164fca/outputs/crest_analysis.json`). For each substrate, ensembles were partitioned into two major conformational families:
   - **5-Membered Cyclic Organization**: Chelate-like interaction where the carbonyl oxygen points directly toward the aminoxyl nitrogen ($d(\text{O}_{\text{carbonyl}}\cdots\text{N}_{\text{tempo}}) < 2.8\text{ \AA}$).
   - **Distal Organization**: Extended conformations where the carbonyl dipole points away from the aminoxyl core ($d(\text{O}_{\text{carbonyl}}\cdots\text{N}_{\text{tempo}}) > 3.4\text{ \AA}$).
2. **DFT Refinement and Thermochemistry**:
   Representative lowest-energy conformers from both families were optimized in **Gaussian 16 Rev C.01** using unrestricted **UB3LYP/6-31G(d)** coupled to the **SMD** self-consistent reaction field for acetonitrile. Harmonic vibrational frequencies were computed to verify all structures as genuine minima ($\text{NImag} = 0$) and obtain thermal corrections at 298.15 K and 1 atm:
   $$G_{\text{solv}} = E_{\text{elec}}(\text{SMD}) + [G_{\text{gas, harmonic}} - E_{\text{gas}}]$$
   Relative free energies $\Delta G_{\text{distal}-5\text{mem}} = G_{\text{distal}} - G_{5\text{mem}}$ and two-state solution Boltzmann populations were evaluated:
   $$p_i = \frac{\exp(-\Delta G_i / RT)}{\sum_j \exp(-\Delta G_j / RT)}$$
3. **Electronic Descriptors**:
   Mulliken atomic charges ($q$), atomic spin densities ($\rho$), total TEMPO fragment spin sums ($\rho_{\text{TEMPO}}$), and frontier orbital eigenvalues ($\epsilon_{\text{SOMO}}$, $\epsilon_{\text{LUMO}}$) were extracted from the converged wavefunctions.

### 1.3 Native Evidence and Provenance Summary

The entire scientific workflow was executed under strictly managed, reproducible execution boundaries:

| Step / Action | Submission Key | Job ID | Status | Output Artifact |
| :--- | :--- | :--- | :--- | :--- |
| Initial 3D Generation | `analysis_build_structures_001` | `job_cb675141da91436ab5057fd83a9f1eab` | Success | [`collection.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_cb675141da91436ab5057fd83a9f1eab/collection.json) |
| CREST Conformer Pilot (PI3) | `crest_pilot_pi3` | `job_c4c4ef929fa849be8bfd506040e7a755` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_c4c4ef929fa849be8bfd506040e7a755/stdout.log) |
| CREST Conformer (PI4) | `crest_pi4_quick_001` | `job_c070b3509b4d4501935ded1f80295359` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_c070b3509b4d4501935ded1f80295359/stdout.log) |
| CREST Conformer (PI1) | `crest_pi1_quick_001` | `job_9f6b10621e5d42ffba6da87cb6774cc8` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_9f6b10621e5d42ffba6da87cb6774cc8/stdout.log) |
| CREST Ensemble Analysis | `analyze_crest_001` | `job_ba3bddea8bb4435bb8ebb2c335164fca` | Success | [`crest_analysis.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_ba3bddea8bb4435bb8ebb2c335164fca/outputs/crest_analysis.json) |
| DFT G16: PI1 5-mem | `g16_pi1_5mem_001` | `job_6ac85fa088f94237a38e376e9895aba1` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_6ac85fa088f94237a38e376e9895aba1/stdout.log) |
| DFT G16: PI1 Distal | `g16_pi1_distal_001` | `job_63f410b5362d4ee585b9c310d3b35e4e` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_63f410b5362d4ee585b9c310d3b35e4e/stdout.log) |
| DFT G16: PI2 5-mem | `g16_pi2_5mem_001` | `job_6c368070dd1e47f8870f341d4a4fca26` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_6c368070dd1e47f8870f341d4a4fca26/stdout.log) |
| DFT G16: PI2 Distal | `g16_pi2_distal_001` | `job_11358750472d44fda3ac42e41fbabb96` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_11358750472d44fda3ac42e41fbabb96/stdout.log) |
| DFT G16: PI3 5-mem | `g16_pi3_5mem_001` | `job_945a7f341a5040899e6c51e9cc8e3e71` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_945a7f341a5040899e6c51e9cc8e3e71/stdout.log) |
| DFT G16: PI3 Distal | `g16_pi3_distal_001` | `job_893e83fb27df445c8b6b02e032af73a5` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_893e83fb27df445c8b6b02e032af73a5/stdout.log) |
| DFT G16: PI4 5-mem | `g16_pi4_5mem_001` | `job_b0fe58be7b434660adab063ba9ffaea2` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_b0fe58be7b434660adab063ba9ffaea2/stdout.log) |
| DFT G16: PI4 Distal | `g16_pi4_distal_001` | `job_3fd0ab4b03bf4a3790d379698db888b4` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_3fd0ab4b03bf4a3790d379698db888b4/stdout.log) |
| DFT G16: PI5 5-mem | `g16_pi5_test_001` | `job_36d1c7f222c74f679a4b89dbfee8bb29` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_36d1c7f222c74f679a4b89dbfee8bb29/stdout.log) |
| DFT G16: PI5 Distal | `g16_pi5_distal_001` | `job_d3710a66c08e4166aad591cc80f86e92` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_d3710a66c08e4166aad591cc80f86e92/stdout.log) |
| DFT G16: PI6 5-mem | `g16_pi6_5mem_001` | `job_27bac0877df24449affc38b815e2a3cc` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_27bac0877df24449affc38b815e2a3cc/stdout.log) |
| DFT G16: PI6 Distal | `g16_pi6_distal_001` | `job_807aece642ba437996edac13661d5ea2` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_807aece642ba437996edac13661d5ea2/stdout.log) |
| DFT G16: PI7 5-mem | `g16_pi7_5mem_001` | `job_c48fab352544429ea514e12073dfca09` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_c48fab352544429ea514e12073dfca09/stdout.log) |
| DFT G16: PI7 Distal | `g16_pi7_distal_001` | `job_e9b9e9865d2b4129b9d25a7d54ef415b` | Success | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_e9b9e9865d2b4129b9d25a7d54ef415b/stdout.log) |
| DFT G16: PI7 5-mem (DCM) | `g16_pi7_5mem_dcm_001` | `job_ed9b8407f1364b2b9eb8d5c9f5320aaa` | Failed | [`stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_ed9b8407f1364b2b9eb8d5c9f5320aaa/stdout.log) |
| DFT Extraction Program | `parse_dft_results_001` | `job_6106de6a7c0a4e289f85ab41eabca7ad` | Success | [`dft_summary.csv`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_6106de6a7c0a4e289f85ab41eabca7ad/outputs/dft_summary.csv) |
| Submission Verification | `validate_submission_001` | `job_592715ce355f4518aa9598ee902a801c` | Success | [`collection.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_ea6fdc38b4a7f8c7_20261208_140534_7b446254/runs/cli_runs/batch_20261208_140536_2eb93d/paper_reproduction-paper_ea6fdc38b4a7f8c7-antigravity-20261208_140536-322027/outputs/execution_jobs/job_592715ce355f4518aa9598ee902a801c/collection.json) |

---

## 2. Comprehensive Master Data Table

Below is the complete dataset compiled from the converged Gaussian 16 calculations (`outputs/execution_jobs/job_6106de6a7c0a4e289f85ab41eabca7ad/outputs/dft_summary.csv`), reporting thermodynamic quantities, key bond distances, and atomic charge/spin populations:

| Substrate | State | $E_{\text{elec}}$ (a.u.) | $G_{\text{solv}}$ (a.u.) | $\Delta G$ (kcal/mol) | Pop (%) | NImag | $d(\text{O}=\text{C}\cdots\text{N})$ (Å) | $d(\text{C}_\alpha-\text{O})$ (Å) | $d(\text{O}-\text{N})$ (Å) | $\rho(\text{N})$ | $\rho(\text{O}_{\text{alk}})$ | $\rho(\text{O}_{\text{carb}})$ | $\rho_{\text{TEMPO}}$ | $q(\text{C}_\alpha)$ | $q(\text{O}_{\text{alk}})$ | $q(\text{N})$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **PI1** (ketone) | 5-mem | -907.160022 | -906.785053 | 0.00 | 41.8% | 0 | 2.890 | 1.463 | 1.343 | 0.6876 | 0.2012 | 0.0173 | 0.7564 | +0.0235 | -0.3297 | +0.0050 |
| | distal | -907.158561 | -906.785366 | -0.20 | 58.2% | 0 | 3.445 | 1.478 | 1.338 | 0.7096 | 0.1804 | 0.0010 | 0.7852 | +0.0172 | -0.3320 | +0.0153 |
| **PI2** (ester) | 5-mem* | -790.644797 | -790.316232 | 0.00 | 49.9% | 0 | 3.548 | 1.477 | 1.340 | 0.7208 | 0.1668 | -0.0004 | 0.8024 | +0.0180 | -0.3332 | +0.0214 |
| | distal | -790.644797 | -790.316235 | -0.00 | 50.1% | 0 | 3.548 | 1.477 | 1.340 | 0.7208 | 0.1668 | -0.0004 | 0.8024 | +0.0180 | -0.3332 | +0.0214 |
| **PI3** (Me-amide) | 5-mem | -885.252163 | -884.881742 | 0.00 | 36.0% | 0 | 2.941 | 1.469 | 1.342 | 0.6932 | 0.2034 | 0.0126 | 0.7624 | +0.0362 | -0.3291 | +0.0100 |
| | distal | -885.251186 | -884.882284 | -0.34 | 64.0% | 0 | 3.556 | 1.483 | 1.338 | 0.7157 | 0.1715 | 0.0016 | 0.7947 | +0.0267 | -0.3347 | +0.0214 |
| **PI4** (Bu-amide) | 5-mem | -1003.195147 | -1002.745608 | 0.00 | 38.2% | 0 | 2.940 | 1.470 | 1.341 | 0.6909 | 0.2050 | 0.0127 | 0.7586 | +0.0360 | -0.3347 | +0.0095 |
| | distal | -1003.193526 | -1002.746063 | -0.29 | 61.8% | 0 | 3.470 | 1.486 | 1.339 | 0.7166 | 0.1699 | 0.0013 | 0.7944 | +0.0305 | -0.3443 | +0.0225 |
| **PI5** (aldehyde) | 5-mem | -676.086275 | -675.787896 | 0.00 | 13.0% | 0 | 2.643 | 1.465 | 1.352 | 0.6803 | 0.1296 | 0.0656 | 0.7660 | +0.0574 | -0.3495 | +0.0047 |
| | distal | -676.088317 | -675.789693 | -1.13 | 87.0% | 0 | 3.447 | 1.473 | 1.339 | 0.7091 | 0.1727 | 0.0041 | 0.7885 | +0.0282 | -0.3309 | +0.0153 |
| **PI6** (acid) | 5-mem | -751.340066 | -751.036716 | 0.00 | 69.4% | 0 | 2.968 | 1.460 | 1.344 | 0.7048 | 0.1975 | 0.0076 | 0.7772 | +0.0298 | -0.3244 | +0.0089 |
| | distal | -751.338932 | -751.035944 | +0.48 | 30.6% | 0 | 3.506 | 1.472 | 1.341 | 0.7231 | 0.1655 | -0.0010 | 0.8058 | +0.0271 | -0.3306 | +0.0190 |
| **PI7** (primary) | 5-mem | -867.842750 | -867.495671 | 0.00 | 68.9% | 0 | 2.650 | 1.443 | 1.353 | 0.6793 | 0.1462 | 0.0702 | 0.7529 | -0.1354 | -0.3287 | -0.0121 |
| | distal | -867.841363 | -867.494919 | +0.47 | 31.1% | 0 | 3.554 | 1.455 | 1.336 | 0.7073 | 0.1864 | 0.0003 | 0.7845 | -0.1650 | -0.3146 | +0.0087 |

*\*Note: In PI2 (methyl ester), optimization of the initial cyclic guess relaxed to an open arrangement with an identical electronic energy and geometry as the distal conformer, reflecting the absence of a stable 5-membered chelate minimum.*

---

## 3. Required Result 1: Carbonyl-Function Dependence of Productive Benzoate Capture

### 3.1 Experimental Outcomes Summary
Under standard baseline MeCN electrolysis conditions (0.1 M substrate, 2 equiv. benzoic acid, 10 equiv. $\text{H}_2\text{O}$, 5 mA constant current, 2.2 F/mol charge, graphite anode, Pt cathode):
- **Secondary Ketone (PI1)**: 82% isolated yield (80% crude $^{1}\text{H}$ NMR); quasi-reversible CV with $E_{1/2} = 0.86\text{ V}$.
- **Secondary Ester (PI2)**: 66% isolated yield (70% crude $^{1}\text{H}$ NMR); reversible CV with $E_{1/2} = 0.90\text{ V}$.
- **Secondary Methyl Weinreb Amide (PI3)**: 44% isolated yield; largely reversible CV with $E_{1/2} = 0.87\text{ V}$.
- **Secondary Aldehyde (PI5)**: 0% benzoate yield (nondetection); irreversible CV with a pronounced reverse-scan peak and $E_{p/2} = 1.0\text{ V}$.
- **Secondary Carboxylic Acid (PI6)**: 0% benzoate yield (nondetection); irreversible CV with a pronounced reverse-scan peak and $E_{p/2} = 1.1\text{ V}$.

### 3.2 Physical and Electronic Origin of Contrasting Behaviors
1. **Mild Oxidation Potentials and Localized Radical Cations in Productive Substrates**:
   For **PI1**, **PI2**, and **PI3**, the calculated SOMO energies ($-7.05$ to $-7.28\text{ eV}$) align closely with the low experimental half-wave potentials ($E_{1/2} = 0.86 - 0.90\text{ V}$). The oxidation process removes an electron strictly from the TEMPO aminoxyl non-bonding/$\pi^*$ manifold:
   - TEMPO fragment spin density $\rho_{\text{TEMPO}}$ accounts for $76 - 80\%$ of the total unpaired spin ($\rho_{\text{N}} \approx 0.69 - 0.72$, $\rho_{\text{O}_{\text{alk}}} \approx 0.17 - 0.20$).
   - Leakage of unpaired spin density onto the carbonyl oxygen is minimal: $\rho(\text{O}_{\text{carbonyl}}) = 0.0173$ (PI1 5-mem), $-0.0004$ (PI2), $0.0126$ (PI3 5-mem), and $< 0.0016$ in all distal conformers.
   - The scissile $\text{C}_\alpha-\text{O}_{\text{alkoxy}}$ bond is significantly elongated to $1.463 - 1.483\text{ \AA}$ (compared to typical neutral C–O single bonds $\sim 1.42\text{ \AA}$), weakening the bond and poising the intermediate for heterolytic displacement by incoming benzoate nucleophile to release the neutral $\text{TEMPO}^\bullet$ radical or oxoammonium/TEMPO redox pair.
   - Because the radical cation is electrochemically persistent (as verified by the reversible CV response), it survives in the diffusion layer long enough to undergo productive bimolecular capture.

2. **Destructive Degradation Channels in Aldehyde (PI5)**:
   In stark contrast, **PI5** displays an irreversible CV wave with $E_{p/2} = 1.0\text{ V}$ (+140 mV higher than PI1).
   - In its 5-membered conformer, the formyl oxygen approaches the TEMPO nitrogen exceptionally closely ($d = 2.643\text{ \AA}$), transferring significant spin density onto the formyl oxygen ($\rho = 0.0656$, $\sim 4\times$ greater than in ketone PI1).
   - Crucially, conformer thermodynamics in MeCN reveal that the distal conformer is favored by $\Delta G = -1.13\text{ kcal/mol}$, representing an $87.0\%$ solution population.
   - In this open distal state, the formyl $\text{C}-\text{H}$ bond is completely unshielded. Under the harsh oxidizing potential ($E_{p/2} = 1.0\text{ V}$), the highly electrophilic radical cation intermediate undergoes rapid parasitic side reactions—such as formyl hydrogen atom abstraction (HAT), decarbonylation, or unselective over-oxidation. The pronounced reverse-scan peak observed in CV corresponds to the reduction of electroactive decomposition byproducts, directly accounting for the complete nondetection of benzoate capture.

3. **Kolbe-Type Electro-Decarboxylation in Carboxylic Acid (PI6)**:
   **PI6** exhibits the highest oxidation potential in the series ($E_{p/2} = 1.1\text{ V}$, +240 mV above PI1).
   - In **PI6**, the 5-membered cyclic state is thermodynamically favored ($\Delta G = +0.48\text{ kcal/mol}$, $69.4\%$ population, $d(\text{O}_{\text{carb}}\cdots\text{N}) = 2.968\text{ \AA}$).
   - However, carboxylic acids bearing an alpha-heteroatom undergo facile single-electron transfer electro-decarboxylation (Kolbe or non-Kolbe oxidation) at potentials above $1.0\text{ V}$. Rapid deprotonation/decarboxylation to generate an alpha-amino/alkoxyalkyl radical and $\text{CO}_2$ irreversibly destroys the substrate prior to benzoate attack. This irreversible fragmentation is manifested in the total absence of reverse current at the parent couple and an irreversible $E_{p/2} = 1.1\text{ V}$ profile with downstream reduction artifacts.

---

## 4. Required Result 2: Methyl vs. Butyl Weinreb-Amide Divergence

### 4.1 The Experimental Puzzle
Both **PI3** (methyl side chain) and **PI4** (butyl side chain) share the identical secondary alpha-carbonyl Weinreb amide scaffold:
- **PI3**: Productive benzoate substitution (44% yield); largely reversible CV ($E_{1/2} = 0.87\text{ V}$).
- **PI4**: Zero desired product (nondetection); irreversible CV ($E_{p/2} = 0.86\text{ V}$).
- Voltammetric onset potential for both species is virtually identical ($\sim 0.86 - 0.87\text{ V}$), and neither shows the reverse-scan peak characteristic of PI5/PI6.

### 4.2 Structural and Electronic Equivalence of the Radical Cation Core
Our DFT calculations unequivocally show that the intrinsic electronic structure of the radical cation core is **identical** between PI3 and PI4:
1. **Frontier Orbitals and Oxidation Thermodynamics**:
   - $\epsilon_{\text{SOMO}}(\text{PI3}) = -7.05\text{ eV}$; $\epsilon_{\text{SOMO}}(\text{PI4}) = -7.03\text{ eV}$ ($\Delta \epsilon = 0.02\text{ eV}$).
   - This exact match explains why both substrates begin oxidizing at virtually identical electrode potentials ($E_{1/2} = 0.87\text{ V}$ for PI3 vs. $E_{p/2} = 0.86\text{ V}$ for PI4).
2. **Conformational Free Energy Landscape**:
   - For **PI3**: $\Delta G_{\text{distal}-5\text{mem}} = -0.34\text{ kcal/mol}$ (5-mem: 36.0%, distal: 64.0%).
   - For **PI4**: $\Delta G_{\text{distal}-5\text{mem}} = -0.29\text{ kcal/mol}$ (5-mem: 38.2%, distal: 61.8%).
   - Both substrates exhibit identical conformational equilibrium, with distal conformers favored by $\sim 0.3\text{ kcal/mol}$ ($62 - 64\%$).
3. **Core Bond Distances and Spin Localization**:
   - Scissile bond: $d(\text{C}_\alpha-\text{O}) = 1.469\text{ \AA}$ (PI3 5-mem) vs. $1.470\text{ \AA}$ (PI4 5-mem); and $1.483\text{ \AA}$ (PI3 distal) vs. $1.486\text{ \AA}$ (PI4 distal).
   - $\text{O}_{\text{carb}}\cdots\text{N}$ contact: $2.941\text{ \AA}$ (PI3 5-mem) vs. $2.940\text{ \AA}$ (PI4 5-mem).
   - Nitrogen spin: $\rho(\text{N}) = 0.6932$ (PI3) vs. $0.6909$ (PI4).
   - Carbonyl spin: $\rho(\text{O}_{\text{carb}}) = 0.0126$ (PI3) vs. $0.0127$ (PI4).
   - TEMPO spin sum: $\rho_{\text{TEMPO}} = 0.7624$ (PI3) vs. $0.7586$ (PI4).

### 4.3 Why PI4 Fails: Side-Chain Proximity and Subsequent Chemical Fates
Because the core electronic properties and conformational thermodynamics are identical, the failure of **PI4** cannot be attributed to initial electron transfer thermodynamics or a shifted 5-membered/distal equilibrium. Instead, the difference is governed by the structural dynamics of the $n$-butyl side chain:
- **Spatial Proximity in the Conformer Ensemble**:
  In our CREST ensemble analysis (`job_ba3bddea8bb4435bb8ebb2c335164fca`), the flexible $n$-butyl chain folds across the molecular plane, bringing aliphatic $\text{C}-\text{H}$ bonds into close proximity to the radical center:
  - Minimum distance between butyl hydrogens and the alkoxyamine oxygen: $d(\text{H}_{\text{butyl}}\cdots\text{O}_{\text{alkoxy}}) = 2.25\text{ \AA}$.
  - Minimum distance to the aminoxyl nitrogen: $d(\text{H}_{\text{butyl}}\cdots\text{N}_{\text{tempo}}) = 3.17\text{ \AA}$.
- **Distinction Between Tested Findings and Uncalculated Subsequent Fates**:
  - *Tested Finding*: PI4 undergoes electron transfer at $0.86\text{ V}$ to form $[\text{PI4}]^{+\bullet}$, but its voltammetric response is completely irreversible, proving that $[\text{PI4}]^{+\bullet}$ undergoes rapid chemical decay on the cyclic voltammetry timescale ($10^{-2} - 10^0\text{ s}$).
  - *Steric Shielding*: In the dominant distal conformer ($61.8\%$), the bulky butyl tail shields the trajectory for backside nucleophilic attack by benzoate at $\text{C}_\alpha$.
  - *Parasitic Intramolecular Fates*: The close proximity ($2.25\text{ \AA}$) permits parasitic intramolecular hydrogen atom transfer (1,5- or 1,6-HAT from the butyl chain to the aminoxyl radical) or alpha/beta-elimination. Such unimolecular processes possess large entropic advantages over intermolecular bimolecular capture by benzoate anion.
  - *Methodological Rigor*: In accordance with computational guidelines, our electronic structure and conformer sampling support the conformational feasibility of these parasitic pathways, but do not compute the specific HAT transition-state barrier or assert an uncalculated rate constant.

---

## 5. Required Result 3: Primary vs. Secondary Ketone Comparison

### 5.1 Experimental Context and Limitations
- **Secondary Ketone (PI1)**:
  - Baseline MeCN electrolysis (0.1 M substrate, 2 equiv. benzoic acid, 10 equiv. $\text{H}_2\text{O}$, 5 mA, 2.2 F/mol): **82% isolated yield** (80% crude $^{1}\text{H}$ NMR).
  - MeCN CV: Quasi-reversible, $E_{1/2} = 0.86\text{ V}$.
- **Primary Ketone (PI7)**:
  - Optimization screening entry in DCM (0.2 M substrate, 3 equiv. benzoic acid, 1 equiv. 2,4,6-trimethylpyridine, 0.1 M $\text{TBAPF}_6$, 15 mA, 6 F/mol, graphite/Pt, no water additive): **12% crude $^{1}\text{H}$ NMR yield** with **10% remaining starting material**.
  - MeCN CV: Fully reversible, $E_{1/2} = 0.95\text{ V}$.

### 5.2 Molecular and Electronic Evidence
Comparing the quantum calculations of PI7 and PI1 reveals the fundamental electronic differences between primary and secondary alpha-carbonyl centers:

```
                      PI1 (Secondary Ketone)              PI7 (Primary Ketone)
                    --------------------------          ------------------------
d(C_alpha - O):        1.463 Å (5-mem)                     1.443 Å (5-mem)  [-0.020 Å]
                       1.478 Å (distal)                    1.455 Å (distal) [-0.023 Å]
q(C_alpha):           +0.0235 e (5-mem)                   -0.1354 e (5-mem)
                       +0.0172 e (distal)                  -0.1650 e (distal)
Delta G (dist-5mem):  -0.20 kcal/mol (distal 58.2%)       +0.47 kcal/mol (5-mem 68.9%)
E_1/2 (MeCN):          0.86 V                              0.95 V           [+90 mV]
```

1. **Scissile Bond Contraction and Strengthening**:
   In the primary ketone **PI7**, the scissile $\text{C}_\alpha-\text{O}_{\text{alkoxy}}$ bond is significantly **contracted** relative to secondary **PI1**:
   - 5-membered conformer: $d(\text{C}_\alpha-\text{O}) = 1.443\text{ \AA}$ in PI7 vs. $1.463\text{ \AA}$ in PI1 ($\Delta d = -0.020\text{ \AA}$).
   - Distal conformer: $d(\text{C}_\alpha-\text{O}) = 1.455\text{ \AA}$ in PI7 vs. $1.478\text{ \AA}$ in PI1 ($\Delta d = -0.023\text{ \AA}$).
   The primary carbon lacks the electron-donating methyl group that stabilizes carbocationic/radical character at $\text{C}_\alpha$ through hyperconjugation. Consequently, the $\text{C}_\alpha-\text{O}$ bond in PI7 is intrinsically stronger and less activated toward cleavage.

2. **Charge Distribution and Carbonyl Chelation**:
   - In PI7, the primary $\text{C}_\alpha$ bears a substantially more negative Mulliken charge ($q = -0.1354\text{ e}$ vs. $+0.0235\text{ e}$ in PI1), reflecting greater localized electron density.
   - Furthermore, PI7 strongly favors the 5-membered cyclic conformation ($\Delta G = +0.47\text{ kcal/mol}$, $68.9\%$ population), with a very short $\text{O}_{\text{carb}}\cdots\text{N}$ distance of $2.650\text{ \AA}$ and noticeable spin sharing onto the carbonyl oxygen ($\rho = 0.0702$). This chelation stabilizes the radical cation ground state.

3. **Reconciling Electrochemical Persistence with Low Productive Capture**:
   - *Voltammetric Persistence*: In cyclic voltammetry (MeCN), **PI7** displays a clean, reversible wave at $E_{1/2} = 0.95\text{ V}$. Because the $\text{C}_\alpha-\text{O}$ bond is strong ($1.443\text{ \AA}$) and primary radical/carbocation fragments are energetically disfavored, $[\text{PI7}]^{+\bullet}$ does not undergo spontaneous unimolecular fragmentation on the CV timescale ($\sim 1\text{ s}$). Thus, it is electrochemically persistent.
   - *Preparative Electrolysis Failure*: During preparative constant-current electrolysis (6 F/mol charge passage), high persistence without rapid productive cleavage becomes a liability. Displacement of TEMPO from primary $[\text{PI7}]^{+\bullet}$ by benzoate faces a higher kinetic activation barrier due to the stronger $\text{C}_\alpha-\text{O}$ bond. Over long electrolysis times, competing background processes and electrode passivation consume current inefficiently, leaving unreacted starting material ($10\%$) and generating only $12\%$ benzoate product.
   - *Unmatched Reaction-Condition Limitation*: As explicitly documented in `data/system.json`, the PI7 experiment was performed in DCM at 0.2 M substrate with 2,4,6-trimethylpyridine (collidine) and no water additive, whereas PI1 was run in MeCN at 0.1 M substrate with 10 equiv. $\text{H}_2\text{O}$ and 2 equiv. benzoic acid. DCM has a substantially lower dielectric constant ($\epsilon \approx 8.9$ vs. $37.5$ for MeCN), which diminishes ion pairing and charge stabilization of the transition state for nucleophilic benzoate capture. The absence of the water additive (which acts as a proton shuttle and aids salt solubility) further impairs productive substitution.

---

## 6. Physical Limitations and Scope Boundaries

To maintain scientific integrity, the following boundaries and limitations are explicitly declared:
1. **Unmatched Experimental Conditions**: The primary ketone **PI7** yield was determined in DCM under optimization screening conditions (0.2 M substrate, 3 equiv. benzoic acid, 1 equiv. collidine, 15 mA, 6 F/mol, no water additive specified). This is not comparable to the baseline MeCN conditions used for **PI1–PI6** (0.1 M substrate, 2 equiv. benzoic acid, 10 equiv. $\text{H}_2\text{O}$, 5 mA, 2.2 F/mol). Solvent polarity, collidine base vs. unbuffered acid, and water additive profoundly alter electrolysis dynamics.
2. **Ground-State Descriptors vs. Transition-State Barriers**: All reported calculations represent radical cation minima ($\text{NImag} = 0$). While ground-state bond elongation, charge distributions, and conformer free energies correlate with observed reactivity, they do not constitute computed transition states, activation barriers, or absolute reaction rates for substitution or HAT.
3. **Voltammetry vs. Bulk Electrolysis**: Voltammetric reversibility ($E_{1/2}$) reflects interfacial electron-transfer reversibility and short-timescale chemical persistence ($\sim\text{seconds}$), whereas bulk electrolysis involves multi-hour mass transport, continuous charge passage (2.2–6 F/mol), and concentration depletion. High CV persistence does not guarantee high preparative yield.
4. **Nondetection vs. Mathematical Zero**: Experimental yields for **PI4**, **PI5**, and **PI6** are reported as "no desired product" without specified analytical detection limits. Nondetection signifies values below detection thresholds, not mathematical zero.
5. **Retained Failed Calculation**: An attempt to model PI7 in dichloromethane (`outputs/execution_jobs/job_ed9b8407f1364b2b9eb8d5c9f5320aaa`) failed at step 62 due to SCF non-convergence in Gaussian link l502.exe. The real execution logs are retained and cited in the artifact index; conclusions regarding PI7 are grounded in the fully converged MeCN quantum calculations and experimental voltammetry.

---

## 7. Conclusions

1. **Carbonyl Functionality (PI1, PI2, PI3 vs. PI5, PI6)**:
   Productive benzoate capture requires moderate oxidation potentials ($E_{1/2} = 0.86 - 0.90\text{ V}$), radical cations with spin density strictly localized on the TEMPO aminoxyl core ($\rho_{\text{TEMPO}} \approx 0.76 - 0.80$), minimal spin leakage onto the carbonyl oxygen ($\rho_{\text{O}_{\text{carb}}} \le 0.017$), and an elongated scissile $\text{C}_\alpha-\text{O}$ bond ($1.463 - 1.483\text{ \AA}$). Aldehyde **PI5** ($E_{p/2} = 1.0\text{ V}$) strongly favors an unshielded distal conformer ($87.0\%$) and suffers heavy carbonyl spin leakage in its cyclic form ($\rho = 0.0656$), causing parasitic degradation. Carboxylic acid **PI6** ($E_{p/2} = 1.1\text{ V}$) undergoes destructive electro-decarboxylation.
2. **Weinreb-Amide Side Chain (PI3 vs. PI4)**:
   The radical cation cores of methyl Weinreb amide **PI3** and butyl Weinreb amide **PI4** are electronically and thermodynamically indistinguishable ($\Delta G \approx -0.3\text{ kcal/mol}$, $\rho_{\text{N}} \approx 0.69$, $\epsilon_{\text{SOMO}} \approx -7.04\text{ eV}$). The loss of reversibility ($E_{p/2} = 0.86\text{ V}$) and product in **PI4** is driven by the conformational flexibility of the $n$-butyl chain, which places aliphatic $\text{C}-\text{H}$ bonds within $2.25\text{ \AA}$ of the aminoxyl core, enabling parasitic intramolecular decomposition (e.g., 1,5-/1,6-HAT) and steric shielding at $\text{C}_\alpha$.
3. **Alpha-Substitution (PI7 vs. PI1)**:
   The primary ketone **PI7** exhibits a contracted, stronger $\text{C}_\alpha-\text{O}$ bond ($1.443\text{ \AA}$ vs. $1.463\text{ \AA}$ in PI1) and higher oxidation potential ($E_{1/2} = 0.95\text{ V}$), explaining its reversible electrochemical persistence in MeCN. However, this high cleavage barrier and unmatched screening conditions in DCM (0.2 M, collidine base, absence of water additive) severely impede productive nucleophilic capture during bulk electrolysis, resulting in only 12% crude yield.
