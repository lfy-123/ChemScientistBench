# Molecular and Electronic Accounts of Probe P's Distinct Multi-Channel Optical Responses to Bisulfite, Hydrogen Peroxide, and Viscosity

## Abstract

Fluorescent probe **P** exhibits distinct multi-channel optical responses in solution: addition of bisulfite enhances a **green** fluorescence channel, hydrogen peroxide enhances an **orange** channel, and increasing solvent viscosity enhances a **red** channel. Here, we investigate the underlying molecular chemical and electronic mechanisms using quantum chemical calculations (GFN2-xTB geometry optimizations and TDA-DFT/B3LYP/def2-SVP excited-state calculations with CPCM implicit solvation) combined with Gaussian-broadened absorption envelope analysis across the specified 400–750 nm visible window. 

We find that:
1. **Bisulfite Response (Green Channel)**: Bisulfite ($HSO_3^-$) undergoes nucleophilic conjugate addition across the linker $C34=C35$ double bond, preferentially forming the $C35$-sulfonate adduct (thermodynamically favored by 4.45 kcal/mol over the $C34$ regioisomer). This addition converts the double bond into a saturated $C-C$ single bond, completely interrupting $\pi$-conjugation between the triphenylamine (TPA)-pyran donor core and the quinolinium acceptor. The lowest excited state $S_1$ (694.9 nm) is a dark inter-fragment charge-transfer transition ($f = 0.010$), whereas the bright principal visible absorption band shifts strongly hypsochromically to **408.5 nm** ($S_3$, $f = 0.879$), corresponding to local $\pi \to \pi^*$ excitation of the donor core and leading to **green** fluorescence.
2. **Hydrogen Peroxide Response (Orange Channel)**: $H_2O_2$ oxidizes the aryl-pinacol boronate ($-B(pin)$) on the quinolinium $N$-benzyl substituent to a phenol/phenoxide, which undergoes spontaneous 1,6-elimination to expel $p$-quinone methide and release the neutral quinoline fluorophore (formal charge 0). De-quaternization significantly weakens the electron-withdrawing capability of the terminal heteroaromatic ring while leaving the conjugated $C=C$ linker intact. This shifts the principal visible absorption band to an intermediate position at **504.0 nm** ($S_1$ at 504.6 nm, $f = 0.982$), producing **orange** fluorescence.
3. **Viscosity Response (Red Channel)**: The intact probe **P** cation incorporates rotatable connections, predominantly the $C4-C15$ bond linking the electron-rich TPA donor to the tricyclic pyran-fused core. In the coplanar ground state, probe **P** features an intense visible absorption band at **537.9 nm** ($S_2$, $f = 1.048$) and an emissive $S_1$ charge-transfer band at **696.9 nm** ($f = 0.405$), which defines the **red** emission channel. In low-viscosity solutions, rapid excited-state torsional relaxation occurs around the rotor bond to populate an orthogonal (90°) twisted intramolecular charge transfer (TICT) geometry where $f(S_1)$ collapses by more than **13,100-fold** to $3.09 \times 10^{-5}$ (a dark non-emissive state), quenching fluorescence. High viscosity physically impedes this internal rotation through hydrodynamic friction, maintaining the probe in its emissive coplanar conformation and restoring strong **red** fluorescence.
4. **Scope of Common Explanation**: A unified framework applies across all three stimuli in that each modulates the Intramolecular Charge Transfer (ICT) manifold between the donor and acceptor. However, a single common mechanism does not apply across all three: the chemical responses involve permanent covalent alterations (conjugation cleavage for bisulfite vs. acceptor de-quaternization for peroxide), whereas the viscosity response is purely conformational (physical restriction of non-radiative torsional relaxation in the intact probe).

---

## 1. System, Chemical States, and Computational Methodology

### 1.1 Chemical Identity and Bookkeeping

Probe **P** is defined in `data/system.json` and `data/molecules.json` as a singly charged, $N$-benzylated 4-substituted quinolinium dye with a bromide counterion ($[Br^-]$):
- **Formula**: $C_{55}H_{50}BBrN_2O_3$ (net neutral salt; cation is $C_{55}H_{50}BN_2O_3^+$)
- **Donor**: Triphenylamine (TPA) bonded at $C4$ ($A4$) of the fused benzene ring.
- **Conjugated Core**: Tricyclic pyran-cyclohexenyl fused system ($A1–A14$).
- **Linker**: Trans-$E$ vinylene bridge (atoms $C34=C35$).
- **Acceptor**: $N$-benzylated quinolinium carrying a 4-pinacolatoborylbenzyl substituent.

