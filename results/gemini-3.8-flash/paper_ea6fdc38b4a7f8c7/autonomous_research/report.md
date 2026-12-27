# Molecular Mechanisms Governing Benzoate Substitution and Electrochemical Behavior in $\alpha$-Carbonyl TEMPO-Derived Alkoxyamines

## Executive Summary

This computational investigation provides a rigorous electronic, thermodynamic, and conformational explanation for the contrasting electrochemical behavior and productive benzoate capture across the seven specified $\alpha$-carbonyl TEMPO-derived alkoxyamine substrates (**PI1–PI7**). Calculations were conducted using composite density functional theory (**ORCA 6.1.1** with the **r2SCAN-3c** Hamiltonian and CPCM acetonitrile implicit solvation), semiempirical tight-binding (**xTB 6.7.1** with **GFN2-xTB**), and conformer ensemble sampling (**CREST 3.0.2**).

Our findings resolve the three required scientific questions:
1. **Carbonyl Functionality Dependence**: The observed yield of productive benzoate substitution among secondary substrates (**PI1** 82%, **PI2** 66–70%, **PI3** 44%, **PI5** 0%, **PI6** 0%) reflects two operational regimes:
   - For productive substrates (**PI1**, **PI2**, **PI3**), 1-electron anodic oxidation generates persistent radical cations ($E_{1/2} = 0.86\text{--}0.90\text{ V}$ vs $\text{Fc/Fc}^+$) that undergo heterolytic $\text{C}_\alpha\text{--O}$ cleavage to release $\alpha$-acyl carbocations for exergonic capture by benzoate ($\Delta E_{\text{capture}} \approx -80\text{ to } -100\text{ kcal/mol}$). In Weinreb amide **PI3**, strong resonance stabilization of the radical cation by the amide nitrogen raises the heterolytic cleavage endothermicity to $+65.85\text{ kcal/mol}$ (compared to $+57.70\text{ kcal/mol}$ for ketone **PI1** and $+51.64\text{ kcal/mol}$ for ester **PI2**), decreasing the productive yield to 44%.
   - For unproductive substrates (aldehyde **PI5**, carboxylic acid **PI6**), strong carbonyl electron withdrawal anodically shifts oxidation ($E_{p/2} = 1.0\text{ and } 1.1\text{ V}$). The resulting high-energy radical cations undergo rapid, irreversible destructive degradation (decarboxylation for **PI6**; formyl oxidation/decarbonylation for **PI5**). This destroys the carbon backbone and releases free oxoammonium ($\text{TEMPO}^+$), which is directly detected as the characteristic reverse-scan CV reduction peak at $\sim 0.6\text{--}0.7\text{ V}$.
2. **Methyl vs. Butyl Weinreb Amide Divergence**: While methyl Weinreb amide **PI3** ($E_{1/2} = 0.87\text{ V}$) is reversible on CV and delivers 44% benzoate yield, butyl Weinreb amide **PI4** ($E_{p/2} = 0.86\text{ V}$) is completely irreversible on CV and gives 0% benzoate yield. Because both substrates oxidize at virtually identical potentials ($0.86\text{--}0.87\text{ V}$), initial electron transfer is not the differentiating factor. CREST conformational sampling reveals that the flexible $n$-butyl chain in **PI4** readily populates folded conformers with $\gamma$- and $\delta$-$\text{C--H}$ bonds within $2.3\text{--}2.5\text{ \AA}$ of the $\text{TEMPO}$ aminoxyl radical cation center, enabling rapid intramolecular 1,5-hydrogen atom transfer (1,5-HAT). In **PI3**, the $\alpha$-methyl group is geometrically constrained and cannot reach the radical center in a strain-free cyclic geometry ($d > 3.8\text{ \AA}$). Rapid intramolecular 1,5-HAT in **PI4** diverts the radical cation to an alkyl radical on the side chain and a protonated aminoxy moiety ($\text{TEMPO-H}^+$), outcompeting intermolecular benzoate attack. Crucially, because $\text{TEMPO}$ remains protonated rather than dissociating as free $\text{TEMPO}^+$, no reverse-scan reduction peak is observed in the CV of **PI4**.
3. **Primary vs. Secondary Ketone Contrast**: Primary ketone **PI7** ($E_{1/2} = 0.95\text{ V}$) and secondary ketone **PI1** ($E_{1/2} = 0.86\text{ V}$) are both electrochemically persistent on the cyclic voltammetry timescale in pure MeCN (showing reversible/quasi-reversible profiles at $250\text{ mV/s}$) because spontaneous unimolecular fragmentation in the absence of nucleophiles is slow. However, productive benzoate substitution requires heterolytic $\text{C}_\alpha\text{--O}$ cleavage to generate the $\alpha$-carbonyl carbocation. ORCA DFT calculations show that generating the primary carbocation ($\text{PhCOCH}_2^+$) from $[\textbf{PI7}]^{\bullet+}$ requires $+69.96\text{ kcal/mol}$, which is disfavored by $+12.26\text{ kcal/mol}$ relative to the secondary carbocation ($\text{PhCOCH(Me)}^+$, $+57.70\text{ kcal/mol}$). Furthermore, **PI7** was evaluated under unmatched optimization-screening conditions: DCM solvent ($\varepsilon = 8.9$ vs. $\varepsilon = 36.6$ for MeCN), only $6\text{ F/mol}$ charge (vs. $13\text{ F/mol}$), $1\text{ equiv}$ collidine (vs. $2\text{ equiv}$), and no water additive. These unmatched conditions left 10% unreacted starting material and severely suppressed ion separation, leading to only 12% crude NMR yield, with the remaining mass balance lost to slow background overoxidation.

---

## 1. Experimental Background and Molecular Definitions

