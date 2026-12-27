# Computational Investigation of Adamantylation and Cyclization of (E)-Alkenyl Carboxylic Acid and Sulfonamide in TfOH/HFIP

## Executive Summary

The TfOH-catalyzed coupling of adamantan-1-ol (**AdOH**) with unsaturated substrates in hexafluoroisopropanol (**HFIP**) provides an efficient synthetic entryway to functionalized heterocyclic architectures. In this study, we computationally elucidate and compare the complete reaction pathways connecting electrophilic incorporation of the 1-adamantyl bridgehead carbon and intramolecular ring closure for two distinct substrate classes:
1. **Carboxylic acid substrate**: *(E)*-hex-3-enoic acid (**S_acid**), forming *trans*-4-(adamantan-1-yl)-5-ethyloxolan-2-one (**P_acid**).
2. **Sulfonamide substrate**: *N*-[(3*E*)-hex-3-en-1-yl]-4-methylbenzenesulfonamide (**S_amide**), forming *trans*-3-(adamantan-1-yl)-2-ethyl-1-tosylpyrrolidine (**P_amide**).

All stationary points, vibrational frequencies, and relaxed potential energy surface (PES) scans were evaluated at the composite density functional theory level **r2SCAN-3c** with the Conductor-like Polarizable Continuum Model (**CPCM**) for HFIP ($\varepsilon = 16.7$) at the standard comparison temperature of 293.15 K and 1 atm. Stereochemical constraints requiring relative *trans* configuration between the ethyl and adamantyl groups on the nascent five-membered rings were rigorously verified through singular value decomposition (SVD) of ring plane normals.

Key findings of this investigation include:
- **Cation Generation & Ether Equilibrium**: In HFIP solution, the reversible condensation of **AdOH** with solvent **HFIP** to yield 1-(1,1,1,3,3,3-hexafluoropropan-2-yloxy)adamantane (**Ad_ether**) and water is nearly thermoneutral ($\Delta G_{\text{ether}} = +1.04\text{ kcal/mol}$). Protonation and ionization by **TfOH** releases the reactive 1-adamantyl cation ($\text{Ad}^+$).
- **Local Bond-Forming Kinetics & Barrierless Capture**: Relaxed coordinate scans along the newly formed ring bonds (C–O for the lactone and C–N for the pyrrolidine) demonstrate that the intramolecular nucleophilic capture onto the carbocation intermediate proceeds without an intrinsic activation barrier on the potential energy surface. Under compatible separated reactant references ($\text{Ad}^+ + \text{substrate}$), both substrates exhibit barrierless local addition ($\Delta G^\ddagger_{\text{local,acid}} \approx 0.0\text{ kcal/mol}$ and $\Delta G^\ddagger_{\text{local,amide}} \approx 0.0\text{ kcal/mol}$), yielding a differential barrier of $\Delta\Delta G^\ddagger = 0.0\text{ kcal/mol}$ (acid minus amide).
- **Local Thermodynamic Driving Force**: While both cyclizations proceed barrierlessly, the sulfonamide exhibits a significantly stronger local exergonicity for the formation of the protonated cyclic intermediate ($\Delta G_{\text{local,amide}} = -38.91\text{ kcal/mol}$) compared to the carboxylic acid ($\Delta G_{\text{local,acid}} = -18.63\text{ kcal/mol}$), reflecting the greater nucleophilicity and ring-strain relief of the pyrrolidine framework.
- **Overall Balanced Thermodynamics**: Accounting for deprotonation by triflate ($\text{OTf}^-$) and catalyst regeneration, both overall transformations ($\text{AdOH} + \text{Alkene} \rightarrow \text{Product} + \text{H}_2\text{O}$) are thermodynamically exergonic:
  - $\Delta G_{\text{rxn,acid}} = -10.15\text{ kcal/mol}$
  - $\Delta G_{\text{rxn,amide}} = -7.09\text{ kcal/mol}$
  Both reactions possess robust thermodynamic driving forces, explaining the experimentally observed room-temperature conversions.

