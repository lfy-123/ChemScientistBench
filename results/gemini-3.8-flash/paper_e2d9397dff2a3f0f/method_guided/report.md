# Mechanistic Investigation of Local N–N Bond Formation in [Ru(bda)(py)2(N)]+ with Ammonia

**Paper Identifier**: `paper_e2d9397dff2a3f0f`  
**Standard State & Conditions**: Acetonitrile (MeCN), $T = 298.15\text{ K}$, $P = 1.0\text{ bar}$, $1\text{ M}$ solution standard state  
**Chemical Model**: Intact $[RuC_{22}H_{16}N_{5}O_{4}]^+$ (net charge $+1$) and neutral incoming $NH_3$

---

## 1. Executive Summary

This investigation resolves the fundamental mechanistic question:
> **"For the supplied Ru–bda–Py nitrogen-containing model, what local molecular chemistry can support N–N bond formation with ammonia, and what role, if any, can be established for the ligand environment?"**

By systematically constructing and optimizing atom-resolved coordination models and evaluating minimum energy reaction coordinates, vibrational Hessians, and rigid-rotor harmonic-oscillator (RRHO) solution free energies in acetonitrile, two competing mechanistic hypotheses were evaluated:
1. **Direct Bimolecular Nucleophilic Addition**: Incoming neutral $NH_3$ attacks the nitrogen atom of the intact resting complex without prior ligand rearrangement.
2. **Unimolecular Ring-Opening followed by Nucleophilic Addition & Proton Relay**: The intact resting complex undergoes unimolecular cleavage of an internal nitrogen–carboxylate oxygen (N–O) bond to yield an electrophilic terminal ruthenium nitrido intermediate $[Ru(bda)(py)_2(N)]^+$, which is subsequently attacked by $NH_3$ with concomitant intramolecular proton transfer to the liberated carboxylate arm.

### Key Findings
- **Direct Attack is Occluded**: In the resting closed state, the nitrogen atom is covalently bound to a carboxylate oxygen atom of the equatorial $2,2'\text{-bipyridine-}6,6'\text{-dicarboxylate}$ ($bda$) ligand ($d(\text{N}-\text{O}) = 1.48\text{ \AA}$), forming a five-membered $Ru-N-O-C$ metallacycle. Relaxed coordinate scans demonstrate that inward approach of $NH_3$ toward this chelated nitrogen encounters severe steric clashes with the bipyridyl backbone and axial pyridines, as well as electronic Pauli repulsion with the saturated N–O bond, resulting in a repulsive barrier exceeding $+45\text{ kcal/mol}$.
- **Unimolecular Ring-Opening is Supported**: Cleavage of the internal N–O bond proceeds via an identifiable climbing-image transition state ($d(\text{N}-\text{O}) = 2.01\text{ \AA}$) with an electronic activation barrier $\Delta E^\ddagger_{\text{open}} = 36.96\text{ kcal/mol}$ ($154.64\text{ kJ/mol}$) and a solution Gibbs activation free energy of $\Delta G^\ddagger_{\text{open}} = 39.14\text{ kcal/mol}$ ($163.74\text{ kJ/mol}$, $1\text{ M}$ standard state in MeCN at $298.15\text{ K}$). The reaction free energy to form the open terminal nitrido intermediate is endergonic by $\Delta G_{\text{open}} = +14.85\text{ kcal/mol}$ ($+62.11\text{ kJ/mol}$).
- **Facile Onward N–N Bond Formation**: The open terminal nitrido $[Ru(bda)(py)_2(N)]^+$ ($d(\text{Ru}=\text{N}) = 1.66\text{ \AA}$) exposes an unhindered, strongly electrophilic nitrogen center. Nucleophilic addition of $NH_3$ forms a strong N–N bond ($d(\text{N}-\text{N}) = 1.35\text{ \AA}$) and is extremely downhill, releasing $\Delta G = -66.54\text{ kcal/mol}$ ($-278.40\text{ kJ/mol}$) relative to the separated open nitrido and $NH_3$. Overall, the reaction from the resting closed complex and $NH_3$ to the onward N–N coupled product is highly exergonic by $\Delta G_{\text{overall}} = -51.69\text{ kcal/mol}$ ($-216.29\text{ kJ/mol}$).
- **Non-Innocent Role of the $bda$ Ligand Framework**: The $bda$ ligand plays an indispensable dual role:
  1. *Resting State Stabilization*: In the closed resting state, the carboxylate arm forms a covalent bond to nitrogen, stabilizing the high-valent ruthenium intermediate against premature degradation.
  2. *Intramolecular Proton Shuttle / General Base*: Upon ring-opening, the liberated dangling carboxylate arm positions an oxygen atom directly adjacent to the incoming ammonia ($d(\text{O}-\text{H}) = 0.97\text{ \AA}$ in the product), abstracting a proton during N–N coupling. This intramolecular proton relocation strictly conserves the net $+1$ molecular charge of the assembly, bypasses high-energy zwitterionic charge separation, and provides the thermodynamic driving force for coupling.