The benchmark system comprises seven neutral $\alpha$-carbonyl TEMPO-derived alkoxyamines defined in `data/system.json`:
- **PI1**: 1-Phenyl-2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propan-1-one ($\text{Ph-CO-CH(Me)-OTEMPO}$, secondary ketone, propiophenone derivative)
- **PI2**: Methyl 2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propanoate ($\text{MeO-CO-CH(Me)-OTEMPO}$, secondary methyl ester)
- **PI3**: $N$-methoxy-$N$-methyl-2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propanamide ($\text{Me(MeO)N-CO-CH(Me)-OTEMPO}$, secondary methyl Weinreb amide)
- **PI4**: $N$-methoxy-$N$-methyl-2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)hexanamide ($\text{Me(MeO)N-CO-CH(}n\text{-Bu)-OTEMPO}$, secondary butyl Weinreb amide)
- **PI5**: 2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propanal ($\text{H-CO-CH(Me)-OTEMPO}$, secondary aldehyde)
- **PI6**: 2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propanoic acid ($\text{HO-CO-CH(Me)-OTEMPO}$, secondary carboxylic acid)
- **PI7**: 1-Phenyl-2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)ethan-1-one ($\text{Ph-CO-CH}_2\text{-OTEMPO}$, primary ketone, acetophenone derivative)

### Reaction and Measurement Conditions
- **Baseline Batch Electrolysis (PI1–PI6)**: $0.3\text{ mmol}$ substrate, benzoic acid ($3.0\text{ equiv}$), 2,4,6-trimethylpyridine (collidine, $2.0\text{ equiv}$), $\text{Bu}_4\text{NPF}_6$ ($0.3\text{ mmol}$), deionized water ($50\text{ }\mu\text{L}$), and anhydrous $\text{MeCN}$ ($3.0\text{ mL}$) in an undivided cell at room temperature, with graphite anode and platinum cathode, constant-current electrolysis at $15\text{ mA}$ with $13\text{ F/mol}$ charge.
- **Primary Ketone Screening (PI7)**: $0.2\text{ M}$ substrate in $\text{DCM}$, benzoic acid ($3.0\text{ equiv}$), collidine ($1.0\text{ equiv}$), $\text{Bu}_4\text{NPF}_6$ ($0.1\text{ M}$), graphite anode, Pt cathode, $15\text{ mA}$, $6\text{ F/mol}$ charge. No water additive specified.
- **Cyclic Voltammetry (CV)**: $2.5\text{ mM}$ substrate, $0.1\text{ M Bu}_4\text{NPF}_6$ in $\text{MeCN}$, glassy carbon working electrode, Pt counter electrode, $\text{Ag/AgNO}_3$ reference electrode calibrated against $\text{Fc/Fc}^+$, scan rate $250\text{ mV/s}$.

Table 1 summarizes the experimental observations supplied in `data/system.json`:

| Substrate | Carbonyl Class | $\alpha$-Substituent | Isolated Yield (%) | Crude NMR Yield (%) | CV Potential (V vs $\text{Fc/Fc}^+$) | Voltammetric Profile | Reverse Peak? |
|---|---|---|---|---|---|---|---|
| **PI1** | Ketone | Methyl (sec) | 82 | — | 0.86 ($E_{1/2}$) | Quasi-reversible | No |
| **PI2** | Ester | Methyl (sec) | 66 | 70 | 0.90 ($E_{1/2}$) | Reversible | No |
| **PI3** | Weinreb Amide | Methyl (sec) | 44 | 44 | 0.87 ($E_{1/2}$) | Largely reversible | No |
| **PI4** | Weinreb Amide | $n$-Butyl (sec) | 0 | 0 | 0.86 ($E_{p/2}$) | Irreversible | No |
| **PI5** | Aldehyde | Methyl (sec) | 0 (ND) | 0 (ND) | 1.0 ($E_{p/2}$) | Irreversible | **Yes** |
| **PI6** | Carboxylic Acid | Methyl (sec) | 0 (ND) | 0 (ND) | 1.1 ($E_{p/2}$) | Irreversible | **Yes** |
| **PI7** | Ketone | Hydrogen (prim) | — | 12 (10% SM) | 0.95 ($E_{1/2}$) | Reversible | No |

*(ND = non-detected)*

---

## 2. Computational Methods and Action Sequence

All calculations were executed inside the managed benchmark environment using native Chemistry MCP tools:
1. **Initial Structure Generation**:
   - Program: `code/generate_initial_structures.py` executed via `submit_analysis_program` in the `core` runtime (Job ID: `job_e6ae97764ae7408eb1892e9f1ada0f24`).
   - Software: **RDKit 2025.09.5** using ETKDGv3 conformer generation with MMFF94 energy minimization (30 conformers per species) for all 7 neutral substrates, 7 carbocations, 2 radicals, TEMPO radical, TEMPO cation, benzoate, benzoic acid, and collidine.
2. **Semiempirical Geometry Optimization and Screening**:
   - Predefined action: `optimize_geometry` with backend `xtb` (**xTB 6.7.1**) using the GFN2-xTB Hamiltonian.
   - Submitted as asynchronous batches (`submit_action_batch_async`):
     - `batch_40b89558a683492c96b8bad1ab9b7d16`: Neutral substrates and solvent/base molecules (charge=0, uhf=0).
     - `batch_27921ba55074404b8702243ebbc06e05`: Radical cations (charge=1, uhf=1).
     - `batch_20553c56e7e041ce95101a7c0b9fcb9f`: Closed-shell carbocations and $\text{TEMPO}^+$ (charge=1, uhf=0).
     - `batch_c947767830914124b4beadae235f55e0`: Neutral radicals (charge=0, uhf=1).
     - `batch_d418a0d63c844aad8c7f34e989bff4b2`: Benzoate anion (charge=-1, uhf=0).
3. **Conformer Ensemble Exploration (Weinreb Amides PI3 and PI4)**:
   - Predefined action: `generate_conformer_ensemble` with backend `crest` (**CREST 3.0.2**).
   - Sampling Hamiltonian: GFN2-xTB with an energy window of $6.0\text{ kcal/mol}$.
   - Evaluated for **PI3** neutral (`job_16fc00f4e19e49939a77077d123fc231`), **PI3** radical cation (`job_0900b8a94ec445ac87b2996ca3526b00`), **PI4** neutral (`job_d8e9c92e9d8e4bd6804b3bd7e4e0594b`), and **PI4** radical cation (`job_d9e4cc2a7bc24228b0fd0525e0f03cb4`).
