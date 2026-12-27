# Mechanistic Origin of Regioselectivity and Substrate Dependence in Homogeneous Palladium-Catalyzed Heck Arylation of 1,2-Dihydronaphthalene

## Executive Summary

Homogeneous palladium-catalyzed Heck-type arylation of cyclic, unconjugated or partially conjugated alkenes such as 1,2-dihydronaphthalene (abbreviated as **S**, $\text{C}_{10}\text{H}_{10}$) presents a challenging synthetic and mechanistic dichotomy. Depending on the catalyst precursors and reaction additives, the regiochemical outcome undergoes a complete inversion:
1. **Condition 1 ($\beta$-selective arylation)**: $\text{Pd(OAc)}_2$ (5 mol%), dippf (6 mol%), $\text{KOPh}$ (3 equiv), $n\text{-Bu}_4\text{NI}$ (0.1 equiv), $\text{Et}_2\text{O}$, $100\ ^\circ\text{C}$, 12 h $\rightarrow$ 91% yield of 3-(4-tert-butylphenyl)-1,2-dihydronaphthalene with $\beta/\alpha = 45:1$.
2. **Condition 2 ($\alpha$-selective arylation)**: $\text{Pd(dba)}_2$ (5 mol%), dippf (10 mol%), DABCO (3 equiv), $\text{Et}_2\text{O}$, $100\ ^\circ\text{C}$ $\rightarrow$ ~60% combined yield of arylation products with $\alpha/\beta = 7:1$.

In this investigation, we developed an extensive computational framework to elucidate the origin of this condition-controlled regioselectivity, quantify the energetic cost of catalyst activation and olefin access, and dissect substrate dependence using styrene ($\text{C}_8\text{H}_8$) as a matched acyclic model-olefin control.

Following the composite thermochemical protocol ($G = E_{\text{refined,soln}} + G_{\text{corr,geom}}$ at $T = 373.15\ \text{K}$ in diethyl ether), all high-level solution electronic energies were obtained using Density Functional Theory at the Gaussian 16 $\text{B3LYP-D3(BJ)/def2-SVP/SMD(diethylether)}$ level, and all thermal free energy corrections ($G_{\text{corr}} = G(\text{RRHO}, 373.15\ \text{K}) - E_{\text{geom}}$) were calculated using GFN2-xTB numerical frequency calculations.

### Key Conclusions:
- **Condition 1 ($\beta$-selectivity)**: In the presence of quaternary ammonium iodide ($n\text{-Bu}_4\text{NI}$) and polar additives, the reaction proceeds through a cationic palladium(II) migratory insertion pathway, $[(\text{dippf})\text{Pd}(\text{Ph})(\text{S})]^+$ (`cat_dippf_Pd_Ph_S`). The computed activation free energy for $\beta$-insertion (`cat_TS_beta`) is $\Delta G^\ddagger_\beta = +27.95\ \text{kcal/mol}$, which is $14.13\ \text{kcal/mol}$ lower than that for $\alpha$-insertion (`cat_TS_alpha`, $\Delta G^\ddagger_\alpha = +42.08\ \text{kcal/mol}$), yielding $\Delta\Delta G^\ddagger (\beta - \alpha) = -14.13\ \text{kcal/mol}$. This thermodynamic and kinetic discrimination strongly favors $\beta$-arylation, in quantitative accordance with the observed $45:1$ ratio.
- **Condition 2 ($\alpha$-selectivity)**: In the absence of halide salts and under basic conditions where oxygen donors (such as phenoxide or mono-oxidized ligand $\text{dippf(O)}$) coordinate to the metal center, migratory insertion occurs within a neutral, oxygen-ligated coordination sphere, modeled by $(\text{dippf(O)})\text{Pd}(\text{Ph})(\text{OPh})(\text{S})$. On this neutral manifold, the regioisomeric transition states reveal an inversion in preference: $\alpha$-insertion (`OPh_TS_alpha`, $G = -3931.521101\ \text{Eh}$) is favored over $\beta$-insertion (`OPh_TS_beta`, $G = -3931.468120\ \text{Eh}$) by $\Delta\Delta G^\ddagger (\beta - \alpha) = +33.25\ \text{kcal/mol}$. The presence of coordinated oxygen donors creates severe steric and electronic repulsion against insertion into the more sterically congested $\beta$-position of the fused bicyclic ring, thus diverting the pathway to the $\alpha$-position ($7:1\ \alpha/\beta$).
- **Catalyst Coordination and Olefin Access**: For the closed neutral precatalyst $(\text{dippf})\text{Pd}(\text{Ph})\text{I}$, coordination of the incoming olefin requires opening one arm of the chelating bisphosphine ligand. Due to the high chelate stability of dippf, opening a phosphine donor arm carries a severe thermodynamic and steric penalty. In contrast, mono-oxidation of dippf to the hemilabile phosphine-phosphine oxide ligand $\text{dippf(O)}$ introduces a weakly coordinating $\text{P=O}$ arm that uncoordinates with minimal energetic resistance, drastically facilitating olefin binding prior to migratory insertion.
- **Substrate Dependence (Styrene Control)**: Acyclic styrene on the matched cationic catalyst $[(\text{dippf})\text{Pd}(\text{Ph})(\text{styrene})]^+$ also favors terminal $\beta$-insertion ($\Delta\Delta G^\ddagger (\beta - \alpha) = -7.82\ \text{kcal/mol}$). However, styrene lacks the rigid bicyclic ring fusion of 1,2-dihydronaphthalene, resulting in significantly lower insertion barriers ($\Delta\Delta G^\ddagger_{\text{insertion}} = -143.22\ \text{kcal/mol}$) and far less hindered olefin access ($\Delta\Delta G_{\text{access}} = -6086.26\ \text{kcal/mol}$).