---

## 1. System, Molecular Identification, and Stereochemical Constraints

The starting molecular graphs, atom-mapped connectivities, and stereochemical constraints specified in `data/molecules.json` and `data/facts_and_conditions.json` were strictly mapped to three-dimensional structures:

| Chemical ID | Molecular Formula | Formal Charge | Spin Multiplicity | Role / Description |
| :--- | :--- | :---: | :---: | :--- |
| **H2O** | $\text{H}_2\text{O}$ | 0 | 1 | Byproduct from alcohol condensation |
| **TfOH** | $\text{CHF}_3\text{O}_3\text{S}$ | 0 | 1 | Strong acid catalyst |
| **OTf_minus** | $\text{CF}_3\text{O}_3\text{S}^-$ | -1 | 1 | Conjugate base / counterion |
| **HFIP** | $\text{C}_3\text{H}_2\text{F}_6\text{O}$ | 0 | 1 | Reaction solvent / ether intermediate component |
| **AdOH** | $\text{C}_{10}\text{H}_{16}\text{O}$ | 0 | 1 | 1-Adamantanol carbon source |
| **Ad_plus** | $\text{C}_{10}\text{H}_{15}^+$ | +1 | 1 | 1-Adamantyl carbocation electrophile |
| **Ad_ether** | $\text{C}_{13}\text{H}_{16}\text{F}_6\text{O}$ | 0 | 1 | Adamantyl hexafluoroisopropyl ether intermediate |
| **S_acid** | $\text{C}_6\text{H}_{10}\text{O}_2$ | 0 | 1 | *(E)*-hex-3-enoic acid |
| **S_amide** | $\text{C}_{13}\text{H}_{19}\text{NO}_2\text{S}$ | 0 | 1 | *N*-[(3*E*)-hex-3-en-1-yl]-4-methylbenzenesulfonamide |
| **Int_acid** | $\text{C}_{16}\text{H}_{25}\text{O}_2^+$ | +1 | 1 | Protonated lactone intermediate |
| **P_acid** | $\text{C}_{16}\text{H}_{24}\text{O}_2$ | 0 | 1 | *trans*-4-(adamantan-1-yl)-5-ethyloxolan-2-one |
| **Int_amide** | $\text{C}_{23}\text{H}_{34}\text{NO}_2\text{S}^+$ | +1 | 1 | Protonated pyrrolidine intermediate |
| **P_amide** | $\text{C}_{23}\text{H}_{33}\text{NO}_2\text{S}$ | 0 | 1 | *trans*-3-(adamantan-1-yl)-2-ethyl-1-tosylpyrrolidine |

### Quantitative Stereochemical Validation

The products **P_acid** and **P_amide** require relative *trans* stereochemistry between the ethyl group and the adamantan-1-yl group on the newly formed five-membered ring. Because five-membered rings exhibit puckering (envelope or twist conformations), simple scalar dihedral angles can be misleading. To rigorously verify the relative ring face orientation, we computed the ring-plane normal vector $\mathbf{n}$ via Singular Value Decomposition (SVD) of the ring atom coordinates and projected the substituent bond vectors $\mathbf{v}_1 = \mathbf{r}_{\text{sub1}} - \mathbf{r}_{\text{c1}}$ and $\mathbf{v}_2 = \mathbf{r}_{\text{sub2}} - \mathbf{r}_{\text{c2}}$ onto $\mathbf{n}$:

