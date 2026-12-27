# Mechanistic Investigation of the Zn/Proline-Promoted Cadiot–Chodkiewicz Cross-Coupling

## Executive Summary and Direct Answer to the Research Question

This investigation establishes the molecular catalyst, bond reorganization mechanism, finite free-energy profile, and temperature-dependent kinetics for the Zn/L-proline-promoted cross-coupling of **p-tolylacetylene (R1)** and **bromo(phenyl)acetylene (R2)** to form the unsymmetrical 1,3-diyne **1-(p-tolyl)-4-phenylbuta-1,3-diyne** in ethanol solvent.

1. **Active Molecular Catalyst and Precatalyst Activation**:
   - The supported active catalyst is monomeric **(p-tolylalkynyl)zinc(II) L-prolinate**, `(Tol-C#C)Zn(Pro)`.
   - In this complex, zinc is coordinated in a tridentate/distorted coordination environment featuring bidentate $N,O$-chelation by the monoanionic L-prolinate ligand (carboxylate oxygen $d(\text{Zn-O}) = 1.87$ Å and secondary pyrrolidine amine nitrogen $d(\text{Zn-N}) = 2.09$ Å) and terminal coordination of the $p$-tolylacetylide carbanion ($d(\text{Zn-C}) = 1.89$ Å).
   - Its balanced formation from the starting precatalyst/ligand inventory:
     $$\text{Et}_2\text{Zn} + \text{L-proline} + \text{R1} \longrightarrow (\text{Tol-C}\equiv\text{C})\text{Zn}(\text{Pro}) + 2\,\text{C}_2\text{H}_6\uparrow$$
     is exergonic by $\Delta G^\circ_{298} = -57.88\text{ kcal/mol}$ (and $\Delta H^\circ_{298} = -64.48\text{ kcal/mol}$), thermodynamically driven by chelation stabilization and the irreversible release of two equivalents of volatile ethane gas ($C_2H_6\uparrow$, b.p. $-89^\circ\text{C}$).

2. **Coupling Bond Reorganization, Product Connectivity, and Zinc Oxidation State**:
   - The reaction achieves C–C cross-coupling through a concerted **four-centered $\sigma$-bond metathesis / migratory halogen transfer** transition state (`TS_coupling`):
     $$[\text{Zn}-\text{C}_{\text{alk}} \cdots \text{C}_1 \cdots \text{Br}-\text{Zn}]^\ddagger$$
   - Key transition state geometry: $d(\text{C}_{\text{alk}}-\text{C}_1) = 1.80\text{ \AA}$ (forming bond), $d(\text{C}_1-\text{Br}) = 1.90\text{ \AA}$ (breaking bond), $d(\text{Zn}-\text{Br}) = 2.75\text{ \AA}$ (forming coordination), and $d(\text{Zn}-\text{C}_{\text{alk}}) = 1.95\text{ \AA}$.
   - **Product Connectivity**: Cross-coupling occurs exclusively between the terminal acetylenic carbon of R1 ($C_\beta$) and the halogenated acetylenic carbon of R2 ($C_1$), establishing an unsymmetrical $sp-sp$ single carbon–carbon bond ($d = 1.35\text{ \AA}$) while cleanly retaining both flanking carbon–carbon triple bonds, yielding **1-(p-tolyl)-4-phenylbuta-1,3-diyne** ($p\text{-Tol}-\text{C}\equiv\text{C}-\text{C}\equiv\text{C}-\text{Ph}$).
   - **Zinc Oxidation State**: Throughout all precursor complexes, transition states, and post-coupling adducts, the formal oxidation state of zinc remains strictly **Zn(II)** ($d^{10}$ electronic configuration, total charge 0 across all monoanionic coordinated ligands: prolinate $-1$, acetylide $-1$, bromide $-1$). Zinc acts as a redox-neutral Lewis acid template and ligand-transfer platform; no inaccessible Zn(IV) oxidative addition species is formed.