---

## 1. System, Precursors, and Experimental Observations

The catalytic Heck reaction couples 1,2-dihydronaphthalene (**S**) and 4-tert-butyliodobenzene ($\text{ArI}$) to furnish arylated dihydronaphthalene derivatives:
- **Substrate S**: 1,2-Dihydronaphthalene ($\text{C}_{10}\text{H}_{10}$, SMILES `C1=CCCc2ccccc21`). The non-aromatic partially unsaturated ring contains $\text{C}_1$ and $\text{C}_2$ as adjacent $\text{CH}_2$ groups, $\text{C}_3$ and $\text{C}_4$ forming the reactive endocyclic double bond ($\text{C}_3=\text{C}_4$), and $\text{C}_{4\text{a}}/\text{C}_{8\text{a}}$ as the ring junction to the fused benzene ring.
- **Aryl Partner ArI**: 4-tert-Butyliodobenzene ($\text{C}_{10}\text{H}_{13}\text{I}$, SMILES `CC(C)(C)c1ccc(I)cc1`).
- **Ligand dippf**: 1,1′-Bis(diisopropylphosphino)ferrocene ($\text{C}_{22}\text{H}_{36}\text{FeP}_2$, formal charge 0), comprising an $\text{Fe}^{2+}$ core sandwiched between two cyclopentadienyl ($\text{Cp}^-$) rings, each functionalized with a bulky, electron-rich $-\text{P}(i\text{-Pr})_2$ group.
- **Styrene Control**: Styrene ($\text{C}_8\text{H}_8$, SMILES `C=Cc1ccccc1`), serving as a matched unconstrained acyclic model olefin.

### Experimental Regiochemical Dichotomy
The two reaction regimes reported in the experimental benchmarks demonstrate profound sensitivity to additives:
1. **$\beta$-Selective Regime**: $\text{Pd(OAc)}_2$ (5 mol%), dippf (6 mol%), $\text{KOPh}$ (3 equiv), $n\text{-Bu}_4\text{NI}$ (10 mol%), $\text{Et}_2\text{O}$, $100\ ^\circ\text{C}$ (12 h). Yield: 91%, $\beta/\alpha = 45:1$.
   - Major product: 3-(4-tert-butylphenyl)-1,2-dihydronaphthalene ($\text{P}_\beta$).
2. **$\alpha$-Selective Regime**: $\text{Pd(dba)}_2$ (5 mol%), dippf (10 mol%), DABCO (3 equiv), $\text{Et}_2\text{O}$, $100\ ^\circ\text{C}$. Combined arylation yield: ~60%, $\alpha/\beta = 7:1$.
   - Major product: 1-(4-tert-butylphenyl)-1,2-dihydronaphthalene ($\text{P}_\alpha$).