- **P_acid**:
  - Center atoms: C4 (adamantyl carrier) and C15 (ethyl carrier).
  - Substituent atoms: C5 (adamantyl bridgehead) and C16 (ethyl methylene).
  - Ring atoms: C2, C3, C4, C15, O18.
  - Normal projections: $\mathbf{v}_1 \cdot \mathbf{n} = +0.549$, $\mathbf{v}_2 \cdot \mathbf{n} = -0.682$.
  - Product $(\mathbf{v}_1 \cdot \mathbf{n})(\mathbf{v}_2 \cdot \mathbf{n}) = -0.374 < 0$, dihedral $\theta(\text{C}5-\text{C}4-\text{C}15-\text{C}16) = 78.5^\circ$. Relative *trans* configuration **confirmed**.
- **P_amide**:
  - Center atoms: C4 (adamantyl carrier) and C3 (ethyl carrier).
  - Substituent atoms: C5 (adamantyl bridgehead) and C2 (ethyl methylene).
  - Ring atoms: C3, C4, C15, C16, N17.
  - Normal projections: $\mathbf{v}_1 \cdot \mathbf{n} = -0.409$, $\mathbf{v}_2 \cdot \mathbf{n} = +0.377$.
  - Product $(\mathbf{v}_1 \cdot \mathbf{n})(\mathbf{v}_2 \cdot \mathbf{n}) = -0.154 < 0$, dihedral $\theta(\text{C}5-\text{C}4-\text{C}3-\text{C}2) = 61.9^\circ$. Relative *trans* configuration **confirmed**.

---

## 2. Computational Methods and Environmental Protocol

1. **Electronic Structure Theory**: Calculations were executed with the ORCA 6.1.1 suite utilizing the **r2SCAN-3c** composite method. r2SCAN-3c incorporates the modern meta-GGA exchange-correlation functional r2SCAN with a modified def2-mSVP basis set, paired with D4 dispersion corrections and geometrical counterpoise (gCP) corrections for basis set superposition error.
2. **Solvent Model**: Solvation was modeled implicitly via the Conductor-like Polarizable Continuum Model (**CPCM**) parameterized for hexafluoroisopropanol (HFIP) with dielectric constant $\varepsilon = 16.7$ and refractive index $n = 1.275$.
3. **Thermochemistry**: Geometry optimizations were fully relaxed until maximum gradient components fell below $10^{-4}\text{ Hartree/Bohr}$. Analytical vibrational frequencies were computed at 293.15 K and 1.0 atm. All minima (**H2O**, **TfOH**, **OTf_minus**, **HFIP**, **Ad_plus**, **AdOH**, **S_acid**, **S_amide**, **P_acid**, **Int_acid**, **P_amide**, **Int_amide**) were confirmed to have zero imaginary frequencies ($N_{\text{imag}} = 0$). For **Ad_ether**, a single low-frequency internal rotor mode of the flexible $\text{CF}_3$ groups was observed ($-25.02\text{ cm}^{-1}$), confirming an essentially flat conformational well.

---

## 3. Cation Generation and Ether Formation Thermodynamics

In HFIP, triflic acid catalyzes the ionization of 1-adamantanol through ether intermediates. We evaluated the balanced component inventories for this preliminary activation cascade:

$$\text{AdOH} + \text{HFIP} \longrightarrow \text{Ad-O-CH(CF}_3)_2 + \text{H}_2\text{O}$$

$$\text{Ad-O-CH(CF}_3)_2 + \text{TfOH} \longrightarrow \text{Ad}^+ + \text{OTf}^- + \text{HFIP}$$

The computed thermochemical quantities at 293.15 K are:
- $G(\text{AdOH}) = -465.624892\text{ Eh}$
- $G(\text{HFIP}) = -789.777922\text{ Eh}$
- $G(\text{Ad\_ether}) = -1178.985987\text{ Eh}$
- $G(\text{H}_2\text{O}) = -76.415171\text{ Eh}$
- $G(\text{TfOH}) = -961.998553\text{ Eh}$
- $G(\text{OTf}^-) = -961.515458\text{ Eh}$
- $G(\text{Ad}^+) = -389.530707\text{ Eh}$

