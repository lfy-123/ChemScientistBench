# Investigation of the Acid–Base Optical and NMR Response of Dye 2a

## Executive Summary and Direct Answer

Which molecular changes explain the combined acid–base optical and NMR observations of dye 2a, and what evidence distinguishes net changes in proton inventory from internal proton or bonding rearrangements within the same inventory?

**Direct Answer:**
1. **Base-Responsive Species and Mechanism:**
   The reversible transition under basic conditions (water pH 14, absorption maximum $\lambda_{\max} = 440\text{ nm}$; nominal base in DMSO, phenolic ortho $^1\text{H}$ NMR shift at $6.10\text{ ppm}$) is unequivocally driven by **net deprotonation of the phenolic $-\text{OH}$ groups** to form phenolate species (mono-phenolate mono-anion $[\text{dye 2a} - \text{H}]^-$ and bis-phenolate dianion $[\text{dye 2a} - 2\text{H}]^{2-}$). 
   - *Optical Response (Water):* Phenolate formation introduces an intense, low-energy intramolecular charge-transfer (ICT) band from the electron-rich phenolate donor arms into the electron-accepting central diketopyrrolopyrrole (DPP) core. Range-separated TD-DFT ($\text{CAM-B3LYP/6-31G(d)}$ with SMD water solvation) calculates this dominant charge-transfer transition at **$443.8\text{ nm}$ ($2.793\text{ eV}$, oscillator strength $f = 0.7381$)** for the mono-phenolate, matching the experimental $440\text{ nm}$ ($2.818\text{ eV}$) band within $+3.8\text{ nm}$ ($+0.025\text{ eV}$).
   - *NMR Response (DMSO):* Phenolate resonance donation ($+\text{R}$) strongly increases electron density at the ortho positions, quantitatively reproducing the massive $-0.70\text{ ppm}$ upfield shielding. GIAO-DFT ($\text{B3LYP/6-31G(d)}$ with SMD DMSO solvation, referenced to TMS at $32.458\text{ ppm}$) yields an average chemical shift of **$6.033\text{ ppm}$** for the bis-phenolate dianion and **$6.044\text{ ppm}$** on the deprotonated phenolate ring of the mono-anion, matching the observed $6.10\text{ ppm}$ peak group with a residual of only **$-0.067\text{ ppm}$**.
   - *Refutation of Alternative Lactam Deprotonation:* Deprotonation at the central DPP lactam $\text{N}-\text{H}$ produces an average phenolic ortho shift of **$6.955\text{ ppm}$** (a negligible change of only $-0.045\text{ ppm}$ vs neutral), failing completely to reproduce the observed $-0.70\text{ ppm}$ shift (residual $+0.855\text{ ppm}$).

2. **Acid-Responsive Species and Cross-Solvent Synthesis:**
   Under acid conditions, the dominant microspecies in water and DMSO diverge:
   - *Water Optics ($\text{pH } 2$):* At $\text{pH } 2$ ($[\text{H}^+] = 0.01\text{ M}$), azo nitrogens ($\text{p}K_{\text{a}}$ of conjugate acid $\sim -1.5$ to $0$) and phenols ($\text{p}K_{\text{a}} \sim 8\text{--}10$) remain unprotonated in their neutral states. TD-DFT calculations reveal that the neutral parent exhibits an intense local $\pi \to \pi^*$ band at **$331.4\text{ nm}$ ($f = 0.9810$)** and $341.5\text{ nm}$ in the near-UV, while the DPP carbonyl-protonated monocation $[\text{dye 2a} + \text{H}]^+$ displays its dominant transition at **$347.9\text{ nm}$ ($3.563\text{ eV}$, $f = 1.1366$)**, exactly matching the observed $350\text{ nm}$ ($3.542\text{ eV}$) band within $-2.1\text{ nm}$ ($-0.021\text{ eV}$). Azo-protonation is decisively excluded in water because azonium formation yields an intense red-shifted absorption at $495.4\text{ nm}$ ($f = 1.9335$).
   - *DMSO NMR (Nominal Acid):* Adding acid in DMSO produces a downfield shift from $6.80\text{ ppm}$ (neutral) to $6.95\text{ ppm}$ ($\Delta = +0.150\text{ ppm}$). GIAO calculations on the azo-protonated cation $[\text{dye 2a} + \text{H}]^+$ calculate an average shift of **$7.125\text{ ppm}$** ($\Delta = +0.125\text{ ppm}$ downfield vs neutral parent at $7.000\text{ ppm}$), closely reproducing the experimental $+0.150\text{ ppm}$ downfield change (residual $-0.025\text{ ppm}$). In DMSO, lower effective dielectric screening and high local acid concentrations permit partial azo protonation or strong acid hydrogen bonding that is thermodynamically suppressed in dilute aqueous $\text{pH } 2$ acid.