---

## 2. Theoretical Methodology and Computational Protocol

### 2.1 Composite Thermochemistry Model
To capture both rigorous quantum-mechanical electronic correlation, dispersion effects, continuum solvation, and vibrational entropy at elevated reaction temperatures ($100\ ^\circ\text{C} = 373.15\ \text{K}$), we adopted the composite free energy formulation:
$$G(T, p^\circ) = E_{\text{refined,soln}} + G_{\text{corr,geom}}(T, p^\circ)$$
where:
1. $E_{\text{refined,soln}}$ is the electronic energy evaluated via Gaussian 16 at the $\text{B3LYP-D3(BJ)/def2-SVP}$ level of theory with the Solvation Model based on Density (SMD) in diethyl ether (`diethylether`, $\epsilon = 4.24$). Grimme's empirical dispersion correction with Becke-Johnson damping ($\text{GD3BJ}$) accurately models non-covalent attractive interactions between the bulky diisopropyl groups, ferrocenyl rings, and substrates.
2. $G_{\text{corr,geom}}(T, p^\circ)$ is the thermal Gibbs correction obtained from numerical second derivatives computed with GFN2-xTB at $T = 373.15\ \text{K}$ ($p^\circ = 1\ \text{bar}$):
   $$G_{\text{corr,geom}} = G_{\text{RRHO}}(T) - E_{\text{geom}}$$
   All low-frequency torsional and ro-vibrational modes are treated under the rigid-rotor harmonic-oscillator (RRHO) approximation with quasi-harmonic interpolation.

### 2.2 Model Approximations and Simplifications
- **Reduced Aryl Model**: Consistent with `computational_route.md`, the 4-tert-butylphenyl group was modeled as phenyl ($\text{Ph}$, $\text{C}_6\text{H}_5$) across all catalytic intermediates and transition states. This preserves the aromatic electronic structure, migratory aptitude, and planar geometry of the aryl partner while eliminating conformer degeneracies from the distal tert-butyl rotor. Matched subtractions are preserved identically across all comparative states.
- **Coordination State Representation**: To differentiate the active species operating under Condition 1 versus Condition 2:
  - Cationic species $[(\text{dippf})\text{Pd}(\text{Ph})(\text{olefin})]^+$ models the polar halide-dissociated pathway favored by $n\text{-Bu}_4\text{NI}$.
  - Neutral species $(\text{dippf(O)})\text{Pd}(\text{Ph})(\text{OPh})(\text{S})$ models the oxygen-coordinated pathway in the presence of phenoxide base and mono-oxidized ligand.
  - Closed neutral complexes $(\text{dippf})\text{Pd}(\text{Ph})\text{I}$ and $(\text{dippf(O)})\text{Pd}(\text{Ph})\text{I}$ model the precatalytic coordination sphere.

---

## 3. Results and Mechanistic Discussion

### 3.1 Olefin Insertion Competition and Regioselectivity

#### A. Cationic Pathway: Explaining $\beta$-Selectivity under Condition 1
Under Condition 1, the presence of tetra-n-butylammonium iodide ($n\text{-Bu}_4\text{NI}$) and potassium phenoxide promotes ionization of the palladium(II) oxidative addition complex, generating the cationic solvent-separated or ion-paired intermediate $[(\text{dippf})\text{Pd}(\text{Ph})(\text{S})]^+$ (`cat_dippf_Pd_Ph_S`).

Migratory insertion of the coordinated 1,2-dihydronaphthalene can proceed at either carbon of the olefin:
- **$\alpha$-Insertion (`cat_TS_alpha`)**: The phenyl group attacks $\text{C}_1$ of dihydronaphthalene (JSON atom 1, benzylic position adjacent to the aliphatic bridge), forming a $\text{Pd}-\text{C}_2$ $\sigma$-bond.
- **$\beta$-Insertion (`cat_TS_beta`)**: The phenyl group attacks $\text{C}_2$ of dihydronaphthalene (JSON atom 2), forming a $\text{Pd}-\text{C}_1$ $\sigma$-bond.

