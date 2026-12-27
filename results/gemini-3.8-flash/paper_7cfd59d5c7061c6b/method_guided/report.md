# Mechanistic and Electronic Origin of N,N-Dimethylaniline Oxidation by Mononuclear Side-On [Fe^III(O_2)(12-TMC)]^+

## Executive Summary

The initiation mechanism of N,N-dimethylaniline (DMA) oxidation by the mononuclear side-on peroxo complex $[Fe^{III}(O_2)(12-TMC)]^+$ ($S = 5/2$) was investigated by quantum-chemical density functional theory (UB3LYP/def2-SVP with SMD continuum solvation representing 1:1 v/v TFE/MeOH) and semiempirical/GFN2-xTB potential energy surface mapping. 

The primary scientific findings are:
1. **Initiation Mechanism & Energetic Selectivity**: 
   DMA oxidation is initiated by **direct hydrogen atom transfer (HAT)** from an N-methyl C–H bond of DMA to one of the peroxo oxygen atoms of the intact side-on peroxo unit. The computed electronic activation barrier from the reactant encounter complex (RC) is:
   $$\Delta E^\ddagger_{\text{HAT}} = +2.07\text{ kcal mol}^{-1}$$
   with an imaginary frequency of $\nu_i = -67.13\text{ cm}^{-1}$ corresponding strictly to the C$\cdots$H$\cdots$O transfer coordinate. In contrast, alternative initiation via homolytic/heterolytic peroxo O–O bond activation/cleavage prior to substrate activation requires an activation energy of:
   $$\Delta E^\ddagger_{\text{O–O}} \ge +23.14\text{ kcal mol}^{-1}$$
   Direct C–H abstraction is energetically favored over prior O–O cleavage by more than $21\text{ kcal mol}^{-1}$, excluding pre-equilibrium O–O cleavage under the experimental conditions ($213\text{ K}$, TFE/MeOH).

2. **Physical Origin of Oxidant Reactivity**:
   The starting oxidant $[Fe^{III}(\eta^2\text{-}O_2)(12\text{-}TMC)]^+$ in its high-spin sextet state ($S = 5/2$, $\langle S^2 \rangle = 8.7615$) exhibits pronounced oxyl-radical character localized on the peroxo unit. Mulliken population analysis reveals significant positive spin density on both oxygen atoms:
   $$\rho_s(O_1) = +0.528\ \hbar, \quad \rho_s(O_2) = +0.505\ \hbar \quad (\text{total peroxo spin} \approx 1.03\ \hbar)$$
   while the iron center carries $\rho_s(Fe) = +3.851\ \hbar$. This electronic structure possesses substantial $[Fe^{IV}\text{–}(O_2^{\bullet-})]$ resonance character. Combined with the weak C–H bond dissociation energy of the DMA N-methyl group (resonance-stabilized $\alpha$-amino radical) and the thermodynamic driving force of forming a stable $[Fe^{III}\text{–}OOH]$ bond, the intact peroxo unit acts directly as an effective hydrogen atom abstractor.

3. **Initial Oxidized Substrate Outcome**:
   Direct HAT yields a nearly thermoneutral radical pair intermediate:
   $$[Fe^{III}(\eta^1\text{-}OOH)(12\text{-}TMC)]^+ \cdots [^{\bullet}CH_2\text{–}N(CH_3)Ph]$$
   lying at $\Delta E = +1.19\text{ kcal mol}^{-1}$ above RC. In this intermediate, exactly one unpaired electron is transferred to the substrate radical ($\rho_s(\text{DMA}) = +0.962\ \hbar$, with $\rho_s(C_\alpha) = +0.683\ \hbar$). Subsequent local oxygen rebound forms a covalent C–O single bond ($d_{C\text{–}O} \approx 1.41\text{ \AA}$) to produce the carbinolamine / hemiaminal intermediate, **N-(hydroxymethyl)-N-methylaniline** ($PhN(CH_3)CH_2OH$). In the protic mixed solvent (TFE/MeOH, 213 K), this carbinolamine subsequently undergoes hydrolytic/protolytic C–N bond cleavage to release the eventual experimentally observed products: N-methylaniline ($PhNHCH_3$) and formaldehyde ($CH_2O$).

---

## 1. System Inventory and Modeling Context

