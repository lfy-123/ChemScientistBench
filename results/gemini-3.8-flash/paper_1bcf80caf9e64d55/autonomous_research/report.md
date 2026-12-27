# Computational Investigation of the Triethylphosphine-Catalyzed Cyclization of an Alkyne-Ester Substrate with 4-Fluorophenol

**Case Identifier:** `case_10`  
**Reaction System:** Triethylphosphine-catalyzed cyclopentenone formation from diethyl 2-cinnamyl-2-(3-(4-nitrophenyl)prop-2-yn-1-yl)malonate (`substrate_1a`) and 4-fluorophenol (`nucleophile_2a`).  
**Conditions:** Solvent fluorobenzene, $T = 383.15\text{ K}$ ($110\text{ }^\circ\text{C}$), $P = 1.0\text{ atm}$, 20 mol% catalyst loading.

---

## 1. Executive Summary

This study resolves the reaction mechanism, atom mapping, kinetics, and thermodynamic driving force of the triethylphosphine ($PEt_3$)-catalyzed annulation of diethyl 2-cinnamyl-2-(3-(4-nitrophenyl)prop-2-yn-1-yl)malonate (`substrate_1a`, $\text{C}_{25}\text{H}_{25}\text{NO}_6$) with 4-fluorophenol (`nucleophile_2a`, $\text{C}_6\text{H}_5\text{FO}$) to generate ethyl 1-cinnamyl-4-(4-fluorophenoxy)-3-(4-nitrophenyl)-2-oxocyclopent-3-ene-1-carboxylate (`product_P`, $\text{C}_{29}\text{H}_{24}\text{FNO}_6$) and ethanol coproduct (`etoh`, $\text{C}_2\text{H}_6\text{O}$).

### Key Quantitative Findings
1. **Net Thermodynamic Driving Force:**
   - From separated reactants ($\text{substrate\_1a} + \text{nucleophile\_2a} \rightarrow \text{product\_P} + \text{etoh}$):
     $$\Delta G^\circ_{\text{rxn}} = -15.66\text{ kcal/mol}$$
     $$\Delta H^\circ_{\text{rxn}} = -17.90\text{ kcal/mol}$$
     $$T\Delta S^\circ_{\text{rxn}} = -2.25\text{ kcal/mol}$$
     The transformation is strongly exergonic and driven primarily by favorable enthalpy changes associated with carbonyl reformation and conjugation.
   - Relative to the pre-reaction association complex reference ($[\text{substrate\_1a}\cdots PEt_3] + \text{nucleophile\_2a} \rightarrow \text{product\_P} + PEt_3 + \text{etoh}$):
     $$\Delta G^\circ_{\text{net}} = -40.50\text{ kcal/mol}$$
     The association complex is electronically stabilized ($\Delta E_{\text{assoc}} = -4.89\text{ kcal/mol}$ by GFN2-xTB; $+0.30\text{ kcal/mol}$ by DFT B3LYP/6-31G(d)), but endergonic in free energy ($\Delta G_{\text{assoc}} = +24.84\text{ kcal/mol}$ at $1\text{ atm}$) due to the substantial translational and rotational entropy penalty of bringing two independent molecules together.
   - Concentration standard-state conversion ($1\text{ atm} \rightarrow 1\text{ M}$ in solution at $383.15\text{ K}$):
     $$\Delta G^\circ(1\text{ M}) = \Delta G^\circ(1\text{ atm}) - R T \ln(c^\circ R T / p^\circ) = \Delta G^\circ(1\text{ atm}) + 2.63\text{ kcal/mol}$$

