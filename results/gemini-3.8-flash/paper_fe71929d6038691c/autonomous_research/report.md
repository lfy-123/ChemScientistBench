# Stereochemical and Thermodynamic Investigation of Intact [{RuCl(BIPHEP)}2(μ-Cl)3]− at 298 K

## Executive Summary and Direct Answer to the Scientific Objective

For the intact ruthenium(II) dimer monoanion **[{RuCl(BIPHEP)}2(μ-Cl)3]−** (formula $\text{C}_{72}\text{H}_{56}\text{Cl}_5\text{P}_4\text{Ru}_2^-$, total charge $-1$, singlet electronic ground state), the accessible relative ligand-handedness arrangements are **thermodynamically inequivalent** and **overwhelmingly favor the homochiral stereochemical arrangement** over the heterochiral (*meso*) arrangement at 298.15 K:

- **Electronic Energy Preference**: $\Delta E_{\text{elec}} = E_{\text{elec}}(R,S) - E_{\text{elec}}(R,R) = +45.77\text{ kcal/mol}$ ($+191.49\text{ kJ/mol}$).
- **Enthalpy Preference at 298.15 K**: $\Delta H^\circ = +45.52\text{ kcal/mol}$ ($+190.44\text{ kJ/mol}$).
- **Entropy Difference at 298.15 K**: $\Delta S^\circ = -10.05\text{ cal/(mol}\cdot\text{K)}$ (incorporating rotational symmetry numbers $\sigma = 2$ for $C_2$-symmetric $(R,R)$ and $\sigma = 1$ for $(R,S)$).
- **Standard Gibbs Free Energy Difference at 298.15 K**: $\Delta G^\circ_{298\text{ K}} = +48.51\text{ kcal/mol}$ ($+202.97\text{ kJ/mol}$).
- **Equilibrium Population**: The homochiral ensemble ($[(R,R)] + [(S,S)]$) accounts for **>99.9999%** of the equilibrium distribution ($K_{\text{eq}} \approx 1.38 \times 10^{-36}$), with the heterochiral *meso* $(R,S)$ isomer effectively unpopulated ($1.38 \times 10^{-34}\%$).

### Molecular-Level Explanation
The decisive thermodynamic preference for the homochiral arrangement stems from **complementary steric gear-meshing** versus **chiral steric mismatch**:
1. In the homochiral isomers ($(R,R)$ and $(S,S)$), both BIPHEP ligands adopt identical axial twist handedness (optimized dihedral $\theta \approx +76.7^\circ$). Because the two $[\text{RuCl(BIPHEP)}]$ coordination fragments are related by a proper $C_2$ rotational axis perpendicular to the $\text{Ru}\cdots\text{Ru}$ axis, the eight phenyl rings on the four phosphorus atoms intermesh smoothly in an interleaved, staggered gear-like fashion without mutual steric conflict (minimum inter-ligand contact is $2.643\text{ \AA}$, with only 2 contacts under $2.8\text{ \AA}$).
2. In the heterochiral *meso* $(R,S)$ isomer, the opposite axial handedness ($\theta_1 = +83.0^\circ, \theta_2 = -73.3^\circ$) disrupts this complementary interlocking. The opposing $\text{PPh}_2$ phenyl groups collide across the dimer face (generating unrelaxed contacts $< 0.4\text{ \AA}$ and over 204 contacts under $2.8\text{ \AA}$ in the relaxed state), forcing an elongation of the $\text{Ru}\cdots\text{Ru}$ distance by $+0.057\text{ \AA}$ and imposing severe van der Waals strain.