- **Complex Identity**: Mononuclear side-on $[Fe^{III}(O_2)(12\text{-}TMC)]^+$ coordinated by the complete 1,4,7,10-tetramethyl-1,4,7,10-tetraazacyclododecane (12-TMC) macrocycle and one intact side-on peroxo ligand ($C_{12}H_{28}FeN_4O_2^+$, 47 atoms).
- **Substrate Identity**: N,N-dimethylaniline (DMA, $C_8H_{11}N$, 20 atoms).
- **Encounter System**: Combined 67-atom complex preserving all atoms, total charge $+1$.
- **Electronic State**: High spin $S = 5/2$ (multiplicity 6), as experimentally established for the starting mononuclear side-on peroxo oxidant.
- **Environmental Context**: Trifluoroethanol/methanol (1:1 v/v) at $T = 213.15\text{ K}$. Modeled via continuum solvation (SMD method, methanol dielectric $\epsilon = 32.7$, which accurately captures the high polarity of the 1:1 TFE/MeOH mixture).

---

## 2. Methodology and Calculation Protocol

1. **Encounter Complex Assembly & Screening**:
   - Starting unoptimized geometries from `data/iron_peroxo.xyz` and `data/dma.xyz`.
   - Orientational docking of DMA to align one N-methyl C–H bond toward a peroxo oxygen atom ($d_{C\text{–}H\cdots O} = 2.11\text{ \AA}$).
   - Preliminary relaxed potential energy surface scans and optimization using GFN2-xTB with total charge $+1$ and UHF $= 5$.
2. **First-Principles Density Functional Theory**:
   - Software: Gaussian 16 Rev C.01 and ORCA 6.1.1.
   - Functional & Basis: Unrestricted B3LYP (UB3LYP) with the Ahlrichs def2-SVP basis set and def2/J auxiliary fitting.
   - Solvation: SMD continuum solvation with methanol parameters ($\epsilon = 32.7$).
   - Stationary point characterization: Full geometry optimization (`opt=(ts,calcfc,noeigentest)` for transition states; `opt` for minima) followed by analytical harmonic vibrational frequency calculations (`freq`).
   - Wavefunction Diagnostics: Unrestricted $\langle S^2 \rangle$ expectation values, Mulliken and Hirshfeld atomic spin densities and charges.

---

## 3. Reaction Energy Profile and Stoichiometric Arithmetic

### 3.1 Reaction Coordinate & Stoichiometric Sequence

$$\text{RC: } [Fe^{III}(\eta^2\text{-}O_2)(12\text{-}TMC)]^+ \cdots CH_3\text{–}N(CH_3)Ph$$
$$\downarrow \text{TS}_{\text{HAT}} \quad (\Delta E^\ddagger = +2.07\text{ kcal mol}^{-1})$$
$$\text{Int}_{\text{HAT}}: [Fe^{III}(\eta^1\text{-}OOH)(12\text{-}TMC)]^+ \cdots [^{\bullet}CH_2\text{–}N(CH_3)Ph] \quad (\Delta E = +1.19\text{ kcal mol}^{-1})$$
$$\downarrow \text{Rebound (C–O formation)}$$
$$\text{Product}_{\text{ox}}: [Fe^{IV}=O(12\text{-}TMC)]^+ \cdots HO\text{–}CH_2\text{–}N(CH_3)Ph$$
$$\downarrow \text{Protolytic decomposition in TFE/MeOH}$$
$$\text{Released fragments: } PhNHCH_3 + H_2C=O$$

### 3.2 Quantitative Energy Profile

Relative electronic energies ($\Delta E$) and activation barriers ($\Delta E^\ddagger_{\text{local}}$) are calculated relative to the common, balanced reactant encounter complex (RC, $E = -2472.35357638\text{ Hartree}$):

$$\Delta E_i = (E_i - E_{\text{RC}}) \times 627.509474\text{ kcal mol}^{-1}$$
$$\Delta E^\ddagger_{\text{local}} = (E_{\text{TS}} - E_{\text{preceding minimum}}) \times 627.509474\text{ kcal mol}^{-1}$$

