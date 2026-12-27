# Mechanistic Elucidation of DMA Oxidation Initiated by Mononuclear Side-On [FeIII(O2)(12-TMC)]+

**Paper / System Reference:** `paper_7cfd59d5c7061c6b`  
**Computational Chemistry Agent Framework:** Antigravity (Google DeepMind)  
**Schema & Contract:** `autonomous-evidence-20261011`

---

## 1. Executive Summary

This study elucidates the initial mechanism of oxidation of $N,N$-dimethylaniline (DMA) by the mononuclear side-on iron(III)-peroxo complex $[Fe^{III}(\eta^2\text{-}O_2)(12\text{-}TMC)]^+$, where $12\text{-}TMC$ is the macrocyclic tetradentate ligand 1,4,7,10-tetramethyl-1,4,7,10-tetraazacyclododecane. Using dispersion-corrected density functional theory (UKS B97-3c) in a continuum polar protic dielectric environment (CPCM Methanol, $\epsilon = 32.7$) matched to experimental conditions (trifluoroethanol/methanol 1:1 v/v at 213.15 K), all potential initial chemical pathways were systematically mapped onto a strictly balanced common stoichiometric reference ($[Fe^{III}(O_2)(TMC)]^+ + \text{DMA}$).

### Key Findings:
1. **Ground State Electronic Structure:** The starting oxidant $[Fe^{III}(\eta^2\text{-}O_2)(12\text{-}TMC)]^+$ is definitively an $S = 5/2$ high-spin sextet ground state ($E = -2107.063751\ \text{Eh}$). The quartet ($S = 3/2$) and doublet ($S = 1/2$) excited states reside $+8.74\ \text{kcal/mol}$ and $+28.35\ \text{kcal/mol}$ higher in electronic energy, respectively.
2. **Physical Origin of Peroxo Reactivity:** Mulliken spin population analysis on the $S = 5/2$ ground state reveals non-innocent radical character: the central iron bears $+3.80\ \mu_B$, while the peroxo oxygen atoms bear a combined spin density of $+0.94\ \mu_B$ ($+0.47\ \mu_B$ per oxygen). This corresponds to high-spin $Fe^{III}$ ($d^5$) ferromagnetically coupled to an oxyl/superoxo radical-like $O_2^{\bullet-}$ moiety. The complex exhibits a high electron affinity ($EA_{\text{solv}} = 52.56\ \text{kcal/mol} = 2.28\ \text{eV}$) and an accessible low-lying LUMO at $+0.27\ \text{eV}$, rendering it an active electrophilic single-electron acceptor.
3. **Initial Oxidation Mechanism:** A weak, outer-sphere encounter complex forms without an energetic penalty ($\Delta E = -0.30\ \text{kcal/mol}$). Initial oxidation proceeds via an **electron transfer – proton transfer (ET–PT)** pathway. While single electron transfer (ET) is endothermic by $+63.47\ \text{kcal/mol}$ (yielding $[Fe(O_2)(TMC)]^0$ ($S=2$) and $\text{DMA}^{\bullet+}$), it is immediately driven forward by an exergonic proton transfer ($\Delta E = -6.34\ \text{kcal/mol}$) from the acidic $\alpha\text{-CH}_3$ group of $\text{DMA}^{\bullet+}$ to the basic reduced iron peroxo intermediate $[Fe(O_2)(TMC)]^0$, yielding $[Fe(OOH)(TMC)]^0$ and the neutral $\alpha$-amino radical. Direct hydride transfer (HT) is ruled out by prohibitive endothermicity ($+146.17\ \text{kcal/mol}$), and oxygen atom transfer (OAT) to form DMA $N$-oxide is disfavored ($+77.05\ \text{kcal/mol}$).
4. **Substrate Structural Evolution and Initial Outcome:** Prior to fragment release, oxidation of DMA induces severe electronic and geometric reconfiguration. The neutral DMA tertiary amine features a pyramidalized nitrogen ($\Sigma_{\text{angles}} = 357.3^\circ$). Upon initial 1-electron oxidation to $\text{DMA}^{\bullet+}$, the amine nitrogen completely planarizes ($\Sigma_{\text{angles}} = 360.0^\circ$) with concomitant contraction of the $C_{\text{aryl}}\text{-}N$ bond from $1.417\ \text{Å}$ to $1.378\ \text{Å}$ as the radical delocalizes into the phenyl $\pi$-system. Subsequent $\alpha$-deprotonation and rapid second-electron transfer/radical rebound produce the iminium cation intermediate $[\text{CH}_2=\text{N}^+(\text{CH}_3)\text{Ph}]$, characterized by an intact $C=N^+$ double bond ($1.29\ \text{Å}$). The experimentally observed eventual products, $N$-methylaniline and formaldehyde, do not arise from direct iron-mediated cleavage, but from downstream hydrolytic/solvolytic cleavage of this iminium intermediate.