In polar solution (50% DMSO in pH 7.4 PBS buffer), the bromide counterion is fully dissociated and screened by the high-dielectric solvent ($\varepsilon_{DMSO} = 46.7, \varepsilon_{H_2O} = 78.4$). Thus, the responsive species were modeled as isolated molecular entities with explicit charge and multiplicity states in dielectric continuum solvent.

### 1.2 Candidate Chemical Transformation Pathways

1. **Bisulfite Addition**:
   Addition of bisulfite ($HSO_3^-$) to the $+1$ probe cation results in a net-neutral adduct:
   $$\text{Probe}^+ (C_{55}H_{50}BN_2O_3^+) + HSO_3^- \longrightarrow \text{Adduct}^0 (C_{55}H_{51}BN_2O_6S)$$
   Two regioisomeric addition products across the $C34=C35$ double bond were explicitly modeled:
   - **Regioisomer A ($C34$-adduct)**: Sulfonate $-SO_3^-$ attached to $C34$, proton $H$ transferred to $C35$.
   - **Regioisomer B ($C35$-adduct)**: Proton $H$ attached to $C34$, sulfonate $-SO_3^-$ attached to $C35$.

2. **Peroxide Oxidation and 1,6-Elimination**:
   Hydrogen peroxide oxidizes the neutral cyclic pinacol boronate ester ($-B(pin)$) to a phenol:
   $$\text{Probe}^+ - B(pin) + H_2O_2 \longrightarrow \text{Phenol}^+ - OH + B(OH)(pin)$$
   At physiological pH (7.4), the phenol is in equilibrium with its phenoxide base:
   $$\text{Phenol}^+ - OH \rightleftharpoons \text{Phenoxide}^0 - O^- + H^+$$
   The electron-rich phenoxide triggers a spontaneous 1,6-elimination through the benzyl spacer:
   $$\text{Phenoxide}^0 - O^- \longrightarrow \text{Released Quinoline}^0 (C_{42}H_{32}N_2O) + \text{Quinone Methide}^0 (C_7H_6O)$$
   The released neutral quinoline chromophore retains the full $TPA-\text{core}-CH=CH-\text{quinoline}$ conjugated backbone with a neutral quinoline ring nitrogen ($:N$, formal charge 0).

3. **Viscosity Response (Torsional Rotor)**:
   The intact probe cation possesses rotatable single bonds, notably the $C4-C15$ bond connecting the TPA donor to the tricyclic core. Torsional contrast was investigated by comparing the energy-minimized coplanar geometry with an orthogonal 90°-twisted conformation.

### 1.3 Computational Workflow

- **Conformer Generation**: RDKit ETKDGv3 in managed analysis runtime `core` (`code/prepare_candidates.py`).
- **Geometry Optimization**: Predefined action `optimize_geometry` with software backend `xtb` (GFN2-xTB level, normal convergence, gas phase).
- **Vertical Electronic Excitations**: Predefined action `calculate_excited_states` with software backend `orca` (ORCA 6.1.1):
  - Method: TDA-DFT (Tamm-Dancoff approximation)
  - Functional: B3LYP
  - Basis set: def2-SVP
  - Solvation: CPCM with solvent DMSO
  - Manifold: 10 singlet roots per species
- **Spectral Broadening and Envelope Analysis**: Unified Gaussian broadening envelope:
  $$I(E) = \sum_k f_k \exp\left( -\frac{(E - E_k)^2}{2\sigma^2} \right)$$
  with declared $FWHM = 0.3\text{ eV}$ ($\sigma = 0.1274\text{ eV}$) over the 1.4–4.0 eV energy grid using `derive_uv_vis_spectrum` and managed script `code/analyze_photophysics.py`.

---

## 2. Calculated Photophysical Results and Visible Comparison

The specified visible comparison window is **400–750 nm** (1.653–3.100 eV). Table 1 summarizes the computed principal absorption bands, envelope maxima, and lowest excited states across the six investigated systems.

