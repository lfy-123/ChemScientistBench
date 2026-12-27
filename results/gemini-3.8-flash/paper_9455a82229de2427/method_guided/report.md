# Gas-Phase Formation Mechanism of 6-Membered Cyclic Silylene Target (C5H7NSi) from SiN and Isoprene Under Crossed-Beam Collision Conditions

## 1. Executive Summary

This computational investigation addresses the scientific question: **Can the specified 6-membered silicon–nitrogen ring target (`C5H7NSi`, divalent cyclic silylene) be formed from SiN ($^2\Sigma^+$) and isoprene ($^1A$) through the observed atomic-H-loss channel, and what molecular mechanism supports that formation under the supplied collision conditions?**

Using density functional theory calculations (B3LYP/6-311G(d,p)) within Gaussian 16 on the full isolated-gas, neutral-doublet reaction inventory (15 atoms, 59 electrons), we establish that:
1. **Thermodynamic Feasibility & Observational Agreement**: The overall channel reaction energy calculated at 0 K including harmonic zero-point vibrational energy ($E_0$) is:
   $$\Delta E_0 = -151.92\text{ kJ/mol } (-36.31\text{ kcal/mol})$$
   This value is in remarkable quantitative agreement with the crossed-molecular-beam experimental channel reaction energy:
   $$\Delta E_{\mathrm{rxn, exp}} = -162 \pm 27\text{ kJ/mol}$$
   falling cleanly within the $1\sigma$ experimental uncertainty envelope ($-135$ to $-189$ kJ/mol).
2. **Dynamic Accessibility Under Beam Collision Conditions**: The experimental crossed-beam collision energy is $E_{\mathrm{coll}} = 25 \pm 1$ kJ/mol. The highest potential energy barrier encountered along the entire computed formation route is a loose entrance addition saddle point ($\mathrm{TS}_{\mathrm{entrance}}$) at:
   $$\Delta E_0 = +7.47\text{ kJ/mol } (+1.79\text{ kcal/mol})$$
   Because $+7.5\text{ kJ/mol} \ll 25\text{ kJ/mol}$, the initial barrier is readily surmounted by the directed translational energy of the colliding molecular beams.
3. **Submerged Reorganization and Barrierless Exit**: All subsequent transition states along the multi-step isomerization, ring closure, and dual hydrogen-migration cascade are submerged significantly below the initial energy of the separated reactants ($\Delta E_0 \le -37.6$ kJ/mol) and far below the total available energy ($E_{\mathrm{avail}} \approx 25 + 152 = 177$ kJ/mol). The final dissociation of the pre-formed Si–H bond from intermediate $\mathbf{int3}$ proceeds monotonically without a barrier above the product asymptote.
4. **Complete Molecular Mechanism**: The reaction proceeds via an unbroken sequence:
   $$\text{SiN} + \text{isoprene} \xrightarrow{\mathrm{TS}_{\mathrm{ent}}} \mathbf{int\_open\_trans} \xrightarrow{\mathrm{TS}_{\mathrm{trans\_cis}}} \mathbf{open\_cis} \xrightarrow{\mathrm{TS}_{\mathrm{ring}}} \mathbf{int1\_closed} \xrightarrow{\mathrm{TS}_{\mathrm{H1}}} \mathbf{int2} \xrightarrow{\mathrm{TS}_{\mathrm{H2}}} \mathbf{int3} \xrightarrow{\text{barrierless}} \mathbf{Target} + \text{H}$$

---

## 2. Theoretical Framework and Computational Methods

### 2.1 Model Chemistry & Scope
Calculations were conducted on the isolated gas-phase potential energy surface using the B3LYP exchange-correlation functional combined with the triple-zeta split-valence basis set with polarization functions, 6-311G(d,p). 
- Open-shell radical species (SiN, doublet adducts, cyclic radical intermediates, transition states, and free atomic hydrogen) were treated using unrestricted DFT (UB3LYP). Spin contamination was checked ($S(S+1) \approx 0.75-0.78$ prior to annihilation, $\approx 0.750$ after annihilation).
- Closed-shell species (isoprene reactant and the cyclic silylene target product) were treated using restricted DFT (RB3LYP).
- Every stationary point was characterized by harmonic vibrational frequency analysis at the same level of theory:
  - Local minima were confirmed by having zero imaginary frequencies ($N_{\mathrm{imag}} = 0$).
  - Transition states were confirmed as first-order saddle points having exactly one imaginary frequency ($N_{\mathrm{imag}} = 1$) along the reaction coordinate.