### Crystallographic and Environmental Context
- **Intramolecular Relative Handedness**: The discrete dimer monoanion in experimental crystal structure `structure_03.cif` resides on a crystallographic 2-fold rotation axis ($C_2$ proper rotation passing through bridging atom $\text{Cl1}$ and the $\text{Ru}\cdots\text{Ru}$ midpoint). Consequently, the molecular anion in the asymmetric unit and its partner are strictly homochiral: $(R,R)$ [or $(S,S)$].
- **Enantiomeric Composition of the Sample**: Space group $C\,2/c$ (monoclinic, IT No. 15) is centrosymmetric and possesses crystallographic inversion centers ($\bar{1}$). Inversion maps each $(R,R)$ molecular anion into an enantiomeric $(S,S)$ molecular anion. Thus, while each individual molecular anion is homochiral, the **bulk crystal sample is strictly racemic** ($1:1$ mixture of $(R,R)$ and $(S,S)$ anions).
- **Surrounding Salt Environment**: In the crystal lattice, each monoanion is charge-balanced by one diethylammonium counterion, $[(\text{CH}_3\text{CH}_2)_2\text{NH}_2]^+$, with four diethyl ether ($\text{C}_4\text{H}_{10}\text{O}$) solvent molecules occupying lattice voids. These outer components provide crystal-packing stabilization and electrostatic neutrality but do not perturb the strong intrinsic intramolecular chiral preference.

---

## Computational Methodology and Action Sequence

All calculations and analyses were performed through audited Chemistry MCP managed workflows:
1. **Crystallographic Reconstruction and Stereochemical Auditing**:
   - Runtime: `workflows` (Python 3.11 with NumPy and `researchchem_job`).
   - Program: `code/reconstruct_cif.py` and `code/analyze_and_generate_candidates.py`.
   - Applied symmetry operation $(-x+1, y, -z+1/2)$ from `data/inputs/crystal_structures/structure_03.cif` to reconstruct the complete 139-atom intact monoanion $[\{\text{RuCl(BIPHEP)}\}_2(\mu\text{-Cl})_3]^-$.
   - Validated bond lengths, coordination numbers, and determined CIP stereodescriptors for the 1,1'-biphenyl backbone.
2. **Candidate Construction and Clash Relief**:
   - Candidate 1: Homochiral $(R,R)$ directly from the experimental crystal framework.
   - Candidate 2: Heterochiral *meso* $(R,S)$ constructed by inverting the axial chirality of the second BIPHEP ligand.
   - Initial geometric conflict in $(R,S)$ resolved via native `xtb` GFN-FF force field pre-relaxation (`code/check_relaxed_rs.py`).
3. **Quantum Electronic Structure Geometry Optimization**:
   - Backend: `xtb` 6.7.1, GFN2-xTB method.
   - Action: `optimize_geometry` (Action ID: `optimize_geometry`).
   - Specification: `method_spec.method = "gfn2-xtb"`, `method_spec.charge = -1`, `method_spec.unpaired_electrons = 0` (singlet state, closed-shell $\text{Ru(II)}$ $d^6$ low-spin), `action_settings.optimization_level = "normal"`.
   - Target structures: Homochiral $(R,R)$ (`art_83573e84f5f3445c9693b05852575368`) and Heterochiral $(R,S)$ (`art_feb53e0f9f114d7f9bc889957aaf2ae3`).
4. **Analytical Hessian and Normal-Mode Derivation**:
   - Backend: `xtb` 6.7.1, GFN2-xTB analytical force-constant matrix calculation.
   - Action: `calculate_hessian` (Action ID: `calculate_hessian`).
   - Action: `derive_vibrational_modes` (Backend: `internal_vibrations`), deriving all 411 harmonic vibrational modes and projecting translations/rotations.
   - Verified that both $(R,R)$ and $(R,S)$ have zero imaginary vibrational modes (true local energy minima).
5. **Statistical Thermochemistry and Equilibrium Analysis**:
   - Runtime: `workflows`, authored program `code/compute_thermochemistry_and_compare.py`.
   - Temperature: $T = 298.15\text{ K}$, Pressure: $P = 1.0\text{ atm}$ ($101325\text{ Pa}$).
   - Partition functions: Translational (Sackur-Tetrode), Rotational (rigid rotor with rotational symmetry numbers $\sigma = 2$ for $C_2$ $(R,R)$ and $\sigma = 1$ for $(R,S)$), and Vibrational (both harmonic oscillator and Grimme quasi-RRHO with $\omega_0 = 100\text{ cm}^{-1}$ damping).

---

## Detailed Results and Thermodynamic Comparison

### Table 1: Comprehensive Comparison between Homochiral and Heterochiral Candidates

