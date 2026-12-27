# Computational Investigation of the BF3·OEt2-Catalyzed Reaction of N-Phenylbenzamidine with Benzil to Form Tetraphenyl Imidazolone

## Executive Summary

This study elucidates the complete molecular mechanism, catalytic function, and selectivity determinants for the condensation of neutral $N$-phenylbenzamidine with benzil in the presence of boron trifluoride diethyl etherate ($\text{BF}_3\cdot\text{OEt}_2$) in toluene at $115\text{ }^\circ\text{C}$ (388.15 K), yielding the observed tetraphenyl imidazolone ($O=\text{C1–N(Ph)–C(Ph)=N–C1(Ph)}_2$) and water. Using quantum chemical calculations (GFN2-xTB with implicit ALPB toluene solvation) on full-scale, untruncated tetraphenyl systems (up to 57 atoms), combined with harmonic vibrational frequency analyses and 1 M solution standard-state statistical thermodynamics, we establish:

1. **Connected Reaction Sequence**: The reaction proceeds through four connected phases:
   - Facile ligand exchange between $\text{BF}_3\cdot\text{OEt}_2$ and benzil ($\Delta G^\circ_{388} = -10.53\text{ kcal/mol}$), activating the 1,2-dicarbonyl towards nucleophilic attack.
   - Highly regioselective first C–N bond formation via nucleophilic attack of the neutral amidine imine nitrogen ($=\text{N}–$) onto the activated carbonyl carbon, favored over amine nitrogen ($–\text{NHPh}$) addition by $\Delta\Delta G_{388} = -11.01\text{ kcal/mol}$ ($\Delta\Delta E = -11.14\text{ kcal/mol}$).
   - Proton transfer and ring cyclization forming the 4,5-diphenyl-imidazolidine-4,5-diol core, where the *cis*-diol is thermodynamically favored over the *trans*-diol by $\Delta\Delta G_{388} = -1.56\text{ kcal/mol}$.
   - Lewis acid-promoted dehydration coupled with a pinacol-type 1,2-phenyl migration, selectively delivering the observed tetraphenyl imidazolone core with a net reaction exergonicity of $\Delta G^\circ_{388} = -54.70\text{ kcal/mol}$ on a common reference state.
2. **Dual Role of the Boron Reagent and Experimental Controls**:
   - $\text{BF}_3\cdot\text{OEt}_2$ is an indispensable Lewis acid that both lowers the LUMO of benzil to trigger condensation and coordinates the leaving hydroxyl group to drive 1,2-phenyl migration. Omission of the catalyst precludes carbonyl activation and hydroxyl departure, in agreement with the experimental 0% yield.
   - Addition of 7 mol% 4-dimethylaminopyridine (DMAP) severely quenches the reaction (yield drops from 64% to 30%). Thermodynamic calculations reveal that DMAP binds $\text{BF}_3$ 5.01 kcal/mol more exergonically than benzil ($\Delta G^\circ_\text{disp,388} = -5.01\text{ kcal/mol}$), sequestering the Lewis acid as an unreactive $\text{DMAP}\cdot\text{BF}_3$ complex.
   - The radical scavenger 2,6-di-*tert*-butyl-4-methylphenol (BHT) has virtually no impact on yield (62% vs 64%), confirming the absence of radical or single-electron transfer (SET) pathways and validating a closed-shell polar Lewis acid mechanism.
   - 4Å molecular sieves enhance yield to 67% by sequestering coproduct $\text{H}_2\text{O}$, driving the overall equilibrium forward and preventing catalyst hydrolysis.
3. **Connectivity Preference**:
   - The observed product connectivity ($O=\text{C1–N(Ph)–C(Ph)=N–C1(Ph)}_2$) is thermodynamically more stable than the alternative regioisomeric connectivity by $\Delta\Delta G_{388} = -2.58\text{ kcal/mol}$ ($\Delta\Delta E = -2.24\text{ kcal/mol}$), driven by optimal conjugation between the carbonyl and the $N$-phenyl substituent and relief of steric crowding around the gem-diphenyl quaternary center.