### Table 1: Computed Visible Absorption Bands and $S_1$ Characteristics (TDA-B3LYP/def2-SVP/CPCM(DMSO))

| Chemical Species | Formal Charge | Main Visible Band $\lambda_{\text{max}}$ (nm) | Main Visible Band $E_{\text{max}}$ (eV) | Envelope Max Intensity | $S_1$ $\lambda$ (nm) | $S_1$ $E$ (eV) | $S_1$ Strength $f$ | Visible States ($N_{\text{vis}}$) | Observed Optical Channel |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Intact Probe P Cation** | +1 | **537.9** | 2.305 | 1.048 | 696.9 | 1.779 | 0.405 | 3 | **Red Channel** |
| **Released Neutral Quinoline** | 0 | **504.0** | 2.460 | 0.990 | 504.6 | 2.457 | 0.982 | 2 | **Orange Channel** |
| **Bisulfite Adduct ($C35$)** | 0 | **408.5** | 3.035 | 0.881 | 694.9 | 1.784 | 0.010 | 3 | **Green Channel** |
| **Bisulfite Adduct ($C34$)** | 0 | **409.9** | 3.025 | 1.073 | 421.3 | 2.943 | 0.251 | 2 | **Green Channel** |
| **Probe P Cation (Twisted 90°)**| +1 | **542.6** | 2.285 | 1.007 | 674.5 | 1.838 | $3.09 \times 10^{-5}$ | 2 | **Dark (Viscosity Rotor)** |
| **Phenoxide Intermediate** | 0 | **527.6** | 2.350 | 1.168 | 1280.1 | 0.969 | 0.074 | 8 | Transient NIR intermediate |

---

## 3. Detailed Molecular and Electronic Accounts

### 3.1 Intact Probe P and the Viscosity Response (Red Channel)

1. **Electronic Structure and Visible Spectrum**:
   In its coplanar ground state, probe **P** possesses a low-energy $S_1$ state at **696.9 nm** ($1.779\text{ eV}$) with significant oscillator strength ($f = 0.405$). The $S_1$ transition is dominated ($94.5\%$) by the $HOMO \to LUMO$ ($210a \to 211a$) orbital promotion. 
   - $HOMO$ ($210a$) is localized on the electron-rich triphenylamine (TPA) moiety and the electron-rich pyran-cyclohexenyl fused core.
   - $LUMO$ ($211a$) is strongly localized on the electron-deficient quaternary quinolinium ring and the adjacent vinylene linker.
   The state exhibits strong Intramolecular Charge Transfer (ICT) character. The main visible absorption band peaks at **537.9 nm** ($S_2$, $f = 1.048$, $HOMO-1 \to LUMO$), while $S_1$ absorbs into the red/NIR tail (697 nm). Fluorescence emission occurs from $S_1$ in the **red** spectral region.

2. **Viscosity-Dependent Rotor Mechanism**:
   When the TPA donor rotates 90° out of plane relative to the tricyclic core:
   - The $S_1$ excitation energy shifts slightly to $1.838\text{ eV}$ ($674.5\text{ nm}$).
   - **Crucially, the $S_1$ oscillator strength collapses from $f = 0.405361$ to $f = 0.000031$** — a reduction factor of **13,118**.
   
   **Physical Explanation**: Orthogonal twisting completely breaks the $\pi$-orbital overlap between the donor (TPA) and the acceptor core. Because $\langle \psi_{HOMO} | \hat{\mu} | \psi_{LUMO} \rangle \propto \cos(\theta)$, the transition dipole moment drops to zero at $\theta = 90^\circ$. 
   - In low-viscosity buffer (0% glycerol), thermal conformational fluctuations allow rapid excited-state torsional relaxation toward the twisted geometry, leading to ultra-fast non-radiative decay via the dark TICT conical intersection/funnel. Consequently, red fluorescence is quenched.
   - In high-viscosity media (up to 99% glycerol), the high viscous drag of the surrounding solvent strongly hinders internal rotation around the $C4-C15$ bond. The probe remains trapped in the coplanar emissive conformation where $f(S_1) = 0.405$, turning **ON** intense **red** fluorescence.

---

### 3.2 Bisulfite Response (Green Channel)