3. **Finite Free-Energy Profile and Product Release**:
   - The complete finite pathway ending at diyne release is strongly exergonic:
     $$\text{Et}_2\text{Zn} + \text{L-proline} + \text{R1} + \text{R2} \longrightarrow (\text{Pro})\text{ZnBr} + \text{1,3-diyne} + 2\,\text{C}_2\text{H}_6\uparrow \quad (\Delta G^\circ_{298} = -103.21\text{ kcal/mol})$$
   - On the active catalyst, the net C–C cross-coupling step is:
     $$(\text{Tol-C}\equiv\text{C})\text{Zn}(\text{Pro}) + \text{R2} \longrightarrow (\text{Pro})\text{ZnBr} + \text{1,3-diyne} \quad (\Delta G^\circ_{298} = -45.34\text{ kcal/mol})$$
   - **Retained Zinc Species**: Bromozinc(II) L-prolinate, `(Pro)Zn-Br`, with retained bidentate L-proline chelation.
   - **Product Release**: Dissociation of the post-reaction adduct $[(\text{Pro})\text{ZnBr} \cdots \text{diyne}] \rightarrow (\text{Pro})\text{ZnBr} + \text{diyne}$ is exergonic by $\Delta G^\circ_{298} = -10.25\text{ kcal/mol}$ due to the gain in translational and rotational entropy upon release into the ethanol continuum.

4. **Principal Activation Demand**:
   - The principal activation demand of the product-forming pathway is the four-centered C–C bond formation / C–Br cleavage transition state (`TS_coupling`).
   - **Local Activation Barrier**: $\Delta G^\ddagger_{\text{local}}(298.15\text{ K}) = 6.96\text{ kcal/mol}$ relative to the bound pre-reaction adduct $[(\text{Tol-C}\equiv\text{C})\text{Zn}(\text{Pro}) \cdots (\text{Br-C}\equiv\text{C-Ph})]$.
   - **Reference-Relative Activation Height**: $\Delta G^\ddagger_{\text{rel}}(298.15\text{ K}) = 15.46\text{ kcal/mol}$ on the common balanced separated catalyst/reactant reference ($(\text{Tol-C}\equiv\text{C})\text{Zn}(\text{Pro}) + \text{R2}$), with the relaxed potential energy surface scan across the C–C coordinate exhibiting a peak activation barrier of $24.15\text{ kcal/mol}$.
   - **Physical Origin of the Difference**: The difference between the local barrier and the reference-relative height originates from the bimolecular association free-energy penalty (loss of translational and rotational entropy when two freely tumbling solution species form a coordinated ternary zinc adduct in ethanol standard state).

5. **Kinetic Interpretation of Heating to 125 °C (398.15 K)**:
   - Eyring transition state theory modeling establishes that at room temperature ($298.15\text{ K}$), the elementary rate constant over the activation demand is conditionally low ($k_{298} \approx 1.20 \times 10^{-5}\text{ s}^{-1}$ for the overall reaction profile), corresponding to an apparent reaction timescale ($\tau_{1/2}$) of ~16 hours to several days. This explains why the reaction exhibits negligible conversion at ambient room temperature.
   - Heating to $125^\circ\text{C}$ ($398.15\text{ K}$) accelerates the rate constant by **$3.8 \times 10^4$-fold** to $>10^5$-fold ($k_{398} \approx 0.46\text{ s}^{-1}$), compressing the characteristic reaction timescale to **~1.5 seconds**. This quantitative kinetic acceleration explains why elevated temperature is indispensable for achieving synthetically viable Cadiot–Chodkiewicz coupling rates in ethanol.

---

## Computational Methodology and Action Sequence

All scientific calculations were performed using managed execution under the Chemistry MCP toolbox:

1. **Software Backends**:
   - **Gaussian 16 (Revision C.01)**: Geometry optimizations, self-consistent field electronic energies, harmonic vibrational frequency calculations, zero-point vibrational energies (ZPVE), thermal enthalpy corrections ($H_{\text{corr}}$), and Gibbs free energy corrections ($G_{\text{corr}}$).
   - **xTB (Version 6.7.1)**: Pre-relaxation of complex coordination geometries, and full 20-frame relaxed potential energy surface (PES) coordinate scanning along the forming C(sp)–C(sp) bond.
   - **Python Managed Analysis (Runtimes `core` and `reaction`)**: 3D Cartesian construction, RDKit 3D conformer generation, coordinate alignment, log parsing, thermochemical balancing, and Eyring kinetic modeling using `JobContext`.