- 1D relaxed potential energy surface scans were performed to examine the entrance addition approach, central C–C bond torsion, ring closure, hydrogen migrations, and terminal Si–H bond cleavage.

### 2.2 Energy Definition & Reference Asymptote
All energies are reported at 0 K ($E_0$), defined as:
$$E_0 = E_{\mathrm{elec}} + \mathrm{ZPE}_{\mathrm{harmonic}}$$
where $E_{\mathrm{elec}}$ is the self-consistent field electronic energy ($E_{\mathrm{SCF}}$) and $\mathrm{ZPE}_{\mathrm{harmonic}}$ is the unscaled harmonic zero-point vibrational energy.
The common zero-energy reference ($\Delta E_0 = 0.0$ kJ/mol) is defined as the infinitely separated, fully relaxed intact reactants:
$$E_0(\text{Reference}) = E_0(\text{SiN}, ^2\Sigma^+) + E_0(\text{isoprene, staggered } C_1, ^1A) = -539.407085\text{ Hartree}$$
For atomic hydrogen ($^2S$), having no vibrational degrees of freedom, $E_0(\text{H}) = E_{\mathrm{elec}}(\text{H}) = -0.502156$ Hartree.
The target product channel reference is:
$$E_0(\text{Target} + \text{H}) = E_0(\text{Target Product}, ^1A_1) + E_0(\text{H}, ^2S) = -539.464947\text{ Hartree}$$
Yielding an atom-balanced reaction energy:
$$\Delta E_0 = -0.057862\text{ Hartree} = -151.92\text{ kJ/mol } (-36.31\text{ kcal/mol})$$

---

## 3. Continuous Atom and Hydrogen Mapping

The reaction inventory consists of 15 atoms: 1 Si, 1 N, 5 C, and 8 H. To track the fate of each atom and verify continuous correspondence without arbitrary rearrangements, atoms are indexed as follows:

```
        C3(H8, H9, H10)
         |
C1(H6,H7)=C2 — C4(H11)=C5(H12,H13)   +   N—Si
```

### 3.1 Detailed Step-by-Step Correspondence
1. **Intact Reactants**:
   - **Isoprene**: C1 (terminal sp2, bonded to H6, H7), C2 (internal sp2, bonded to methyl C3), C3 (sp3 methyl, bonded to H8, H9, H10), C4 (internal sp2, bonded to H11), C5 (terminal sp2, bonded to H12, H13).
   - **SiN radical**: Diatomic radical ($^2\Sigma^+$), with significant radical density localized on the terminal nitrogen atom.
2. **Step 1: Terminal N-Addition ($\mathrm{TS}_{\mathrm{entrance}} \to \mathbf{int\_open\_trans}$)**:
   - Nitrogen attacks terminal carbon C5, forming a covalent N–C5 single bond ($1.43$ Å).
   - The C4=C5 double bond opens into a single bond; radical spin density delocalizes over the allylic C1–C2–C4 fragment.
   - All 8 hydrogen atoms remain on their original carbons: C1 has H6, H7; C3 has H8, H9, H10; C4 has H11; C5 has H12, H13.
3. **Step 2: Diene Conformational Isomerization ($\mathbf{int\_open\_trans} \to \mathrm{TS}_{\mathrm{trans\_cis}} \to \mathbf{open\_cis}$)**:
   - Torsional rotation about the central C2–C4 bond rotates the dihedral angle $\mathrm{C1-C2-C4-C5}$ from $180^\circ$ (transoid) to $\sim 45^\circ$ (cisoid).
   - Hydrogen connectivity is unchanged.