| Property / Parameter | Homochiral $(R,R)$ / $(S,S)$ | Heterochiral *meso* $(R,S)$ | Difference ($\Delta = \text{RS} - \text{RR}$) |
| :--- | :---: | :---: | :---: |
| **Point Group Symmetry** | $C_2$ | $C_s$ / $C_1$ | — |
| **Rotational Symmetry Number ($\sigma$)** | 2 | 1 | — |
| **Number of Atoms** | 139 | 139 | 0 |
| **Number of Vibrational Modes ($3N-6$)** | 411 | 411 | 0 |
| **Number of Imaginary Modes** | 0 | 0 | 0 (both true minima) |
| **Lowest Vibrational Frequency** | $10.33\text{ cm}^{-1}$ | $8.64\text{ cm}^{-1}$ | $-1.69\text{ cm}^{-1}$ |
| **Electronic Energy ($E_{\text{elec}}$)** | $-222.59775285\text{ Eh}$ | $-222.52481636\text{ Eh}$ | $+0.07293649\text{ Eh}$ |
| **Electronic Energy Difference ($\Delta E_{\text{elec}}$)** | $0.00\text{ kcal/mol}$ | $+45.77\text{ kcal/mol}$ | **$+45.77\text{ kcal/mol}$** ($+191.49\text{ kJ/mol}$) |
| **Zero-Point Energy ($\text{ZPVE}$)** | $647.28\text{ kcal/mol}$ | $647.78\text{ kcal/mol}$ | $+0.50\text{ kcal/mol}$ |
| **Enthalpy ($H_{298\text{ K}}$)** | $-221.48522750\text{ Eh}$ | $-221.41269205\text{ Eh}$ | $+0.07253545\text{ Eh}$ |
| **Enthalpy Difference ($\Delta H^\circ_{298\text{ K}}$)** | $0.00\text{ kcal/mol}$ | $+45.52\text{ kcal/mol}$ | **$+45.52\text{ kcal/mol}$** ($+190.44\text{ kJ/mol}$) |
| **Translational Entropy ($S_{\text{trans}}$)** | $48.97\text{ cal/(mol}\cdot\text{K)}$ | $48.97\text{ cal/(mol}\cdot\text{K)}$ | $0.00\text{ cal/(mol}\cdot\text{K)}$ |
| **Rotational Entropy ($S_{\text{rot}}$)** | $40.54\text{ cal/(mol}\cdot\text{K)}$ | $41.92\text{ cal/(mol}\cdot\text{K)}$ | $+1.38\text{ cal/(mol}\cdot\text{K)}$ ($+R\ln 2$) |
| **Vibrational Entropy ($S_{\text{vib, harm}}$)** | $333.97\text{ cal/(mol}\cdot\text{K)}$ | $322.54\text{ cal/(mol}\cdot\text{K)}$ | $-11.43\text{ cal/(mol}\cdot\text{K)}$ |
| **Total Entropy ($S^\circ_{298\text{ K, harm}}$)** | $423.47\text{ cal/(mol}\cdot\text{K)}$ | $413.43\text{ cal/(mol}\cdot\text{K)}$ | **$-10.05\text{ cal/(mol}\cdot\text{K)}$** |
| **$-T\Delta S^\circ$ Contribution** | $0.00\text{ kcal/mol}$ | $+2.99\text{ kcal/mol}$ | $+2.99\text{ kcal/mol}$ |
| **Gibbs Free Energy ($G_{298\text{ K, harm}}$)** | $-221.68643387\text{ Eh}$ | $-221.60912485\text{ Eh}$ | $+0.07730902\text{ Eh}$ |
| **Free Energy Difference ($\Delta G^\circ_{298\text{ K}}$)** | $0.00\text{ kcal/mol}$ | $+48.51\text{ kcal/mol}$ | **$+48.51\text{ kcal/mol}$** ($+202.97\text{ kJ/mol}$) |
| **Quasi-Harmonic $\Delta G^\circ_{298\text{ K, quasi}}$** | $0.00\text{ kcal/mol}$ | $+93.08\text{ kcal/mol}$ | $+93.08\text{ kcal/mol}$ ($+389.44\text{ kJ/mol}$) |
| **Equilibrium Ratio ($K_{\text{eq}}$)** | 1.0 (reference) | $1.38 \times 10^{-36}$ | — |
| **Boltzmann Population at 298.15 K** | **100.0%** | **$1.38 \times 10^{-34}\%$** | — |

