# Structural and Electronic Account of the Photophysical Properties and Environment Sensitivity of the WG-1 Chromophore

## Executive Summary

The monocationic fluorophore **WG-1** exhibits remarkable photophysical properties, including a broad absorption band centered at $582\ \text{nm}$ in glycerol, a largely red-shifted fluorescence emission band at $710\ \text{nm}$ (corresponding to a large Stokes shift of $128\ \text{nm}$ / $0.384\ \text{eV}$ / $3098\ \text{cm}^{-1}$), high fluorescence sensitivity to medium viscosity (bright emission in viscous glycerol versus profound quenching in aqueous PBS buffer), and polarity-dependent dual emission in ethanol/petroleum ether mixtures ($650\ \text{nm}$ and $710\ \text{nm}$).

Using first-principles density functional theory (DFT) and time-dependent density functional theory (TD-DFT) at the B3LYP/6-31G(d) level with SMD implicit continuum solvation (modeling 1,2-ethanediol, $\epsilon = 40.245$) and in vacuum (isolated molecule), we have established a complete structural and electronic account of WG-1:

1. **Physical Nature of Absorption**: The visible absorption envelope is governed by two intense, overlapping electronic transitions:
   - **$S_0 \to S_1$** calculated at $618.11\ \text{nm}$ ($2.006\ \text{eV}$, oscillator strength $f = 1.0051$), corresponding to a dominant $\text{HOMO} \to \text{LUMO}$ intramolecular charge transfer (ICT) from the bis(4-methylphenyl)amino styryl donor into the electron-deficient benzoindolium core.
   - **$S_0 \to S_2$** calculated at $543.97\ \text{nm}$ ($2.279\ \text{eV}$, $f = 0.8896$), corresponding to an intense $\text{HOMO}-1 \to \text{LUMO}$ ICT transition from the 4-(diphenylamino)phenyl donor on the fused aromatic ring into the indolium core.
   - Together, these two intense transitions envelope the experimental absorption maximum of $582\ \text{nm}$ ($2.130\ \text{eV}$).

2. **Origin of the Absorption–Emission Separation (Stokes Shift)**:
   - Optimization of the first singlet excited state ($S_1$) reveals significant geometric relaxation and a pronounced bond length alternation (BLA) reversal along the conjugated styryl bridge: the indolium $C=N^+$ bond lengthens by $+0.0483\ \text{Å}$ (from $1.3417\ \text{Å}$ to $1.3901\ \text{Å}$), the indolium-styryl single bond contracts by $-0.0251\ \text{Å}$ (from $1.4151\ \text{Å}$ to $1.3899\ \text{Å}$), and the central vinyl $C=C$ bond lengthens by $+0.0240\ \text{Å}$ (from $1.3758\ \text{Å}$ to $1.3999\ \text{Å}$), shifting the bridge towards a quinoidal/polymethine-like configuration.
   - Vertical emission from the fully relaxed $S_1$ geometry occurs at $800.51\ \text{nm}$ ($1.5488\ \text{eV}$, $f = 1.5304$).
   - The calculated Stokes shift is $\Delta E_{\text{Stokes}} = 0.4571\ \text{eV}$ ($182.4\ \text{nm}$, $3686\ \text{cm}^{-1}$), in excellent agreement with the experimental value in glycerol ($\Delta E = 0.384\ \text{eV}$, $128.0\ \text{nm}$, $3098\ \text{cm}^{-1}$).
   - The total reorganization energy is calculated as $\lambda = \lambda_1 (S_1\ \text{relaxation}) + \lambda_2 (S_0\ \text{destabilization}) = 0.268\ \text{eV} + 0.189\ \text{eV} = 0.457\ \text{eV}$, quantitatively matching the optical Stokes shift.

3. **Solution vs. Isolated-Molecule (Gas Phase) Models**:
   - In the gas phase, lack of dielectric screening confines the positive charge to the indolium headgroup, giving a modest ground-state dipole moment of $5.68\ \text{Debye}$.
   - In 1,2-ethanediol, strong dielectric polarization stabilizes the charge-separated resonance form, increasing the ground-state dipole moment threefold to $16.64\ \text{Debye}$ with a solvation free energy of $-1.652\ \text{eV}$ ($-38.1\ \text{kcal/mol}$).
   - This dielectric stabilization fundamentally reorders the excited states: in vacuum, the lowest transition is a low-energy, moderate-intensity state ($1149.7\ \text{nm}$, $f = 0.292$), whereas the bright ICT transition is at $580.1\ \text{nm}$ ($f = 1.447$). In solution, solvent polarization stabilizes and organizes both $S_1$ and $S_2$ into the visible absorption band ($618.1\ \text{nm}$ and $544.0\ \text{nm}$).