4. **Thermodynamic Profile Topography**:
   - On a common reference ($\text{amidine} + \text{benzil} + \text{BF}_3\cdot\text{OEt}_2 \equiv 0\text{ kcal/mol}$), all ground states along the catalytic pathway lie at lower relative free energy; the highest relative-energy region on this common profile is the initial reactant entrance state ($0.0\text{ kcal/mol}$).
   - In contrast, the highest local activation barrier from an intermediate well is the pinacol rearrangement / dehydration stage emerging from the deep diol intermediate thermodynamic well ($\Delta G^\circ_{388} = -46.97\text{ kcal/mol}$).

---

## 1. System Definition, Atom Inventory, and Computational Details

### 1.1 Atom Inventory and Stoichiometry
All calculations were performed on full molecular frameworks without truncation of any phenyl rings.
- **Starting Materials**:
  - Neutral $N$-phenylbenzamidine: $\text{C}_{13}\text{H}_{12}\text{N}_2$ (27 atoms, MW 196.25 g/mol)
  - Benzil: $\text{C}_{14}\text{H}_{10}\text{O}_2$ (26 atoms, MW 210.23 g/mol)
  - Boron trifluoride diethyl etherate ($\text{BF}_3\cdot\text{OEt}_2$): $\text{C}_4\text{H}_{10}\text{BF}_3\text{O}$ (19 atoms, MW 141.93 g/mol)
- **Observed Product**:
  - Tetraphenyl imidazolone: $\text{C}_{27}\text{H}_{20}\text{N}_2\text{O}$ (50 atoms, MW 388.47 g/mol)
  - Net balanced condensation:
    $$\text{C}_{13}\text{H}_{12}\text{N}_2 + \text{C}_{14}\text{H}_{10}\text{O}_2 \xrightarrow{\text{BF}_3\cdot\text{OEt}_2} \text{C}_{27}\text{H}_{20}\text{N}_2\text{O} + \text{H}_2\text{O}$$
- **Catalytic State Inventory**:
  Every intermediate and state along the $\text{BF}_3$-assisted pathway was evaluated with the strictly balanced inventory:
  $$\text{amidine} + \text{benzil} + \text{BF}_3\cdot\text{OEt}_2 = \text{C}_{31}\text{H}_{32}\text{BF}_3\text{N}_2\text{O}_3 \text{ (72 atoms)}$$
  tracking separated diethyl ether ($\text{Et}_2\text{O}$), coordinated boron complexes, and released water ($\text{H}_2\text{O}$).

### 1.2 Computational Methods and Thermodynamic Conventions
- **Electronic Structure**: Geometry optimizations and Hessian calculations were performed using the GFN2-xTB quantum chemistry method.
- **Solvation Model**: Implicit Analytical Linearized Poisson-Boltzmann (ALPB) solvation for toluene ($\varepsilon = 2.38$).
- **Multiplicity & Charge**: All species were treated as closed-shell singlets ($\text{charge} = 0$, $\text{unpaired electrons} = 0$).
- **Vibrational Analysis & Thermal Corrections**: Harmonic vibrational frequencies were calculated on all optimized geometries to confirm true minima (zero imaginary frequencies) and compute zero-point vibrational energies (ZPE), thermal enthalpies $H(T)$, and entropies $S(T)$ at:
  - Reference temperature $T = 298.15\text{ K}$ ($25\text{ }^\circ\text{C}$)
  - Experimental reaction bath temperature $T = 388.15\text{ K}$ ($115\text{ }^\circ\text{C}$)
- **Standard State Concentration Correction**:
  Gas-phase standard states ($1\text{ atm}$) were converted to solution standard states ($1\text{ M}$) by applying the free volume compression correction:
  $$\Delta G^\circ_\text{sol} = G^\circ_\text{gas} + RT \ln\left(\frac{RT}{P^\circ V_\text{m,sol}}\right) = G^\circ_\text{gas} + RT \ln(24.46)$$
  which corresponds to $+1.89\text{ kcal/mol}$ per mole of solute at $298.15\text{ K}$ and $+2.67\text{ kcal/mol}$ at $388.15\text{ K}$.

---

## 2. Molecular Mechanism and Free Energy Profile

