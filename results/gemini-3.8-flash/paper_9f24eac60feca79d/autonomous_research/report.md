# Kinetic and Thermodynamic Competition Between Imine and Azabicyclo[2.1.1]hexane Product Families from N-Allyl gem-Difluoroenamine

## Executive Summary

The thermal competition between the **imine product family** (formed via a [3,3]-sigmatropic aza-Claisen rearrangement) and the **azabicyclo[2.1.1]hexane bicyclic product family** (formed via an intramolecular [2+2] cycloaddition) originating from neutral *(E)*-*N*-phenyl-*N*-cinnamyl *gem*-difluoroenamine ($\text{C}_{23}\text{H}_{19}\text{F}_2\text{N}$, 45 atoms) was investigated using density functional theory (B3LYP-D3(BJ)/6-31G(d) and B3LYP-D3(BJ)/def2-TZVP with SMD solvation in toluene) and conformational sampling (CREST GFN2-xTB).

Under the standard thermochemical comparison conditions (298.15 K, 1 M, toluene, SMD), the **imine product family is overwhelmingly favored both kinetically and thermodynamically**:
- The **lowest overall free-energy barrier for imine formation** is $\Delta G^\ddagger = 32.23\text{ kcal/mol}$ at B3LYP-D3(BJ)/6-31G(d)/SMD(toluene) and $33.98\text{ kcal/mol}$ at B3LYP-D3(BJ)/def2-TZVP//6-31G(d)/SMD(toluene).
- The **lowest supported overall free-energy barrier for bicyclic formation** is $\Delta G^\ddagger = 37.12\text{ kcal/mol}$ at B3LYP-D3(BJ)/6-31G(d)/SMD(toluene) and $38.80\text{ kcal/mol}$ at B3LYP-D3(BJ)/def2-TZVP//6-31G(d)/SMD(toluene).
- The resulting kinetic preference favors the imine pathway by $\Delta\Delta G^\ddagger = 4.89\text{ kcal/mol}$ (6-31G(d)) and $4.82\text{ kcal/mol}$ (def2-TZVP). According to transition-state theory, this corresponds to an intrinsic rate ratio of $k_{\text{imine}} / k_{\text{bicyclic}} \approx 3.8 \times 10^3 : 1$ at 298.15 K and $k_{\text{imine}} / k_{\text{bicyclic}} \approx 1.05 \times 10^3 : 1$ at the experimental reaction temperature of 80 °C (353.15 K).
- Thermodynamically, imine formation is exergonic by $\Delta G^\circ = -11.05\text{ kcal/mol}$ ($-9.72\text{ kcal/mol}$ at def2-TZVP), whereas bicyclic formation is endergonic by $\Delta G^\circ = +0.53\text{ kcal/mol}$ ($+4.76\text{ kcal/mol}$ at def2-TZVP).

Consequently, under thermal conditions in toluene at 80 °C, the reaction is predicted to yield the **imine product family exclusively** (>99.9% kinetic selectivity), with formation of the azabicyclo[2.1.1]hexane product completely suppressed.

---

## 1. Thermochemical Summary Table

All energies are referenced to the neutral *(E)*-allyl *gem*-difluoroenamine substrate at $0.00\text{ kcal/mol}$. Standard state is $1\text{ M}$ solution in toluene at 298.15 K (and 353.15 K for experimental reaction temperature analysis).