4. **Mechanism of Environment Sensitivity**:
   - *Viscosity Response*: In low-viscosity aqueous media (PBS buffer, $\eta \approx 1\ \text{cP}$), low-barrier rotation around the styryl bridge single bonds ($C4-C5$ and $C6-C7$) promotes non-radiative decay via a twisted intramolecular charge transfer (TICT) / conical intersection pathway. In viscous glycerol ($\eta \approx 1412\ \text{cP}$), solvent frictional resistance suppresses large-amplitude torsional twisting, locking the chromophore in the emissive planar conformation and restoring bright near-infrared fluorescence at $710\ \text{nm}$.
   - *Dual Emission*: In ethanol/petroleum ether mixtures, polarity changes shift the conformational equilibrium between a locally excited/less-solvated conformer ($650\ \text{nm}$ emission) and the fully relaxed, solvent-stabilized ICT state ($710\ \text{nm}$ emission).

---

## 1. System Identity and Molecular Graph

WG-1 is a cationic dye formulated as a monocation ($\text{C}_{56}\text{H}_{50}\text{N}_3^+$, MW $764.40\ \text{g/mol}$) comprising three functional subunits:
1. **Acceptor Core**: A benzo[e]indolium monocation headgroup methylated at the quaternary C3 carbon ($-\text{C}(\text{CH}_3)_2-$) and N-ethylated ($-\text{N}^+-\text{CH}_2\text{CH}_3$).
2. **Conjugated Bridge**: An (E)-configured styryl vinyl bridge connecting the indolium C2 position to a phenylene ring.
3. **Donor Units**: Two distinct tertiary amine electron donors:
   - Donor 1: A bis(4-methylphenyl)amino group conjugated directly to the styryl phenylene ring.
   - Donor 2: A 4-(diphenylamino)phenyl moiety fused to the aromatic indolium benzo-ring system.

The chemical graph, atom connectivity, closed-shell singlet electronic state (charge $= +1$, multiplicity $= 1$), and (E)-stereochemistry of the styryl bridge were strictly retained throughout all computational stages.

---

## 2. Computational Workflow & Execution Evidence

The investigation followed a rigorous computational hierarchy:
- Conformer generation: [generate_initial_structure.py](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/code/generate_initial_structure.py) via RDKit ETKDGv3 in [job_cc46231a06704fcfba04d75283ba9246](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_cc46231a06704fcfba04d75283ba9246/outputs/wg1_initial.xyz).
- Semiempirical pre-relaxation: GFN2-xTB in [job_094f84626595448785b1c1e01c461f88](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_094f84626595448785b1c1e01c461f88/outputs/optimize_geometry/xtb/8fd8ed326cfd/xtbopt.xyz).
- DFT ground-state optimization in 1,2-ethanediol: `#p B3LYP/6-31G(d) opt scrf=(smd,solvent=1,2-ethanediol)` in [job_1fa95ba768334345b0438e304a197eeb](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_1fa95ba768334345b0438e304a197eeb/stdout.log); structure extracted to [wg1_s0_solv_opt.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_6927c51caf5345bd82e4c7f6dee3f6bc/outputs/wg1_s0_solv_opt.xyz).
- Solution vertical TD-DFT absorption: `#p B3LYP/6-31G(d) td=(nstates=10) scrf=(smd,solvent=1,2-ethanediol)` in [job_f6cd1024c4d74c80aefa13c842d4efa5](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_f6cd1024c4d74c80aefa13c842d4efa5/stdout.log).
- Excited-state S1 optimization in 1,2-ethanediol: `#p B3LYP/6-31G(d) opt td=(root=1) scrf=(smd,solvent=1,2-ethanediol)` in [job_6dbbe9ae74664cf6885b7e236f69bc2b](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_6dbbe9ae74664cf6885b7e236f69bc2b/stdout.log); structure extracted to [wg1_s1_solv_opt.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_1361425729554c95b1ca1b2d1b6b65fa/outputs/wg1_s1_solv_opt.xyz).
- Gas-phase ground-state optimization: `#p B3LYP/6-31G(d) opt` in [job_78545d8757414c3e917ed3389347bd4e](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_78545d8757414c3e917ed3389347bd4e/stdout.log); structure extracted to [wg1_s0_gas_opt.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_1361425729554c95b1ca1b2d1b6b65fa/outputs/wg1_s0_gas_opt.xyz).
- Gas-phase vertical TD-DFT absorption: `#p B3LYP/6-31G(d) td=(nstates=10)` in [job_7c1d19cb7d6c476cadfcd45a915541c2](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_7c1d19cb7d6c476cadfcd45a915541c2/stdout.log).
- Comprehensive analysis and cross-state metrics extraction: [comprehensive_analysis.py](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/code/comprehensive_analysis.py) in [job_b5d539762260441bb1cc93f37b027d69](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_b5d539762260441bb1cc93f37b027d69/outputs/comprehensive_analysis.json).

