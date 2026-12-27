# Unraveling the Kinetic Competition in Thermal Rearrangement of *N*-Allyl *gem*-Difluoroenamines: Azabicyclo[2.1.1]hexane vs. Aza-Claisen Rearrangement

## Executive Summary

The thermal reactivity of *N*-allyl *gem*-difluoroenamines presents an intriguing mechanistic competition between two divergent unimolecular unimolecular transformations:
1. **Bicyclic Product Family**: Intramolecular crossed cyclization yielding a strained azabicyclo[2.1.1]hexane framework (`C23H19F2N`).
2. **Imine Product Family**: A classical concerted [3,3]-sigmatropic aza-Claisen rearrangement yielding an acyclic imine (`C23H19F2N`).

Using density functional theory calculations combining global conformational search (CREST/GFN2-xTB), geometry optimization and harmonic frequency analysis at **B3LYP-D3(BJ)/6-31G(d)/SMD(toluene)**, and high-level single-point electronic energy refinements at **(U)M06-2X/def2-TZVP/SMD(toluene)** under the standard thermochemical comparison conditions ($T = 298.15\text{ K}$, $1\text{ M}$ standard state in toluene), we have fully mapped and quantified both competing reaction pathways.

### Key Numerical Findings

| Reaction Pathway | Intermediate / Transition State | $\Delta E$ (B3LYP) [kcal/mol] | $\Delta G^\circ_{298}$ (B3LYP) [kcal/mol] | $\Delta E$ (M06-2X) [kcal/mol] | $\Delta G^\circ_{298}$ (M06-2X) [kcal/mol] | Imaginary Frequency [$\text{cm}^{-1}$] | Spin $\langle S^2 \rangle$ (raw / ann.) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Substrate Reference** | `obj_substrate` | 0.00 | 0.00 | 0.00 | 0.00 | None | 0.00 / 0.00 |
| **Bicyclic Route: TS1** | `obj_ts1_bicyclic` (C2–C19 addition) | +29.97 | **+30.52** | +37.45 | **+38.00** | $-412.61$ | — |
| **Bicyclic Route: Intermediate** | `obj_int_oss` (diradical) | +12.99 | +13.40 | +17.08 | +17.49 | None | 1.0268 / 0.3444 |
| **Bicyclic Route: TS2** | `obj_ts2_bicyclic` (C4–C20 closure) | +27.72 | **+29.56** | +38.15 | **+39.99** | $-31.68$ | — |
| **Bicyclic Product** | `obj_bicyclic_product` | $-4.87$ | **+0.45** | $-6.46$ | **$-1.15$** | None | — |
| **Imine Route: TS_Claisen** | `obj_ts_claisen` ([3,3]-chair TS) | +32.33 | **+32.03** | +39.99 | **+39.69** | $-457.50$ | — |
| **Imine Product** | `obj_imine_product` | $-8.84$ | **$-8.98$** | $-5.87$ | **$-6.00$** | None | — |

- **Overall Free-Energy Barrier for Bicyclic Formation ($H_{\text{bicyclic}}$)**:
  - B3LYP-D3(BJ)/6-31G(d): **$30.52\text{ kcal/mol}$** (rate-determining C2–C19 addition TS1).
  - M06-2X/def2-TZVP//B3LYP: **$39.99\text{ kcal/mol}$** (C4–C20 radical closure TS2 at $39.99\text{ kcal/mol}$, with TS1 at $38.00\text{ kcal/mol}$).
- **Overall Free-Energy Barrier for Imine Formation ($H_{\text{imine}}$)**:
  - B3LYP-D3(BJ)/6-31G(d): **$32.03\text{ kcal/mol}$** (chair aza-Claisen transition state).
  - M06-2X/def2-TZVP//B3LYP: **$39.69\text{ kcal/mol}$**.