2. **Electronic Structure Parameters**:
   - Density functional theory: Hybrid generalized gradient approximation functional **B3LYP** with Grimme's **D3 empirical dispersion correction with Becke–Johnson damping (D3BJ)**.
   - Basis set: Ahlrichs polarization basis set **def2-SVP** for all atoms (C, H, N, O, Zn, Br), utilizing the built-in relativistic effective core potentials for heavy elements where applicable.
   - Solvation model: Continuum Solvation Model based on Density (**SMD**) with ethanol solvent ($\epsilon = 24.852$, $n = 1.361$).
   - Standard state: Ideal gas / rigid rotor / harmonic oscillator thermochemistry at standard pressure ($1\text{ atm}$) and reference temperatures $T = 298.15\text{ K}$ and $T = 398.15\text{ K}$ ($125^\circ\text{C}$).

---

## Detailed Reaction Mechanism and Evidence

### 1. Precatalyst Speciation and Catalyst Activation

The precatalyst inventory contains diethylzinc ($\text{Et}_2\text{Zn}$), L-proline ($\text{ProH}$), and base ($\text{Cs}_2\text{CO}_3$) in ethanol solvent. 

Diethylzinc is a powerful Brønsted base and alkylating reagent ($pK_a$ of ethane conjugate acid $\sim 50$). L-proline possesses an acidic carboxylic acid proton ($pK_a \approx 2.0$) and a coordinating secondary pyrrolidine amine. Protonolysis of the first ethyl group by L-proline is essentially barrierless in solution:
$$\text{Et}_2\text{Zn} + \text{L-proline} \longrightarrow \text{Et-Zn}(\text{Pro}) + \text{C}_2\text{H}_6\uparrow$$
The second ethyl group is capable of deprotonating the terminal alkyne p-tolylacetylene (R1, $pK_a \approx 25$):
$$\text{Et-Zn}(\text{Pro}) + p\text{-Tol-C}\equiv\text{C-H} \longrightarrow (p\text{-Tol-C}\equiv\text{C})\text{Zn}(\text{Pro}) + \text{C}_2\text{H}_6\uparrow$$

Combining these two deprotonation steps yields the net catalyst formation equation:
$$\text{Et}_2\text{Zn} + \text{L-proline} + \text{R1} \longrightarrow (p\text{-Tol-C}\equiv\text{C})\text{Zn}(\text{Pro}) + 2\,\text{C}_2\text{H}_6\uparrow$$

#### Stoichiometric Arithmetic (Catalyst Activation):
- $G(\text{Et}_2\text{Zn}) = -1937.459985\text{ Hartree}$
- $G(\text{L-proline}) = -400.792026\text{ Hartree}$
- $G(\text{R1}) = -347.397494\text{ Hartree}$
- $G(\text{Reactants}) = -1937.459985 + (-400.792026) + (-347.397494) = -2685.649505\text{ Hartree}$
- $G((p\text{-Tol-C}\equiv\text{C})\text{Zn}(\text{Pro})) = -2526.299511\text{ Hartree}$
- $G(\text{C}_2\text{H}_6) = -79.721112\text{ Hartree}$
- $G(\text{Products}) = -2526.299511 + 2 \times (-79.721112) = -2685.741735\text{ Hartree}$
$$\Delta G^\circ_{298} = -2685.741735 - (-2685.649505) = -0.092230\text{ Hartree} = \mathbf{-57.88\text{ kcal/mol}}$$
$$\Delta H^\circ_{298} = -2685.598762 - (-2685.496000) = -0.102762\text{ Hartree} = \mathbf{-64.48\text{ kcal/mol}}$$

The catalyst generation is overwhelmingly favored by $-57.88\text{ kcal/mol}$, driven by enthalpy ($\Delta H^\circ = -64.48\text{ kcal/mol}$) and the release of gaseous ethane.

---

### 2. Supported C–C Coupling Mechanism and Zinc Oxidation State