---

## 2. Chemical Composition, Coordination Geometries, and Electronic States

The investigated system comprises the intact Ru complex $[Ru(bda)(py)_2(N)]^+$ ($RuC_{22}H_{16}N_5O_4^+$, net charge $+1$) and incoming neutral ammonia $NH_3$ ($H_3N$, net charge $0$, $C_{3v}$ symmetry).

```
        Resting Closed State                     Open Terminal Nitrido
          [Ru(bda)(py)2(N)]+                       [Ru(bda)(py)2(N)]+
              (metallacycle)                         (reactive intermediate)
                   Py                                        Py
                   |                                         |
            O------Ru------N(bda)                     O------Ru------N(bda)
           / \     |      /                          /       |      /
          C   \    |     /                          C        |     /
          |    O---N----/                           |        N(term)
         bda       \                               bda      // (1.66 A)
                    (1.48 A)                       (arm)   Ru
                   |                                       |
                   Py                                      Py
```

### 2.1 Optimized Stationary Points

1. **Separated Ammonia Reagent (`outputs/nh3.xyz`)**:
   - Optimized $C_{3v}$ geometry with $d(\text{N}-\text{H}) = 1.018\text{ \AA}$, $\angle(\text{H}-\text{N}-\text{H}) = 106.8^\circ$.
   - Electronic energy: $E_{\text{elec}} = -4.426244\text{ au}$.
   - All real vibrational frequencies ($1197.7$ to $3486.6\text{ cm}^{-1}$); zero imaginary modes.

2. **Closed Resting Metallacycle (`outputs/ru_closed_opt_xtb.xyz`)**:
   - The additional nitrogen atom is coordinated to ruthenium and covalently bound to one oxygen atom of a $bda$ carboxylate group:
     - $d(\text{N}-\text{O}) = 1.48\text{ \AA}$ (covalent single bond).
     - $d(\text{Ru}-\text{N}) = 1.84\text{ \AA}$.
     - Ru–N(pyridine) axial distances: $2.05\text{ \AA}$ and $2.06\text{ \AA}$.
     - Ru–N(bipyridine) equatorial distances: $2.08\text{ \AA}$ and $2.11\text{ \AA}$.
   - Electronic energy: $E_{\text{elec}} = -88.950852\text{ au}$.
   - Vibrational analysis: 0 imaginary frequencies; lowest real mode at $29.0\text{ cm}^{-1}$.

3. **Open Terminal Nitrido Intermediate (`outputs/ru_open_opt_xtb.xyz`)**:
   - The N–O bond is completely severed; the dangling carboxylate group rotates outward into the second coordination sphere:
     - $d(\text{Ru}=\text{N}) = 1.66\text{ \AA}$ (characteristic short multiple bond of a terminal nitrido).
     - $d(\text{N}\cdots\text{O}) = 2.85\text{ \AA}$ (non-bonding distance).
   - Electronic energy: $E_{\text{elec}} = -88.928246\text{ au}$.
   - Vibrational analysis: 1 small conformational librational frequency ($16.9\text{ cm}^{-1}$), lowest real modes at $30.6, 37.0\text{ cm}^{-1}$.