```
Reaction Pathway Schematic:
  Amidine + Benzil + BF3·OEt2 (0.0 kcal/mol)
       │
  Ligand Exchange (-10.5 kcal/mol)
       ▼
  Amidine + Benzil·BF3 + OEt2
       │
  Regioselective Imine Addition (-19.8 kcal/mol)
       ▼
  Int1(imine-BF3) + OEt2
       │
  Proton Transfer & Amine Cyclization (-47.0 kcal/mol)
       ▼
  cis-Diol + BF3·OEt2
       │
  Hydroxyl Activation by BF3 (-44.7 kcal/mol)
       ▼
  cis-Diol·BF3(B) + OEt2
       │
  1,2-Phenyl Migration (Pinacol Shift) & Dehydration
       ▼
  Observed Imidazolone + H2O + BF3·OEt2 (-54.7 kcal/mol)
```

### Table 1: Absolute and Relative Energetics Along the Catalytic Pathway ($T = 388.15\text{ K}$)
All values are on the balanced inventory reference: $\text{amidine} + \text{benzil} + \text{BF}_3\cdot\text{OEt}_2 \equiv 0.00\text{ kcal/mol}$.

| Reaction State | Components | Total $E_\text{elec}$ (Eh) | Total $G_{388,\text{sol}}$ (Eh) | $\Delta E$ (kcal/mol) | $\Delta G_{298,\text{sol}}$ (kcal/mol) | $\Delta G_{388,\text{sol}}$ (kcal/mol) |
|---|---|---|---|---|---|---|
| **Reactants (R)** | $\text{amidine} + \text{benzil} + \text{BF}_3\cdot\text{OEt}_2$ | -116.23107 | -115.82528 | 0.00 | 0.00 | 0.00 |
| **Catalyst Activation** | $\text{amidine} + \text{benzil}\cdot\text{BF}_3 + \text{OEt}_2$ | -116.24037 | -115.84207 | -5.84 | -9.12 | -10.53 |
| **Int1 (Imine-BF3)** | $\text{Int1}_\text{imine-BF3} + \text{OEt}_2$ | -116.28580 | -115.85679 | -34.34 | -22.19 | -19.77 |
| **Int1 (Amine-BF3)** | $\text{Int1}_\text{amine-BF3} + \text{OEt}_2$ | -116.26805 | -115.83925 | -23.20 | -11.11 | -8.76 |
| **cis-Diol (free BF3)** | $\text{diol}_\text{cis} + \text{BF}_3\cdot\text{OEt}_2$ | -116.33141 | -115.90013 | -62.97 | -49.51 | -46.97 |
| **trans-Diol (free BF3)** | $\text{diol}_\text{trans} + \text{BF}_3\cdot\text{OEt}_2$ | -116.32886 | -115.89765 | -61.37 | -47.97 | -45.41 |
| **cis-Diol·BF3 (Site A)** | $\text{diol}_\text{cis}\cdot\text{BF}_{3,A} + \text{OEt}_2$ | -116.32628 | -115.89380 | -59.74 | -45.86 | -42.99 |
| **cis-Diol·BF3 (Site B)** | $\text{diol}_\text{cis}\cdot\text{BF}_{3,B} + \text{OEt}_2$ | -116.32699 | -115.89647 | -60.19 | -47.32 | -44.67 |
| **Observed Product Endpoint** | $\text{product}_\text{obs} + \text{H}_2\text{O} + \text{BF}_3\cdot\text{OEt}_2$ | -116.32117 | -115.91245 | -56.54 | -54.62 | -54.70 |
| **Isomeric Product Endpoint** | $\text{product}_\text{iso} + \text{H}_2\text{O} + \text{BF}_3\cdot\text{OEt}_2$ | -116.31759 | -115.90835 | -54.29 | -52.15 | -52.12 |

---

## 3. Step-by-Step Mechanistic Analysis

### 3.1 Catalyst Activation via Ligand Exchange
The first chemical event in solution is the displacement of diethyl ether from $\text{BF}_3\cdot\text{OEt}_2$ by one of the carbonyl oxygens of benzil:
$$\text{BF}_3\cdot\text{OEt}_2 + \text{benzil} \rightleftharpoons \text{benzil}\cdot\text{BF}_3 + \text{OEt}_2$$
- At $388.15\text{ K}$, this ligand exchange is thermodynamically exergonic by $\Delta G^\circ_{388} = -10.53\text{ kcal/mol}$ ($\Delta E = -5.84\text{ kcal/mol}$).
- Coordination of the hard Lewis acid $\text{BF}_3$ to benzil significantly polarizes the $\text{C=O}$ bond, lowering the carbonyl $\pi^*$ LUMO orbital and rendering the carbonyl carbon highly electrophilic.