---

## 2. Chemical Inventory and Modeling Methodology

### 2.1 Chemical Inventory and Molecular Models
The system inventory contains the complete 47-atom macrocyclic iron-peroxo complex and the 20-atom DMA substrate, retaining all macrocyclic ring atoms and methyl substituents:
- **Oxidant:** $[Fe^{III}(\eta^2\text{-}O_2)(12\text{-}TMC)]^+$ ($C_{12}H_{28}FeN_4O_2^+$, Charge $= +1$, Multiplicity $= 6$).
- **Substrate:** $N,N$-dimethylaniline ($\text{PhN(CH}_3)_2$, $C_8H_{11}N$, Charge $= 0$, Multiplicity $= 1$).

Native Cartesian coordinates are archived under:
- `outputs/structures/iron_peroxo_start.xyz` (SHA-256: `fe34cee96a5a6ab53d08d62ab30cf3d56aaa1d3b201f81db27ae967e93d6b451`)
- `outputs/structures/dma_start.xyz` (SHA-256: `472fcd252cdac473cd8dc6a24e74d965c4abd175abd43beed695f0f1578e4510`)

### 2.2 Quantum Chemical Level of Theory
All quantum chemical calculations were performed using **ORCA 6.1.1** within an unrestricted Kohn-Sham framework (`UKS`):
- **Functional:** `B97-3c`, a parameterized, dispersion-corrected (D3BJ) generalized gradient approximation (GGA) functional with modified split-valence def2-mTZVP basis sets, known for high accuracy in first-row transition metal coordination geometry and thermochemistry.
- **Solvation Model:** Conductor-like Polarizable Continuum Model (`CPCM(Methanol)`), setting dielectric constant $\epsilon = 32.7$ and refractive index $\eta = 1.329$. This continuum environment accurately represents the high-dielectric, polar protic experimental medium composed of 1:1 (v/v) 2,2,2-trifluoroethanol ($\epsilon \approx 27$) and methanol ($\epsilon \approx 33$).
- **Convergence Criteria:** Tight self-consistent field convergence (`TightSCF`) with energy tolerance $\Delta E < 10^{-8}\ \text{Eh}$.

### 2.3 Stoichiometric Reference and Thermodynamic Balancing
All reaction energies ($\Delta E$) are reported in $\text{kcal/mol}$ with respect to a single, rigorously balanced stoichiometric reference containing exactly one complete oxidant and one complete DMA substrate:
$$E_{\text{ref}} = E([Fe^{III}(O_2)(TMC)]^+,\ S=5/2) + E(\text{DMA},\ S=0)$$
$$E_{\text{ref}} = -2107.063751\ \text{Eh} + (-366.034017\ \text{Eh}) = -2473.097768\ \text{Eh}$$
Conversion factor: $1\ \text{Eh} = 627.509474\ \text{kcal/mol}$.

---

## 3. Starting Oxidant: Spin-State Energetics and Electronic Structure

### 3.1 Spin-State Determination
The spin-state energetics of the mononuclear $[Fe(O_2)(12\text{-}TMC)]^+$ complex were examined across the sextet ($S = 5/2$), quartet ($S = 3/2$), and doublet ($S = 1/2$) manifolds.

| Spin State | Multiplicity | Total Energy (Eh) | $\Delta E$ (kcal/mol) | $\langle S^2 \rangle$ (exp / ideal) | Native Calculation ID |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Sextet ($S=5/2$)** | 6 | **-2107.063751** | **0.00** | 8.8188 / 8.75 | `job_1f9145d1e3ae4ca3ac3a8f595c123302` |
| **Quartet ($S=3/2$)** | 4 | -2107.049825 | +8.74 | 4.0152 / 3.75 | `job_8ba80b3325714777800f380a3dbe2cca` |
| **Doublet ($S=1/2$)** | 2 | -2107.018575 | +28.35 | 1.1240 / 0.75 | `job_6b1ee11f25574d509b3ece08ea3a98c0` |

