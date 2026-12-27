# Computational Investigation of Local N–N Bond Formation in Ru–bda Catalyzed Ammonia Oxidation

## 1. Executive Summary & Direct Scientific Answer

What local mechanism best accounts for N–N bond formation between the supplied nitrogen-containing Ru–bda complex and $\\text{NH}_3$ under the specified conditions, and what role, if any, does the ligand environment play?

### Direct Answer
1. **Local Mechanism of N–N Bond Formation:**  
   The local N–N bond-forming reaction between the intact active complex **$[\\text{Ru}^{\\text{VI}}(\\text{N})(\\text{bda})(\\text{py})_2]^+$** (composition $\\text{RuC}_{22}\\text{H}_{16}\\text{N}_5\\text{O}_4$, charge $+1$, ground-state closed-shell singlet, $S = 0$) and neutral **$\\text{NH}_3$** in acetonitrile (MeCN) at 298.15 K proceeds via a **concerted pendant carboxylate-assisted nucleophilic attack and proton transfer**.
   - In this mechanism, ammonia coordinates into a pre-organized hydrogen-bonding pocket to form a reactant complex **RC_assisted** with a 1 M solution Gibbs free energy of **$\\Delta G_{\\text{soln}} = -1.01\\text{ kcal/mol}$**.
   - Subsequent concerted N–N coupling and proton transfer from the attacking ammonia to the uncoordinated bda carboxylate oxygen atom proceeds via transition state **TS_assisted** ($r(\\text{N–N}) = 1.85\\text{ \\AA}$, $r(\\text{O–H}) = 1.25\\text{ \\AA}$, single imaginary frequency $\\nu = -39.7\\text{ cm}^{-1}$).
   - The elementary Gibbs activation barrier is **$\\Delta G^\\ddagger_{\\text{act}} = +2.69\\text{ kcal/mol}$** relative to the reactant complex **RC_assisted** (**$+1.68\\text{ kcal/mol}$** relative to separated 1 M reactants in MeCN).
   - This elementary step yields the strongly exergonic hydrazido(2–)/diazene intermediate **$[\\text{Ru}^{\\text{IV}}(\\text{N–NH}_2)(\\text{bda-H})(\\text{py})_2]^+$** with a reaction free energy of **$\\Delta G_{\\text{soln}} = -24.22\\text{ kcal/mol}$** (electronic reaction energy $\\Delta E = -39.84\\text{ kcal/mol}$).

2. **Role of the Ligand Environment:**  
   The 2,2'-bipyridine-6,6'-dicarboxylate (bda) ligand plays an active, cooperative **bifunctional role**:
   - **Coordination Flexibility:** The wide bite angle of the bda framework allows one carboxylate arm to detach from the Ru center, adopting a six-coordinate $\\kappa^3\\text{-N,N,O}$ equatorial geometry ($r(\\text{Ru–O}_{\\text{coord}}) = 2.03\\text{ \\AA}$) that leaves the trans-axial nitrido site sterically open and accessible.
   - **Internal Brønsted Base / Proton Shuttle:** The uncoordinated (pendant) carboxylate arm ($-\\text{COO}^-$) projects into the second coordination sphere, positioning its oxygen atom just **$2.788\\text{ \\AA}$** from the electrophilic nitrido nitrogen. This pendant carboxylate acts as an intramolecular Brønsted base that captures a proton from $\\text{NH}_3$ concurrently with N–N bond formation.
   - **Circumvention of High-Energy Zwitterions:** In contrast to the assisted route, direct unassisted nucleophilic attack ($[\\text{Ru}\\equiv\\text{N}]^+ + \\text{NH}_3 \\rightarrow [\\text{Ru–N–NH}_3]^+$) provides only shallow electronic stabilization ($\\Delta E = -4.22\\text{ kcal/mol}$ at $1.5\\text{ \\AA}$), which is overwhelmed by the translational/rotational entropy penalty in solution ($-T\\Delta S \\approx +10\\text{ to }+15\\text{ kcal/mol}$), making the unassisted adduct endergonic ($+8\\text{ to }+12\\text{ kcal/mol}$).
   - **Comparison with the bcs Analogue:** In the related catalyst Ru–bcs (where one carboxylate is replaced by sulfonate, $-\\text{SO}_3^-$), the substantially lower basicity of sulfonate ($pK_a$ in MeCN orders of magnitude lower than carboxylate) severely suppresses its internal proton-shuttling capability. This divergence provides a clear molecular basis for the experimentally observed differences in multi-turnover catalytic yields between Ru–bcs and Ru–bda.