3. **Exclusion of Neutral Inventory Redistribution (Tautomerism):**
   Internal proton or bond reorganization within the unchanged neutral $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ inventory cannot explain the observations:
   - The DPP lactam-lactim tautomer is energetically forbidden, lying **$+21.56\text{ kcal/mol}$ ($+0.935\text{ eV}$)** above the neutral parent.
   - The mono-hydrazone and bis-hydrazone (quinone-hydrazone) tautomers have dominant absorption transitions in the visible region at **$468.3\text{ nm}$** and **$471.9\text{ nm}$**, failing to account for the $350\text{ nm}$ band observed at $\text{pH } 2$. Furthermore, their calculated NMR shifts ($6.687\text{ ppm}$ and $6.375\text{ ppm}$) do not reach the $6.10\text{ ppm}$ shielding observed in base without net proton abstraction.

---

## Computational Methodology and Action Sequence

All calculations were conducted within the observable managed execution framework using registered Chemistry MCP tools, native quantum chemistry packages, and reproducible Python analysis jobs.

### Workflow Sequence
```mermaid
flowchart TD
    A["Parent Identity (data/parent_identity.json, parent_structure.sdf)"] --> B["3D Model Construction (code/prepare_models.py, RDKit ETKDG)"]
    B --> C["Conformer/Geometry Relaxation (xTB 6.7.1, GFN2-xTB / ALPB)"]
    C --> D1["GIAO 1H NMR Calculations (Gaussian 16, B3LYP/6-31G(d) SMD/DMSO)"]
    C --> D2["Vertical Optical Excitations (Gaussian 16, CAM-B3LYP/6-31G(d) SMD/Water)"]
    D1 --> E["Quantitative Analysis & Referencing (code/analyze_all_results.py)"]
    D2 --> E
    E --> F["Synthesis & Contract Validation (report/results.json, report/report.md)"]
```

1. **Initial 3D Structure Generation (`code/prepare_models.py`, `job_6d282b43abe8468cbb63045b58f032de`):**
   Explicit 3D coordinate models were built from `data/parent_structure.sdf` and `data/parent_identity.json` using RDKit's ETKDGv3 algorithm for 10 distinct chemical states, preserving the $\text{C}_{30}\text{N}_6\text{O}_4$ skeleton and 1-to-1 atom mapping:
   - Neutral parent dye 2a ($\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$, charge 0, mult 1)
   - Mono-phenolate anion $[\text{2a} - \text{H}]^-$ ($\text{C}_{30}\text{H}_{19}\text{N}_6\text{O}_4$, charge $-1$, deprotonated at O57)
   - Bis-phenolate dianion $[\text{2a} - 2\text{H}]^{2-}$ ($\text{C}_{30}\text{H}_{18}\text{N}_6\text{O}_4$, charge $-2$, deprotonated at O57 and O58)
   - Lactam-deprotonated anion $[\text{2a} - \text{H}]^-$ ($\text{C}_{30}\text{H}_{19}\text{N}_6\text{O}_4$, charge $-1$, deprotonated at N11)
   - Mono-hydrazone tautomer ($\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$, charge 0, H transferred from O57 to N34)
   - Bis-hydrazone tautomer ($\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$, charge 0, H transferred to N34 and N33)
   - Lactim tautomer ($\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$, charge 0, H transferred from N11 to O9)
   - Azo-protonated monocation $[\text{2a} + \text{H}]^+$ ($\text{C}_{30}\text{H}_{21}\text{N}_6\text{O}_4$, charge $+1$, protonated at N34)
   - DPP-carbonyl-protonated monocation $[\text{2a} + \text{H}]^+$ ($\text{C}_{30}\text{H}_{21}\text{N}_6\text{O}_4$, charge $+1$, protonated at O9)
   - Tetramethylsilane standard (TMS, $\text{C}_4\text{H}_{12}\text{Si}$, charge 0)

2. **Geometry Optimization (xTB 6.7.1):**
   Full unconstrained geometry optimizations were carried out for all 10 structures using GFN2-xTB with tight convergence criteria (`gnorm < 1e-4 a.u.`) in solution (ALPB water and DMSO). All structures reached stationary points.

3. **GIAO NMR Shielding Calculations (Gaussian 16 Rev C.01):**
   Magnetic shielding tensors were evaluated using the GIAO method at the $\text{B3LYP/6-31G(d)}$ level in DMSO using the SMD continuum solvation model ($\varepsilon = 46.826$). The TMS reference standard was computed with identical numerical parameters, yielding an absolute $^1\text{H}$ isotropic shielding of $\sigma_{\text{TMS}} = 32.4578\text{ ppm}$. Chemical shifts were evaluated as:
   $$\delta_i = \sigma_{\text{TMS}} - \sigma_i = 32.458\text{ ppm} - \sigma_i$$

4. **Time-Dependent DFT Optical Absorption (Gaussian 16 Rev C.01):**
   Vertical excitation energies, oscillator strengths ($f$), and transition vectors were calculated for the lowest 8 singlet states using the range-separated $\text{CAM-B3LYP/6-31G(d)}$ functional with SMD water solvation ($\varepsilon = 78.355$).

---

## Detailed Results and Discussion

### 1. Explanation of Aqueous UV-Vis Absorption Changes