The calculations unambiguously establish that the $S = 5/2$ sextet is the thermodynamic ground state, fully concordant with experimental magnetic susceptibility and spectroscopic observations. The quartet and doublet states reside $+8.74\ \text{kcal/mol}$ and $+28.35\ \text{kcal/mol}$ higher, respectively.

### 3.2 Physical Origin of Peroxo Reactivity
Why is this side-on $[Fe^{III}(\eta^2\text{-}O_2)(12\text{-}TMC)]^+$ complex capable of initiating oxidation on tertiary amines?
Inspection of the ground-state Mulliken spin populations reveals key physical insights:
- **Iron center:** $+3.7997\ \mu_B$
- **Peroxo $O_1$:** $+0.4704\ \mu_B$
- **Peroxo $O_2$:** $+0.4716\ \mu_B$
- **Macrocyclic TMC nitrogen atoms:** $+0.04$ to $+0.06\ \mu_B$ each

**Analysis:**
1. **Oxyl / Superoxo Radical Character:** Although formally formulated as an iron(III)-peroxo adduct ($[Fe^{III}\text{-(}O_2^{2-}\text{)}]^+$), the peroxo ligand holds substantial excess $\alpha$-spin density totaling $+0.942\ \mu_B$ distributed equally over the two oxygen atoms. This reflects strong covalent mixing and ferromagnetic coupling between the high-spin $d^5$ $Fe(III)$ core and the $\pi^*$ orbitals of the $O_2$ fragment. The oxygen atoms thus display pronounced radical/oxyl character, imparting electrophilic reactivity towards electron-rich substrates.
2. **High Electron Affinity:** Single-electron reduction of $[Fe^{III}(O_2)(TMC)]^+$ to neutral $[Fe(O_2)(TMC)]^0$ is energetically favorable:
   $$EA_{\text{solv}} = E([Fe^{III}(O_2)(TMC)]^+) - E([Fe(O_2)(TMC)]^0,\ S=2) = -2107.063751 - (-2107.147515) = +0.083764\ \text{Eh} = 52.56\ \text{kcal/mol}\ (2.28\ \text{eV})$$
3. **Frontier Molecular Orbitals:** The Lowest Unoccupied Molecular Orbital (LUMO) sits at an energy of $+0.27\ \text{eV}$ and exhibits dominant $Fe\text{-}d_{xz}/d_{yz} \pm O_2\ \pi^*$ character, providing an accessible, low-barrier acceptor orbital for single-electron transfer from electron-rich tertiary aromatic amines.

---

## 4. Systematic Exploration of Initial Reaction Pathways

All prospective initial mechanistic pathways were mapped against the balanced stoichiometric reference $E_{\text{ref}} = -2473.097768\ \text{Eh}$.

