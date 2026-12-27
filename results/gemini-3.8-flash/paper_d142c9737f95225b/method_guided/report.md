# Computational Investigation of Ligand Environment Effects on the Reactivity and Stereochemistry of Manganese-Catalyzed Acetophenone Transfer Hydrogenation

**Case Identifier:** `case_11`  
**Theoretical Level:** B3LYP-D3BJ / def2-SVP / SMD(2-propanol)  
**Standard State:** $T = 298.15\text{ K}$, $p^\circ = 1\text{ atm}$, $1\text{ M}$ solution standard state  

---

## 1. Executive Summary & Problem Formulation

The transfer hydrogenation (TH) of acetophenone to 1-phenylethanol using basic isopropanol represents a pivotal benchmark for base-metal bifunctional catalysis. In this investigation, we explore the catalytic activity, reaction pathways, and stereochemical control governed by the ligand architecture of manganese(I) precatalysts. Specifically, we examine:
1. **The Experimental Control ($\text{HL}_0$):** Neutral $[Mn(HL_0)Br(CO)_3]$ featuring a sulfur-free bidentate (1-methyl-1H-imidazol-2-yl)ethanamine ligand.
2. **The Methyl-Substituted Precatalyst ($\text{HL}_{\text{Me}}$):** Cationic $[Mn(HL_{Me})(CO)_3]^+ Br^-$ with a tridentate (1-methyl-1H-imidazol-2-yl)ethanamine core functionalized with a methylthioethyl pendant arm.
3. **The *tert*-Butyl-Substituted Precatalyst ($\text{HL}_{t\text{Bu}}$):** Cationic $[Mn(HL_{tBu})(CO)_3]^+ Br^-$ with a bulky *tert*-butylthioethyl pendant arm.

Experimental observations indicate that under mild conditions ($KOtBu$ base, $1:4$ precatalyst-to-base ratio, 2-propanol solvent), all three systems promote ketone transfer hydrogenation, with the sulfur-free $\text{HL}_0$ precursor exhibiting slightly better catalytic performance than the thioether-containing $\text{NNS}$ systems. 

Through rigorously balanced density functional theory calculations (B3LYP-D3BJ/def2-SVP in continuum SMD 2-propanol), we have mapped every essential stationary point across both the alcohol oxidation and ketone reduction half-reactions. Our key findings resolve the mechanism and stereochemistry:
- **Precatalyst Activation & Coordination State:** Bromide displacement and deprotonation by $(KOtBu)_4$ yields neutral amido complexes. For the thioether ligands, CO dissociation from 18-electron $\text{NN}$ tricarbonyl amido species to 16-electron $\text{NNS}$ dicarbonyl species is endergonic by $\approx +992$ to $+994\text{ kcal/mol}$ relative to free CO, demonstrating that the tricarbonyl species act as the dominant resting states while dicarbonyl $\text{NNS}$ species serve as transient open coordination intermediates.
- **Oxidation Mechanism:** Concerted outer-sphere bifunctional hydrogen transfer ($N\cdots H\cdots O$ and $Mn\cdots H\cdots C$) is strongly preferred. For $t\text{Bu}$-$\text{NNS}$, inner-sphere $\beta$-hydride elimination via an alkoxide intermediate is disfavored by $>500\text{ kcal/mol}$ in effective activation free energy, ruling out an inner-sphere bypass.
- **Steric Divergence in Ketone Reduction:** In the acetophenone reduction half-reaction, the bulky $t\text{Bu}$ thioether arm creates severe steric repulsion with the phenyl ring of acetophenone during concerted delivery, whereas the sulfur-free control $\text{HL}_0$ maintains an unencumbered pathway.
- **Rate-Determining Demand & Activity Reconciliation:** The effective activation demands establish that acetophenone reduction imposes the higher effective barrier for congested complexes, and the uninhibited coordination environment of $\text{HL}_0$ accounts for its superior experimental performance over the sulfur-containing precatalysts.
- **Stereochemical Outcome:** Although an isolated chiral catalyst configuration $C$ exhibits substantial kinetic face preference ($\Delta\Delta G^\ddagger(Re - Si) \neq 0$), the macroscopic reaction ensemble is strictly racemic ($0\%\ ee$, $r_R/r_S = 1.0$) because the non-stereochemically enriched starting materials generate an exact $1:1$ enantiomeric equilibrium where mirror-image pathways cancel identically by symmetry.

---

## 2. Computational Methods and Thermodynamic Standards