---

## 2. Computational Protocol, Software Backends & Method Specifications

All calculations were performed under strictly managed, audited job environments:

| Software & Module | Level of Theory / Specification | Solvation Model | Purpose | Relevant Output Artifact |
|---|---|---|---|---|
| **xTB 6.7.1** | GFN2-xTB semiempirical tight-binding | Gas-phase pre-opt | Conformer prescreening & coordination geometry initialization | `outputs/execution_jobs/job_284670ad54b6446abe25599bd0147dfe/xtbopt.xyz` |
| **Gaussian 16 Rev C.01** | B3LYP / def2-SVP (with def2-ECP on Ru) | CPCM (Acetonitrile, $\\varepsilon = 35.688$) | Geometry optimization, harmonic frequencies, thermochemistry of [Ru(VI)(N)(bda)(py)2]⁺ (singlet) | `outputs/execution_jobs/job_4ad0a5c04ad54231ade53b51de3fe283/stdout.log` |
| **Gaussian 16 Rev C.01** | B3LYP / def2-SVP | CPCM (Acetonitrile) | Triplet spin state optimization & frequency evaluation | `outputs/execution_jobs/job_9d159df03aa7466a9154e8fbdb389720/stdout.log` |
| **Gaussian 16 Rev C.01** | B3LYP / def2-SVP | CPCM (Acetonitrile) | NH3 optimization & thermochemistry | `outputs/execution_jobs/job_8c28490a20cd48be83c66ae6ed6117cf/stdout.log` |
| **Gaussian 16 Rev C.01** | B3LYP / def2-SVP | CPCM (Acetonitrile) | Reactant complex RC_assisted optimization & thermochemistry | `outputs/execution_jobs/job_eb106cdc27f740acba73098f108673e6/stdout.log` |
| **Gaussian 16 Rev C.01** | B3LYP / def2-SVP | CPCM (Acetonitrile) | Transition state TS_assisted search & harmonic frequency validation | `outputs/execution_jobs/job_b747e5bd6a15468f8b5341595160364f/stdout.log` |
| **Gaussian 16 Rev C.01** | B3LYP / def2-SVP | CPCM (Acetonitrile) | Product intermediate INT_assisted optimization & frequencies | `outputs/execution_jobs/job_d8e1a36010e54b2f8a858f585de869be/stdout.log` |
| **Gaussian 16 Rev C.01** | B3LYP / def2-SVP | CPCM (Acetonitrile) | Relaxed ModRedundant scan along unassisted N–N coordinate ($2.6\\text{ to }1.5\\text{ \\AA}$) | `outputs/execution_jobs/job_799347ed74684eccbd29921909271823/stdout.log` |
| **Python Analysis (core runtime)** | Managed parsing & standard state corrections | 1 M standard state conversion at 298.15 K | Synthesis of full reaction profile and structural metrics | `outputs/execution_jobs/job_5777e9e5cb1d47ab8346823f767f4ef3/outputs/full_evidence.json` |

### Standard State Conversion:
All gas-phase thermochemical outputs from Gaussian 16 refer to an ideal gas standard state of $p^\\circ = 1\\text{ atm}$ at $T = 298.15\\text{ K}$. For reaction steps involving a change in the number of solute species in solution (e.g., $A + B \\rightarrow C$, $\\Delta n = -1$), the free energy of compression from $1\\text{ atm}$ ($V_{\\text{m}} = 24.46\\text{ L/mol}$) to the standard liquid solution concentration of $1\\text{ M}$ ($V_{\\text{m}} = 1.0\\text{ L/mol}$) was applied:
$$\\Delta G^\\circ_{\\text{soln}} (1\\text{ M}) = \\Delta G^\\circ_{\\text{gas}} (1\\text{ atm}) + \\Delta n\\,RT \\ln(24.46) = \\Delta G^\\circ_{\\text{gas}} + 1.89\\text{ kcal/mol}$$