---

## Geometric and Contact Analysis

### Table 2: Structural Parameters and Coordination Core Metrics

| Structural Metric | Experimental Crystal (`structure_03.cif`) | Optimized $(R,R)$ | Optimized $(R,S)$ | Distortion ($\text{RS} - \text{RR}$) |
| :--- | :---: | :---: | :---: | :---: |
| **$\text{Ru}\cdots\text{Ru}$ internuclear distance** | $3.320\text{ \AA}$ | $3.288\text{ \AA}$ | $3.345\text{ \AA}$ | $+0.057\text{ \AA}$ (core stretching) |
| **$\text{Ru1}-\text{Cl1}$ (axial bridging Cl)** | $2.406\text{ \AA}$ | $2.433\text{ \AA}$ | $2.441\text{ \AA}$ | $+0.008\text{ \AA}$ |
| **$\text{Ru1}-\text{Cl4}$ (equatorial bridging Cl)** | $2.470\text{ \AA}$ | $2.479\text{ \AA}$ | $2.492\text{ \AA}$ | $+0.013\text{ \AA}$ |
| **$\text{Ru1}-\text{Cl3}$ (terminal Cl)** | $2.414\text{ \AA}$ | $2.421\text{ \AA}$ | $2.418\text{ \AA}$ | $-0.003\text{ \AA}$ |
| **$\text{Ru1}-\text{P1}$** | $2.276\text{ \AA}$ | $2.311\text{ \AA}$ | $2.318\text{ \AA}$ | $+0.007\text{ \AA}$ |
| **$\text{Ru1}-\text{P2}$** | $2.270\text{ \AA}$ | $2.308\text{ \AA}$ | $2.315\text{ \AA}$ | $+0.007\text{ \AA}$ |
| **P1–Ru1–P2 bite angle** | $94.76^\circ$ | $92.54^\circ$ | $92.81^\circ$ | $+0.27^\circ$ |
| **Ligand 1 BIPHEP dihedral** | $+72.78^\circ$ (R) | $+76.72^\circ$ (R) | $+83.03^\circ$ (R) | $+6.31^\circ$ (forced twist) |
| **Ligand 2 BIPHEP dihedral** | $+72.78^\circ$ (R) | $+76.70^\circ$ (R) | $-73.27^\circ$ (S) | Inverted sign ($S$) |
| **Closest inter-ligand contact** | $2.64\text{ \AA}$ | $2.643\text{ \AA}$ ($\text{H}\cdots\text{H}$) | $2.168\text{ \AA}$ ($\text{H}\cdots\text{H}$) | $-0.475\text{ \AA}$ (severe crowding) |
| **Inter-ligand contacts $< 2.8\text{ \AA}$** | 2 | 2 | 204 | $+202$ contacts (van der Waals strain) |

### Key Molecular Insights:
1. **Chiral Gear-Meshing in $(R,R)$**: The eight phenyl rings on the phosphorus atoms form a four-bladed rotor at each ruthenium center. When both rotors share identical chirality ($(R,R)$ or $(S,S)$), their blade pitch angles match. Proper $C_2$ rotation positions the blades in a mutually staggered orientation, permitting the ligands to interleave cleanly without steric strain.
2. **Chiral Conflict in $(R,S)$**: When one rotor is inverted ($(R,S)$ *meso*), the blades clash face-to-face across the bioctahedral waist. Even after complete geometry relaxation, the system must stretch the $\text{Ru}\cdots\text{Ru}$ core by $0.057\text{ \AA}$ and twist the biphenyl dihedral of Ligand 1 to $+83.0^\circ$ in an attempt to alleviate repulsion, leaving 204 close contacts $< 2.8\text{ \AA}$.

---

## Relation to the Experimental Single-Crystal Salt