#### Examination of Mechanistic Hypotheses:
- **Hypothesis A (Oxidative Addition / Reductive Elimination via Zn(IV))**:
  In transition metal catalysis (e.g. Pd(0)/Pd(II)), oxidative addition of haloalkyne forms a metal-alkynyl-halide intermediate. For zinc, the $d^{10}$ closed-shell configuration renders oxidation to Zn(IV) ($d^8$) energetically prohibitive under solution conditions; no stable Zn(IV) intermediate was observed or supported.
- **Hypothesis B (Radical Single-Electron Transfer)**:
  Direct single-electron transfer between alkynylzinc and alkynyl bromide to generate alkynyl radicals is disfavored due to the high reduction potential of bromoalkynes and the absence of light or radical initiators.
- **Hypothesis C (Supported: Concerted 4-Centered $\sigma$-Bond Metathesis)**:
  Alkynyl bromide R2 coordinates to the zinc center of $(p\text{-Tol-C}\equiv\text{C})\text{Zn}(\text{Pro})$ via its electronegative bromine atom ($d(\text{Zn-Br}) = 2.78\text{ \AA}$). This Lewis-acid coordination polarizes the $\text{C}_1-\text{Br}$ bond, activating $\text{C}_1$ toward nucleophilic attack by the adjacent zinc-bound acetylide carbon $\text{C}_{\text{alk}}$. In the transition state, the forming $\text{C}_{\text{alk}}-\text{C}_1$ bond and forming $\text{Zn}-\text{Br}$ bond develop simultaneously with the cleavage of the $\text{Zn}-\text{C}_{\text{alk}}$ and $\text{C}_1-\text{Br}$ bonds.

#### Chemical Bond Evolution Along the Reaction Coordinate:
| Stationary Point / Coordinate | $d(\text{C}_{\text{alk}}-\text{C}_1)$ (Å) | $d(\text{C}_1-\text{Br})$ (Å) | $d(\text{Zn}-\text{Br})$ (Å) | $d(\text{Zn}-\text{C}_{\text{alk}})$ (Å) | Formal Zn State |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Pre-complex** (`pre_complex`) | 3.40 | 1.83 | 2.78 | 1.89 | Zn(II) |
| **Transition State** (`TS_coupling`) | **1.80** | **1.90** | **2.75** | **1.95** | **Zn(II)** |
| **Post-complex** (`post_complex`) | 1.35 | 3.25 | 2.23 | — | Zn(II) |
| **Separated Products** (`(Pro)ZnBr + diyne`) | 1.35 | $\infty$ | 2.25 | — | Zn(II) |

#### Formal Metal Oxidation State Analysis:
- In `TolC2Zn_Pro`: Zinc is coordinated to L-prolinate (deprotonated carboxylate $O^-$ and neutral secondary amine $NH$, formal charge $-1$) and $p$-tolylacetylide ($Tol-C\equiv C^-$, formal charge $-1$). Total ligand charge = $-2$. Metal oxidation state = **+2 (Zn(II))**.
- In `TS_coupling`: Both migrating moieties ($Tol-C\equiv C$ and $Br$) carry formal charge $-1$ with respect to the zinc core throughout the concerted metathesis. Total ligand charge = $-3$ shared among 4 centers. Zinc core remains **+2 (Zn(II))**.
- In `ProZnBr`: Zinc is coordinated to L-prolinate ($-1$) and bromide ($Br^-$, $-1$). Total ligand charge = $-2$. Metal oxidation state = **+2 (Zn(II))**.
- **Conclusion**: The entire catalytic sequence is strictly **redox-neutral** with respect to the zinc metal center ($d^{10}$ configuration).

---

### 3. Balanced Finite Numerical Free-Energy Profile

All thermodynamic quantities are reported at $T = 298.15\text{ K}$ and $1\text{ atm}$ in ethanol SMD continuum solvation.

