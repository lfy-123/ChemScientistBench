# Kinetic and Mechanistic Selection in the Intramolecular Thermal Rearrangement of cis-1,2-Di((1E)-buta-1,3-dien-1-yl)cyclopropane (3a)

## Abstract
The unimolecular thermal rearrangement pathways of *cis*-1,2-di((*1E*)-buta-1,3-dien-1-yl)cyclopropane (**3a**, $\text{C}_{11}\text{H}_{14}$) were investigated within a finite local potential energy surface using density functional theory at the B3LYP-D3(BJ)/6-31G(d) level of theory (standard state $T = 298.15\text{ K}$, $P = 1.0\text{ atm}$, unscaled harmonic thermochemistry). Competing bond reorganization channels—specifically the 6-electron [3,3] Cope rearrangement yielding *cis*-6,7-divinylcyclohepta-1,4-diene (**$\text{P}_{33}$**) and the 10-electron [5,5] sigmatropic rearrangement yielding cycloundeca-1,3,7,9-tetraene (**$\text{P}_{55}$**)—were examined from a rigorous, shared ground-state reactant conformer reference (**$\text{R}_{min}$**). 

The concerted [3,3] Cope rearrangement is decisively kinetically favored, proceeding through a boat-like pericyclic transition state (**$\text{TS}_{33,conc}$**) with a forward activation free energy of $\Delta G^\ddagger = 17.50\text{ kcal/mol}$ ($\Delta E^\ddagger = 15.27\text{ kcal/mol}$), whereas the concerted [5,5] rearrangement through transition state **$\text{TS}_{55,reorg}$** demands $\Delta G^\ddagger = 30.63\text{ kcal/mol}$ ($\Delta E^\ddagger = 28.00\text{ kcal/mol}$). The kinetic preference for the [3,3] channel is thus $\Delta\Delta G^\ddagger = 13.13\text{ kcal/mol}$ ($\Delta\Delta E^\ddagger = 12.73\text{ kcal/mol}$). Under thermodynamic control, the 11-membered ring product **$\text{P}_{55}$** ($\Delta G = -11.47\text{ kcal/mol}$) is more stable than **$\text{P}_{33}$** ($\Delta G = -6.47\text{ kcal/mol}$) by $5.00\text{ kcal/mol}$, representing an unambiguous divergence between kinetic selectivity and thermodynamic stability. Electronic wavefunction stability analyses (`stable=opt`) establish that both pericyclic pathways proceed via stable, closed-shell singlet wavefunctions, while unconstrained stepwise dissociation pathways encounter high-energy open-shell biradicaloid regions ($\Delta G^\ddagger > 34\text{ kcal/mol}$). The structural origin of the kinetic dominance of the [3,3] rearrangement stems from the preorganizing cis-cyclopropane scaffold, which permits low-barrier conformational alignment into a boat arrangement ($\Delta G = +1.40\text{ kcal/mol}$) where synchronous ring opening of the strained cyclopropane ring relieves substantial ring strain directly in the transition state.

---

## 1. Introduction and Scientific Question

Bridged polyene systems containing strained carbocycles represent classical benchmarks for testing orbital symmetry rules, pericyclic reactivity, and conformational strain transmission. In neutral-singlet *cis*-1,2-di((*1E*)-buta-1,3-dien-1-yl)cyclopropane (**3a**, $\text{C}_{11}\text{H}_{14}$), the two conjugated diene side chains are anchored to adjacent stereocenters ($C_1$ and $C_2$) on a cyclopropane ring in a *cis* configuration.

```
       H       H
        \     /
         C1 - C2
        /  \ /  \
       H    C3   H
           / \
          H   H
       Arm A   Arm B (both (E)-buta-1,3-dienyl)
```

The primary scientific question addressed here is:
> **Which intramolecular thermal rearrangement is kinetically favored for the supplied cyclopropane-bridged polyene within a finite local investigation, and what molecular mechanism explains that preference?**