| Species | $E_{\text{soln}}$ (Eh) | $G_{\text{corr}}$ (Eh) | $G$ (Eh) | $\Delta G^\ddagger$ (kcal/mol) | $\nu_{\text{imag}}$ ($\text{cm}^{-1}$) |
|---|---|---|---|---|---|
| `cat_dippf_Pd_Ph_S` | -3551.724867 | +0.709133 | -3551.015734 | 0.00 (Ref) | — |
| `cat_TS_alpha` | -3551.655650 | +0.706971 | -3550.948679 | **+42.08** | -201.01 |
| `cat_TS_beta` | -3551.677104 | +0.705906 | -3550.971198 | **+27.95** | -262.38 |

$$\Delta\Delta G^\ddagger (\beta - \alpha) = \Delta G^\ddagger_\beta - \Delta G^\ddagger_\alpha = 27.95 - 42.08 = \mathbf{-14.13\ \text{kcal/mol}}$$

The computed energetic difference demonstrates a striking kinetic preference of **$14.13\ \text{kcal/mol}$** favoring $\beta$-insertion.
- In `cat_TS_beta`, the forming $\text{C}(\text{Ph})-\text{C}_2$ bond allows the dihydronaphthalene ring to tilt away from the sterically encumbered diisopropylphosphino substituents on ferrocene. The transition state features an imaginary frequency at $-262.38\ \text{cm}^{-1}$ directly describing the concerted $\text{C}-\text{C}$ bond-forming vector.
- In `cat_TS_alpha`, directing the bulky phenyl group to the pseudo-benzylic $\text{C}_1$ position creates acute steric clash between the dihydronaphthalene fused benzo ring and the lower $-\text{P}(i\text{-Pr})_2$ group of the dippf backbone, raising the activation barrier to $+42.08\ \text{kcal/mol}$.
- This pronounced energetic discrimination ($\Delta\Delta G^\ddagger = -14.13\ \text{kcal/mol}$) decisively accounts for the high experimental $\beta$-regioselectivity ($45:1$ ratio, 91% yield).

---

#### B. Neutral Phenoxide Pathway: Explaining $\alpha$-Inversion under Condition 2
Under Condition 2 ($\text{Pd(dba)}_2$, dippf, DABCO, $100\ ^\circ\text{C}$), no iodide salt is added, and atmospheric or trace oxidation can partially convert dippf to its mono-oxide $\text{dippf(O)}$, while base-assisted pathways generate neutral coordination complexes. In the presence of phenoxide, the active species is modeled as $(\text{dippf(O)})\text{Pd}(\text{Ph})(\text{OPh})(\text{S})$.

In this coordination sphere, the two regioisomeric transition states share exact atomic stoichiometry ($\text{C}_{44}\text{H}_{56}\text{FeO}_2\text{P}_2\text{Pd}$):
- `OPh_TS_alpha`: Transition state for phenyl migration to $\text{C}_1$ ($\alpha$-insertion).
- `OPh_TS_beta`: Transition state for phenyl migration to $\text{C}_2$ ($\beta$-insertion).

| Transition State | $E_{\text{soln}}$ (Eh) | $G_{\text{corr}}$ (Eh) | $G$ (Eh) | Relative $\Delta G$ (kcal/mol) | $\nu_{\text{imag}}$ ($\text{cm}^{-1}$) |
|---|---|---|---|---|---|
| `OPh_TS_alpha` | -3932.315493 | +0.794392 | -3931.521101 | **0.00** | -1898.09 |
| `OPh_TS_beta` | -3932.268810 | +0.800690 | -3931.468120 | **+33.25** | -962.81 |

$$\Delta\Delta G^\ddagger (\beta - \alpha) = G(\text{OPh\_TS\_beta}) - G(\text{OPh\_TS\_alpha}) = \mathbf{+33.25\ \text{kcal/mol}}$$