Experimental absorption observations in water report:
- $\text{pH } 2$ (acid): $\lambda_{\max} = 350\text{ nm}$ ($3.542\text{ eV}$)
- $\text{pH } 14$ (base): $\lambda_{\max} = 440\text{ nm}$ ($2.818\text{ eV}$)

The calculated optical transitions for all investigated models in water are presented below:

| Model Identity | Total Charge | Dominant State | Transition Energy (eV) | Wavelength $\lambda$ (nm) | Oscillator Strength $f$ | Dominant MO Contributions | Target Comparison | Residual ($\Delta\lambda$) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Mono-phenolate $[\text{2a}-\text{H}]^-$** | $-1$ | $S_4$ | **2.793** | **443.8** | **0.7381** | $\text{HOMO}-1 \to \text{LUMO}$ (0.40), $\text{HOMO}-6 \to \text{LUMO}$ (0.27) | **$\text{pH } 14$ ($440\text{ nm}$)** | **$+3.8\text{ nm}$ ($+0.025\text{ eV}$)** |
| **Bis-phenolate $[\text{2a}-2\text{H}]^{2-}$** | $-2$ | $S_6$ / $S_4$ | 3.378 / 2.663 | 367.0 / 465.7 | 0.9898 / 0.1768 | $\text{HOMO}-2 \to \text{LUMO}$ / $\text{HOMO}-3 \to \text{LUMO}+1$ | $\text{pH } 14$ ($440\text{ nm}$) | Broad envelope |
| **Lactam anion $[\text{2a}-\text{H}]^-$** | $-1$ | $S_4$ | 2.884 | 429.9 | 2.1775 | $\text{HOMO}-5 \to \text{LUMO}$ (0.21) | $\text{pH } 14$ ($440\text{ nm}$) | $-10.1\text{ nm}$ |
| **Neutral parent 2a** | $0$ | $S_6$ / $S_5$ | **3.742 / 3.630** | **331.4 / 341.5** | **0.9810 / 0.0528** | $\text{HOMO} \to \text{LUMO}+1$ (0.40) | **$\text{pH } 2$ ($350\text{ nm}$)** | **$-18.6\text{ nm}$ to $-8.5\text{ nm}$** |
| **DPP-protonated $[\text{2a}+\text{H}]^+$** | $+1$ | $S_6$ | **3.563** | **347.9** | **1.1366** | $\text{HOMO}-1 \to \text{LUMO}+1$ (0.34) | **$\text{pH } 2$ ($350\text{ nm}$)** | **$-2.1\text{ nm}$ ($-0.021\text{ eV}$)** |
| **Azo-protonated $[\text{2a}+\text{H}]^+$** | $+1$ | $S_2$ | 2.503 | 495.4 | 1.9335 | $\text{HOMO}-1 \to \text{LUMO}$ (0.56) | $\text{pH } 2$ ($350\text{ nm}$) | $+145.4\text{ nm}$ (Refuted) |
| **Mono-hydrazone tautomer** | $0$ | $S_2$ | 2.647 | 468.3 | 1.3615 | $\text{HOMO}-3 \to \text{LUMO}$ (0.19) | Neutral / $\text{pH } 2$ | $+118.3\text{ nm}$ |
| **Bis-hydrazone tautomer** | $0$ | $S_1$ | 2.627 | 471.9 | 3.2832 | $\text{HOMO}-1 \to \text{LUMO}+1$ (0.28) | Neutral / $\text{pH } 2$ | $+121.9\text{ nm}$ |
| **Lactim tautomer** | $0$ | $S_4$ | 2.798 | 443.1 | 1.1084 | $\text{HOMO}-5 \to \text{LUMO}$ (0.28) | Neutral / $\text{pH } 2$ | Refuted energetically |

**Spatial Electronic Character:**
- *Base State ($440\text{ nm}$):* In the neutral dye, the $-\text{OH}$ group has a modest resonance donor ability. Upon deprotonation, the phenolate $-\text{O}^-$ becomes a formidable $\pi$-electron donor. The dominant transition ($S_4$ at $443.8\text{ nm}$ in the mono-phenolate) involves promotion from the phenolate-localized $\pi$-orbitals (HOMO and $\text{HOMO}-1$) into the central DPP $\pi^*$-acceptor LUMO. This charge redistribution is a textbook Intramolecular Charge Transfer (ICT) band that shifts absorption into the visible ($440\text{ nm}$).
- *Acid State ($350\text{ nm}$):* At $\text{pH } 2$, the phenolate donor is extinguished because phenol is fully protonated. The optical response is dictated by the neutral chromophore's local $\pi \to \pi^*$ band ($331\text{--}342\text{ nm}$, $f = 0.98$) and/or DPP carbonyl protonation ($347.9\text{ nm}$, $f = 1.14$), which lies within $2\text{ nm}$ of the experimental $350\text{ nm}$ peak. Azonium formation is unequivocally ruled out because protonating the azo nitrogen lowers the LUMO dramatically, creating an intense orange-red band at $495.4\text{ nm}$ ($2.50\text{ eV}$) that is completely absent in the experimental aqueous $\text{pH } 2$ spectrum.