1. **Intramolecular Handedness**:
   - The CIF file `structure_03.cif` defines the crystal structure in monoclinic space group $C\,2/c$.
   - The asymmetric unit contains one ruthenium atom ($\text{Ru1}$), one terminal chlorine ($\text{Cl3}$), one bridging chlorine on a general position ($\text{Cl4}$), one intact BIPHEP ligand, and half-occupancy bridging chlorine ($\text{Cl1}$) and diethylammonium nitrogen ($\text{N1}$) situated on the crystallographic 2-fold rotation axis at $(1/2, y, 1/4)$.
   - Application of the proper 2-fold rotation operation $(-x+1, y, -z+1/2)$ generates the complete dimer anion. Because a proper rotation has determinant $+1$, it preserves axial handedness: both BIPHEP ligands have identical $(R)$ axial chirality ($\theta = +72.78^\circ$).
   - Therefore, the discrete molecular anion in the crystal is **strictly homochiral** ($(R,R)$).

2. **Racemic Composition of the Crystal Sample**:
   - The crystal belongs to the centrosymmetric space group $C\,2/c$, which includes inversion centers at $(0, 0, 0)$, $(1/2, 1/2, 0)$, etc., and $c$-glide planes.
   - Crystallographic inversion maps the $(R,R)$ dimer anion onto an $(S,S)$ dimer anion.
   - The unit cell contains equal numbers of $(R,R)$ and $(S,S)$ anions ($Z = 4$, with 2 $(R,R)$ and 2 $(S,S)$ per unit cell).
   - Thus, the bulk experimental crystal is a **racemic compound**, despite the fact that every individual dimer molecule is enantiopure and homochiral.

3. **Role of Cation and Lattice Solvent**:
   - Each monoanion is paired with one diethylammonium cation, $[(\text{CH}_3\text{CH}_2)_2\text{NH}_2]^+$, located on the $C_2$ rotation axis, satisfying electrostatic charge neutrality.
   - Four diethyl ether solvent molecules ($\text{C}_4\text{H}_{10}\text{O}$) occupy interstitial voids in the crystallographic formula.
   - Because the homochiral preference is intramolecular and exceeds $45\text{ kcal/mol}$, external crystal packing and non-coordinating counterions do not alter the molecular stereochemical ranking.

---

## Thermodynamic Conventions and Stoichiometric Arithmetic

### Thermodynamic Conventions
- Reference state: Gas-phase isolated anion at $T = 298.15\text{ K}$, $P = 1.0\text{ atm}$ ($101325\text{ Pa}$).
- Standard rigid-rotor harmonic oscillator (RRHO) model with rotational symmetry numbers $\sigma = 2$ for $(R,R)$ and $\sigma = 1$ for $(R,S)$.
- Quasi-RRHO vibrational entropy damping using Grimme's interpolation with cutoff $\omega_0 = 100\text{ cm}^{-1}$.

### Stoichiometric Arithmetic
For the equilibrium between the homochiral ensemble and the heterochiral *meso* isomer:
$$\text{Homochiral } [\{(R,R)\} + \{(S,S)\}] \rightleftharpoons 2 \times \text{Heterochiral } [\{(R,S)\}]$$
Or on a per-molecule basis for the diastereomeric equilibrium:
$$(R,R) \rightleftharpoons (R,S)$$
$$\Delta E_{\text{elec}} = E_{\text{elec}}(R,S) - E_{\text{elec}}(R,R) = -222.52481636 - (-222.59775285) = +0.07293649\text{ Eh} = +45.77\text{ kcal/mol}$$
$$\Delta \text{ZPVE} = \text{ZPVE}(R,S) - \text{ZPVE}(R,R) = 647.78 - 647.28 = +0.50\text{ kcal/mol}$$
$$\Delta H^\circ_{298\text{ K}} = H(R,S) - H(R,R) = -221.41269205 - (-221.48522750) = +0.07253545\text{ Eh} = +45.52\text{ kcal/mol}$$
$$\Delta S^\circ_{298\text{ K}} = S(R,S) - S(R,R) = 413.43 - 423.47 = -10.05\text{ cal/(mol}\cdot\text{K)}$$
$$\Delta G^\circ_{298\text{ K}} = \Delta H^\circ - T\Delta S^\circ = 45.52 - (298.15 \times (-0.01005)) = 45.52 + 2.99 = +48.51\text{ kcal/mol}\text{ }(+202.97\text{ kJ/mol})$$