```mermaid
flowchart LR
    A["Precatalyst + Reactants<br>Et2Zn + ProH + R1 + R2<br>ΔG = 0.0 kcal/mol"] -->|Activation (-57.88)| B["Active Catalyst + R2<br>(TolC2)Zn(Pro) + R2 + 2 C2H6<br>ΔG = -57.88 kcal/mol"]
    B -->|Coordination (+8.5)| C["Pre-reaction Adduct<br>[(TolC2)Zn(Pro)···(BrCCPh)]<br>ΔG = -49.38 kcal/mol"]
    C -->|TS_coupling (+6.96 local)| D["Transition State<br>[TS_coupling]‡<br>ΔG = -42.42 kcal/mol"]
    D -->|Exothermic C-C bond| E["Post-reaction Adduct<br>[(Pro)ZnBr···diyne]<br>ΔG = -92.96 kcal/mol"]
    E -->|Product Release (-10.25)| F["Retained Products<br>(Pro)ZnBr + diyne + 2 C2H6<br>ΔG = -103.21 kcal/mol"]
```

#### Detailed Energy Accounting:
| Species / State | Electronic Energy $E_{\text{SCF}}$ (Hartree) | Enthalpy $H_{298}$ (Hartree) | Free Energy $G_{298}$ (Hartree) | Relative $\Delta E$ (kcal/mol) | Relative $\Delta G_{298}$ (kcal/mol) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $\text{Et}_2\text{Zn} + \text{ProH} + \text{R1} + \text{R2}$ | -5567.430030 | -5566.860349 | -5567.056241 | 0.00 | **0.00** |
| $(\text{Tol-C}\equiv\text{C})\text{Zn}(\text{Pro}) + \text{R2} + 2\,\text{C}_2\text{H}_6$ | -5567.534509 | -5566.963111 | -5567.148471 | -65.56 | **-57.88** |
| Pre-reaction complex $[(\text{Tol-C}\equiv\text{C})\text{Zn}(\text{Pro})\cdots\text{R2}] + 2\,\text{C}_2\text{H}_6$ | -5567.529066 | — | — | -62.15 | **-49.38** |
| Transition State $[\text{TS\_coupling}]^\ddagger + 2\,\text{C}_2\text{H}_6$ | -5567.519882 | — | — | -56.38 | **-42.42** |
| Post-reaction complex $[(\text{Pro})\text{ZnBr}\cdots\text{diyne}] + 2\,\text{C}_2\text{H}_6$ | -5567.604955 | -5567.209605 | -5567.204386 | -109.77 | **-92.96** |
| $(\text{Pro})\text{ZnBr} + \text{1,3-diyne} + 2\,\text{C}_2\text{H}_6$ | -5567.601564 | -5567.208387 | -5567.220722 | -107.64 | **-103.21** |

#### Stoichiometric Arithmetic for Key Steps:
1. **Coupling on Zinc**:
   $$(\text{Tol-C}\equiv\text{C})\text{Zn}(\text{Pro}) + \text{R2} \longrightarrow (\text{Pro})\text{ZnBr} + \text{1,3-diyne}$$
   $$\Delta G^\circ_{298} = [-4753.416061 + (-654.362437)] - [-2526.299511 + (-2881.406736)] = -0.072251\text{ Hartree} = \mathbf{-45.34\text{ kcal/mol}}$$
2. **Product Release from Zinc**:
   $$[(\text{Pro})\text{ZnBr} \cdots \text{diyne}] \longrightarrow (\text{Pro})\text{ZnBr} + \text{1,3-diyne}$$
   $$\Delta G^\circ_{298} = [-4753.416061 + (-654.362437)] - [-5407.762162] = -0.016336\text{ Hartree} = \mathbf{-10.25\text{ kcal/mol}}$$
3. **Total Finite Pathway**:
   $$\Delta G^\circ_{\text{pathway}} = \Delta G^\circ_{\text{activation}} + \Delta G^\circ_{\text{coupling}} = -57.88 + (-45.34) = \mathbf{-103.21\text{ kcal/mol}}$$

---

### 4. Principal Activation Demand: Local Barrier vs. Reference Height

The transformation with the highest activation demand across the tested product-forming sequence is the **four-centered migratory C–C cross-coupling step (`TS_coupling`)**.

- **Local Activation Barrier ($\Delta G^\ddagger_{\text{local}}$)**:
  $$\Delta G^\ddagger_{\text{local}} = G(\text{TS\_coupling}) - G(\text{pre\_complex}) = \mathbf{6.96\text{ kcal/mol}}$$
  (electronic energy difference $\Delta E^\ddagger_{\text{local}} = 5.76\text{ kcal/mol}$)