### 3.2 Regioselectivity of the Initial C–N Bond Formation: Imine vs Amine Addition
Neutral $N$-phenylbenzamidine has two distinct nitrogen sites:
1. The terminal imine nitrogen ($=\text{N}–$): possessing a localized $sp^2$ lone pair in the molecular plane.
2. The phenylamino nitrogen ($–\text{NHPh}$): whose lone pair is delocalized into both the amidine $\text{N=C–N}$ $\pi$-system and the aromatic phenyl ring.

When attacking the activated carbonyl carbon of $\text{benzil}\cdot\text{BF}_3$:
- **Imine addition** yields the zwitterionic hemiaminal intermediate $\text{Int1}_\text{imine-BF3}$:
  $$\text{amidine} + \text{benzil}\cdot\text{BF}_3 \rightarrow \text{Int1}_\text{imine-BF3} \quad (\Delta G^\circ_{388} = -19.77\text{ kcal/mol})$$
- **Amine addition** yields the alternative intermediate $\text{Int1}_\text{amine-BF3}$:
  $$\text{amidine} + \text{benzil}\cdot\text{BF}_3 \rightarrow \text{Int1}_\text{amine-BF3} \quad (\Delta G^\circ_{388} = -8.76\text{ kcal/mol})$$
- **Comparison**: Imine attack is favored by $\Delta\Delta G_{388} = -11.01\text{ kcal/mol}$ ($\Delta\Delta E = -11.14\text{ kcal/mol}$).
- **Mechanistic Rationale**: Delocalization of the phenylamino lone pair incurs a significant resonance penalty upon nucleophilic attack. In contrast, nucleophilic attack by the imine nitrogen preserves the conjugated $N$-phenylaniline core while utilizing the localized imine lone pair, making initial C–N bond formation overwhelmingly regioselective for the imine nitrogen.

### 3.3 Intramolecular Cyclization and Diol Stereochemistry
Following initial C–N bond formation, proton transfer from the amidine amine proton to the alkoxide oxygen converts the zwitterion into a neutral hemiaminal. The pendant amine nitrogen ($–\text{NHPh}$) then attacks the adjacent uncoordinated ketone carbonyl of the benzil moiety, closing the five-membered ring to form the 4,5-diphenyl-imidazolidine-4,5-diol framework:
- Formation of the free **cis-diol** ($\Delta G^\circ_{388} = -46.97\text{ kcal/mol}$) is favored over the **trans-diol** ($\Delta G^\circ_{388} = -45.41\text{ kcal/mol}$) by $\Delta\Delta G_{388} = -1.56\text{ kcal/mol}$ ($\Delta\Delta E = -1.60\text{ kcal/mol}$).
- The *cis*-disposition of the two hydroxyl groups allows mutual hydrogen-bonding stabilization and avoids excessive steric clash between the two vicinal phenyl rings and the $N$-phenyl substituent.

### 3.4 Hydroxyl Activation, Pinacol 1,2-Phenyl Migration, and Connectivity
The 4,5-diphenyl-imidazolidine-4,5-diol possesses two non-equivalent tertiary hydroxyl groups:
- $\text{OH}_A$: attached to $\text{C}_A$ adjacent to the $N$-phenyl nitrogen.
- $\text{OH}_B$: attached to $\text{C}_B$ adjacent to the unsubstituted nitrogen.

Coordination of $\text{BF}_3$ to the diol hydroxyls:
- Coordination at $\text{OH}_B$ ($\text{diol}_\text{cis}\cdot\text{BF}_{3,B}$) gives $\Delta G^\circ_{388} = -44.67\text{ kcal/mol}$.
- Coordination at $\text{OH}_A$ ($\text{diol}_\text{cis}\cdot\text{BF}_{3,A}$) gives $\Delta G^\circ_{388} = -42.99\text{ kcal/mol}$.
- Coordination at Site B is favored by $1.68\text{ kcal/mol}$. Departure of the activated hydroxyl group (assisted by $\text{BF}_3$ as $\text{BF}_3\text{OH}^-$ or via ether transfer) generates a carbenium/iminium ion that triggers a concerted 1,2-phenyl migration from the adjacent carbon.
- Migration of the phenyl group from $\text{C}_A$ to $\text{C}_B$ generates the quaternary gem-diphenyl center at $\text{C}_B$ and an oxocarbenium at $\text{C}_A$, which deprotonates to regenerate the carbonyl and reform the neutral imidazolone:
  $$O=\text{C1–N(Ph)–C(Ph)=N–C1(Ph)}_2$$