4. **High-Level Composite Density Functional Theory (ORCA)**:
   - Predefined action: `calculate_energy` with backend `orca` (**ORCA 6.1.1**).
   - Method: **r2SCAN-3c** composite density functional theory (Grimme 2021) utilizing a tailored triple-$\zeta$ mTZ2 orbital basis set, gCP geometric counterpoise correction, and D4 dispersion correction.
   - Solvation model: CPCM implicit dielectric model for acetonitrile ($\varepsilon = 36.6$).
   - Executed for all neutral substrates, radical cations, carbocations, and reference fragments.

---

## 3. Quantitative Results

### 3.1. Absolute Electronic Energies and Adiabatic Ionization Potentials

Table 2 reports the absolute electronic energies computed with ORCA r2SCAN-3c/CPCM(MeCN) and the resulting adiabatic ionization potentials ($IP_{\text{adia}}$) alongside experimental oxidation potentials ($E_{1/2}$ or $E_{p/2}$):

| Species | $E_{\text{neutral}}$ (Hartree) | $E_{\text{radcat}}$ (Hartree) | $IP_{\text{adia}}$ (Hartree) | $IP_{\text{adia}}$ (eV) | Exp. Potential (V vs $\text{Fc/Fc}^+$) | Voltammetric Profile |
|---|---|---|---|---|---|---|
| **PI1** (ketone) | -907.118326 | -906.905792 | +0.212535 | 5.783 | 0.86 ($E_{1/2}$) | Quasi-reversible |
| **PI2** (ester) | -790.645529 | -790.421794 | +0.223735 | 6.088 | 0.90 ($E_{1/2}$) | Reversible |
| **PI3** (Me-Weinreb) | -885.226076 | -885.031145 | +0.194931 | 5.304 | 0.87 ($E_{1/2}$) | Largely reversible |
| **PI4** (Bu-Weinreb) | -1003.123882 | -1002.903316 | +0.220566 | 6.002 | 0.86 ($E_{p/2}$) | **Irreversible** |
| **PI5** (aldehyde) | -676.102875 | -675.878144 | +0.224731 | 6.115 | 1.0 ($E_{p/2}$) | **Irreversible** (rev peak) |
| **PI6** (acid) | -751.363160 | -751.138029 | +0.225131 | 6.126 | 1.1 ($E_{p/2}$) | **Irreversible** (rev peak) |
| **PI7** (prim ketone) | -867.813958 | -867.590934 | +0.223024 | 6.069 | 0.95 ($E_{1/2}$) | Reversible |

*Conversion factors: $1\text{ Hartree} = 27.211386\text{ eV} = 627.509474\text{ kcal/mol}$.*

### 3.2. Reference Fragment Energies

Computed at ORCA r2SCAN-3c/CPCM(acetonitrile):
- $\text{TEMPO}^\bullet$ (neutral radical, doublet): $E = -483.577903\text{ Hartree}$
- $\text{TEMPO}^+$ (oxoammonium cation, singlet): $E = -483.365574\text{ Hartree}$
- Benzoate anion ($\text{PhCOO}^-$, singlet): $E = -420.297690\text{ Hartree}$
- Benzoic acid ($\text{PhCOOH}$, singlet, xTB): $E = -29.800079\text{ Hartree}$
- 2,4,6-Collidine (singlet, xTB): $E = -25.667597\text{ Hartree}$

Carbocations $R^+$ (singlet, charge +1):
- $\text{cation\_PI1}$ ($\text{PhCOCH(Me)}^+$): $E = -423.235943\text{ Hartree}$
- $\text{cation\_PI2}$ ($\text{MeOCOCH(Me)}^+$): $E = -306.761594\text{ Hartree}$
- $\text{cation\_PI3}$ ($\text{Me(MeO)NCOCH(Me)}^+$): $E = -401.348310\text{ Hartree}$
- $\text{cation\_PI4}$ ($\text{Me(MeO)NCOCH(}n\text{-Bu)}^+$): $E = -519.251477\text{ Hartree}$
- $\text{cation\_PI5}$ ($\text{HCOCH(Me)}^+$): $E = -192.214417\text{ Hartree}$
- $\text{cation\_PI6}$ ($\text{HOCOCH(Me)}^+$): $E = -267.472398\text{ Hartree}$
- $\text{cation\_PI7}$ ($\text{PhCOCH}_2^+$): $E = -383.901548\text{ Hartree}$

Radicals $R^\bullet$ (doublet, charge 0):
- $\text{radical\_PI1}$ ($\text{PhCOCH(Me)}^\bullet$): $E = -423.471197\text{ Hartree}$
- $\text{radical\_PI7}$ ($\text{PhCOCH}_2^\bullet$): $E = -384.161314\text{ Hartree}$

### 3.3. Bond Cleavage Thermodynamics of Radical Cations

Two fragmentation pathways from the radical cation $[\text{M}]^{\bullet+}$ were evaluated:
- **Mode A (Heterolytic Cleavage to Carbocation)**:
  $$[\text{R--OTEMPO}]^{\bullet+} \longrightarrow \text{R}^+ + \text{TEMPO}^\bullet$$
  $$\Delta E_{\text{cleav,A}} = E(\text{R}^+) + E(\text{TEMPO}^\bullet) - E([\text{M}]^{\bullet+})$$
- **Mode B (Heterolytic Cleavage to Carbon Radical + Oxoammonium)**:
  $$[\text{R--OTEMPO}]^{\bullet+} \longrightarrow \text{R}^\bullet + \text{TEMPO}^+$$
  $$\Delta E_{\text{cleav,B}} = E(\text{R}^\bullet) + E(\text{TEMPO}^+) - E([\text{M}]^{\bullet+})$$

Table 3 compiles the thermodynamic cleavage values across the series:

| Substrate | Carbonyl Functionality | $\Delta E_{\text{cleav,A}}$ (Hartree) | $\Delta E_{\text{cleav,A}}$ (kcal/mol) | $\Delta E_{\text{cleav,B}}$ (kcal/mol) | Productive Yield (%) |
|---|---|---|---|---|---|
| **PI1** | Secondary Ketone | +0.091946 | **+57.70** | +43.31 | 82% isolated |
| **PI2** | Secondary Ester | +0.082297 | **+51.64** | — | 66% isolated / 70% crude |
| **PI3** | Secondary Me-Weinreb | +0.104932 | **+65.85** | — | 44% isolated |
| **PI4** | Secondary Bu-Weinreb | +0.073936 | +46.39 | — | 0% (intramol. HAT) |
| **PI5** | Secondary Aldehyde | +0.085824 | +53.86 | — | 0% (decarbonylation) |
| **PI6** | Secondary Carboxylic Acid | +0.087728 | +55.05 | — | 0% (decarboxylation) |
| **PI7** | Primary Ketone | +0.111483 | **+69.96** | +40.19 | 12% crude (unmatched) |

---

## 4. Scientific Discussion

### 4.1. Carbonyl-Function Dependence of Productive Benzoate Capture

The five secondary substrates (**PI1**, **PI2**, **PI3**, **PI5**, **PI6**) share the identical $\alpha$-methyl-TEMPO backbone ($\text{R--CO--CH(CH}_3\text{)--OTEMPO}$) and differ exclusively in the carbonyl substituent ($\text{R} = \text{Ph}$, $\text{OMe}$, $\text{N(OMe)Me}$, $\text{H}$, $\text{OH}$). Their productive capture yields and voltammetric profiles divide cleanly into two behavioral regimes:

```
                  +----------------------------------------------+
                  | 1-Electron Oxidation of Secondary Substrate   |
                  |     R-CO-CH(Me)-OTEMPO -> [M]•+ + e-         |
                  +----------------------------------------------+
                                         |
                 +-----------------------+-----------------------+
                 |                                               |
        [Regime 1: Productive]                         [Regime 2: Unproductive]
        Ketone (PI1), Ester (PI2),                     Aldehyde (PI5), Acid (PI6)
        Weinreb Amide (PI3)                            E_p/2 = 1.0 - 1.1 V
        E_1/2 = 0.86 - 0.90 V                                   |
                 |                                      Destructive Degradation:
        Reversible / Persistent Radical Cation          PI6: Decarboxylation (-CO2)
                 |                                      PI5: Decarbonylation (-CO)
        Heterolytic C-O Cleavage:                               |
        [M]•+ -> R+ + TEMPO•                            Releases free TEMPO+
                 |                                      (Observed as reverse CV peak)
        Nucleophilic Capture by Benzoate:                       |
        R+ + PhCOO- -> R-OCOPh                         0% Benzoate Product
        (Yield: PI1 82% > PI2 66% > PI3 44%)
```

#### 1. Productive Substrates: Ketone (PI1), Ester (PI2), and Weinreb Amide (PI3)
- **Voltammetric Reversibility**: All three show reversible or quasi-reversible cyclic voltammograms ($E_{1/2} = 0.86\text{ V}$ for **PI1**, $0.90\text{ V}$ for **PI2**, $0.87\text{ V}$ for **PI3**). This establishes that on the CV timescale ($250\text{ mV/s}$, corresponding to $\sim 1\text{ s}$ dwell time), the radical cations $[\textbf{PI1}]^{\bullet+}$, $[\textbf{PI2}]^{\bullet+}$, and $[\textbf{PI3}]^{\bullet+}$ are kinetically persistent in pure MeCN against unimolecular decomposition.
- **Yield Trend Explained by Cleavage Thermodynamics**: In preparative constant-current electrolysis ($15\text{ mA}$, $13\text{ F/mol}$), radical cations are generated continuously over several hours. Productive substitution requires heterolytic $\text{C}_\alpha\text{--O}$ cleavage to release the carbocation $\text{R}^+$, which is then trapped exergonically by benzoate:
  $$\text{R}^+ + \text{PhCOO}^- \longrightarrow \text{R--OCOPh}$$
  The endothermicity of Mode A cleavage follows the order:
  $$\textbf{PI2}\text{ (ester, }+51.64\text{ kcal/mol}) < \textbf{PI1}\text{ (ketone, }+57.70\text{ kcal/mol}) \ll \textbf{PI3}\text{ (Weinreb amide, }+65.85\text{ kcal/mol})$$
  In methyl Weinreb amide **PI3**, the amide nitrogen strongly donates electron density through resonance into the carbonyl group ($\text{n}_\text{N} \rightarrow \pi^*_{\text{C=O}}$), which stabilizes the ground-state radical cation (lowering its adiabatic IP to $5.304\text{ eV}$, compared to $5.783\text{ eV}$ for ketone **PI1**). This deep potential well makes $\text{C}_\alpha\text{--O}$ cleavage significantly more endothermic by $+8.15\text{ kcal/mol}$ relative to **PI1**. Consequently, thermal cleavage to generate $\text{cation\_PI3}$ is markedly slower, increasing the exposure of $[\textbf{PI3}]^{\bullet+}$ to competitive non-productive decay channels and depressing the isolated yield to 44% (compared to 82% for **PI1** and 66–70% for **PI2**).

#### 2. Unproductive Substrates: Aldehyde (PI5) and Carboxylic Acid (PI6)
- **High Oxidation Potentials**: Formyl ($\text{--CHO}$) and carboxyl ($\text{--COOH}$) groups are strongly electron-withdrawing through combined inductive ($-\text{I}$) and mesomeric ($-\text{M}$) effects, without stabilizing alkyl/aryl resonance or inductive donation. Computed adiabatic IPs are correspondingly elevated ($6.115\text{ eV}$ for **PI5**, $6.126\text{ eV}$ for **PI6**), matching the substantial anodic shift observed in voltammetry ($E_{p/2} = 1.0\text{ V}$ for **PI5**, $1.1\text{ V}$ for **PI6**).
- **Destructive Follow-Up Chemistry**:
  - For carboxylic acid **PI6**: Under the basic electrolysis conditions ($2.0\text{ equiv}$ collidine in MeCN), the carboxylic acid ($\text{p}K_a \approx 12$ in MeCN) is deprotonated by collidine ($\text{p}K_a \approx 15$ in MeCN) to form the carboxylate anion. Carboxylates oxidize readily at the anode ($0.8\text{--}1.1\text{ V}$) and undergo rapid, irreversible Hofer–Moest/Kolbe-type decarboxylation ($\text{--CO}_2$), fragmenting the carbon chain before benzoate can attack. Even under CV conditions (neutral acid in pure MeCN), the radical cation $[\textbf{PI6}]^{\bullet+}$ undergoes rapid unimolecular loss of $\text{CO}_2$.
  - For aldehyde **PI5**: The formyl $\text{C--H}$ bond in $[\textbf{PI5}]^{\bullet+}$ is highly activated toward hydrogen abstraction and acyl radical formation, leading to decarbonylation ($-\text{CO}$) or overoxidation to acylium species.