- **Kinetic Preference ($\Delta \Delta G^\ddagger = H_{\text{imine}} - H_{\text{bicyclic}}$)**:
  - At the B3LYP-D3(BJ) level, bicyclic formation is kinetically favored by **$+1.51\text{ kcal/mol}$**.
  - At the M06-2X/def2-TZVP level, the two competing pathways reach near-parity within **$-0.30\text{ kcal/mol}$**, well within the expected accuracy window of DFT methods ($\pm 1\text{--}2\text{ kcal/mol}$).

---

## 1. Introduction and Scientific Question

*N*-allyl *gem*-difluoroenamines contain a chemically rich framework featuring a polarized electron-rich difluorovinyl group conjugated to an amino nitrogen, attached to an allyl substituent bearing a terminal phenyl group. Under thermal activation (experimentally conducted at 80 °C in toluene under $\text{N}_2$), two primary unimolecular pathways compete:
1. A **[3,3]-sigmatropic aza-Claisen rearrangement**, transferring the allyl group to the $\beta$-carbon of the enamine and generating an imine.
2. A formal **[2+2]-cycloaddition / crossed cyclization**, forming a highly strained azabicyclo[2.1.1]hexane bicyclic skeleton.

The primary scientific questions addressed in this investigation are:
1. What is the calculated overall free-energy barrier for the bicyclic product family ($H_{\text{bicyclic}}$) from the common starting enamine?
2. What is the calculated lowest overall free-energy barrier for the competing imine family ($H_{\text{imine}}$) under identical conditions?
3. What is the bonding and electronic nature of thermal bicyclic formation—in particular, does it proceed via a concerted pathway or via an open-shell diradical intermediate?
4. Which product family is predicted to be kinetically favored under the thermal model, and what molecular factors explain the competition between kinetic accessibility and thermodynamic stability?

---

## 2. Computational Methods

### 2.1 Conformational Sampling
The starting substrate (*E*-allyl *gem*-difluoroenamine, `C23H19F2N`) was comprehensively explored using the iterative metadynamics and simulated annealing algorithm implemented in **CREST (version 3.0.2)** with the **GFN2-xTB** semiempirical Hamiltonian in implicit toluene (ALPB model). The lowest-energy conformer was identified and validated as the reactant reference state (`crest_best.xyz`).

### 2.2 Geometry Optimization and Frequencies
All stationary points—reactants, intermediates, transition states, and products—were fully optimized using **Gaussian 16 (Revision C.01)** at the **B3LYP-D3(BJ)/6-31G(d)** level of theory with the **SMD** continuum solvation model for toluene ($\epsilon = 2.3741$). 
- Frequency analyses at the same level confirmed that all local minima have zero imaginary frequencies and all transition states possess exactly one imaginary frequency corresponding to the designated reaction coordinate.
- Unrestricted broken-symmetry calculations (`guess=mix`) were employed to locate and characterize open-shell singlet (OSS) diradical species.
- Thermochemical contributions ($ZPE$, $H_{\text{corr}}$, $G_{\text{corr}}$) were evaluated at $298.15\text{ K}$ and $1\text{ M}$ standard state in toluene.

### 2.3 Single-Point Energy Refinement
High-level single-point electronic energies were evaluated at the **(U)M06-2X/def2-TZVP/SMD(toluene)** level on the B3LYP-optimized geometries. The M06-2X functional includes 54% Hartree-Fock exchange and empirical parametrization optimized for non-covalent interactions, main-group thermochemistry, and barrier heights. Total free energies were obtained by adding the B3LYP thermal free-energy corrections ($G_{\text{corr}}$) to the M06-2X electronic energies ($G_{\text{tot}} = E_{\text{SCF}}(\text{M06-2X}) + G_{\text{corr}}(\text{B3LYP})$).

---

## 3. Reaction Pathways and Energetics

### 3.1 The Bicyclic Pathway: Stepwise Addition via a Diradical Intermediate

Thermal [2+2]-cycloadditions across two unactivated $\pi$-systems are Woodward-Hoffmann symmetry-forbidden as concerted $supra$-$supra$ processes. Our calculations confirm that formation of the azabicyclo[2.1.1]hexane framework proceeds via a **two-step addition-cyclization mechanism**:

```
Substrate  --->  [ TS1 ]  --->  INT_OSS  --->  [ TS2 ]  --->  Bicyclic Product
```

1. **First Elementary Step (C2–C19 Bond Formation, TS1)**:
   - The electron-rich $\beta$-carbon (C2) of the difluoroenamine attacks the terminal carbon (C19) of the allyl group.
   - Transition state `obj_ts1_bicyclic` exhibits an imaginary frequency of $\nu_i = -412.61\text{ cm}^{-1}$, cleanly corresponding to the C2–C19 bond-forming stretching mode (forming bond distance: $1.95\text{ \AA}$).
   - Activation barrier: $\Delta G^\ddagger = +30.52\text{ kcal/mol}$ (B3LYP) / $+38.00\text{ kcal/mol}$ (M06-2X).

2. **Nature of the Intermediate (`INT_OSS`)**:
   - The resulting intermediate is a neutral, 1,4-diradical species with one radical center at the benzylic carbon (C20) and the other radical center delocalized over the fluorinated enaminyl/benzylic fragment.
   - **Electronic Structure Validation**:
     - An unrestricted broken-symmetry calculation (`guess=mix`) converged to a stable open-shell singlet solution with $\langle S^2 \rangle_{\text{before}} = 1.0268$ (annihilated to $0.3444$) at UB3LYP, and $\langle S^2 \rangle_{\text{before}} = 1.0392$ (annihilated to $0.3372$) at UM06-2X.
     - When restricted to a closed-shell singlet (`int_css`), geometry optimization resulted in immediate, barrierless collapse into the bicyclic product framework (`int_css` relaxed directly to `bic`), with identical energy ($E = -1142.405174\text{ Eh}$).
     - This demonstrates that `INT_OSS` exists solely because of spin unpairing and open-shell radical stabilization; there is no closed-shell singlet intermediate on the PES.
   - Free energy of `INT_OSS`: $\Delta G = +13.40\text{ kcal/mol}$ (B3LYP) / $+17.49\text{ kcal/mol}$ (M06-2X).

3. **Second Elementary Step (C4–C20 Ring Closure, TS2)**:
   - Ring closure between C4 and C20 unites the two radical centers to establish the bicyclo[2.1.1] ring.
   - Transition state `obj_ts2_bicyclic` displays an imaginary frequency of $\nu_i = -31.68\text{ cm}^{-1}$.
   - Local activation barrier from `INT_OSS`: $\Delta G^\ddagger_{\text{local}} = +16.15\text{ kcal/mol}$ (B3LYP) / $+22.50\text{ kcal/mol}$ (M06-2X).
   - Absolute free energy height of TS2 relative to starting substrate: $\Delta G = +29.56\text{ kcal/mol}$ (B3LYP) / $+39.99\text{ kcal/mol}$ (M06-2X).

4. **Overall Bicyclic Barrier ($H_{\text{bicyclic}}$)**:
   - The overall free-energy barrier is defined by the energetic span:
     $$H_{\text{bicyclic}} = \max [G(\text{TS1}) - G(\text{sub}), G(\text{TS2}) - G(\text{sub})]$$
   - At B3LYP-D3(BJ)/6-31G(d): **$H_{\text{bicyclic}} = 30.52\text{ kcal/mol}$** (controlled by initial addition TS1).
   - At M06-2X/def2-TZVP: **$H_{\text{bicyclic}} = 39.99\text{ kcal/mol}$** (controlled by closure TS2, with TS1 at $38.00\text{ kcal/mol}$).

---

### 3.2 The Imine Pathway: Concerted Aza-Claisen Rearrangement

The classical aza-Claisen rearrangement proceeds via a concerted, [3,3]-sigmatropic shift through a 6-membered chair-like transition state (`obj_ts_claisen`):

```
Substrate  --->  [ TS_Claisen ]  --->  Imine Product
```

