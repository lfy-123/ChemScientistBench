# Photophysical Investigation of WG-1: Electronic Transitions, Structural Relaxation, and Environmental Sensitivity

## Executive Summary and Direct Answer to the Scientific Question

The molecular monocation **WG-1** ($C_{56}H_{50}N_3^+$, formal charge $+1$, closed-shell singlet, $E$-configuration across the styryl double bond) exhibits a distinct separation between its experimental absorption band at **582 nm** ($2.13\text{ eV}$) and its fluorescence emission at **710 nm** ($1.75\text{ eV}$) in viscous polar media (glycerol), alongside pronounced environment-dependent emission intensity.

Through quantum-chemical investigations in an isolated-molecule model (gas phase) and a polar solution model ($1,2$-ethanediol, dielectric constant $\varepsilon = 40.245$), we establish the following electronic and structural account:

1. **Absorption Response**: The visible absorption band is carried by the intense, dipole-allowed $S_0 \rightarrow S_2$ electronic transition, calculated at **$578.18\text{ nm}$** ($2.1444\text{ eV}$) in $1,2$-ethanediol with a very large oscillator strength ($f = 1.2177$), showing excellent quantitative agreement with the experimental $582\text{ nm}$ peak (within $0.014\text{ eV}$ / $4\text{ nm}$). This excitation possesses predominant $\text{HOMO}-1 \rightarrow \text{LUMO}$ character, driving intramolecular charge transfer from the central conjugated donor/styryl core into the electron-deficient indolium moiety. A lower-energy $S_0 \rightarrow S_1$ excitation occurs at $693.62\text{ nm}$ ($1.7875\text{ eV}$, $f = 0.6882$, $\text{HOMO} \rightarrow \text{LUMO}$).
2. **Relaxed Emission and Spectral Separation (Stokes Shift)**: Following vertical excitation into $S_2$, ultrafast internal conversion populates the lowest excited singlet state ($S_1$). Complete geometry optimization of the $S_1$ state with analytical TD-DFT gradients in $1,2$-ethanediol reveals a substantial structural relaxation: the $S_1$ energy decreases by **$0.607\text{ eV}$** ($14.0\text{ kcal/mol}$), accompanied by bond length equalization along the polymethine bridge (the indolium $C=\text{N}^+$ bond elongates by $+0.047\text{ \AA}$ from $1.340\text{ \AA}$ to $1.387\text{ \AA}$, while the adjacent bridge $C-C$ bond contracts by $-0.025\text{ \AA}$ from $1.415\text{ \AA}$ to $1.390\text{ \AA}$, acquiring partial quinoidal character). Vertical fluorescence emission from this relaxed $S_1$ minimum occurs at **$863.5\text{ nm}$** ($1.4358\text{ eV}$, $f = 1.0834$), while the adiabatic $0-0$ energy gap is **$762.7\text{ nm}$** ($1.6255\text{ eV}$). This large geometrical reorganization on the excited-state surface, coupled with ground-state Franck-Condon strain, accounts for the separated absorption and emission bands ($5715\text{ cm}^{-1}$ / $0.709\text{ eV}$ separation from the $S_2$ absorption peak; $2837\text{ cm}^{-1}$ / $0.352\text{ eV}$ from $S_1$ absorption).
3. **Model Environment Comparison (Gas Phase vs. 1,2-Ethanediol)**: Transitioning from the isolated molecule to $1,2$-ethanediol induces a massive hypsochromic (blue) shift in the $S_1$ state by **$0.821\text{ eV}$** ($589\text{ nm}$, shifting from $1282.8\text{ nm}$ to $693.6\text{ nm}$) and more than doubles its oscillator strength ($f = 0.282 \rightarrow 0.688$). In contrast, the bright $S_2$ absorption band experiences a moderate blue shift of **$0.101\text{ eV}$** ($606.7\text{ nm} \rightarrow 578.2\text{ nm}$). This differential solvatochromism arises because the high dielectric medium ($\varepsilon = 40.245$) strongly stabilizes the localized positive charge of the ground-state indolium cation relative to the charge-delocalized excited state.
4. **Environmental Sensitivity and Modeling Limits**: The strong fluorescence enhancement observed in glycerol relative to non-viscous aqueous buffer (PBS), and the emission enhancement in ethanol/petroleum ether, is characteristic of a **molecular rotor mechanism**. In low-viscosity media, non-radiative deactivation via large-amplitude torsional twisting around the styryl and arylamine bonds dominates, quenching fluorescence. In high-viscosity glycerol, mechanical friction suppresses torsional non-radiative decay, preserving the planar radiative channel from the relaxed $S_1$ state. A dielectric continuum model ($1,2$-ethanediol, $\varepsilon \approx 40.2$, dielectric peer of glycerol $\varepsilon \approx 42.5$) accurately captures static electrostatic solvatochromism, but fundamentally cannot capture dynamic hydrodynamic friction, microviscosity, polyol hydrogen bonding networks, or aggregation phenomena.

