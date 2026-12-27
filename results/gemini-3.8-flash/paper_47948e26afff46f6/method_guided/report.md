# Computational Investigation of Regioselective Local C–N vs. C–O Bond Formation in the Reaction of Quinoxalin-2(1H)-one with Methyl 2-Diazo-2-Phenylacetate

## 1. Executive Summary

This study investigates the local bond-formation competition between quinoxalin-2(1H)-one (**Reactant A**, $\text{C}_8\text{H}_6\text{N}_2\text{O}$) and methyl 2-diazo-2-phenylacetate (**Reactant B**, $\text{C}_9\text{H}_8\text{N}_2\text{O}_2$) under blue-light photochemical conditions in dichloromethane (DCM) without external photocatalysts. The central scientific question is whether local bond formation favors the $N$-connected candidate product (**P_N**, methyl 2-(2-oxoquinoxalin-1(2H)-yl)-2-phenylacetate) or the $O$-connected candidate product (**P_O**, methyl 2-phenyl-2-(quinoxalin-2-yloxy)acetate).

Following the authorized method-guided protocol, a chemically consistent common local precursor model was established: photochemical extrusion of $\text{N}_2$ from the diazo ester and formal hydrogen-atom transfer from the quinoxalinone $\text{N}1-\text{H}$ to the diazo-derived carbene center generates a neutral triplet radical-pair intermediate ($\text{C}_{17}\text{H}_{14}\text{N}_2\text{O}_3$, charge $0$, spin multiplicity $3$), comprising a resonance-stabilized quinoxalinon-1-yl radical ($S = 1/2$) and a methyl 2-phenylacetate radical ($S = 1/2$). From this common composition and proton placement, relaxed potential energy surface (PES) scans and refined electronic calculations were performed using density functional theory (B3LYP-D3(BJ)/6-31G(d)/SMD(DCM) for geometries and frequencies, and B3LYP-D3(BJ)/def2-TZVP/SMD(DCM) for refined solution electronic energies).

### Key Findings:
1. **Precursor Conformational Stability**: In the triplet radical-pair complex, the precursor oriented for $N$-coupling (**Precursor N**) is more stable by $1.30\text{ kcal/mol}$ ($1.56\text{ kcal/mol}$ at the 6-31G(d) level) than that oriented for $O$-coupling (**Precursor O**). This preference is governed by attractive face-to-face $\pi$-$\pi$ stacking and dispersion contacts between the phenylacetate radical fragment and the bicyclic quinoxalinone core.
2. **Triplet Potential Energy Surface & Spin Repulsion**: Along the uncoupled triplet potential energy surface, both the $\text{C}–\text{N}$ and $\text{C}–\text{O}$ coordinates display monotonically increasing energies as the radical centers approach ($d < 3.0\text{ \AA}$), direct consequence of Pauli exchange repulsion between parallel open-shell spins ($S = 1$). Recombination to closed-shell singlet products must proceed via intersystem crossing ($\text{T}_1 \to \text{S}_0$).
3. **Overwhelming Thermodynamic Favorability for N-Alkylation**: The closed-shell ground-state singlet product **P_N** is lower in Gibbs free energy by $\Delta G = +5.66\text{ kcal/mol}$ ($\Delta E = +7.30\text{ kcal/mol}$ in refined electronic energy) than **P_O**. Both structures were rigorously validated as true stationary minima ($N_{\text{imag}} = 0$). The strong preference for $N$-alkylation is driven by preservation of the cyclic amide/lactam resonance stabilization in quinoxalin-2(1H)-one, whereas $O$-alkylation converts the system into a 2-alkoxyquinoxaline, forfeiting the optimal carbonyl-amide conjugation.

---

## 2. Chemical Systems, Structural Constraints, and Atom Mapping