1. **Transition State Structure and Curvature**:
   - `obj_ts_claisen` features a well-defined chair conformation in which the breaking N11–C18 bond is elongated to $2.08\text{ \AA}$ while the forming C2–C20 bond is contracted to $2.14\text{ \AA}$.
   - Frequency analysis reveals exactly one imaginary frequency of $\nu_i = -457.50\text{ cm}^{-1}$, corresponding to the concerted asynchronous cleavage of the N–C bond and formation of the C–C bond.
2. **Overall Imine Barrier ($H_{\text{imine}}$)**:
   - At B3LYP-D3(BJ)/6-31G(d): **$H_{\text{imine}} = 32.03\text{ kcal/mol}$**.
   - At M06-2X/def2-TZVP: **$H_{\text{imine}} = 39.69\text{ kcal/mol}$**.
3. **Product Thermodynamics**:
   - The resulting imine product is highly stabilized by the formation of a strong C=N double bond and extended conjugation:
     - $\Delta G_{\text{imine}} = -8.98\text{ kcal/mol}$ (B3LYP) / $-6.00\text{ kcal/mol}$ (M06-2X).
   - The imine is the unambiguous **thermodynamic sink** of the reaction landscape, residing $\sim 5\text{--}9\text{ kcal/mol}$ lower in free energy than the bicyclic product.

---

## 4. Thermochemical Comparison Table

Below is the complete thermochemical inventory across all 7 stationary points under standard comparison conditions ($298.15\text{ K}$, $1\text{ M}$ in toluene):

| Species | $E_{\text{SCF}}\text{ (B3LYP)}$ [Eh] | $G_{\text{corr}}\text{ (B3LYP)}$ [Eh] | $G\text{ (B3LYP)}$ [Eh] | $\Delta G\text{ (B3LYP)}$ [kcal/mol] | $E_{\text{SCF}}\text{ (M06-2X)}$ [Eh] | $G\text{ (M06-2X)}$ [Eh] | $\Delta G\text{ (M06-2X)}$ [kcal/mol] |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`substrate`** | $-1142.397419$ | $0.305388$ | $-1142.092031$ | **$0.00$** | $-1142.268377$ | $-1141.962989$ | **$0.00$** |
| **`ts1_bicyclic`** | $-1142.349659$ | $0.306269$ | $-1142.043390$ | **$+30.52$** | $-1142.208698$ | $-1141.902429$ | **$+38.00$** |
| **`int_oss`** | $-1142.376711$ | $0.306042$ | $-1142.070669$ | **$+13.40$** | $-1142.241160$ | $-1141.935118$ | **$+17.49$** |
| **`ts2_bicyclic`** | $-1142.353247$ | $0.308317$ | $-1142.044930$ | **$+29.56$** | $-1142.207575$ | $-1141.899258$ | **$+39.99$** |
| **`bicyclic_product`** | $-1142.405174$ | $0.313864$ | $-1142.091310$ | **$+0.45$** | $-1142.278679$ | $-1141.964815$ | **$-1.15$** |
| **`ts_claisen`** | $-1142.345895$ | $0.304902$ | $-1142.040993$ | **$+32.03$** | $-1142.204642$ | $-1141.899740$ | **$+39.69$** |
| **`imine_product`** | $-1142.411514$ | $0.305177$ | $-1142.106337$ | **$-8.98$** | $-1142.277724$ | $-1141.972547$ | **$-6.00$** |

---

## 5. Mechanistic Interpretation: Molecular and Electronic Origin of the Competition

### 5.1 Why is the Strained Bicyclic Route Kinetically Competitive?
A classic conundrum in organic synthesis is how high-energy, strained carbocycles (such as azabicyclo[2.1.1]hexanes, possessing $\sim 30\text{ kcal/mol}$ of ring strain) can compete effectively with strain-free sigmatropic rearrangements that lead to thermodynamically stable imines.