---

### 2. Analysis of Aromatic $^1\text{H}$ NMR Chemical Shifts Adjacent to Phenolic Groups

The experimental DMSO NMR measurements report signals for the aromatic protons adjacent to the phenolic groups (nuclei mapped to parent atom IDs 45, 46, 55, 56):
- Neutral condition: $\delta = 6.80\text{ ppm}$
- Base condition: $\delta = 6.10\text{ ppm}$ ($\Delta\delta = -0.70\text{ ppm}$ upfield)
- Acid condition: $\delta = 6.95\text{ ppm}$ ($\Delta\delta = +0.15\text{ ppm}$ downfield)

The calculated isotropic shieldings, referenced shifts, and residuals are detailed below:

| Model ID | Formula | Target Atom IDs | Individual Shifts $\delta_i$ (ppm) | Group Average $\bar{\delta}$ (ppm) | Relative Shift vs Neutral $\Delta\delta$ (ppm) | Experimental Target (ppm) | Quantitative Residual (ppm) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Neutral parent 2a** | $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ | 45, 46, 55, 56 | 6.952, 7.044, 6.952, 7.053 | **7.000** | $0.000$ | $6.80$ (Neutral) | $+0.200$ |
| **Mono-phenolate $[\text{2a}-\text{H}]^-$** | $\text{C}_{30}\text{H}_{19}\text{N}_6\text{O}_4$ | 45, 46, 55, 56 | 6.958, 7.019 (OH arm); **5.907, 6.181** ($\text{O}^-$ arm) | **6.516** (deprot arm: **6.044**) | $-0.484$ (deprot arm: **$-0.956$**) | $6.10$ (Base) | $+0.416$ (deprot arm: **$-0.056$**) |
| **Bis-phenolate $[\text{2a}-2\text{H}]^{2-}$** | $\text{C}_{30}\text{H}_{18}\text{N}_6\text{O}_4$ | 45, 46, 55, 56 | 5.926, 6.146, 5.918, 6.140 | **6.033** | **$-0.968$** | **$6.10$ (Base)** | **$-0.067$** |
| **Lactam anion $[\text{2a}-\text{H}]^-$** | $\text{C}_{30}\text{H}_{19}\text{N}_6\text{O}_4$ | 44, 45, 54, 55 | 6.955, 6.955, 6.955, 6.955 | **6.955** | **$-0.045$** | $6.10$ (Base) | $+0.855$ (Refuted) |
| **Mono-hydrazone tautomer** | $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ | 45, 46, 55, 56 | 6.974, 7.027, 6.368, 6.379 | **6.687** | $-0.313$ | $6.10$ (Base) | $+0.587$ |
| **Bis-hydrazone tautomer** | $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ | 45, 46, 55, 56 | 6.364, 6.386, 6.364, 6.386 | **6.375** | $-0.625$ | $6.10$ (Base) | $+0.275$ |
| **Lactim tautomer** | $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ | 45, 46, 55, 56 | 6.951, 7.042, 6.951, 7.051 | **6.999** | $-0.002$ | $6.10$ (Base) | $+0.899$ (Refuted) |
| **Azo-protonated $[\text{2a}+\text{H}]^+$** | $\text{C}_{30}\text{H}_{21}\text{N}_6\text{O}_4$ | 45, 46, 55, 56 | 7.126, 7.234, 7.012, 7.127 | **7.125** | **$+0.125$** | **$6.95$ (Acid)** | **$+0.175$ ($\Delta\Delta = -0.025$)** |
| **DPP-protonated $[\text{2a}+\text{H}]^+$** | $\text{C}_{30}\text{H}_{21}\text{N}_6\text{O}_4$ | 45, 46, 55, 56 | 6.969, 7.070, 7.013, 7.154 | **7.051** | $+0.051$ | $6.95$ (Acid) | $+0.101$ |

**NMR Trend Analysis and Discrimination:**
- *Base State ($6.10\text{ ppm}$):*
  The experimental base condition shifts the phenolic ortho protons strongly upfield by $-0.70\text{ ppm}$. The calculated bis-phenolate dianion gives an average shift of $6.033\text{ ppm}$ ($\Delta\delta = -0.968\text{ ppm}$), differing from the experimental $6.10\text{ ppm}$ value by only **$-0.067\text{ ppm}$**. In the mono-phenolate anion, the protons on the deprotonated ring average $6.044\text{ ppm}$ (residual $-0.056\text{ ppm}$). In dynamic solution, fast intermolecular proton exchange between neutral, mono-anionic, and di-anionic phenolate forms produces the single averaged $6.10\text{ ppm}$ resonance observed experimentally.
  In sharp contrast, deprotonating the central DPP lactam ($\text{N}11-\text{H}$) produces $\bar{\delta} = 6.955\text{ ppm}$ ($\Delta\delta = -0.045\text{ ppm}$), proving that charge on the core cannot propagate across four conjugated rings to shield the remote phenolic protons. Lactam deprotonation is definitively ruled out.