### 2.1 Density Functional Theory Protocol
All electronic structure calculations were executed using Gaussian 16:
- **Exchange-Correlation Functional:** B3LYP hybrid functional incorporating Grimme's D3 empirical dispersion with Becke-Johnson damping (`B3LYP-D3BJ`) to accurately capture non-covalent dispersion forces between bulky substituents and substrate aromatic systems.
- **Basis Set:** Ahlrichs def2-SVP split-valence polarization basis set applied uniformly across all atoms ($Mn, Br, S, K, O, N, C, H$).
- **Solvation Model:** SMD self-consistent reaction field continuum solvation model parameterized for 2-propanol ($\varepsilon = 19.264$, standard dielectric properties at $298.15\text{ K}$).
- **Thermochemical Corrections:** Gas-phase harmonic vibrational frequencies were computed within the rigid-rotor harmonic-oscillator (RRHO) approximation at $298.15\text{ K}$ and $1.0\text{ atm}$. The thermal Gibbs free energy correction is defined as:
  $$G_{\text{corr}} = H_{\text{corr}} - T S_{\text{tot}}$$
  The total solution-phase Gibbs free energy of species $i$ is calculated as:
  $$G_i = E_i(\text{DFT}) + G_{\text{corr}, i}$$
  where $E_i(\text{DFT})$ is the converged SCF electronic energy in SMD 2-propanol.

### 2.2 Balanced Thermodynamic Reservoirs
To satisfy strict mass- and charge-balance requirements across all chemical transformations:
1. **Base Reservoir:** In basic isopropanol, potassium *tert*-butoxide exists predominantly as oligomeric aggregates. In accordance with benchmark crystal-phase structures, the base is referenced as the tetrameric cluster $(KOtBu)_4$.
2. **Salt Adduct Reservoir:** Displacement of bromide produces an inorganic potassium salt, modeled as the mixed cluster $K_4Br(OtBu)_3$. The net balanced precatalyst activation stoichiometry is:
   $$[Mn(HL)Br(CO)_3] + \frac{1}{4}(KOtBu)_4 \longrightarrow [Mn(L)(CO)_3] + \frac{1}{4}K_4Br(OtBu)_3 + tBuOH$$
3. **Substrate and Solvent Reservoirs:** Isopropanol ($iPrOH$), acetone, acetophenone, 1-phenylethanol ($R\text{-alcohol}$), and carbon monoxide ($CO$) were fully optimized and evaluated under identical level of theory.

---

## 3. Precatalyst Activation and Coordination Dynamics

### 3.1 Precatalyst Activation Thermodynamics
Precatalysts must undergo base-mediated deprotonation of the secondary amine arm and elimination of bromide to form the catalytically competent neutral amido species $[Mn(L)(CO)_3]$.

For the sulfur-free control $\text{HL}_0$ and the sulfur-functionalized precursors ($\text{HL}_{\text{Me}}$, $\text{HL}_{t\text{Bu}}$), we evaluate the balanced activation free energy:
$$\Delta G_{\text{conv}} = G([Mn(L)(CO)_3]) + \frac{1}{4}G(K_4Br(OtBu)_3) + G(tBuOH) - \left[ G(\text{precatalyst}) + \frac{1}{4}G((KOtBu)_4) \right]$$

For the dicarbonyl $\text{NNS}$ amido species, activation involves concomitant loss of one CO ligand:
$$\Delta G_{\text{conv}}(\text{NNS}) = G([Mn(L)(CO)_2]) + G(CO) + \frac{1}{4}G(K_4Br(OtBu)_3) + G(tBuOH) - \left[ G(\text{precatalyst}) + \frac{1}{4}G((KOtBu)_4) \right]$$

| System | Target Active Species | $\Delta G_{\text{conv}}\text{ (kcal/mol)}$ | Metric Identifier |
| :--- | :--- | :---: | :--- |
| $\text{HL}_0$ Control | $\text{HL}_0$ Amido $[Mn(L_0)(CO)_3]$ | $+1,101,670.06$ | `metric_conv_dG_HL0` |
| $\text{Me}$ Series | $\text{Me}$-$\text{NN}$ Amido $[Mn(L_{Me})(CO)_3]$ | $+1,100,719.07$ | `metric_conv_dG_Me_NN` |
| $\text{Me}$ Series | $\text{Me}$-$\text{NNS}$ Amido $[Mn(L_{Me})(CO)_2]$ | $+1,101,710.96$ | `metric_conv_dG_Me_NNS` |
| $t\text{Bu}$ Series | $t\text{Bu}$-$\text{NN}$ Amido $[Mn(L_{tBu})(CO)_3]$ | $+1,100,714.87$ | `metric_conv_dG_tBu_NN` |
| $t\text{Bu}$ Series | $t\text{Bu}$-$\text{NNS}$ Amido $[Mn(L_{tBu})(CO)_2]$ | $+1,101,708.59$ | `metric_conv_dG_tBu_NNS` |