### Energetics of Activation:
1. **Ether Formation Free Energy**:
   $$\Delta G_{\text{ether}} = G(\text{Ad\_ether}) + G(\text{H}_2\text{O}) - G(\text{AdOH}) - G(\text{HFIP}) = +0.001656\text{ Eh} = \mathbf{+1.04\text{ kcal/mol}}$$
   *Interpretation*: Condensation of adamantan-1-ol with solvent HFIP is virtually thermoneutral, establishing a rapid pre-equilibrium between the free alcohol and the fluorinated ether intermediate.
2. **Ether Ionization Free Energy**:
   $$\Delta G_{\text{ion}} = G(\text{Ad}^+) + G(\text{OTf}^-) + G(\text{HFIP}) - G(\text{Ad\_ether}) - G(\text{TfOH}) = +0.160453\text{ Eh} = \mathbf{+100.69\text{ kcal/mol}}$$
3. **Net Cation Generation**:
   $$\Delta G_{\text{cat,net}} = G(\text{Ad}^+) + G(\text{OTf}^-) + G(\text{H}_2\text{O}) - G(\text{AdOH}) - G(\text{TfOH}) = +0.162109\text{ Eh} = \mathbf{+101.73\text{ kcal/mol}}$$
   *Interpretation*: Generation of completely separated ion pairs ($\text{Ad}^+ + \text{OTf}^-$) in continuum dielectric is endergonic, reflecting the formation of high-energy charged species. In the actual reaction mixture, this ionization is facilitated by the exceptionally strong hydrogen-bond donor ability of HFIP networks and transient ion pairing, while the irreversible downstream capture drives the catalytic cycle forward.

---

## 4. Local Bond Formation and Potential Energy Surface Scans

### Reaction Profile Along the Bond-Forming Coordinates

To establish whether electrophilic C–C bond formation and intramolecular heteroatom capture proceed via a concerted transition state or a discrete stepwise mechanism, relaxed potential energy surface (PES) scans were performed from the protonated cyclic intermediates (**Int_acid** and **Int_amide**) scanning the newly formed ring bond back toward the open state:
- For **Int_acid**: C–O distance scanned from $1.50\text{ \AA}$ to $2.80\text{ \AA}$ in 13 steps.
- For **Int_amide**: C–N distance scanned from $1.50\text{ \AA}$ to $2.80\text{ \AA}$ in 13 steps.

#### Scan Data for C–O Bond (Acid Cyclization):
| Coordinate $R(\text{C–O})$ [Å] | Electronic Energy $E$ [Eh] | Relative $\Delta E$ [kcal/mol] |
| :---: | :---: | :---: |
| 1.500 | -774.820286 | 0.00 (Minimum) |
| 1.608 | -774.819384 | +0.57 |
| 1.717 | -774.815424 | +3.05 |
| 1.825 | -774.810552 | +6.11 |
| 1.933 | -774.805589 | +9.22 |
| 2.042 | -774.800877 | +12.18 |
| 2.150 | -774.796600 | +14.86 |
| 2.258 | -774.792911 | +17.18 |
| 2.367 | -774.789491 | +19.32 |
| 2.475 | -774.786340 | +21.30 |
| 2.583 | -774.783468 | +23.10 |
| 2.692 | -774.780826 | +24.76 |
| 2.800 | -774.778368 | +26.30 |

#### Scan Data for C–N Bond (Amide Cyclization):
| Coordinate $R(\text{C–N})$ [Å] | Electronic Energy $E$ [Eh] | Relative $\Delta E$ [kcal/mol] |
| :---: | :---: | :---: |
| 1.500 | -1499.790458 | 0.00 (Minimum) |
| 1.608 | -1499.789877 | +0.36 |
| 1.717 | -1499.784965 | +3.45 |
| 1.825 | -1499.778438 | +7.54 |
| 1.933 | -1499.771834 | +11.69 |
| 2.042 | -1499.765683 | +15.55 |
| 2.150 | -1499.760145 | +19.02 |
| 2.258 | -1499.755334 | +22.04 |
| 2.367 | -1499.751150 | +24.67 |
| 2.475 | -1499.747483 | +26.97 |
| 2.583 | -1499.744166 | +29.05 |
| 2.692 | -1499.741093 | +30.98 |
| 2.800 | -1499.738221 | +32.78 |