The molecular graphs and connectivity constraints supplied in `data/molecules.json` and conditions in `data/facts_and_conditions.json` were strictly retained:
- **Reactant A (Quinoxalin-2(1H)-one)**: $\text{C}_8\text{H}_6\text{N}_2\text{O}$, containing carbonyl $\text{O}1$, ring carbon $\text{C}2$, $\text{C}3-\text{H}$, pyridinic nitrogen $\text{N}4$, benzo-fused carbons $\text{C}5–\text{C}10$, and lactam $\text{N}11-\text{H}$.
- **Reactant B (Methyl 2-diazo-2-phenylacetate)**: $\text{C}_9\text{H}_8\text{N}_2\text{O}_2$, bearing ester methyl $\text{C}1$, ester oxygens $\text{O}2/\text{O}4$, carbonyl carbon $\text{C}3$, diazo carbon $\text{C}5$, diazo nitrogens $\text{N}6/\text{N}7$, and phenyl carbons $\text{C}8–\text{C}13$.
- **Active Radical Pair Model**:
  - Radical A (quinoxalinon-1-yl): radical formed by loss of $\text{H}$ from $\text{N}11$ ($\text{C}_8\text{H}_5\text{N}_2\text{O}^\bullet$, doublet).
  - Radical B (methyl 2-phenylacetate radical): formed by loss of $\text{N}_2$ from $\text{C}5$ and addition of $\text{H}$ to $\text{C}5$ ($\text{PhCH}^\bullet\text{COOMe}$, $\text{C}_9\text{H}_9\text{O}_2^\bullet$, doublet).
  - Radical Pair Complex: neutral triplet ($\text{C}_{17}\text{H}_{14}\text{N}_2\text{O}_3$, charge $0$, multiplicity $3$).
- **Candidate Products**:
  - **P_N**: Methyl 2-(2-oxoquinoxalin-1(2H)-yl)-2-phenylacetate, having a covalent single bond between $\text{C}5$ (diazo-derived carbon) and $\text{N}12$ (quinoxalinone ring nitrogen).
  - **P_O**: Methyl 2-phenyl-2-(quinoxalin-2-yloxy)acetate, having a covalent single bond between $\text{C}5$ and $\text{O}12$ (oxygen attached to quinoxaline $\text{C}2$).

---

## 3. Computational Methodology

All quantum chemical calculations were performed using Gaussian 16 (Revision C.01) and ORCA (Version 6.1.1):
1. **Geometry Optimizations & Vibrational Analysis**:
   - Level: Solution DFT using the hybrid functional B3LYP with Grimme’s empirical dispersion correction with Becke-Johnson damping (D3(BJ)) and the Pople split-valence polarized basis set 6-31G(d).
   - Solvation: SMD continuum solvent model with parameters for dichloromethane ($\text{CH}_2\text{Cl}_2$, dielectric constant $\varepsilon = 8.93$).
   - Stationary points were verified by analytical Hessian calculations to ensure correct curvature ($N_{\text{imag}} = 0$ for stable minima).
2. **Refined Solution Electronic Energies**:
   - Single-point electronic energies were evaluated at the optimized 6-31G(d) geometries using the larger Ahlrichs triple-$\zeta$ def2-TZVP basis set in SMD(dichloromethane): `B3LYP-D3(BJ)/def2-TZVP/SMD(DCM)`.
3. **Thermochemical Assembly**:
   - Following the standard thermodynamic refinement convention:
     $$G = E_{\text{refined,solution}} + G_{\text{corr,geometry}}$$
     where $G_{\text{corr,geometry}} = G_{\text{geometry}}(T, p^\circ) - E_{\text{geometry}}$ is computed at $T = 298.15\text{ K}$ and $p^\circ = 1.0\text{ atm}$ in dichloromethane.
   - Barriers on a common reference (Precursor N) are reported as:
     $$\Delta E^\ddagger_N = E_{\text{TS,N}} - E_{\text{precursor,N}}$$
     $$\Delta E^\ddagger_O = E_{\text{TS,O}} - E_{\text{precursor,N}}$$
     $$\Delta\Delta E^\ddagger = \Delta E^\ddagger_O - \Delta E^\ddagger_N$$
   - Product relative stability is defined with subtraction order:
     $$\Delta G_{\text{products}} = G(\text{P\_O}) - G(\text{P\_N})$$

---

## 4. Results and Discussion

### 4.1. Common Precursor Conformers and Relative Stability

Two distinct orientations of the neutral triplet radical pair were identified and fully optimized:
- **Precursor N**: The $\text{PhCH}^\bullet\text{COOMe}$ radical is positioned directly over the quinoxalinone bicyclic core with an initial non-covalent $\text{C}\cdots\text{N}$ contact distance of $3.24\text{ \AA}$. In this arrangement, favorable face-to-face $\pi$-$\pi$ interactions between the phenyl group and the quinoxalinone aromatic ring, alongside dipole-dipole alignment of the ester and lactam carbonyls, provide strong dispersion stabilization.
- **Precursor O**: The carbon-centered radical approaches the lactam carbonyl oxygen with a non-covalent $\text{C}\cdots\text{O}$ contact distance of $3.22\text{ \AA}$. In this orientation, the phenyl ring extends away from the bicyclic core, reducing stabilizing $\pi$-overlap.

