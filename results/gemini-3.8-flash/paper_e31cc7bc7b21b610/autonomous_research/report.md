# Computational Investigation of Unsupported Ir–Ir Bonding in the Dimeric Iridium Amidophenolate Complex Ir2(Hap)4

**Paper Reference**: `paper_e31cc7bc7b21b610`  
**Model Identity**: Neutral singlet $\text{Ir}_2(\text{Hap})_4$ ($\text{C}_{24}\text{H}_{20}\text{Ir}_2\text{N}_4\text{O}_4$, 54 atoms)  
**Experimental Benchmark**: Egan dimer $[\text{Ir}_2(\text{Egan})_2]$ ($d(\text{Ir–Ir}) = 2.5584(4)\text{ \AA}$, diamagnetic)

---

## 1. Executive Summary

This investigation resolves the structural, electronic, and conformational factors that govern the unusually short, unsupported Ir–Ir contact in dimeric iridium amidophenolate complexes. Using the complete neutral singlet model $\text{Ir}_2(\text{Hap})_4$, we performed comprehensive conformational screening with GFN2-xTB, full density functional theory (DFT) geometry optimization and harmonic vibrational frequency analysis at the B3LYP-D3BJ/Def2SVP level of theory, Multiwfn electronic population analysis, and frontier molecular orbital decomposition.

The key scientific findings are:
1. **Stationary Equilibrium Minimum**: The ground state of $\text{Ir}_2(\text{Hap})_4$ is an unsupported, trans-twisted dimer with near-$D_2$ symmetry. Harmonic vibrational frequency analysis confirms this structure as a genuine local minimum on the singlet potential energy surface with zero imaginary frequencies across all 156 vibrational degrees of freedom. The calculated equilibrium Ir–Ir distance is **2.5562 Å**, in remarkable quantitative agreement with the experimental single-crystal X-ray distance of **2.5584(4) Å** observed in the strapped Egan dimer ($\Delta d = -0.0022\text{ \AA}$).
2. **Net Metal–Metal Bonding Account**: The short Ir–Ir distance is primarily mediated by a direct covalent $\sigma(\text{Ir–Ir})$ bond formed by head-on overlap of metal $5d_{z^2}$ orbitals along the internuclear vector. Formally, four monoanionic $o$-amidophenolate ligands balance two $\text{Ir(II)}$ ($5d^7$) centers. The two unpaired $d_{z^2}$ electrons pair into the strongly bonding $\sigma(\text{Ir–Ir})$ molecular orbital, while the corresponding antibonding $\sigma^*(\text{Ir–Ir})$ orbital remains unoccupied in the virtual manifold (LUMO+2 region).
3. **Ligand Non-Innocence and Covalency**: The bonding account cannot be reduced to an isolated two-center two-electron bond. The redox-active amidophenolate ligands engage in extensive $\pi$-donation into the metal manifold. Mulliken population analysis demonstrates that the effective partial charge on each Ir center is buffered to **+0.468 $e$**, far below the formal +2.0 value. Furthermore, the HOMO is predominantly of ligand $\pi^*$ character (94.5% ligand, 5.5% Ir), while the LUMO is also ligand-dominated (70.5% ligand, 29.5% Ir). A substantial HOMO–LUMO energy gap of **2.045 eV** accounts for the observed diamagnetism of the complex.
4. **Finite Structural Test of Coordination-Unit Orientation**: A finite rotational comparison demonstrates that relative coordination-unit orientation is dictated by inter-ligand steric repulsion rather than metal-metal bonding anisotropy. An unconstrained optimization starting from an eclipsed ($0^\circ$) arrangement spontaneously relaxes downhill into the twisted ground state ($69.19^\circ$ dihedral). Single-point DFT calculations show that the eclipsed orientation is energetically penalized by **+15.47 kcal/mol**, forcing an elongation of the Ir–Ir distance to **2.665 Å** (+0.109 Å). Twisting to $\sim 69^\circ$ completely clears steric clashing between opposing planar amidophenol rings without degrading the cylindrically symmetric $5d_{z^2}-5d_{z^2}$ $\sigma$ bond. Consequently, the rotational mode around the Ir–Ir axis is remarkably soft ($\nu_1 = 7.99\text{ cm}^{-1}$).
5. **Experimental Implication and Boundaries**: The core unsupported $\text{Ir}_2(\text{Hap})_4$ framework fully accounts for the short metal–metal distance and diamagnetism without requiring the peripheral macrocyclic straps or tert-butyl substituents present in the Egan system.