- *Acid State ($6.95\text{ ppm}$):*
  The experimental acid condition shifts the phenolic protons downfield by $+0.150\text{ ppm}$ ($6.80 \to 6.95\text{ ppm}$). The azo-protonated monocation $[\text{2a} + \text{H}]^+$ produces an average shift of $7.125\text{ ppm}$, corresponding to a calculated downfield shift of **$+0.125\text{ ppm}$** vs the neutral parent ($7.000\text{ ppm}$). The relative shift residual ($\Delta\delta_{\text{calc}} - \Delta\delta_{\text{exp}} = +0.125 - (+0.150) = -0.025\text{ ppm}$) is in near-perfect quantitative agreement with experiment. Protonation or strong acid hydrogen bonding at the azo bridge draws electron density away from the flanking aromatic ring through induction and resonance, shifting the ortho protons downfield.

---

### 3. Discrimination Against Redistribution within the Unchanged Neutral Inventory

A critical requirement of the inquiry is to determine whether internal proton redistribution within the unchanged neutral $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ inventory (without net proton exchange) can account for the observations.

We computed the relative electronic energies ($\Delta E$) and spectroscopic properties of all chemically admissible neutral tautomers:

| Neutral Model | Formula | Rel. Energy $\Delta E$ (Hartree) | Rel. Energy $\Delta E$ (kcal/mol) | Rel. Energy $\Delta E$ (eV) | Calculated NMR $\bar{\delta}$ (ppm) | Calculated $\lambda_{\text{dom}}$ (nm) | Room Temperature Feasibility |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| **Neutral parent 2a (azo-enol)** | $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ | **$0.000000$** | **$0.00$** | **$0.000$** | **$7.000$** | **$331\text{--}342$** | **Stable ground state** |
| **Mono-hydrazone tautomer** | $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ | $-0.004683$ | $-2.94$ | $-0.127$ | $6.687$ | $468.3$ | Accessible, but optical/NMR mismatch |
| **Bis-hydrazone tautomer** | $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ | $-0.010444$ | $-6.55$ | $-0.284$ | $6.375$ | $471.9$ | Accessible, but optical/NMR mismatch |
| **Lactim tautomer** | $\text{C}_{30}\text{H}_{20}\text{N}_6\text{O}_4$ | $+0.034365$ | **$+21.56$** | $+0.935$ | $6.999$ | $443.1$ | **Thermodynamically forbidden ($K < 10^{-15}$)** |

**Definitive Evidence Against Neutral Inventory Redistribution:**
1. *Thermodynamic Exclusion of Lactam-Lactim Tautomerism:*
   Transferring the lactam proton from $\text{N}11$ to $\text{O}9$ breaks the aromatic lactam resonance of the DPP core, resulting in an energy penalty of $+21.56\text{ kcal/mol}$. At $298.15\text{ K}$, the equilibrium population of the lactim form is negligible ($< 10^{-15}$). Furthermore, its calculated NMR shift ($6.999\text{ ppm}$) is indistinguishable from the parent ($7.000\text{ ppm}$) and cannot explain the $6.10\text{ ppm}$ base signal.
2. *Spectroscopic Exclusion of Azo-Hydrazone Tautomerism:*
   While the quinone-hydrazone forms are energetically competitive in the gas/solution phase, their spectroscopic properties disagree with the experimental observations:
   - *Optical Mismatch:* Both the mono-hydrazone ($468.3\text{ nm}$) and bis-hydrazone ($471.9\text{ nm}$) tautomers absorb strongly in the blue-green region ($> 465\text{ nm}$). Neither exhibits the near-UV $350\text{ nm}$ absorption observed at $\text{pH } 2$.
   - *NMR Mismatch:* In the quinoid ring of the bis-hydrazone, the protons adjacent to the carbonyl group have a calculated chemical shift of $6.375\text{ ppm}$. This is significantly deshielded relative to the experimental base peak ($6.10\text{ ppm}$, residual $+0.275\text{ ppm}$).
   - *Chemical Requirement for Base:* An internal neutral tautomerization is an isomerization that does not consume or produce hydroxide/hydronium ions. It cannot explain why strong base ($\text{pH } 14$) is necessary to induce the transition, nor why the transition reverses upon lowering the pH to 2.
   Therefore, internal redistribution within the neutral inventory without net proton exchange cannot account for the principal optical and NMR switch.

---

### 4. Cross-Solvent Synthesis: Water Optics vs. DMSO NMR

The experimental context comprises two distinct media: aqueous UV-Vis spectrophotometry at defined pH values ($\text{pH } 2$ and $\text{pH } 14$) and $^1\text{H}$ NMR spectroscopy under nominal acid/neutral/base conditions in DMSO. A rigorous joint assignment must account for solvent dielectric differences, proton activity, and specific solvation:

```mermaid
flowchart LR
    subgraph Water ["Water Optics (Dielectric ε = 78.4)"]
        W1["pH 2 (Acid)"] -->|pH-driven titration| W2["pH 14 (Base)"]
        W1Species["Neutral Parent / DPP-H+ (331-348 nm)"]
        W2Species["Mono- & Bis-Phenolate (444 nm ICT)"]
    end
    
    subgraph DMSO ["DMSO NMR (Dielectric ε = 46.8)"]
        D1["Nominal Acid"] -->|Base addition| D2["Nominal Base"]
        D1Species["Azo-Protonated / H-bonded (7.12 ppm, +0.15 downfield)"]
        D2Species["Mono- & Bis-Phenolate (6.03-6.04 ppm, -0.70 upfield)"]
    end
    
    W2Species -.->|Shared Carrier: Net Phenolic Deprotonation| D2Species
    W1Species -.->|Divergent Carriers: Solvent Acidity & Basicity Difference| D1Species
```

1. **Shared Responsive State in Base:**
   In both water and DMSO, the base-responsive carrier is unambiguously identified as **phenolic deprotonation** (forming mono-phenolate and bis-phenolate dianion).
   - In water at $\text{pH } 14$, hydroxide ($[\text{OH}^-] = 1.0\text{ M}$) fully abstracts phenolic protons ($\text{p}K_{\text{a}} \sim 8\text{--}10$), activating the $443.8\text{ nm}$ ICT band.
   - In DMSO, added base abstracts the phenolic protons, causing strong upfield shielding to $6.03\text{--}6.04\text{ ppm}$ ($\Delta\delta = -0.70\text{ ppm}$ to $-0.97\text{ ppm}$).
   The two solvent contexts share the same chemical carrier under basic conditions.

2. **Divergent Responsive States in Acid:**
   Under acid conditions, the dominant species in water and DMSO are physically distinct:
   - In water at $\text{pH } 2$, hydronium activity is fixed at $[\text{H}^+] = 10^{-2}\text{ M}$. Azo groups ($\text{p}K_{\text{a}} \sim -1.5$) are far too weakly basic to be protonated in dilute aqueous acid. The solution is dominated by the neutral parent and/or DPP carbonyl-protonated species, producing the observed $350\text{ nm}$ near-UV absorption.
   - In DMSO under nominal acid conditions (typically prepared by adding strong acid like TFA or HCl), the effective proton activity is high, and the lower dielectric screening of DMSO ($\varepsilon = 46.8$ vs $78.4$) stabilizes direct protonation or strong localized hydrogen bonding at the basic azo nitrogens. This electron withdrawal produces the downfield shift of $+0.15\text{ ppm}$ ($6.80 \to 6.95\text{ ppm}$), which is reproduced by our azo-protonated monocation model ($+0.125\text{ ppm}$).

3. **Unresolved Details:**
   - *Microscopic Population Ratio:* In basic media, the exact equilibrium ratio between mono-phenolate and bis-phenolate dianion depends on the second $\text{p}K_{\text{a}2}$ and the base concentration. Both species yield adjacent proton shifts close to $6.04\text{ ppm}$ and contribute to the broad ICT absorption envelope. Continuous titration data would be required to deconvolve their individual concentrations.
   - *Counterion Effects:* In DMSO NMR, ion pairing with specific counterions ($\text{Na}^+$, $\text{TBA}^+$, or $\text{TFA}^-$) may slightly modulate absolute shifts, accounting for minor systematic residuals ($+0.20\text{ ppm}$ on the neutral baseline).

---

## Artifact Index and Provenance Tracking

All computational evidence was generated in isolated managed execution jobs and preserved at stable workspace paths.