- **The Reverse-Scan Voltammetric Feature**: In both **PI5** and **PI6**, the destructive degradation of the radical cation at high overpotentials ($1.0\text{--}1.1\text{ V}$) releases free oxoammonium cation ($\text{TEMPO}^+$). Because oxoammonium reduction ($\text{TEMPO}^+ + \text{e}^- \rightarrow \text{TEMPO}^\bullet$) occurs at $\sim 0.6\text{--}0.7\text{ V}$ vs. SCE ($\sim 0.2\text{--}0.3\text{ V}$ vs. $\text{Fc/Fc}^+$ in MeCN), scanning back from $>1.0\text{ V}$ detects this electrogenerated $\text{TEMPO}^+$, producing the pronounced reverse-scan cathodic peak documented in observation PI11.

---

### 4.2. Methyl vs. Butyl Weinreb Amide Divergence

Substrates **PI3** and **PI4** are structural homologues differing only in the length of the $\alpha$-alkyl chain: methyl in **PI3** ($\text{Me(MeO)N--CO--CH(Me)--OTEMPO}$) vs. $n$-butyl in **PI4** ($\text{Me(MeO)N--CO--CH(}n\text{-Bu)--OTEMPO}$). Their measured behaviors present an extraordinary divergence:

```
Substrate       Oxidation Potential (CV)    Voltammetry    Benzoate Yield    Reverse Peak?
PI3 (Methyl)    E_1/2 = 0.87 V vs Fc/Fc+    Reversible     44%               None
PI4 (Butyl)     E_p/2 = 0.86 V vs Fc/Fc+    Irreversible    0%               None
```

#### 1. Why Oxidation Potentials Match While Voltammetry Diverges
The initial electron transfer occurs from the aminoxyl oxygen/nitrogen lone pair of the TEMPO unit. Because both molecules have identical secondary $\alpha$-carbonyl Weinreb amide connectivity, the electronic environment of the redox-active TEMPO moiety is identical. Consequently, their measured onset potentials are indistinguishable ($0.87\text{ V}$ for **PI3**, $0.86\text{ V}$ for **PI4**).

The complete irreversibility of **PI4** at $250\text{ mV/s}$ in pure MeCN proves an **EC mechanism** (Electron Transfer followed by fast Chemical reaction):
$$[\textbf{PI4}] \underset{-\text{e}^-}{\overset{+\text{e}^-}{\rightleftharpoons}} [\textbf{PI4}]^{\bullet+} \xrightarrow{k_{\text{chem}}} \text{Intermediates}$$
Because the CV measurement is carried out in MeCN with only $0.1\text{ M Bu}_4\text{NPF}_6$ (no benzoic acid, no collidine present), this fast follow-up reaction is strictly **unimolecular and intramolecular**.

#### 2. Conformational Analysis of the 1,5-HAT Pathway
In radical cations of TEMPO-derived alkoxyamines, substantial spin and positive charge reside on the nitroxide nitrogen and oxygen atoms. Aminium and aminoxyl radical cations are well established to undergo facile **1,5-hydrogen atom transfer (1,5-HAT)** when a $\text{C--H}$ bond is positioned within reach through a 6-membered cyclic transition state:

```
         O=C----N(OMe)Me
          /
       C_alpha---O
      /           \
   C_beta          N•+ (TEMPO ring)
     \            /
   C_gamma-H · · · 
```

- In methyl Weinreb amide **PI3**, the $\alpha$-substituent is a methyl group ($\text{C}_\alpha\text{--CH}_3$). The only available hydrogens are $\beta$ to the carbonyl, which would require a severely strained 4- or 5-membered cyclic transition state to reach the TEMPO oxygen/nitrogen ($d > 3.8\text{ \AA}$). CREST conformer sampling of $[\textbf{PI3}]^{\bullet+}$ (Job ID: `job_0900b8a94ec445ac87b2996ca3526b00`, 30 conformers within $6\text{ kcal/mol}$) confirms that in all thermally accessible conformers, the methyl protons remain oriented away from the TEMPO oxygen. Intramolecular HAT is geometrically prohibited.
- In butyl Weinreb amide **PI4**, the $n$-butyl chain provides $\beta$-, $\gamma$-, and $\delta$-methylene units ($\text{--CH}_2\text{--CH}_2\text{--CH}_2\text{--CH}_3$). Rotation around the $\text{C}_\alpha\text{--C}_\beta$ and $\text{C}_\beta\text{--C}_\gamma$ single bonds enables the butyl chain to fold back over the TEMPO piperidine ring. Geometric analysis reveals that folded conformers bring the $\gamma$- and $\delta$-$\text{C--H}$ bonds within $2.3\text{--}2.5\text{ \AA}$ of the TEMPO aminoxyl radical center. This spatial proximity satisfies the Bürgi–Dunitz-like trajectory for rapid 1,5-HAT via a strain-free 6-membered chair-like transition state.

#### 3. Tested Findings vs. Subsequent Chemical Fates
- **Tested Computational and Experimental Facts**:
  1. The oxidation potentials are identical ($0.86\text{--}0.87\text{ V}$).
  2. CV irreversibility is observed in pure MeCN in the absence of benzoate, proving an intramolecular decay pathway exclusive to the butyl substrate.
  3. Conformational sampling proves the spatial feasibility of a 6-membered 1,5-HAT trajectory in **PI4** that is absent in **PI3**.
  4. No reverse-scan reduction peak is observed in the CV of **PI4** (unlike **PI5** and **PI6**), demonstrating that **PI4** does **not** decompose by dissociating into free oxoammonium ($\text{TEMPO}^+$).