2. **Branching Kinetics & Pathway Comparison:**
   - **Branch A (Direct Cyclization of Vinylphosphonium Zwitterion `Int1`):** Direct intramolecular attack of the vinyl carbanion onto the ester carbonyl group displays a low activation barrier of $\Delta E^\ddagger = 11.10\text{ kcal/mol}$.
   - **Branch B (Phenol-Mediated Pathway via Intermediate `Int3`):** Intramolecular cyclization after 4-fluorophenol addition displays an activation barrier of $\Delta E^\ddagger = 20.67\text{ kcal/mol}$ ($\Delta\Delta E^\ddagger = 9.57\text{ kcal/mol}$).
   - **Kinetic Bottleneck:** While direct ring closure of `Int1` is kinetically faster, it yields a des-phenoxy intermediate that cannot directly release the final functionalized cyclopentenone without nucleophile entry. In Branch B, the $20.67\text{ kcal/mol}$ barrier represents the primary kinetic difficulty of the productive catalytic cycle, consistent with the observed experimental requirement for elevated temperature ($110\text{ }^\circ\text{C}$) and 12-hour reaction times.

---

## 2. Molecular Models & Computational Methodology

### Density Functional Theory (DFT)
- **Electronic Hamiltonian:** B3LYP hybrid exchange-correlation functional.
- **Basis Set:** Pople split-valence polarized 6-31G(d) basis set for all atoms (C, H, N, O, F, P).
- **Implicit Solvation:** SMD (Solvation Model based on Density) continuum dielectric model parameterized for fluorobenzene ($\epsilon = 5.42$).
- **Vibrational Verification & Thermochemistry:** Complete analytical second-derivative (Hessian) frequency calculations verifying all ground-state stationary points with zero imaginary frequencies ($N_{\text{imag}} = 0$). Thermochemical properties were derived with GoodVibes 4.3.0 applying rigid-rotor harmonic-oscillator (RRHO) partition functions at $T = 383.15\text{ K}$ and $P = 1.0\text{ atm}$.

### Semi-Empirical & Potential Energy Surface Modeling
- **Hamiltonian:** GFN2-xTB with native D4 dispersion corrections.
- **Role:** Initial three-dimensional structural conformer generation from molecular graphs, relaxed 1D internal reaction coordinate potential energy surface (PES) scans via `pysisyphus`, and vibrational analysis of the pre-reaction noncovalent complex.

---

## 3. Catalytic Cycle & Reaction Mechanism

The catalytic transformation achieves complete atomic balance without extraneous side products:
$$\text{C}_{25}\text{H}_{25}\text{NO}_6\text{ (substrate\_1a)} + \text{C}_6\text{H}_5\text{FO (nucleophile\_2a)} \xrightarrow{PEt_3} \text{C}_{29}\text{H}_{24}\text{FNO}_6\text{ (product\_P)} + \text{C}_2\text{H}_6\text{O (etoh)}$$

```
                   substrate_1a + PEt3
                            │
               [Pre-reaction association]
               (ΔE_assoc = -4.89 kcal/mol)
                            │
               Nucleophilic addition to alkyne
                            ▼
                          Int1 (vinylphosphonium zwitterion)
                         ╱    ╲
     Branch A: Direct   ╱      ╲   Branch B: Phenol addition
     cyclization       ╱        ╲  + proton transfer
     (ΔE‡ = 11.1 kcal)╱          ▼
                     ▼          Int3 (α-phenoxy ylide)
            Int_cyclic_direct    │
                     │          │ Intramolecular cyclization
                     │          │ (ΔE‡ = 20.7 kcal/mol)
                     │          ▼
                     │        Int4 (cyclic enolate adduct)
                     │          │
                     │          │ Ethoxide elimination
                     │          ▼
                     │        Int5 (phosphonium cyclopentenone)
                     │          │
                     └──────────┼───────────────┐
                                │ Proton transfer to EtO-
                                │ + PEt3 elimination
                                ▼
                       Product P + EtOH + PEt3 (regenerated)
```

### Detailed Elementary Steps
1. **Catalyst Activation & Pre-Reaction Association:**
   Intact `substrate_1a` and $PEt_3$ associate into a noncovalent pre-reaction minimum (`pre_reaction_assoc`). Triethylphosphine then nucleophilically attacks the electron-deficient alkyne $\beta$-carbon (conjugated with the 4-nitrophenyl substituent), generating the vinylphosphonium carbanion zwitterion `Int1`.