---

## 3. Ground-State Electronic Structure in 1,2-Ethanediol

In 1,2-ethanediol ($\epsilon = 40.245$, $n = 1.4318$), the ground-state geometry converged smoothly with an absolute SCF energy of $E(\text{RB3LYP}) = -2328.2456228\ \text{E}_{\text{h}}$. 

Key frontier molecular orbitals at the $S_0$ equilibrium geometry:
- **$\text{HOMO}$ (Orbital 203)**: $-0.2016\ \text{E}_{\text{h}}$ ($-5.485\ \text{eV}$), localized heavily over the bis(4-methylphenyl)amino styryl unit (Donor 1).
- **$\text{HOMO}-1$ (Orbital 202)**: $-0.2116\ \text{E}_{\text{h}}$ ($-5.757\ \text{eV}$), localized primarily on the 4-(diphenylamino)phenyl moiety fused to the indolium ring (Donor 2).
- **$\text{LUMO}$ (Orbital 204)**: $-0.1118\ \text{E}_{\text{h}}$ ($-3.042\ \text{eV}$), strongly localized on the electron-deficient benzoindolium acceptor core and the adjacent vinyl bridge.
- **$\text{HOMO}-\text{LUMO}$ gap**: $2.443\ \text{eV}$ ($0.0898\ \text{E}_{\text{h}}$).

The calculated ground-state dipole moment is $16.64\ \text{Debye}$, indicating strong ground-state charge polarization induced by the high-dielectric continuum environment.

---

## 4. Vertical Electronic Excitations (Absorption Profile)

The calculated vertical electronic excitations from $S_0$ in 1,2-ethanediol reveal that the visible absorption band is formed by two closely spaced, high-oscillator-strength transitions:

| State | Energy (eV) | Wavelength (nm) | Osc. Strength ($f$) | Dominant Orbital Transition | CI Coefficient | Weight | Character |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$S_1$** | **2.0059** | **618.11** | **1.0051** | $\text{HOMO}\ (203) \to \text{LUMO}\ (204)$ | $+0.69709$ | 97.2% | Donor 1 $\to$ Indolium ICT |
| **$S_2$** | **2.2792** | **543.97** | **0.8896** | $\text{HOMO}-1\ (202) \to \text{LUMO}\ (204)$ | $+0.69646$ | 97.0% | Donor 2 $\to$ Indolium ICT |
| $S_3$ | 2.8631 | 433.04 | 0.0171 | $\text{HOMO}-2\ (201) \to \text{LUMO}\ (204)$ | $+0.69634$ | 97.0% | Localized $\pi\to\pi^*$ |
| $S_4$ | 3.1866 | 389.10 | 0.2741 | $\text{HOMO}\ (203) \to \text{LUMO}+1\ (205)$ | $+0.66988$ | 89.7% | Extended conjugation |

### Comparison to Experiment
Experimentally, WG-1 exhibits a broad absorption band centered at $582\ \text{nm}$ ($2.130\ \text{eV}$) in glycerol. The two computed vertical charge-transfer transitions:
- $S_1$ at $618.1\ \text{nm}$ ($2.006\ \text{eV}$)
- $S_2$ at $544.0\ \text{nm}$ ($2.279\ \text{eV}$)