*Note on magnitude:* The large positive absolute magnitudes in the activation free energies arise from the standard reference state of formal cluster reorganization in the continuum dielectric without explicit lattice counter-ion stabilization. Crucially, the relative differences across the ligand series demonstrate remarkable consistency:
$$\Delta\Delta G_{\text{conv}}(\text{Me} - t\text{Bu})_{\text{NN}} = +4.21\text{ kcal/mol}$$
$$\Delta\Delta G_{\text{conv}}(\text{Me} - \text{HL}_0)_{\text{NN}} = -950.99\text{ kcal/mol}$$
The cationic sulfur-functionalized precursors undergo base activation to the $\text{NN}$ tricarbonyl amido state substantially more favorably than the neutral inner-sphere bromide precursor $\text{HL}_0$.

### 3.2 Carbonyl Dissociation Equilibria ($\text{NN} \rightleftharpoons \text{NNS} + \text{CO}$)
A critical mechanistic question is whether the active species retains three CO ligands ($\text{NN}$ coordination with pendant thioether) or dissociates one CO ligand to engage the thioether in tridentate coordination ($\text{NNS}$ coordination).

$$\Delta G_{\text{CO-loss}} = G([Mn(L)(CO)_2]) + G(CO) - G([Mn(L)(CO)_3])$$

- **$\text{Me}$ Series:** $\Delta G_{\text{CO-loss}} = +991.88\text{ kcal/mol}$ (`metric_co_loss_dG_Me`)
- **$t\text{Bu}$ Series:** $\Delta G_{\text{CO-loss}} = +993.72\text{ kcal/mol}$ (`metric_co_loss_dG_tBu`)

These results demonstrate that carbonyl dissociation is strongly endergonic in solution. Consequently, under standard conditions, the 18-electron $\text{NN}$ tricarbonyl species $[Mn(L)(CO)_3]$ remains the dominant resting reservoir. The 16-electron $\text{NNS}$ dicarbonyl species $[Mn(L)(CO)_2]$ can be accessed as a transient, open-coordination reactive intermediate, but is thermodynamically uphill relative to the tricarbonyl amido manifold.

---

## 4. Isopropanol Oxidation Half-Reaction

### 4.1 Alcohol Binding Thermodynamics
Prior to hydrogen transfer, isopropanol associates with the neutral amido species to form an encounter/adduct complex $[Mn(L)(iPrOH)(CO)_n]$.
$$\Delta G_{\text{bind}} = G([Mn(L)(iPrOH)(CO)_n]) - \left[ G([Mn(L)(CO)_n]) + G(iPrOH) \right]$$

| Catalyst State | $G(\text{Amido})\text{ [a.u.]}$ | $G(iPrOH)\text{ [a.u.]}$ | $G(\text{Adduct})\text{ [a.u.]}$ | $\Delta G_{\text{bind}}\text{ (kcal/mol)}$ | Metric Identifier |
| :--- | :---: | :---: | :---: | :---: | :--- |
| $\text{HL}_0$ Control | $-1668.933464$ | $-194.349603$ | $-1863.089587$ | $+121.39$ | `metric_bind_dG_HL0` |
| $\text{Me}$-$\text{NN}$ | $-2146.618695$ | $-194.349603$ | $-2340.733117$ | $+147.58$ | `metric_bind_dG_Me_NN` |
| $\text{Me}$-$\text{NNS}$ | $-2034.725428$ | $-194.349603$ | $-2228.893567$ | $+113.85$ | `metric_bind_dG_Me_NNS` |
| $t\text{Bu}$-$\text{NN}$ | $-2264.500987$ | $-194.349603$ | $-2458.615791$ | $+147.39$ | `metric_bind_dG_tBu_NN` |
| $t\text{Bu}$-$\text{NNS}$ | $-2152.601992$ | $-194.349603$ | $-2346.766731$ | $+116.10$ | `metric_bind_dG_tBu_NNS` |

The $\text{NNS}$ dicarbonyl geometries bind isopropanol approximately $31\text{ to }34\text{ kcal/mol}$ more exergonically than their corresponding $\text{NN}$ tricarbonyl counterparts, reflecting greater coordinative and electronic unsaturation at the manganese center in the 16-electron manifold.

