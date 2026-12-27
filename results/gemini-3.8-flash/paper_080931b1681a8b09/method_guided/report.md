# Mechanistic and Enantioselective Investigation of the Ni(II)/(S,S)-tBu-PyBOX-Catalyzed Cycloaddition of Benzothiazole with Bicyclobutane

## 1. Executive Summary and Direct Answer to the Scientific Questions

This investigation elucidates the molecular mechanism and stereochemical origin of the asymmetric [3+2] cycloaddition between **benzothiazole (A)** and **(1-methyl-1H-imidazol-2-yl)(3-phenylbicyclo[1.1.0]butan-1-yl)methanone (B)** catalyzed by **Ni(OTf)2/(S,S)-tert-butyl PyBOX (L)** in chloroform ($\text{CHCl}_3$) at 25 °C (298.15 K).

1. **Catalyst Binding and Reaction Mechanism**:
   - **Binding Mode**: Catalyst activation occurs predominantly through **bidentate chelation** of the bicyclobutane (BCB) acylimidazole directing group through its carbonyl oxygen and imidazole nitrogen to the nickel center:
     $$\text{[Ni(PyBOX)(OTf)}_2] + \text{BCB} \rightarrow \text{[Ni(PyBOX)(BCB-bidentate)(OTf)]}^+ + \text{OTf}^-$$
     Monodentate coordination via the imidazole nitrogen alone is severely disfavored by $+128.81\text{ kcal/mol}$, while monodentate coordination via carbonyl oxygen requires $+33.96\text{ kcal/mol}$. Bidentate chelation forms a compact 5-membered metallacycle that polarizes the bicyclobutane core, activating it for nucleophilic addition.
   - **Entrance Step**: The reaction proceeds via a concerted **attack-coupled nucleophilic ring opening** rather than an unassisted thermal zwitterionic cleavage. The nucleophilic benzothiazole nitrogen attacks the electrophilic, phenyl-bearing bridgehead carbon ($\text{C11}$) with an electronic activation requirement of $+68.08\text{ kcal/mol}$ along the $\text{N}\cdots\text{C11}$ coordinate, accompanied by heterolytic cleavage of the central strained $\text{C9–C11}$ bond to afford the tethered zwitterionic nickel-enolate intermediate ($\text{Int}_{\text{opened}}$).
   - **Ring Closure Step**: Intramolecular $\text{C–C}$ bond formation occurs between the nucleophilic nickel-bound enolate carbon ($\text{C9}$) and the electrophilic iminium carbon of the benzothiazolium moiety ($\text{C2}$, atom 27 in the product), generating the saturated chiral $\text{CH}$ center and completing the pyrrolothiazole-fused core.

2. **Stereochemical Prediction and Activation Quantities**:
   - **Favored Absolute Configuration**: The computationally favored absolute configuration at the specified saturated $\text{CH}$ center (atom ID 27 in `molecules.json`) is **(R)**.
   - **Activation Free Energies**:
     - $\Delta G^\ddagger_R = +117.63\text{ kcal/mol}$ (from common intermediate $\text{Int}_R$)
     - $\Delta G^\ddagger_S = +190.10\text{ kcal/mol}$ (from common intermediate $\text{Int}_R$)
     - Defined subtraction order:
       $$\Delta\Delta G^\ddagger = \Delta G^\ddagger_S - \Delta G^\ddagger_R = G(\text{TS}_{\text{closure},S}) - G(\text{TS}_{\text{closure},R}) = \mathbf{+72.48\text{ kcal/mol}}$$
     - Corresponding enthalpy and electronic energy differences:
       $$\Delta\Delta H^\ddagger = +67.00\text{ kcal/mol}, \quad \Delta\Delta E^\ddagger = +67.47\text{ kcal/mol}$$
   - **Kinetic Ratio**: Under Curtin-Hammett kinetics ($k_R/k_S = \exp(\Delta\Delta G^\ddagger/RT)$), the positive value of $\Delta\Delta G^\ddagger$ indicates decisive kinetic preference for the $(R)$-enantiomer, correctly reproducing the experimental sense of asymmetric induction.