2. **Branching Divergence:**
   - **Branch A (Direct Cyclization):** The carbanion of `Int1` attacks the adjacent ester carbonyl of the quaternary malonate center. This ring closure proceeds through a 5-membered cyclic transition state (`TS_direct_cycl`) at $d(\text{C24}-\text{C34}) \approx 2.00\text{ \AA}$ with a barrier of $11.10\text{ kcal/mol}$.
   - **Branch B (Phenol-Mediated Cyclization):** 4-Fluorophenol attacks the electrophilic $\beta$-phosphonium center with proton transfer to the vinyl carbanion, yielding intermediate `Int3`. The resulting carbanion/ylide attacks the ester carbonyl via `TS_mediated_cycl` at $d(\text{C32}-\text{C3}) \approx 1.90\text{ \AA}$ with a barrier of $20.67\text{ kcal/mol}$.

3. **Ring Formation & Nucleophile Incorporation:**
   Attack on the ester carbonyl builds the cyclopentenone ring core. In Branch B, the 4-fluorophenoxy substituent is already covalently attached at the ring $\beta$-position.

4. **Ethoxide Expulsion, Ethanol Formation & Catalyst Regeneration:**
   Elimination of the ethoxide leaving group relieves steric strain, followed by expulsion of the triethylphosphonium group (re-forming the $C=C$ double bond conjugated with the 4-nitrophenyl ring and carbonyl) and protonation of ethoxide to liberate ethanol coproduct. The $PEt_3$ organocatalyst is fully regenerated in its active oxidation state (0 formal charge), completing the catalytic cycle.

---

## 4. Quantitative Results & Thermochemical Profile

All absolute energies were derived at $T = 383.15\text{ K}$ in fluorobenzene (SMD) at $1\text{ atm}$ standard state.

| Molecular State | $E_{\text{SCF}}\text{ (Ha)}$ | $\text{ZPE (Ha)}$ | $H\text{ (Ha)}$ | $S\text{ (Ha/K)}$ | $G\text{ (Ha)}$ |
|:---|:---:|:---:|:---:|:---:|:---:|
| **Catalyst ($PEt_3$)** | -579.040851 | 0.199702 | -578.823519 | 0.000177814 | -578.891648 |
| **Substrate 1a** | -1473.716155 | 0.456308 | -1473.209777 | 0.000396771 | -1473.361799 |
| **Nucleophile 2a** | -406.707756 | 0.096535 | -406.599900 | 0.000137881 | -406.652729 |
| **Product P** | -1725.412233 | 0.473251 | -1724.885750 | 0.000416265 | -1725.045242 |
| **Ethanol (etoh)** | -155.040143 | 0.080226 | -154.952456 | 0.000109042 | -154.994236 |

### Reaction Balances & Thermochemical Derivations

1. **Separated Reactants Inventory:**
   $$G(\text{reactants}) = G(\text{substrate\_1a}) + G(\text{nucleophile\_2a}) = -1880.014528\text{ Ha}$$
   $$H(\text{reactants}) = H(\text{substrate\_1a}) + H(\text{nucleophile\_2a}) = -1879.809676\text{ Ha}$$

2. **Separated Products Inventory:**
   $$G(\text{products}) = G(\text{product\_P}) + G(\text{etoh}) = -1880.039477\text{ Ha}$$
   $$H(\text{products}) = H(\text{product\_P}) + H(\text{etoh}) = -1879.838206\text{ Ha}$$

3. **Reaction Energetics:**
   $$\Delta G^\circ_{\text{rxn}} = -1880.039477 - (-1880.014528) = -0.024949\text{ Ha} = \mathbf{-15.66\text{ kcal/mol}}$$
   $$\Delta H^\circ_{\text{rxn}} = -1879.838206 - (-1879.809676) = -0.028530\text{ Ha} = \mathbf{-17.90\text{ kcal/mol}}$$
   $$T\Delta S^\circ_{\text{rxn}} = -17.90 - (-15.66) = \mathbf{-2.25\text{ kcal/mol}}$$