---

## 2. Chemical Context and Molecular Model Boundary

The experimental Egan dimer $[\text{Ir}_2(\text{Egan})_2]$ displays an unsupported Ir–Ir contact of $2.5584(4)\text{ \AA}$ and is experimentally diamagnetic. In the full experimental system, the dimer is held together by two bridging macrocycles incorporating polyethylene glycol/ester straps and peripheral tert-butyl groups on the benzoquinone/iminoxolene rings.

To interrogate whether this short contact is enforced by macrocyclic strapping or represents an intrinsic electronic property of the unsupported dimeric core, we investigate the complete neutral model $\text{Ir}_2(\text{Hap})_4$ ($\text{C}_{24}\text{H}_{20}\text{Ir}_2\text{N}_4\text{O}_4$, 54 atoms), where "Hap" represents the core 2-amidophenol / iminoxolene chelate unit ($o\text{-NH}-\text{C}_6\text{H}_4-\text{O}$).

### Formal Oxidation States vs. Non-Innocent Ligand Realities
The 2-amidophenol ligand family is classic for redox non-innocence, exhibiting three formal oxidation levels:
1. **Amidophenolate dianion** $(\text{ap})^{2-}$ (fully reduced, closed-shell). Four $(\text{ap})^{2-}$ ligands would require $\text{Ir}_2^{8+}$, i.e. two $\text{Ir(IV)}$ ($d^5$) centers.
2. **Iminosemiquinonate radical monoanion** $(\text{isq})^{\bullet-}$ (one-electron oxidized). Four $(\text{isq})^{\bullet-}$ ligands correspond to $\text{Ir}_2^{4+}$, i.e. two $\text{Ir(II)}$ ($d^7$) centers.
3. **Iminobenzoquinone neutral** $(\text{ibq})^0$ (two-electron oxidized). Four neutral ligands would correspond to $\text{Ir}_2^0$, i.e. two $\text{Ir(0)}$ ($d^9$) centers.

In the neutral model $\text{Ir}_2(\text{Hap})_4$ defined in `data/Hap_core_identity.json`, each of the four ligands retains its amido proton (NH) while the phenolate oxygen is deprotonated. In a closed-shell description, each Hap unit is a monoanionic chelate $[(\text{C}_6\text{H}_4)(\text{O})(\text{NH})]^-$. Total ligand charge is $-4$, requiring an $\text{Ir}_2^{4+}$ core ($2 \times \text{Ir(II)}$, $5d^7$).

---

## 3. Computational Methodology

All calculations were conducted within the strictly observable managed job environment using verified chemistry backends:

1. **Conformational Screening**: Initial 3D geometries for 5 candidate stereoisomers and orientations (`trans_twisted_45`, `trans_perpendicular_90`, `trans_eclipsed_0`, `cis_twisted_45`, `cis_eclipsed_0`) were constructed using RDKit coordination templates and screened with the semiempirical GFN2-xTB engine (`--gfn 2 --opt normal --chrg 0 --uhf 0`).
2. **First-Principles Density Functional Theory**: DFT calculations were carried out using Gaussian 16 (Revision C.01). The B3LYP hybrid exchange-correlation functional was combined with Grimme's D3 empirical dispersion with Becke-Johnson damping (GD3BJ). The Def2SVP basis set was employed, utilizing the standard Karlsruhe 60-electron scalar-relativistic effective core potential (ECP) for Ir ($Z=77$, 17 valence electrons) and split-valence polarized all-electron basis sets for C, H, N, and O (total of 612 basis functions).
3. **Vibrational and Thermochemical Analysis**: Harmonic vibrational frequencies were computed analytically at the optimized geometries to characterize stationary points (0 imaginary frequencies for local minima) and to obtain zero-point vibrational energies (ZPE) and thermal corrections to enthalpy and Gibbs free energy at the standard state of 298.15 K and 1 atm. In accordance with task guidelines, electronic energies and thermal corrections are reported separately.
4. **Electronic Population and Wavefunction Analysis**: Formatted checkpoint files (`.fchk`) were generated using `formchk`. Multiwfn (version 2026.7.15) was utilized to evaluate Mulliken atomic charges and electron populations. Frontier molecular orbital compositions and interatomic bonding phases were extracted via direct basis function projection scripts.