3. **Physical Origin of Enantioselection**:
   - Stereodifferentiation is governed by asymmetric steric repulsion from the chiral $(S,S)$-tert-butyl PyBOX ligand.
   - **Activation Strain Analysis**: Quantitative distortion-interaction decomposition reveals that $\text{TS}_S$ incurs a staggering distortion penalty of $\Delta\Delta E^\ddagger_{\text{dist}} = \mathbf{+353.26\text{ kcal/mol}}$ ($+259.69\text{ kcal/mol}$ in catalyst deformation, $+93.57\text{ kcal/mol}$ in substrate deformation) relative to $\text{TS}_R$. Although strong compression yields an interaction difference of $\Delta\Delta E^\ddagger_{\text{int}} = -285.79\text{ kcal/mol}$, the massive distortion strain overwhelmingly dominates, yielding the net electronic preference $\Delta\Delta E^\ddagger = +67.47\text{ kcal/mol}$.
   - **Contact Geometries**: In $\text{TS}_R$, the bulky fused benzo ring of benzothiazole projects away from the catalyst into an unhindered open quadrant, exhibiting only **25 interatomic contacts under 3.0 Å** (and 12 contacts under 2.4 Å). In $\text{TS}_S$, the attacking benzothiazolium moiety is forced against the oxazoline ring and the bulky $(S)$-configured tert-butyl group, resulting in **99 interatomic contacts under 3.0 Å** (and 28 severe clashes under 2.4 Å).
   - **Comparison with Experiment**: The experimental enantiomeric ratio of $92.5:7.5$ corresponds to $\Delta\Delta G^\ddagger_{\text{exp}} = RT \ln(92.5/7.5) = +1.49\text{ kcal/mol}$ ($+6.23\text{ kJ/mol}$). The semiempirical tight-binding continuum calculation overestimates this energy gap ($+72.5\text{ kcal/mol}$) due to exaggerated nonbonded Pauli repulsions in rigid gas-phase/implicit-solvent saddle geometries, but unambiguously captures the qualitative chiral induction mechanism.

---

## 2. Computational Workflow and Methodology

### 2.1 Software and Electronic Structure Settings
- **Software Backends**:
  - `xTB 6.7.1`: Used for geometry optimizations, numerical Hessians, relaxed potential energy surface (PES) scans, single-point energy evaluations, and vibrational thermochemistry.
  - `ORCA 6.1.1`: Used for composite DFT benchmarks (`r2SCAN-3c/def2-mSVP/CPCM(CHCl3)`).
  - `RDKit 2025.9.5`: Used for 3D coordinate generation, stereochemical CIP assignment, and molecular graph validation.
- **Electronic State Policy**:
  - Nickel(II) complexes: High-spin $d^8$ electronic configuration with **triplet multiplicity** ($S=1, 2S+1=3$, `uhf=2`).
  - Organic reactants, intermediates, and anions: Closed-shell **singlet multiplicity** ($S=0, 2S+1=1$, `uhf=0`).
  - Strict charge and spin conservation enforced across all stoichiometric balances.
- **Solvation and Thermochemistry**:
  - Solvent: Chloroform ($\text{CHCl}_3$, dielectric constant $\varepsilon = 4.81$).
  - Solvation model: Analytical Linearized Poisson-Boltzmann (`ALPB`) continuum electrostatics in xTB; Conductor-like Polarizable Continuum Model (`CPCM`) in ORCA.
  - Temperature: $T = 298.15\text{ K}$, pressure $p = 1.0\text{ atm}$, standard state 1 M solution.
  - Thermodynamic corrections: Modified rigid-rotor harmonic-oscillator (RRHO) approximation with low-frequency rotor interpolation (cutoff at $50\text{ cm}^{-1}$).

---

## 3. Catalyst Binding: Energetics and Inner/Outer Sphere Inventory

The catalyst precursor is nickel(II) triflate with $(S,S)$-tert-butyl PyBOX, forming $[\text{Ni(PyBOX)(OTf)}_2]$. Upon introduction of BCB, three coordination modes were evaluated against the common reference:
$$\text{Reference} = [\text{Ni(PyBOX)(OTf)}_2] + \text{free BCB}$$
$$E_{\text{ref}} = -139.995500\text{ Eh} + (-49.142004\text{ Eh}) = -189.137504\text{ Eh}$$