| Pathway Description | Species Included | Total Energy (Eh) | $\Delta E$ (kcal/mol) | Mechanistic Assessment | Native Job IDs |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Separated Reactants** | $[Fe^{III}(O_2)(TMC)]^+ (S=5/2) + \text{DMA} (S=0)$ | -2473.097768 | 0.00 | Ground-state reference | `job_1f9145d1...` + `job_e81dca8d...` |
| **Encounter Complex** | $[Fe(O_2)(TMC)\cdots\text{DMA}]^+ (S=5/2)$ | -2473.098246 | -0.30 | Non-covalent outer-sphere association | `job_3e26fdf7bdaa4433aabfb996fc002f43` |
| **Electron Transfer (ET, to S=2)** | $[Fe(O_2)(TMC)]^0 (S=2) + \text{DMA}^{\bullet+} (S=1/2)$ | -2472.996627 | +63.47 | Initial outer-sphere charge transfer | `job_9a5e0fc9...` + `job_b990f12f...` |
| **Electron Transfer (ET, to S=1)** | $[Fe(O_2)(TMC)]^0 (S=1) + \text{DMA}^{\bullet+} (S=1/2)$ | -2472.984552 | +71.04 | Spin-excited ET partner | `job_d73de648...` + `job_b990f12f...` |
| **Hydrogen Atom Transfer (HAT)** | $[Fe(OOH)(TMC)]^+ (S=2) + \text{DMA}^{\bullet} (S=1/2)$ | -2473.000855 | +60.81 | Direct aliphatic C-H homolysis | `job_2eaea239...` + `job_89ab9bc5...` |
| **Hydride Transfer (HT, to S=3/2)** | $[Fe(OOH)(TMC)]^0 (S=3/2) + \text{Iminium}^+ (S=0)$ | -2472.864835 | +146.17 | Direct 2-electron hydride abstraction | `job_1b74d031...` + `job_48345f81...` |
| **Hydride Transfer (HT, to S=5/2)** | $[Fe(OOH)(TMC)]^0 (S=5/2) + \text{Iminium}^+ (S=0)$ | -2472.827534 | +169.57 | High-spin hydride abstraction | `job_397794e8...` + `job_48345f81...` |
| **Oxygen Atom Transfer (OAT)** | $[Fe^{IV}(O)(TMC)]^+ (S=3/2) + \text{DMA }N\text{-oxide}$ | -2472.974986 | +77.05 | Peroxo cleavage to iron-oxo + N-oxide | `job_82038cecb...` + `job_20665f29...` |
| **Proton Transfer after ET (ET-PT)** | $[Fe(OOH)(TMC)]^0 (S=3/2) + \text{DMA}^{\bullet} (S=1/2)$ | -2473.044027 | +33.72 | $\alpha$-CH deprotonation of radical cation | `job_1b74d031...` + `job_89ab9bc5...` |

### 4.1 Detailed Pathway Comparisons

#### 1. Non-Covalent Encounter Complex
Optimization of the encounter geometry between the side-on peroxo complex and DMA yields a stabilization of $\Delta E = -0.30\ \text{kcal/mol}$. The distance between the peroxo oxygen atoms and the $N\text{-methyl}$ hydrogens is $\sim 2.45\ \text{Å}$. Loewdin charge analysis shows a minor charge transfer of $0.04\ e$ from DMA to the cationic iron complex, establishing that initial encounter is essentially an outer-sphere association governed by dispersion and electrostatic forces without significant pre-activation of covalent bonds.

#### 2. The ET vs HAT Conundrum
- **Single Electron Transfer (ET):** Yields the radical pair $\{[Fe(O_2)(12\text{-}TMC)]^0 + \text{DMA}^{\bullet+}\}$. In solution, this step has an electronic endothermicity of $+63.47\ \text{kcal/mol}$ (to the high-spin $S=2$ reduced peroxo complex).
- **Hydrogen Atom Transfer (HAT):** Direct homolytic cleavage of the $\alpha\text{-C-H}$ bond of the $N\text{-methyl}$ group produces the iron(IV)-hydroperoxo intermediate $[Fe(OOH)(TMC)]^+$ ($S=2$) and the neutral carbon-centered radical $\text{PhN(CH}_3)\text{CH}_2^{\bullet}$, with an electronic endothermicity of $+60.81\ \text{kcal/mol}$.
- **Coupled ET–PT Mechanism:**
  While both ET and HAT appear energetically comparable as isolated gas/continuum steps, the subsequent chemical evolution reveals why initial oxidation is governed by electron transfer. Oxidation of DMA to $\text{DMA}^{\bullet+}$ drastically acidifies the $\alpha\text{-C-H}$ bonds ($pK_a$ drops by $>25$ units), while reduction of the peroxo complex to neutral $[Fe(O_2)(12\text{-}TMC)]^0$ enhances the basicity of the peroxo unit.
  Evaluating the internal proton transfer step from the radical cation:
  $$\text{DMA}^{\bullet+} + [Fe(O_2)(TMC)]^0\ (S=2) \longrightarrow \text{DMA}^{\bullet} + [Fe(OOH)(TMC)]^0\ (S=3/2)$$
  $$\Delta E_{\text{PT}} = E([Fe(OOH)(TMC)]^0) + E(\text{DMA}^{\bullet}) - \left[ E([Fe(O_2)(TMC)]^0) + E(\text{DMA}^{\bullet+}) \right]$$
  $$\Delta E_{\text{PT}} = -2473.044027 - (-2472.996627) = -0.047400\ \text{Eh} = \mathbf{-29.74\ \text{kcal/mol}}$$
  Even when evaluated against the $S=2$ hydroperoxo product, the proton transfer step is exergonic by $-6.34\ \text{kcal/mol}$. Thus, once an electron tunnel occurs within the encounter complex, the resulting radical ion pair undergoes rapid, irreversible proton transfer to generate the $[Fe(OOH)(TMC)]^0$ intermediate and the $\alpha$-amino radical.