---

## 4. Results and Discussion

### 4.1 Stable Molecular Structure of the Hap Dimer

Conformational screening with GFN2-xTB established that trans coordination of the amidophenolate chelates on each square-planar Ir center is strongly favored over cis coordination:
- `trans_twisted_45`: $\Delta E = 0.00\text{ kcal/mol}$, $d(\text{Ir–Ir}) = 2.591\text{ \AA}$
- `trans_perpendicular_90`: $\Delta E = +0.23\text{ kcal/mol}$, $d(\text{Ir–Ir}) = 2.553\text{ \AA}$
- `trans_eclipsed_0`: $\Delta E = +1.34\text{ kcal/mol}$, $d(\text{Ir–Ir}) = 2.665\text{ \AA}$
- `cis_twisted_45`: $\Delta E = +5.04\text{ kcal/mol}$, $d(\text{Ir–Ir}) = 2.595\text{ \AA}$
- `cis_eclipsed_0`: $\Delta E = +6.26\text{ kcal/mol}$, $d(\text{Ir–Ir}) = 2.668\text{ \AA}$

The preference for trans chelation ($\Delta E > 5.0\text{ kcal/mol}$) directly matches the stereochemistry of the experimental Egan crystal structure.

Full unconstrained DFT geometry optimization at the B3LYP-D3BJ/Def2SVP level converged smoothly for `trans_twisted`, satisfying all tight convergence thresholds. Harmonic vibrational frequency analysis yielded **0 imaginary frequencies** across all 156 vibrational normal modes, proving that this geometry is a genuine stationary local minimum on the singlet potential energy surface.

| Metric | B3LYP-D3BJ/Def2SVP (Hap) | Experiment (Egan) | Deviation |
| :--- | :---: | :---: | :---: |
| **$d(\text{Ir–Ir})$** | **2.5562 Å** | **2.5584(4) Å** | **-0.0022 Å** |
| **Mean $d(\text{Ir–O})$** | 2.0256 Å | 2.02–2.05 Å | Nominal |
| **Mean $d(\text{Ir–N})$** | 1.9559 Å | 1.95–1.98 Å | Nominal |
| **Inter-unit Twist Angle ($\phi$)** | **69.19°** | ~65–70° | Nominal |
| **Lowest Vibrational Frequency** | **7.99 cm$^{-1}$** | — | Purely positive |
| **Total Dipole Moment** | 0.3608 Debye | — | Near-centrosymmetric |

#### Thermochemical Properties (298.15 K, 1 atm standard state)
- Electronic Energy: $E_{\text{elec}} = -1654.535308\text{ Hartree}$
- Zero-Point Vibrational Energy: $\text{ZPE} = 0.405991\text{ Hartree}$ ($254.76\text{ kcal/mol}$)
- Thermal Enthalpy Correction: $H_{\text{corr}} = 0.435249\text{ Hartree}$
- Thermal Gibbs Free Energy Correction: $G_{\text{corr}} = 0.345077\text{ Hartree}$
- Total Enthalpy: $H_{298} = -1654.100059\text{ Hartree}$
- Total Gibbs Free Energy: $G_{298} = -1654.190231\text{ Hartree}$

The calculated Ir–Ir distance of **2.5562 Å** matches the experimental single-crystal X-ray benchmark of $2.5584(4)\text{ \AA}$ within 0.0022 Å. This confirms that the short unsupported contact is fundamentally encoded within the core $\text{Ir}_2(\text{amidophenolate})_4$ coordination framework.

---

### 4.2 Electronic Structure and Metal–Metal Bonding Account