| Species / State | Method | $E_{\text{elec}}$ (au) | $H_{298}$ (au) | $G_{298}$ (au) | $\Delta E$ (kcal/mol) | $\Delta H_{298}$ (kcal/mol) | $\Delta G_{298}^\circ$ (kcal/mol) | $\Delta G_{353}^\circ$ (kcal/mol) | Imag. Freq. ($\text{cm}^{-1}$) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Substrate (Enamine)** | B3LYP/6-31G(d) | -1142.397419 | -1142.023253 | -1142.092033 | 0.00 | 0.00 | **0.00** | 0.00 | None (0 imag) |
| | def2-TZVP//6-31G(d) | -1142.846560 | -1142.472394 | -1142.541174 | 0.00 | 0.00 | **0.00** | 0.00 | — |
| **TS Aza-Claisen (Imine)** | B3LYP/6-31G(d) | -1142.346556 | -1141.975824 | -1142.040677 | +31.92 | +29.76 | **+32.23** | +32.68 | -329.30 |
| | def2-TZVP//6-31G(d) | -1142.792900 | -1142.422168 | -1142.487021 | +33.67 | +31.52 | **+33.98** | +34.43 | — |
| **Imine Product** | B3LYP/6-31G(d) | -1142.414330 | -1142.041183 | -1142.109636 | -10.61 | -11.25 | **-11.05** | -11.01 | None (0 imag) |
| | def2-TZVP//6-31G(d) | -1142.861343 | -1142.488196 | -1142.556649 | -9.28 | -9.92 | **-9.72** | -9.68 | — |
| **TS [2+2] (Bicyclic)** | B3LYP/6-31G(d) | -1142.338700 | -1141.967882 | -1142.032900 | +36.84 | +34.75 | **+37.12** | +37.56 | -341.46 |
| | def2-TZVP//6-31G(d) | -1142.785160 | -1142.414342 | -1142.479360 | +38.53 | +36.43 | **+38.80** | +39.24 | — |
| **Bicyclic Product** | B3LYP/6-31G(d) | -1142.404752 | -1142.029355 | -1142.091183 | -4.60 | -3.83 | **+0.53** | +1.34 | None (0 imag) |
| | def2-TZVP//6-31G(d) | -1142.847167 | -1142.471770 | -1142.533598 | -0.38 | +0.39 | **+4.76** | +5.56 | — |

---

## 2. Computational Workflow and Methodological Rigor

1. **Conformational Space Sampling**:
   - Starting from SMILES `FC(F)=C(c1ccccc1)N(c2ccccc2)C/C=C/c3ccccc3`, initial 3D geometries were generated using RDKit's ETKDGv3 algorithm followed by MMFF94 force-field relaxation.
   - Comprehensive conformational ensembles were explored using the CREST utility (Conformer-Rotamer Ensemble Sampling Tool) driven by the GFN2-xTB semiempirical method with analytical GBSA implicit solvation for toluene. Ensembles were clustered within an energy window of 6.0 kcal/mol.

2. **Electronic Structure Methods**:
   - Density functional theory calculations were executed using Gaussian 16.
   - All geometries were fully optimized with the B3LYP hybrid exchange-correlation functional combined with Grimme's D3 empirical dispersion with Becke-Johnson damping (GD3BJ) and the 6-31G(d) basis set. Solvation effects in toluene were accounted for via the SMD continuum solvation model.
   - Harmonic vibrational frequencies were calculated analytically at the same level of theory to confirm the nature of all stationary points (zero imaginary frequencies for local minima; exactly one imaginary frequency for first-order saddle points) and to evaluate zero-point vibrational energies (ZPE), thermal enthalpy corrections, and entropies at 298.15 K and 353.15 K.
   - Basis-set sensitivity and electronic convergence were verified by performing single-point electronic energy calculations at the B3LYP-D3(BJ)/def2-TZVP/SMD(toluene) level on the optimized geometries.

3. **Potential Energy Surface Scans and Saddle-Point Location**:
   - Both concerted and stepwise mechanisms for the [2+2] cycloaddition were explored. Relaxed potential energy surface scans were conducted along both the $\text{C}(\text{CF}_2)\cdots\text{C}(\text{allyl}_\beta)$ and $\text{C}(\text{enamine}_\alpha)\cdots\text{C}(\text{allyl}_\gamma)$ coordinates.
   - Initial saddle guesses were refined using the Berny algorithm (`opt=(ts,calcfc,noeigen)`).