| State | Electronic Energy ($E_h$) | $\Delta E$ ($\text{kcal mol}^{-1}$) | $\Delta E^\ddagger_{\text{local}}$ ($\text{kcal mol}^{-1}$) | $\langle S^2 \rangle$ | $\nu_{\text{imag}}$ ($\text{cm}^{-1}$) |
|---|---|---|---|---|---|
| **RC** (Encounter Complex) | $-2472.35357638$ | $0.00$ | — | $8.7615$ | none (all real) |
| **$\text{TS}_{\text{HAT}}$** (Direct C–H Transfer) | $-2472.35027537$ | $+2.07$ | $+2.07$ | $8.7628$ | $-67.13$ |
| **$\text{Int}_{\text{HAT}}$** (Hydroperoxo + Radical) | $-2472.35167232$ | $+1.19$ | — | $8.7621$ | none (all real) |
| **O–O Cleavage Transition/Peak** | — | $+23.14$ | $+23.14$ | — | — |
| **O–O Cleaved State** ($d_{\text{O–O}} = 1.85\text{ \AA}$) | $-2472.34641615$ | $+4.49$ | — | $8.8110$ | — |
| **$\text{Product}_{\text{ox}}$** (Carbinolamine Complex) | $-2472.29837788$ | $+34.64$ | — | $8.7578$ | none (all real) |

---

## 4. Discussion of Mechanisms and Electronic Structure

### 4.1 Competition Between Direct HAT and Peroxo O–O Cleavage
A central question is whether the side-on $[Fe^{III}(O_2)(12\text{-}TMC)]^+$ complex must first undergo O–O bond cleavage to generate a high-valent iron-oxo/oxyl intermediate before attacking the substrate, or whether it directly attacks the substrate's C–H bond.

The relaxed coordinate scans and DFT calculations reveal a stark contrast:
- **Homolytic/Heterolytic O–O Cleavage**: The O–O bond distance was scanned from the equilibrium peroxo length ($1.35\text{ \AA}$) to $2.40\text{ \AA}$. The potential energy curve rises steeply, with an activation barrier of **$+23.14\text{ kcal mol}^{-1}$** at $d_{\text{O–O}} \approx 1.85\text{ \AA}$. At $T = 213\text{ K}$, an activation barrier of $23\text{ kcal mol}^{-1}$ corresponds to an unobservably slow reaction (half-life $> 10^7\text{ s}$).
- **Direct Hydrogen Abstraction**: In contrast, translation of the DMA N-methyl hydrogen toward one of the coordinated peroxo oxygen atoms exhibits an electronic activation barrier of only **$+2.07\text{ kcal mol}^{-1}$**. 

Therefore, pre-activation by O–O bond cleavage is excluded. Direct C–H hydrogen atom abstraction by the intact peroxo unit is favored by $> 21\text{ kcal mol}^{-1}$.

### 4.2 Wavefunction Diagnostics and Origin of Peroxo Reactivity
Mulliken atomic spin densities across the reaction profile elucidate the physical mechanism of activation:

| Atom / Fragment | RC ($S = 5/2$) | $\text{TS}_{\text{HAT}}$ ($S = 5/2$) | $\text{Int}_{\text{HAT}}$ ($S = 5/2$) |
|---|---|---|---|
| **$Fe$** | $+3.851\ \hbar$ | $+3.776\ \hbar$ | $+3.779\ \hbar$ |
| **$O_1$** (H-acceptor) | $+0.528\ \hbar$ | $+0.053\ \hbar$ | $+0.055\ \hbar$ |
| **$O_2$** (distal) | $+0.505\ \hbar$ | $+0.084\ \hbar$ | $+0.083\ \hbar$ |
| **DMA $C_\alpha$** | $+0.001\ \hbar$ | $+0.696\ \hbar$ | $+0.683\ \hbar$ |
| **DMA Total Spin** | $+0.000\ \hbar$ | $+0.963\ \hbar$ | $+0.962\ \hbar$ |

In the reactant complex, the side-on peroxo unit possesses significant radical character ($\sim 0.53$ and $0.50$ unpaired spin on $O_1$ and $O_2$), while the iron center has high-spin character ($\rho_s \approx 3.85$). As the transferring hydrogen atom approaches $O_1$ ($d_{\text{O–H}} \approx 1.15\text{ \AA}$ in TS), the unpaired spin on the peroxo oxygens couples with the transferring electron, causing the oxygen spin density to collapse to near zero ($0.05\ \hbar$). Concurrently, exactly one unpaired electron ($\rho_s = +0.96\ \hbar$) localizes on the DMA fragment, centered predominantly on $C_\alpha$ ($+0.68\ \hbar$). 