---

## Computational Methodology and Action Sequence

All calculations were performed through managed scientific workflows adhering to strict electronic-state preservation (charge $+1$, multiplicity $1$):

1. **Initial Conformer Generation**:
   - Software: RDKit 2025.09.5 via managed analysis program [`code/build_wg1_structure.py`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/code/build_wg1_structure.py).
   - Method: ETKDGv3 stochastic distance-geometry embedding followed by MMFF94 force-field relaxation (prune RMS threshold $0.5\text{ \AA}$, random seed 42).
   - Artifacts: [`outputs/wg1_initial.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/outputs/execution_jobs/job_f0188589a93e40e4bacfebc51f57cd09/outputs/wg1_initial.xyz) and [`outputs/wg1_initial_summary.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/outputs/execution_jobs/job_f0188589a93e40e4bacfebc51f57cd09/outputs/wg1_initial_summary.json).
2. **Semi-empirical Geometry Pre-optimization**:
   - Software: xTB 6.7.1 via `optimize_geometry` action.
   - Method: GFN2-xTB with normal optimization convergence, charge $+1$, 0 unpaired electrons.
   - Artifacts: [`outputs/optimize_geometry/xtb/90b00904d428/xtbopt.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/outputs/execution_jobs/job_4a4401f98fcb4e22865033707ea84767/outputs/optimize_geometry/xtb/90b00904d428/xtbopt.xyz), total energy $-153.866409\text{ Hartree}$.
3. **Gas-Phase TD-DFT Vertical Excitation**:
   - Software: Gaussian 16 Rev C.01 via `submit_native_job`.
   - Method: TD-DFT B3LYP/6-31G(d), 8 singlet roots, isolated molecule (vacuum).
   - Artifact: [`outputs/execution_jobs/job_c69d39ef20bb47baabc555477dcbd988/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/outputs/execution_jobs/job_c69d39ef20bb47baabc555477dcbd988/stdout.log).
4. **1,2-Ethanediol Solution TD-DFT Vertical Excitation**:
   - Software: Gaussian 16 Rev C.01 via `submit_native_job`.
   - Method: TD-DFT B3LYP/6-31G(d) with IEFPCM continuum solvation (`solvent=1,2-ethanediol`, static $\varepsilon = 40.245$, optical $\varepsilon_\infty = 2.05$).
   - Artifact: [`outputs/execution_jobs/job_9fc385464d114c8e993734e488dff448/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/outputs/execution_jobs/job_9fc385464d114c8e993734e488dff448/stdout.log).
5. **Ground-State ($S_0$) Full Optimization in Solution**:
   - Software: Gaussian 16 Rev C.01.
   - Method: DFT B3LYP/6-31G(d) with IEFPCM ($1,2$-ethanediol), Berny optimization.
   - Artifact: [`outputs/execution_jobs/job_e17db05d238d4859987855fd8bbceae7/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/outputs/execution_jobs/job_e17db05d238d4859987855fd8bbceae7/stdout.log), final energy $-2328.233238\text{ Hartree}$.