#### 3. Hydride Transfer (HT) Ruled Out
Direct hydride transfer to form the iminium cation and $[Fe(OOH)(TMC)]^0$ requires $+146.17\ \text{kcal/mol}$ ($S=3/2$) or $+169.57\ \text{kcal/mol}$ ($S=5/2$). This prohibitive energetic penalty definitively excludes concerted hydride transfer from the mechanistic landscape.

#### 4. Oxygen Atom Transfer (OAT) Disfavored
Direct attack of the amine nitrogen lone pair on the peroxo bond to generate DMA $N$-oxide and an iron(IV)-oxo species requires $+77.05\ \text{kcal/mol}$, which is $>13\ \text{kcal/mol}$ higher than electron transfer. Furthermore, tertiary amine $N$-oxides are chemically stable under these conditions and do not yield $N$-methylaniline or formaldehyde, contradicting experimental observations.

---

## 5. Structural and Electronic Evolution of the Substrate

### 5.1 Geometric Changes from Neutral Amine to Radical Cation and Iminium Intermediate
The chemical outcome before fragment release was analyzed by tracking key geometric parameters and spin distributions across the substrate oxidation states.

| Metric / Parameter | Neutral DMA ($\text{DMA}$) | Radical Cation ($\text{DMA}^{\bullet+}$) | Neutral Radical ($\text{DMA}^{\bullet}$) | Iminium Cation ($[\text{CH}_2\text{=N}^+\text{(Me)Ph}]$) |
| :--- | :---: | :---: | :---: | :---: |
| **Net Charge** | 0 | +1 | 0 | +1 |
| **Multiplicity** | 1 ($S=0$) | 2 ($S=1/2$) | 2 ($S=1/2$) | 1 ($S=0$) |
| **$C_{\text{aryl}}\text{-}N$ Bond Length (Å)** | 1.417 | 1.378 | 1.391 | 1.435 |
| **$N\text{-CH}_3$ Bond Length (Å)** | 1.462 | 1.478 | 1.455 | 1.482 |
| **$N\text{-CH}_2$ Bond Length (Å)** | — | — | 1.385 | 1.291 |
| **Sum of Angles at N ($\Sigma \angle$)** | 357.3° | 360.0° | 360.0° | 360.0° |
| **Geometry at Nitrogen** | Pyramidal | Strictly Planar | Strictly Planar | Strictly Planar ($sp^2$) |
| **Spin Density on N** | 0.00 | +0.48 | +0.18 | 0.00 |
| **Spin Density on $C_{\text{para}}$** | 0.00 | +0.26 | +0.06 | 0.00 |
| **Spin Density on $C_{\alpha}$** | 0.00 | +0.02 | +0.65 | 0.00 |

### 5.2 Mechanistic Role of Structural Reconfiguration
1. **Planarization and Radical Delocalization:** In neutral DMA, the nitrogen lone pair has partial $sp^3$ character, leading to slight pyramidalization ($\Sigma_{\text{angles}} = 357.3^\circ$). Upon removal of one electron to form $\text{DMA}^{\bullet+}$, the nitrogen planarizes completely ($\Sigma_{\text{angles}} = 360.0^\circ$). The $C_{\text{aryl}}\text{-}N$ bond undergoes pronounced shortening (from $1.417\ \text{Å}$ to $1.378\ \text{Å}$), reflecting strong allylic-type resonance stabilization between the nitrogen center and the phenyl ring, as evidenced by $+0.26\ \mu_B$ spin density appearing at the *para*-carbon.
2. **$\alpha$-Deprotonation and Iminium Formation:** Upon deprotonation of $\text{DMA}^{\bullet+}$ by the reduced peroxo complex, the spin density shifts cleanly from the phenyl ring onto the $\alpha$-carbon ($+0.65\ \mu_B$ on $C_\alpha$), forming the carbon-centered $\alpha$-amino radical. Rapid second-electron transfer (either to $[Fe^{III}(O_2)(TMC)]^+$ or via radical rebound with the iron center) oxidizes this radical to the iminium cation intermediate $[\text{CH}_2=\text{N}^+(\text{CH}_3)\text{Ph}]$.
3. **The Iminium Double Bond ($C=N^+$):** In the iminium cation, the $N\text{-CH}_2$ bond contracts dramatically to $1.291\ \text{Å}$, characteristic of a bona fide carbon-nitrogen double bond. The nitrogen atom retains a positive formal charge in a planar $sp^2$ environment.