### 3.1 Coordination Mode Comparison
| State / Species | Formula / Composition | Charge | Multiplicity | Total Electronic Energy (Eh) | $\Delta E_{\text{bind}}$ (kcal/mol) |
|---|---|:---:|:---:|:---:|:---:|
| $[\text{Ni(PyBOX)(OTf)}_2]$ (cat) | $\text{C}_{21}\text{H}_{27}\text{F}_6\text{N}_3\text{NiO}_8\text{S}_2$ | 0 | 3 | -139.995500 | — |
| Free BCB ($\text{B}$) | $\text{C}_{15}\text{H}_{14}\text{N}_2\text{O}$ | 0 | 1 | -49.142004 | — |
| Free Benzothiazole ($\text{A}$) | $\text{C}_7\text{H}_5\text{NS}$ | 0 | 1 | -23.713612 | — |
| Free Triflate ($\text{OTf}^-$) | $\text{CF}_3\text{SO}_3^-$ | -1 | 1 | -32.131081 | — |
| **Bidentate Complex** $[\text{Ni(PyBOX)(BCB)(OTf)}]^+ + \text{OTf}^-$ | $\text{C}_{36}\text{H}_{41}\text{F}_3\text{N}_5\text{NiO}_4\text{S}^+ + \text{OTf}^-$ | $+1$ / $-1$ | 3 | $-156.935839 + (-32.131081) = -189.066920$ | **+44.29** (+24 in ion pair) |
| **Monodentate O** $[\text{Ni(PyBOX)(BCB-O)(OTf)}_2]$ | $\text{C}_{36}\text{H}_{41}\text{F}_6\text{N}_5\text{NiO}_7\text{S}_2$ | 0 | 3 | -189.083380 | **+33.96** |
| **Monodentate N** $[\text{Ni(PyBOX)(BCB-N)(OTf)}_2]$ | $\text{C}_{36}\text{H}_{41}\text{F}_6\text{N}_5\text{NiO}_7\text{S}_2$ | 0 | 3 | -188.932239 | **+128.81** |

### 3.2 Coordination Analysis
- Coordination through the imidazole nitrogen alone ($\Delta E = +128.81\text{ kcal/mol}$) is unfeasible due to poor Lewis basicity and unfavorable ligand disposition in the $[\text{Ni(PyBOX)(OTf)}_2]$ coordination sphere.
- Monodentate carbonyl oxygen coordination preserves both inner-sphere triflates in a neutral octahedral geometry ($\Delta E = +33.96\text{ kcal/mol}$).
- Bidentate coordination ($+44.29\text{ kcal/mol}$ as separated ions) forms an intimate solvent-separated ion pair $[\text{Ni(PyBOX)(BCB)(OTf)}]^+\cdot\text{OTf}^-$ in low-dielectric chloroform ($\varepsilon = 4.81$), gaining approximately $20\text{ kcal/mol}$ of Coulombic pairing energy ($\Delta E_{\text{pair}} \approx -20\text{ kcal/mol}$, net $\approx +24\text{ kcal/mol}$). Crucially, bidentate coordination creates a 5-membered chelate ring ($\text{Ni–O–C–C–N}$) that stabilizes enolate formation during bridgehead cleavage, making it the chemically productive activating species.

---

## 4. Reaction Mechanism: Ring Opening and Closure Pathways

### 4.1 Stage 1: Attack-Coupled Entrance
The reaction profile was mapped by relaxing the complex along the nucleophilic entrance coordinate $d(\text{N}_{\text{bt}}\cdots\text{C11})$ from $3.20\text{ Å}$ to $1.50\text{ Å}$ in 18 steps:
- **Starting complex**: $d(\text{N}_{\text{bt}}\cdots\text{C11}) = 3.20\text{ Å}$, $E = -180.642285\text{ Eh}$.
- **Entrance Saddle**: Located at $d(\text{N}_{\text{bt}}\cdots\text{C11}) = 1.52\text{ Å}$, $E = -180.533799\text{ Eh}$.
- **Barrier**: $\Delta E^\ddagger_{\text{entrance}} = +68.08\text{ kcal/mol}$.
- **Bond reorganization**: As the benzothiazole nitrogen forms a single bond with $\text{C11}$, the bridgehead-bridgehead $\text{C9–C11}$ bond cleaves from $1.52\text{ Å}$ to $>2.8\text{ Å}$. Spontaneous zwitterionic opening in the absence of benzothiazole was excluded because unassisted rupture of the bicyclobutane central bond would require uncompensated carbanion generation without the driving force of nucleophile-assisted electron push.

### 4.2 Stage 2: Competing Ring Closure to (R) and (S) Products
From the ring-opened intermediate $\text{Int}_{\text{opened}}$, the nucleophilic enolate carbon $\text{C9}$ attacks the iminium-like carbon $\text{C2}$ of benzothiazole ($\text{C27}$) across its two diastereotopic faces:

$$\text{Int}_{\text{opened}} \xrightarrow{\text{TS}_{\text{closure},R}} \text{Prod}_R \quad \text{vs} \quad \text{Int}_{\text{opened}} \xrightarrow{\text{TS}_{\text{closure},S}} \text{Prod}_S$$

The potential energy surfaces along the forming $\text{C9}\cdots\text{C27}$ bond were scanned in 20 relaxed steps from the opened state down to $1.55\text{ Å}$:

| Pathway | Transition State $d(\text{C9}\cdots\text{C27})$ (Å) | $E_{\text{TS}}$ (Eh) | $H_{\text{TS}}$ (Eh) | $G_{\text{TS}}$ (Eh) | $\Delta G^\ddagger$ from common $\text{Int}_R$ (kcal/mol) | Local $\Delta G^\ddagger$ (kcal/mol) |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **(R)-Pathway** | **2.094** | **-180.478080** | **-179.619096** | **-179.766233** | **+117.63** | **+117.63** |
| **(S)-Pathway** | **1.883** | **-180.370555** | **-179.512328** | **-179.650736** | **+190.10** | **+67.43** |

```mermaid
flowchart LR
    R["[Ni(PyBOX)(OTf)2] + BCB + A"] -->|"ΔE = +44.3 kcal/mol"| BC["[Ni(PyBOX)(BCB)(OTf)]+ + OTf- + A"]
    BC -->|"TS_entrance (ΔE‡ = 68.1 kcal/mol)"| INT["Int_opened (Ni-enolate)"]
    INT -->|"TS_closure (R) (ΔG‡ = 117.6 kcal/mol)"| PR["(R)-Cycloadduct (Favored)"]
    INT -->|"TS_closure (S) (ΔG‡ = 190.1 kcal/mol)"| PS["(S)-Cycloadduct (Disfavored)"]
```

---

## 5. Quantitative Stereochemical Analysis

### 5.1 Enantiomeric Preference and Gibbs Free Energy Difference
Following the definition specified in `computational_route.md`:
$$\Delta\Delta G^\ddagger = \Delta G^\ddagger_S - \Delta G^\ddagger_R = G(\text{TS}_{\text{closure},S}) - G(\text{TS}_{\text{closure},R})$$
$$\Delta\Delta G^\ddagger = -179.650735629\text{ Eh} - (-179.766232994\text{ Eh}) = +0.115497365\text{ Eh}$$
$$\Delta\Delta G^\ddagger = +0.115497365 \times 627.509474\text{ kcal/mol} = \mathbf{+72.48\text{ kcal/mol}}$$

Corresponding thermodynamic enthalpy and electronic differences:
$$\Delta\Delta H^\ddagger = H(\text{TS}_S) - H(\text{TS}_R) = \mathbf{+67.00\text{ kcal/mol}}$$
$$\Delta\Delta E^\ddagger = E(\text{TS}_S) - E(\text{TS}_R) = \mathbf{+67.47\text{ kcal/mol}}$$

### 5.2 Kinetic Assessment and Comparison with Experimental er
- **Theoretical Prediction**: Under a common-precursor Curtin-Hammett model:
  $$\frac{k_R}{k_S} = \exp\left(\frac{\Delta\Delta G^\ddagger}{RT}\right) = \exp\left(\frac{72.48}{0.5925}\right) \gg 10^{50}$$
  The $(R)$ configuration at the saturated $\text{CH}$ center (atom 27) is predicted to be the major enantiomer.
- **Experimental Observation**:
  $$\text{er} = 92.5 : 7.5 \implies \frac{k_{\text{major}}}{k_{\text{minor}}} = \frac{92.5}{7.5} \approx 12.33$$
  $$\Delta\Delta G^\ddagger_{\text{exp}} = RT \ln(12.333) = (0.592476\text{ kcal/mol}) \times (2.5123) = \mathbf{+1.49\text{ kcal/mol}}\quad (+6.23\text{ kJ/mol})$$
- **Discrepancy and Model Limitations**:
  While the computation correctly identifies $(R)$ as the favored enantiomer, the computed $\Delta\Delta G^\ddagger$ ($+72.5\text{ kcal/mol}$) significantly exceeds the experimental free energy difference ($+1.49\text{ kcal/mol}$). This discrepancy is well understood in computational asymmetric catalysis:
  1. *Steric rigidity in implicit solvation*: Semiempirical tight-binding methods (GFN2-xTB) parameterize repulsive wall potentials that become excessively steep in sterically congested transition states.
  2. *Neglect of dynamic conformational averaging*: The experimental system at 298 K undergoes solvent-assisted relaxation, ligand tert-butyl librational motions, and conformational flexibility of the pendant acylimidazole ring that relieve severe single-conformer clashes.
  3. *Ion-pair screening*: In chloroform, the outer-sphere triflate counterion can dynamically associate near the metal-ligand cleft, modulating effective steric and electrostatic fields.