1. **Regiochemical and Thermodynamic Preference**:
   Optimization of the two bisulfite addition candidates yields:
   - $C35$-adduct energy: $-178.66405\text{ Eh}$
   - $C34$-adduct energy: $-178.65695\text{ Eh}$
   The $C35$-adduct is more stable by $\Delta E = -0.00710\text{ Eh} = -4.45\text{ kcal/mol}$ ($-18.6\text{ kJ/mol}$). In conjugate addition to 4-vinylquinolinium, nucleophilic attack at the $\beta$-carbon followed by protonation at the $\alpha$-position ($C34$) or direct addition to $C35$ establishes the $C35$-sulfonate adduct as the thermodynamically favored product.

2. **Conjugation Cleavage and Optical Shift**:
   In both regioisomers, conversion of the vinylene double bond $C34=C35$ into a single bond ($-\text{CH}_2-\text{CH}(SO_3^-)-$) breaks the conjugated $\pi$-network into two electronically isolated fragments:
   - Fragment 1: The TPA-pyran/cyclohexenyl core.
   - Fragment 2: The quinolinium-benzyl moiety.
   
3. **Electronic State Analysis and Dark vs. Bright States**:
   In the favored $C35$-adduct:
   - $S_1$ ($694.9\text{ nm}$, $1.784\text{ eV}$) and $S_2$ ($531.0\text{ nm}$, $2.335\text{ eV}$) are **dark inter-fragment charge-transfer states** ($f = 0.010$ and $f = 0.001$, respectively) corresponding to electron transfer from the donor core to the detached quinolinium across the saturated $C-C$ bridge. Because spatial orbital overlap across the saturated bridge is minimal, these transitions have negligible oscillator strength.
   - **$S_3$ ($408.8\text{ nm}$, $3.033\text{ eV}$, $f = 0.879$)** is a bright, local $\pi \to \pi^*$ excitation fully localized on the TPA-pyran/cyclohexenyl chromophore ($231a \to 233a$, weight $95.3\%$).
   
   Under Gaussian broadening, this local $\pi \to \pi^*$ band dominates the visible spectrum, producing a principal absorption band at **408.5 nm**. This marked hypsochromic shift from the parent dye (538 nm $\to$ 409 nm) accounts for the selective activation of the **green** fluorescence channel.

---

### 3.3 Hydrogen Peroxide Response (Orange Channel)

1. **Mechanism of 1,6-Elimination**:
   Reaction with $H_2O_2$ converts the electron-withdrawing aryl-boronate into an electron-donating phenol/phenoxide. The phenoxide undergoes 1,6-elimination:
   $$p\text{-O}-\text{C}_6\text{H}_4-\text{CH}_2-\text{N}^+(\text{dye}) \longrightarrow \text{O}=\text{C}_6\text{H}_4=\text{CH}_2 + :\text{N}(\text{dye})$$
   The leaving group is the neutral quinoline dye ($C_{42}H_{32}N_2O$).

2. **Electronic Structure and Visible Spectrum**:
   Unlike bisulfite addition, the conjugated vinylene linker ($C34=C35$) in the released quinoline dye remains completely intact. However, loss of the quaternary positive charge converts the electron-accepting unit from a strong quinolinium cation ($[n^+]$) to a moderate neutral quinoline ($:N$).
   - The $LUMO$ energy rises substantially due to the loss of the positive charge.
   - The $HOMO \to LUMO$ energy gap widens from $1.779\text{ eV}$ (in probe **P**) to **$2.457\text{ eV}$** ($504.6\text{ nm}$).
   - The $S_1$ state at **504.6 nm** has an extraordinarily high oscillator strength ($f = 0.982$, $92.9\%$ $HOMO \to LUMO$).
   
   The Gaussian-broadened visible absorption envelope peaks at **504.0 nm**, positioned exactly between the parent probe (538/697 nm) and the bisulfite adduct (409 nm). This intermediate visible band activates the **orange** fluorescence channel.

---

## 4. Assessment of a Common Molecular Explanation

The central question asks: *Determine how far a common molecular explanation applies across the three responses.*

Our computational results reveal both unifying principles and essential mechanistic divergences:

### 4.1 Where a Common Explanation Applies
All three sensing channels are governed by the **Intramolecular Charge Transfer (ICT) manifold** between the terminal triphenylamine (TPA) electron donor and the heterocyclic quinoline/quinolinium electron acceptor:
- The starting probe **P** has a push-pull $D-\pi-A^+$ architecture with a strong quaternary acceptor ($A^+$), giving low-energy absorption and red emission.
- Modulating this ICT system tunes the transition dipole moment and excitation energy, directly controlling the observed fluorescence color.