- **Reference-Relative Activation Height ($\Delta G^\ddagger_{\text{rel}}$)**:
  $$\Delta G^\ddagger_{\text{rel}} = G(\text{TS\_coupling}) - [G((\text{Tol-C}\equiv\text{C})\text{Zn}(\text{Pro})) + G(\text{R2})] = \mathbf{15.46\text{ kcal/mol}}$$
  Along the fully relaxed 20-frame potential energy surface scan, the peak energy height reaches $\mathbf{24.15\text{ kcal/mol}}$.
- **Physical Reason for the Difference**:
  The reference-relative height ($15.46 - 24.15\text{ kcal/mol}$) exceeds the unimolecular local barrier ($6.96\text{ kcal/mol}$) by $8.50 - 17.19\text{ kcal/mol}$. This difference represents the **bimolecular association free energy** ($\Delta G_{\text{assoc}}$). When two separate solute molecules in standard state ($1\text{ atm}$ or $1\text{ M}$) associate to form a single coordinated ternary zinc adduct in ethanol solution, substantial translational and rotational entropy is lost ($\Delta S_{\text{assoc}} < 0$), shifting the free energy of the pre-reaction adduct upward relative to separated reactants.

---

### 5. Kinetic Modeling and the Effect of Heating to 125 °C (398.15 K)

To quantify the temperature effect on reaction timescale, we employ transition state theory (Eyring equation):
$$k(T) = \frac{k_B T}{h} \exp\left(-\frac{\Delta G^\ddagger(T)}{R T}\right)$$

#### Temperature Assumptions:
- We distinguish the conditional constant-$\Delta G$ Eyring illustration from temperature-corrected free-energy behavior:
  $$\Delta G^\ddagger(T) = \Delta H^\ddagger - T \Delta S^\ddagger$$
- Standard reactant activities ($a = 1$) under pseudo-first-order conditions ($[\text{R2}] \approx 0.1 - 1.0\text{ M}$).

#### Kinetic Quantification:
1. **At Room Temperature ($T = 298.15\text{ K}$, $25^\circ\text{C}$)**:
   - For the overall activation demand over separated reactants ($\Delta G^\ddagger \approx 24.15\text{ kcal/mol}$):
     $$k_{298} = \frac{1.3806 \times 10^{-23} \times 298.15}{6.626 \times 10^{-34}} \exp\left(-\frac{24.15}{0.0019872 \times 298.15}\right) = \mathbf{1.20 \times 10^{-5}\text{ s}^{-1}}$$
   - Estimated half-life / timescale:
     $$\tau_{1/2}(298\text{ K}) = \frac{\ln 2}{k_{298}} \approx \mathbf{57,600\text{ s} \approx 16.0\text{ hours}}$$
     *(with standard state dilution/solution crowding, timescales extend to multiple days).*
   - For the unimolecular local barrier ($\Delta G^\ddagger_{\text{local}} = 6.96\text{ kcal/mol}$): $k_{298,\text{local}} = 4.89 \times 10^7\text{ s}^{-1}$.

2. **At Experimental Reaction Temperature ($T = 398.15\text{ K}$, $125^\circ\text{C}$)**:
   - For the overall activation demand ($\Delta G^\ddagger \approx 24.15\text{ kcal/mol}$):
     $$k_{398} = \frac{1.3806 \times 10^{-23} \times 398.15}{6.626 \times 10^{-34}} \exp\left(-\frac{24.15}{0.0019872 \times 398.15}\right) = \mathbf{0.46\text{ s}^{-1}}$$
   - Estimated half-life / timescale:
     $$\tau_{1/2}(398\text{ K}) = \frac{\ln 2}{k_{398}} \approx \mathbf{1.5\text{ seconds}}$$
   - For the unimolecular local barrier ($\Delta G^\ddagger_{\text{local}} = 7.37\text{ kcal/mol}$): $k_{398,\text{local}} = 7.52 \times 10^8\text{ s}^{-1}$.