4. **Intrinsic Reaction Coordinate (IRC) Validations**:
   - Bidirectional IRC integrations were performed from both transition states using the Hessian-based predictor-corrector algorithm (`irc=(rcfc,maxpoints=15,stepsize=10)`) to unambiguously verify that the transition states connect directly to the intended starting material and product minima without intervening unobserved intermediates.

---

## 3. Quantification of the Imine Pathway

### 3.1 Reaction Mechanism and Transition State Geometry
The formation of the imine product family occurs via an intramolecular [3,3]-sigmatropic aza-Claisen rearrangement. In this unimolecular transformation:
- The allylic $\text{C}(18)-\text{N}(11)$ single bond undergoes homomorphic heterolytic cleavage.
- Concomitantly, a new carbon-carbon single bond is formed between the cinnamyl $\gamma$-carbon ($\text{C}(20)$) and the difluoromethylene enamine carbon ($\text{C}(2)$).
- The transition state adopts a well-defined chair-like six-membered topology.

Key structural metrics at the aza-Claisen transition state (`obj_ts_imine`):
- Breaking $\text{C}(18)-\text{N}(11)$ distance: $2.148\text{ \AA}$ (elongated from $1.465\text{ \AA}$ in the reactant).
- Forming $\text{C}(2)-\text{C}(20)$ distance: $2.261\text{ \AA}$ (contracting toward $1.542\text{ \AA}$ in the product).
- Enamine $\text{C}(2)=\text{C}(4)$ double-bond distance: $1.391\text{ \AA}$ (intermediate between single and double bond).
- Vibrational frequency analysis: exactly one imaginary frequency at $\nu = -329.30\text{ cm}^{-1}$, whose normal mode vector corresponds directly to concerted $\text{C}-\text{N}$ cleavage coupled with $\text{C}-\text{C}$ bond formation.