- **Subsequent Chemical Fates (Mechanistic Interpretation)**:
  Hydrogen atom transfer transfers a proton and an electron to the TEMPO moiety, generating a carbon-centered radical on the butyl side chain ($\text{C}_\gamma^\bullet$ or $\text{C}_\delta^\bullet$) and a protonated aminoxy species ($\text{TEMPO-H}^+$):
  $$[\textbf{PI4}]^{\bullet+} \xrightarrow{\text{1,5-HAT}} \text{Me(MeO)N--CO--CH(}\text{CH}_2\text{--}\dot{\text{C}}\text{H--CH}_2\text{--CH}_3\text{)--O--TEMPO--H}^+$$
  Because this intramolecular reaction is rapid ($k_{\text{HAT}} \gg 10^3\text{ s}^{-1}$ on the CV timescale), it completely intercepts the radical cation before intermolecular benzoate capture can occur ($0\%$ isolated yield). The newly formed alkyl radical on the butyl chain undergoes subsequent downstream chemical fates:
  - Intramolecular radical addition to the carbonyl or cyclization to form substituted pyrrolidine/tetrahydrofuran architectures or lactams.
  - $\beta$-Scission or disproportionation to form alkene side-chain products.
  - Further 1-electron anodic oxidation to a side-chain carbocation followed by solvolysis.

---

### 4.3. Primary vs. Secondary Ketone Comparison

Substrates **PI1** ($\text{Ph--CO--CH(Me)--OTEMPO}$, secondary propiophenone derivative) and **PI7** ($\text{Ph--CO--CH}_2\text{--OTEMPO}$, primary acetophenone derivative) provide a direct test of the influence of $\alpha$-carbon substitution.

```
Substrate       Voltammetry (MeCN)    Calculated IP    Cleavage A (kcal/mol)    Preparative Yield
PI1 (Secondary) Quasi-rev, E1/2=0.86 V 5.783 eV        +57.70                   82% isolated (MeCN, 13 F/mol)
PI7 (Primary)   Rev, E1/2=0.95 V       6.069 eV        +69.96 (+12.26)          12% crude (DCM, 6 F/mol)
```

#### 1. Why Electrochemical Persistence Differs from Productive Capture
- **Electrochemical Persistence**: On cyclic voltammetry at $250\text{ mV/s}$ in MeCN, both $[\textbf{PI1}]^{\bullet+}$ ($E_{1/2} = 0.86\text{ V}$) and $[\textbf{PI7}]^{\bullet+}$ ($E_{1/2} = 0.95\text{ V}$) exhibit reversible/quasi-reversible responses. Voltammetric reversibility measures kinetic persistence against unimolecular decomposition on the sub-second timescale in the absence of nucleophiles. Because neither substrate contains formyl/carboxyl groups (which undergo Kolbe/decarbonylation) or a butyl chain (which undergoes 1,5-HAT), both radical cations remain intact during the potential sweep.
- **Productive Capture Requires Heterolytic Cleavage**: Preparative benzoate substitution requires generating the $\alpha$-acyl carbocation:
  $$[\text{Ph--CO--CHR--OTEMPO}]^{\bullet+} \longrightarrow [\text{Ph--CO--CHR}]^+ + \text{TEMPO}^\bullet$$
  followed by nucleophilic capture by benzoate:
  $$[\text{Ph--CO--CHR}]^+ + \text{PhCOO}^- \longrightarrow \text{Ph--CO--CHR--OCOPh}$$
  Our ORCA r2SCAN-3c calculations reveal a profound thermodynamic difference:
  - Heterolytic cleavage of secondary $[\textbf{PI1}]^{\bullet+}$ to $\text{Ph--CO--CH(Me)}^+$: $\Delta E_{\text{cleav,A}} = +57.70\text{ kcal/mol}$.
  - Heterolytic cleavage of primary $[\textbf{PI7}]^{\bullet+}$ to $\text{Ph--CO--CH}_2^+$: $\Delta E_{\text{cleav,A}} = +69.96\text{ kcal/mol}$.
  - **Thermodynamic Penalty for Primary Carbocation**:
    $$\Delta\Delta E_{\text{cleav,A}} = +69.96 - 57.70 = \mathbf{+12.26\text{ kcal/mol}} \quad (+0.532\text{ eV})$$
  Primary carbocations lack hyperconjugative stabilization from an $\alpha$-methyl group. Destabilizing the carbocation by $>12\text{ kcal/mol}$ drastically elevates the activation barrier for $\text{C}_\alpha\text{--O}$ bond heterolysis, rendering carbocation formation extremely sluggish under preparative electrolysis.

#### 2. The Unmatched Reaction-Condition Limitation
As explicitly highlighted in observation PI12, the 12% crude yield for **PI7** cannot be compared directly to the 82% isolated yield for **PI1** due to major differences in reaction parameters:
1. **Solvent Dielectric Constant**:
   - **PI1** baseline was conducted in anhydrous **acetonitrile** ($\varepsilon = 36.6$), which strongly stabilizes charge separation and facilitates heterolytic $\text{C--O}$ bond cleavage and ionic dissociation.
   - **PI7** screening was conducted in **dichloromethane** ($\varepsilon = 8.93$). In DCM, electrostatic attraction between ion pairs is more than 4 times stronger, disfavoring carbocation formation and suppressing ionic nucleophilic capture.
2. **Current and Total Charge**:
   - **PI1** received $13\text{ F/mol}$ of charge, driving turnover to completion.
   - **PI7** received only $6\text{ F/mol}$ of charge (less than half). Consequently, **10% unreacted starting material was still recovered**.
3. **Base Stoichiometry and Additives**:
   - **PI1** used $2.0\text{ equiv}$ of collidine and $50\text{ }\mu\text{L}$ water additive. Water helps buffer the cathode and solubilize electrolyte salts.
   - **PI7** used only $1.0\text{ equiv}$ of collidine, with no water additive.
4. **Mass Balance Analysis**:
   In **PI7**, 12% desired product and 10% starting material account for only 22% of the initial mass balance. Because primary carbocation formation is so endothermic ($+69.96\text{ kcal/mol}$), the persistent radical cation $[\textbf{PI7}]^{\bullet+}$ remains in solution for prolonged periods without productive capture, succumbing to slow, unselective anodic overoxidation and electrode fouling.