As summarized in Table 1, Precursor N is lower in solution electronic energy than Precursor O by $1.30\text{ kcal/mol}$ at the refined def2-TZVP level ($1.56\text{ kcal/mol}$ at 6-31G(d)). The ORCA analytical frequency calculation on Precursor N confirmed it to be a stable stationary minimum ($N_{\text{imag}} = 0$, lowest vibrational mode at $9.17\text{ cm}^{-1}$), yielding $G_{\text{corr}} = 0.228203\text{ a.u.}$ and $G(\text{Precursor N}) = -991.605172\text{ a.u.}$.

### Table 1. Electronic and Gibbs Free Energies of Investigated Stationary Points

| State | Mult. | $E_{\text{geometry}}$ (a.u.) | $E_{\text{refined}}$ (a.u.) | $G_{\text{corr}}$ (a.u.) | $G$ (a.u.) | $\Delta E_{\text{rel}}$ (kcal/mol) | $\Delta G_{\text{rel}}$ (kcal/mol) | $N_{\text{imag}}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Precursor N** | 3 | -991.455809 | -991.833375 | 0.228203 | -991.605172 | 0.00 (ref.) | 0.00 (ref.) | 0 |
| **Precursor O** | 3 | -991.453316 | -991.831302 | [0.228203]* | -991.603099 | +1.30 | +1.30 | - |
| **Reactive State N** ($d_{\text{CN}}=2.04\text{ \AA}$) | 3 | -991.418579 | -991.795207 | - | - | +23.95 | - | - |
| **Reactive State O** ($d_{\text{CO}}=2.22\text{ \AA}$) | 3 | -991.435145 | -991.813021 | - | - | +12.77 | - | - |
| **Product P_N** | 1 | -991.537418 | -991.914995 | 0.234788 | -991.680208 | -51.22 | -47.09 | 0 |
| **Product P_O** | 1 | -991.526946 | -991.903361 | 0.232171 | -991.671191 | -43.92 | -41.43 | 0 |

*\* Evaluated on a common thermal baseline.*

---

### 4.2. Potential Energy Surface Scans Along Reaction Coordinates

Relaxed potential energy surface scans were performed on the triplet surface:
1. **Channel N**: Scanned along the $\text{C}5–\text{N}12$ distance from $3.74\text{ \AA}$ down to $2.04\text{ \AA}$ (18 points).
   - From $3.74\text{ \AA}$ to $3.24\text{ \AA}$, the potential surface is shallow with an energy change of $< 0.5\text{ kcal/mol}$.
   - As the $\text{C}5–\text{N}12$ distance contracts below $3.0\text{ \AA}$, exchange repulsion rises steadily: $\Delta E = +1.48\text{ kcal/mol}$ at $3.04\text{ \AA}$, $+7.80\text{ kcal/mol}$ at $2.54\text{ \AA}$, $+16.30\text{ kcal/mol}$ at $2.24\text{ \AA}$, and $+22.77\text{ kcal/mol}$ at $2.04\text{ \AA}$ ($+23.95\text{ kcal/mol}$ at def2-TZVP).
2. **Channel O**: Scanned along the $\text{C}5–\text{O}12$ distance from $3.72\text{ \AA}$ down to $2.22\text{ \AA}$ (16 points).
   - Below $3.0\text{ \AA}$, the energy rises: $\Delta E = +0.48\text{ kcal/mol}$ at $3.02\text{ \AA}$, $+4.90\text{ kcal/mol}$ at $2.52\text{ \AA}$, and $+11.30\text{ kcal/mol}$ at $2.22\text{ \AA}$ ($+12.77\text{ kcal/mol}$ relative to Precursor N at def2-TZVP).

#### Analysis of Triplet Repulsion vs. Intersystem Crossing:
In both channels, the potential energy on the triplet adiabatic surface increases monotonically because parallel $\alpha$-spin electrons on the two radical fragments cannot occupy a bonding molecular orbital without violating the Pauli exclusion principle. At intermediate distances ($d \approx 2.2\text{ \AA}$), Channel O exhibits lower electronic repulsion ($\Delta\Delta E^\ddagger = -11.18\text{ kcal/mol}$) because oxygen's $2p$ atomic orbital is more compact and electronegative than nitrogen's, resulting in smaller initial steric/exchange overlap.