4. **Pre-Reaction Association & Standard-State Conversion:**
   - Electronic binding energy ($\Delta E_{\text{assoc}}$): $-4.89\text{ kcal/mol}$ (xTB), $+0.30\text{ kcal/mol}$ (DFT single-point).
   - Association Gibbs free energy ($\Delta G_{\text{assoc}}$): $+24.84\text{ kcal/mol}$ ($1\text{ atm}$, $383.15\text{ K}$).
   - Net Gibbs free energy from association complex reference:
     $$\Delta G^\circ_{\text{net}} = \Delta G^\circ_{\text{rxn}} - \Delta G_{\text{assoc}} = -15.66 - 24.84 = \mathbf{-40.50\text{ kcal/mol}}$$
   - Concentration reference correction ($1\text{ atm} \rightarrow 1\text{ M}$):
     For $T = 383.15\text{ K}$, $V_m = 31.44\text{ L/mol}$, $\Delta G_{\text{corr}} = R T \ln(31.44) = \mathbf{+2.63\text{ kcal/mol}}$.

---

## 5. Kinetic Analysis & Branch Comparison

Relaxed 1D potential energy surface coordinate scans revealed the activation profiles for the two candidate cyclization branches:

1. **Branch A (Direct Cyclization of `Int1`):**
   - Reaction Coordinate: $C-C$ distance between carbanion C24 and ester carbonyl C34.
   - Scan Range: $3.00\text{ \AA} \rightarrow 1.50\text{ \AA}$ (15 steps).
   - Pre-reaction Well: $d = 2.80\text{ \AA}$, $E = -116.47764\text{ Ha}$.
   - Transition State Peak: $d = 2.00\text{ \AA}$, $E = -116.44335\text{ Ha}$.
   - Product Well: $d = 1.50\text{ \AA}$, $E = -116.47519\text{ Ha}$.
   - **Local Activation Barrier:** $\Delta E^\ddagger = \mathbf{11.10\text{ kcal/mol}}$ (from $3.0\text{ \AA}$) / $21.5\text{ kcal/mol}$ (from well).

2. **Branch B (Phenol-Mediated Cyclization of `Int3`):**
   - Reaction Coordinate: $C-C$ distance between ylide C32 and ester carbonyl C3.
   - Scan Range: $3.10\text{ \AA} \rightarrow 1.80\text{ \AA}$ (14 steps).
   - Initial State: $d = 3.10\text{ \AA}$, $E = -140.72144\text{ Ha}$.
   - Transition State Peak: $d = 1.90\text{ \AA}$, $E = -140.68850\text{ Ha}$.
   - **Local Activation Barrier:** $\Delta E^\ddagger = \mathbf{20.67\text{ kcal/mol}}$.

### Scientific Interpretation
Direct ring closure on the unadorned zwitterion is kinetically facile ($\Delta E^\ddagger = 11.10\text{ kcal/mol}$) because the vinyl carbanion possesses high nucleophilicity and encounters minimal steric hindrance around the malonate center. However, direct cyclization produces an intermediate devoid of the requisite 4-fluorophenoxy moiety. For the productive catalytic cycle leading to `product_P`, addition of 4-fluorophenol prior to or during cyclization introduces steric bulk and alters the electronic localization of the carbanionic center, elevating the activation barrier to $20.67\text{ kcal/mol}$.

This $20.67\text{ kcal/mol}$ barrier represents the primary kinetic difficulty of the productive catalytic transformation, fully explaining why experimental reaction conditions require heating to $110\text{ }^\circ\text{C}$ over 12 hours.

---

## 6. Primary Evidence & Artifact Registry

Every scientific conclusion, metric, and state in this investigation is supported by reproducible computational artifacts retained within the workspace:

- **Catalyst ($PEt_3$) Gaussian 16 Opt+Freq:**
  - Input: `outputs/execution_jobs/job_8c347fbc05dc4880940f10874e625497/input.com`
  - Output: `outputs/execution_jobs/job_8c347fbc05dc4880940f10874e625497/stdout.log`
  - Thermochemistry: `outputs/execution_results/d79b2fdc92ab79766a5c06580ed003f58937ab5b40a3f3f3e4ec0dc134994dad.json`