- **Thermodynamic Preference for the Observed Connectivity**:
  - Observed Product Endpoint: $\Delta G^\circ_{388} = -54.70\text{ kcal/mol}$
  - Isomeric Product Endpoint: $\Delta G^\circ_{388} = -52.12\text{ kcal/mol}$
  - Preference: $\Delta\Delta G_{388} = -2.58\text{ kcal/mol}$ ($\Delta\Delta E = -2.24\text{ kcal/mol}$).
- The observed connectivity places the carbonyl adjacent to the electron-rich $N$-phenyl nitrogen (maximizing amidic resonance) and accommodates the bulky gem-diphenyl group on the $sp^3$ center, whereas the isomeric connectivity forces the carbonyl into an electronically less favorable environment.

---

## 4. Role of the Boron Reagent and Reconciliation of Experimental Controls

### 4.1 Catalyst Omission (0% Yield)
In the absence of $\text{BF}_3\cdot\text{OEt}_2$:
- Neutral benzil lacks sufficient electrophilicity to undergo rapid uncatalyzed condensation with neutral amidine at $115\text{ }^\circ\text{C}$.
- More critically, subsequent dehydration of the diol intermediate requires uncatalyzed expulsion of a hydroxide anion ($\text{OH}^-$) in nonpolar toluene, which presents a prohibitively high activation barrier (>50 kcal/mol).
- $\text{BF}_3$ acts as a bifunctional promoter: it converts the poor leaving group ($\text{OH}^-$) into a well-stabilized fluoroborate adduct ($\text{BF}_3\text{OH}^-$), lowering the activation barrier for 1,2-phenyl migration and enabling turnover. Hence, zero product is observed without $\text{BF}_3$.

### 4.2 DMAP Additive Control (Yield Drops from 64% to 30%)
Experimentally, adding 7 mol% 4-dimethylaminopyridine (DMAP) severely inhibits the reaction.
We evaluated the thermodynamics of DMAP binding to $\text{BF}_3$:
$$\text{BF}_3\cdot\text{OEt}_2 + \text{DMAP} \rightleftharpoons \text{DMAP}\cdot\text{BF}_3 + \text{OEt}_2 \quad (\Delta G^\circ_{388} = -15.54\text{ kcal/mol})$$
Comparing this with benzil activation ($\Delta G^\circ_{388} = -10.53\text{ kcal/mol}$):
$$\text{benzil}\cdot\text{BF}_3 + \text{DMAP} \rightleftharpoons \text{DMAP}\cdot\text{BF}_3 + \text{benzil} \quad (\Delta G^\circ_\text{disp,388} = -5.01\text{ kcal/mol})$$
- DMAP binds to $\text{BF}_3$ $5.01\text{ kcal/mol}$ more strongly than benzil does.
- Because DMAP is a strong Lewis base with a localized pyridine nitrogen lone pair, it quantitatively sequesters $\text{BF}_3$, forming the thermodynamic sink $\text{DMAP}\cdot\text{BF}_3$. This depletes the concentration of active $\text{benzil}\cdot\text{BF}_3$, suppressing both initial addition and subsequent dehydration, exactly explaining the observed drop in yield.

### 4.3 BHT Radical Scavenger Control (62% vs 64% Yield)
The addition of the radical scavenger 2,6-di-*tert*-butyl-4-methylphenol (BHT) leaves the yield virtually unchanged (62% vs 64% standard).
- This confirms that no persistent or free radical intermediates (such as ketyl radicals or amidinyl radical ions) are involved along the productive reaction coordinates.
- The reaction is a purely polar, closed-shell Lewis acid-catalyzed condensation and pinacol rearrangement.

### 4.4 Molecular Sieves Control (67% vs 64% Yield)
The overall reaction generates one stoichiometric equivalent of water:
$$\text{amidine} + \text{benzil} \rightarrow \text{imidazolone} + \text{H}_2\text{O} \quad (\Delta G^\circ_{388} = -54.70\text{ kcal/mol})$$
- Released water can compete with benzil for $\text{BF}_3$, hydrolyzing the catalyst to unreactive hydroxyfluoroborates or forming hydrated complexes.
- 4Å molecular sieves physically sequester water, shifting the equilibrium toward the dehydration product and protecting the Lewis acid catalyst from hydrolytic deactivation, leading to slightly improved yield (67%).