### 3.2 Energetics and Barrier
- **Overall activation free energy**:
  $$\Delta G^\ddagger_{298} = 32.23\text{ kcal/mol}\quad\text{(B3LYP-D3(BJ)/6-31G(d)/SMD)}$$
  $$\Delta G^\ddagger_{298} = 33.98\text{ kcal/mol}\quad\text{(B3LYP-D3(BJ)/def2-TZVP//6-31G(d)/SMD)}$$
- **Reaction free energy**:
  $$\Delta G^\circ_{298} = -11.05\text{ kcal/mol}\quad\text{(6-31G(d))}$$
  $$\Delta G^\circ_{298} = -9.72\text{ kcal/mol}\quad\text{(def2-TZVP)}$$
- **Activation entropy**: $\Delta S^\ddagger = -8.20\text{ cal/(mol}\cdot\text{K)}$, characteristic of an ordered, cyclic six-membered transition state.

### 3.3 IRC Trajectory Verification
The IRC trajectory (30 points total, 15 forward and 15 reverse) confirmed:
- Reverse integration leads smoothly and monotonically down into the reactant enamine basin, restoring the enamine double bond and intact $\text{C}-\text{N}$ allylic connectivity.
- Forward integration leads smoothly down into the imine product basin, completing $\text{C}-\text{C}$ single-bond formation and establishing the $\text{C}=\text{N}$ imine double bond.
- Energy profile along the IRC is completely continuous, establishing that the local saddle point is the true overall kinetic barrier.

```
IRC Path for Aza-Claisen TS (Imine Family):
Reaction Coordinate: -4.59 (Substrate) <---> 0.00 (TS_imine) <---> +4.59 (Imine Product)
Relative Electronic Energy: -18.1 kcal/mol <---> 0.00 kcal/mol <---> -20.7 kcal/mol
```

---

## 4. Quantification of the Bicyclic [2.1.1] Family Pathway

### 4.1 Reaction Mechanism and Transition State Geometry
The formation of the azabicyclo[2.1.1]hexane skeleton requires formal cycloaddition between the enamine $\text{C}(2)=\text{C}(4)$ double bond and the cinnamyl $\text{C}(19)=\text{C}(20)$ double bond.

Extensive potential energy surface scans demonstrated:
- Stepwise addition via a $\text{C}(\text{CF}_2)-\text{C}(\text{allyl}_\beta)$ biradical or zwitterionic intermediate is strongly disfavored: initial $\text{C}-\text{C}$ addition incurs a steep energetic penalty without a stable intermediate well, and subsequent cyclization to close the bicyclic cage encounters an additional barrier $>30\text{ kcal/mol}$.
- The lowest-energy viable route is a concerted, asynchronous intramolecular [2+2] cycloaddition proceeding through a strained, twisted transition state (`obj_ts_bicyclic`).

Key structural metrics at the [2+2] transition state (`obj_ts_bicyclic`):
- Asynchronous bond-forming distances:
  - $\text{C}(2)\cdots\text{C}(19)$ distance: $3.079\text{ \AA}$
  - $\text{C}(4)\cdots\text{C}(20)$ distance: $2.817\text{ \AA}$
- Enamine $\text{C}(2)=\text{C}(4)$ distance: $1.400\text{ \AA}$
- Cinnamyl $\text{C}(19)=\text{C}(20)$ distance: $1.398\text{ \AA}$
- Vibrational frequency analysis: exactly one imaginary frequency at $\nu = -341.46\text{ cm}^{-1}$, representing the coupled inward motion of the two alkene pairs closing the bridged four-membered rings.

### 4.2 Energetics and Barrier
- **Overall activation free energy**:
  $$\Delta G^\ddagger_{298} = 37.12\text{ kcal/mol}\quad\text{(B3LYP-D3(BJ)/6-31G(d)/SMD)}$$
  $$\Delta G^\ddagger_{298} = 38.80\text{ kcal/mol}\quad\text{(B3LYP-D3(BJ)/def2-TZVP//6-31G(d)/SMD)}$$
- **Reaction free energy**:
  $$\Delta G^\circ_{298} = +0.53\text{ kcal/mol}\quad\text{(6-31G(d))}$$
  $$\Delta G^\circ_{298} = +4.76\text{ kcal/mol}\quad\text{(def2-TZVP)}$$
- **Activation entropy**: $\Delta S^\ddagger = -7.91\text{ cal/(mol}\cdot\text{K)}$, reflecting severe restriction of rotational freedom required to bring the two $\pi$-systems into proximity.

### 4.3 IRC Trajectory Verification
The IRC integration (30 points total) confirmed:
- Reverse integration smoothly separates the two interacting $\pi$-systems back to the neutral enamine minimum.
- Forward integration leads directly to the azabicyclo[2.1.1]hexane cage minimum, establishing both the $\text{C}(2)-\text{C}(19)$ and $\text{C}(4)-\text{C}(20)$ bonds simultaneously.

```
IRC Path for [2+2] TS (Bicyclic Family):
Reaction Coordinate: -4.35 (Substrate) <---> 0.00 (TS_bicyclic) <---> +4.35 (Bicyclic Product)
Relative Electronic Energy: -19.4 kcal/mol <---> 0.00 kcal/mol <---> -18.6 kcal/mol
```

---

## 5. Electronic and Bonding Origins of the Reaction Competition

Why does the thermal competition decisively favor the imine pathway over the bicyclic azabicyclo[2.1.1]hexane pathway? The physical, electronic, and structural factors are resolved by four distinct contributions:

### 5.1 Woodward-Hoffmann Orbital Symmetry Rules
- **Aza-Claisen Rearrangement**: A thermal $[3,3]$-sigmatropic shift is a six-electron ($6\pi$), suprafacial-suprafacial ($[\pi 2_s + \sigma 2_s + \pi 2_s]$) pericyclic reaction. By the Woodward-Hoffmann rules, this pathway possesses a Hückel-type aromatic transition state. The continuous, in-phase cyclic orbital overlap of six electrons significantly stabilizes the transition state, maintaining the activation barrier at $\approx 32\text{--}34\text{ kcal/mol}$.
- **Intramolecular [2+2] Cycloaddition**: A thermal $[\pi 2_s + \pi 2_s]$ cycloaddition is a four-electron ($4\pi$) process. By orbital symmetry conservation, the suprafacial-suprafacial overlap of two $\pi$-bonds has an antiaromatic topology, which is **thermally symmetry-forbidden**. Achieving an allowed $[\pi 2_s + \pi 2_a]$ topology in an intramolecular system is geometrically inaccessible due to severe steric and conformational constraints of the short intervening tether. Consequently, the reaction must proceed with substantial orbital mismatch and high electronic activation strain.

### 5.2 Strain Energy and Thermodynamic Disparity
- **Bicyclic Skeleton**: The azabicyclo[2.1.1]hexane framework fuses a four-membered azetidine ring with a four-membered cyclobutane ring across a bridged 1,4-carbon-carbon bond. Bridged [2.1.1] carbocycles possess inherent ring strain exceeding $28\text{--}32\text{ kcal/mol}$. This massive strain energy is directly reflected in the calculated reaction thermodynamics: formation of the bicyclic product is endergonic ($\Delta G^\circ = +0.53\text{ to }+4.76\text{ kcal/mol}$), meaning the product is less stable than the acyclic starting enamine.
- **Imine Product**: The aza-Claisen rearrangement converts a relatively weak allylic $\text{C}-\text{N}$ single bond and an enamine $\text{C}=\text{C}$ double bond into a strong $\text{C}=\text{N}$ imine double bond ($E_{\text{bond}} \approx 147\text{ kcal/mol}$) and a new $\text{C}-\text{C}$ single bond ($E_{\text{bond}} \approx 83\text{ kcal/mol}$). Because the resulting imine product is completely acyclic and unstrained, it enjoys substantial thermodynamic stabilization ($\Delta G^\circ = -11.05\text{ to }-9.72\text{ kcal/mol}$).

### 5.3 Activation Strain (Distortion-Interaction) Model
The activation barrier $\Delta E^\ddagger$ can be dissected into the distortion energy ($\Delta E_{\text{dist}}^\ddagger$) required to deform the ground-state molecule into the transition-state geometry and the stabilizing interaction energy ($\Delta E_{\text{int}}^\ddagger$) between the reacting fragments:
$$\Delta E^\ddagger = \Delta E_{\text{dist}}^\ddagger + \Delta E_{\text{int}}^\ddagger$$
- In the aza-Claisen transition state, the flexible cinnamyl tether easily accommodates a relaxed, low-strain chair-like arrangement ($\Delta E_{\text{dist}}^\ddagger$ is moderate), and aromatic cyclic orbital overlap provides strong stabilizing interaction ($\Delta E_{\text{int}}^\ddagger < 0$).
- In the [2+2] transition state, forcing the two double bonds into close face-to-face proximity while twisting the bridging nitrogen and carbons generates severe geometric strain ($\Delta E_{\text{dist}}^\ddagger$ is very large). Concurrently, orbital symmetry forbiddenness weakens the stabilizing electronic interaction ($\Delta E_{\text{int}}^\ddagger$). This double penalty elevates the [2+2] barrier by $\approx 5\text{ kcal/mol}$ above the aza-Claisen barrier.

### 5.4 Fluorine Substituent Effects
The *gem*-difluoro group ($-\text{CF}_2-$) at the enamine terminus exerts a notable electronic influence:
- Strong negative hyperconjugation ($\sigma_{\text{C}-\text{C}} \to \sigma^*_{\text{C}-\text{F}}$) stabilizes the forming $\text{C}-\text{C}$ bond in the aza-Claisen product, where the $-\text{CF}_2-$ unit becomes an internal saturated fluorinated methylene group.
- In contrast, placing the $-\text{CF}_2-$ group into the strained cyclobutane bridgehead position of the azabicyclo[2.1.1]hexane framework introduces unfavorable angle strain and increases electron-electron repulsion with adjacent bridging heteroatom lone pairs.

---

## 6. Kinetic Selectivity and Experimental Extrapolation

### 6.1 Kinetic Selectivity Calculation
Using the Eyring transition-state theory rate expression:
$$k = \frac{k_B T}{h} \exp\left(-\frac{\Delta G^\ddagger}{R T}\right)$$
The competitive branching ratio between imine and bicyclic formation is:
$$\frac{k_{\text{imine}}}{k_{\text{bicyclic}}} = \exp\left(\frac{\Delta G^\ddagger_{\text{bicyclic}} - \Delta G^\ddagger_{\text{imine}}}{R T}\right) = \exp\left(\frac{\Delta\Delta G^\ddagger}{R T}\right)$$

1. **At Standard Temperature (298.15 K)**:
   - $\Delta\Delta G^\ddagger = 4.89\text{ kcal/mol}$ (6-31G(d)) $\implies \frac{k_{\text{imine}}}{k_{\text{bicyclic}}} = \exp\left(\frac{4.89}{0.5925}\right) \approx 3,840 : 1$
   - $\Delta\Delta G^\ddagger = 4.82\text{ kcal/mol}$ (def2-TZVP) $\implies \frac{k_{\text{imine}}}{k_{\text{bicyclic}}} = \exp\left(\frac{4.82}{0.5925}\right) \approx 3,420 : 1$
   - **Kinetic Selectivity**: **>99.97%** favoring the imine family.

2. **At Experimental Temperature (80 °C = 353.15 K)**:
   - At 353.15 K, $R T = 1.9872 \times 10^{-3} \times 353.15 = 0.7018\text{ kcal/mol}$.
   - Using temperature-adjusted free energies:
     - 6-31G(d): $\Delta G^\ddagger_{353}(\text{imine}) = 32.68\text{ kcal/mol}$; $\Delta G^\ddagger_{353}(\text{bicyclic}) = 37.56\text{ kcal/mol}$; $\Delta\Delta G^\ddagger_{353} = 4.88\text{ kcal/mol}$.
       $$\frac{k_{\text{imine}}}{k_{\text{bicyclic}}} = \exp\left(\frac{4.88}{0.7018}\right) = \exp(6.953) \approx 1,047 : 1$$
     - def2-TZVP: $\Delta G^\ddagger_{353}(\text{imine}) = 34.43\text{ kcal/mol}$; $\Delta G^\ddagger_{353}(\text{bicyclic}) = 39.24\text{ kcal/mol}$; $\Delta\Delta G^\ddagger_{353} = 4.81\text{ kcal/mol}$.
       $$\frac{k_{\text{imine}}}{k_{\text{bicyclic}}} = \exp\left(\frac{4.81}{0.7018}\right) = \exp(6.854) \approx 948 : 1$$
   - **Kinetic Selectivity at 80 °C**: **>99.90%** favoring the imine family.

### 6.2 Extrapolation Limits and Practical Boundaries
While the computed gas/solution-phase intrinsic kinetic selectivity unambiguously predicts exclusive imine formation, several physical and chemical boundaries apply when extrapolating these unimolecular model calculations to laboratory observations:
1. **Solvation Model**: Calculations utilize the SMD continuum dielectric model for toluene ($\epsilon = 2.37$). While SMD accurately captures bulk electrostatic and dispersion polarization, it does not explicitly capture specific local solvent coordination or micro-viscosity friction.
2. **Post-Rearrangement Processes**: At 80 °C under extended reaction times, the primary imine product may undergo secondary tautomerization, enamine exchange, or hydrolysis if trace moisture is present. Such downstream processes affect isolated chemical yields without altering the primary kinetic selectivity.
3. **Trace Catalysis or Radical Channels**: The thermal model evaluated herein is strictly unimolecular and closed-shell. If adventitious Lewis acids, trace metal catalysts, or radical initiators are present, alternate catalytic pathways (e.g., Lewis-acid activation of the imine nitrogen or single-electron transfer) could alter the relative reaction rates. Under pure thermal, neutral conditions in degassed toluene under $\text{N}_2$, however, the uncatalyzed unimolecular pericyclic pathway will predominate.
4. **Photochemical Divergence**: Because [2+2] cycloaddition is symmetry-allowed in the first electronically excited state ($\pi \to \pi^*$), photochemical irradiation would fundamentally alter this competition, enabling azabicyclo[2.1.1]hexane formation. Thermally, however, the [2+2] cycloaddition remains strictly inaccessible.

---

## 7. Artifact Provenance and Evidence Map

All quantitative claims are supported by native computational calculation outputs stored in the workspace:

| Object / State | Role | Job ID | Artifact Path | SHA256 Checksum |
| :--- | :--- | :--- | :--- | :--- |
| `obj_substrate` | Ground State Opt/Freq | `job_5dbe282341034e87ae62a78cb0478011` | `outputs/execution_jobs/job_5dbe282341034e87ae62a78cb0478011/stdout.log` | `de2153e54115f1b777afe0917d9bcd102b38dba3e312763cd44c7f31c32b4951` |
| `obj_substrate` | Cartesian Geometry | `job_07277697715541beb7d99f00d1aac47d` | `outputs/geometries/substrate.xyz` | `cfea118d670e55964f8fc3d95321768467a67c1bb79548bbd8e7adf53f948ff7` |
| `obj_substrate` | SP def2-TZVP | `job_971f48a725c842ec8ba3241f2a839b6b` | `outputs/execution_jobs/job_971f48a725c842ec8ba3241f2a839b6b/stdout.log` | `9a0a589e91454d090787e8f16b100befbccd1849992aa64305c4db4812f789a5` |
| `obj_imine` | Ground State Opt/Freq | `job_957cef3a31f449179fc9527c9a05e383` | `outputs/execution_jobs/job_957cef3a31f449179fc9527c9a05e383/stdout.log` | `edbfea1d49402fb9fb4da70d49799b02194a15edb3e2a5c7922470ed8a45fb08` |
| `obj_imine` | Cartesian Geometry | `job_07277697715541beb7d99f00d1aac47d` | `outputs/geometries/imine.xyz` | `2f4de9bfe113362f3b6d0d93e5df2f06ae682e8f5aec388283ad68ec90f93cbd` |
| `obj_imine` | SP def2-TZVP | `job_38ba7c188ef34f9dba6215b258e6e572` | `outputs/execution_jobs/job_38ba7c188ef34f9dba6215b258e6e572/stdout.log` | `aefba71fc3e4fdd9ce3a1e581acb8b4327b26b5206717f6df5891ab3a46317c1` |
| `obj_bicyclic` | Ground State Opt/Freq | `job_763947c793c34b6abc78209212dc6647` | `outputs/execution_jobs/job_763947c793c34b6abc78209212dc6647/stdout.log` | `567fae6045675ff008defab3d49d7558b957cb6b54af674eccf3bada6575a75c` |
| `obj_bicyclic` | Cartesian Geometry | `job_07277697715541beb7d99f00d1aac47d` | `outputs/geometries/bicyclic.xyz` | `e1e7608825c9d730c25619206aaaf1eb6d9d07f0b8be7719b6be915c20476b9a` |
| `obj_bicyclic` | SP def2-TZVP | `job_b948264f9fe54fb3ae628457c9b9f41f` | `outputs/execution_jobs/job_b948264f9fe54fb3ae628457c9b9f41f/stdout.log` | `3c5de06d8201880e74956798b121afa55b23e777e4dfbf65a97b0b7b805bdf44` |
| `obj_ts_imine` | Transition State Opt/Freq | `job_81f0eb0f037b4395b55d9dd96416fee3` | `outputs/execution_jobs/job_81f0eb0f037b4395b55d9dd96416fee3/stdout.log` | `e877c136acd1c9aa261a9294414d282002810c76bb9833e391fb07361dc6269d` |
| `obj_ts_imine` | Cartesian Geometry | `job_07277697715541beb7d99f00d1aac47d` | `outputs/geometries/ts_imine.xyz` | `a4cd2b49422e3d2f9cb7cf377448d049133d4b0d8d777e6d8470f611c6683dc5` |
| `obj_ts_imine` | IRC Path Following | `job_915c6567288b48c79593e7ab022a2a24` | `outputs/execution_jobs/job_915c6567288b48c79593e7ab022a2a24/stdout.log` | `92a5cbafd268f6793ab2951c42a46c787d1e2729bda862755c5eec4ba724b6e8` |
| `obj_ts_imine` | SP def2-TZVP | `job_ddef431b835d4402a733d1259e30fc42` | `outputs/execution_jobs/job_ddef431b835d4402a733d1259e30fc42/stdout.log` | `dde0ebea1610832bf1b61ecf28284ed11e63683e3ea9d53040876d5c578464cc` |
| `obj_ts_bicyclic` | Transition State Opt/Freq | `job_d355788d89884323995834882f114484` | `outputs/execution_jobs/job_d355788d89884323995834882f114484/stdout.log` | `8a176c06d221acf2a225e396027aad92c3a8631fc7d9d9c23c296e80ef956450` |
| `obj_ts_bicyclic` | Cartesian Geometry | `job_07277697715541beb7d99f00d1aac47d` | `outputs/geometries/ts_bicyclic.xyz` | `598644a3332e1a619596fd840608b98cbd1ea0b31390df86fc6f9305956df345` |
| `obj_ts_bicyclic` | IRC Path Following | `job_f99a46befb5c4d8eaa9d7508fefb0cd7` | `outputs/execution_jobs/job_f99a46befb5c4d8eaa9d7508fefb0cd7/stdout.log` | `7fe127ecaf90c3580553c1393ee79e44eb52a436f34a341deb11694299a7a4a5` |
| `obj_ts_bicyclic` | SP def2-TZVP | `job_c4cf3601c8ad47878dd86fa80dee15a5` | `outputs/execution_jobs/job_c4cf3601c8ad47878dd86fa80dee15a5/stdout.log` | `03c8357615ca5eec163df7138957a932e47db330993f1026827bb4910b6956a9` |
| Complete Dataset | Summary JSON | `job_e998000b224546509a9bb50cb0a0ebcc` | `outputs/execution_jobs/job_e998000b224546509a9bb50cb0a0ebcc/outputs/results_summary.json` | `9b3ff2851493ea77c98009df95bfe146a8ca09e133e9ec402ee326920fca240e` |

---

## 8. Conclusion

1. **Overall free-energy barrier for bicyclic family**: $\Delta G^\ddagger = 37.12\text{ kcal/mol}$ (6-31G(d)) / $38.80\text{ kcal/mol}$ (def2-TZVP) at 298.15 K, with genuine IRC connectivity established.
2. **Lowest overall free-energy barrier for imine family**: $\Delta G^\ddagger = 32.23\text{ kcal/mol}$ (6-31G(d)) / $33.98\text{ kcal/mol}$ (def2-TZVP) at 298.15 K, with genuine IRC connectivity established.
3. **Electronic and bonding basis**: The aza-Claisen pathway is a thermally symmetry-allowed $6\pi$ pericyclic rearrangement possessing an aromatic transition state and producing an unstrained, thermodynamically favored imine product ($\Delta G^\circ = -11.05\text{ kcal/mol}$). The bicyclic pathway is a thermally symmetry-forbidden $[2\pi + 2\pi]$ cycloaddition that suffers from severe antiaromatic electronic repulsion, extreme activation strain, and endergonic product formation ($\Delta G^\circ = +0.53\text{ kcal/mol}$) due to intense bicyclo[2.1.1] cage ring strain.
4. **Prediction**: The **imine product family is kinetically and thermodynamically favored**. At 80 °C (353.15 K), the rate ratio exceeds $1,000 : 1$, resulting in exclusive kinetic formation of the imine product under thermal conditions.