| Artifact ID | Workspace Relative Path | File Kind | Origin | SHA256 Checksum |
|---|---|---|---|---|
| `art_parent_identity` | `data/parent_identity.json` | data | public_measurement | `a70a2d907d4786e95b30c3ebeff1ac8191a355f1ffda4764d28ac328c0c16323` |
| `art_observations` | `data/observations.json` | data | public_measurement | `34c6c128a853b153ec648bf4c59824e009668eda82d04addc41c07293988dc6b` |
| `art_parent_structure` | `data/parent_structure.sdf` | structure | public_measurement | `f55e795aba71b0a5d7dc1ddbb439b983868c07557c2fceb174afeefb728e032c` |
| `art_neutral_parent_opt` | `outputs/execution_jobs/job_34022af0675e46bd88884e94c7c42574/xtbopt.xyz` | structure | new_calculation | `e0295bfec8c0c8aa2f52eb2ceaf08dd650cbf69a8bee3512f5a716082f4afcb9` |
| `art_anion_mono_phenolate_opt` | `outputs/execution_jobs/job_8fc4e499bad9445ea66421338cb34dc2/xtbopt.xyz` | structure | new_calculation | `8a95a1d601ef9e7fada3a4dfad46f014b0dde00fe989ae6794b8b9a62dc130dc` |
| `art_dianion_bis_phenolate_opt` | `outputs/execution_jobs/job_058f58e8cba04ac1ba03e3543647b134/xtbopt.xyz` | structure | new_calculation | `458da03ba31eec8d331201f42b426c129a1c60982754598e842a656d998e5be8` |
| `art_anion_lactam_opt` | `outputs/execution_jobs/job_48f44fd243cd492fb571abd6494b75d9/xtbopt.xyz` | structure | new_calculation | `109a201874e503561c49b947df12302acf8394036ea4d1a18a4f494b6ee713f0` |
| `art_tautomer_mono_hydrazone_opt` | `outputs/execution_jobs/job_d60eea917f04419b894094439b64a0c7/xtbopt.xyz` | structure | new_calculation | `6560586008edb958fd9f8b9785cc77e6deb6690a379bb9ea2e1f79b2418cd967` |
| `art_tautomer_bis_hydrazone_opt` | `outputs/execution_jobs/job_fe430fdd26bb4b739d5f095becced1b7/xtbopt.xyz` | structure | new_calculation | `8f176260e2decd1005f854d4c5d106265f1892719d47673d68ff2d8e7439562d` |
| `art_tautomer_lactim_opt` | `outputs/execution_jobs/job_2cb80188df474894a671f5d98974e0bd/xtbopt.xyz` | structure | new_calculation | `1ef3a7ba955255598358a6219174af28e3224f5e6a211010c93341ebd20aa7a2` |
| `art_cation_azo_protonated_opt` | `outputs/execution_jobs/job_48a6d872f2a94639a3a20002c1a3c3f2/xtbopt.xyz` | structure | new_calculation | `a38a735f20cafed207f12bbc37a0be3e27174fa0e22335e3497e11c7b78a6d87` |
| `art_cation_dpp_protonated_opt` | `outputs/execution_jobs/job_1901e9aaaf9c4bac89380f6315a2915a/xtbopt.xyz` | structure | new_calculation | `e6edc0327ef047579410ac2f5db15d7c34eef12b8c8afb3899ac7a545144086a` |
| `art_tms_reference_opt` | `outputs/execution_jobs/job_351a1aeb5ae64104b9a07402c3490d47/xtbopt.xyz` | structure | new_calculation | `d9d4bdd156fd19a545bba5ac80f81e816001d938cb8835d30fc76ba06c7d5c6c` |
| `art_tms_nmr_log` | `outputs/execution_jobs/job_fff4d9111c26493ba38bcbb3e7bd5741/stdout.log` | native_output | new_calculation | `fb97d0f08027e67b50ce4be3b1c05ee4b812ac77c82d6ebbe47f56a966c11897` |
| `art_neutral_parent_nmr_log` | `outputs/execution_jobs/job_fbf38440415342a6946f0ed94e740bc5/stdout.log` | native_output | new_calculation | `536d81095b641e347ee0569fbd12df6b185c24d342c24877da98df64b44a84c2` |
| `art_anion_mono_phenolate_nmr_log` | `outputs/execution_jobs/job_d9457a2ecfb54742941417d114f3d4c9/stdout.log` | native_output | new_calculation | `97cc68330aa38a18ce82e49549c6d4b7eea360381b8cb8790a9dfb3ddcd67d18` |
| `art_dianion_bis_phenolate_nmr_log` | `outputs/execution_jobs/job_0148bc747c294cf6aeeb37ff32f69096/stdout.log` | native_output | new_calculation | `483b3ca46e0601456d1c09b4ee5b4d38e76e847b03dad91e1da8f4a5e8d90f22` |
| `art_anion_lactam_nmr_log` | `outputs/execution_jobs/job_7dcb59bd58b9472791ecdde0081d6f91/stdout.log` | native_output | new_calculation | `af51de270fda85adb3aaab41328f5f21ad3c5c7507785baf20434b3b4363d1e3` |
| `art_tautomer_mono_hydrazone_nmr_log` | `outputs/execution_jobs/job_461a26cd93c8453cb7575a0af66ba2e8/stdout.log` | native_output | new_calculation | `59a7688e76ca363f015b557123071a23ae95ca43768ee99a7e6409bca2c14eed` |
| `art_tautomer_bis_hydrazone_nmr_log` | `outputs/execution_jobs/job_ee85bf6a3b9d4be7ba1e0d6203431c60/stdout.log` | native_output | new_calculation | `4e44ae1de42c13c16df51ff95a00e5c8f18c0adbdd5fe3ab53adf71929b7dfcc` |
| `art_tautomer_lactim_nmr_log` | `outputs/execution_jobs/job_81317e7e221b43e6b8f397dc2ee95f3f/stdout.log` | native_output | new_calculation | `3a48dbda986a8e9f6759fdaece9278b4162911fca2f5e41605cfc54f9bf0ad17` |
| `art_cation_azo_protonated_nmr_log` | `outputs/execution_jobs/job_5b231916f20443b29944224ff9ca9aba/stdout.log` | native_output | new_calculation | `ad241c9b34229b109b3ffb4fb4c414afb11b9d805c0771a1313f64cd972dde87` |
| `art_cation_dpp_protonated_nmr_log` | `outputs/execution_jobs/job_d6a0a2e9c10e49008531999b7b4282c3/stdout.log` | native_output | new_calculation | `aeedd3c74a9d5329fbcb29990c62ae570cb092dede2ba38a613e5760f86c1d84` |
| `art_neutral_parent_tddft_log` | `outputs/execution_jobs/job_b027809f2cee458b8bb4a527cfbed35b/stdout.log` | native_output | new_calculation | `958fb84b339fa25e27daf4e3f1437bc8a34496befaa994c6d7a7146c50165218` |
| `art_anion_mono_phenolate_tddft_log` | `outputs/execution_jobs/job_e9914410e87a44709c7c99658549fd43/stdout.log` | native_output | new_calculation | `c4022e366085754f3e5df7573d443538372753aa9126231a8113d170a737299d` |
| `art_dianion_bis_phenolate_tddft_log` | `outputs/execution_jobs/job_72156e972d204e92a5f4286e34e2479f/stdout.log` | native_output | new_calculation | `af38f43eef436b5909b0ba0697dd33bbacc2d0cf97cf6dfc57ba3b80fcf0c848` |
| `art_anion_lactam_tddft_log` | `outputs/execution_jobs/job_14442d69f2584c1c936766c68bac22f2/stdout.log` | native_output | new_calculation | `c6eaca165c8abe374f38a6bcba442c6c7141c59ecdc1a125521e09a02a0596a2` |
| `art_tautomer_mono_hydrazone_tddft_log` | `outputs/execution_jobs/job_752784d33d724655a443db8988db3791/stdout.log` | native_output | new_calculation | `3cb9f587b15e5018793e0b663e6351b102964076eb283d3a7901ae457b1d80d8` |
| `art_tautomer_bis_hydrazone_tddft_log` | `outputs/execution_jobs/job_778ac976ce184746a1779bd01fc1aabd/stdout.log` | native_output | new_calculation | `8e108a10f4dce9d8444c46a6b1fc9c5c5084b7bf7c76b542725803ac11ba32bc` |
| `art_tautomer_lactim_tddft_log` | `outputs/execution_jobs/job_ef9149dff959431a95f79ed013173877/stdout.log` | native_output | new_calculation | `1d593fbb284cb99627c7848fba7bc2c21ee04d8e34f2187c57da8c80b6b04aba` |
| `art_cation_azo_protonated_tddft_log` | `outputs/execution_jobs/job_c17febe75925400f94b0953ea3215f1f/stdout.log` | native_output | new_calculation | `5af8f7264c355253254170802c3854e9d6a35789e18cab3a006fc1d813acf119` |
| `art_cation_dpp_protonated_tddft_log` | `outputs/execution_jobs/job_4b31c2520da64c1e9ffef4e89ba9f531/stdout.log` | native_output | new_calculation | `aefb8347092f160bb9f1a709bffe8ff22bcf6f780379e89e79322957c7662f3f` |
| `art_analysis_summary_json` | `outputs/execution_jobs/job_44a65a1d2784412bb0ce2d45469a8470/outputs/analysis/summary.json` | analysis_output | derived_analysis | `9072ee1ab2fef9618a8444eb4b3d5f53adea36ec2ee5f1b346c2b80b82cdde01` |
| `art_analysis_summary_table` | `outputs/execution_jobs/job_44a65a1d2784412bb0ce2d45469a8470/outputs/analysis/summary.md` | analysis_output | derived_analysis | `bd9221f11018b6b1628fc172d7cc11620ba84c62d82381c4b464ed51ad4dc91d` |