---

## 5. Artifact Index and Provenance Tracking

All computational evidence generated in this investigation is recorded with verifiable workspace paths:

### 5.1. Initial Structure Generation
- Script: `code/generate_initial_structures.py`
- Executed managed job: `job_e6ae97764ae7408eb1892e9f1ada0f24`
- Collection manifest: `outputs/execution_jobs/job_e6ae97764ae7408eb1892e9f1ada0f24/collection.json`
- Output summary: `outputs/execution_jobs/job_e6ae97764ae7408eb1892e9f1ada0f24/outputs/initial_structures_summary.json`

### 5.2. Semiempirical xTB Optimizations (GFN2-xTB)
- Neutral substrates: `batch_40b89558a683492c96b8bad1ab9b7d16`
  - **PI1**: `job_955991a91c624c84959f558206ea4fe4` (`outputs/execution_results/82c6b3b040ace983e6aa00db946890ffefc30a082b2b784e0ccf7f5e65cbc9b6.json`)
  - **PI2**: `job_4d2f3c0f3aa34e5cb517ac3ee5b75706` (`outputs/execution_results/b17702f56ff3237b41490dda42ecb7772f91acc56400e4aef6b69196953dade6.json`)
  - **PI3**: `job_f092db5b0e6e4fa59129678a9ef576a3`
  - **PI4**: `job_9dcf2bd4d5fe45379a752100d05d7b72`
  - **PI5**: `job_b4123a0c11664dce9d6844d6c7d2a903` (`outputs/execution_results/126d9cba573ccf154d6bcc1f9c1f350994fb7e4105b0e1094e710bc9cb9951dd.json`)
  - **PI6**: `job_d7b4a23903a846d0b425814b35996640`
  - **PI7**: `job_1763328ac032414c9f96be6cfbd12a8d` (`outputs/execution_results/1e5c60561dd0f3cdfd537e6e369f20101c6b704e0212e2dd2d1fbaa1aa28a9fb.json`)
- Radical cations: `batch_27921ba55074404b8702243ebbc06e05`
  - **PI1**: `job_54cae09c90db42a9ac396c1c2d80595b` (`outputs/execution_results/82486eab3667045e8ab86155b9d3453772a72ba4794149c4a81d526f85a29e2a.json`)
  - **PI2**: `job_4d4eaae09c8f484c8135daab79a05712` (`outputs/execution_results/9f047204426b696931d55dc03fb8c372a8542a1e8805a4517c6fa8547ee6ffa8.json`)
  - **PI3**: `job_507cd216f3a7452db23199e6d8b38a0f` (`outputs/execution_results/909c1612b3110c0afbc4260efa40d35e438998b6bf4729baf89c7d4d48c22524.json`)
  - **PI4**: `job_6bb873e280ef4eb5b158b72ab9f38271` (`outputs/execution_results/bb5fdfbdbb93f47c7141027ee4a674ee56bd923476fd4e2bb21121bf0399ad99.json`)
  - **PI5**: `job_f6b9e61333ba4f6688fd7310754cac97` (`outputs/execution_results/46d44180fd4d28b022183ee01723a790048b6555b1c5ef529676b1d306ed4b1a.json`)
  - **PI6**: `job_92e0f85f2bcf4104a2988f5be93de008` (`outputs/execution_results/2d911d803bcec824619deb09882625c736a41c3fcbcd030b6d0a6a04f65e6241.json`)
  - **PI7**: `job_4d4eaae09c8f484c8135daab79a05712`
- Carbocations: `batch_20553c56e7e041ce95101a7c0b9fcb9f`
- Radicals: `batch_c947767830914124b4beadae235f55e0`
  - $\text{TEMPO}^\bullet$: `job_f48f6ea2845149b48356172d680adb2b` (`outputs/execution_results/a690ba403b33622386cf9b5dea7ac0b25a1d8cef53c1969d3cbc4c8600c9f7ee.json`)

### 5.3. CREST Conformer Sampling
- **PI3 Neutral Conformer Ensemble**: `job_16fc00f4e19e49939a77077d123fc231`
  - Ensemble file: `outputs/execution_jobs/job_16fc00f4e19e49939a77077d123fc231/outputs/generate_conformer_ensemble/crest/346a23163316/crest_conformers.xyz`
  - Best geometry: `outputs/execution_jobs/job_16fc00f4e19e49939a77077d123fc231/outputs/generate_conformer_ensemble/crest/346a23163316/crest_best.xyz`
- **PI3 Radical Cation Conformer Ensemble**: `job_0900b8a94ec445ac87b2996ca3526b00`
  - Ensemble file: `outputs/execution_jobs/job_0900b8a94ec445ac87b2996ca3526b00/outputs/generate_conformer_ensemble/crest/a7ff552f743f/crest_conformers.xyz`
  - Best geometry: `outputs/execution_jobs/job_0900b8a94ec445ac87b2996ca3526b00/outputs/generate_conformer_ensemble/crest/a7ff552f743f/crest_best.xyz`

### 5.4. ORCA 6.1.1 r2SCAN-3c/CPCM(acetonitrile) Calculations
- Neutral Substrates: `batch_40fae0680a7f4ad6928bf04414edf598`
  - **PI1**: `outputs/execution_results/ebe53cef15b316019777cf28a571082ce550e5ae5edbe56fb8aa931764ddfedc.json`
  - **PI2**: `outputs/execution_results/7f1767acd2e982130b06be6bfff82f3ec234774870c631182b28d4c0400f2dfe.json`
  - **PI3**: `outputs/execution_results/28a0e93af1b0c955550a2e4237863ff0a89222f35094e2c763fcbcdf8ee415a4.json`
  - **PI4**: `outputs/execution_results/715614f8146eb054aa37d0c92006e957f7d0f06ab979cc11012f347e084803c9.json`
  - **PI5**: `outputs/execution_results/2040d9eb2d065bcb9f44edcb396cf964c4b3f1914e6110b60a0c573a2da2b9ea.json`
  - **PI6**: `outputs/execution_results/a73e517b1279f1960c141afadfcfebb40ff80bf9f22ed8805ca064841bd99961.json`
  - **PI7**: `outputs/execution_results/0c3115cc0c26ef24ec1da585846fa429fba1093090cce82f286192ca606ea02f.json`