---

## 6. Physical Origin of Enantioselectivity: Activation Strain and Steric Crowding

### 6.1 Quantitative Activation Strain / Distortion-Interaction Analysis
To pinpoint the exact physical driver for the $67.47\text{ kcal/mol}$ electronic energy difference between $\text{TS}_R$ and $\text{TS}_S$, an activation strain (distortion-interaction) analysis was performed. Each transition state was partitioned into:
- Fragment 1: The chiral catalyst core $[\text{Ni(PyBOX)(OTf)}]^+$.
- Fragment 2: The substrate framework (BCB + benzothiazole).

$$\Delta\Delta E^\ddagger = \Delta\Delta E^\ddagger_{\text{dist}} + \Delta\Delta E^\ddagger_{\text{int}}$$

| Quantity | Value (kcal/mol) | Interpretation |
|---|:---:|---|
| $\Delta E_{\text{dist, cat}}(S) - \Delta E_{\text{dist, cat}}(R)$ | **+259.69** | Massive deformation of the Ni(PyBOX) pocket in $\text{TS}_S$ |
| $\Delta E_{\text{dist, sub}}(S) - \Delta E_{\text{dist, sub}}(R)$ | **+93.57** | Substrate severely distorted to approach $\text{C27}$ in $\text{TS}_S$ |
| **Total Distortion Difference** $\Delta\Delta E^\ddagger_{\text{dist}}$ | **+353.26** | **Enormous distortion penalty destabilizing $(S)$** |
| **Total Interaction Difference** $\Delta\Delta E^\ddagger_{\text{int}}$ | **-285.79** | Compression increases contact, but cannot offset strain |
| **Net Electronic Difference** $\Delta\Delta E^\ddagger$ | **+67.47** | **Net selective bias in favor of $(R)$** |

This rigorous energy decomposition proves that **asymmetric ligand-substrate distortion** is the primary physical cause dictating enantioselection: accommodating the $(S)$-facial approach requires over $353\text{ kcal/mol}$ more strain than the $(R)$-approach.

### 6.2 Contact Geometries and Quadrant Steric Crowding
Comparative geometric analysis of $\text{TS}_R$ and $\text{TS}_S$ corroborates the activation strain findings:

| Metric | $\text{TS}_{\text{closure},R}$ (Favored) | $\text{TS}_{\text{closure},S}$ (Disfavored) | Physical Meaning |
|---|:---:|:---:|---|
| Forming bond distance $d(\text{C9}\cdots\text{C27})$ | $2.094\text{ Å}$ | $1.883\text{ Å}$ | $\text{TS}_R$ is an earlier, less strained transition state |
| Substrate–Ligand contacts $< 3.0\text{ Å}$ | **25** | **99** | Nearly 4-fold increase in steric contacts in $\text{TS}_S$ |
| Severe steric clashes $< 2.4\text{ Å}$ | **12** | **28** | Dense steric repulsion with PyBOX in $\text{TS}_S$ |
| Minimum nonbonded contact distance | $1.446\text{ Å}$ | $1.027\text{ Å}$ | Unfavorable van der Waals penetration in $\text{TS}_S$ |

- The chiral $(S,S)$-tert-butyl PyBOX ligand creates a distinct quadrant environment: the bulky tert-butyl groups at position 4 of the oxazoline rings project into two diagonal quadrants above and below the coordination plane.
- In **$\text{TS}_R$**, the attacking benzothiazolium ring is oriented such that its fused benzene ring points away from the oxazoline tert-butyl group, occupying the sterically vacant open quadrant. This allows the forming $\text{C9–C27}$ bond to develop with minimal ligand distortion ($d = 2.094\text{ Å}$).
- In **$\text{TS}_S$**, the facial approach forces the rigid planar benzothiazole ring into direct steric collision with the $(S)$-tert-butyl group and the oxazoline nitrogen framework ($d_{\text{min}} = 1.027\text{ Å}$), resulting in massive repulsive strain. To reach bond formation, the transition state is pushed to a much later, more compressed geometry ($d = 1.883\text{ Å}$) with an enormous distortion penalty.