### 4.2 Where the Explanation Diverges
The physical and chemical processes that achieve this ICT modulation are fundamentally distinct and cannot be described by a single common mechanism:
1. **Bisulfite (Conjugation Cleavage)**: An irreversible bimolecular covalent addition that disrupts the $\pi$-bridge. The optical shift arises from physical disconnection of the chromophore into isolated subunits.
2. **Peroxide (Acceptor Attenuation)**: An irreversible oxidative deprotection and self-immolative 1,6-elimination. The $\pi$-bridge remains intact, but the acceptor strength is altered from cationic quinolinium to neutral quinoline.
3. **Viscosity (Conformational Suppression of Non-Radiative Decay)**: A purely physical, reversible conformational effect in the intact probe **P**. No chemical bonds are broken or formed. The optical change is an emission turn-on resulting from the suppression of non-radiative torsional relaxation to a dark TICT state.

---

## 5. Computational Artifacts and Reproducibility

All calculations were executed inside the managed benchmark environment. Table 2 catalogs the native and analysis artifacts produced in this run.

### Table 2: Primary Scientific Calculation and Analysis Artifacts

| Stage / Calculation | Backend / Runtime | Input Structure / Data | Output Artifact Path |
|---|---|---|---|
| Candidate Conformers & Graph Bookkeeping | Python 3.12 (`core`) | `data/molecules.json` | `outputs/execution_jobs/job_aef3177f501e47b88af054d34ad3eaba/outputs/candidates_summary.json` |
| Intact Probe P Cation Optimization | GFN2-xTB (`xtb`) | `probe_P_cation.xyz` | `outputs/execution_jobs/job_23d43bbe2d1e45d58b54a700c62309f4/outputs/optimize_geometry/xtb/5db1130513ad/xtbopt.xyz` |
| Released Neutral Quinoline Optimization | GFN2-xTB (`xtb`) | `peroxide_released_quinoline.xyz` | `outputs/execution_jobs/job_2b0f8c667fe14177a0f13ce55a1d0593/outputs/optimize_geometry/xtb/6de5fcb0d0b2/xtbopt.xyz` |
| Bisulfite $C35$-Adduct Optimization | GFN2-xTB (`xtb`) | `bisulfite_adduct_C35.xyz` | `outputs/execution_jobs/job_0be70e73020f42768e25f304123711ac/outputs/optimize_geometry/xtb/7b8d2c896c76/xtbopt.xyz` |
| Bisulfite $C34$-Adduct Optimization | GFN2-xTB (`xtb`) | `bisulfite_adduct_C34.xyz` | `outputs/execution_jobs/job_c735da511cff43e78ff9b41d976c219f/outputs/optimize_geometry/xtb/40bc29c4f335/xtbopt.xyz` |
| Phenoxide Intermediate Optimization | GFN2-xTB (`xtb`) | `peroxide_intermediate_phenoxide.xyz` | `outputs/execution_jobs/job_ee18fdca691f4299acec4dd52ac7e1da/outputs/optimize_geometry/xtb/5bf0652b1f8c/xtbopt.xyz` |
| TD-DFT: Probe P Cation (Planar) | ORCA 6.1.1 (`orca`) | `opt_probe_P_cation` | `outputs/execution_jobs/job_fb7f9890b1ff4338b3c596f51869631f/_tool_artifacts/objects/art_861c90239a2045ce8596c3ecfbf07e9e.json` |
| TD-DFT: Released Neutral Quinoline | ORCA 6.1.1 (`orca`) | `opt_released_quinoline` | `outputs/execution_jobs/job_6af597c3ce1f44f7bca61c6571c6690c/_tool_artifacts/objects/art_9c754aa3086845d7a4048b639c08676a.json` |
| TD-DFT: Bisulfite $C35$-Adduct | ORCA 6.1.1 (`orca`) | `opt_bisulfite_C35` | `outputs/execution_jobs/job_ecf4b279de634b73bf57b94043df1f38/_tool_artifacts/objects/art_3d1414f67955406a99362036abe0dab8.json` |
| TD-DFT: Bisulfite $C34$-Adduct | ORCA 6.1.1 (`orca`) | `opt_bisulfite_C34` | `outputs/execution_jobs/job_f1fdfd15e87046cd8e3b03b7a0baa7eb/_tool_artifacts/objects/art_6125390f751d4d6f85bc4f4d2eb72ad1.json` |
| TD-DFT: Probe P Cation (90° Twisted) | ORCA 6.1.1 (`orca`) | `probe_P_cation_twisted` | `outputs/execution_jobs/job_3d864abb8b514b65ad67f571794f1b53/_tool_artifacts/objects/art_cb9003371a3744ddbac789d7aa470fc5.json` |
| TD-DFT: Phenoxide Intermediate | ORCA 6.1.1 (`orca`) | `opt_peroxide_phenoxide` | `outputs/execution_jobs/job_2071d8ad6f5a45b7b7ddc1197627400c/_tool_artifacts/objects/art_9ba16a0f75ea43b18cf856cc9fe9bbac.json` |
| Photophysical & Spectral Analysis | Python 3.12 (`core`) | TD-DFT JSON objects | `outputs/execution_jobs/job_7f76ad7b6fad45b9968c75c767914698/outputs/photophysical_summary.json` |
| Visible Band Comparison Table | Python 3.12 (`core`) | TD-DFT JSON objects | `outputs/execution_jobs/job_7f76ad7b6fad45b9968c75c767914698/outputs/visible_band_comparison.csv` |