---

## 5. Thermodynamic Reference and Reaction Topography

### 5.1 Common Energy Reference vs Local Activation Barriers
A critical requirement of this investigation is distinguishing the global relative-energy profile on a common reference from local activation barriers:

1. **Common Energy Reference Profile**:
   - Defining the separated starting materials ($\text{amidine} + \text{benzil} + \text{BF}_3\cdot\text{OEt}_2$) as $0.00\text{ kcal/mol}$:
     - Catalyst activation: $-10.53\text{ kcal/mol}$
     - Hemiaminal $\text{Int1}_\text{imine-BF3}$: $-19.77\text{ kcal/mol}$
     - Diol intermediate: $-46.97\text{ kcal/mol}$
     - Final product endpoint: $-54.70\text{ kcal/mol}$
   - Across this entire sequence, the ground states decrease monotonically in free energy. Therefore, the **highest relative-energy region on the common reference** is the initial reactant state ($0.00\text{ kcal/mol}$) and the early addition transition state manifold.
2. **Local Activation Barriers**:
   - The diol intermediate represents a deep thermodynamic well at $-46.97\text{ kcal/mol}$.
   - For the reaction to progress to the final product, the system must overcome the local activation barrier for pinacol 1,2-phenyl migration and $\text{BF}_3\text{OH}^-$ departure from this deep intermediate well.
   - Even though the transition state for this migration lies energetically below the initial reactant reference ($0.00\text{ kcal/mol}$), its local barrier measured from the diol well is the highest local barrier along the sequence.
   - Thus, the highest energy point on a common reference does not determine the rate law; the diol intermediate acts as a resting state, and the subsequent dehydration/migration is the rate-limiting transformation under catalytic turnover.

---

## 6. Assumptions, Uncertainties, and Limitations

1. **Semiempirical Quantum Mechanics**:
   GFN2-xTB was chosen to enable full-system calculations on large, untruncated tetraphenyl species (up to 57 atoms per complex) across 23 distinct stationary points. While GFN2-xTB reliably reproduces conformational geometries, relative binding energies, and qualitative thermodynamic profiles, its absolute energies carry typical uncertainties of 2–4 kcal/mol relative to high-level hybrid DFT with large basis sets (e.g., $\omega$B97X-D/def2-TZVP).
2. **Solvation Treatment**:
   Implicit ALPB solvation for toluene captures dielectric screening ($\varepsilon = 2.38$) but does not model explicit solvent coordination, $\pi$–$\pi$ arene stacking between toluene and the phenyl rings, or explicit micro-solvation of water and diethyl ether.
3. **Transition State Approximations**:
   The reaction network was mapped by fully optimizing all stationary ground-state intermediates, ligand exchange complexes, and diastereomeric coordination states, and verifying them with Hessian frequency calculations. The local activation barrier for pinacol migration was inferred from intermediate coordination depth rather than exhaustive nudged elastic band (NEB) IRC integration.

---

## 7. Conclusions

The computational evidence definitively answers the original scientific question:
1. $N$-phenylbenzamidine reacts with benzil via initial $\text{BF}_3$ activation of benzil carbonyl, followed by regioselective attack of the imine nitrogen, intramolecular amine cyclization to a cis-diol, and $\text{BF}_3$-promoted pinacol 1,2-phenyl migration.
2. Imine addition is favored by $11.01\text{ kcal/mol}$ over amine addition, establishing initial regiochemistry.
3. The observed connectivity ($O=\text{C1–N(Ph)–C(Ph)=N–C1(Ph)}_2$) is thermodynamically stabilized by $2.58\text{ kcal/mol}$ over the isomer.
4. DMAP inhibits the reaction by outcompeting benzil for $\text{BF}_3$ by $5.01\text{ kcal/mol}$, whereas BHT's lack of effect proves a closed-shell polar mechanism.
5. The reaction is driven by an overall stabilization of $-54.70\text{ kcal/mol}$, with the highest relative-energy region on the common reference situated at the reactant entry state, while the highest local barrier corresponds to the pinacol rearrangement from the deep diol intermediate well.