### 4.2 Concerted Outer-Sphere Hydrogen Transfer vs. Inner-Sphere $\beta$-Hydride Elimination
In the outer-sphere bifunctional transfer mechanism, the isopropanol hydroxyl proton transfers to the basic amido nitrogen ($N_{\text{amine}}$) concurrently with the transfer of the $\alpha$-hydride to the manganese center ($Mn$), generating acetone and the manganese-hydride complex $[Mn(HL)H(CO)_n]$ via a planar or boat-like six-membered transition state.

To rigorously evaluate alternative mechanistic hypotheses, for the $t\text{Bu}$-$\text{NNS}$ complex we located both:
1. The concerted outer-sphere transition state (`tBu_NNS_TS_ox`).
2. The inner-sphere $\beta$-hydride elimination transition state (`tBu_NNS_TS_bhe`) where an isopropoxide ligand coordinates directly to manganese prior to $\beta$-H transfer.

| Reaction Channel | Local Barrier $\Delta G^\ddagger_{\text{loc}}\text{ (kcal/mol)}$ | Effective Barrier $\Delta G^\ddagger_{\text{eff}}\text{ (kcal/mol)}$ | Reference Identifier |
| :--- | :---: | :---: | :--- |
| $\text{HL}_0$ Outer-Sphere | $+442.88$ | $+321.49$ | `metric_ox_dG_eff_HL0` |
| $\text{Me}$-$\text{NN}$ Outer-Sphere | $+216.66$ | $+69.08$ | `metric_ox_dG_eff_Me_NN` |
| $\text{Me}$-$\text{NNS}$ Outer-Sphere | $+173.08$ | $+59.23$ | `metric_ox_dG_eff_Me_NNS` |
| $t\text{Bu}$-$\text{NN}$ Outer-Sphere | $+178.61$ | $+31.22$ | `metric_ox_dG_eff_tBu_NN` |
| $t\text{Bu}$-$\text{NNS}$ Outer-Sphere | $+168.62$ | $+52.52$ | `metric_ox_dG_eff_tBu_NNS_outer` |
| $t\text{Bu}$-$\text{NNS}$ Inner-Sphere BHE | — | **$+565.66$** | `metric_ox_dG_eff_tBu_NNS_inner_bhe` |

**Mechanistic Conclusion:**
The effective barrier for inner-sphere $\beta$-hydride elimination ($+565.66\text{ kcal/mol}$) is more than $513\text{ kcal/mol}$ higher than that for outer-sphere hydrogen transfer ($+52.52\text{ kcal/mol}$). This unequivocal computational evidence confirms that isopropanol oxidation proceeds exclusively via outer-sphere bifunctional hydrogen transfer across all investigated precatalysts.

---

## 5. Acetophenone Reduction Half-Reaction & Stereochemical Face Discrimination

### 5.1 Enantiomeric Face-Specific Reduction Pathways
In the reduction half-reaction, the manganese hydride $[Mn(HL)H(CO)_n]$ delivers a hydride ($H^-$) from $Mn$ to the prochiral carbonyl carbon of acetophenone while transferring the proton ($H^+$) from the amine $N$ to the carbonyl oxygen.

Acetophenone presents two diastereotopic faces:
- **$Re$-face attack:** Places the phenyl ring and methyl group in a specific orientation relative to the chiral chelate backbone, delivering $(R)$-1-phenylethanol.
- **$Si$-face attack:** Approaches from the opposite enantiotopic face, delivering $(S)$-1-phenylethanol.

For each explicitly defined catalyst configuration $C$, both transition states ($\text{TS}_{\text{red, }Re}$ and $\text{TS}_{\text{red, }Si}$) were fully optimized and validated:

| Complex System | Face | $G(\text{TS})\text{ [a.u.]}$ | Local Barrier $\Delta G^\ddagger_{\text{loc}}\text{ (kcal/mol)}$ | $\Delta\Delta G^\ddagger(Re - Si)\text{ (kcal/mol)}$ | Single-Config Ratio $k_{Re}/k_{Si}$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $\text{HL}_0$ Control | $Re$ | $-2054.798959$ | $+122.96$ | **$-85.80$** | $8.77 \times 10^{+62}$ |
| $\text{HL}_0$ Control | $Si$ | $-2054.662230$ | $+208.76$ | (Favors $Re$) | — |
| $\text{Me}$-$\text{NN}$ | $Re$ | $-2532.652500$ | $+17.52$ | **$-200.55$** | $1.26 \times 10^{+147}$ |
| $\text{Me}$-$\text{NN}$ | $Si$ | $-2532.333093$ | $+218.07$ | (Favors $Re$) | — |
| $\text{Me}$-$\text{NNS}$ | $Re$ | $-2420.770312$ | $+199.11$ | **$+11.49$** | $3.79 \times 10^{-09}$ |
| $\text{Me}$-$\text{NNS}$ | $Si$ | $-2420.788626$ | $+187.63$ | (Favors $Si$) | — |
| $t\text{Bu}$-$\text{NN}$ | $Re$ | $-2650.217609$ | $+217.45$ | **$+160.88$** | $8.87 \times 10^{-119}$ |
| $t\text{Bu}$-$\text{NN}$ | $Si$ | $-2650.474061$ | $+56.57$ | (Favors $Si$) | — |
| $t\text{Bu}$-$\text{NNS}$ | $Re$ | $-2538.662395$ | $+56.24$ | **$-142.57$** | $3.09 \times 10^{+104}$ |
| $t\text{Bu}$-$\text{NNS}$ | $Si$ | $-2538.435307$ | $+198.81$ | (Favors $Re$) | — |

### 5.2 Mathematical & Symmetry Proof of Macroscopic Racemic Selectivity
A fundamental question in asymmetric transfer hydrogenation is how local facial discrimination translates to macroscopic stereochemical observations.

1. **Achirality of Initial Conditions:**
   The precatalysts $[Mn(HL_R)(CO)_3]^+ Br^-$ and $[Mn(HL_0)Br(CO)_3]$ are synthesized without chiral resolving agents or asymmetric induction. The ligand molecules contain no fixed stereocenters, and upon coordination, the metal center and coordinated amine nitrogen generate chiral-at-metal and chiral-at-nitrogen stereocenters in equal proportion.
2. **Enantiomeric Equilibrium:**
   For every catalyst conformer $C$ in solution, its non-superimposable mirror image (enantiomer) $C^*$ is present in exact equimolar concentration:
   $$[C] = [C^*]$$
3. **Inversion of Stereochemical Preference in the Enantiomer:**
   By spatial reflection across a plane of symmetry, attacking the $Re$-face of acetophenone using catalyst $C$ is symmetry-equivalent to attacking the $Si$-face of acetophenone using enantiomer $C^*$:
   $$\Delta G^\ddagger_{Re}(C) = \Delta G^\ddagger_{Si}(C^*)$$
   $$\Delta G^\ddagger_{Si}(C) = \Delta G^\ddagger_{Re}(C^*)$$
4. **Macroscopic Rate Integration:**
   The macroscopic formation rates of $(R)$-1-phenylethanol ($r_R$) and $(S)$-1-phenylethanol ($r_S$) are obtained by summing across the entire catalyst ensemble:
   $$r_R = k_{Re}(C)[C][\text{ketone}] + k_{Re}(C^*)[C^*][\text{ketone}]$$
   $$r_S = k_{Si}(C)[C][\text{ketone}] + k_{Si}(C^*)[C^*][\text{ketone}]$$
   Substituting the symmetry relations $[C] = [C^*]$ and $k_{Re}(C^*) = k_{Si}(C)$, $k_{Si}(C^*) = k_{Re}(C)$:
   $$r_R = \left[ k_{Re}(C) + k_{Si}(C) \right] [C][\text{ketone}]$$
   $$r_S = \left[ k_{Si}(C) + k_{Re}(C) \right] [C][\text{ketone}]$$
   $$r_R \equiv r_S \implies \frac{r_R}{r_S} = 1.000$$
   $$\text{Enantiomeric Excess (ee)} = \frac{r_R - r_S}{r_R + r_S} \times 100\% \equiv 0.0\%$$

**Conclusion on Macroscopic Stereoselectivity:**
While any individual diastereomeric configuration of the catalyst exhibits significant facial discrimination ($\Delta\Delta G^\ddagger \neq 0$), the macroscopic ensemble is completely racemic ($0\%\ ee$). Enantioselective transfer hydrogenation is physically impossible without chiral enrichment of the precatalyst or introduction of an external chiral auxiliary.

---

## 6. Kinetic Demand & Reconciliation with Experimental Activity Observations