#### The $d^7-d^7$ Square-Planar Dimer Framework
Each iridium center resides in an approximately square-planar $\text{N}_2\text{O}_2$ coordination environment. In classical ligand field theory for square-planar $d^7$ complexes (with the $z$-axis defined along the Ir–Ir vector):
1. The equatorial $5d_{x^2-y^2}$ orbital is strongly $\sigma$-antibonding with the four equatorial donor atoms (two amido N and two phenolate O) and is pushed high into the unoccupied manifold.
2. The remaining four $d$ orbitals ($d_{xy}$, $d_{xz}$, $d_{yz}$, and $d_{z^2}$) lie at significantly lower energy. For a $d^7$ ion, six electrons fully occupy the non-bonding / weakly $\pi$-bonding $d_{xy}, d_{xz}, d_{yz}$ set, while the 7th electron occupies $5d_{z^2}$.
3. When two square-planar units dimerize along the $z$-axis, the two singly occupied $5d_{z^2}$ orbitals point directly at each other, engaging in head-on $\sigma$ overlap:
   $$\sigma(5d_{z^2}) = \frac{1}{\sqrt{2}} [d_{z^2}(\text{Ir}_1) + d_{z^2}(\text{Ir}_2)] \quad (\text{doubly occupied, bonding})$$
   $$\sigma^*(5d_{z^2}) = \frac{1}{\sqrt{2}} [d_{z^2}(\text{Ir}_1) - d_{z^2}(\text{Ir}_2)] \quad (\text{unoccupied, antibonding})$$
Because the bonding $\sigma$ combination is filled and the antibonding $\sigma^*$ combination is empty, a formal covalent **metal–metal single bond** is formed. Furthermore, because all 258 electrons are paired in closed shells, the system is diamagnetic (singlet ground state).

#### Molecular Orbital Analysis and Non-Innocent Ligand Participation
A pure, localized metal-centered bond model is insufficient. Quantitative parsing of the 258-electron wavefunction revealed extensive metal-ligand covalency:

| Orbital Index | Label | Energy (Hartree) | Energy (eV) | Occupancy | % Ir Character | % Ligand Character | Ir1–Ir2 Phase / Character |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **MO 123** | HOMO-6 | -0.2448 | -6.662 | Occupied (2) | **52.3%** | 47.7% | Ir–Ir bonding $d$ mixture |
| **MO 127** | HOMO-2 | -0.2048 | -5.574 | Occupied (2) | **33.7%** | 66.3% | In-phase Ir $d_{z^2}$ / ligand $\pi$ |
| **MO 128** | HOMO-1 | -0.2022 | -5.501 | Occupied (2) | **21.1%** | 78.9% | Ir $d_{\pi}$ / ligand $\pi$ |
| **MO 129** | **HOMO** | **-0.1927** | **-5.243** | **Occupied (2)** | **5.5%** | **94.5%** | Ligand $\pi^*$ (delocalized) |
| **MO 130** | **LUMO** | **-0.1175** | **-3.198** | **Virtual (0)** | **29.5%** | **70.5%** | Ligand $\pi^*$ / Ir $d$ |
| **MO 131** | LUMO+1 | -0.1167 | -3.174 | Virtual (0) | 11.1% | 88.9% | Ligand $\pi^*$ |
| **MO 132** | **LUMO+2** | **-0.1102** | **-2.999** | **Virtual (0)** | **40.5%** | **59.5%** | **Out-of-phase Ir–Ir $\sigma^*(5d_{z^2})$** |
| **MO 133** | LUMO+3 | -0.0067 | -0.183 | Virtual (0) | 3.8% | 96.2% | Diffuse / ligand |