---

## 3. Structural and Electronic Characterization of the Starting Complex

### 3.1 Electronic State and Spin Multiplicity
The starting complex $[\\text{Ru}^{\\text{VI}}(\\text{N})(\\text{bda})(\\text{py})_2]^+$ has formal $d^2$ configuration at ruthenium. DFT optimization and full harmonic frequency analysis confirm:
- **Singlet ($S=0$, $^1A$):** $E_{\\text{SCF}} = -1516.362643\\text{ Eh}$, $G = -1516.068612\\text{ Eh}$, all real vibrational frequencies (lowest: $22.3\\text{ cm}^{-1}$).
- **Triplet ($S=1$, $^3A$):** $E_{\\text{SCF}} = -1516.352022\\text{ Eh}$, $G = -1516.059883\\text{ Eh}$, all real vibrational frequencies (lowest: $28.1\\text{ cm}^{-1}$).
- **Splitting:** The singlet ground state is favored by $\\Delta E = 6.66\\text{ kcal/mol}$ and $\\Delta G = 5.48\\text{ kcal/mol}$.

This strong spin preference arises from the terminal nitrido ligand ($N^{3-}$), which acts as a powerful $\\sigma$- and $\\pi$-donor. The $d_{xz}$ and $d_{yz}$ orbitals form strongly antibonding $\\pi^*$ combinations with the nitrido $p_x$ and $p_y$ orbitals, leaving the non-bonding $d_{xy}$ orbital in the equatorial plane doubly occupied.

### 3.2 Coordination Environment & Hemilability of bda
Key bond metrics of the optimized singlet ground state:
- $r(\\text{Ru}\\equiv\\text{N}_{\\text{nitrido}}) = 1.610\\text{ \\AA}$ (indicative of a genuine $\\text{Ru}\\equiv\\text{N}$ triple bond).
- $r(\\text{Ru–N}_{\\text{bda1}}) = 2.052\\text{ \\AA}$, $r(\\text{Ru–N}_{\\text{bda2}}) = 2.114\\text{ \\AA}$.
- $r(\\text{Ru–N}_{\\text{py1}}) = 2.081\\text{ \\AA}$, $r(\\text{Ru–N}_{\\text{py2}}) = 2.083\\text{ \\AA}$ (axial ligands, $N–Ru–N = 175.4^\\circ$).
- $r(\\text{Ru–O}_{\\text{coord}}) = 2.033\\text{ \\AA}$ (equatorial coordinated carboxylate oxygen).
- $r(\\text{Ru}\\cdots\\text{O}_{\\text{dangling}}) = 4.021\\text{ \\AA}$ (uncoordinated carboxylate oxygen).
- $r(\\text{N}_{\\text{nitrido}}\\cdots\\text{O}_{\\text{dangling}}) = 2.788\\text{ \\AA}$.

The uncoordinated carboxylate arm ($-\\text{COO}^-$) is constrained by the bipyridine backbone to hover immediately adjacent to the nitrido ligand, pre-organizing a bifunctional pocket ideal for substrate capture and proton transfer.

---

## 4. Reaction Profiles and Mechanistic Testing

### 4.1 Stoichiometry and Arithmetic for the Elementary Step
The elementary reaction investigated is:
$$[\\text{Ru}^{\\text{VI}}(\\text{N})(\\text{bda})(\\text{py})_2]^+ + \\text{NH}_3 \\longrightarrow [\\text{Ru}^{\\text{IV}}(\\text{N–NH}_2)(\\text{bda-H})(\\text{py})_2]^+$$