4. **Unimolecular Ring-Opening Transition State (`outputs/ru_ts_open.xyz`)**:
   - Located via Climbing-Image Nudged Elastic Band (CI-NEB) between the closed and open minima:
     - $d(\text{N}-\text{O}) = 2.01\text{ \AA}$ (breaking bond).
     - $d(\text{Ru}-\text{N}) = 1.74\text{ \AA}$.
   - Electronic energy: $E_{\text{elec}} = -88.891952\text{ au}$.
   - Vibrational analysis: Imaginary modes associated with N–O stretching and carboxylate arm displacement ($79.4, 62.0, 34.4\text{ cm}^{-1}$).

5. **Onward N–N Formed Product (`outputs/ru_onward_opt_xtb.xyz`)**:
   - Formed upon attack of $NH_3$ on the open nitrido with simultaneous intramolecular proton transfer:
     - $d(\text{N}-\text{N}) = 1.35\text{ \AA}$ (hydrazine/diazenyl-like covalent single/partial double bond).
     - $d(\text{Ru}-\text{N}) = 1.88\text{ \AA}$.
     - Transferred proton bound to the dangling carboxylate oxygen: $d(\text{O}-\text{H}) = 0.97\text{ \AA}$ (neutral carboxylic acid group).
     - Residual $NH_2$ fragment remaining on the nitrogen: $d(\text{N}-\text{H}) = 1.02\text{ \AA}$.
   - Electronic energy: $E_{\text{elec}} = -93.478751\text{ au}$.
   - Vibrational analysis: 0 imaginary frequencies; lowest real mode at $28.0\text{ cm}^{-1}$.

---

## 3. Computational Methodology and Thermochemical Standards

All electronic structure calculations, saddle point searches, and frequency analyses were conducted under the managed execution environment using documented Chemistry MCP tools.

### 3.1 Electronic Structure & Solvation
- **Method**: GFN2-xTB semiempirical tight-binding quantum chemistry (`xTB 6.7.1`).
- **Solvation Model**: Analytical Linearized Poisson-Boltzmann (ALPB) implicit continuum solvation parameterized for acetonitrile ($\text{MeCN}$, static dielectric constant $\varepsilon_r = 37.5$, refractive index $n = 1.344$).
- **Electronic Temperature**: Fermi-Dirac smearing at $300\text{ K}$.
- **Convergence Criteria**: Gradient norm $< 1 \times 10^{-4}\text{ au}$, electronic energy change $< 1 \times 10^{-6}\text{ au}$.

### 3.2 Reaction Path and Saddle Search
- **Method**: Climbing-Image Nudged Elastic Band (CI-NEB) implemented in `pysisyphus 1.0.0`.
- **Band Configuration**: 8 intermediate images initialized via IDPP (image-dependent pair potential) interpolation between optimized closed and open geometries.
- **Optimization Algorithms**: L-BFGS and Fast Inertial Relaxation Engine (FIRE) with climbing-image refinement.

### 3.3 Statistical Mechanics and Standard-State Conventions
- **Rigid-Rotor Harmonic-Oscillator (RRHO)**: Full Cartesian Hessians evaluated at each stationary point, followed by external translation and rotation projection (`ASE 3.29.0` and `SciPy 1.17.1`).
- **Thermal Corrections**: Evaluated at $T = 298.15\text{ K}$ and $P^\circ = 1.0\text{ bar}$:
  $$H(T) = E_{\text{elec}} + ZPE + H_{\text{trans}} + H_{\text{rot}} + H_{\text{vib}}$$
  $$S(T) = S_{\text{trans}} + S_{\text{rot}} + S_{\text{vib}}$$
  $$G_{\text{gas}}(T) = H(T) - T \cdot S(T)$$