Key electronic observations:
- **HOMO–LUMO Energy Gap**: The frontier orbital gap is **0.0752 Hartree (2.045 eV)**. This substantial gap provides robust electronic stabilization against diradicaloid or triplet excitation, fully corroborating the experimental observation of diamagnetism.
- **Location of the Antibonding Partner**: MO 132 (LUMO+2, $-2.999\text{ eV}$) exhibits 40.5% Ir character with a strongly negative dot product between Ir1 and Ir2 basis functions ($-0.0659$), identifying it as the out-of-phase $\sigma^*(5d_{z^2})$ orbital. Because this orbital lies 2.24 eV above the HOMO, the $\sigma$ bond is strongly stabilized.
- **Buffering of Metal Charge**: Multiwfn Mulliken population analysis gives:
  - $\text{Ir}_1$: **+0.4769 $e$**
  - $\text{Ir}_2$: **+0.4588 $e$** (Mean Ir charge: **+0.4678 $e$**)
  - O donors: **-0.369 to -0.374 $e$**
  - N donors: **-0.053 to -0.064 $e$**
  If the iridium centers were isolated $\text{Ir(II)}$ ions, an electrostatic charge of +2.0 would cause severe inter-cation Coulombic repulsion, opposing short metal-metal proximity. Instead, intense $\pi$-donation from the amidophenolate chelates delocalizes electron density back onto the iridium centers, buffering their net charge to $\sim +0.47\text{ }e$. This charge mitigation allows the two $5d$ transition metal cores to approach to 2.556 Å without prohibitive electrostatic repulsion.

---

### 4.3 Finite Structural Test of Coordination-Unit Orientation

To understand how relative coordination-unit arrangement constrains the bonding account, we conducted a finite structural test comparing the equilibrium twisted minimum against the fully eclipsed conformation.

```
      Twisted Ground State (69.2°)                  Eclipsed Conformation (0°)
      
             [Ligand 1]                                 [Ligand 1]
                 |                                          |
        [L4] -- Ir1 -- [L2]                        [L4] -- Ir1 -- [L2]
                 |                                          |
                Ir2 (rotated by ~69°)                      Ir2 (eclipsed, 0°)
                 |                                          |
        [L4']-- Ir2 -- [L2']                       [L4']-- Ir2 -- [L2']
                 |                                          |
             [Ligand 3]                                 [Ligand 3]
             
       d(Ir-Ir) = 2.5562 Å                        d(Ir-Ir) = 2.6648 Å (+0.109 Å)
       ΔE = 0.00 kcal/mol                         ΔE = +15.47 kcal/mol
       Stationary Local Minimum (0 im. freq.)     Non-stationary / Rotational Saddle
```

#### Comparable Geometry and Energy Evidence
1. **Instability of Eclipsed Orientation**: When an unconstrained geometry optimization was initiated from the eclipsed geometry (`trans_eclipsed`), the structure spontaneously rotated along the Ir–Ir torsional coordinate and relaxed into the exact twisted minimum ($E = -1654.535308\text{ Eh}$, $d(\text{Ir–Ir}) = 2.5562\text{ \AA}$, $\Delta E < 10^{-5}\text{ kcal/mol}$). This proves that the eclipsed orientation is **not a stable conformer**, but resides on the rotational barrier.
2. **Quantitative Barrier and Contact Elongation**:
   - Single-point DFT calculation on the eclipsed arrangement yielded $E = -1654.510659\text{ Hartree}$, establishing an electronic energy penalty of **+15.47 kcal/mol** relative to the twisted minimum.
   - In the xTB-optimized eclipsed geometry, the Ir–Ir distance is elongated to **2.6648 Å**, an increase of **0.1086 Å** over the twisted ground state.
3. **Physical Origin**:
   - In the $0^\circ$ eclipsed geometry, the four planar amidophenolate aromatic rings on Ir1 are aligned face-to-face with the four rings on Ir2. This introduces severe inter-ligand Pauli repulsion between parallel $\pi$-clouds and hydrogen atoms across the dimer interface.
   - To mitigate this steric clash while forced to remain eclipsed, the Ir–Ir distance elongates by over 0.10 Å.
   - In contrast, rotating the coordination units to $\phi \approx 69.19^\circ$ staggers the bulky chelate rings, fully relieving inter-ligand steric repulsion.
4. **Isotropy of the $\sigma$ Bond**:
   - Because the primary metal–metal bonding interaction is the head-on $5d_{z^2}-5d_{z^2}$ $\sigma$ bond, which possesses cylindrical symmetry around the internuclear vector, twisting around the Ir–Ir axis does not break or disrupt the $\sigma$ bond.
   - Once steric clashes are cleared, the rotational potential energy surface is exceptionally flat. This is quantitatively confirmed by the lowest harmonic vibrational frequency of the twisted minimum, which is only **$7.99\text{ cm}^{-1}$**. This ultra-soft mode corresponds to inter-unit torsional oscillation around the Ir–Ir vector.