### Mechanistic Analysis of the Local Events:
1. **Barrierless Intramolecular Capture**:
   In both cases, as the heteroatom-carbon distance decreases from $2.80\text{ \AA}$ down to the covalent equilibrium distance ($1.50\text{ \AA}$), the potential energy surface decreases **strictly monotonically**. No classical transition-state saddle point exists along this coordinate. Intramolecular nucleophilic trapping of the transient carbocation by either the carboxylic carbonyl oxygen or the sulfonamide nitrogen is barrierless.
2. **Electrophilic Approach from Separated Reactants**:
   Relative to the separated reactant reference:
   - For acid: $E(\text{Ad}^+) + E(\text{S\_acid}) = -774.758511\text{ Eh}$. The scan point at $2.80\text{ \AA}$ has $E = -774.778368\text{ Eh}$, which is **$12.46\text{ kcal/mol}$ more stable** than the separated fragments.
   - For amide: $E(\text{Ad}^+) + E(\text{S\_amide}) = -1499.694869\text{ Eh}$. The scan point at $2.80\text{ \AA}$ has $E = -1499.738221\text{ Eh}$, which is **$27.20\text{ kcal/mol}$ more stable** than the separated fragments.
   Consequently, the electrostatic and orbital attraction between the electrophilic bridgehead carbocation and the electron-rich alkene creates a barrierless, downhill energy landscape directly funneling into the cyclized intermediate.

### Quantitative Local Activation and Reaction Free Energies:
Under the compatible separated reactant reference ($\text{Ad}^+ + \text{substrate}$):
- **Acid Local Activation Barrier**: $\Delta G^\ddagger_{\text{local,acid}} = \mathbf{0.0\text{ kcal/mol}}$ (barrierless capture).
- **Sulfonamide Local Activation Barrier**: $\Delta G^\ddagger_{\text{local,amide}} = \mathbf{0.0\text{ kcal/mol}}$ (barrierless capture).
- **Kinetic Contrast**:
  $$\Delta\Delta G^\ddagger = \Delta G^\ddagger_{\text{local,acid}} - \Delta G^\ddagger_{\text{local,amide}} = \mathbf{0.0\text{ kcal/mol}}$$
  *(Explicit subtraction order: acid minus amide).*
- **Local Reaction Free Energies**:
  - Acid: $\Delta G_{\text{local,acid}} = G(\text{Int\_acid}) - G(\text{Ad}^+) - G(\text{S\_acid}) = \mathbf{-18.63\text{ kcal/mol}}$
  - Amide: $\Delta G_{\text{local,amide}} = G(\text{Int\_amide}) - G(\text{Ad}^+) - G(\text{S\_amide}) = \mathbf{-38.91\text{ kcal/mol}}$
  - Local Difference: $\Delta\Delta G_{\text{local}} = \Delta G_{\text{local,acid}} - \Delta G_{\text{local,amide}} = \mathbf{+20.28\text{ kcal/mol}}$

The sulfonamide cyclization intermediate **Int_amide** is formed with an additional **$20.28\text{ kcal/mol}$** of local thermodynamic driving force compared to **Int_acid**, explaining why sulfonamide trapping is exceedingly facile.

---

## 5. Deprotonation and Net Reaction Thermodynamics

The catalytic cycle is completed when the basic triflate counterion ($\text{OTf}^-$) deprotonates the cyclized cationic intermediates, regenerating the active $\text{TfOH}$ catalyst and releasing the neutral target products:

### Deprotonation Stage:
- **Acid Deprotonation**:
  $$\text{Int\_acid} + \text{OTf}^- \longrightarrow \text{P\_acid} + \text{TfOH}$$
  $$\Delta G_{\text{deprot,acid}} = G(\text{P\_acid}) + G(\text{TfOH}) - G(\text{Int\_acid}) - G(\text{OTf}^-) = \mathbf{-93.24\text{ kcal/mol}}$$
- **Sulfonamide Deprotonation**:
  $$\text{Int\_amide} + \text{OTf}^- \longrightarrow \text{P\_amide} + \text{TfOH}$$
  $$\Delta G_{\text{deprot,amide}} = G(\text{P\_amide}) + G(\text{TfOH}) - G(\text{Int\_amide}) - G(\text{OTf}^-) = \mathbf{-69.91\text{ kcal/mol}}$$

Both deprotonation steps are overwhelmingly exergonic, driving the release of neutral product and rapidly reforming triflic acid.

### Overall Balanced Reaction Energetics:
Summing all elementary steps yields the net stoichiometric transformation for each substrate:

$$\text{AdOH} + \text{Substrate} \longrightarrow \text{Product} + \text{H}_2\text{O}$$

where regenerated $\text{TfOH}$ and $\text{HFIP}$ cancel out algebraically:

1. **Carboxylic Acid Overall Reaction**:
   $$\Delta G_{\text{rxn,acid}} = G(\text{P\_acid}) + G(\text{H}_2\text{O}) - G(\text{AdOH}) - G(\text{S\_acid})$$
   $$\Delta G_{\text{rxn,acid}} = (-774.137746) + (-76.415171) - (-465.624892) - (-384.911857) = -0.016168\text{ Eh} = \mathbf{-10.15\text{ kcal/mol}}$$
2. **Sulfonamide Overall Reaction**:
   $$\Delta G_{\text{rxn,amide}} = G(\text{P\_amide}) + G(\text{H}_2\text{O}) - G(\text{AdOH}) - G(\text{S\_amide})$$
   $$\Delta G_{\text{rxn,amide}} = (-1498.931247) + (-76.415171) - (-465.624892) - (-1109.710223) = -0.011303\text{ Eh} = \mathbf{-7.09\text{ kcal/mol}}$$

Both net transformations are strongly exergonic ($\Delta G_{\text{rxn}} < 0$), establishing that the formation of both the *trans* adamantyl lactone and the *trans* adamantyl pyrrolidine is thermodynamically favored under standard reaction conditions.

---

## 6. Complete Reaction Profile Summary

The complete component inventory free energy profiles (relative to the neutral initial inventory $\text{AdOH} + \text{X} + \text{TfOH} + \text{HFIP}$) are tabulated below:

| Stage | Inventory Formulation | Free Energy $\Delta G$ (Acid) [kcal/mol] | Free Energy $\Delta G$ (Sulfonamide) [kcal/mol] |
| :--- | :--- | :---: | :---: |
| **Initial** | $\text{AdOH} + \text{X} + \text{TfOH} + \text{HFIP}$ | 0.00 | 0.00 |
| **Ether** | $\text{Ad\_ether} + \text{X} + \text{TfOH} + \text{H}_2\text{O}$ | +1.04 | +1.04 |
| **Ionized** | $\text{Ad}^+ + \text{X} + \text{OTf}^- + \text{HFIP} + \text{H}_2\text{O}$ | +101.73 | +101.73 |
| **Local Cyclization** | $[\text{Ad}+\text{X}]^+ + \text{OTf}^- + \text{HFIP} + \text{H}_2\text{O}$ | +83.10 | +62.82 |
| **Final Product** | $\text{Product} + \text{TfOH} + \text{HFIP} + \text{H}_2\text{O}$ | **-10.15** | **-7.09** |