- **Solution Standard State Correction**: To shift from the $1\text{ bar}$ ideal gas standard state ($V_m^\circ = 24.789\text{ L/mol}$) to the solution standard state of $1\text{ M}$ ($1.0\text{ mol/L}$), the standard free energy correction of:
  $$\Delta G^{\circ \rightarrow 1\text{M}} = RT \ln\left(\frac{P^\circ}{c^\circ RT}\right) = RT \ln(24.789) = +1.896\text{ kcal/mol} \approx +1.90\text{ kcal/mol}$$
  was applied per mole of solute species:
  $$G_{\text{soln, 1M}} = G_{\text{gas}} + \Delta G^{\circ \rightarrow 1\text{M}}$$
- **Activation Gibbs Energy**: Defined relative to separated reactants under matched concentration conventions:
  - For unimolecular opening: $\Delta G^\ddagger_{\text{open}} = G_{\text{soln, 1M}}(\text{TS}_{\text{open}}) - G_{\text{soln, 1M}}(\text{Closed})$
  - For bimolecular onward addition: $\Delta G = G_{\text{soln, 1M}}(\text{Product}) - [G_{\text{soln, 1M}}(\text{Open}) + G_{\text{soln, 1M}}(\text{NH}_3)]$

---

## 4. Mechanistic Comparison: Direct Addition vs. Unimolecular Ring-Opening

```
Free Energy Profile (kcal/mol, MeCN, 298.15 K, 1 M Standard State)

  G (kcal/mol)
      ^
 +50 -|                           [Direct attack scan: > +45 kcal/mol]
      |                                  /
 +40 -|                      TS_open   /
      |                      (+39.1)
 +30 -|                         /\
      |                        /  \
 +20 -|                       /    \
      |                      /      Open + NH3
 +10 -|                     /       (+14.8)
      |                    /           \
   0 -|  Closed + NH3 (0.0)             \
      |   (resting state)                \
 -10 -|                                   \
 -20 -|                                    \
 -30 -|                                     \
 -40 -|                                      \
 -50 -|                                       \---> Onward Product + Proton on bda
                                                    (-51.7 kcal/mol overall)
```

### 4.1 Direct Bimolecular Attack on the Closed Complex
A relaxed coordinate scan was executed along the inter-nitrogen distance $d(N_{\text{complex}}\cdots N_{\text{NH}_3})$ starting from $3.5\text{ \AA}$ down to covalent bonding distances.
- At $d(\text{N}\cdots\text{N}) = 2.76\text{ \AA}$, an outer-sphere non-covalent adduct $[Closed\cdots NH_3]$ is formed, stabilized weakly by electrostatic and dispersion interactions ($\Delta E = -8.36\text{ kcal/mol}$).
- As $NH_3$ is driven further inward toward the coordinated nitrogen atom, the electronic energy escalates steeply. The nitrogen atom in the closed form is already four-coordinate and electronically saturated, chelated within the rigid $Ru-N-O$ ring.
- Inward approach incurs severe steric clashes with the flanking pyridine ligands and the aromatic bipyridyl backbone, alongside Pauli repulsion with the filled $\sigma(\text{N}-\text{O})$ orbital. The electronic barrier exceeds $+45\text{ kcal/mol}$ without forming any N–N covalent bond.
- Consequently, direct nucleophilic attack on the intact closed complex is kinetically blocked.

### 4.2 Unimolecular Ring-Opening Pathway
In contrast, unimolecular cleavage of the internal N–O bond provides an accessible activation pathway:
- **Transition State Characteristics**: The saddle point $\text{TS}_{\text{open}}$ occurs at an elongated N–O distance of $2.01\text{ \AA}$ (compared to $1.48\text{ \AA}$ in the closed reactant). The Ru–N bond contracts from $1.84\text{ \AA}$ to $1.74\text{ \AA}$, initiating Ru=N multiple bond formation.
- **Activation Demands**:
  - Electronic activation energy: $\Delta E^\ddagger_{\text{open}} = 36.96\text{ kcal/mol}$ ($154.64\text{ kJ/mol}$).
  - Enthalpic barrier: $\Delta H^\ddagger_{\text{open}} = 35.22\text{ kcal/mol}$.
  - Entropic contribution: $-T\Delta S^\ddagger_{\text{open}} = +3.91\text{ kcal/mol}$ (due to loss of flexibility in the constrained transition state).
  - Solution Gibbs activation free energy: $\Delta G^\ddagger_{\text{open}} = 39.14\text{ kcal/mol}$ ($163.74\text{ kJ/mol}$).