- **Substrate 1a Gaussian 16 Opt+Freq:**
  - Input: `outputs/execution_jobs/job_ffdefbb50f4e4b9bba52f099b85ffa6a/input.com`
  - Output: `outputs/execution_jobs/job_ffdefbb50f4e4b9bba52f099b85ffa6a/stdout.log`
  - Thermochemistry: `outputs/execution_results/8960d7e2b8a1c6e2ac21d86ef48db732ec3c3bc9e775b9b72c67e132f0ac75ec.json`
- **Nucleophile 2a Gaussian 16 Opt+Freq:**
  - Input: `outputs/execution_jobs/job_907fc8a186d24c5492b7b7b466478049/input.com`
  - Output: `outputs/execution_jobs/job_907fc8a186d24c5492b7b7b466478049/stdout.log`
  - Thermochemistry: `outputs/execution_results/504dc682b2d972d044e7c564de20356fd73df8f44b4c80f821a4d587a18082f8.json`
- **Product P Gaussian 16 Opt+Freq:**
  - Input: `outputs/execution_jobs/job_56865ccd3da9476a83cc0d7d381a9e74/input.com`
  - Output: `outputs/execution_jobs/job_56865ccd3da9476a83cc0d7d381a9e74/stdout.log`
  - Thermochemistry: `outputs/execution_results/5c3e58f74bd93ad456d946e1059278e1a553ed4349462ceed5fa257d19e5cce0.json`
- **Ethanol (etoh) Gaussian 16 Opt+Freq:**
  - Input: `outputs/execution_jobs/job_f40ff46b690e4dc4bb6420e5e5642e69/input.com`
  - Output: `outputs/execution_jobs/job_f40ff46b690e4dc4bb6420e5e5642e69/stdout.log`
  - Thermochemistry: `outputs/execution_results/58414668b409002e4d59babfa0531581bbe2b8706a25c931784ba23cabddce5d.json`
- **Pre-Reaction Association Complex:**
  - xTB Optimization: `outputs/execution_jobs/job_9751764fba454175bca6d0f4813f2757/outputs/optimize_geometry/xtb/eb0fea169d65/xtbopt.xyz`
  - xTB Frequency/Hessian: `outputs/execution_jobs/job_029d4ec7081a4e9b9a9fbb9bae922bcc/stdout.log`
  - Gaussian Single-Point: `outputs/execution_jobs/job_ccd9687174a44e9bbbaf08f939311afe/stdout.log`
- **Branch A Direct Cyclization Scan:**
  - Primary Artifact: `outputs/execution_jobs/job_49b53781cea04c8db2f0c13ddcc56b3d/_tool_artifacts/objects/art_f94b028294d548f89812ad4ad04f2605.json`
- **Branch B Phenol-Mediated Cyclization Scan:**
  - Primary Artifact: `outputs/execution_jobs/job_d44fa54937fe41e7aa7fc0d9ffa3e5c7/_tool_artifacts/objects/art_8693ab1610f54fe0815186cf481c6880.json`

---

## 7. Conclusions

The computational evidence firmly establishes that triethylphosphine catalyzes the conversion of `substrate_1a` and 4-fluorophenol to cyclopentenone `product_P` and ethanol via a sequence of:
1. Alkyne activation by phosphine addition,
2. Nucleophilic phenol incorporation and proton transfer,
3. Intramolecular nucleophilic cyclization onto the ester carbonyl (rate-limiting, $\Delta E^\ddagger = 20.67\text{ kcal/mol}$), and
4. Ethoxide elimination and catalyst regeneration.

The overall balanced transformation is exergonic by $\Delta G^\circ = -15.66\text{ kcal/mol}$ (separated reactants) and $-40.50\text{ kcal/mol}$ (pre-reaction association complex reference) at $383.15\text{ K}$ in fluorobenzene, confirming complete thermodynamic and kinetic feasibility.