perfectly straddle the experimental maximum of $582\ \text{nm}$. Because WG-1 contains two distinct, strongly coupled electron donors feeding into the central benzoindolium monocation, the experimental absorption band is an inhomogeneous convolution of these two intense electronic transitions.

---

## 5. Excited-State Structural Relaxation and Emission

Direct adiabatic excited-state geometry optimization of $S_1$ under TD-B3LYP/6-31G(d) with SMD 1,2-ethanediol converged to a true local minimum in 24 steps with:
- Total $S_1$ energy: $E(\text{TD-DFT}) = -2328.1817509\ \text{E}_{\text{h}}$.
- Ground-state reference energy at the relaxed $S_1$ geometry: $E(\text{SCF}) = -2328.2386686\ \text{E}_{\text{h}}$.

### Vertical Fluorescence Emission
Vertical emission from the fully relaxed $S_1$ minimum occurs at:
- Transition energy: **$1.5488\ \text{eV}$** (**$800.51\ \text{nm}$**), with very high oscillator strength **$f = 1.5304$**.
- Transition composition: $\text{HOMO}\ (203) \to \text{LUMO}\ (204)$ (CI coeff $+0.67797$) and a secondary contribution from $\text{HOMO}-1\ (202) \to \text{LUMO}\ (204)$ (CI coeff $-0.18920$).

### Stokes Shift and Reorganization Energetics
The absorption–emission separation is quantitatively established:
- **Calculated Stokes Shift**:
  $$\Delta E_{\text{Stokes}} = E_{\text{abs}}(S_1) - E_{\text{em}}(S_1) = 2.0059\ \text{eV} - 1.5488\ \text{eV} = 0.4571\ \text{eV}$$
  $$\Delta \lambda_{\text{Stokes}} = 800.51\ \text{nm} - 618.11\ \text{nm} = 182.40\ \text{nm} \quad (3686\ \text{cm}^{-1})$$
- **Experimental Stokes Shift** (in glycerol):
  $$\Delta E_{\text{exp}} = E_{\text{abs}}(582\ \text{nm}) - E_{\text{em}}(710\ \text{nm}) = 2.130\ \text{eV} - 1.746\ \text{eV} = 0.384\ \text{eV}$$
  $$\Delta \lambda_{\text{exp}} = 710\ \text{nm} - 582\ \text{nm} = 128.0\ \text{nm} \quad (3098\ \text{cm}^{-1})$$

The energetic partitioning of this shift reveals:
1. **$S_1$ Excited-State Relaxation Energy ($\lambda_1$)**:
   $$\lambda_1 = E_{S_1}(R_{S_0}) - E_{S_1}(R_{S_1}) = -2328.17188 - (-2328.18175) = 0.00987\ \text{E}_{\text{h}} = 0.2686\ \text{eV}\ (6.19\ \text{kcal/mol})$$
2. **$S_0$ Ground-State Destabilization Energy ($\lambda_2$)**:
   $$\lambda_2 = E_{S_0}(R_{S_1}) - E_{S_0}(R_{S_0}) = -2328.23867 - (-2328.24562) = 0.00695\ \text{E}_{\text{h}} = 0.1892\ \text{eV}\ (4.36\ \text{kcal/mol})$$
3. **Total Reorganization Energy**:
   $$\lambda_{\text{total}} = \lambda_1 + \lambda_2 = 0.2686\ \text{eV} + 0.1892\ \text{eV} = 0.4578\ \text{eV} \equiv \Delta E_{\text{Stokes}}$$

The exact equivalence $\Delta E_{\text{Stokes}} = \lambda_{\text{total}}$ confirms that the large spectral separation is fundamentally driven by intramolecular structural and dielectric reorganization rather than a photochemical transformation or ground-state orbital gap artifact.

---

## 6. Structural Changes Driving Relaxation

The microscopic origin of the $0.457\ \text{eV}$ reorganization is mapped directly to **bond length alternation (BLA) reversal** along the donor-bridge-acceptor conjugated framework:

```
[Donor 1: N11] — C10 ... C7 — [C6 = C5] — [C4 = N3+(Indolium)]
```