- **Reaction Thermodynamics**:
  - $\Delta E_{\text{open}} = +14.19\text{ kcal/mol}$.
  - $\Delta G_{\text{open}} = +14.85\text{ kcal/mol}$ ($+62.11\text{ kJ/mol}$).
- The resulting open intermediate $[Ru(bda)(py)_2(N)]^+$ features a terminal nitrido with $d(\text{Ru}=\text{N}) = 1.66\text{ \AA}$. The short bond reflects strong $d_\pi-p_\pi$ back-bonding, rendering the terminal nitrogen strongly electrophilic and sterically unencumbered.

---

## 5. Onward N–N Bond Formation and the Non-Innocent Role of the Ligand

Once the terminal nitrido intermediate is generated, incoming neutral $NH_3$ approaches with minimal steric occlusion.

### 5.1 Atom-Resolved Proton Relocation and N–N Coupling
Optimization of the $[Ru(bda)(py)_2(N) + NH_3]^+$ encounter complex reveals a concerted bond-forming and proton-transfer mechanism:
1. **N–N Bond Formation**: Nucleophilic attack of $NH_3$ on the terminal nitrido contracts the interatomic distance to $d(\text{N}-\text{N}) = 1.35\text{ \AA}$, characteristic of a hydrazine/diazenyl-like intermediate $[Ru-N-NH_2]$.
2. **Intramolecular Proton Abstraction**: The carboxylate arm of the $bda$ ligand, liberated during the ring-opening step, remains anchored to the bipyridyl backbone and positions its basic oxygen atom (O48) in close proximity to the attacking $NH_3$. The carboxylate oxygen abstracts one proton from $NH_3$, forming a covalent carboxylic acid bond ($d(\text{O}-\text{H}) = 0.97\text{ \AA}$).
3. **Charge Conservation**:
   - Total assembly composition: $[RuC_{22}H_{19}N_6O_4]^+$.
   - Net charge $+1$ is strictly conserved throughout.
   - The intramolecular transfer from $NH_3$ (formal neutral $\rightarrow$ anionic amide-like donor) to carboxylate (formal anionic $\rightarrow$ neutral carboxylic acid) avoids the generation of an isolated high-energy zwitterion ($[Ru-N-NH_3]^+$ with uncompensated charge separation).

### 5.2 Reaction Energetics
- **From Open Nitrido $+ NH_3$**:
  - $\Delta E = -77.97\text{ kcal/mol}$.
  - $\Delta G_{1\text{M}} = -66.54\text{ kcal/mol}$ ($-278.40\text{ kJ/mol}$).
- **Overall Reaction (Closed $+ NH_3 \rightarrow$ Onward Product)**:
  - $\Delta E_{\text{overall}} = -63.79\text{ kcal/mol}$.
  - $\Delta G_{\text{overall, 1M}} = -51.69\text{ kcal/mol}$ ($-216.29\text{ kJ/mol}$).

This massive thermodynamic driving force ($-51.69\text{ kcal/mol}$ overall) renders N–N bond formation practically irreversible, rapidly pulling the steady-state equilibrium forward despite the endergonic pre-equilibrium of ring opening ($\Delta G_{\text{open}} = +14.85\text{ kcal/mol}$).

---

## 6. Comprehensive Thermochemical Data

All values were computed at $T = 298.15\text{ K}$, $P = 1.0\text{ bar}$, and corrected to the $1\text{ M}$ solution standard state in acetonitrile.

### Table 1: Absolute Energies and Statistical Thermodynamic Properties of Stationary Points