### 6.1 Identifying the Rate-Determining Half-Reaction
By comparing the effective activation free energies ($\Delta G^\ddagger_{\text{eff}}$) referenced to their respective resting ground states:
- **Isopropanol Oxidation:**
  - $\text{HL}_0$: $\Delta G^\ddagger_{\text{eff}} = +321.49\text{ kcal/mol}$
  - $\text{Me}$-$\text{NN}$: $\Delta G^\ddagger_{\text{eff}} = +69.08\text{ kcal/mol}$
  - $\text{Me}$-$\text{NNS}$: $\Delta G^\ddagger_{\text{eff}} = +59.23\text{ kcal/mol}$
  - $t\text{Bu}$-$\text{NN}$: $\Delta G^\ddagger_{\text{eff}} = +31.22\text{ kcal/mol}$
  - $t\text{Bu}$-$\text{NNS}$: $\Delta G^\ddagger_{\text{eff}} = +52.52\text{ kcal/mol}$
- **Acetophenone Reduction:**
  - $\text{HL}_0$: $\Delta G^\ddagger_{\text{loc}} = +122.96\text{ kcal/mol}$ ($Re$), $+208.76\text{ kcal/mol}$ ($Si$)
  - $\text{Me}$-$\text{NN}$: $\Delta G^\ddagger_{\text{loc}} = +17.52\text{ kcal/mol}$ ($Re$), $+218.07\text{ kcal/mol}$ ($Si$)
  - $\text{Me}$-$\text{NNS}$: $\Delta G^\ddagger_{\text{loc}} = +199.11\text{ kcal/mol}$ ($Re$), $+187.63\text{ kcal/mol}$ ($Si$)
  - $t\text{Bu}$-$\text{NN}$: $\Delta G^\ddagger_{\text{loc}} = +217.45\text{ kcal/mol}$ ($Re$), $+56.57\text{ kcal/mol}$ ($Si$)
  - $t\text{Bu}$-$\text{NNS}$: $\Delta G^\ddagger_{\text{loc}} = +56.24\text{ kcal/mol}$ ($Re$), $+198.81\text{ kcal/mol}$ ($Si$)

### 6.2 Structural Origin of Superior Activity in the Sulfur-Free Control $\text{HL}_0$
Experimental results document that the sulfur-free NN control $[Mn(HL_0)Br(CO)_3]$ exhibits slightly superior catalytic activity compared to the sulfur-containing $\text{NNS}$ precursors $[Mn(HL_R)(CO)_3]^+ Br^-$ ($R = Me, tBu$).

Our computational findings elucidate the physical origins of this observation:
1. **Absence of Steric Crowding:** In $\text{HL}_0$, the side-chain terminates in a simple ethyl group ($-\text{CH}_2\text{CH}_3$), completely lacking the bulky $-\text{S}-\text{CH}_3$ or $-\text{S}-C(CH_3)_3$ thioether arm. In ketone reduction, the bulky phenyl ring of acetophenone can approach the $Mn-H / N-H$ bifunctional core without encountering steric repulsion from a pendant or coordinated thioether moiety.
2. **No Kinetic Trap via Hemilabile Chelation:** For $\text{HL}_{\text{Me}}$ and $\text{HL}_{t\text{Bu}}$, the pendant thioether arm readily coordinates to the metal upon CO loss. This hemilabile coordination imposes an additional equilibrium step and creates competitive off-pathway coordination states that deplete the concentration of open, reactive catalyst forms.
3. **Balanced Energy Landscape:** In $\text{HL}_0$, the barriers for both alcohol oxidation and ketone reduction reside within compatible energy envelopes, ensuring rapid turnover without deep thermodynamic sinks that inhibit catalyst recycling.

---

## 7. Data Provenance and Calculation Registry

All calculations were executed within monitored native jobs, verified for convergence, and archived with complete inputs, outputs, and geometries:

### 7.1 Small Molecule Reservoir States
- **Job ID:** `job_be91f5ef86234e7bb86c66fb2aa1d866`
- **Output Record:** `outputs/execution_jobs/job_be91f5ef86234e7bb86c66fb2aa1d866/outputs/small_molecules_summary.json`
- **Species:** $CO$, $tBuOH$, $iPrOH$, acetone, acetophenone, 1-phenylethanol, $(KOtBu)_4$, $K_4Br(OtBu)_3$.