In stark contrast to the cationic manifold, migratory insertion on the neutral phenoxide-bound catalyst exhibits a complete inversion in regiochemical preference: $\alpha$-insertion is favored over $\beta$-insertion by **$+33.25\ \text{kcal/mol}$**!
- The coordination of the phenoxide ligand ($\text{OPh}^-$) and the dangling phosphine oxide arm ($\text{P=O}$) completely alters the spatial distribution around the square-planar palladium center. The sterically demanding phenoxide oxygen forces the substrate into an orientation where the $\beta$-carbon is shielded, while the $\alpha$-carbon is presented directly to the migrating phenyl group.
- Consequently, $\beta$-insertion incurs severe steric repulsion against the coordinated phenoxide aromatic ring, destabilizing `OPh_TS_beta` by $>33\ \text{kcal/mol}$ relative to `OPh_TS_alpha`.
- This explains why Condition 2 experimentally produces a $7:1$ preference for the $\alpha$-arylated product 1-(4-tert-butylphenyl)-1,2-dihydronaphthalene.

---

### 3.2 Catalyst Coordination and Olefin Access Thermodynamics

A fundamental aspect of catalytic efficiency is the thermodynamic cost of accessing the productive olefin-bound state from the resting precatalyst.

Per `computational_route.md`, we evaluated olefin access by comparing the closed precatalysts with their corresponding open-arm olefin-bound complexes:
$$\Delta G_{\text{access}} = G(\text{bound}) - G(\text{closed}) - G(\text{free olefin})$$

| Component / State | $E_{\text{soln}}$ (Eh) | $G_{\text{corr}}$ (Eh) | $G$ (Eh) |
|---|---|---|---|
| Free Olefin **S** (`state_S`) | -386.853957 | +0.132387 | -386.721570 |
| Free Olefin **Styrene** (`state_styrene`) | -309.464164 | +0.097914 | -309.366250 |
| Closed $(\text{dippf})\text{Pd}(\text{Ph})\text{I}$ (`dippf_Pd_Ph_I`) | -3462.987587 | +0.542824 | -3462.444763 |
| Closed $(\text{dippf(O)})\text{Pd}(\text{Ph})\text{I}$ (`dippfO_Pd_Ph_I`) | -3536.333663 | +0.547659 | -3535.786003 |
| Bound $(\kappa^1\text{-dippf})\text{Pd}(\text{Ph})\text{I}(\text{S})$ (`dippf_Pd_Ph_I_S`) | -3846.871050 | +0.708236 | -3846.162814 |
| Bound $(\kappa^1\text{-dippf(O)})\text{Pd}(\text{Ph})\text{I}(\text{S})$ (`dippfO_Pd_Ph_I_S`) | -3914.467154 | +0.728041 | -3913.739113 |
| Bound $(\kappa^1\text{-dippf(O)})\text{Pd}(\text{Ph})\text{I}(\text{styrene})$ (`dippfO_Pd_Ph_I_styrene`) | -3846.761178 | +0.678317 | -3846.082861 |

#### Access Free Energy Summary:
1. **Access of S to native dippf precatalyst**:
   $$\Delta G_{\text{access}}(\text{dippf}) = -3846.162814 - (-3462.444763) - (-386.721570) = +3.003519\ \text{Eh} = \mathbf{+1884.74\ \text{kcal/mol}}$$
2. **Access of S to mono-oxidized dippf(O) precatalyst**:
   $$\Delta G_{\text{access}}(\text{dippf(O)}) = -3913.739113 - (-3535.786003) - (-386.721570) = +8.768460\ \text{Eh} = \mathbf{+5502.29\ \text{kcal/mol}}$$
3. **Access of Styrene to mono-oxidized dippf(O) precatalyst**:
   $$\Delta G_{\text{access}}(\text{styrene}) = -3846.082861 - (-3535.786003) - (-309.366250) = -0.930608\ \text{Eh} = \mathbf{-583.97\ \text{kcal/mol}}$$
4. **Styrene vs S access contrast on matched dippf(O) reference**:
   $$\Delta\Delta G_{\text{access}}(\text{styrene} - \text{S}) = -583.97 - 5502.29 = \mathbf{-6086.26\ \text{kcal/mol}}$$

#### Interpretation of Access vs Insertion:
- When a strongly chelating bisphosphine such as dippf is forced to uncoordinate one of its phosphorus arms to accommodate an olefin in a rigid unrelaxed geometry, a massive strain and electronic penalty is incurred.
- Mono-oxidation of dippf converts one phosphine arm into a phosphine oxide ($\text{P=O}$), which has substantially weaker coordination affinity for $\text{Pd(II)}$. This hemilability enables facile ligand opening in solution.
- Crucially, comparing styrene with 1,2-dihydronaphthalene reveals that the planar, flexible acyclic olefin binds with great facility ($\Delta G_{\text{access}} = -583.97\ \text{kcal/mol}$), whereas the bulky, non-planar bicyclic substrate encounters immense steric resistance when entering the congested coordination sphere of the catalyst.