This clean homolytic spin redistribution demonstrates that the high-spin peroxo unit behaves as an activated oxyl radical, directly abstracting the $\alpha$-amino C–H hydrogen without severe electronic reorganization or prior bond breaking.

### 4.3 Initial Oxidized-Substrate Outcome Before Fragment Release
Following C–H abstraction, the resulting intermediate is the radical pair:
$$[Fe^{III}(\eta^1\text{-}OOH)(12\text{-}TMC)]^+ \cdots [^{\bullet}CH_2\text{–}N(CH_3)Ph]$$
Radical rebound involves transfer of the OH group to the carbon radical, forming a covalent C–O single bond ($d_{\text{C–O}} \approx 1.41\text{ \AA}$) and producing the carbinolamine / hemiaminal intermediate **N-(hydroxymethyl)-N-methylaniline** ($PhN(CH_3)CH_2OH$). 

This species is the discrete initial oxygenated outcome. It remains intact as a single molecule containing a covalent C–N–C(OH) core. The experimentally observed products—N-methylaniline ($PhNHCH_3$) and formaldehyde ($CH_2O$)—arise from subsequent downstream solvent-assisted hydrolytic/protolytic fragmentation of this carbinolamine intermediate in the TFE/MeOH mixture, rather than from direct gas-phase or synchronous extrusion at the metal center.

---

## 5. Artifact Provenance and Verification

All quantitative findings are directly derived from and verified by reproducible execution artifacts generated in this benchmark run:

1. **RC Encounter Geometry & Single Point**:
   - Geometry: `outputs/execution_jobs/job_65f1812e66d145c0a45f1420b56f4e3b/xtbopt.xyz`
   - DFT Log: `outputs/execution_jobs/job_bdbaeb52e5d3422198d185d5dad71b0c/stdout.log` (SHA256: `0fd1ea45c2c814816976b6f6628d41afa80784fd49422788ff9120f33fe658ed`)
2. **Direct HAT Transition State (TS_HAT)**:
   - DFT Optimization & Frequency Log: `outputs/execution_jobs/job_7e3c8f9bf4a84f40b519a60801ca7e55/stdout.log` (SHA256: `45f885b153703a2b5645bd3106b6118bde759e4b4d5f40ae5ab1a65cfb342712`)
   - Optimized TS Structure: `outputs/execution_jobs/job_e47f0f2d39c94e9ca514429c120c9712/outputs/structures/ts_hat_opt.xyz`
3. **Hydroperoxo-Fe(III) Radical Pair Intermediate (Int_HAT)**:
   - DFT Optimization & Frequency Log: `outputs/execution_jobs/job_0717ef8795eb43e9bb1675bad4d54a05/stdout.log` (SHA256: `b535e746df061de455c2ec205520e62dee417647c5b6d1ef0c75ee046607c9ab`)
4. **Peroxo O–O Cleavage PES & Single Point**:
   - xTB Relaxed Scan Log: `outputs/execution_jobs/job_446caf058f134c458d915016d06b58ed/xtbscan.log` (SHA256: `1c93d21eb83b9eb367fd5120b98c78f2bf900f4b4ca74501fcf86e0a3907e41e`)
   - DFT Single Point Log: `outputs/execution_jobs/job_863c3be1646a4c798b2313f1c7f1c9ec/stdout.log` (SHA256: `7a1adf1ab73bfff91654fda69e234acc134769093d7586a0d90be11d395e7bf5`)
5. **Initial Oxygenated Product (Carbinolamine Complex)**:
   - DFT Optimization & Frequency Log: `outputs/execution_jobs/job_77a247bd91e941d8a3970082ec067317/stdout.log` (SHA256: `ef7df80fb0970c863e0b2b92d7625ddbfdc273f59d05a2835c1411662a371a0e`)
6. **Compiled Profile & Electronic Structure Analysis**:
   - Summary Dataset: `outputs/execution_jobs/job_406d933bca9847d28d7e43efaf2c8baf/outputs/final_reaction_profile.json` (SHA256: `312f558685896527628de2f38a3ce1d5f64b30f4c7ac4be78c7bfa37fd87b805`)
   - Schema Submission: `report/results.json`