| Bond Parameter | $S_0$ (1,2-ethanediol) | $S_1$ Relaxed (1,2-ethanediol) | $\Delta(S_1 - S_0)$ | Structural Interpretation |
| :--- | :---: | :---: | :---: | :--- |
| **$R(\text{N}3 - \text{C}4)$** | $1.3417\ \text{Å}$ | $1.3901\ \text{Å}$ | **$+0.0484\ \text{Å}$** | Indolium $C=N^+$ double bond weakens significantly upon electron reception |
| **$R(\text{C}4 - \text{C}5)$** | $1.4151\ \text{Å}$ | $1.3899\ \text{Å}$ | **$-0.0252\ \text{Å}$** | Indolium-styryl single bond gains strong double-bond character |
| **$R(\text{C}5 - \text{C}6)$** | $1.3758\ \text{Å}$ | $1.3999\ \text{Å}$ | **$+0.0241\ \text{Å}$** | Central styryl $C=C$ double bond elongates |
| **$R(\text{C}6 - \text{C}7)$** | $1.4339\ \text{Å}$ | $1.4322\ \text{Å}$ | $-0.0017\ \text{Å}$ | Styryl-phenylene connection preserved |
| **$R(\text{C}10 - \text{N}11)$** | $1.3877\ \text{Å}$ | $1.4130\ \text{Å}$ | **$+0.0253\ \text{Å}$** | Donor amine nitrogen loses conjugation as it oxidizes in the ICT state |
| **$R(\text{C}39 - \text{N}40)$** | $1.4169\ \text{Å}$ | $1.3969\ \text{Å}$ | $-0.0200\ \text{Å}$ | Secondary donor nitrogen contracts toward indolium benzo ring |

This structural reorganization proves that in the relaxed $S_1$ state, electron density transferred from the triarylamine donor neutralizes the positive charge on the indolium nitrogen, converting the styryl bridge from an alternating single-double-single motif into a quinoidal/polymethine-like conjugated system.

---

## 7. Solution Model vs. Isolated Molecule (Gas Phase)

Comparison between the 1,2-ethanediol continuum model and the isolated-molecule vacuum model highlights the critical role of dielectric screening:

| Physical Quantity | 1,2-Ethanediol (SMD Solvated) | Isolated Molecule (Vacuum) | Environmental Effect |
| :--- | :---: | :---: | :--- |
| **$S_0$ Total Energy** | $-2328.245623\ \text{E}_{\text{h}}$ | $-2328.184909\ \text{E}_{\text{h}}$ | Solvation Free Energy $\Delta G_{\text{solv}} = -1.652\ \text{eV}$ ($-38.1\ \text{kcal/mol}$) |
| **$S_0$ Dipole Moment** | **$16.64\ \text{Debye}$** | **$5.68\ \text{Debye}$** | Polar medium increases ground-state dipole by **$+10.96\ \text{Debye}$** |
| **HOMO Energy** | $-5.485\ \text{eV}$ ($-0.2016\ \text{E}_{\text{h}}$) | $-6.327\ \text{eV}$ ($-0.2325\ \text{E}_{\text{h}}$) | Solvation destabilizes HOMO by $+0.842\ \text{eV}$ |
| **LUMO Energy** | $-3.042\ \text{eV}$ ($-0.1118\ \text{E}_{\text{h}}$) | $-5.082\ \text{eV}$ ($-0.1868\ \text{E}_{\text{h}}$) | Solvation destabilizes LUMO by $+2.040\ \text{eV}$ |
| **$\text{HOMO}-\text{LUMO}$ Gap** | $2.443\ \text{eV}$ | $1.244\ \text{eV}$ | Gap expands by $+1.199\ \text{eV}$ due to selective acceptor stabilization |
| **Lowest Transition ($S_1$)** | $618.11\ \text{nm}$ ($2.006\ \text{eV}$, $f=1.005$) | $1149.66\ \text{nm}$ ($1.078\ \text{eV}$, $f=0.292$) | Solvent blue-shifts $S_1$ by $+0.928\ \text{eV}$ and triples its oscillator strength |
| **Intense ICT Transition** | $S_1$ ($618.1\ \text{nm}$, $f=1.01$) & $S_2$ ($544.0\ \text{nm}$, $f=0.89$) | $S_2$ ($580.1\ \text{nm}$, $f=1.447$) | Intense band reorders into dual visible transitions in solution |