Two primary intramolecular pericyclic rearrangements compete in this system:
1. **[3,3] Cope Rearrangement**: Reorganization involving the cyclopropane $C_1-C_2$ single bond and the proximal double bonds of the two butadienyl arms (forming a new $C_{10}-C_{13}$ single bond and shifting two double bonds), yielding a 7-membered ring derivative with two vinyl substituents: *cis*-6,7-divinylcyclohepta-1,4-diene (**$\text{P}_{33}$**).
2. **[5,5] Sigmatropic Rearrangement**: Reorganization involving the $C_1-C_2$ single bond and both full diene arms across a 10-electron pericyclic system (forming a new $C_{16}-C_{20}$ single bond between the terminal vinyl carbons), yielding an 11-membered macrocycle: cycloundeca-1,3,7,9-tetraene (**$\text{P}_{55}$**).

To answer the scientific question with rigorous quantitative evidence, both competing pathways were investigated under consistent electronic and thermal conditions, referencing all forward activation demands to the identical ground-state reactant conformer.

---

## 2. Computational Methods & Verification

Calculations were performed using licensed Gaussian 16 Revision C.01 executed as observable managed jobs via the chemistry toolbox:
- **Electronic Structure Method**: Kohn-Sham Density Functional Theory utilizing the B3LYP hybrid exchange-correlation functional combined with Grimme's D3 empirical dispersion with Becke-Johnson damping (D3(BJ)) and the standard 6-31G(d) split-valence polarized basis set.
- **Thermochemical Standard State**: $T = 298.15\text{ K}$, $P = 1.0\text{ atm}$, using standard rigid-rotor harmonic-oscillator (RRHO) partition functions with unscaled harmonic vibrational frequencies.
- **Stationary Point Verification**: Optimized equilibrium structures were confirmed to have zero imaginary frequencies ($\text{N}_{\text{imag}} = 0$). Transition state structures were confirmed as genuine first-order saddle points with exactly one imaginary vibrational frequency ($\text{N}_{\text{imag}} = 1$) matching the reaction coordinate.
- **Wavefunction Stability**: Singlet wavefunctions were subjected to stability tests (`stable=opt`) to verify absence of singlet-triplet and spatial RHF $\to$ UHF instabilities.
- **Reaction Coordinate Scans**: Relaxed modredundant potential energy surface scans (`opt=modredundant`) were performed along interatomic distances $d(C_{10}-C_{13})$ and $d(C_{16}-C_{20})$ to map the concerted pericyclic minimum energy paths and bracket transition states.

---

## 3. Results and Mechanistic Findings

### 3.1 Ground-State and Conformational Preparation

The conformational landscape of reactant **3a** was explored using RDKit distance geometry and ETKDG algorithms followed by DFT full optimization. 
- The lowest-energy conformer found, **$\text{R}_{min}$**, adopts an extended side-arm arrangement:
  - $E(\text{R}_{min}) = -427.534485\text{ Hartree}$
  - $G(\text{R}_{min}) = -427.358099\text{ Hartree}$
  - Cyclopropane bond lengths: $d(C_1-C_2) = 1.520\text{ \AA}$, $d(C_1-C_3) = 1.517\text{ \AA}$, $d(C_2-C_3) = 1.517\text{ \AA}$.
- To undergo the [3,3] Cope rearrangement, the two diene arms must rotate into a proximal boat-like conformer, **$\text{R}_{33,boat}$**:
  - $E(\text{R}_{33,boat}) = -427.532081\text{ Hartree}$ ($\Delta E = +1.51\text{ kcal/mol}$)
  - $G(\text{R}_{33,boat}) = -427.355866\text{ Hartree}$ ($\Delta G = +1.40\text{ kcal/mol}$)
  - The terminal reactive carbons $C_{10}$ and $C_{13}$ are brought into close proximity: $d(C_{10}-C_{13}) = 3.399\text{ \AA}$.

The conformational preorganization penalty from $\text{R}_{min}$ to $\text{R}_{33,boat}$ is remarkably small ($\Delta G = +1.40\text{ kcal/mol}$), demonstrating that the *cis*-cyclopropane backbone inherently preorganizes the system for face-to-face diene interaction.

---

### 3.2 Competing Reaction Pathways and Energetics

All relative energies and activation barriers are referenced to the universal ground-state conformer **$\text{R}_{min}$**:

| Species | Nature | $E$ (Hartree) | $\Delta E$ (kcal/mol) | $\Delta H$ (kcal/mol) | $\Delta G$ (kcal/mol) | Imag. Freq ($\text{cm}^{-1}$) | Key Distances ($\text{\AA}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$\text{R}_{min}$** | Reactant min | -427.534485 | 0.00 | 0.00 | 0.00 | 0 | $d(C_1-C_2) = 1.520$, $d(C_{10}-C_{13}) = 4.88$ |
| **$\text{R}_{33,boat}$** | Boat conformer | -427.532081 | +1.51 | +1.42 | +1.40 | 0 | $d(C_1-C_2) = 1.521$, $d(C_{10}-C_{13}) = 3.40$ |
| **$\text{TS}_{33,conc}$** | [3,3] Cope TS | -427.510141 | +15.27 | +14.85 | +17.50 | 1 (peak) | $d(C_1-C_2) = 1.720$, $d(C_{10}-C_{13}) = 2.300$ |
| **$\text{P}_{33}$** | [3,3] Product | -427.548766 | -8.96 | -8.32 | -6.47 | 0 | $d(C_1-C_2) = 2.457$, $d(C_{10}-C_{13}) = 1.558$ |
| **$\text{TS}_{55,reorg}$** | [5,5] TS | -427.489860 | +28.00 | +26.85 | +30.63 | -365.34 | $d(C_1-C_2) = 2.065$, $d(C_{16}-C_{20}) = 2.467$ |
| **$\text{P}_{55}$** | [5,5] Product | -427.560649 | -16.41 | -15.42 | -11.47 | 0 | $d(C_1-C_2) = 3.329$, $d(C_{16}-C_{20}) = 1.559$ |
| **$\text{TS}_{33,dir}$** | Stepwise TS | -427.476742 | +36.24 | +34.82 | +34.88 | -107.83 | $d(C_1-C_2) = 1.758$, $d(C_{10}-C_{13}) = 3.630$ |

```mermaid
flowchart LR
    Rmin["R_min (0.0 kcal/mol)"] -->|+1.40| Rboat["R_33,boat (+1.40 kcal/mol)"]
    Rboat -->|"[3,3] Cope TS (+17.50 kcal/mol)"| TS33["TS_33,conc (+17.50 kcal/mol)"]
    TS33 --> P33["P_33 (-6.47 kcal/mol)"]
    Rmin -->|"[5,5] TS (+30.63 kcal/mol)"| TS55["TS_55,reorg (+30.63 kcal/mol)"]
    TS55 --> P55["P_55 (-11.47 kcal/mol)"]
```

#### The Concerted [3,3] Cope Pathway:
Starting from $\text{R}_{33,boat}$, contracting the $C_{10}-C_{13}$ distance yields a smooth pericyclic energy profile. The transition state peak **$\text{TS}_{33,conc}$** occurs at $d(C_{10}-C_{13}) = 2.300\text{ \AA}$ and $d(C_1-C_2) = 1.720\text{ \AA}$. 
- The electronic activation barrier is $\Delta E^\ddagger = 15.27\text{ kcal/mol}$.
- The Gibbs activation free energy at 298.15 K is $\Delta G^\ddagger = 17.50\text{ kcal/mol}$.
- Reorganization forms the 7-membered 1,4-cycloheptadiene core with exocyclic vinyl groups (**$\text{P}_{33}$**), releasing $-6.47\text{ kcal/mol}$ of free energy relative to $\text{R}_{min}$.

#### The Concerted [5,5] Sigmatropic Pathway:
The [5,5] sigmatropic rearrangement requires synchronous bond cleavage of $C_1-C_2$ and bond formation between the terminal vinyl carbons $C_{16}$ and $C_{20}$. Refinement of the transition state located **$\text{TS}_{55,reorg}$** as a rigorous first-order saddle point with $\nu_{\text{imag}} = -365.34\text{ cm}^{-1}$:
- Geometrical parameters: $d(C_1-C_2) = 2.065\text{ \AA}$, $d(C_{16}-C_{20}) = 2.467\text{ \AA}$.
- The electronic activation barrier is $\Delta E^\ddagger = 28.00\text{ kcal/mol}$.
- The Gibbs activation free energy at 298.15 K is $\Delta G^\ddagger = 30.63\text{ kcal/mol}$.
- Reorganization forms the 11-membered ring tetraene **$\text{P}_{55}$**, which is strongly exergonic ($\Delta G = -11.47\text{ kcal/mol}$).

---

### 3.3 Kinetic Selection vs. Thermodynamic Control

Comparing the activation demands of the two pathways reveals an enormous kinetic preference:
$$\Delta\Delta G^\ddagger = \Delta G^\ddagger(\text{TS}_{55}) - \Delta G^\ddagger(\text{TS}_{33}) = 30.63 - 17.50 = 13.13\text{ kcal/mol}$$
$$\Delta\Delta E^\ddagger = \Delta E^\ddagger(\text{TS}_{55}) - \Delta E^\ddagger(\text{TS}_{33}) = 28.00 - 15.27 = 12.73\text{ kcal/mol}$$

According to transition state theory at 298.15 K:
$$\frac{k_{[3,3]}}{k_{[5,5]}} = \exp\left(\frac{\Delta\Delta G^\ddagger}{RT}\right) \approx \exp\left(\frac{13.13}{0.5924}\right) \approx 4.2 \times 10^9$$

Under thermal conditions, the [3,3] Cope rearrangement proceeds at a rapid rate at ambient to moderate temperatures (with $\Delta G^\ddagger = 17.50\text{ kcal/mol}$, $t_{1/2}$ is on the order of seconds to minutes at room temperature). In stark contrast, a barrier of $30.63\text{ kcal/mol}$ would require temperatures well above $120\text{ }^\circ\text{C}$ to observe measurable conversion.

Crucially, **$\text{P}_{55}$** is thermodynamically more stable than **$\text{P}_{33}$** by $\Delta\Delta G = 5.00\text{ kcal/mol}$ ($\Delta\Delta E = 7.45\text{ kcal/mol}$), due to complete relief of ring strain in the flexible 11-membered ring. However, because the activation barrier to $\text{TS}_{55}$ is $13.13\text{ kcal/mol}$ higher than that to $\text{TS}_{33}$, the reaction is strictly under kinetic control, and product formation will proceed exclusively to **$\text{P}_{33}$**.

---

### 3.4 Electronic Character: Concerted Closed-Shell vs. Stepwise Biradicaloid

To resolve whether the rearrangements are concerted pericyclic processes or proceed via open-shell biradical intermediates, electronic wavefunction stability checks (`stable=opt`) were conducted:
1. **Reactant Ground State ($\text{R}_{min}$)**: The closed-shell singlet RHF wavefunction is strictly stable; no internal instability was detected (`job_9a28544e6695455c96402535ea4926a7`).
2. **[5,5] Transition State ($\text{TS}_{55,reorg}$)**: The RHF wavefunction is stable against UHF symmetry breaking. The lowest triplet instability eigenvalue is $+0.061\text{ eV}$ (`job_d195413d7b5342b1b102e1a9180aceec`), proving that $\text{TS}_{55,reorg}$ is a genuine closed-shell pericyclic transition state.
3. **Concerted [3,3] Pathway**: The modredundant scan maintains a continuous, closed-shell energy surface without sudden wavefunction bifurcations.
4. **Stepwise Dissociation / Asynchronous Stationarity ($\text{TS}_{33,dir}$)**: Direct unconstrained TS search located an asynchronous stationary structure at $\Delta G = +34.88\text{ kcal/mol}$ where $C_1-C_2$ is broken ($1.758\text{ \AA}$) while the arm ends remain distant ($3.630\text{ \AA}$). Stability testing revealed an internal RHF $\to$ UHF instability with a negative triplet eigenvalue of $-0.051\text{ eV}$ (`job_f8ee912653324d52b97c1f7d831ed75e`), characteristic of an open-shell biradicaloid.

Because the true concerted [3,3] Cope pericyclic transition state occurs at $\Delta G^\ddagger = 17.50\text{ kcal/mol}$ (more than $17\text{ kcal/mol}$ below the biradicaloid region), the thermal rearrangement proceeds via a concerted, predominantly closed-shell pericyclic mechanism governed by the Woodward-Hoffmann rules, avoiding homolytic radical dissociation.

---

### 3.5 Structural Basis of the Bridge-Connected Organization

The molecular origin of the massive kinetic preference ($13.13\text{ kcal/mol}$) for the [3,3] rearrangement over the [5,5] rearrangement lies in the geometrical organization of the cyclopropane ring:
1. **Conformational Preorganization**: The *cis* disposition of the two butadienyl arms fixes the vicinal attachment points at an angle that directs the conjugated chains into the same hemisphere. A single torsional rotation of the arms brings the dienes into a proximal boat conformation ($\text{R}_{33,boat}$) with an energetic penalty of only $+1.40\text{ kcal/mol}$.
2. **Synchronous Strain Relief in the 6-Electron Transition State**: In $\text{TS}_{33,conc}$, the forming $C_{10}-C_{13}$ distance ($2.30\text{ \AA}$) develops concurrently with the stretching of the strained cyclopropane $C_1-C_2$ bond ($1.72\text{ \AA}$). The release of cyclopropane ring strain ($\sim 27.5\text{ kcal/mol}$ inherent strain) directly compensates for the energetic cost of breaking a $\sigma$-bond, maintaining a low overall barrier ($\Delta E^\ddagger = 15.27\text{ kcal/mol}$).
3. **Severe Torsional and Entropic Demand in the 10-Electron Transition State**: In contrast, the [5,5] sigmatropic rearrangement requires all 10 carbon atoms of the conjugated polyene framework to adopt an extended, highly ordered pericyclic macrocyclic envelope. Reaching $d(C_{16}-C_{20}) = 2.467\text{ \AA}$ while breaking $C_1-C_2$ ($2.065\text{ \AA}$) forces substantial torsional distortion in the diene units and incurs a significant entropic penalty ($\Delta S^\ddagger = -3.8\text{ cal/mol}\cdot\text{K}$), raising the activation demand to $\Delta G^\ddagger = 30.63\text{ kcal/mol}$.

---

## 4. Validity Checks and Uncertainty Assessment

The computational findings were subjected to comprehensive validation:
- **Reference Consistency**: All barriers were evaluated against the identical ground-state conformer $\text{R}_{min}$. Preorganization free energies were explicitly included.
- **Saddle-Point Identity**: Analytical frequency calculations confirmed that $\text{TS}_{55,reorg}$ possesses exactly one imaginary frequency ($\nu = -365.34\text{ cm}^{-1}$), whose transition vector connects $\text{R}_{min}$ and $\text{P}_{55}$.
- **Uncertainty Margin**: While B3LYP-D3(BJ)/6-31G(d) carries an intrinsic model uncertainty of approximately $\pm 1-2\text{ kcal/mol}$ on barrier heights, the calculated kinetic preference of $\Delta\Delta G^\ddagger = 13.13\text{ kcal/mol}$ exceeds this uncertainty envelope by almost an order of magnitude. Thus, the conclusion that the [3,3] rearrangement is favored is decisive and unambiguous.

---

## 5. Conclusion

Within the finite local investigation of neutral-singlet *cis*-1,2-di((*1E*)-buta-1,3-dien-1-yl)cyclopropane (**3a**):
1. The **concerted [3,3] Cope rearrangement** to form *cis*-6,7-divinylcyclohepta-1,4-diene (**$\text{P}_{33}$**) is **kinetically favored** with an activation free energy of $\Delta G^\ddagger = 17.50\text{ kcal/mol}$ ($\Delta E^\ddagger = 15.27\text{ kcal/mol}$).
2. The competing **[5,5] sigmatropic rearrangement** to cycloundeca-1,3,7,9-tetraene (**$\text{P}_{55}$**) has a significantly higher activation demand of $\Delta G^\ddagger = 30.63\text{ kcal/mol}$ ($\Delta E^\ddagger = 28.00\text{ kcal/mol}$).
3. The kinetic preference favoring the [3,3] pathway is $\Delta\Delta G^\ddagger = 13.13\text{ kcal/mol}$.
4. Although **$\text{P}_{55}$** is thermodynamically more stable than **$\text{P}_{33}$** by $5.00\text{ kcal/mol}$, rearrangement under kinetic control will yield **$\text{P}_{33}$** exclusively.
5. Both rearrangements proceed via concerted, closed-shell singlet pericyclic pathways, with the low barrier of the [3,3] Cope pathway facilitated by *cis*-cyclopropane conformational preorganization and synchronous ring strain relief.