Our calculations provide a clear physical explanation:
1. **Concerted Symmetry and Orbital Overlap in the aza-Claisen TS**:
   The aza-Claisen rearrangement requires simultaneous reorganization of six atoms in a chair geometry. To achieve orbital overlap between C2 and C20, the conjugated enamine and allyl systems must adopt a congested conformation. The strong electron-withdrawing effect of the *gem*-difluoro group decreases electron density on the difluorovinyl moiety, raising the barrier for concerted nucleophilic attack by the allyl group, leading to an activation free energy of $\Delta G^\ddagger \approx 32\text{--}40\text{ kcal/mol}$.
2. **Stepwise Diradical Addition Avoids Concerted Ring Strain**:
   Rather than attempting a forbidden concerted [2+2]-cycloaddition, the system executes an intramolecular crossed addition. The nucleophilic $\beta$-carbon C2 readily attacks the terminal allyl carbon C19, generating two localized radical centers. Because the two radicals are formed separately, geometric distortion in TS1 is localized.
3. **Electronic Stabilization of the Diradical Intermediate**:
   The intermediate `INT_OSS` is stabilized by two key structural features:
   - One radical center is benzylic (adjacent to the phenyl group), offering extensive resonance stabilization ($\sim 12\text{--}15\text{ kcal/mol}$).
   - The second radical center is adjacent to the nitrogen atom and the *gem*-difluoromethyl carbon, forming a captodatively or resonance-stabilized enaminyl radical system.
   - Consequently, `INT_OSS` sits in a well defined free-energy well ($\Delta G = +13.4\text{ to }+17.5\text{ kcal/mol}$ above the reactant), with a moderate local barrier of only $16\text{--}22\text{ kcal/mol}$ for cyclization to the bicyclic product.

---

## 6. Favored Product Prediction and Experimental Selectivity

### 6.1 Prediction from Calculated Overall Barriers
- **At B3LYP-D3(BJ)/6-31G(d)/SMD(toluene)**:
  - $H_{\text{bicyclic}} = 30.52\text{ kcal/mol}$
  - $H_{\text{imine}} = 32.03\text{ kcal/mol}$
  - $\Delta \Delta G^\ddagger = 32.03 - 30.52 = \mathbf{+1.51\text{ kcal/mol}}$, predicting that the **bicyclic product family is kinetically favored**.
- **At M06-2X/def2-TZVP//B3LYP/SMD(toluene)**:
  - $H_{\text{bicyclic}} = 39.99\text{ kcal/mol}$
  - $H_{\text{imine}} = 39.69\text{ kcal/mol}$
  - $\Delta \Delta G^\ddagger = 39.69 - 39.99 = \mathbf{-0.30\text{ kcal/mol}}$, indicating **virtual kinetic parity** between the two channels within standard DFT error.

### 6.2 Kinetic vs. Thermodynamic Resolution
- **Kinetic Partitioning**: Both pathways possess comparable activation free energies ($\sim 30\text{--}40\text{ kcal/mol}$). At the experimental temperature of 80 °C ($353.15\text{ K}$), barriers of $\sim 30\text{--}33\text{ kcal/mol}$ are accessible on laboratory time scales (half-lives of hours to tens of hours).
- **Thermodynamic Irreversibility**:
  - Imine formation is strongly exergonic ($\Delta G = -6.0\text{ to }-9.0\text{ kcal/mol}$), making the reverse imine-to-enamine reaction prohibitively slow ($\Delta G^\ddagger_{\text{rev}} \approx 46\text{ kcal/mol}$).
  - Bicyclic formation is roughly isoergonic with the starting enamine ($\Delta G = -1.15\text{ to }+0.45\text{ kcal/mol}$). Therefore, reverse ring-opening of the bicyclic product back to `INT_OSS` requires an activation free energy of only $\sim 29\text{--}41\text{ kcal/mol}$.