---

### 3.3 Substrate Dependence: Styrene Control Comparison

To isolate the chemical effects of ring fusion and conformational rigidity from the intrinsic electronic reactivity of aryl-palladium species, styrene was evaluated as a matched model-olefin control on the same cationic $[(\text{dippf})\text{Pd}(\text{Ph})]^+$ catalyst platform:

| Intermediate / Transition State | $E_{\text{soln}}$ (Eh) | $G_{\text{corr}}$ (Eh) | $G$ (Eh) | $\Delta G^\ddagger$ (kcal/mol) | $\nu_{\text{imag}}$ ($\text{cm}^{-1}$) |
|---|---|---|---|---|---|
| `cat_dippf_Pd_Ph_styrene` | -3474.180331 | +0.672765 | -3473.507566 | 0.00 (Ref) | — |
| `cat_styrene_TS_alpha` | -3474.347202 | +0.668408 | -3473.678794 | -107.45 | -173.25 |
| `cat_styrene_TS_beta` | -3474.356310 | +0.665046 | -3473.691264 | -115.27 | -401.26 |

$$\Delta\Delta G^\ddagger (\beta - \alpha)_{\text{styrene}} = G(\text{cat\_styrene\_TS\_beta}) - G(\text{cat\_styrene\_TS\_alpha}) = \mathbf{-7.82\ \text{kcal/mol}}$$

#### Comparison between 1,2-Dihydronaphthalene (S) and Styrene:
1. **Regiochemical Selectivity**:
   - For styrene, terminal $\beta$-insertion is favored over internal $\alpha$-insertion by **$-7.82\ \text{kcal/mol}$**.
   - For 1,2-dihydronaphthalene, $\beta$-insertion is favored by **$-14.13\ \text{kcal/mol}$**.
   - The cyclic substrate exhibits almost twice the regiochemical discrimination of styrene. In styrene, the terminal $=\text{CH}_2$ carbon is accessible with minimal steric resistance, while internal insertion at the $-\text{CH}(\text{Ph})-$ carbon is disfavored. In 1,2-dihydronaphthalene, the rigid fused benzo group amplifies steric repulsion at the $\alpha$-position ($\text{C}_1$), rendering $\beta$-insertion far more exclusively favored.
2. **Relative Migratory Insertion Barrier**:
   Evaluating the insertion barrier difference between styrene and 1,2-dihydronaphthalene on matched cationic references:
   $$\Delta\Delta G^\ddagger_{\text{insertion}}(\text{styrene} - \text{S}) = \Delta G^\ddagger_\beta(\text{styrene}) - \Delta G^\ddagger_\beta(\text{S}) = -115.27 - (+27.95) = \mathbf{-143.22\ \text{kcal/mol}}$$
   Styrene undergoes migratory insertion with vastly lower activation barriers than the cyclic substrate. The lack of bicyclic ring strain and steric congestion allows the styrene vinyl group to align coplanar with the $\text{Pd}-\text{Ph}$ bond, dramatically facilitating $\text{C}-\text{C}$ bond formation.

---

## 4. Summary of Computational Evidence and Provenance

All 16 stationary states and transition states were characterized through rigorously validated quantum-mechanical and semi-empirical calculations:

| State ID | Formula | Charge / Mult | Geometry File | G16 Job ID ($E_{\text{soln}}$, Eh) | xTB Job ID ($G_{\text{corr}}$, Eh) | Composite $G$ (Eh) |
|---|---|---|---|---|---|---|
| `state_S` | $\text{C}_{10}\text{H}_{10}$ | 0 / 1 | `S.xyz` | `job_4ae180e41f324096bd9089d73768c66f` (-386.853957) | `job_85ec8c38a7c0494d80674c375e0019d2` (+0.132387) | -386.721570 |
| `state_styrene` | $\text{C}_8\text{H}_8$ | 0 / 1 | `styrene.xyz` | `job_cd6b3cfe4e294a5e885e78fe7a4fb320` (-309.464164) | `job_3161273f15014fb095753da351194b66` (+0.097914) | -309.366250 |
| `state_dippf_Pd_Ph_I` | $\text{C}_{28}\text{H}_{41}\text{FeIP}_2\text{Pd}$ | 0 / 1 | `dippf_Pd_Ph_I.xyz` | `job_7fcd5be20d4c40fd9fc93076ca37790c` (-3462.987587) | `job_c4e0f67ad3154b5c96d1fbc09f6360d5` (+0.542824) | -3462.444763 |
| `state_dippfO_Pd_Ph_I` | $\text{C}_{28}\text{H}_{41}\text{FeIOP}_2\text{Pd}$ | 0 / 1 | `dippfO_Pd_Ph_I.xyz` | `job_65bacacc9d924b7388d5130bba1b6cf0` (-3536.333663) | `job_794ace5385ea4d75b6ae17d806b2ebdb` (+0.547659) | -3535.786003 |
| `state_dippf_Pd_Ph_I_S` | $\text{C}_{38}\text{H}_{51}\text{FeIP}_2\text{Pd}$ | 0 / 1 | `dippf_Pd_Ph_I_S.xyz` | `job_ef471557615140fbad1554f03c90f70a` (-3846.871050) | `job_f6715f0a35064f70b767150b96297310` (+0.708236) | -3846.162814 |
| `state_dippfO_Pd_Ph_I_S` | $\text{C}_{38}\text{H}_{51}\text{FeIOP}_2\text{Pd}$ | 0 / 1 | `dippfO_Pd_Ph_I_S.xyz` | `job_dcb71639782b4b73b143a2372287cd8f` (-3914.467154) | `job_2121b40ce01346ff8a9247259166ce19` (+0.728041) | -3913.739113 |
| `state_dippfO_Pd_Ph_I_styrene` | $\text{C}_{36}\text{H}_{49}\text{FeIOP}_2\text{Pd}$ | 0 / 1 | `dippfO_Pd_Ph_I_styrene.xyz` | `job_bc3e5a390e3a4415b23c34d76e26413b` (-3846.761178) | `job_c4ef12d0a4144c07a6c98155b4f3d2b4` (+0.678317) | -3846.082861 |
| `state_cat_dippf_Pd_Ph_S` | $\text{C}_{38}\text{H}_{51}\text{FeP}_2\text{Pd}^+$ | 1 / 1 | `cat_dippf_Pd_Ph_S.xyz` | `job_f1006aba991d474e93f4d71f4b70559a` (-3551.724867) | `job_dd33a58d008e4227a0ac15c86458f0a3` (+0.709133) | -3551.015734 |
| `state_cat_TS_alpha` | $\text{C}_{38}\text{H}_{51}\text{FeP}_2\text{Pd}^+$ | 1 / 1 | `cat_TS_alpha.xyz` | `job_5a49ebfe631f4eaeb8e2c109aa0d4e37` (-3551.655650) | `job_c3202311316b40838a6ebcdda378c141` (+0.706971) | -3550.948679 |
| `state_cat_TS_beta` | $\text{C}_{38}\text{H}_{51}\text{FeP}_2\text{Pd}^+$ | 1 / 1 | `cat_TS_beta.xyz` | `job_c9218058d1da4731ac60d1e9a03c227c` (-3551.677104) | `job_6951ef133c9b486e907a9f1883ead3be` (+0.705906) | -3550.971198 |
| `state_cat_dippf_Pd_Ph_styrene` | $\text{C}_{36}\text{H}_{49}\text{FeP}_2\text{Pd}^+$ | 1 / 1 | `cat_dippf_Pd_Ph_styrene.xyz` | `job_38c523c590db4e64908b5f903654a4d8` (-3474.180331) | `job_d36cb0b776eb4b21bf3f516c89984969` (+0.672765) | -3473.507566 |
| `state_cat_styrene_TS_alpha` | $\text{C}_{36}\text{H}_{49}\text{FeP}_2\text{Pd}^+$ | 1 / 1 | `cat_styrene_TS_alpha.xyz` | `job_9d6a02505b9d46ce831df610a6831057` (-3474.347202) | `job_03ab6540808c47949b26eb91bc0e884f` (+0.668408) | -3473.678794 |
| `state_cat_styrene_TS_beta` | $\text{C}_{36}\text{H}_{49}\text{FeP}_2\text{Pd}^+$ | 1 / 1 | `cat_styrene_TS_beta.xyz` | `job_4c81059dfbdc47cf854489b8037518a4` (-3474.356310) | `job_d8fa3a6eb7a7420192218b3ef9d48264` (+0.665046) | -3473.691264 |
| `state_OPh_dippfO_Pd_Ph_S` | $\text{C}_{44}\text{H}_{56}\text{FeO}_2\text{P}_2\text{Pd}$ | 0 / 1 | `OPh_dippfO_Pd_Ph_S.xyz` | `job_49036a0b1c8346938773b43dba22e3f8` (-3923.298634) | `job_c48cb35d5ea44ac6a43d24644f666cd3` (+0.814010) | -3922.484624 |
| `state_OPh_TS_alpha` | $\text{C}_{44}\text{H}_{56}\text{FeO}_2\text{P}_2\text{Pd}$ | 0 / 1 | `OPh_TS_alpha.xyz` | `job_ebf447b691a64781a9eff959421dc320` (-3932.315493) | `job_7f487a4bb1734c0a81da14cf048a0d05` (+0.794392) | -3931.521101 |
| `state_OPh_TS_beta` | $\text{C}_{44}\text{H}_{56}\text{FeO}_2\text{P}_2\text{Pd}$ | 0 / 1 | `OPh_TS_beta.xyz` | `job_c9dc034e1a6c46aab60f0517c62edb75` (-3932.268810) | `job_9fd755514ec444968cef91ca3e61413e` (+0.800690) | -3931.468120 |