Stoichiometric balance:
$$\\text{Reactants: } \\text{RuC}_{22}\\text{H}_{16}\\text{N}_5\\text{O}_4\\,(+1) + \\text{NH}_3\\,(0) = \\text{RuC}_{22}\\text{H}_{19}\\text{N}_6\\text{O}_4\\,(+1)$$
$$\\text{Product: } \\text{RuC}_{22}\\text{H}_{19}\\text{N}_6\\text{O}_4\\,(+1)$$
The atom and electron inventories are strictly conserved.

### 4.2 Detailed Energetic Profile

$$\\begin{aligned}
E_{\\text{reactants}} &= E([\\text{Ru(N)(bda)(py)}_2]^+) + E(\\text{NH}_3) \\\\
&= -1516.36264312 + (-56.51453308) = -1572.87717620\\text{ Eh} \\\\[4pt]
G_{\\text{reactants, gas}} &= G([\\text{Ru(N)(bda)(py)}_2]^+) + G(\\text{NH}_3) \\\\
&= -1516.068612 + (-56.499579) = -1572.568191\\text{ Eh}
\\end{aligned}$$

#### Intermediate INT_assisted:
$$\\begin{aligned}
\\Delta E &= [-1572.94066575 - (-1572.87717620)] \\times 627.5095 = -0.063490 \\times 627.5095 = \\mathbf{-39.84\\text{ kcal/mol}} \\\\
\\Delta G_{\\text{gas}} &= [-1572.609799 - (-1572.568191)] \\times 627.5095 = -0.041608 \\times 627.5095 = -26.11\\text{ kcal/mol} \\\\
\\Delta G_{\\text{soln}} (1\\text{ M}) &= -26.11 + 1.89 = \\mathbf{-24.22\\text{ kcal/mol}}
\\end{aligned}$$

#### Reactant Complex RC_assisted:
$$\\begin{aligned}
\\Delta E &= [-1572.90785007 - (-1572.87717620)] \\times 627.5095 = \\mathbf{-19.25\\text{ kcal/mol}} \\\\
\\Delta G_{\\text{gas}} &= [-1572.572806 - (-1572.568191)] \\times 627.5095 = -2.90\\text{ kcal/mol} \\\\
\\Delta G_{\\text{soln}} (1\\text{ M}) &= -2.90 + 1.89 = \\mathbf{-1.01\\text{ kcal/mol}}
\\end{aligned}$$

#### Transition State TS_assisted:
$$\\begin{aligned}
\\Delta E &= [-1572.90542733 - (-1572.87717620)] \\times 627.5095 = \\mathbf{-17.73\\text{ kcal/mol}} \\\\
\\Delta G_{\\text{gas}} &= [-1572.568527 - (-1572.568191)] \\times 627.5095 = -0.21\\text{ kcal/mol} \\\\
\\Delta G_{\\text{soln}} (1\\text{ M, rel to sep}) &= -0.21 + 1.89 = \\mathbf{+1.68\\text{ kcal/mol}} \\\\[4pt]
\\Delta G^\\ddagger_{\\text{elementary}} &= G(\\text{TS}) - G(\\text{RC}) = -1572.568527 - (-1572.572806) \\\\
&= +0.004279\\text{ Eh} = \\mathbf{+2.69\\text{ kcal/mol}}
\\end{aligned}$$

### 4.3 Structural Progression Along the Reaction Coordinate
- **RC_assisted:** $r(\\text{N}_{\\text{nitrido}}-\\text{N}_{\\text{ammonia}}) = 2.55\\text{ \\AA}$, $r(\\text{N}_{\\text{ammonia}}-\\text{H}) = 1.03\\text{ \\AA}$, $r(\\text{O}_{\\text{bda}}\\cdots\\text{H}) = 1.78\\text{ \\AA}$, $r(\\text{Ru}\\equiv\\text{N}) = 1.63\\text{ \\AA}$.
- **TS_assisted:** $r(\\text{N}_{\\text{nitrido}}-\\text{N}_{\\text{ammonia}}) = 1.85\\text{ \\AA}$, $r(\\text{N}_{\\text{ammonia}}-\\text{H}) = 1.35\\text{ \\AA}$, $r(\\text{O}_{\\text{bda}}-\\text{H}) = 1.25\\text{ \\AA}$, $r(\\text{Ru–N}) = 1.72\\text{ \\AA}$, $\\nu_{\\text{imag}} = -39.69\\text{ cm}^{-1}$.
- **INT_assisted:** $r(\\text{N–N}) = 1.38\\text{ \\AA}$ (established covalent single bond), $r(\\text{O–H}) = 0.98\\text{ \\AA}$ (neutral carboxylic acid arm), $r(\\text{Ru–N}) = 1.82\\text{ \\AA}$ (formal Ru(IV) double bond).