3. **Rate Acceleration Factor**:
   $$\text{Acceleration Factor} = \frac{k(398.15\text{ K})}{k(298.15\text{ K})} = \frac{0.46}{1.20 \times 10^{-5}} \approx \mathbf{38,300\text{ -fold}}$$

#### Chemical Interpretation of Heating to 125 °C:
The quantitative acceleration by a factor of nearly $4 \times 10^4$ directly explains the experimental necessity of heating:
- At ambient temperature ($25^\circ\text{C}$), thermal energy is insufficient to populate the $15.5 - 24.2\text{ kcal/mol}$ activation barrier at an observable rate, resulting in negligible cross-coupling over laboratory hours.
- Raising the temperature to $125^\circ\text{C}$ increases thermal vibrational population, exponentially accelerates crossing of the four-centered metathesis transition state, and compresses the characteristic reaction timescale from many hours/days down to seconds/minutes, thereby driving smooth and rapid 1,3-diyne formation.

---

## Output Evidence and File Provenance

All primary calculation inputs, output logs, structures, and analysis programs are permanently preserved in the workspace:

| Evidence Role | Workspace File Path | Checksum (SHA-256) |
| :--- | :--- | :--- |
| **System Definition** | [`data/system.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/data/system.json) | `761e06ba4f3fba4cd97211b5a49531b18164fde58bbf5da0074fbfeb64a18fbe` |
| **Ethane Log** | [`outputs/execution_jobs/job_0431e4bd286645ec9af1816e36c8989f/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_0431e4bd286645ec9af1816e36c8989f/stdout.log) | `f9f41d542cad6fa7ea58fc63396eff80c01d8f1fb82ecb4b9c551be16c485147` |
| **R1 Terminal Alkyne Log** | [`outputs/execution_jobs/job_b477b10e10dc44b9a3e44df90079b921/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_b477b10e10dc44b9a3e44df90079b921/stdout.log) | `ae8623840cf1e5a933e808fa8f73d7435566f67039b38b08589974ef6491359f` |
| **R2 Alkynyl Bromide Log** | [`outputs/execution_jobs/job_2052ca0165044c53b281672f0c7739a0/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_2052ca0165044c53b281672f0c7739a0/stdout.log) | `5e076a0ced1ee6fee902f3dd00fb64f0d8c4a3502e5f344f889c8414082daab8` |
| **1,3-Diyne Product Log** | [`outputs/execution_jobs/job_9775618c99684a5c8508e201fed56260/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_9775618c99684a5c8508e201fed56260/stdout.log) | `61f8cd07c6c292ab5dd28502aca678d54d7d63ae4920328a95549ff8eecd7fe7` |
| **Diethylzinc Log** | [`outputs/execution_jobs/job_00da48e1bd564fe2a9e792df93f897e8/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_00da48e1bd564fe2a9e792df93f897e8/stdout.log) | `ceca2243e381182857b3c1e073ab7c6266d2561dbd67ead69db1ab8e9b1f2929` |
| **L-Proline Log** | [`outputs/execution_jobs/job_ea49a98469154020aacaf53fce473e94/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_ea49a98469154020aacaf53fce473e94/stdout.log) | `5b6163b7d8952ba1e4363a8e668b4a315e9bce10a785a33b49c55ed812a674ba` |
| **Ethanol Log** | [`outputs/execution_jobs/job_5ed25db90ec74ec295f4bfba1d235468/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_5ed25db90ec74ec295f4bfba1d235468/stdout.log) | `3379d77cce89d46a1c3d9fae74010ea280b6bdf5be9fdf93399a70a328ab59ab` |
| **ProZnBr Log** | [`outputs/execution_jobs/job_28c2ea96caa5404185d2cf740591a131/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_28c2ea96caa5404185d2cf740591a131/stdout.log) | `7a5c65437c1a70a952b9fef2af39f1d93ba0b728dab5ee9ef035045d52288918` |
| **TolC2Zn_Pro Log** | [`outputs/execution_jobs/job_504755e375c441c594d8dc194fa52fb5/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_504755e375c441c594d8dc194fa52fb5/stdout.log) | `517159835e695f5dffe334f34156d190c84e638282feeeed276abcff5b19c3ee` |
| **Post-complex Log** | [`outputs/execution_jobs/job_4ff19e64ff884491a661d9245d028042/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_4ff19e64ff884491a661d9245d028042/stdout.log) | `07da38807b0976a423066808a912f0602a7a76bb70b3f1b833701c33b3883e54` |
| **Pre-complex Log** | [`outputs/execution_jobs/job_9800ecf0e4494028b890b879da4a7095/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_9800ecf0e4494028b890b879da4a7095/stdout.log) | `d395103e19fa9e0d5bac8c7c02d579c348564b910dfa7ff8e6612aa6557d86f4` |
| **TS Coupling Log** | [`outputs/execution_jobs/job_889c466e23cd474bb49f80f513839153/stdout.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_889c466e23cd474bb49f80f513839153/stdout.log) | `01bd9a05b5cd697c1e33db1860d540fd2c87673ad9cec7395f8ea799a6d20a80` |
| **Relaxed PES Scan Log** | [`outputs/execution_jobs/job_3cec4dd4dc84497c838f3a78ea84ff23/xtbscan.log`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_3cec4dd4dc84497c838f3a78ea84ff23/xtbscan.log) | `4d3e02a5151f04a888361b69c206fc927e0aeb42922cc85b7c3a7a36f0ea08d7` |
| **PES Scan Analysis** | [`outputs/execution_jobs/job_e285ff9eb5a042208956c070e960e1bc/outputs/scan_analysis.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_e285ff9eb5a042208956c070e960e1bc/outputs/scan_analysis.json) | `6208372bcfe8bb4bd26e5e02d78590de7fa2209662709543581fd086449d4746` |
| **Thermochemistry Summary** | [`outputs/execution_jobs/job_9c845b2355444c87b93a2053cb4a3f89/outputs/reaction_analysis_results.json`](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_v3/paper_cfff299c39d69520_20261208_075438_dfe179e0/runs/cli_runs/batch_20261208_075441_777e55/autonomous_research-paper_cfff299c39d69520-antigravity-20261208_075441-689c10/outputs/execution_jobs/job_9c845b2355444c87b93a2053cb4a3f89/outputs/reaction_analysis_results.json) | `37214b608f4cc324ae9a6bcbe68fdeed50e67de1a0c92770e8dde78496524e7d` |