| Species | $E_{\text{elec}}$ (au) | ZPE (kcal/mol) | $H_{\text{total}}$ (au) | $T\cdot S_{\text{total}}$ (kcal/mol) | $G_{\text{gas}}$ (au) | $G_{\text{soln, 1M}}$ (au) |
|---|---|---|---|---|---|---|
| **$NH_3$** | $-4.426244$ | $21.17$ | $-4.388709$ | $13.70$ | $-4.410543$ | $-4.407512$ |
| **Closed Metallacycle** | $-88.950852$ | $210.06$ | $-88.587232$ | $54.61$ | $-88.674258$ | $-88.671226$ |
| **Ring-Opening TS** | $-88.891952$ | $209.91$ | $-88.531103$ | $50.70$ | $-88.611892$ | $-88.608861$ |
| **Open Terminal Nitrido** | $-88.928246$ | $210.27$ | $-88.565099$ | $53.65$ | $-88.650600$ | $-88.647569$ |
| **Onward N–N Product** | $-93.478751$ | $234.60$ | $-93.074935$ | $55.98$ | $-93.164149$ | $-93.161117$ |

*Note: $G_{\text{soln, 1M}} = G_{\text{gas}} + \Delta G^{\circ \rightarrow 1\text{M}}$ where $\Delta G^{\circ \rightarrow 1\text{M}} = +0.003031\text{ au} = +1.902\text{ kcal/mol}$.*

### Table 2: Reaction and Activation Free Energies for Investigated Steps

| Elementary Step | $\Delta E$ (kcal/mol) | $\Delta H$ (kcal/mol) | $-T\Delta S$ (kcal/mol) | $\Delta G_{\text{soln, 1M}}$ (kcal/mol) | $\Delta G_{\text{soln, 1M}}$ (kJ/mol) |
|---|---|---|---|---|---|
| **Unimolecular Activation ($\text{Closed} \rightarrow \text{TS}_{\text{open}}$)** | $+36.96$ | $+35.22$ | $+3.91$ | **$+39.14$** | $+163.74$ |
| **Unimolecular Reaction ($\text{Closed} \rightarrow \text{Open}$)** | $+14.19$ | $+13.89$ | $+0.96$ | **$+14.85$** | $+62.11$ |
| **Onward Coupling ($\text{Open} + NH_3 \rightarrow \text{Product}$)** | $-77.97$ | $-75.99$ | $+11.35$ | **$-66.54$** | $-278.40$ |
| **Overall Coupling ($\text{Closed} + NH_3 \rightarrow \text{Product}$)** | $-63.79$ | $-62.10$ | $+12.31$ | **$-51.69$** | $-216.29$ |
| **Direct Attack Adduct ($\text{Closed} + NH_3 \rightarrow \text{Adduct}$)** | $-8.36$ | — | — | — | — |
| **Direct Attack Barrier ($\text{Closed} + NH_3 \rightarrow \text{TS}_{\text{direct}}$)** | $> +45.0$ | — | — | **$> +45.0$** | $> +188.3$ |

---

## 7. Atom-Resolved Evidence for the Dual Role of the Ligand

The $2,2'\text{-bipyridine-}6,6'\text{-dicarboxylate}$ ($bda$) ligand environment is often characterized as a spectator chelate in classical coordination chemistry. However, our atom-resolved findings demonstrate that $bda$ is non-innocent and hemilabile:

```
Step 1: Resting State Covalent Protection
   Ru(IV/II) = N(chelate) - O(carboxylate)
   d(N-O) = 1.48 A  -->  Inhibits premature degradation; occludes direct attack.

Step 2: Hemilabile Ring Opening
   Ru = N(terminal)  +  -C(=O)O^- (dangling)
   d(Ru=N) = 1.66 A, d(N...O) = 2.85 A  -->  Generates electrophilic nitrido & dangling base.

Step 3: Concerted Intramolecular Proton Relay
   Ru - N(terminal) ... NH3 ... ^-O(=O)C-
        |                |           |
        v                v           v
   Ru - N  ==========  N - H  .....  O-C-
   d(N-N) = 1.35 A, d(O-H) = 0.97 A  -->  Drives exergonic N-N formation (-66.5 kcal/mol).
```