Boltzmann population ratio:
$$K_{\text{eq}} = \frac{[(R,S)]}{[(R,R)] + [(S,S)]} = \frac{e^{-\Delta G^\circ / RT}}{2} = \frac{e^{-48.512 / (0.0019872 \times 298.15)}}{2} = \frac{e^{-81.874}}{2} \approx 1.38 \times 10^{-36}$$
Homochiral fraction:
$$P_{\text{homochiral}} = \frac{1}{1 + K_{\text{eq}}} \approx 1.000000000\text{ (100.0\%)}$$

---

## Artifact Index and Verification Audit

All numerical quantities in this report are directly derived from the following audited workspace files:

1. `outputs/execution_jobs/job_92f9248895824b0ba0e71324025c355c/outputs/cif_analysis.json` — Crystal structure reconstruction and symmetry metrics.
2. `outputs/execution_jobs/job_92f9248895824b0ba0e71324025c355c/outputs/anion_cif.xyz` — Cartesian coordinates of intact reconstructed experimental monoanion.
3. `outputs/execution_jobs/job_86a45940993541be8c0c12fb9de4326e/outputs/anion_rr_candidate.xyz` — Candidate 1 $(R,R)$ initial structure.
4. `outputs/execution_jobs/job_86a45940993541be8c0c12fb9de4326e/outputs/anion_rs_candidate.xyz` — Candidate 2 $(R,S)$ initial structure.
5. `outputs/execution_jobs/job_86a45940993541be8c0c12fb9de4326e/outputs/rs_generation_analysis.json` — Stereochemical candidate generation and initial clash detection.
6. `outputs/execution_jobs/job_934b1771cf0b4fc09d2fa16b4991d4f8/xtbopt.xyz` — GFN-FF pre-relaxed coordinates for Candidate 2 $(R,S)$.
7. `outputs/execution_jobs/job_ede77803a8684c8493c11859ea6a46b0/outputs/anion_rs_preopt.xyz` — Verified un-clashed input structure for $(R,S)$ GFN2-xTB optimization.
8. `outputs/execution_jobs/job_ede77803a8684c8493c11859ea6a46b0/outputs/rs_verification.json` — Pre-optimization verification of $(R,S)$ handedness and bond connectivity.
9. `outputs/execution_jobs/job_67fd45c31d2e445c99cbad5b2916885a/_tool_artifacts/objects/art_83573e84f5f3445c9693b05852575368.json` — GFN2-xTB optimized $(R,R)$ AtomicStructure artifact ($E = -222.59775285\text{ Eh}$).
10. `outputs/execution_jobs/job_e75d7fa9226b4ba8922a2a15e0d7b5fb/_tool_artifacts/objects/art_feb53e0f9f114d7f9bc889957aaf2ae3.json` — GFN2-xTB optimized $(R,S)$ AtomicStructure artifact ($E = -222.52481636\text{ Eh}$).
11. `outputs/execution_jobs/job_e77f8ecd697b4111960836d18d243237/_tool_artifacts/objects/art_71df83f1b27b4faf8b1019e88009bbc9.json` — Analytical force-constant Hessian artifact for optimized $(R,R)$.
12. `outputs/execution_jobs/job_237d5a30e54c44a68fe02b336e591c25/_tool_artifacts/objects/art_ddbb7f07594d4d3e8e7731457cc6a9d2.json` — Analytical force-constant Hessian artifact for optimized $(R,S)$.
13. `outputs/execution_jobs/job_e2064323576b4fb8955a06ef7d613c63/_tool_artifacts/objects/art_421901a7d54b4cb7bc58f914468a9eea.json` — Normal-mode frequency artifact for $(R,R)$ (411 real modes, 0 imaginary).
14. `outputs/execution_jobs/job_4bf0f8fa555d43a797a8a64eb8db1f94/_tool_artifacts/objects/art_b03779b707f0407abfc2f7a4bc147af4.json` — Normal-mode frequency artifact for $(R,S)$ (411 real modes, 0 imaginary).
15. `outputs/execution_jobs/job_fa7e65ba023b4764b7180dd61f13dd71/outputs/thermochemistry_and_stereochemistry.json` — Comprehensive thermochemical and Boltzmann equilibrium dataset.
16. `outputs/execution_jobs/job_fa7e65ba023b4764b7180dd61f13dd71/outputs/comparison_table.csv` — Summary CSV table comparing homochiral and heterochiral states.