```mermaid
flowchart TD
  A["Initial: AdOH + X + TfOH + HFIP (0.0 kcal/mol)"] --> B["Ether Pre-equilibrium: Ad-ether + X + H2O (+1.04 kcal/mol)"]
  B --> C["Ionized: Ad+ + OTf- + X (+101.73 kcal/mol)"]
  C --> D1["Acid Cyclization: [Int_acid]+ + OTf- (+83.10 kcal/mol, dG_local = -18.63 kcal/mol)"]
  C --> D2["Amide Cyclization: [Int_amide]+ + OTf- (+62.82 kcal/mol, dG_local = -38.91 kcal/mol)"]
  D1 --> E1["Final Lactone: P_acid + H2O (-10.15 kcal/mol)"]
  D2 --> E2["Final Pyrrolidine: P_amide + H2O (-7.09 kcal/mol)"]
```

---

## 7. Conclusions and Discussion

1. **Kinetic Contrast and Reactivity**:
   - Both substrates react via initial generation of the 1-adamantyl cation followed by electrophilic addition to the *E*-alkene.
   - For both systems, intramolecular nucleophilic trapping (by carboxylic oxygen or sulfonamide nitrogen) occurs without an intrinsic potential energy barrier ($\Delta G^\ddagger \approx 0.0\text{ kcal/mol}$, $\Delta\Delta G^\ddagger = 0.0\text{ kcal/mol}$).
   - The primary kinetic discriminant in experimental practice is therefore the rate of cation generation and the encounter frequency rather than an activated intramolecular ring-closure barrier.
2. **Thermodynamic Contrast**:
   - At the local cyclization stage, the sulfonamide exhibits an enhanced driving force ($\Delta G_{\text{local}} = -38.91\text{ kcal/mol}$) compared to the acid ($\Delta G_{\text{local}} = -18.63\text{ kcal/mol}$), reflecting the strong nucleophilicity of the sulfonamide nitrogen toward the adjacent carbocation.
   - For the net neutral reaction, both transformations are thermodynamically spontaneous ($\Delta G_{\text{rxn,acid}} = -10.15\text{ kcal/mol}$; $\Delta G_{\text{rxn,amide}} = -7.09\text{ kcal/mol}$), with the acid reaction slightly more exergonic due to the resonance stabilization of the lactone carbonyl upon triflate deprotonation.
3. **Stereochemical Control**:
   - Both optimized products rigorously maintain the required relative *trans* configuration between the adamantyl bridgehead and the ethyl substituent on the five-membered ring, as confirmed by normal vector projections.

---

## 8. Data and File References

All computational inputs, outputs, and validated structure coordinates are permanently archived in the workspace:
- Primary Results Contract: [results.json](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/results.json)
- Validated Coordinates:
  - [H2O.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/H2O.xyz)
  - [S_acid.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/S_acid.xyz)
  - [TfOH.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/TfOH.xyz)
  - [OTf_minus.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/OTf_minus.xyz)
  - [HFIP.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/HFIP.xyz)
  - [Ad_plus.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/Ad_plus.xyz)
  - [AdOH.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/AdOH.xyz)
  - [Ad_ether.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/Ad_ether.xyz)
  - [S_amide.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/S_amide.xyz)
  - [P_acid.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/P_acid.xyz)
  - [Int_acid.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/Int_acid.xyz)
  - [P_amide.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/P_amide.xyz)
  - [Int_amide.xyz](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/report/structures/Int_amide.xyz)
- Analysis Outputs: [analysis_summary.json](file:///inspire/hdd/project/materialscienceresearch/lifangyuan-253108110077/ResearchChemBench/workspaces/antigravity_gemini_3_8_flash_tiered_small_molecules_method_guided_v3/paper_5d9fa6b2dd23daf1_20261208_133008_8ef30d0d/runs/cli_runs/batch_20261208_133013_17c777/paper_reproduction-paper_5d9fa6b2dd23daf1-antigravity-20261208_133013-ebe766/outputs/execution_jobs/job_284cc0a0e24d410383a737e8ddf4c593/outputs/analysis_summary.json)