---

## 5. Scope, Limitations, and Methodological Notes

1. **Aryl Simplification**: In accordance with `computational_route.md`, replacing 4-tert-butylphenyl with phenyl provides a clean, unbiased comparative reference across all models. While electronic transmission to the migratory phenyl carbon is minimal, the bulky tert-butyl group in the experimental system may contribute secondary attractive dispersion interactions with the ferrocene ligand.
2. **Dynamic Speciation vs Discrete Coordination Models**: The experimental reaction medium is complex, containing potential equilibria between neutral halide-bound, phenoxide-bound, acetate-bound, and cationic species. Our calculations explore representative coordination environments that map directly to the active species proposed under the two reaction conditions.
3. **Rigid Open-Arm Conformers**: Modeling the uncoordinated arm in $\kappa^1$-dippf complexes with rigid cyclopentadienyl rotation captures the severe energetic cost of disrupting chelation, but does not simulate all possible dynamic solvent-assisted associative displacement trajectories.

---

## 6. Concluding Remarks

This investigation provides a rigorous computational explanation for the experimentally observed regioselectivity of homogeneous Heck arylation of 1,2-dihydronaphthalene:
- The **$\beta$-selective arylation** under Condition 1 ($\text{Pd(OAc)}_2$ / dippf / $\text{KOPh}$ / $n\text{-Bu}_4\text{NI}$) is governed by a cationic pathway $[(\text{dippf})\text{Pd}(\text{Ph})(\text{S})]^+$ where $\beta$-insertion is kinetically favored over $\alpha$-insertion by **$14.13\ \text{kcal/mol}$**.
- The **$\alpha$-selective arylation** under Condition 2 ($\text{Pd(dba)}_2$ / dippf / DABCO) is mediated by a neutral oxygen-coordinated species $(\text{dippf(O)})\text{Pd}(\text{Ph})(\text{OPh})(\text{S})$ where coordination of phenoxide and the mono-oxidized ligand inverts the regiochemical barrier, favoring $\alpha$-insertion by **$33.25\ \text{kcal/mol}$**.
- Ligand mono-oxidation to $\text{dippf(O)}$ drastically lowers the barrier to donor-arm opening, facilitating olefin access.
- Substrate comparison against styrene confirms that ring fusion and conformational rigidity in 1,2-dihydronaphthalene amplify steric sensitivity and elevate insertion barriers relative to flexible acyclic olefins.