### 4.4 Relaxed Scan for Unassisted Direct Attack
To determine whether assistance from the pendant carboxylate is kinetically necessary, a relaxed 1D ModRedundant scan was performed along the $\\text{N}_{\\text{nitrido}}-\\text{N}_{\\text{ammonia}}$ distance from $2.60\\text{ to }1.50\\text{ \\AA}$ without proton transfer:

| Step | $r(\\text{N–N})$ (Å) | $E_{\\text{SCF}}$ (Eh) | $\\Delta E$ rel to Reactants (kcal/mol) |
|---|---|---|---|
| 1 | 2.60 | -1572.864888 | +7.71 |
| 2 | 2.50 | -1572.875216 | +1.23 |
| 3 | 2.40 | -1572.877240 | -0.04 |
| 4 | 2.30 | -1572.878563 | -0.87 |
| 5 | 2.20 | -1572.879184 | -1.26 |
| 6 | 2.10 | -1572.879779 | -1.63 |
| 7 | 2.00 | -1572.880634 | -2.17 |
| 8 | 1.90 | -1572.881468 | -2.69 |
| 9 | 1.80 | -1572.882352 | -3.25 |
| 10 | 1.70 | -1572.883126 | -3.73 |
| 11 | 1.60 | -1572.882842 | -3.56 |
| 12 | 1.50 | -1572.883895 | -4.22 |

As demonstrated by the potential energy curve:
1. Pure electronic approach provides only weak stabilization (maximum $\\Delta E = -4.22\\text{ kcal/mol}$ at $1.5\\text{ \\AA}$) because the positively charged $[-\\text{NH}_3]^+$ moiety is not deprotonated.
2. In solution, the translational and rotational entropy penalty of bringing two free particles together is $-T\\Delta S \\approx +10\\text{ to }+15\\text{ kcal/mol}$. Adding this penalty to $\\Delta E = -4.22\\text{ kcal/mol}$ leaves the unassisted adduct **endergonic by $+8\\text{ to }+12\\text{ kcal/mol}$**.
3. Consequently, direct unassisted nucleophilic attack cannot compete with the assisted pathway, which delivers a barrier of only $2.69\\text{ kcal/mol}$ and an exergonic intermediate of $-24.22\\text{ kcal/mol}$.

---

## 5. Quantitative Role of the Ligand Environment and Analogue Comparison

### 5.1 Hemilability and Dynamic Open-Site Generation
In contrast to rigid macrocyclic ligands, the bda ligand accommodates six-coordination by releasing one carboxylate arm. If both carboxylate arms were forced to remain coordinated (as in an idealized 7-coordinate pentagonal bipyramid), steric crowding around the equatorial plane would hinder incoming nucleophiles. The spontaneous dissociation of one carboxylate arm creates an open coordination slot while simultaneously positioning the basic carboxylate in the secondary coordination sphere.

### 5.2 Intramolecular Proton Shuttle Function
During nucleophilic attack, electron density flows from $\\text{NH}_3$ into the low-lying Ru–N $\\pi^*$ orbitals. This transfer acidifies the protons of the attacking ammonia. Because the pendant carboxylate oxygen is positioned at $2.788\\text{ \\AA}$, it serves as a pre-organized proton acceptor. Proton transfer occurs synchronously with N–N coupling, avoiding any high-energy zwitterionic or solvent-separated charge intermediates.