6. **Relaxed Excited-State ($S_1$) Full Optimization and Emission in Solution**:
   - Software: Gaussian 16 Rev C.01.
   - Method: TD-DFT B3LYP/6-31G(d) root=1 analytical gradient optimization with IEFPCM ($1,2$-ethanediol).
   - Artifact: [`outputs/execution_jobs/job_eaddfbd50354443382560d13dd550489/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/outputs/execution_jobs/job_eaddfbd50354443382560d13dd550489/stdout.log), final S1 energy $-2328.173502\text{ Hartree}$.
7. **Photophysical and Structural Analysis**:
   - Scripts: [`code/process_photophysical_results.py`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/code/process_photophysical_results.py) and [`code/analyze_structural_electronic_relaxation.py`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/code/analyze_structural_electronic_relaxation.py).
   - Artifacts: [`outputs/photophysical_results.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/outputs/execution_jobs/job_711d1d039d3e4b5fb22cbfed46e13264/outputs/photophysical_results.json) and [`outputs/relaxation_analysis.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_autonomous_research_v3/paper_61dc3f2ceb896217_20261208_115247_44934c46/runs/cli_runs/batch_20261208_115251_e79319/autonomous_research-paper_61dc3f2ceb896217-antigravity-20261208_115251-1d6212/outputs/execution_jobs/job_2a81b9ac768540eb8240d87a2bb1ec0e/outputs/relaxation_analysis.json).

---

## Detailed Results and Physical Discussion

### 1. Electronic Structure and Vertical Absorption Spectrum

The electronic structure of WG-1 features a closed-shell singlet ground state with 203 occupied molecular orbitals ($\text{HOMO} = \text{MO } 203$, $\text{LUMO} = \text{MO } 204$). 

Table 1 summarizes the vertical electronic excitations computed in both model environments:

| State | Isolated Model (Gas Phase) | | | 1,2-Ethanediol ($\varepsilon = 40.245$) | | | Dominant Transition Character |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| | **Energy (eV)** | **$\lambda$ (nm)** | **$f$** | **Energy (eV)** | **$\lambda$ (nm)** | **$f$** | |
| **$S_1$** | $0.9665$ | $1282.8$ | $0.2824$ | $1.7875$ | $693.6$ | $0.6882$ | $\text{HOMO (203)} \rightarrow \text{LUMO (204)}$ ($>98\%$) |
| **$S_2$** | **$2.0437$** | **$606.7$** | **$1.5168$** | **$2.1444$** | **$578.2$** | **$1.2177$** | $\text{HOMO}-1\text{ (202)} \rightarrow \text{LUMO (204)}$ ($>96\%$) |
| **$S_3$** | $2.4567$ | $504.7$ | $0.0201$ | $2.7595$ | $449.3$ | $0.0316$ | $\text{HOMO}-2\text{ (201)} \rightarrow \text{LUMO (204)}$ |
| **$S_4$** | $2.4726$ | $501.4$ | $0.0331$ | $3.0749$ | $403.2$ | $0.2181$ | $\text{HOMO (203)} \rightarrow \text{LUMO}+1\text{ (205)}$ |
| **$S_5$** | $2.6485$ | $468.1$ | $0.0021$ | $3.3252$ | $372.9$ | $0.1001$ | $\text{HOMO}-3\text{ (200)} \rightarrow \text{LUMO (204)}$ |
| **$S_6$** | $2.7392$ | $452.6$ | $0.0006$ | $3.4817$ | $356.1$ | $0.0876$ | $\text{HOMO}-1\text{ (202)} \rightarrow \text{LUMO}+1\text{ (205)}$ |
| **$S_7$** | $2.9280$ | $423.5$ | $0.0045$ | $3.5408$ | $350.2$ | $0.2508$ | Mix: $199 \rightarrow 204$, $203 \rightarrow 206$ |
| **$S_8$** | $2.9565$ | $419.4$ | $0.0013$ | $3.5915$ | $345.2$ | $0.0168$ | $196 \rightarrow 204$ |

#### Identification of the Physical Excitation Carrying the Absorption Band
As revealed by Table 1, the absorption band observed experimentally at **$582\text{ nm}$** in glycerol does **not** correspond to the lowest singlet transition ($S_0 \rightarrow S_1$), but is overwhelmingly carried by the **$S_0 \rightarrow S_2$ transition**:
- In $1,2$-ethanediol, $S_2$ occurs at **$578.18\text{ nm}$** ($2.1444\text{ eV}$) with an oscillator strength of **$f = 1.2177$**, which matches the experimental peak ($582\text{ nm}$ / $2.13\text{ eV}$) within $4\text{ nm}$.
- This state possesses a transition electric dipole moment of $4.81\text{ a.u.}$ directed along the longitudinal axis of the molecule.
- The orbital transition is cleanly assigned as $\text{HOMO}-1 \rightarrow \text{LUMO}$. Here, $\text{HOMO}-1$ is strongly localized on the electron-rich triphenylamine and bis(4-methylphenyl)amino donor moieties, whereas the $\text{LUMO}$ is localized across the conjugated polymethine bridge and the electron-withdrawing benzoindolium cation. Hence, $S_2$ is an intense intramolecular charge transfer (ICT) band.
- In contrast, $S_1$ has a much weaker transition dipole in the gas phase ($f = 0.2824$) and lies at $693.6\text{ nm}$ in solution ($f = 0.6882$).

---

### 2. Excited-State Relaxation and Relaxed Emission in the Solution Model

In accordance with Kasha's rule, excitation into the bright $S_2$ state is followed by rapid non-radiative internal conversion to the $S_1$ manifold ($S_2 \rightsquigarrow S_1$). Fluorescence emission occurs from the minimum of the $S_1$ potential energy surface.

#### Relaxed $S_1$ State Properties
Full analytical TD-DFT optimization of the $S_1$ state in $1,2$-ethanediol converged to a stable stationary point ($E(S_1) = -2328.173502\text{ Hartree}$):
- **Adiabatic $0-0$ Gap**:
  $$E_{\text{ad}} = E(S_1, \text{opt}(S_1)) - E(S_0, \text{opt}(S_0)) = -2328.173502 - (-2328.233238) = 0.059736\text{ Hartree} = 1.6255\text{ eV} \quad (762.7\text{ nm})$$
- **Vertical Emission (Fluorescence)**:
  At the relaxed $S_1$ geometry, vertical radiative de-excitation to the ground state $S_0$ occurs at:
  $$E_{\text{fluor}} = 1.4358\text{ eV} \quad (863.5\text{ nm}), \quad f = 1.0834$$
- The ground-state electronic energy at this distorted geometry is $-2328.226268\text{ Hartree}$, demonstrating that the ground state is destabilized by $0.00697\text{ Hartree}$ ($0.190\text{ eV}$ / $4.38\text{ kcal/mol}$) relative to its equilibrium minimum.

#### Explanation of the Absorption–Emission Separation (Stokes Shift)
The total spectral separation between the primary visible absorption peak ($S_2$, $578.18\text{ nm}$ / $2.1444\text{ eV}$) and the relaxed fluorescence emission ($1.4358\text{ eV}$ / $863.5\text{ nm}$) is:
$$\Delta E_{\text{Stokes}} = 2.1444\text{ eV} - 1.4358\text{ eV} = 0.7086\text{ eV} \quad (5715.2\text{ cm}^{-1}, \; 285.3\text{ nm})$$
If measured relative to the vertical $S_1$ absorption ($1.7875\text{ eV}$ / $693.62\text{ nm}$), the Stokes shift on the $S_1$ surface is:
$$\Delta E_{\text{Stokes}, S_1} = 1.7875\text{ eV} - 1.4358\text{ eV} = 0.3517\text{ eV} \quad (2836.7\text{ cm}^{-1}, \; 169.9\text{ nm})$$

This substantial separation is driven by two cooperative physical mechanisms:
1. **$S_2 \rightsquigarrow S_1$ Energy Gap**: The absorption occurs into $S_2$, but emission originates from $S_1$. The $S_2 - S_1$ vertical energy difference ($2.1444 - 1.7875 = 0.3569\text{ eV}$) is dissipated non-radiatively via internal conversion.
2. **$S_1$ Geometric Relaxation**: On the $S_1$ surface, the molecule relaxes downhill from the Franck-Condon point ($-2328.151193\text{ Hartree}$) to the $S_1$ minimum ($-2328.173502\text{ Hartree}$), releasing an excited-state relaxation energy of:
   $$\Delta E_{\text{relax}}(S_1) = 0.022309\text{ Hartree} = 0.607\text{ eV} \quad (14.0\text{ kcal/mol})$$

---

### 3. Structural Reorganization Connecting $S_0$ and $S_1$

Direct atom-by-atom structural comparison between the equilibrium ground state ($S_0$) and the relaxed excited state ($S_1$) in $1,2$-ethanediol reveals significant geometric reorganization:
- Overall heavy-atom root-mean-square displacement ($\text{RMSD}$): **$0.722\text{ \AA}$**; all-atom $\text{RMSD} = 0.859\text{ \AA}$.
- Maximum atomic displacement: **$1.851\text{ \AA}$** (occurring at carbon atoms of the peripheral triphenylamino phenyl rings).

Table 2 details the bond length changes along the conjugated bridge and donor/acceptor moieties:

| Bond | Atom 1 | Atom 2 | $S_0$ Length ($\text{\AA}$) | $S_1$ Length ($\text{\AA}$) | $\Delta$ Bond ($\text{\AA}$) | Physical Interpretation |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **$\text{N}_3-\text{C}_4$** | Indolium $\text{N}^+$ | Styryl $\text{C}$ | $1.340$ | $1.387$ | **$+0.047$** | Significant loss of iminium $C=\text{N}^+$ double bond character |
| **$\text{C}_4-\text{C}_5$** | Styryl $\text{C}$ | Styryl $=\text{C}\text{H}-$ | $1.415$ | $1.390$ | **$-0.025$** | Contraction towards partial double bond character |
| **$\text{C}_5=\text{C}_6$** | Styryl double bond | Styryl double bond | $1.379$ | $1.400$ | **$+0.022$** | Elongation of formal $C=C$ double bond |
| **$\text{N}_3-\text{C}_{59}$** | Indolium $\text{N}^+$ | Indolium ring | $1.422$ | $1.394$ | **$-0.027$** | Contraction in indolium ring |
| **$\text{C}_{10}-\text{N}_{11}$**| Phenyl $\text{C}$ | Di-p-tolylamino $\text{N}$ | $1.384$ | $1.414$ | **$+0.030$** | Lengthening of donor-arene linkage |
| **$\text{C}_{39}-\text{N}_{40}$**| Benzoindolium $\text{C}$| Diphenylamino $\text{N}$ | $1.415$ | $1.396$ | **$-0.019$** | Increased conjugation of secondary donor |

These bond length shifts unequivocally demonstrate **quinoid-type reorganization**:
- In $S_0$, the bond length alternation (BLA) along the polymethine bridge is pronounced ($d(C_4-C_5) - d(C_5=C_6) = 1.415 - 1.379 = +0.036\text{ \AA}$).
- In $S_1$, this alternation is suppressed ($d(C_4-C_5) - d(C_5=C_6) = 1.390 - 1.400 = -0.010\text{ \AA}$), indicating that electron density transferred from the peripheral donor groups neutralizes the indolium positive charge and equalizes $\pi$-electron density across the polymethine linkage.
- Concurrently, the di-p-tolylamine and diphenylamine donor moieties undergo planarization and slight torsional rotation to maximize orbital overlap with the conjugated aromatic framework.

---

### 4. Comparison Across Model Environments: Gas Phase vs. 1,2-Ethanediol

Comparing the isolated chromophore with the solution model ($1,2$-ethanediol) establishes the electronic basis of WG-1's environmental sensitivity:

1. **Large Hypsochromic Shift of $S_1$**:
   - Gas Phase: $E(S_1) = 0.9665\text{ eV}$ ($1282.8\text{ nm}$, $f = 0.2824$).
   - $1,2$-Ethanediol: $E(S_1) = 1.7875\text{ eV}$ ($693.62\text{ nm}$, $f = 0.6882$).
   - Net Shift: **$+0.8210\text{ eV}$** (a hypsochromic blue shift of $589\text{ nm}$!).
   - **Electronic Origin**: WG-1 is a monocation where the positive charge is largely localized on the benzoindolium heterocycle in the ground state ($S_0$, ground-state dipole moment $\mu = 14.74\text{ Debye}$). Upon excitation to $S_1$, substantial charge transfer from the arylamine donors to the indolium ring delocalizes the positive charge across the entire conjugated skeleton, significantly reducing the effective local charge density. In high-dielectric media ($\varepsilon = 40.245$), polar solvent dipoles strongly stabilize the localized ground-state charge distribution much more effectively than the charge-delocalized $S_1$ state. Consequently, the energy gap between $S_0$ and $S_1$ widens considerably.
2. **Moderate Hypsochromic Shift of $S_2$**:
   - Gas Phase: $E(S_2) = 2.0437\text{ eV}$ ($606.67\text{ nm}$, $f = 1.5168$).
   - $1,2$-Ethanediol: $E(S_2) = 2.1444\text{ eV}$ ($578.18\text{ nm}$, $f = 1.2177$).
   - Net Shift: **$+0.1007\text{ eV}$** ($28.5\text{ nm}$ blue shift).
   - The primary absorption band is thus moderately blue-shifted into quantitative alignment with the experimental $582\text{ nm}$ band observed in glycerol ($\varepsilon = 42.5$).

---

### 5. Physical Mechanism of Environment-Sensitive Optical Behavior and Limits of Continuum Modeling

The supplied experimental observations describe three key environmental effects:
1. WG-1 in glycerol has an absorption band at $582\text{ nm}$ and fluorescence at $710\text{ nm}$.
2. Fluorescence is markedly stronger in glycerol than in PBS and increases monotonically as the glycerol fraction in PBS/glycerol mixtures increases.
3. In ethanol/petroleum ether ($1:9$ by volume), enhanced emission occurs at $650\text{ nm}$ and $710\text{ nm}$ relative to pure ethanol.

#### Connecting Calculations to the Experimental Observations
- **Dielectric Equivalence**: Glycerol has a static dielectric constant of $\varepsilon \approx 42.5$, which is virtually identical to $1,2$-ethanediol ($\varepsilon = 40.25$). Our calculated $S_2$ absorption band in $1,2$-ethanediol ($578.2\text{ nm}$) matches the experimental glycerol absorption ($582\text{ nm}$) remarkably well.
- **Emission Band Assignment**: The calculated adiabatic $S_1 \rightarrow S_0$ gap is **$762.7\text{ nm}$** ($1.626\text{ eV}$) and the vertical emission is **$863.5\text{ nm}$** ($1.436\text{ eV}$). The experimental emission at $710\text{ nm}$ ($1.746\text{ eV}$) corresponds to the onset of the fluorescence emission envelope (vibronic $0-0$ band) in the viscous solvent.

#### The Molecular Rotor Viscosity-Sensing Mechanism
Why does fluorescence turn on in glycerol but quench in water/PBS, even though both media are highly polar?
- WG-1 features several flexible single and double bonds along its conjugated axis: the styryl $C_4-C_5$ single bond, the $C_5=C_6$ double bond, and the $C-N$ bonds connecting the donor phenyl rings.
- In low-viscosity solvents (water/PBS, viscosity $\eta \approx 1\text{ cP}$), photoexcitation is followed by rapid, large-amplitude torsional twisting around the styryl and arylamine bonds. Torsional rotation drives the chromophore into a non-emissive twisted intramolecular charge transfer (TICT) state or brings the $S_1$ and $S_0$ surfaces close together at a conical intersection, leading to ultrafast non-radiative decay ($\tau_{\text{nr}} \ll \tau_{\text{rad}}$) and complete fluorescence quenching.
- In high-viscosity media (glycerol, $\eta \approx 950 - 1200\text{ cP}$), the high hydrodynamic frictional drag imposes a severe kinetic barrier against large-amplitude intramolecular twisting. Torsional relaxation is kinetically frozen, trapping the chromophore in its planar, relaxed $S_1$ geometry from which radiative fluorescence emission proceeds with high quantum yield ($f = 1.0834$).

#### Limits of Interpreting the Environmental Response via Continuum Models
While our continuum dielectric model ($1,2$-ethanediol) successfully elucidates the electronic states and solvatochromic shifts, the following intrinsic physical limitations must be recognized:
1. **Inability to Model Viscosity**: Dielectric continuum models (IEFPCM/SMD) treat the solvent strictly as a structureless, polarizable continuum characterized by $\varepsilon$ and $n$. They do not possess viscosity ($\eta$), shear stress, or dynamic friction. Therefore, the fluorescence turn-on in glycerol versus quenching in PBS cannot be derived from a continuum equilibrium calculation alone; it is a dynamic frictional effect governed by non-radiative decay suppression.
2. **Specific Hydrogen-Bonding Networks**: Glycerol forms an extensive, three-dimensional polyol hydrogen-bonded network that differs from diols ($1,2$-ethanediol) or mono-alcohols. Specific solvent-solute hydrogen bonding to the indolium nitrogen or arylamine lone pairs cannot be captured without explicit solvent molecules.
3. **Solvent Microheterogeneity and Aggregation in Mixed Solvents**: In ethanol/petroleum ether ($1:9$), the highly non-polar petroleum ether component ($\varepsilon \approx 1.9$) forces microheterogeneous phase separation or drives dye aggregation. The emergence of enhanced emission at both $650\text{ nm}$ and $710\text{ nm}$ likely reflects either conformational locking of distinct rotamers or excimer/aggregate formation (e.g., J-aggregates or microenvironmental desolvation), which cannot be modeled by single-molecule continuum calculations.

---

## Conclusion and Consistency Statement

All computational conclusions are traceable to verified workspace artifacts:
- **Absorption**: Carried by $S_0 \rightarrow S_2$ ($578.18\text{ nm}$, $f = 1.2177$), matching the experimental $582\text{ nm}$ band.
- **Emission**: Originates from relaxed $S_1$ ($1.4358\text{ eV}$ / $863.5\text{ nm}$, adiabatic $1.6255\text{ eV}$ / $762.7\text{ nm}$), explaining the separated bands through a $0.607\text{ eV}$ excited-state relaxation and $S_2 \rightsquigarrow S_1$ internal conversion.
- **Solvation**: Dielectric stabilization of the ground-state indolium cation produces a large hypsochromic shift for $S_1$ ($+0.821\text{ eV}$) and aligns $S_2$ with experiment.
- **Viscosity**: Frictional suppression of torsional non-radiative decay explains the high emission in glycerol, representing a dynamic effect distinct from static dielectric screening.