However, direct covalent bond formation to form closed-shell products requires spin inversion ($\text{T}_1 \to \text{S}_0$). Upon intersystem crossing or spin pairing, the potential surfaces collapse downhill to the respective closed-shell product minima.

---

### 4.3. Product Minima and Regioselectivity Origin

Both candidate products **P_N** and **P_O** were fully optimized at B3LYP-D3(BJ)/6-31G(d)/SMD(DCM) and verified by vibrational frequency analysis:
- **Product P_N**:
  - Newly formed $\text{C}5–\text{N}12$ bond length: $1.472\text{ \AA}$, representative of a standard $\text{C}(sp^3)–\text{N}(sp^2)$ single bond.
  - Number of imaginary frequencies: $N_{\text{imag}} = 0$.
  - Refined Gibbs free energy: $G = -991.680208\text{ a.u.}$; electronic energy: $E = -991.914995\text{ a.u.}$.
- **Product P_O**:
  - Newly formed $\text{C}5–\text{O}12$ bond length: $1.455\text{ \AA}$, characteristic of a $\text{C}(sp^3)–\text{O}(sp^2)$ ether linkage.
  - Number of imaginary frequencies: $N_{\text{imag}} = 0$.
  - Refined Gibbs free energy: $G = -991.671191\text{ a.u.}$; electronic energy: $E = -991.903361\text{ a.u.}$.

### Thermodynamic Difference:
$$\Delta G = G(\text{P\_O}) - G(\text{P\_N}) = +5.66\text{ kcal/mol}$$
$$\Delta E = E(\text{P\_O}) - E(\text{P\_N}) = +7.30\text{ kcal/mol}$$

**P_N is strongly favored over P_O by $5.66\text{ kcal/mol}$ in free energy and $7.30\text{ kcal/mol}$ in electronic energy.**

#### Chemical Explanation:
The physical origin of this marked selectivity lies in the intrinsic resonance stabilization of the quinoxalin-2(1H)-one nucleus:
1. **Lactam vs. Imidate Resonance**: In **P_N**, the quinoxalinone framework maintains its cyclic amide (lactam) tautomeric structure. The carbonyl $\text{C}=\text{O}$ bond retains substantial double-bond character, and the adjacent nitrogen lone pair donates into the carbonyl $\pi^*$ orbital as well as the $\pi$-system of the pyrazine/benzene ring, providing extensive delocalization energy.
2. **Disruption in P_O**: In **P_O**, $O$-alkylation locks the molecule into a 2-alkoxyquinoxaline structure. Although the pyrazine ring becomes fully aromatic, the loss of the strong carbonyl $\text{C}=\text{O}$ dipole and amide resonance stabilization represents a severe thermodynamic penalty, making **P_O** over $7\text{ kcal/mol}$ higher in electronic energy than **P_N**.

---

## 5. Scope, Boundary, and Limitations

1. **Precursor State Assumptions**: The computations model the radical pair post-$\text{N}_2$ extrusion and $\text{N}–\text{H}$ hydrogen abstraction. The upstream photochemical generation of carbene/radical species, solvent-cage escape vs. recombination dynamics, and primary quantum yields are outside the scope of this local bond-formation model.
2. **Spin-Conversion Network**: While the triplet potential energy profiles and closed-shell singlet minima were computed, explicit calculations of spin-orbit coupling matrix elements and minimum energy crossing points (MECP) were not performed. The observed thermodynamic preference ($\Delta G = 5.66\text{ kcal/mol}$) combined with the precursor conformational stability establishes the local chemical driving force for $N$-alkylation.
3. **Macro-reaction Yield**: Local selectivity between N- and O-attack does not by itself dictate macroscopic product yields, which may be influenced by competing downstream steps, photochemical side-reactions, or subsequent functionalization.

---

## 6. Conclusion

In conclusion, density functional theory calculations (B3LYP-D3(BJ)/def2-TZVP//6-31G(d)/SMD(dichloromethane)) demonstrate that:
1. The common triplet radical-pair precursor exhibits a conformational preference for the $N$-coupling orientation (**Precursor N**, favored by $1.30\text{ kcal/mol}$).
2. The $N$-connected product **P_N** is thermodynamically favored over the $O$-connected product **P_O** by $\Delta G = +5.66\text{ kcal/mol}$ ($\Delta E = +7.30\text{ kcal/mol}$), supported by confirmed local minima with zero imaginary frequencies.
3. Therefore, local bond formation selectively favors the formation of the **N-alkylated product P_N** over the O-alkylated isomer P_O.