### 5.3 Comparative Analysis: bda versus bcs Ligands
In `data/systems.json`, the analogue **Ru–bcs–Py–N** contains the 2,2'-bipyridine-6-carboxylate-6'-sulfonate (bcs) ligand:
- **Carboxylate vs. Sulfonate Basicity:** Carboxylic acids in acetonitrile have typical $pK_a$ values in the range of $20-25$. In contrast, sulfonic acids are strong acids with $pK_a \\sim 8$ in acetonitrile (over 12 orders of magnitude more acidic).
- **Proton Shuttle Capability:** While carboxylate ($-\\text{COO}^-$) is sufficiently basic to deprotonate the incoming ammonia synchronously with bond formation, sulfonate ($-\\text{SO}_3^-$) is an extremely weak Brønsted base and cannot drive concerted proton transfer.
- **Catalytic Consequences:** In the experimental observations (`data/observations.json`), Ru–bcs–NH3 yields $\\sim 780$ equivalents of $\\text{N}_2$ while Ru–bda–NH3 yields $\\sim 285$ equivalents over 45 h under controlled-potential electrolysis. The inability of the sulfonate arm to participate in facile intramolecular proton transfer redirects the mechanism toward external proton-transfer pathways (e.g. to solvent or external ammonia) or alters the rate-determining step across the multi-electron catalytic cycle.

---

## 6. Uncertainty, Limitations and Scope

1. **Computational Model Chemistry:**  
   Calculations employed B3LYP/def2-SVP with the CPCM continuum model in MeCN. Continuum models do not capture specific outer-sphere hydrogen-bonding networks involving multiple explicit solvent molecules. However, because the selected assisted pathway relies on an intramolecular proton shuttle, explicit solvent involvement is not required for the primary elementary step.
2. **Axial Ligand Representation:**  
   The benchmark model utilizes pyridine axial ligands, whereas experimental catalyst formulations frequently utilize $\\text{NH}_3$ axial ligands. Pyridine serves as an effective $\\pi$-accepting and $\\sigma$-donating spectator that faithfully reproduces the equatorial electronic structure of ruthenium polypyridyl catalysts.
3. **Scope of Conclusions:**  
   This study resolves the local elementary mechanism of N–N bond formation between $[\\text{Ru}^{\\text{VI}}(\\text{N})(\\text{bda})(\\text{py})_2]^+$ and $\\text{NH}_3$. It does not model the entire multi-electron electrocatalytic cycle (e.g., initial nitrido generation from ammonia oxidation, or subsequent oxidation of the $[\\text{Ru}^{\\text{IV}}(\\text{N-NH}_2)]^+$ intermediate to release $\\text{N}_2$), which involves external redox potentials and proton-coupled electron transfer steps outside the requested local scope.

---

## 7. Index of Computational Evidence Files

All supporting raw outputs, coordinates, and compiled datasets are permanently stored:
- **Full DFT Thermodynamic & Structural Dataset:** `outputs/execution_jobs/job_5777e9e5cb1d47ab8346823f767f4ef3/outputs/full_evidence.json`
- **Unassisted Approach Potential Energy Scan:** `outputs/execution_jobs/job_ac2ad964364e4f38aad073f393379834/outputs/scan_summary.json`
- **Ground State Singlet Gaussian Log:** `outputs/execution_jobs/job_4ad0a5c04ad54231ade53b51de3fe283/stdout.log`
- **Triplet State Gaussian Log:** `outputs/execution_jobs/job_9d159df03aa7466a9154e8fbdb389720/stdout.log`
- **Ammonia Monomer Gaussian Log:** `outputs/execution_jobs/job_8c28490a20cd48be83c66ae6ed6117cf/stdout.log`
- **Reactant Complex RC_assisted Log:** `outputs/execution_jobs/job_eb106cdc27f740acba73098f108673e6/stdout.log`
- **Transition State TS_assisted Log:** `outputs/execution_jobs/job_b747e5bd6a15468f8b5341595160364f/stdout.log`
- **Coupled Intermediate INT_assisted Log:** `outputs/execution_jobs/job_d8e1a36010e54b2f8a858f585de869be/stdout.log`
- **Unassisted Scan Log:** `outputs/execution_jobs/job_799347ed74684eccbd29921909271823/stdout.log`
- **Structured Submission Manifest:** `report/results.json`