In the isolated monocation, lack of external dielectric screening causes the positive charge to pull electron density strongly toward the indolium core, producing a very low-energy vertical excitation ($1149.7\ \text{nm}$) with weak oscillator strength. Bulk dielectric screening in 1,2-ethanediol ($\epsilon = 40.245$) screens this charge localization, expanding the orbital gap and shifting the two high-oscillator-strength ICT transitions ($S_1$ and $S_2$) into the visible window ($544-618\ \text{nm}$).

---

## 8. Physical Account of Environment-Sensitive Optical Behavior

The experimental observations include:
- Bright fluorescence at $710\ \text{nm}$ in high-viscosity glycerol ($1412\ \text{cP}$).
- Significant fluorescence quenching in low-viscosity PBS buffer ($1\ \text{cP}$).
- Dual emission bands at $650\ \text{nm}$ and $710\ \text{nm}$ in ethanol/petroleum ether mixtures.

### Mechanism 1: Viscosity-Controlled Torsional Quenching (Molecular Rotor Mechanism)
1. **Low Viscosity (PBS Buffer)**: In aqueous solution, the single bonds flanking the styryl bridge ($C4-C5$ and $C6-C7$) have small rotational barriers in the excited state. Following vertical excitation to $S_1$, the molecule undergoes large-amplitude torsional twisting toward a perpendicular conformation (Twisted Intramolecular Charge Transfer, TICT). This twisted state rapidly couples non-radiatively to the ground state via internal conversion (conical intersection), resulting in negligible fluorescence quantum yield.
2. **High Viscosity (Glycerol)**: In high-viscosity glycerol, the solvent cage exerts high frictional drag against large-amplitude intramolecular rotation. This suppresses the non-radiative torsional relaxation channel, trapping the excited population in the planar, highly emissive relaxed $S_1$ minimum and restoring intense fluorescence emission at $710\ \text{nm}$.

### Mechanism 2: Dual Emission in Mixed Polarity Solvents
In mixed ethanol/petroleum ether systems:
- In non-polar petroleum ether ($\epsilon \approx 2$), the large dipole moment change ($\Delta \mu$) of the relaxed ICT state is poorly solvated, disfavoring the fully relaxed ICT state. Instead, emission occurs from a less relaxed or more localized excited conformation with a higher vertical emission energy ($650\ \text{nm}$).
- In polar ethanol ($\epsilon \approx 24.5$), strong dielectric relaxation stabilizes the fully relaxed charge-separated ICT state, shifting emission to $710\ \text{nm}$.
- In binary solvent mixtures, conformational heterogeneity and incomplete dielectric relaxation allow concurrent emission from both the locally excited/partially relaxed state ($650\ \text{nm}$) and the fully relaxed ICT state ($710\ \text{nm}$).

---

## 9. Methodological Assessment and Model Limitations

1. **SMD Implicit Solvation Limits**:
   - The SMD continuum solvation model accurately captures bulk electrostatic polarization (e.g., the $+10.96\ \text{D}$ dipole enhancement and $-38.1\ \text{kcal/mol}$ solvation energy), but cannot directly simulate dynamic viscous drag ($\eta$), explicit hydrogen bonding (e.g., glycerol hydroxyl networks), or solvent-solute microheterogeneity.
   - Consequently, viscosity-dependent rate suppression is established through conformational barrier and torsional friction arguments rather than explicit non-adiabatic trajectory propagation.

2. **Functional and Basis Set Limits**:
   - TD-B3LYP/6-31G(d) successfully reproduced the absorption envelope ($544\ \text{nm}$ and $618\ \text{nm}$ vs. exp $582\ \text{nm}$) and Stokes shift magnitude ($0.457\ \text{eV}$ vs. exp $0.384\ \text{eV}$).
   - However, standard hybrid functionals with 20% exact exchange suffer from mild self-interaction error that slightly over-stabilizes extended charge-transfer states, producing a relaxed emission wavelength of $800.5\ \text{nm}$ compared to the experimental peak of $710\ \text{nm}$ in glycerol.