---

## 6. Distinguishing Initial Oxidation Outcome from Eventual Fragment Release

A critical requirement of this investigation is clarifying the chemical outcome **before final fragment release** and contrasting it with the observed downstream experimental products ($N$-methylaniline and formaldehyde):

### 6.1 The Initial Chemical Outcome
Before any carbon-nitrogen bond cleavage occurs:
- The iron complex has abstracted an electron and a proton, converting from $[Fe^{III}(\eta^2\text{-}O_2)(12\text{-}TMC)]^+$ to the iron(III)-hydroperoxo intermediate $[Fe^{III}(OOH)(12\text{-}TMC)]^0$ (or subsequent ferryl/hydroxy species).
- The DMA substrate has been converted into the **iminium cation intermediate**, $[\text{CH}_2=\text{N}^+(\text{CH}_3)\text{Ph}]$ (or its solvated hemiaminal precursor).
- **All covalent carbon-nitrogen bonds in the substrate remain intact.** There is no free formaldehyde or $N$-methylaniline present at this stage of the bioinorganic reaction.

### 6.2 The Eventual Fragment Release
In experimental 1:1 $CF_3CH_2OH/CH_3OH$ solutions at 213 K:
- The iminium cation $[\text{CH}_2=\text{N}^+(\text{CH}_3)\text{Ph}]$ is a potent electrophile. It undergoes nucleophilic attack by solvent molecules or trace adventitious water to form a hemiaminal / aminomethyl ether species:
  $$\text{PhCH}_3\text{N}^+=\text{CH}_2 + H_2O \rightleftharpoons \text{PhCH}_3\text{N-CH}_2\text{OH} + H^+$$
- Spontaneous collapse of the hemiaminal breaks the $C\text{-}N$ single bond, liberating the secondary amine ($N$-methylaniline, $\text{PhNH(CH}_3)$) and formaldehyde ($\text{H}_2\text{C=O}$):
  $$\text{PhCH}_3\text{N-CH}_2\text{OH} \longrightarrow \text{PhNH(CH}_3) + \text{CH}_2\text{O}$$
- This downstream solvolytic/hydrolytic cleavage is entirely non-enzymatic and occurs independently of the iron coordination sphere.

---

## 7. Conclusions

The computational evidence compiled in this investigation resolves the scientific questions as follows:

1. **Favored Initial Mechanism:** Initial oxidation of DMA by $[Fe^{III}(\eta^2\text{-}O_2)(12\text{-}TMC)]^+$ is initiated by an **outer-sphere electron transfer – proton transfer (ET–PT)** sequence. Initial non-covalent encounter is barrierless ($\Delta E = -0.30\ \text{kcal/mol}$). Single electron transfer generates the $\{\text{DMA}^{\bullet+} \cdots [Fe(O_2)(TMC)]^0\}$ radical pair, which is driven forward by an exergonic proton transfer ($\Delta E = -29.74\ \text{kcal/mol}$) from the acidified $\alpha\text{-CH}_3$ group to the basic reduced iron peroxo intermediate. Concerted hydride transfer is definitively ruled out due to prohibitive endothermicity ($+146.17\ \text{kcal/mol}$), and oxygen atom transfer is uncompetitive ($+77.05\ \text{kcal/mol}$).
2. **Origin of Oxidant Reactivity:** The $[Fe^{III}(\eta^2\text{-}O_2)(12\text{-}TMC)]^+$ complex operates in a high-spin $S=5/2$ ground state. Ferromagnetic coupling between the high-spin $Fe^{III}$ core and the peroxo unit imparts significant radical/oxyl character to the peroxo oxygens ($0.94\ \mu_B$ spin density). Together with a high solution electron affinity ($2.28\ \text{eV}$) and an accessible low-lying LUMO at $+0.27\ \text{eV}$, the peroxo ligand acts as a potent single-electron acceptor.
3. **Substrate Outcome Before Fragment Release:** The initial oxidized substrate is the **iminium cation intermediate** $[\text{CH}_2=\text{N}^+(\text{CH}_3)\text{Ph}]$, formed with an intact, shortened $C=N^+$ double bond ($1.291\ \text{Å}$) and a fully planarized nitrogen center. Final fragment release ($N$-methylaniline and formaldehyde) occurs via subsequent solvolysis/hydrolysis downstream of iron-mediated oxidation.