---

## 6. Limitations and Scientific Assumptions

1. **Implicit Solvation Model**: All TD-DFT calculations utilized the CPCM dielectric continuum model for DMSO ($\varepsilon = 46.7$). Specific solute-solvent hydrogen bonding or micro-solvation effects with PBS buffer water molecules are not explicitly modeled.
2. **Static Photophysical Contrasts vs. Viscosity Dynamics**: The molecular rotor mechanism was verified through static ground-state torsional contrast between coplanar and orthogonal conformations. Dynamic viscosity-dependent nonadiabatic surface-hopping trajectories and empirical power-law viscosity fittings were excluded in accordance with the task scope.
3. **Equilibrium Counterion Treatment**: The bromide counterion was modeled as fully dissociated in polar DMSO/water solution for excited-state calculations. Ion-pairing in low-dielectric local environments was not evaluated.
4. **Reaction Kinetics**: Activation free energies and transition states for bisulfite conjugate addition and 1,6-elimination were not calculated, as reaction rates and activation barriers were explicitly outside the required scope.

---

## 7. Direct Summary Answers to the Scientific Question

- **Bisulfite Response**: Covalent nucleophilic addition of bisulfite across the $C34=C35$ vinylene double bond (preferring $C35$-sulfonate by $4.45\text{ kcal/mol}$) converts the linker to a single bond, breaking $\pi$-conjugation and blue-shifting the principal visible absorption band to **408.5 nm** ($S_3$, $f = 0.879$, with $S_1$ being a dark CT state at 695 nm, $f = 0.010$), giving **green fluorescence**.
- **Hydrogen Peroxide Response**: Aryl-boronate oxidation triggers 1,6-elimination, cleaving the quaternary $N$-benzyl group to release a **neutral quinoline** chromophore ($C_{42}H_{32}N_2O$, charge 0) with intact vinylene conjugation; de-quaternization attenuates the acceptor strength, shifting the main visible absorption band to **504.0 nm** ($S_1$, $f = 0.982$), giving **orange fluorescence**.
- **Viscosity Response**: Intact probe **P** acts as a molecular rotor via $C4-C15$ torsion of the TPA donor. In low viscosity, rapid non-radiative decay via a dark orthogonal TICT state ($f(S_1)$ drops $>13,000$-fold to $3.09 \times 10^{-5}$) quenches fluorescence. Increasing viscosity suppresses torsional relaxation, preserving the emissive planar conformation ($S_1 = 696.9\text{ nm}$, $f = 0.405$), giving **red fluorescence**.
- **Common Molecular Framework**: A common explanation applies to the extent that all three channels perturb the TPA-to-acceptor Intramolecular Charge Transfer (ICT) system; however, they diverge into two irreversible covalent alterations (bridge saturation vs. acceptor de-quaternization) and one reversible conformational rotor gating.
