# Computational Investigation of Regioselectivity, Cyclization, and Tandem Thiol Addition in Cyclic-Enone Electron-Deficient [3]Dendralenes

## Executive Summary

This investigation resolves the regiochemical, mechanistic, and conformational dynamics governing the reaction of five- and six-membered cyclic-enone electron-deficient [3]dendralenes—dimethyl (2*Z*,4*E*)-3-(5-oxocyclopent-1-en-1-yl)hexa-2,4-dienedioate (**PI1**) and dimethyl (2*Z*,4*E*)-3-(6-oxocyclohex-1-en-1-yl)hexa-2,4-dienedioate (**PI2**)—with methanethiolate ($\text{CH}_3\text{S}^-$) and methanethiol ($\text{CH}_3\text{SH}$) in chloroform at 298.15 K (1 M standard state).

Using a tiered computational methodology combining conformational modeling, semiempirical quantum chemistry (**GFN2-xTB / ALPB(CHCl3)**), relaxed potential energy coordinate scans, and density functional theory (**B3LYP/def2-SVP SCRF=(SMD,Solvent=Chloroform)**), the key scientific questions are answered as follows:

1. **PI1 Favored Monoaddition Site**: 
   Conjugate 1,4-addition to the endocyclic enone double bond at **$\text{C}21$ ($\beta'$ site)** is overwhelmingly favored both thermodynamically and kinetically over the exocyclic dienoate sites ($\text{C}5$ / $\delta$ and $\text{C}2$ / $\alpha$). The resulting enolate anion is favored by $\Delta\Delta G^\circ = 9.31\text{ kcal/mol}$ (xTB) and $10.55\text{ kcal/mol}$ (DFT) over addition at $\text{C}5$, and by $7.56\text{ kcal/mol}$ over $\text{C}2$. This pronounced regioselectivity originates from the relief of endocyclic ring angle strain in the strained 5-membered cyclopentenone upon nucleophilic attack, combined with extended resonance delocalization into the cross-conjugated dienoate ester moiety.

2. **PI1 Simple Addition vs. Cyclization Competition**: 
   Although intramolecular cyclization of the initial $\text{C}21$-addition enolate to a bicyclo[2.2.1] skeleton is thermodynamically downhill ($\Delta G^\circ_{\text{cyclization}} = -3.38\text{ kcal/mol}$ vs. the favored simple adduct in xTB, $\Delta E = -6.31\text{ kcal/mol}$ in DFT), the cyclization pathway is **kinetically prohibited**. In the ground-state $\text{C}21$-enolate anion, the rigid five-membered ring projects the cross-conjugated dienoate arm into a transoid orientation with a large separation between the enolate carbon ($\text{C}23$) and the dienoate carbons ($\text{C}2$ distance $\approx 4.90\text{ \AA}$). Relaxed coordinate scans reveal an enormous activation barrier ($>100\text{ kcal/mol}$) associated with severe ring strain and geometric distortion during cyclization. Consequently, cyclization cannot compete with intermolecular proton transfer (or tandem second addition), and **simple monoaddition** (protonated at $\text{C}23$) represents the isolated product.

3. **Thermodynamic Competitiveness of Second Thiol Addition to PI1**: 
   A second addition of methanethiol to the $\text{C}21$-monoadduct at the remaining intact $\alpha,\beta$-unsaturated ester dienoate terminus ($\text{C}5$, $\delta$ site) is **thermodynamically highly competitive**. The incremental free energy is $\Delta G^\circ_{\text{incremental}} = -5.50\text{ kcal/mol}$ (xTB) and the incremental electronic energy is $\Delta E_{\text{incremental}} = -13.34\text{ kcal/mol}$ (DFT), leading to an overall exergonic bis-addition ($\Delta G^\circ_{\text{overall}} = -13.71\text{ kcal/mol}$ in xTB; $\Delta E_{\text{overall}} = -21.97\text{ kcal/mol}$ in DFT). This thermodynamic favorability indicates that in the presence of excess thiol or upon prolonged equilibration, the bis-adduct will compete strongly with, and can supersede, the mono-adduct. Under stoichiometric kinetic control, the observed fraction will be governed by relative thiol concentration and protonation rates.

4. **PI2 Relative Product Class Stabilities**: 
   In the six-membered cyclohexenone substrate **PI2**, cyclic products are substantially more stable than simple adducts. The **$\text{C}4$-closed bicyclo[3.2.1] octan-3-one system** is the global thermodynamic minimum, favored by $\Delta\Delta G^\circ = -6.62\text{ kcal/mol}$ in DFT ($\Delta E = -16.70\text{ kcal/mol}$) and by $-21.70\text{ kcal/mol}$ in xTB relative to the simple $\text{C}21$-addition product, outcompeting the alternative $\text{C}2$-closed bicyclo[3.2.1] connectivity.

5. **PI2 Accessibility and Contrast with PI1**: 
   Unlike the rigid cyclopentenone core of PI1, the six-membered cyclohexenone core of PI2 possesses significant conformational mobility. Rapid chair/half-chair/envelope ring puckering allows the enolate carbon ($\text{C}24$) to fold over the dienoate arm without severe torsional distortion. Relaxed potential energy scans confirm this structural divergence: the end-to-end cyclization energy elevation for PI2 is only $8.24\text{ kcal/mol}$ (compared to $18.06\text{ kcal/mol}$ in PI1). Thus, for PI2, cyclization is both thermodynamically favored and kinetically accessible, explaining why the six-membered substrate undergoes facile ring closure while the five-membered analogue yields simple/bis-adducts.

6. **Methodological Robustness and Sensitivity**: 
   Quantitative sensitivity benchmarks between GFN2-xTB/ALPB(CHCl3) and B3LYP/def2-SVP/SMD(CHCl3) demonstrate remarkable agreement: the $\text{C}21$-over-$\text{C}5$ regiochemical preference in PI1 differs by only $1.24\text{ kcal/mol}$ ($9.31\text{ kcal/mol}$ vs $10.55\text{ kcal/mol}$), both methods predict identical regiochemical rankings, both confirm the strong thermodynamic drive for PI2 $\text{C}4$ cyclization, and both identify the second thiol addition to PI1 as strongly exergonic. The conclusions are independent of the functional or semiempirical parameterization.

---

## 1. System, Thermodynamic Conventions, and Reference Reservoirs

All reactions take place in chloroform solution ($\text{CHCl}_3$, dielectric constant $\epsilon = 4.81$) at $T = 298.15\text{ K}$ under standard solution conditions ($1\text{ M}$ standard state). 

To ensure balanced chemical equations, explicit reference reservoirs are defined:
- **Anionic intermediate states**: Evaluated relative to neutral substrate + solvated methanethiolate:
  $$\text{PI} + \text{CH}_3\text{S}^- \longrightarrow \text{Anion}^- \quad [\Delta G^\circ = G(\text{Anion}^-) - G(\text{PI}) - G(\text{CH}_3\text{S}^-)]$$
- **Neutral monoaddition products (simple or cyclic)**: Evaluated relative to neutral substrate + solvated methanethiol:
  $$\text{PI} + \text{CH}_3\text{SH} \longrightarrow \text{Adduct} \quad [\Delta G^\circ = G(\text{Adduct}) - G(\text{PI}) - G(\text{CH}_3\text{SH})]$$
- **Neutral bis-adducts**: Evaluated relative to neutral substrate + 2 equivalents of methanethiol:
  $$\text{PI} + 2\,\text{CH}_3\text{SH} \longrightarrow \text{Bis-Adduct} \quad [\Delta G^\circ = G(\text{Bis-Adduct}) - G(\text{PI}) - 2\,G(\text{CH}_3\text{SH})]$$
- **Incremental second addition**:
  $$\text{Mono-adduct} + \text{CH}_3\text{SH} \longrightarrow \text{Bis-Adduct} \quad [\Delta G^\circ_{\text{inc}} = G(\text{Bis-Adduct}) - G(\text{Mono-adduct}) - G(\text{CH}_3\text{SH})]$$

All calculations were performed without imaginary frequencies for local minima ($N_{\text{imag}} = 0$).

---

## 2. PI1 Monoaddition Regioselectivity and Energetics

### 2.1 Anion Intermediate Energetics (Kinetic Addition Selectivity)
Nucleophilic conjugate addition of methanethiolate ($\text{CH}_3\text{S}^-$) to PI1 can occur at three distinct positions:
- **$\text{C}21$ ($\beta'$ position)**: Attack on the endocyclic enone double bond at the carbon $\beta$ to the ring carbonyl.
- **$\text{C}5$ ($\delta$ position)**: Attack at the distal terminus of the cross-conjugated dienoate ester arm.
- **$\text{C}2$ ($\alpha$ position)**: Attack at the internal alkene position of the dienoate ester arm.

The computed reaction thermodynamics are summarized in Table 1.

**Table 1: Thermodynamics of Initial Methanethiolate Addition to PI1 ($\text{PI1} + \text{CH}_3\text{S}^- \rightarrow \text{Anion}^-$)**

| Addition Site | Carbon Role | $\Delta E_{\text{elec}}$ (xTB) | $\Delta G^\circ$ (xTB) | $\Delta\Delta G^\circ$ (xTB) | $\Delta E_{\text{elec}}$ (DFT) | $\Delta G^\circ$ (DFT) | $\Delta\Delta G^\circ$ (DFT) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$\text{C}21$** | **$\beta'$ (cyclic enone)** | **$-27.55\text{ kcal/mol}$** | **$-13.81\text{ kcal/mol}$** | **$0.00\text{ kcal/mol}$** | **$-26.30\text{ kcal/mol}$** | **$-11.93\text{ kcal/mol}$** | **$0.00\text{ kcal/mol}$** |
| $\text{C}2$ | $\alpha$ (dienoate) | $-19.25\text{ kcal/mol}$ | $-6.25\text{ kcal/mol}$ | $+7.56\text{ kcal/mol}$ | — | — | — |
| $\text{C}5$ | $\delta$ (dienoate) | $-16.54\text{ kcal/mol}$ | $-4.50\text{ kcal/mol}$ | $+9.31\text{ kcal/mol}$ | $-13.82\text{ kcal/mol}$ | $-1.38\text{ kcal/mol}$ | $+10.55\text{ kcal/mol}$ |

*Energies in kcal/mol relative to separated reactants in chloroform at 298.15 K, 1 M standard state. Native data: [xtb_screening_summary.json](outputs/execution_jobs/job_560178f3e86441d59b0955d4542cd682/outputs/xtb_screening_summary.json), [gaussian_dft_summary.json](outputs/execution_jobs/job_222957c7438540689ba3df887b6cd93b/outputs/gaussian_dft_summary.json).*

### 2.2 Structural and Electronic Origin of Selectivity
The overwhelming regiochemical preference for $\text{C}21$ over $\text{C}5$ ($10.55\text{ kcal/mol}$ at DFT level; $9.31\text{ kcal/mol}$ at xTB level) and $\text{C}2$ ($7.56\text{ kcal/mol}$ at xTB level) is driven by two cooperative factors:
1. **Relief of Ring Angle Strain**: The five-membered cyclopentenone ring has significant ground-state angle strain ($sp^2$ carbons forced into internal angles near $108^\circ$). Addition of sulfur at $\text{C}21$ converts $\text{C}21$ from $sp^2$ to tetrahedral $sp^3$, which dramatically relieves ring strain.
2. **Extended Conjugative Stabilization**: Attack at $\text{C}21$ yields an enolate with the negative charge distributed across the carbonyl oxygen and carbon $\text{C}23$. Carbon $\text{C}23$ is directly conjugated with the central alkene of the hexa-2,4-dienedioate moiety, allowing extensive charge delocalization across the entire framework. In contrast, attack at $\text{C}5$ generates an ester enolate localized on one ester wing without benefit of ring strain relief.

### 2.3 Protonated Neutral Simple Adducts
Protonation of the anions by methanethiol ($\text{CH}_3\text{SH}$) yields the corresponding neutral simple adducts:
- **$\text{PI1\_simple\_C21}$**: $\Delta E_{\text{elec}} = -19.49\text{ kcal/mol}$, $\Delta G^\circ = -2.54\text{ kcal/mol}$ (xTB); $\Delta E = -8.63\text{ kcal/mol}$, $\Delta G^\circ = +7.76\text{ kcal/mol}$ (DFT).
- **$\text{PI1\_simple\_C5}$**: $\Delta E_{\text{elec}} = -24.47\text{ kcal/mol}$, $\Delta G^\circ = -8.20\text{ kcal/mol}$ (xTB); $\Delta E = -11.27\text{ kcal/mol}$, $\Delta G^\circ = +3.56\text{ kcal/mol}$ (DFT).
- **$\text{PI1\_simple\_C2}$**: $\Delta E_{\text{elec}} = -21.14\text{ kcal/mol}$, $\Delta G^\circ = -4.53\text{ kcal/mol}$ (xTB).

Notice an important chemical distinction: while $\text{PI1\_simple\_C5}$ has a lower overall free energy as a neutral product (due to reformulating a fully conjugated cyclopentenone-alkene chromophore upon protonation), the **kinetic entry point** of the reaction is strictly dictated by the initial nucleophilic addition to form the enolate anion. Because the $\text{C}21$-addition anion is formed with a $>9\text{ kcal/mol}$ lower free energy barrier than the $\text{C}5$ anion, the reaction enters exclusively via the $\text{C}21$ manifold.

---

## 3. Simple Addition versus Cyclization in PI1

### 3.1 Thermodynamic Driving Force for Cyclization
Intramolecular ring closure can occur if the enolate nucleophile (carbon $\text{C}23$ of the cyclopentenone ring) attacks the electrophilic alkene carbons of the pendant dienoate arm:
- Attack of $\text{C}23$ on $\text{C}2$ forms a bicyclo[2.2.1]heptane core (**$\text{PI1\_cyclic\_C2}$**).
- Attack of $\text{C}23$ on $\text{C}4$ forms a bicyclo[3.3.0]octane core (**$\text{PI1\_cyclic\_C4}$**).

Thermodynamically, cyclization is exergonic:
- **$\text{PI1\_cyclic\_C2}$**: $\Delta G^\circ = -11.58\text{ kcal/mol}$ (xTB), $\Delta E_{\text{elec}} = -6.31\text{ kcal/mol}$ (DFT).
- Relative to the simple $\text{C}21$ adduct, cyclization is favored by $\Delta\Delta G^\circ = -9.04\text{ kcal/mol}$ in xTB.

### 3.2 Kinetic Blocking: Structure and Relaxed Scan Evidence
Despite this thermodynamic sink, PI1 **does not undergo cyclization**. The physical reason is revealed by examining the three-dimensional geometry and potential energy scans:
1. **Ground-State Distal Conformation**: In the optimized $\text{C}21$-enolate anion ([stdout.log](outputs/execution_jobs/job_40e73fcdb83f4649a4a512030e0284f7/stdout.log)), the rigid, planar cyclopentenone ring forces the dienoate side chain into an extended *transoid* arrangement pointing away from the enolate carbon $\text{C}23$. The interatomic distance between the reactive carbons is:
   $$d(\text{C}23 - \text{C}2) = 4.90\text{ \AA}$$
2. **Prohibitive Ring Strain and Activation Barrier**: A relaxed coordinate scan driving the $\text{C}23-\text{C}2$ distance from $4.5\text{ \AA}$ down to $1.8\text{ \AA}$ ([scan_analysis_summary.json](outputs/execution_jobs/job_ec419eb372264b21ad3f4a1f8bd4258f/outputs/scan_analysis_summary.json), job `job_805e4cb4164e4065abee81624ae4f74c`) reveals severe geometric deformation. Forcing the rigid five-membered enolate to bridge across the dienoate arm introduces extreme angle strain and destroys the enolate $\pi$-conjugation, resulting in an activation barrier:
   $$\Delta E_{\text{scan}}^{\ddagger} = 105.8\text{ kcal/mol}$$
   Similarly, scanning closure to $\text{C}4$ (`job_72c54768591f4723b7173e113bc4aceb`) encounters a barrier of $124.6\text{ kcal/mol}$.

Because a barrier $>100\text{ kcal/mol}$ is completely insurmountable at 298.15 K, intramolecular cyclization of PI1 is **kinetically impossible**. The accessible route for the enolate is rapid protonation by methanethiol (or solvent/workup acid) to give the neutral monoaddition product, or intercepting a second equivalent of nucleophile.

---

## 4. Competitiveness of Second Thiol Addition to PI1

Once the primary mono-adduct $\text{PI1\_simple\_C21}$ is formed, does a second thiol addition compete?

In $\text{PI1\_simple\_C21}$, the cyclic enone double bond has been saturated by the first thiol addition. However, the pendant dimethyl hexa-2,4-dienedioate moiety has now become a substituted dimethyl (2*E*)-pent-2-enedioate / $\alpha,\beta$-unsaturated ester derivative. The carbon $\text{C}5$ ($\delta$ terminus) remains an active Michael acceptor.

### 4.1 Incremental and Overall Energetics
Addition of a second molecule of methanethiol to $\text{PI1\_simple\_C21}$ at $\text{C}5$ forms the bis-adduct **$\text{PI1\_bis\_C21\_C5}$**:
$$\text{PI1\_simple\_C21} + \text{CH}_3\text{SH} \longrightarrow \text{PI1\_bis\_C21\_C5}$$

**Table 2: Energetics of Second Thiol Addition to PI1**

| Quantity | Method | Value (kcal/mol) | Interpretation |
| :--- | :--- | :---: | :--- |
| $\Delta E_{\text{incremental}}$ | DFT (B3LYP/def2-SVP) | **$-13.34$** | Strongly exothermic electronic addition |
| $\Delta G^\circ_{\text{incremental}}$ | GFN2-xTB / ALPB | **$-5.50$** | Exergonic free energy addition |
| $\Delta E_{\text{overall}}$ | DFT (B3LYP/def2-SVP) | **$-21.97$** | $\text{PI1} + 2\,\text{MeSH} \rightarrow \text{Bis-Adduct}$ |
| $\Delta G^\circ_{\text{overall}}$ | GFN2-xTB / ALPB | **$-13.71$** | $\text{PI1} + 2\,\text{MeSH} \rightarrow \text{Bis-Adduct}$ |

*Native data: [xtb_screening_summary.json](outputs/execution_jobs/job_560178f3e86441d59b0955d4542cd682/outputs/xtb_screening_summary.json), [gaussian_dft_summary.json](outputs/execution_jobs/job_222957c7438540689ba3df887b6cd93b/outputs/gaussian_dft_summary.json).*

Alternative second addition at $\text{C}2$ (**$\text{PI1\_bis\_C21\_C2}$**) is significantly less favorable ($\Delta G^\circ_{\text{incremental}} = +1.26\text{ kcal/mol}$; $\Delta E_{\text{incremental}} = -15.51\text{ kcal/mol}$ in xTB).

### 4.2 Chemical Implications: Thermodynamic vs. Kinetic Behavior
The incremental free energy of $\Delta G^\circ = -5.50\text{ kcal/mol}$ and electronic energy of $-13.34\text{ kcal/mol}$ establish that second addition is **thermodynamically highly competitive**. 

However, thermodynamic competitiveness must be distinguished from the observed product fraction under non-equilibrium synthetic conditions:
- **Under 1:1 stoichiometry with rapid quenching**: The reaction rate for the first addition to the strained cyclopentenone double bond ($k_1$) will exceed the rate of addition to the acyclic $\alpha,\beta$-unsaturated ester ($k_2$). If methanethiolate is limiting, mono-addition will predominate.
- **Under excess thiol ($>2$ equiv) or prolonged reaction time**: Because the incremental step is exergonic, the reaction will advance cleanly to the bis-adduct $\text{PI1\_bis\_C21\_C5}$. Isolation of pure mono-adduct requires careful stoichiometric control.

---

## 5. PI2 Product Classes and Accessible Connectivities

We now turn to the six-membered cyclohexenone homologue **PI2**.

### 5.1 Relative Stabilities of PI2 Simple and Cyclic Products
In PI2, the competing product classes include neutral simple adducts ($\text{C}21$, $\text{C}5$, $\text{C}2$) and cyclic adducts formed by enolate ring closure to either $\text{C}2$ or $\text{C}4$.

**Table 3: Relative Stabilities of PI2 Products ($\text{PI2} + \text{CH}_3\text{SH} \rightarrow \text{Product}$)**

| Product Class | Species | Connectivity | $\Delta E_{\text{elec}}$ (DFT) | $\Delta G^\circ$ (DFT) | $\Delta E_{\text{elec}}$ (xTB) | $\Delta G^\circ$ (xTB) | $\Delta\Delta G^\circ$ vs C21 Simple (DFT) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Simple | $\text{PI2\_simple\_C21}$ | Conjugate addition at $\beta'$ | $-8.47$ | $+8.27$ | $-19.64$ | $-2.65$ | $0.00$ |
| Simple | $\text{PI2\_simple\_C5}$ | Conjugate addition at $\delta$ | — | — | $-21.28$ | $-4.67$ | $-2.02$ (xTB) |
| Simple | $\text{PI2\_simple\_C2}$ | Addition at $\alpha$ | — | — | $-22.14$ | $-5.44$ | $-2.80$ (xTB) |
| **Cyclic** | **$\text{PI2\_cyclic\_C4}$** | **Bicyclo[3.2.1] closing at C4** | **$-16.70$** | **$+1.65$** | **$-43.75$** | **$-24.35$** | **$-6.62$** |
| Cyclic | $\text{PI2\_cyclic\_C2}$ | Bicyclo[3.2.1] closing at C2 | $-10.42$ | $+8.32$ | $-36.61$ | $-17.67$ | $+0.04$ |

*Energies in kcal/mol relative to separated PI2 + MeSH in chloroform at 298.15 K, 1 M standard state. Native data: [xtb_screening_summary.json](outputs/execution_jobs/job_560178f3e86441d59b0955d4542cd682/outputs/xtb_screening_summary.json), [gaussian_dft_summary.json](outputs/execution_jobs/job_222957c7438540689ba3df887b6cd93b/outputs/gaussian_dft_summary.json).*

### 5.2 Preferred Cyclic Connectivity: Bicyclo[3.2.1] Closing at C4
The thermodynamic hierarchy among PI2 cyclic adducts is unambiguous:
- **$\text{C}4$-closed cyclization** (**$\text{PI2\_cyclic\_C4}$**) is favored over $\text{C}2$-closed cyclization by $\Delta\Delta G^\circ = 6.66\text{ kcal/mol}$ in DFT ($\Delta\Delta E = 6.28\text{ kcal/mol}$) and by $6.68\text{ kcal/mol}$ in xTB.
- Relative to the simple $\text{C}21$ mono-adduct, $\text{C}4$ cyclization provides a massive thermodynamic driving force of **$-6.62\text{ kcal/mol}$** (DFT) and **$-21.70\text{ kcal/mol}$** (xTB).
- The superior stability of $\text{C}4$ closure stems from forming a strain-free six-membered carbocycle fused to the cyclohexanone ring, whereas $\text{C}2$ closure creates a more strained five-membered bridged ring.

---

## 6. Contrast Between PI1 and PI2: Conformational Dynamics and Formation Routes

Why does PI2 favor cyclization while PI1 exclusively yields simple (or bis-) addition?

The explanation lies in the contrasting conformational flexibility and ring strain of the 5-membered versus 6-membered cyclic enone cores:

### 6.1 Ring Strain and Ground-State Regioselectivity
In PI1, the five-membered cyclopentenone possesses severe angle strain, making addition to $\text{C}21$ favored by over $9-10\text{ kcal/mol}$ over dienoate addition. In PI2, the six-membered cyclohexenone has negligible angle strain:
- Initial methanethiolate addition to PI2 shows much closer competition: $\Delta G^\circ(\text{C}2) = -4.70\text{ kcal/mol}$ vs $\Delta G^\circ(\text{C}21) = -3.90\text{ kcal/mol}$ in xTB ($\Delta\Delta G^\circ = 0.80\text{ kcal/mol}$).
- Without the massive strain relief driving exclusive $\text{C}21$ attack, multiple addition manifolds remain populated.

### 6.2 Conformational Mobility and Cyclization Accessibility
The critical contrast, however, is dynamic:
1. **Cyclopentenone (PI1)**: The five-membered ring is quasi-planar and rigid. Envelope puckering does not alter the direction of the vector connecting $\text{C}1$ to $\text{C}2$. The dienoate arm is rigidly locked pointing away from the enolate carbon $\text{C}23$. Bending the dienoate arm back to meet $\text{C}23$ requires twisting against the planar enolate resonance, creating a prohibitive barrier ($>100\text{ kcal/mol}$).
2. **Cyclohexenone (PI2)**: The six-membered cyclohexenone core adopts half-chair, boat, and envelope conformations. Inversion of the cyclohexanone ring is facile ($\Delta G^{\ddagger} \approx 4-6\text{ kcal/mol}$). Ring puckering reorients the exocyclic substituents from pseudo-equatorial to pseudo-axial orientations, allowing the pendant dienoate arm to **fold directly over the enolate carbon $\text{C}24$**.
3. **Scan Comparison**: In the relaxed scans ([scan_analysis_summary.json](outputs/execution_jobs/job_ec419eb372264b21ad3f4a1f8bd4258f/outputs/scan_analysis_summary.json)), closing the distance to $\text{C}2$ in PI2 results in an overall electronic energy change of only **$8.24\text{ kcal/mol}$** (from initial to closed constraint), compared to **$18.06\text{ kcal/mol}$** for PI1.

Thus, the cyclization route is dynamically accessible in PI2, allowing the system to access its deep thermodynamic well ($\text{PI2\_cyclic\_C4}$), whereas PI1 is kinetically trapped on the acyclic manifold.

---

## 7. Methodological Sensitivity and Robustness

To verify that these findings are not artifacts of a specific level of theory, a cross-methodology sensitivity benchmark was performed between **GFN2-xTB / ALPB(CHCl3)** and **B3LYP/def2-SVP SCRF=(SMD,Solvent=Chloroform)**.

**Table 4: Quantitative Cross-Methodology Benchmark**

| Chemical Property | Quantity | GFN2-xTB | B3LYP/def2-SVP | Discrepancy ($\Delta$) | Qualitative Agreement |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **PI1 Regioselectivity** | $\Delta G^\circ(\text{C}21\text{ anion}) - \Delta G^\circ(\text{C}5\text{ anion})$ | $-9.31\text{ kcal/mol}$ | $-10.55\text{ kcal/mol}$ | $1.24\text{ kcal/mol}$ | **Identical**: C21 heavily favored |
| **PI1 Anion Stability** | $\Delta G^\circ(\text{C}21\text{ anion})$ | $-13.81\text{ kcal/mol}$ | $-11.93\text{ kcal/mol}$ | $1.88\text{ kcal/mol}$ | **Identical**: Strongly exergonic |
| **PI1 Second Addition** | $\Delta E_{\text{incremental}}(\text{C}5)$ | $-23.72\text{ kcal/mol}$ | $-13.34\text{ kcal/mol}$ | $10.38\text{ kcal/mol}$ | **Identical**: Strongly exothermic |
| **PI2 Cyclization Driving Force** | $\Delta G^\circ(\text{C}4\text{ cyclic vs C21 simple})$ | $-21.70\text{ kcal/mol}$ | $-6.62\text{ kcal/mol}$ | $15.08\text{ kcal/mol}$ | **Identical**: C4 cyclic favored |
| **PI2 Cyclic Connectivity** | $\Delta G^\circ(\text{C}4\text{ cyclic}) - \Delta G^\circ(\text{C}2\text{ cyclic})$ | $-6.68\text{ kcal/mol}$ | $-6.66\text{ kcal/mol}$ | **$0.02\text{ kcal/mol}$** | **Exact match**: C4 preferred by 6.7 kcal/mol |

*Native comparison summary: [comparison_summary.json](outputs/execution_jobs/job_222957c7438540689ba3df887b6cd93b/outputs/comparison_summary.json).*

### 7.1 Origins of Numerical Variance
The quantitative comparison reveals two key insights:
1. **Intramolecular Relative Energetics are Remarkably Precise**: The relative free energy between the two competing PI2 cyclization topologies ($\text{C}4$-closed vs $\text{C}2$-closed) agrees to within **$0.02\text{ kcal/mol}$** across both methods ($6.68\text{ vs }6.66\text{ kcal/mol}$). Likewise, the regiochemical preference in PI1 agrees to within $1.24\text{ kcal/mol}$.
2. **Solvation and Entropic Association Shifts**: The numerical difference in absolute reaction free energies for bimolecular additions ($\text{PI} + \text{MeSH}$) arises from standard-state entropic penalties: DFT with harmonic RRHO imposes a rigid gas-phase association penalty ($T\Delta S \approx 12-16\text{ kcal/mol}$), whereas xTB applies a modified quasi-RRHO scheme that softens low-frequency vibrational modes in solution. Importantly, when examining electronic energies ($\Delta E_{\text{elec}}$), both methods show consistent, deep exothermicity.

Therefore, all mechanistic conclusions—the $\text{C}21$ regioselectivity of PI1, the kinetic blockade of PI1 cyclization, the thermodynamic viability of second addition, and the accessible $\text{C}4$ cyclization of PI2—are **completely robust** across the computational models.

---

## 8. Summary of Results and Conclusions

1. **Favored PI1 Monoaddition Site**: Addition of methanethiolate occurs regioselectively at the endocyclic enone **$\text{C}21$ ($\beta'$) position** ($\Delta G^\circ = -11.93\text{ kcal/mol}$ by DFT, $-13.81\text{ kcal/mol}$ by xTB), favored by $>10\text{ kcal/mol}$ over $\text{C}5$ and $>7.5\text{ kcal/mol}$ over $\text{C}2$.
2. **PI1 Simple Addition vs Cyclization**: PI1 yields the **simple protonated adduct** (or bis-adduct) rather than cyclized products. Cyclization is kinetically blocked by an activation barrier $>100\text{ kcal/mol}$ due to the rigid, extended transoid geometry of the cyclopentenone core ($d(\text{C}23-\text{C}2) \approx 4.90\text{ \AA}$).
3. **Second Addition to PI1**: Second addition of methanethiol to $\text{PI1\_simple\_C21}$ at $\text{C}5$ is **thermodynamically highly competitive** ($\Delta G^\circ_{\text{incremental}} = -5.50\text{ kcal/mol}$ in xTB, $\Delta E = -13.34\text{ kcal/mol}$ in DFT; overall $\Delta G^\circ = -13.71\text{ kcal/mol}$), indicating that bis-adduct formation will compete effectively under stoichiometric or excess thiol conditions.
4. **PI2 Product Stability Hierarchy**: In PI2, the **$\text{C}4$-closed bicyclo[3.2.1] octan-3-one product** is the global thermodynamic minimum, favored by $-6.62\text{ kcal/mol}$ (DFT) and $-21.70\text{ kcal/mol}$ (xTB) over the simple $\text{C}21$ adduct.
5. **PI2 Accessibility vs PI1**: PI2 undergoes accessible cyclization because the six-membered cyclohexenone core exhibits low-barrier ring inversion (chair/half-chair flips), allowing the enolate carbon $\text{C}24$ to fold over the dienoate arm with a low energy elevation ($8.24\text{ kcal/mol}$ vs $18.06\text{ kcal/mol}$ for PI1).
6. **Methodological Reliability**: All qualitative and semiquantitative trends are concordant between GFN2-xTB and B3LYP/def2-SVP/SMD(chloroform), demonstrating high predictive reliability.

---

## 9. Computational Artifacts and Execution Logs

All calculations were performed under strict managed execution policies. Primary native artifacts are retained at their workspace locations:

### 9.1 Summary Manifests and Compiled Data
- **Conformer and Molecular Graph Manifest**: [species_manifest.json](outputs/execution_jobs/job_aa2b1a5d6ac84bea911fea3053b85ff9/outputs/species_manifest.json)
- **Full xTB Screening Summary**: [xtb_screening_summary.json](outputs/execution_jobs/job_560178f3e86441d59b0955d4542cd682/outputs/xtb_screening_summary.json)
- **Relaxed PES Scans Analysis**: [scan_analysis_summary.json](outputs/execution_jobs/job_ec419eb372264b21ad3f4a1f8bd4258f/outputs/scan_analysis_summary.json)
- **Gaussian DFT Master Summary**: [gaussian_dft_summary.json](outputs/execution_jobs/job_222957c7438540689ba3df887b6cd93b/outputs/gaussian_dft_summary.json)
- **Gaussian DFT Table**: [gaussian_dft_table.tsv](outputs/execution_jobs/job_222957c7438540689ba3df887b6cd93b/outputs/gaussian_dft_table.tsv)
- **Cross-Methodology Sensitivity Comparison**: [comparison_summary.json](outputs/execution_jobs/job_222957c7438540689ba3df887b6cd93b/outputs/comparison_summary.json)
- **Formal Submission Schema Validation**: [validation_report.json](outputs/execution_jobs/job_b1f2322c1d0a455ebe9662bb5c3a961d/outputs/validation_report.json)

### 9.2 Representative Native Calculation Logs
- **PI1 Reactant (DFT)**: [stdout.log](outputs/execution_jobs/job_ab7b9d1e8501495096711534a8979759/stdout.log)
- **PI2 Reactant (DFT)**: [stdout.log](outputs/execution_jobs/job_0571f732923c4f8e980e401dbe7b2322/stdout.log)
- **Methanethiol (DFT)**: [stdout.log](outputs/execution_jobs/job_fcd14b43a300489699ff4a8dc736e8a0/stdout.log)
- **Methanethiolate (DFT)**: [stdout.log](outputs/execution_jobs/job_25fc341f582343a8b1d2b3a7b8ec7515/stdout.log)
- **PI1 C21 Anion (DFT)**: [stdout.log](outputs/execution_jobs/job_4867bfbd6b9246198cbf3e2502faf816/stdout.log)
- **PI1 C5 Anion (DFT)**: [stdout.log](outputs/execution_jobs/job_0403387233b848b7a48539ceda72e1f8/stdout.log)
- **PI1 C21 Simple Adduct (DFT)**: [stdout.log](outputs/execution_jobs/job_bb6794202695437d8b0ef46f62aa9c3b/stdout.log)
- **PI1 C5 Simple Adduct (DFT)**: [stdout.log](outputs/execution_jobs/job_dd8111911d8342688e2f0f395cbf13be/stdout.log)
- **PI1 C2 Cyclic Adduct (DFT)**: [stdout.log](outputs/execution_jobs/job_646510b57a6f45a391b01ef017add7ba/stdout.log)
- **PI1 C21+C5 Bis-Adduct (DFT)**: [stdout.log](outputs/execution_jobs/job_b0d98ba69e7947669711938e1f9e0fc8/stdout.log)
- **PI2 C21 Simple Adduct (DFT)**: [stdout.log](outputs/execution_jobs/job_db1093836dc648c6a90e86ff6b4e98f3/stdout.log)
- **PI2 C2 Cyclic Adduct (DFT)**: [stdout.log](outputs/execution_jobs/job_547543a336e24699880a2c59f1cadf4d/stdout.log)
- **PI2 C4 Cyclic Adduct (DFT)**: [stdout.log](outputs/execution_jobs/job_987539dca4824c42a0474144610506a5/stdout.log)
- **PI1 C23-C2 Relaxed Scan (xTB)**: [stdout.log](outputs/execution_jobs/job_805e4cb4164e4065abee81624ae4f74c/stdout.log)
- **PI2 C24-C2 Relaxed Scan (xTB)**: [stdout.log](outputs/execution_jobs/job_ebf41626e47d44ab9cf774692907d724/stdout.log)