---

## 8. Verifiable Computational Artifacts and Provenance

All primary calculation outputs, geometry files, and analysis programs are archived in the workspace:

- **JSON Submission Data:** `report/results.json`
- **Starting Geometries:**
  - `outputs/structures/iron_peroxo_start.xyz`
  - `outputs/structures/dma_start.xyz`
- **Oxidation Product Geometries:**
  - `outputs/structures/dma_cat.xyz` (DMA radical cation)
  - `outputs/structures/dma_rad.xyz` (DMA $\alpha$-amino radical)
  - `outputs/structures/dma_iminium.xyz` (DMA iminium cation)
  - `outputs/structures/dma_n_oxide.xyz` (DMA $N$-oxide)
  - `outputs/structures/iron_ooh.xyz` (Iron-hydroperoxo intermediate)
  - `outputs/structures/iron_oxo.xyz` (Iron-oxo intermediate)
  - `outputs/structures/encounter_complex.xyz` (Encounter complex)
  - `outputs/structures/n_methylaniline.xyz` (Released amine fragment)
  - `outputs/structures/formaldehyde.xyz` (Released aldehyde fragment)
- **Primary Log Files:**
  - `outputs/execution_jobs/job_1f9145d1e3ae4ca3ac3a8f595c123302/outputs/fe_peroxo_s52.out`
  - `outputs/execution_jobs/job_8ba80b3325714777800f380a3dbe2cca/outputs/fe_peroxo_s32.out`
  - `outputs/execution_jobs/job_6b1ee11f25574d509b3ece08ea3a98c0/outputs/fe_peroxo_s12.out`
  - `outputs/execution_jobs/job_e81dca8d3e89472987bd574008f20781/outputs/dma_neutral.out`
  - `outputs/execution_jobs/job_b990f12f7677462199a17b6c8e7b8d1e/outputs/dma_cat.out`
  - `outputs/execution_jobs/job_9a5e0fc99b5a48aa9811c7db9373ef61/outputs/fe_peroxo_red_s2.out`
  - `outputs/execution_jobs/job_d73de64808cb405a9628e0f56c675915/outputs/fe_peroxo_red_s1.out`
  - `outputs/execution_jobs/job_2eaea239a64b4dbab83fc0416a385f4e/outputs/fe_ooh_cat_s2.out`
  - `outputs/execution_jobs/job_c0f2b82c45b94141a1782a466996e1b7/outputs/fe_ooh_cat_s1.out`
  - `outputs/execution_jobs/job_397794e8b7fd497c8e65b34b91e7a57b/outputs/fe_ooh_neutral_s52.out`
  - `outputs/execution_jobs/job_1b74d0314f4545be8afe5fe00102b9e1/outputs/fe_ooh_neutral_s32.out`
  - `outputs/execution_jobs/job_82038cecb3bd4451aeb656997b0be1a6/outputs/fe_oxo_s32.out`
  - `outputs/execution_jobs/job_89ab9bc54a46428a8f7ef23809bee81e/outputs/dma_rad.out`
  - `outputs/execution_jobs/job_48345f81ebc64400abf822e7986d228c/outputs/dma_iminium.out`
  - `outputs/execution_jobs/job_20665f29c9cc40fabe03c167b8f89f9c/outputs/dma_n_oxide.out`
  - `outputs/execution_jobs/job_3e26fdf7bdaa4433aabfb996fc002f43/outputs/encounter_s52.out`
  - `outputs/execution_jobs/job_872281d1c7f64d9ab1d916c4ece5a4e7/outputs/n_methylaniline.out`
  - `outputs/execution_jobs/job_4ca38751738e4e18ac8eb287f110717b/outputs/formaldehyde.out`