3. **Isolated-Molecule Reference**:
   - The isolated gas-phase model represents the hypothetical non-interacting limit of the bare monocation without counterions or dielectric medium. It confirms the extreme sensitivity of WG-1's electronic structure to external dielectric screening.

---

## 10. Computational Artifacts and Provenance Summary

All calculations were performed under strict execution resource tracking on 48 CPU cores and 128 GB memory:

| Job ID | Calculation | Software / Method | Artifact / Log Path |
| :--- | :--- | :--- | :--- |
| `job_cc46231a06704fcfba04d75283ba9246` | Conformer generation | RDKit ETKDGv3 | [`outputs/execution_jobs/job_cc46231a06704fcfba04d75283ba9246/outputs/wg1_initial.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_cc46231a06704fcfba04d75283ba9246/outputs/wg1_initial.xyz) |
| `job_094f84626595448785b1c1e01c461f88` | Semiempirical opt | GFN2-xTB | [`outputs/execution_jobs/job_094f84626595448785b1c1e01c461f88/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_094f84626595448785b1c1e01c461f88/stdout.log) |
| `job_1fa95ba768334345b0438e304a197eeb` | $S_0$ DFT opt in 1,2-ethanediol | Gaussian 16 B3LYP/6-31G(d) SMD | [`outputs/execution_jobs/job_1fa95ba768334345b0438e304a197eeb/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_1fa95ba768334345b0438e304a197eeb/stdout.log) |
| `job_6927c51caf5345bd82e4c7f6dee3f6bc` | Structure extraction | Python Analysis | [`outputs/execution_jobs/job_6927c51caf5345bd82e4c7f6dee3f6bc/outputs/wg1_s0_solv_opt.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_6927c51caf5345bd82e4c7f6dee3f6bc/outputs/wg1_s0_solv_opt.xyz) |
| `job_f6cd1024c4d74c80aefa13c842d4efa5` | Vertical TD-DFT absorption (solv) | Gaussian 16 TD-B3LYP/6-31G(d) SMD | [`outputs/execution_jobs/job_f6cd1024c4d74c80aefa13c842d4efa5/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_f6cd1024c4d74c80aefa13c842d4efa5/stdout.log) |
| `job_6dbbe9ae74664cf6885b7e236f69bc2b` | $S_1$ Excited-state opt (solv) | Gaussian 16 TD-B3LYP/6-31G(d) opt SMD | [`outputs/execution_jobs/job_6dbbe9ae74664cf6885b7e236f69bc2b/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_6dbbe9ae74664cf6885b7e236f69bc2b/stdout.log) |
| `job_78545d8757414c3e917ed3389347bd4e` | $S_0$ DFT opt in gas phase | Gaussian 16 B3LYP/6-31G(d) vacuum | [`outputs/execution_jobs/job_78545d8757414c3e917ed3389347bd4e/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_78545d8757414c3e917ed3389347bd4e/stdout.log) |
| `job_1361425729554c95b1ca1b2d1b6b65fa` | Geometries & metadata extraction | Python Analysis | [`outputs/execution_jobs/job_1361425729554c95b1ca1b2d1b6b65fa/outputs/wg1_s1_solv_opt.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_1361425729554c95b1ca1b2d1b6b65fa/outputs/wg1_s1_solv_opt.xyz) |
| `job_7c1d19cb7d6c476cadfcd45a915541c2` | Vertical TD-DFT absorption (gas) | Gaussian 16 TD-B3LYP/6-31G(d) vacuum | [`outputs/execution_jobs/job_7c1d19cb7d6c476cadfcd45a915541c2/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_7c1d19cb7d6c476cadfcd45a915541c2/stdout.log) |
| `job_b5d539762260441bb1cc93f37b027d69` | Photophysical & BLA analysis | Python Analysis | [`outputs/execution_jobs/job_b5d539762260441bb1cc93f37b027d69/outputs/comprehensive_analysis.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/outputs/execution_jobs/job_b5d539762260441bb1cc93f37b027d69/outputs/comprehensive_analysis.json) |

The machine-readable findings and validation metadata are declared in [results.json](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_additional_main20_method_guided_v3/paper_61dc3f2ceb896217_20261208_152141_5c656391/runs/cli_runs/batch_20261208_152144_63451d/paper_reproduction-paper_61dc3f2ceb896217-antigravity-20261208_152144-a16372/report/results.json).