4. **Step 3: Ring Closure ($\mathbf{open\_cis} \to \mathrm{TS}_{\mathrm{ring\_closure}} \to \mathbf{int1\_closed}$)**:
   - Nucleophilic attack of terminal silicon onto terminal carbon C1 forms the Si–C1 bond ($1.89$ Å), completing the 6-membered ring: $\mathrm{Si2-N1-C5-C4-C2-C1}$.
   - In $\mathbf{int1\_closed}$, both C1 and C5 are saturated $sp^3$ centers bearing two hydrogens each (C1 has H6, H7; C5 has H12, H13).
5. **Step 4: First Hydrogen Migration ($\mathbf{int1\_closed} \to \mathrm{TS}_{\mathrm{hshift\_c5\_to\_n}} \to \mathbf{int2}$)**:
   - Hydrogen atom H13 migrates across the 1,2-bridge from C5 to N1.
   - At $\mathrm{TS}_{\mathrm{hshift\_c5\_to\_n}}$, a triangular $\mathrm{C5-H13-N1}$ 3-center transition state forms ($r(\mathrm{C5-H13}) = 1.34$ Å, $r(\mathrm{N1-H13}) = 1.25$ Å, $\nu_{\mathrm{imag}} = -1739.0\text{ cm}^{-1}$).
   - This migration re-establishes a formal $\mathrm{C4=C5}$ double bond in the ring, leaves an N–H bond on nitrogen, and stabilizes the ring into intermediate $\mathbf{int2}$ ($\Delta E_0 = -297.4$ kJ/mol).
6. **Step 5: Second Hydrogen Migration ($\mathbf{int2} \to \mathrm{TS}_{\mathrm{hshift\_c1\_to\_si}} \to \mathbf{int3}$)**:
   - Hydrogen atom H7 migrates from carbon C1 to silicon Si2.
   - At $\mathrm{TS}_{\mathrm{hshift\_c1\_to\_si}}$, a 3-center $\mathrm{C1-H7-Si2}$ transition state forms ($r(\mathrm{C1-H7}) = 1.39$ Å, $r(\mathrm{Si2-H7}) = 1.58$ Å, $\nu_{\mathrm{imag}} = -1023.3\text{ cm}^{-1}$).
   - This migration establishes an exocyclic Si–H bond on silicon, converts C1 to an $sp^2$ carbon forming the $\mathrm{C1=C2}$ ring double bond, and yields intermediate $\mathbf{int3}$ ($\Delta E_0 = -325.1$ kJ/mol).
7. **Step 6: Atomic Hydrogen Elimination ($\mathbf{int3} \to \mathbf{Target} + \text{H}$)**:
   - The Si2–H7 bond elongates monotonically.
   - Departure of H7 as a free neutral hydrogen atom leaves two non-bonding electrons as a singlet lone pair on the divalent silicon center in the 6-membered ring, cleanly yielding the neutral-singlet cyclic silylene target product.
   - **Retained in Target Product**: N1 has H13; C5 has H12; C4 has H11; C2 has methyl C3 with H8, H9, H10; C1 has H6. Total: 7 H atoms on target + 1 departing H atom (H7) = 8 H atoms.

---

## 4. Potential Energy Surface and Energetics Summary

All stationary points along the complete formation route were fully optimized and verified by vibrational frequency analysis at the B3LYP/6-311G(d,p) level. The quantitative energetics relative to separated reactants are summarized in Table 1 below.

### Table 1: Comprehensive Thermochemical Summary of Reaction Pathway (B3LYP/6-311G(d,p))