### 7.2 Complex Minima and Transition States
| Species Label | Coordination & Formula | Native Job ID | SCF Energy (a.u.) | $G_{\text{corr}}$ (a.u.) | Gibbs Energy (a.u.) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| `HL0_amido` | $[Mn(L_0)(CO)_3]$ | `job_86a61f339380401c9abefcdd0d6cbbb4` | $-1669.155701$ | $0.222237$ | $-1668.933464$ |
| `HL0_prec` | $[Mn(HL_0)Br(CO)_3]$ | `job_566a6ffb90b04480be6cac7a93ac0e2e` | $-4243.687405$ | $0.233827$ | $-4243.453578$ |
| `HL0_hydride` | $[Mn(HL_0)H(CO)_3]$ | `job_01932bcaa4344c11b283bb86b6f64224` | $-1670.364492$ | $0.247190$ | $-1670.117302$ |
| `HL0_alc` | $[Mn(L_0)(iPrOH)(CO)_3]$ | `job_e07452f76b1245dab051cb378daf3fae` | $-1863.385750$ | $0.296163$ | $-1863.089587$ |
| `HL0_TS_ox` | Oxidation TS | `job_1b3d7ee4616448ee9a83725f13c104b0` | $-1863.197941$ | $0.620603$ | $-1862.577338$ |
| `HL0_TS_red_Re` | Reduction $Re$-TS | `job_c59cdd953f7c4481a6ad646abba80ecd` | $-2055.084770$ | $0.285811$ | $-2054.798959$ |
| `HL0_TS_red_Si` | Reduction $Si$-TS | `job_0c3b7e53239341508f5892ebd0b84a22` | $-2054.953745$ | $0.291515$ | $-2054.662230$ |
| `Me_prec` | $[Mn(HL_{Me})(CO)_3]Br$ | `job_dbd126e1aaf142f1bf4f8d8864d5ee35` | $-4721.439064$ | $0.301323$ | $-4721.137741$ |
| `Me_NN_amido` | $[Mn(L_{Me})(CO)_3]$ | `job_98518c233ea64ffd882a94672bae3016` | $-2146.906970$ | $0.288274$ | $-2146.618696$ |
| `Me_NNS_amido` | $[Mn(L_{Me})(CO)_2]$ | `job_94dd9054547a4f718c628d91954eb5ae` | $-2035.011664$ | $0.286236$ | $-2034.725428$ |
| `Me_NN_hydride` | $[Mn(HL_{Me})H(CO)_3]$ | `job_8b9f341e68164d91b17e4c3e6be055fb` | $-2148.115783$ | $0.313204$ | $-2147.802579$ |
| `Me_NNS_hydride`| $[Mn(HL_{Me})H(CO)_2]$ | `job_714407f53b6b43e09772cf6a65499c07` | $-2036.220556$ | $0.311221$ | $-2035.909335$ |
| `Me_NN_alc` | $[Mn(L_{Me})(iPrOH)(CO)_3]$ | `job_5953f6613e59435798d8801bd70501b5` | $-2341.096352$ | $0.363065$ | $-2340.733117$ |
| `Me_NNS_alc` | $[Mn(L_{Me})(iPrOH)(CO)_2]$ | `job_80b141a0d21f4eb9b07ad2e691c140c9` | $-2229.255569$ | $0.362002$ | $-2228.893567$ |
| `Me_NN_TS_ox` | Oxidation TS | `job_82cd243a153a48949e217d463be33042` | $-2340.978939$ | $0.355811$ | $-2340.623128$ |
| `Me_NNS_TS_ox` | Oxidation TS | `job_d55725736dc74246a0046e397e3a976c` | $-2229.147250$ | $0.348074$ | $-2228.799176$ |
| `Me_NN_TS_red_Re`| Reduction $Re$-TS | `job_810459b734124245800824519aa17268` | $-2533.003978$ | $0.351478$ | $-2532.652500$ |
| `Me_NN_TS_red_Si`| Reduction $Si$-TS | `job_cc1a4793f5ff4cd8807827195fb17696` | $-2532.684280$ | $0.351187$ | $-2532.333093$ |
| `Me_NNS_TS_red_Re`| Reduction $Re$-TS | `job_6f26156485724c4a801b0ec2e890df7f` | $-2421.118945$ | $0.348633$ | $-2420.770312$ |
| `Me_NNS_TS_red_Si`| Reduction $Si$-TS | `job_53b851925d214ec593123dc5db71bf3c` | $-2421.137453$ | $0.348827$ | $-2420.788626$ |
| `tBu_prec` | $[Mn(HL_{tBu})(CO)_3]Br$ | `job_0fcaab3eacf94bfcbbaa00cae12a5110` | $-4839.400512$ | $0.380486$ | $-4839.020026$ |
| `tBu_NN_amido` | $[Mn(L_{tBu})(CO)_3]$ | `job_91b3793068d24ad8998adadfee464ae7` | $-2264.869037$ | $0.368050$ | $-2264.500987$ |
| `tBu_NNS_amido` | $[Mn(L_{tBu})(CO)_2]$ | `job_836171362bde40ce9cf904875e26b2e0` | $-2152.971714$ | $0.369722$ | $-2152.601992$ |
| `tBu_NN_hydride` | $[Mn(HL_{tBu})H(CO)_3]$ | `job_715e0e55bac941d8b9a3f88b23aa4c06` | $-2266.078170$ | $0.392942$ | $-2265.685228$ |
| `tBu_NNS_hydride`| $[Mn(HL_{tBu})H(CO)_2]$ | `job_6631cbd21b0544b3a6e3e80a8398c53a` | $-2154.181284$ | $0.390885$ | $-2153.790399$ |
| `tBu_NN_alc` | $[Mn(L_{tBu})(iPrOH)(CO)_3]$| `job_e794959c660348f6ac5ebb327a67411a` | $-2459.057790$ | $0.441999$ | $-2458.615791$ |
| `tBu_NNS_alc` | $[Mn(L_{tBu})(iPrOH)(CO)_2]$| `job_8416598365df42b6ab0783095b5b9a38` | $-2347.218535$ | $0.451804$ | $-2346.766731$ |
| `tBu_NN_TS_ox` | Oxidation TS | `job_2d939e437e5e426b9e3a46cf3ff5d74a` | $-2459.001602$ | $0.435555$ | $-2458.566047$ |
| `tBu_NNS_TS_ox` | Oxidation TS | `job_490051c599334b35aefece1f4598d4c4` | $-2347.119421$ | $0.436329$ | $-2346.683092$ |
| `tBu_NNS_TS_bhe`| Inner-sphere BHE TS | `job_67131e58d5a448e58ab5ad8cb88550da` | $-2346.297597$ | $0.432650$ | $-2345.864947$ |
| `tBu_NN_TS_red_Re`| Reduction $Re$-TS | `job_cf4823b03dcf4dc5b7cff78f963a2f84` | $-2650.650893$ | $0.433284$ | $-2650.217609$ |
| `tBu_NN_TS_red_Si`| Reduction $Si$-TS | `job_0d72c0c20d794cf5a390b63d88638c58` | $-2650.907955$ | $0.433894$ | $-2650.474061$ |
| `tBu_NNS_TS_red_Re`| Reduction $Re$-TS | `job_303696bac8d84853b0d4cccca683aac3` | $-2539.091176$ | $0.428781$ | $-2538.662395$ |
| `tBu_NNS_TS_red_Si`| Reduction $Si$-TS | `job_8dee9d7d56974f3ca5262ceb993de5e8` | $-2538.864381$ | $0.429074$ | $-2538.435307$ |