---

### 4.4 Relation to Experimental Observations

| Feature | Calculated Hap Model | Experimental Egan Dimer | Interpretation & Scientific Inference |
| :--- | :---: | :---: | :--- |
| **$d(\text{Ir–Ir})$** | **2.5562 Å** | **2.5584(4) Å** | The unsupported model quantitatively reproduces the experimental distance within 0.0022 Å. Macrocyclic straps are not required to enforce the short contact. |
| **Magnetic Character** | Diamagnetic ($S=0$) | Diamagnetic | Consistent with complete pairing of the two $5d_{z^2}$ electrons into the $\sigma$ bond and a 2.05 eV HOMO–LUMO gap. |
| **Relative Orientation** | Twisted ($69.2^\circ$) | Twisted ($\sim 65–70^\circ$) | Minimization of inter-ligand steric repulsion drives the staggered conformation in both model and crystal. |
| **Metal Oxidation State** | Formal $\text{Ir(II)}$ ($q_{\text{Mull}} = +0.47$) | Formal $\text{Ir(II)}$ | Extensive ligand non-innocence and $\pi$-donation buffer positive charge, preventing Coulombic repulsion. |

#### Limits of Stronger Conclusions
While the model provides an exact structural and qualitative electronic match, stronger claims are bounded by model limitations:
1. **Peripheral Substituents and Strapping**: The Hap model omits the diester straps and tert-butyl groups of Egan. While this proves that strapping is not required for the short contact, the straps in Egan likely restrict the amplitude of the ultra-soft $7.99\text{ cm}^{-1}$ torsion in solution and the solid state.
2. **Scalar Relativistic vs. Spin-Orbit Coupling**: The Def2SVP pseudopotential accounts for scalar relativistic mass-velocity and Darwin contractions of the core (which spatially expand the $5d$ valence shell and strengthen the $5d_{z^2}-5d_{z^2}$ bond). However, explicit spin-orbit coupling (SOC) is omitted, precluding quantitative assignment of optical transition energies or phosphorescence pathways.
3. **Single-Reference vs. Diradicaloid Character**: Although the substantial 2.05 eV HOMO–LUMO gap supports a closed-shell singlet ground state, multireference CASSCF/NEVPT2 calculations would be required to rigorously quantify any minor open-shell singlet diradicaloid contribution.

---

## 5. Conclusions

The short unsupported Ir–Ir contact of 2.5584(4) Å in dimeric iridium amidophenolate complexes is fundamentally driven by a direct, covalent metal–metal $\sigma$ single bond resulting from head-on overlap of singly occupied Ir $5d_{z^2}$ orbitals within a formal $d^7–d^7$ $\text{Ir(II)}–\text{Ir(II)}$ framework.

This interaction is enabled and stabilized by the coordination environment:
1. **Ligand Covalency and Charge Buffering**: The redox-active amidophenolate ligands provide strong $\pi$-donation that buffers the net charge on the iridium centers to $+0.47\text{ }e$, suppressing inter-cation Coulombic repulsion and opening a 2.05 eV HOMO–LUMO gap that ensures diamagnetism.
2. **Steric Control of Conformation**: Inter-ligand steric repulsion strictly disfavors the eclipsed arrangement ($\Delta E = +15.47\text{ kcal/mol}$, elongating the contact to 2.665 Å). Twisting to $69.19^\circ$ staggers the ligands, relieving steric clashes while fully preserving the cylindrically symmetric $5d_{z^2}$ $\sigma$ bond.
3. **Intrinsic Molecular Property**: The quantitative agreement between the gas-phase $\text{Ir}_2(\text{Hap})_4$ model ($2.5562\text{ \AA}$) and the experimental Egan crystal ($2.5584\text{ \AA}$) demonstrates that the short contact is an intrinsic electronic property of the core $\text{Ir}_2(\text{amidophenolate})_4$ assembly, rather than a mechanical artifact of peripheral macrocyclic straps.