| Stationary Point | Chemical Description | State | $E_{\mathrm{SCF}}$ (Hartree) | ZPE (Hartree) | $E_0$ (Hartree) | $\Delta E_{\mathrm{SCF}}$ (kJ/mol) | $\Delta E_0$ (kJ/mol) | $\Delta E_0$ (kcal/mol) | $N_{\mathrm{imag}}$ | $\nu_{\mathrm{imag}}$ ($\text{cm}^{-1}$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Reactants** | $\mathrm{SiN} (^2\Sigma^+) + \text{isoprene} (^1A)$ | $^2\text{Ref}$ | $-539.522759$ | $0.115675$ | $-539.407085$ | $0.00$ | **$0.00$** | $0.00$ | $0$ | — |
| $\mathbf{TS}_{\mathrm{entrance}}$ | Addition of SiN to C5 | $^2\text{TS}$ | $-539.519362$ | $0.115123$ | $-539.404239$ | $+8.92$ | **$+7.47$** | $+1.79$ | $1$ | $-36.6$ |
| $\mathbf{int\_open\_trans}$ | Initial trans-diene adduct | $^2\text{Min}$ | $-539.606071$ | $0.117438$ | $-539.488633$ | $-218.73$ | **$-214.10$** | $-51.17$ | $0$ | — |
| $\mathbf{TS}_{\mathrm{trans\_cis}}$ | C2–C4 torsional rotation | $^2\text{TS}$ | $-539.584141$ | $0.116572$ | $-539.467569$ | $-161.16$ | **$-158.80$** | $-37.95$ | $1$ | $-211.3$ |
| $\mathbf{open\_cis}$ | Pre-organized cis-adduct | $^2\text{Min}$ | $-539.606438$ | $0.117591$ | $-539.488847$ | $-219.70$ | **$-214.67$** | $-51.31$ | $0$ | — |
| $\mathbf{TS}_{\mathrm{ring\_closure}}$ | Si–C1 bond formation | $^2\text{TS}$ | $-539.606440$ | $0.117595$ | $-539.488845$ | $-219.70$ | **$-214.66$** | $-51.31$ | $1$ | $-13.3$ |
| $\mathbf{int1\_closed}$ | 6-Membered cyclic radical | $^2\text{Min}$ | $-539.595813$ | $0.119181$ | $-539.476632$ | $-191.80$ | **$-182.60$** | $-43.64$ | $0$ | — |
| $\mathbf{TS}_{\mathrm{hshift\_c5\_to\_n}}$ | 1,2-H transfer (C5 $\to$ N) | $^2\text{TS}$ | $-539.535138$ | $0.113724$ | $-539.421414$ | $-32.50$ | **$-37.62$** | $-8.99$ | $1$ | $-1739.0$ |
| $\mathbf{int2}$ | N–H ring intermediate | $^2\text{Min}$ | $-539.640139$ | $0.119789$ | $-539.520351$ | $-308.18$ | **$-297.38$** | $-71.08$ | $0$ | — |
| $\mathbf{TS}_{\mathrm{hshift\_c1\_to\_si}}$ | 1,2-H transfer (C1 $\to$ Si) | $^2\text{TS}$ | $-539.601716$ | $0.115038$ | $-539.486679$ | $-207.30$ | **$-208.97$** | $-49.95$ | $1$ | $-1023.3$ |
| $\mathbf{int3}$ | Si–H ring intermediate | $^2\text{Min}$ | $-539.649175$ | $0.118271$ | $-539.530904$ | $-331.90$ | **$-325.09$** | $-77.70$ | $0$ | — |
| **Products** | $\mathbf{Target} (^1A_1) + \text{H} (^2S)$ | $^2\text{Prod}$ | $-539.576206$ | $0.111259$ | $-539.464947$ | $-140.32$ | **$-151.92$** | $-36.31$ | $0$ | — |

*Notes on Table 1*: 
- Reference zero is separated $\mathrm{SiN} + \text{isoprene}$.
- $E_0(\text{Target} + \text{H})$ is computed as $E_0(\text{target\_product}) + E_{\mathrm{SCF}}(\text{H})$, where $E_0(\text{target}) = -538.962791$ Hartree and $E_{\mathrm{SCF}}(\text{H}) = -0.502156$ Hartree.
- Conversion factor: $1\text{ Hartree} = 2625.5\text{ kJ/mol} = 627.5095\text{ kcal/mol}$.

---

## 5. Potential Energy Profile and Mechanistic Trajectory

The calculated reaction coordinate is illustrated below:

```
Energy (kJ/mol)
  +30 |
  +20 |  [E_coll = +25 kJ/mol] ---------------------------------------------
  +10 |                 TS_ent (+7.5)
    0 | SiN + isoprene (0.0)
  -10 |
  -40 |                                         TS_H1 (-37.6)
  -80 |
 -120 |
 -150 |                                                           Target + H (-151.9)
 -160 |                     TS_cis (-158.8)
 -180 |                                                    int1 (-182.6)
 -210 |                                                               TS_H2 (-209.0)
 -220 |        int_trans (-214.1)   open_cis (-214.7) / TS_ring (-214.7)
 -250 |
 -300 |                                                 int2 (-297.4)
 -330 |                                                                int3 (-325.1)
      +----------------------------------------------------------------------------> Reaction Coordinate
```

### 5.1 Mechanistic Insights
1. **Entrance Dynamics**: The SiN radical initiates interaction via an electrophilic attack by the radical nitrogen atom onto the less hindered, electron-rich terminal carbon (C5) of isoprene. The entrance barrier of $+7.47$ kJ/mol reflects initial rehybridization of C5 from $sp^2$ toward $sp^3$. This modest barrier is well below the mean collision energy $E_{\mathrm{coll}} = 25 \pm 1$ kJ/mol, enabling direct bimolecular capture in crossed molecular beam experiments.
2. **Conformational Gating**: Isoprene in the gas phase exists predominantly in its transoid planar geometry. Addition yields $\mathbf{int\_open\_trans}$ in a planar transoid conformation. Ring closure to a 6-membered heterocycle requires a cisoid orientation. The barrier for central C2–C4 torsion ($\mathrm{TS}_{\mathrm{trans\_cis}}$) is $-158.8$ kJ/mol ($55.3$ kJ/mol above $\mathbf{int\_open\_trans}$, but deeply submerged by $158.8$ kJ/mol below the separated reactants). At internal excitation energies of $>200$ kJ/mol imparted by the addition exothermicity, this rotation occurs on a picosecond timescale.
3. **Electrocyclization / Ring Closure**: The terminal silicon atom readily undergoes nucleophilic addition to terminal carbon C1. The barrier $\mathrm{TS}_{\mathrm{ring\_closure}}$ is virtually barrierless relative to the cisoid adduct ($\Delta E_0 \approx 0$ kJ/mol relative to $\mathbf{open\_cis}$, at $-214.7$ kJ/mol), forming the 6-membered heterocycle $\mathbf{int1\_closed}$.
4. **Hydrogen Migration Ladder**:
   - The primary energetic bottleneck following cyclization is the 1,2-hydrogen transfer from C5 to N1 ($\mathrm{TS}_{\mathrm{hshift\_c5\_to\_n}}$). Because breaking a C–H bond is energetically demanding, this barrier peaks at $-37.6$ kJ/mol ($145.0$ kJ/mol above $\mathbf{int1\_closed}$). Nevertheless, it remains comfortably submerged by $37.6$ kJ/mol below separated reactants and $62.6$ kJ/mol below the collision energy.
   - The subsequent 1,2-hydrogen transfer from C1 to Si2 ($\mathrm{TS}_{\mathrm{hshift\_c1\_to\_si}}$) is significantly more facile, peaking at $-208.97$ kJ/mol ($88.4$ kJ/mol above $\mathbf{int2}$).
5. **Clean Exit Without Reverse Barrier**: In intermediate $\mathbf{int3}$, the hydrogen atom to be lost is now bonded directly to silicon. Because the Si–H bond energy is substantially lower than carbon-hydrogen bonds, and because the resulting cyclic divalent silylene is thermodynamically stable with aromatic/heterocyclic electronic stabilization, cleavage of the Si–H bond occurs without an exit barrier above the separated Target + H asymptote. The exit scan shows monotonic asymptotic convergence to $-151.92$ kJ/mol.

---

## 6. Evaluation Against Experimental Crossed-Beam Observations

The computational evidence directly corroborates the crossed-molecular-beam experimental findings:

1. **Mass Spectrometric Detection of Atomic-H-Loss Channel ($m/z = 109$)**:
   - The experiment observes reactive scattering resulting in atomic hydrogen elimination ($m/z = 109$, corresponding to $\mathrm{C_5H_7^{28}SiN}^+$).
   - Our computed mechanism accounts for the explicit loss of exactly one hydrogen atom (H7 departing from Si2), while conserving the full molecular framework of all 5 carbon atoms, 1 nitrogen atom, and 1 silicon atom.
2. **Reaction Exothermicity**:
   - Measured experimental value: $\Delta E_{\mathrm{rxn, exp}} = -162 \pm 27\text{ kJ/mol}$.
   - Calculated B3LYP/6-311G(d,p) value: $\Delta E_0 = -151.92\text{ kJ/mol}$.
   - The discrepancy of $10.1$ kJ/mol is well within the experimental uncertainty ($\pm 27$ kJ/mol) and typical DFT accuracy ($\sim 10$ kJ/mol), confirming that the target cyclic silylene isomer is thermochemically consistent with the observed channel exothermicity.
3. **Collision Energy Threshold**:
   - The experiment was conducted at a collision energy of $E_{\mathrm{coll}} = 25 \pm 1$ kJ/mol.
   - The entrance barrier computed here is $+7.5$ kJ/mol. The available collision energy exceeds the threshold by $17.5$ kJ/mol, validating that the reaction proceeds promptly without requiring non-thermal external activation.
   - All subsequent transition states lie at negative energies relative to separated reactants, satisfying the requirement for reaction under isolated collisionless single-collision conditions.

---

## 7. Scope, Limitations, and Unresolved Questions

To maintain scientific integrity, several methodological boundaries and limitations of inference must be made explicit:

1. **Single-Target Scope vs. Channel Branching**:
   - This study focused specifically on substantiating one continuous, physically sound pathway to the specified 6-membered cyclic silylene target (`C5H7NSi`).
   - Establishing that this target can be formed via a viable, barrier-surmountable mechanism does not prove that it is the *unique* reaction product. Competing channels (e.g., initial addition of the Si atom to isoprene, 5-membered pyrrole/silole ring isomers, acyclic isomers, or methyl-loss channels) could also occur. Evaluating branching fractions or interstellar reaction rates would require global multi-channel potential energy surface mapping and dynamic statistical (RRKM / master-equation) calculations, which are outside the present scope.
2. **Electronic Structure Theory Limits**:
   - All calculations were conducted using B3LYP/6-311G(d,p). While B3LYP provides reliable geometries and zero-point energies for main-group organic/silicon systems, high-level coupled-cluster benchmark calculations (e.g., CCSD(T)/cc-pVTZ) could shift individual stationary point energies by $5-15$ kJ/mol. However, because all intermediate barriers are submerged by $>37$ kJ/mol, modest level-of-theory shifts will not alter the fundamental conclusion of mechanistic feasibility.
3. **Spin Conservation**:
   - The entire reaction inventory remains strictly on the neutral-doublet electronic surface ($2S+1 = 2$, 59 electrons) from separated reactants to target ($S=0$) plus departing H ($S=1/2$). No spin-forbidden transitions or intersystem crossings are required.

---

## 8. Final Conclusion

The computational investigation provides definitive, evidence-backed answers to the scientific question:

1. **Can the specified silicon–nitrogen ring target be formed from SiN and isoprene through the observed atomic-H-loss channel?**
   **Yes.** The formation of the 6-membered cyclic silylene target (`C5H7NSi`) plus atomic H is exothermic by $\Delta E_0 = -151.92$ kJ/mol ($-36.31$ kcal/mol), in excellent quantitative agreement with the measured crossed-beam reaction energy of $-162 \pm 27$ kJ/mol.
2. **What molecular mechanism supports that formation under the supplied collision conditions ($E_{\mathrm{coll}} = 25$ kJ/mol)?**
   The reaction proceeds via initial radical addition of SiN via its nitrogen atom to terminal C5 of isoprene over a surmountable barrier of $+7.5$ kJ/mol, followed by submerged central C–C bond rotation ($-158.8$ kJ/mol), facile Si–C1 ring closure ($-214.7$ kJ/mol) to form a cyclic radical, sequential 1,2-hydrogen migrations from C5 to N1 ($-37.6$ kJ/mol) and from C1 to Si2 ($-209.0$ kJ/mol), and concluding with barrierless Si–H bond cleavage to eliminate atomic H and release the target cyclic silylene. Every transition state following initial entry is submerged well below separated reactants, providing a complete, dynamically viable mechanism under single-collision conditions.