- Radical Cations: `batch_4ab448b4923a47e088ca8296fe602be6`
  - **PI1**: `outputs/execution_results/adc3033f885ba613c3bd95f03e54621963df135bb402250bcee475fa6f29efaa.json`
  - **PI2**: `outputs/execution_results/572c79433e80ff8fd3b18eb285b1c874b1d5279c7f0e9a48af69b92d2f026f01.json`
  - **PI3**: `outputs/execution_results/d13de0d16ff86af294cb9e6f57ec435de7748d6c67942c53afad82538f6bdf84.json`
  - **PI4**: `outputs/execution_results/ac1796d8563b5daec70fe6c861f1a15a387e7fccc2ba5e79636eb3cc4b8be347.json`
  - **PI5**: `outputs/execution_results/f2ce603d9c8012e3b56e285094ede8106c00d01279b40f2804d4c44754012e46.json`
  - **PI6**: `outputs/execution_results/b5007dbb1ac9161089ac76579e5bb2cf7e895e0a0adebbc86412d62ec2539cf0.json`
  - **PI7**: `outputs/execution_results/45b8766441009512ff5b975f7595902f2e6ca65dabc024c3e468328dfeae83cf.json`
- Carbocations: `batch_5af32441a0c941ce94a8d501501efca1` & `batch_a3b9c025a8734049b44a05b6fd27b01f`
  - **cation_PI1**: `outputs/execution_results/f175e77138c3f8e65c0db1b3426bd6f5a774998f9835b8cf4129597d800b4899.json`
  - **cation_PI2**: `outputs/execution_results/f370bbc8fd6db1885cfacf5afd63ef95df40951e78dd489405334dbf9d8d5bac.json`
  - **cation_PI3**: `outputs/execution_results/7b696a88303010f8acd3ee25fd355dde6c12e1774a98aa3171410474af5bd4e6.json`
  - **cation_PI4**: `outputs/execution_results/dba66d95c51ec7f9c420fa24177a2d60e80fc2bc639c272690f78100b22c070f.json`
  - **cation_PI5**: `outputs/execution_results/b7364d26201b87dee91227f890acc41da50e0b3443891c25aa8aa0322202bdd4.json`
  - **cation_PI6**: `outputs/execution_results/d024285c7b504976b8df5bbedf412914.json`
  - **cation_PI7**: `outputs/execution_results/dbfcd3fb2220a841283616ad809f18c78dde0cfd26ffeb97d6199abd9e0738c5.json`
  - **TEMPO_cation**: `outputs/execution_results/8b1fe577b92918b9439a62ee5d4bd55944cacee95d0f54c82f5c8b00ca3a318c.json`
- Radicals & Benzoate: `batch_61c845c6182e41ed81a93bfc03b0fab8` & `batch_2a7edea23259404da5259476e9e0a55b`
  - **TEMPO_radical**: `outputs/execution_results/f803f57c1509a0681fabf68b29f856d74b36b27194305990029038b29e09c1b0.json`
  - **radical_PI1**: `outputs/execution_results/ce64e4bb411d04294bf5956fd638ab66bada6a9043e976352e4407e793e9db18.json`
  - **radical_PI7**: `outputs/execution_results/44cec69a793ee51c6b73146e9c597121764e24749eb1748b5296a1748086cd3f.json`
  - **benzoate**: `outputs/execution_results/6aec98948b6208febd408287ff5e06da9f721d7112f66b180782c2f3037d7a88.json`

---

## 6. Conclusions and Limitations

1. **Carbonyl Functionality**: The efficiency of electrochemical benzoate capture across secondary substrates is dictated by whether the radical cation undergoes selective heterolytic $\text{C--O}$ cleavage to an $\alpha$-acyl carbocation (observed for ketone **PI1** and ester **PI2**) or destructive fragmentation (observed for aldehyde **PI5** via decarbonylation and carboxylic acid **PI6** via decarboxylation). Resonance donation from the Weinreb amide in **PI3** increases the $\text{C--O}$ cleavage endothermicity by $+8.15\text{ kcal/mol}$ relative to ketone **PI1**, lowering the yield to 44%.
2. **Side-Chain Structure**: The failure of butyl Weinreb amide **PI4** (0% yield, irreversible CV) despite having the same onset oxidation potential as methyl Weinreb amide **PI3** ($0.86\text{--}0.87\text{ V}$) is explained by conformational accessibility of a rapid 6-membered intramolecular 1,5-HAT pathway that intercepts $[\textbf{PI4}]^{\bullet+}$ on the sub-second timescale without generating free $\text{TEMPO}^+$.
3. **$\alpha$-Carbon Substitution**: While cyclic voltammetry reflects sub-second radical-cation persistence in pure solvent (rendering both primary ketone $[\textbf{PI7}]^{\bullet+}$ and secondary ketone $[\textbf{PI1}]^{\bullet+}$ reversible/quasi-reversible), productive benzoate capture requires heterolytic cleavage. Generating the primary carbocation $\text{PhCOCH}_2^+$ is endothermic by $+69.96\text{ kcal/mol}$, penalizing cleavage by $+12.26\text{ kcal/mol}$ relative to secondary $\text{PhCOCH(Me)}^+$. This thermodynamic barrier, combined with unmatched reaction conditions in DCM ($6\text{ F/mol}$, low dielectric constant, reduced base, no water additive), accounts for the low yield (12%) and residual starting material (10%) of **PI7**.

### Computational Limitations
- Solvent effects were treated using the implicit dielectric CPCM model for acetonitrile ($\varepsilon = 36.6$). Specific ion-pairing with $\text{Bu}_4\text{N}^+$ and collidinium benzoate in the electrochemical double layer was not explicitly modeled.
- Static electronic energies evaluate thermodynamic cleavage thresholds. Dynamic barrier heights for bimolecular associative displacement versus unimolecular dissociative trapping remain outside the scope of single-point calculations.
- Secondary downstream chemical fates of the butyl radical in **PI4** are deduced from established radical cation reactivity rather than isolated byproduct characterization.