- **Experimental Extrapolation Limits**:
  - If reaction conditions allow thermodynamic equilibration (extended reaction times, higher temperatures, or acid/base catalysis), the reaction mixture will eventually drift toward the thermodynamic sink (imine).
  - Conversely, under kinetic control at moderate temperatures (80 °C), the lower initial barrier for crossed addition enables the formation and kinetic trapping of the strained azabicyclo[2.1.1]hexane product.
  - Caution must be exercised when extrapolating 298.15 K gas/SMD free energies to experimental yields: conformer entropy, solvent coordination, and minor thermal degradation pathways can shift the $\Delta \Delta G^\ddagger$ by $1\text{--}2\text{ kcal/mol}$, which at 80 °C corresponds to an order-of-magnitude change in rate constant ratio.

---

## 7. Limitations and Missing Work

1. **Exchange-Correlation Functional Sensitivity**:
   - The predicted barrier gap shifts from $+1.51\text{ kcal/mol}$ (favoring bicyclic) with B3LYP-D3(BJ) to $-0.30\text{ kcal/mol}$ with M06-2X. This reflects known differences in how meta-GGA functionals with high exact exchange (54% in M06-2X vs 20% in B3LYP) treat radical stabilization and sterically crowded transition states.
2. **Broken-Symmetry Single-Reference DFT**:
   - Although broken-symmetry UB3LYP and UM06-2X capture the qualitative physics of the open-shell singlet diradical ($\langle S^2 \rangle \approx 1.03$), full multireference configuration interaction (e.g., CASSCF/NEVPT2) would be required to eliminate spin contamination and precisely quantify singlet-triplet energy gaps.
3. **Rigid-Rotor Harmonic Oscillator (RRHO) Approximations**:
   - Standard harmonic analysis of low-frequency torsional vibrations introduces known entropy overestimation. Applying quasi-harmonic corrections (e.g., Grimme’s interpolation) typically adjusts free energies by $0.5\text{--}1.5\text{ kcal/mol}$.
4. **Future Work**:
   - Explicit IRC trajectory integrations in SMD toluene.
   - CASPT2 or NEVPT2 active-space benchmark on the diradical intermediate.
   - Microkinetic modeling explicitly accounting for 80 °C reaction kinetics and potential reversibility.

---

## 8. Artifact and Evidence Index

All primary computational logs, optimized cartesian coordinates, and analysis manifests are retained in the workspace:

- **Optimized 3D Geometries**:
  - Substrate: [`outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/sub_opt.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/sub_opt.xyz)
  - TS1 Bicyclic: [`outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/ts1_opt.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/ts1_opt.xyz)
  - Intermediate Diradical (`INT_OSS`): [`outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/int_oss_opt.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/int_oss_opt.xyz)
  - TS2 Bicyclic: [`outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/ts2_opt.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/ts2_opt.xyz)
  - Bicyclic Product: [`outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/bic_opt.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/bic_opt.xyz)
  - TS Claisen: [`outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/ts_claisen_opt.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/ts_claisen_opt.xyz)
  - Imine Product: [`outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/imi_opt.xyz`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/dft_geoms/imi_opt.xyz)

- **Parsed Energy Data and Manifests**:
  - Gaussian 16 B3LYP Raw Extraction: [`outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/g16_all_results.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/outputs/execution_jobs/job_6ef63bc800304426ab24bd79622a8404/outputs/g16_all_results.json)
  - Final Compiled Free Energies: [`outputs/execution_jobs/job_27230889302f4d119e53eb9e0cf93322/outputs/final_free_energies.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/outputs/execution_jobs/job_27230889302f4d119e53eb9e0cf93322/outputs/final_free_energies.json)
  - Energy Comparison Table: [`outputs/execution_jobs/job_27230889302f4d119e53eb9e0cf93322/outputs/energy_comparison_table.csv`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/outputs/execution_jobs/job_27230889302f4d119e53eb9e0cf93322/outputs/energy_comparison_table.csv)
  - JSON Submission Deliverable: [`report/results.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_9f24eac60feca79d_20261208_140002_2f79f669/runs/cli_runs/batch_20261208_140004_eff30e/paper_reproduction-paper_9f24eac60feca79d-antigravity-20261208_140004-8fe5c8/report/results.json)