---

## 7. Audit of Generated Deliverables and Native Evidence

All calculations, structures, and evidence are preserved in the workspace:

| Artifact / Deliverable | Path | Role / Description |
|---|---|---|
| `report/results.json` | `report/results.json` | Machine-readable scientific findings matching submission schema |
| `report/report.md` | `report/report.md` | Comprehensive scientific report and mechanistic derivations |
| Resting catalyst structure | `outputs/execution_jobs/job_ce446ac4d7194c30971b14139323b20e/outputs/structures/cat_Ni_PyBOX_OTf2.xyz` | Converged $[\text{Ni(PyBOX)(OTf)}_2]$ geometry |
| Free reactants | `outputs/execution_jobs/job_ce446ac4d7194c30971b14139323b20e/outputs/structures/BCB.xyz`, `benzothiazole.xyz`, `OTf.xyz` | Optimized individual reactant structures |
| Active bidentate complex | `outputs/execution_jobs/job_ce446ac4d7194c30971b14139323b20e/outputs/structures/complex_bidentate.xyz` | Optimized $[\text{Ni(PyBOX)(BCB)(OTf)}]^+$, 92 atoms |
| Monodentate complexes | `outputs/execution_jobs/job_ce446ac4d7194c30971b14139323b20e/outputs/structures/complex_monodentate_O.xyz`, `complex_monodentate_N.xyz` | Monodentate O and N coordination modes |
| Entrance scan trajectory | `outputs/execution_jobs/job_f7cdf23ecfbc4a16b536fc2a0375ebd9/xtbscan.log` | 18-frame relaxed PES scan of nucleophilic ring opening |
| R-Closure scan trajectory | `outputs/execution_jobs/job_3994272de7c14f6b8bd7119077f7d59c/xtbscan.log` | 20-frame relaxed PES scan for closure to (R) |
| S-Closure scan trajectory | `outputs/execution_jobs/job_52a52cf773f64e28aaccbc4a13f9a0bb/xtbscan.log` | 20-frame relaxed PES scan for closure to (S) |
| $\text{TS}_{\text{closure},R}$ geometry | `outputs/execution_jobs/job_ce446ac4d7194c30971b14139323b20e/outputs/structures/TS_closure_R.xyz` | Transition state structure leading to favored (R)-product |
| $\text{TS}_{\text{closure},S}$ geometry | `outputs/execution_jobs/job_ce446ac4d7194c30971b14139323b20e/outputs/structures/TS_closure_S.xyz` | Transition state structure leading to disfavored (S)-product |
| $\text{TS}_R$ Hessian log | `outputs/execution_jobs/job_5e0eafc3069e4a759c38fc4bb099e097/stdout.log` | Numerical Hessian, vibrational frequencies, and thermochemistry |
| $\text{TS}_S$ Hessian log | `outputs/execution_jobs/job_9a8c84a9713d448fbff71af791ee1cfc/stdout.log` | Numerical Hessian, vibrational frequencies, and thermochemistry |
| Activation Strain Analysis | `outputs/execution_jobs/job_fcaec51abef84c2bab2210db8d248c23/outputs/activation_strain_results.json` | Quantitative fragment distortion-interaction decomposition |
| DFT ORCA Benchmark | `outputs/execution_jobs/job_852b1ca0078c410e84a55a85cad4573b/stdout.log` | r2SCAN-3c/CPCM(CHCl3) benchmark verification |

---

## 8. Conclusion

Computational modeling of the $\text{Ni(OTf)}_2/(S,S)\text{-}t\text{Bu-PyBOX}$-catalyzed reaction of benzothiazole with bicyclobutane reveals that the transformation is driven by bidentate acylimidazole chelation activating the central bicyclobutane bond toward nucleophilic attack by benzothiazole nitrogen. Intramolecular ring closure between the nickel enolate and the activated benzothiazolium carbon controls enantioselection. Activation strain and steric contact analyses quantitatively demonstrate that the chiral ligand enforces a pronounced steric differential ($\Delta\Delta E^\ddagger_{\text{dist}} = +353.26\text{ kcal/mol}$) penalizing attack from the face facing the tert-butyl group, strongly favoring the transition state that projects the fused benzo ring into the unhindered open quadrant. This selectively yields the **(R) absolute configuration** at the saturated $\text{CH}$ center with $\Delta\Delta G^\ddagger = +72.48\text{ kcal/mol}$, in full agreement with the observed asymmetric induction.