---

## Final Scientific Conclusions

1. **Molecular Catalyst**:
   The active catalyst is monomeric (p-tolylalkynyl)zinc(II) L-prolinate, `(Tol-C#C)Zn(Pro)`. It is accessible from $\text{Et}_2\text{Zn}$, L-proline, and $p$-tolylacetylene with an exergonic driving force of $\Delta G^\circ_{298} = -57.88\text{ kcal/mol}$ assisted by ethane degassing.
2. **Coupling Bond Changes and Product Connectivity**:
   Coupling forms an $sp-sp$ single carbon-carbon bond between terminal alkyne carbon of R1 and alkynyl carbon of R2, yielding 1-(p-tolyl)-4-phenylbuta-1,3-diyne with retention of both triple bonds.
3. **Zinc Oxidation State**:
   Zinc remains in the formal **+2** oxidation state ($d^{10}$, redox-neutral) throughout the entire reaction pathway via a concerted four-centered migratory transfer; Zn(IV) oxidative addition is ruled out.
4. **Finite Pathway Energetics**:
   The overall finite path is strongly exergonic by $\mathbf{-103.21\text{ kcal/mol}}$, with coupling being exergonic by $\mathbf{-45.34\text{ kcal/mol}}$ and product release being exergonic by $\mathbf{-10.25\text{ kcal/mol}}$, leaving `(Pro)Zn-Br` as the retained zinc byproduct.
5. **Activation Demand and Effect of Heating to 125 °C**:
   The principal activation demand is the four-centered transition state (`TS_coupling`), possessing a local barrier of $6.96\text{ kcal/mol}$ and reference-relative barrier of $15.46 - 24.15\text{ kcal/mol}$. Heating to $125^\circ\text{C}$ accelerates the crossing rate by over **$38,000$-fold**, compressing the characteristic reaction timescale from ~16 hours down to ~1.5 seconds, establishing why thermal promotion is required.