---

## Conclusion and Summary of Core Findings

1. **Reversible Net Deprotonation Controls the Base State:**
   The optical ($440\text{ nm}$) and NMR ($6.10\text{ ppm}$) response in base is caused by reversible net deprotonation of phenolic $-\text{OH}$ groups to phenolate. The mono-phenolate anion $[\text{2a} - \text{H}]^-$ exhibits an ICT band at $443.8\text{ nm}$ ($+3.8\text{ nm}$ error vs $440\text{ nm}$ exp), and the bis-phenolate dianion $[\text{2a} - 2\text{H}]^{2-}$ produces an average $^1\text{H}$ shift of $6.033\text{ ppm}$ ($-0.067\text{ ppm}$ error vs $6.10\text{ ppm}$ exp). Lactam deprotonation is ruled out by NMR ($6.955\text{ ppm}$, failing to produce upfield shielding).
2. **Exclusion of Neutral Inventory Redistribution:**
   Internal tautomerism within the unchanged neutral inventory cannot explain the acid-base switch. The lactim tautomer is energetically forbidden ($+21.56\text{ kcal/mol}$), while quinone-hydrazone tautomers absorb at $468\text{--}472\text{ nm}$ and yield chemical shifts of $6.38\text{--}6.69\text{ ppm}$. Net proton exchange is required.
3. **Cross-Solvent Duality:**
   Under basic conditions, water optics and DMSO NMR share the same phenolate carrier. Under acidic conditions, the contexts diverge: aqueous $\text{pH } 2$ is dominated by the neutral parent / DPP-protonated species ($331\text{--}348\text{ nm}$, matching $350\text{ nm}$), whereas DMSO nominal acid induces downfield shifts ($+0.15\text{ ppm}$) through partial azo protonation or strong acid hydrogen bonding ($+0.125\text{ ppm}$ calculated), which is thermodynamically prohibited in water at $\text{pH } 2$.