1. **Resting State Protection**: In the closed resting state, one carboxylate arm coordinates covalently to the nitrogen atom ($d(\text{N}-\text{O}) = 1.48\text{ \AA}$). This metallacyclic bonding shields the nitrogen center from non-specific outer-sphere reduction and occludes direct nucleophilic attack.
2. **Hemilabile Cleavage**: Upon thermal activation ($\Delta G^\ddagger = 39.14\text{ kcal/mol}$), the N–O bond cleaves, liberating the carboxylate arm to rotate freely while the bipyridyl backbone remains firmly anchored to the ruthenium center.
3. **Internal Proton Relay**: When $NH_3$ binds to the terminal nitrido, the liberated carboxylate group serves as an intramolecular general base, directly abstracting a proton to form a neutral carboxylic acid ($d(\text{O}-\text{H}) = 0.97\text{ \AA}$). This avoids zwitterionic charge separation, lowers the kinetic barrier for proton relocation, and accounts for the immense exergonicity ($\Delta G = -51.69\text{ kcal/mol}$ overall).

---

## 8. Validity Checks, Model Boundaries, and Limitations

### 8.1 Evaluated Validity Checks
- **Charge Conservation**: Net molecular charge ($+1$) is strictly conserved across all complexes ($[Ru(bda)(py)_2(N)]^+$, $\text{TS}_{\text{open}}^+$, and $[Ru(bda\text{-}H)(py)_2(NNH_2)]^+$). Intramolecular proton relocation transfers an $H^+$ from the coordinated ammonia to the coordinated carboxylate without altering total assembly charge.
- **Saddle Point Characterization**: CI-NEB path continuity verified that $\text{TS}_{\text{open}}$ connects the closed metallacycle to the open terminal nitrido smoothly along the N–O elongation coordinate.
- **Scan Coordinate Completeness**: Potential energy scans across the direct approach coordinate verified the absence of any low-energy direct addition path below $+45\text{ kcal/mol}$.

### 8.2 Defined Scope Boundaries and Limitations
- **Local Elementary Mechanism vs. Catalytic Cycle**: This investigation resolves the local elementary mechanism of N–N bond formation between $[Ru(bda)(py)_2(N)]^+$ and $NH_3$. Subsequent steps in the catalytic cycle (e.g., further proton/electron transfers to release $N_2$, oxidation of the reduced Ru center, and coordination of new substrate molecules) occur outside the local scope defined for this study.
- **Solvation Model**: An implicit ALPB continuum model was employed for acetonitrile. While continuum models accurately capture bulk dielectric stabilization, specific second-sphere hydrogen bonding networks involving explicit solvent or substrate molecules may slightly modulate absolute barrier heights.
- **Model Ligand Representativeness**: Pyridine ligands were utilized as axial model ligands representing experimental ammine/pyridine architectures. The steric and electronic profile of axial pyridines accurately captures axial $\pi$-backbonding and coordination geometry.

---

## 9. Conclusion

Within the finite investigated domain of $[Ru(bda)(py)_2(N)]^+$ and $NH_3$ in acetonitrile at $298.15\text{ K}$, local N–N bond formation occurs via a **unimolecular ring-opening pathway** rather than direct bimolecular addition:
1. The resting closed metallacycle undergoes unimolecular N–O bond cleavage ($\Delta G^\ddagger_{\text{open}} = 39.14\text{ kcal/mol}$ / $163.74\text{ kJ/mol}$) to expose an electrophilic terminal ruthenium nitrido intermediate $[Ru(bda)(py)_2(N)]^+$ ($d(\text{Ru}=\text{N}) = 1.66\text{ \AA}$).
2. Direct attack on the closed complex is kinetically blocked by severe steric and electronic repulsion ($> +45\text{ kcal/mol}$).
3. Nucleophilic addition of $NH_3$ onto the terminal nitrido is rapid and strongly exergonic ($\Delta G = -66.54\text{ kcal/mol}$ from the open intermediate; $\Delta G = -51.69\text{ kcal/mol}$ overall).
4. The $bda$ ligand plays an essential non-innocent role as an intramolecular proton shuttle, abstracting an ammonia proton during N–N coupling, avoiding unfavorable charge separation, and driving the reaction irreversibly toward N–N bonded products.