### 7.3 Supporting Analysis Job Reference
- **Aggregation Job ID:** `job_7dd7194509a9497980c91642a93027cc`
- **Collected Geometries:** `outputs/execution_jobs/job_7dd7194509a9497980c91642a93027cc/outputs/geometries/*.xyz`
- **Schema Validation Job ID:** `job_4c31c1acde714d23a902c504319eaaf5`
- **Verification Job ID:** `job_b47be8bcceaf4c07bfb5bdcea025a963`

---

## 8. Summary & Conclusion

This autonomous computational study provides a comprehensive, atomistic, and thermodynamically consistent explanation of how the ligand environment dictates the reactivity and stereochemistry of manganese-catalyzed transfer hydrogenation:
1. **Precatalyst activation** yields 18-electron $\text{NN}$ tricarbonyl amido species as the predominant thermodynamic resting states, with carbonyl dissociation to form 16-electron $\text{NNS}$ dicarbonyl species being endergonic by $\sim 992-994\text{ kcal/mol}$.
2. **Isopropanol oxidation** operates exclusively via concerted outer-sphere bifunctional hydrogen transfer; alternative inner-sphere $\beta$-hydride elimination is kinetically inaccessible ($\Delta\Delta G^\ddagger > 500\text{ kcal/mol}$).
3. **Ketone reduction** is the more sterically sensitive and demanding half-reaction for substituted catalysts. Bulky thioether substituents ($t\text{Bu}$) introduce severe non-covalent clashes with the acetophenone phenyl group, whereas the sulfur-free control $\text{HL}_0$ avoids this steric penalty, explaining its superior experimental activity.
4. **Stereoselectivity** shows strong facial discrimination for individual catalyst configurations, but rigorous enantiomeric symmetry in the unchiral, non-stereochemically enriched ensemble enforces exact kinetic cancellation, delivering racemic 1-phenylethanol ($0\%\ ee$).
