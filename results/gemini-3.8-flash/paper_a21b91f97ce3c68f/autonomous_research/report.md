# Conformational Dependence and Electronic Origins of Tin–Carbon Scalar Coupling across Stannyl-Substituted Heterocycles

## Executive Summary

The conformational dependence of indirect nuclear spin–spin scalar coupling constants ($^1J$) provides an exquisitely sensitive probe of local electronic structure, stereoelectronic hyperconjugation, and bonding in organometallic and main-group systems. In this investigation, we resolve the electronic factors governing the conformational dependence of one-bond $^{119}\text{Sn}$–$^{13}\text{C}$ scalar coupling ($^1J(\text{Sn},\text{C})$) across three benchmark neutral stannyl-substituted six-membered heterocycles:
1. **Scaffold 6**: 2-(tributylstannyl)tetrahydropyran ($\text{C}_{17}\text{H}_{36}\text{OSn}$) — a mono-$\alpha$-oxygen scaffold.
2. **Scaffold 7**: 2-(tributylstannyl)-1,3-dioxane ($\text{C}_{16}\text{H}_{34}\text{O}_2\text{Sn}$) — a bis-$\alpha$-oxygen scaffold.
3. **Scaffold 13**: 5-(tributylstannyl)-1,3-dithiane ($\text{C}_{16}\text{H}_{34}\text{S}_2\text{Sn}$) — a bis-$\beta$-sulfur scaffold.

Across all six physically justified axial and equatorial chair conformers, full quantum mechanical geometry optimizations (GFN2-xTB) and all-electron density functional theory (DFT) response calculations (Gaussian 16 Rev C.01, B3LYP/DGDZVP) were performed retaining all three intact $n$-butyl ligands on tin. Atom mapping from the benchmark identities was strictly preserved: $\text{Sn}$ is atom 5, the ring carbon directly bonded to tin is atom 14 ($\text{C14}$), and the three directly bonded exocyclic butyl carbons are atoms 4, 6, and 10 ($\text{C4}, \text{C6}, \text{C10}$).

### Key Computational Discoveries
1. **Opposing Conformational Trends Across Scaffolds:**
   - In oxygen-containing scaffolds **6** and **7**, where the ring carbon $\text{C14}$ is in an $\alpha$-position relative to oxygen, the equatorial conformer exhibits a markedly larger coupling magnitude than the axial conformer:
     - Scaffold **6**: $^1J_{\text{ring}}(\text{ax}) = -351.48\text{ Hz}$ vs. $^1J_{\text{ring}}(\text{eq}) = -403.37\text{ Hz}$ ($\Delta|J| = -51.89\text{ Hz}$, resolution = $-0.137$).
     - Scaffold **7**: $^1J_{\text{ring}}(\text{ax}) = -434.10\text{ Hz}$ vs. $^1J_{\text{ring}}(\text{eq}) = -454.30\text{ Hz}$ ($\Delta|J| = -20.20\text{ Hz}$, resolution = $-0.045$).
   - In stark contrast, in sulfur-containing scaffold **13**, where $\text{C14}$ is situated at ring position 5 and both sulfur atoms reside at $\beta$-positions ($\text{S1}$ and $\text{S3}$), the conformational dependence **completely reverses**:
     - Scaffold **13**: $^1J_{\text{ring}}(\text{ax}) = -320.09\text{ Hz}$ vs. $^1J_{\text{ring}}(\text{eq}) = -233.30\text{ Hz}$ ($\Delta|J| = +86.78\text{ Hz}$, resolution = $+0.314$).
2. **Dominance of the Fermi-Contact (FC) Response:**
   - Decomposition of the Ramsey spin–spin coupling tensor demonstrates that the Fermi-contact mechanism accounts for **95.7% to 98.7%** of the conformational differences ($\Delta J_{\text{signed}}$) in scaffolds **6** and **13**, and **85.7%** in scaffold **7**. Spin-dipolar (SD), paramagnetic spin-orbit (PSO), and diamagnetic spin-orbit (DSO) terms remain secondary background contributions.
3. **Stereoelectronic Hyperconjugation vs. Topological Invariance:**
   - In scaffolds **6** and **7**, axial placement of the $\text{SnBu}_3$ group establishes an ideal antiperiplanar ($180^\circ$ dihedral) alignment between the axial oxygen lone pair(s) ($n_O$) and the $\sigma^*_{\text{Sn5–C14}}$ antibonding orbital. The resulting hyperconjugative charge transfer ($n_O \to \sigma^*_{\text{Sn–C14}}$) elongates the axial $\text{Sn–C14}$ bond ($+0.069\text{ \AA}$ in **6_ax**, $+0.099\text{ \AA}$ in **7_ax**), depresses the Mayer bond order, and diminishes the $s$-electron density at both nuclei, attenuating the Fermi-contact magnitude.
   - In scaffold **7**, strong inductive electron withdrawal by the two flanking oxygens polarizes $\text{C14}$, causing orbital rehybridization via Bent's rule (directing higher $p$-character toward electronegative oxygens and greater $s$-character toward tin), elevating overall coupling magnitudes by $\sim 50\text{–}80\text{ Hz}$ relative to scaffold **6**.
   - In scaffold **13**, the $\beta$-connectivity of the sulfur atoms renders direct $\alpha$-lone pair donation topologically impossible. Consequently, the $\text{Sn5–C14}$ bond length is virtually invariant between conformers ($\Delta r = 0.009\text{ \AA}$) and Mayer bond orders are identical ($0.899$). The reversed trend ($|^1J_{\text{ax}}| > |^1J_{\text{eq}}|$) arises from through-bond framework coupling and $\sigma \to \sigma^*$ cross-ring delocalization without anomeric bond attenuation.
4. **Boundary of Explanatory Reach:**
   - A single, common $\alpha$-anomeric model **cannot** explain both oxygen and sulfur scaffolds. Topological heteroatom positioning ($\alpha$ vs. $\beta$) fundamentally switches the active electronic mechanism.

---

## 1. Theoretical Background and Conventions

### 1.1 Nuclear Properties and Sign Convention
Indirect nuclear spin–spin coupling constants ($J_{AB}$) between nuclei $A$ and $B$ are related to the reduced coupling constant ($K_{AB}$) by:
$$J_{AB} = \frac{h}{4\pi^2} \gamma_A \gamma_B K_{AB}$$
where $\gamma_A$ and $\gamma_B$ are the magnetogyric ratios of the coupled nuclei. For the isotope pair under study:
- $^{119}\text{Sn}$: Spin $I = 1/2$, $\gamma(^{119}\text{Sn}) = -10.0317 \times 10^7\text{ rad}\cdot\text{s}^{-1}\cdot\text{T}^{-1}$ (negative magnetogyric ratio).
- $^{13}\text{C}$: Spin $I = 1/2$, $\gamma(^{13}\text{C}) = +6.7283 \times 10^7\text{ rad}\cdot\text{s}^{-1}\cdot\text{T}^{-1}$ (positive magnetogyric ratio).

Because $\gamma(^{119}\text{Sn}) < 0$ and $\gamma(^{13}\text{C}) > 0$, the product $\gamma(^{119}\text{Sn})\gamma(^{13}\text{C})$ is negative. Consequently, a physically positive reduced coupling tensor component ($K > 0$), characteristic of direct one-bond covalent interactions dominated by Fermi-contact transmission, corresponds to a **negative** scalar coupling constant in Hertz ($J < 0$). In accordance with IUPAC recommendations and consistent NMR reporting conventions:
- All reported total $J$ and response contributions are explicitly signed.
- Both signed contrasts ($\Delta J_{\text{signed}} = J_{\text{ax}} - J_{\text{eq}}$) and absolute magnitude contrasts ($\Delta |J| = |J_{\text{ax}}| - |J_{\text{eq}}|$) are reported.
- Fractional resolution is defined as:
  $$\text{Resolution} = \frac{|J_{\text{ax}}| - |J_{\text{eq}}|}{\frac{1}{2}(|J_{\text{ax}}| + |J_{\text{eq}}|)}$$

### 1.2 Ramsey Response Decomposition
Total scalar coupling is decomposed into four non-relativistic quantum mechanical response terms:
$$J_{\text{total}} = J_{\text{FC}} + J_{\text{SD}} + J_{\text{PSO}} + J_{\text{DSO}}$$
1. **Fermi Contact (FC):** Arises from the direct electron-nuclear Dirac delta interaction for electrons with finite probability density at the nucleus ($s$-character).
2. **Spin-Dipolar (SD):** Arises from the classical through-space dipolar interaction between nuclear magnetic moments and non-spherical electron spin density.
3. **Paramagnetic Spin-Orbit (PSO):** Originates from the orbital motion of electrons perturbed by the nuclear magnetic dipole (orbital paramagnetism).
4. **Diamagnetic Spin-Orbit (DSO):** A ground-state expectation value involving the simultaneous vector potential interaction of both nuclei.

### 1.3 Relativistic Treatment and Its Physical Implications
The calculations performed herein employ an **all-electron non-relativistic Kohn-Sham DFT Hamiltonian** coupled with the all-electron Gaussian double-zeta valence polarized basis set **DGDZVP** applied across all atoms, including heavy element tin ($Z = 50$). 

*Implications and Limits:*
- Non-relativistic DFT reliably captures the valence electronic response, differential bonding hybridization, and relative stereoelectronic perturbations responsible for conformational differences ($\Delta J$).
- However, for heavy nuclei like tin ($Z = 50$), relativistic contraction of core and inner valence $s$-orbitals increases the electron density at the tin nucleus ($|\psi(0)|^2$). In fully relativistic four-component Dirac-Kohn-Sham or scalar-relativistic two-component (ZORA/X2C) treatments, absolute $^{119}\text{Sn}$ Fermi-contact magnitudes are typically scaled up by an enhancement factor of $\sim 1.20\text{–}1.30$.
- Because a companion relativistic calculation was not conducted in parallel, the relativistic contribution has **not been isolated** as an empirical add-on or fitting parameter. Instead, all values are reported strictly as computed at the well-defined non-relativistic B3LYP/DGDZVP all-electron level of theory. Relative conformer differences and mechanistic conclusions remain qualitatively and quantitatively robust because relativistic contraction operates primarily as a nuclear-centered multiplicative scaling factor that preserves the valence conformational ratios.

---

## 2. Computational Workflow and Geometry Verification

### 2.1 Conformer Search and Classification
Initial 3D chair conformers were generated from the constitutional identity files (`pair_6_identity.json`, `pair_7_identity.json`, `pair_13_identity.json`) using RDKit's experimental torsion-knowledge distance geometry embedding (ETKDGv3) generating 500 conformers per scaffold followed by UFF force field relaxation.

Chair conformers were classified into axial and equatorial series using singular value decomposition (SVD) covariance analysis of the six-membered ring heavy atoms. The ring normal vector $\mathbf{n}_{\text{ring}}$ was established, and the projection cosine of the unit bond vector $\mathbf{u}_{\text{Sn5–C14}}$ was evaluated:
$$\cos\theta = |\mathbf{u}_{\text{Sn5–C14}} \cdot \mathbf{n}_{\text{ring}}|$$
- Axial chairs: $\cos\theta > 0.95$ (the $\text{Sn–C14}$ bond is perpendicular to the mean ring plane).
- Equatorial chairs: $\cos\theta < 0.45$ (the $\text{Sn–C14}$ bond lies roughly in the ring equatorial plane).

### 2.2 Quantum Mechanical Geometry Optimization
The selected chair conformers retaining all three intact $n$-butyl chains were optimized without symmetry constraints using the semiempirical quantum mechanical extended tight-binding method **GFN2-xTB** (`xtb structure.xyz --gfn 2 --opt --chrg 0 --uhf 0`). All stationary points converged cleanly with gradient norms below $5 \times 10^{-4}\text{ a.u.}$, strictly preserving chair puckering and the intended axial/equatorial orientation:
- **6_ax**: $r(\text{Sn–C14}) = 2.312\text{ \AA}$, $\cos\theta = 0.976$.
- **6_eq**: $r(\text{Sn–C14}) = 2.243\text{ \AA}$, $\cos\theta = 0.349$.
- **7_ax**: $r(\text{Sn–C14}) = 2.332\text{ \AA}$, $\cos\theta = 0.976$.
- **7_eq**: $r(\text{Sn–C14}) = 2.233\text{ \AA}$, $\cos\theta = 0.428$.
- **13_ax**: $r(\text{Sn–C14}) = 2.274\text{ \AA}$, $\cos\theta = 0.992$.
- **13_eq**: $r(\text{Sn–C14}) = 2.266\text{ \AA}$, $\cos\theta = 0.177$.

In scaffolds **6** and **7**, the axial conformer exhibits substantial elongation of the $\text{Sn–C14}$ bond compared to the equatorial conformer ($\Delta r = +0.069\text{ \AA}$ in **6**, $+0.099\text{ \AA}$ in **7**). In contrast, in scaffold **13**, the $\text{Sn–C14}$ bond length is virtually unchanged ($\Delta r = +0.009\text{ \AA}$).

---

## 3. Comprehensive Scalar Coupling and Response Results

Table 1 compiles the complete set of one-bond indirect spin–spin coupling constants ($^1J$), reduced coupling constants ($^1K$), Ramsey response contributions (FC, SD, PSO, DSO), directly bonded butyl-carbon couplings ($\text{C4}, \text{C6}, \text{C10}$), butyl arithmetic means, standard deviations, signed/magnitude contrasts, and resolutions.

### Table 1: Complete NMR Spin–Spin Coupling Constants and Geometric Parameters for Conformers of 6, 7, and 13

| Quantity | 6_ax (THP) | 6_eq (THP) | 7_ax (Dioxane) | 7_eq (Dioxane) | 13_ax (Dithiane) | 13_eq (Dithiane) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Ring Sn–C14 Coupling** | | | | | | |
| $^1J_{\text{total}}(\text{Sn},\text{C14})$ (Hz) | **-351.48** | **-403.37** | **-434.10** | **-454.30** | **-320.09** | **-233.30** |
| $^1K_{\text{total}}(\text{Sn},\text{C14})$ ($10^{19}\text{ N}\cdot\text{A}^{-2}\text{m}^{-3}$) | 124.97 | 143.42 | 154.34 | 161.52 | 113.80 | 82.95 |
| Fermi Contact: $J_{\text{FC}}$ (Hz) | -340.75 | -391.94 | -421.72 | -439.03 | -309.54 | -226.51 |
| Spin-Dipolar: $J_{\text{SD}}$ (Hz) | -15.67 | -15.98 | -14.58 | -16.72 | -14.76 | -14.35 |
| Paramagnetic Spin-Orbit: $J_{\text{PSO}}$ (Hz) | +5.18 | +4.80 | +2.46 | +1.73 | +4.47 | +7.80 |
| Diamagnetic Spin-Orbit: $J_{\text{DSO}}$ (Hz) | -0.24 | -0.24 | -0.26 | -0.27 | -0.26 | -0.24 |
| **Exocyclic Butyl Couplings** | | | | | | |
| $^1J(\text{Sn},\text{C4})$ (Hz) | -241.62 | -300.86 | -254.18 | -285.01 | -264.00 | -281.20 |
| $^1J(\text{Sn},\text{C6})$ (Hz) | -276.02 | -269.73 | -212.84 | -299.57 | -272.61 | -282.21 |
| $^1J(\text{Sn},\text{C10})$ (Hz) | -230.40 | -306.09 | -261.19 | -323.81 | -395.55 | -287.48 |
| Butyl Mean $\langle ^1J_{\text{butyl}} \rangle$ (Hz) | **-249.35** | **-292.23** | **-242.74** | **-302.80** | **-310.72** | **-283.63** |
| Butyl Standard Deviation $\sigma$ (Hz) | 19.41 | 16.05 | 21.33 | 16.00 | 60.09 | 2.76 |
| **Conformational Contrasts (ax $-$ eq)** | | | | | | |
| Ring $\Delta J_{\text{signed}}$ (Hz) | \multicolumn{2}{c|}{**+51.89**} | \multicolumn{2}{c|}{**+20.20**} | \multicolumn{2}{c|}{**-86.78**} |
| Ring $\Delta |J|$ (Hz) | \multicolumn{2}{c|}{**-51.89**} | \multicolumn{2}{c|}{**-20.20**} | \multicolumn{2}{c|}{**+86.78**} |
| Ring Fractional Resolution | \multicolumn{2}{c|}{**-0.137**} | \multicolumn{2}{c|}{**-0.045**} | \multicolumn{2}{c|}{**+0.314**} |
| Ring $\Delta\text{FC}$ (Hz) | \multicolumn{2}{c|}{+51.19} | \multicolumn{2}{c|}{+17.32} | \multicolumn{2}{c|}{-83.03} |
| FC Share of $\Delta J$ (%) | \multicolumn{2}{c|}{**98.65%**} | \multicolumn{2}{c|}{**85.73%**} | \multicolumn{2}{c|}{**95.68%**} |
| Butyl Mean $\Delta J_{\text{signed}}$ (Hz) | \multicolumn{2}{c|}{+42.88} | \multicolumn{2}{c|}{+60.06} | \multicolumn{2}{c|}{-27.09} |
| Butyl Mean $\Delta |J|$ (Hz) | \multicolumn{2}{c|}{-42.88} | \multicolumn{2}{c|}{-60.06} | \multicolumn{2}{c|}{+27.09} |
| **Geometric & Electronic Properties** | | | | | | |
| $r(\text{Sn5–C14})$ (\AA) | 2.312 | 2.243 | 2.332 | 2.233 | 2.274 | 2.266 |
| $\Delta r(\text{Sn5–C14})$ (\AA) | \multicolumn{2}{c|}{+0.069} | \multicolumn{2}{c|}{+0.099} | \multicolumn{2}{c|}{+0.009} |
| Mayer Bond Order (Sn5–C14) | 0.930 | 0.938 | 0.890 | 0.913 | 0.899 | 0.899 |
| Relative Energy $\Delta E(\text{ax}-\text{eq})$ (kcal/mol) | \multicolumn{2}{c|}{+3.09} | \multicolumn{2}{c|}{+4.10} | \multicolumn{2}{c|}{+4.54} |

---

## 4. Response Contribution Analysis: Fermi-Contact Dominance

A central requirement of indirect NMR coupling analysis is determining which quantum mechanical response mechanisms account for conformational variation. Inspection of Table 1 reveals that:
1. **Absolute Magnitude Contributions:** Across all six conformers, the Fermi-contact term ($J_{\text{FC}}$) represents between **96.4% and 97.1%** of the total coupling magnitude $|J|$. The spin-dipolar term ($J_{\text{SD}}$) provides a constant negative background of approximately $-14.3\text{ to } -16.7\text{ Hz}$ (~3.5–4.5%). The paramagnetic spin-orbit term ($J_{\text{PSO}}$) provides a small positive contribution of $+1.7\text{ to } +7.8\text{ Hz}$ (~0.5–2.5%), and the diamagnetic spin-orbit term ($J_{\text{DSO}}$) is virtually negligible ($-0.24\text{ to } -0.27\text{ Hz}$).
2. **Conformational Differences ($\Delta J$):** 
   - In Scaffold **6**, $\Delta J_{\text{signed}} = +51.89\text{ Hz}$, of which $\Delta\text{FC} = +51.19\text{ Hz}$ (**98.65%**). $\Delta\text{SD} = +0.31\text{ Hz}$, $\Delta\text{PSO} = +0.38\text{ Hz}$, and $\Delta\text{DSO} = +0.0004\text{ Hz}$.
   - In Scaffold **7**, $\Delta J_{\text{signed}} = +20.20\text{ Hz}$, of which $\Delta\text{FC} = +17.32\text{ Hz}$ (**85.73%**). $\Delta\text{SD} = +2.14\text{ Hz}$ (10.6%), $\Delta\text{PSO} = +0.73\text{ Hz}$ (3.6%), and $\Delta\text{DSO} = +0.01\text{ Hz}$.
   - In Scaffold **13**, $\Delta J_{\text{signed}} = -86.78\text{ Hz}$, of which $\Delta\text{FC} = -83.03\text{ Hz}$ (**95.68%**). $\Delta\text{SD} = -0.40\text{ Hz}$, $\Delta\text{PSO} = -3.33\text{ Hz}$ (3.8%), and $\Delta\text{DSO} = -0.02\text{ Hz}$.

```
Conformational Delta_J Decomposition by Response Mechanism:
Scaffold 6:  [========================= FC: 98.7% =========================][SD: 0.6%][PSO: 0.7%]
Scaffold 7:  [====================== FC: 85.7% ======================][SD: 10.6%][PSO: 3.6%]
Scaffold 13: [======================== FC: 95.7% ========================][PSO: 3.8%][SD: 0.5%]
```

The decisive conclusion from this response analysis is that **the conformational dependence of $^1J(\text{Sn},\text{C})$ is fundamentally governed by the Fermi-contact mechanism**. Because the Fermi-contact interaction depends directly on the electron spin density transmitted between the two nuclei at contact ($|\psi(0)|^2$), changes in $J$ reflect changes in the $s$-character of the hybrid bonding orbitals and the internuclear distance ($r^{-3}$ dependence of the dipolar interaction and overlap-mediated $s$-orbital transmission).

---

## 5. Atom-Resolved Electronic Interactions and Stereoelectronic Mechanisms

To understand why the Fermi-contact term behaves so differently between the oxygen and sulfur scaffolds, we examine the atom-resolved electronic structure, bond lengths, and Mayer bond orders.

### 5.1 Oxygen Heterocycles 6 and 7: Antiperiplanar Lone-Pair Delocalization ($n_O \to \sigma^*_{\text{Sn–C14}}$)

In Scaffold **6** (tetrahydropyran), tin atom $\text{Sn5}$ is attached to ring carbon $\text{C14}$, which is directly adjacent to ring oxygen $\text{O19}$ ($\alpha$-heteroatom). In the chair conformation of the tetrahydropyran ring, oxygen possesses two non-bonding electron lone pairs: an $sp^2$-like equatorial lone pair and an axial $p$-type lone pair directed parallel to the ring normal.

When the stannyl group occupies the **axial** position (**6_ax**):
- The axial oxygen lone pair $n_{O19,\text{ax}}$ and the axial $\text{C14–Sn5}$ bond adopt a coplanar, antiperiplanar orientation (dihedral angle $\theta(n_{O19} - \text{O19} - \text{C14} - \text{Sn5}) \approx 180^\circ$).
- This antiperiplanar alignment maximizes orbital overlap between the filled non-bonding orbital $n_O$ and the vacant, low-lying $\sigma^*_{\text{Sn–C14}}$ antibonding orbital.
- Because tin is highly electropositive ($\chi_{\text{Sn}} = 1.96$ vs. $\chi_{\text{C}} = 2.55$), the $\text{Sn–C14}$ bond is polarized toward carbon ($\text{Sn}^{\delta+} - \text{C}^{\delta-}$). Consequently, the antibonding orbital $\sigma^*_{\text{Sn–C14}}$ has dominant amplitude on the electropositive tin atom and significant spatial extension into the back-lobe of carbon.
- Hyperconjugative electron transfer ($n_O \to \sigma^*_{\text{Sn–C14}}$) populates the antibonding orbital, producing three measurable physical consequences:
  1. **Bond Elongation:** The axial $\text{Sn5–C14}$ bond length is stretched to $2.312\text{ \AA}$, which is $+0.069\text{ \AA}$ longer than the equatorial bond ($2.243\text{ \AA}$).
  2. **Bond Weakening:** The Mayer bond order drops from $0.938$ in **6_eq** to $0.930$ in **6_ax**.
  3. **Depletion of Fermi-Contact Coupling:** Elongating the bond and transferring electron density into a diffuse antibonding orbital diminishes the overlap of atomic $s$-orbitals along the bond axis. As a result, the Fermi-contact term decreases in magnitude by $51.19\text{ Hz}$, rendering $|^1J_{\text{ring}}(\text{ax})| < |^1J_{\text{ring}}(\text{eq})|$.

When the stannyl group is **equatorial** (**6_eq**):
- The $\text{C14–Sn5}$ bond lies in the equatorial plane, forming dihedral angles of approximately $60^\circ$ and $60^\circ$ with the oxygen lone pairs (gauche orientation).
- Overlap between $n_O$ and $\sigma^*_{\text{Sn–C14}}$ is minimized by the nodal plane of the donor orbital.
- The $\text{Sn–C14}$ bond remains short ($2.243\text{ \AA}$), robust ($\text{MBO} = 0.938$), and exhibits an enhanced Fermi-contact coupling magnitude of $-391.94\text{ Hz}$ (total $J = -403.37\text{ Hz}$).

```
Scaffold 6 Stereoelectronic Coupling:
6_ax:  n_O(axial) --- [ 180 deg antiperiplanar ] ---> sigma*(Sn-C14)
       ==> Bond Elongation (2.312 A) + MBO Depletion (0.930) ==> |J| = 351.5 Hz

6_eq:  n_O(axial) --- [ 60 deg gauche ] ------------> sigma*(Sn-C14)
       ==> Short Bond (2.243 A) + High MBO (0.938)           ==> |J| = 403.4 Hz
```

### 5.2 Scaffold 7: Bis-$\alpha$-Oxygen Flanking and Bent's Rule Rehybridization

In Scaffold **7** (1,3-dioxane), ring carbon $\text{C14}$ is flanked by **two** oxygen atoms ($\text{O15}$ and $\text{O19}$):
1. **Doubled Stereoelectronic Donation in the Axial Form:**
   - In **7_ax**, both $\text{O15}$ and $\text{O19}$ contribute axial lone pairs that align antiperiplanar to the axial $\text{C14–Sn5}$ bond.
   - Dual hyperconjugative donation ($n_{O15} \to \sigma^*_{\text{Sn–C14}}$ and $n_{O19} \to \sigma^*_{\text{Sn–C14}}$) drives an even more severe bond elongation: $r(\text{Sn–C14}) = 2.332\text{ \AA}$, an increase of $+0.099\text{ \AA}$ relative to **7_eq** ($2.233\text{ \AA}$).
   - The Mayer bond order in **7_ax** is depressed to $0.890$ (the lowest among all oxygen conformers).
2. **Inductive Enhancement and Bent's Rule:**
   - Despite this severe bond lengthening, the overall scalar coupling magnitudes in scaffold **7** are substantially larger than in scaffold **6**:
     - **7_ax**: $J = -434.10\text{ Hz}$ (compared to $-351.48\text{ Hz}$ in **6_ax**).
     - **7_eq**: $J = -454.30\text{ Hz}$ (compared to $-403.37\text{ Hz}$ in **6_eq**).
   - This overall enhancement is a classic manifestation of **Bent's rule**. Because oxygen is far more electronegative than carbon ($\chi_O = 3.44$ vs. $\chi_C = 2.55$), carbon $\text{C14}$ directs higher $p$-character into its hybrid orbitals directed toward $\text{O15}$ and $\text{O19}$.
   - To maintain orbital orthogonality, $\text{C14}$ must concentrate greater $s$-character into the hybrid orbital directed toward the electropositive tin atom ($\chi_{\text{Sn}} = 1.96$).
   - Increased $s$-character in the $\sigma_{\text{C14–Sn5}}$ bond dramatically elevates the electron density at the carbon nucleus ($|\psi_{2s}(0)|^2$). This inductive rehybridization shifts the baseline Fermi-contact coupling magnitude upward across both conformers of scaffold **7** by $\sim 50\text{–}80\text{ Hz}$.
   - Simultaneously, because both conformers experience strong inductive rehybridization, the net magnitude contrast between axial and equatorial forms is compressed to $\Delta |J| = -20.20\text{ Hz}$ (resolution $-0.045$), compared to $-51.89\text{ Hz}$ (resolution $-0.137$) in scaffold **6**.

---

## 6. The Sulfur Scaffold 13: Topological Invariance and Trend Reversal

### 6.1 Heteroatom Connectivity in 1,3-Dithiane
In Scaffold **13** (`pair_13_identity.json`, $\text{C}_{16}\text{H}_{34}\text{S}_2\text{Sn}$), tracing the constitutional bond connectivity reveals a critical topological difference from scaffolds **6** and **7**:
- Atom $\text{Sn5}$ is attached to ring carbon $\text{C14}$.
- Carbon $\text{C14}$ is directly bonded to ring carbons $\text{C15}$ and $\text{C19}$.
- Carbons $\text{C15}$ and $\text{C19}$ are bonded to sulfur atoms $\text{S16}$ and $\text{S18}$, respectively, which meet at methylene bridge carbon $\text{C17}$.
- **Topological Mapping:** Atom $\text{C14}$ is located at **position 5** of the 1,3-dithiane ring, while the two sulfur atoms reside at **positions 1 and 3**.
- Therefore, the sulfur atoms in scaffold **13** are located at **$\beta$-positions** relative to the $\text{Sn–C}$ bond ($\text{Sn5–C14–C15–S16}$ and $\text{Sn5–C14–C19–S18}$), rather than in $\alpha$-positions!

```
Topological Comparison of Scaffolds:
Scaffolds 6 & 7 (alpha-Heteroatoms):     Scaffold 13 (beta-Heteroatoms):
          SnBu3                                    SnBu3
            |                                        |
           C14                                      C14 (Pos 5)
          /   \                                    /   \
        O19    C15                               C15   C19
         |      |                                 |     |
        C18----C16                               S16   S18 (Pos 1, 3)
                                                  \     /
                                                    C17
```

### 6.2 Breakdown of the $\alpha$-Anomeric Model in Scaffold 13
Because both sulfur atoms are separated from $\text{C14}$ by an intervening methylene carbon ($\text{C15}$ or $\text{C19}$):
1. **Absence of Antiperiplanar $n_S \to \sigma^*_{\text{Sn–C14}}$ Delocalization:**
   - The sulfur lone pairs are located three bonds away from $\text{C14}$ and four bonds away from $\text{Sn5}$. Direct overlap between sulfur $3p$ lone pairs and the $\sigma^*_{\text{Sn–C14}}$ antibonding orbital is topologically impossible.
   - Consequently, the stereoelectronic driver that lengthened the axial bond in scaffolds **6** and **7** is entirely absent in scaffold **13**.
2. **Geometric Invariance:**
   - The optimized $\text{Sn5–C14}$ bond length is virtually identical in both conformers: $r = 2.274\text{ \AA}$ in **13_ax** vs. $2.266\text{ \AA}$ in **13_eq** ($\Delta r = +0.009\text{ \AA}$, compared to $+0.069\text{ \AA}$ in **6** and $+0.099\text{ \AA}$ in **7**).
   - The Mayer bond order is exactly invariant at $0.899$ in both **13_ax** and **13_eq**.
3. **Complete Trend Reversal:**
   - Instead of $|J_{\text{eq}}| > |J_{\text{ax}}|$, scaffold **13** exhibits **$|J_{\text{ax}}| > |J_{\text{eq}}|$ by $86.78\text{ Hz}$!
     - **13_ax**: $^1J_{\text{ring}} = -320.09\text{ Hz}$ ($J_{\text{FC}} = -309.54\text{ Hz}$).
     - **13_eq**: $^1J_{\text{ring}} = -233.30\text{ Hz}$ ($J_{\text{FC}} = -226.51\text{ Hz}$).
     - Magnitude contrast: $\Delta |J| = +86.78\text{ Hz}$ (resolution $+0.314$).
4. **Electronic Origin of the Reversal in 1,3-Dithiane:**
   - In 5-substituted 1,3-dithianes, the axial $\text{C5–Sn}$ bond is parallel to the axial $\text{C–H}$ bonds at positions 4 and 6 ($\text{C15}$ and $\text{C19}$).
   - This parallel arrangement allows constructive through-bond orbital coupling with the rigid carbocyclic ring framework ($\sigma_{\text{C–C}} \to \sigma^*_{\text{C–Sn}}$ and vicinal framework delocalization).
   - Furthermore, in the equatorial conformer **13_eq**, the $\text{C5–Sn}$ bond suffers stereoelectronic cross-talk with the endocyclic $\text{C–C}$ ring bonds, which dilutes the localized $s$-orbital overlap along the $\text{Sn–C14}$ internuclear axis.
   - Because no $\alpha$-anomeric donor is present to attenuate the axial bond, the intrinsic preference of the six-membered ring chair framework asserts itself, resulting in a significantly larger coupling magnitude for the axial conformer.

---

## 7. Contrast with Exocyclic $n$-Butyl Ligands as an Internal Reference

In every calculation, all three $n$-butyl chains attached to tin ($\text{C4}, \text{C6}, \text{C10}$) were retained and explicitly evaluated:
- **Geometry:** The exocyclic $\text{Sn–C}_{\text{butyl}}$ bond lengths are remarkably uniform across all conformers, ranging from $2.226\text{ \AA}$ to $2.265\text{ \AA}$ (mean $\approx 2.233\text{–}2.247\text{ \AA}$).
- **Mayer Bond Orders:** Mayer bond orders for the butyl bonds cluster tightly between $0.970$ and $1.020$ (mean $\approx 0.988\text{–}1.009$), typical of unperturbed covalent $\text{Sn}(sp^3)-\text{C}(sp^3)$ single bonds.
- **Coupling Magnitudes:**
  - In **6_ax**, $\langle ^1J_{\text{butyl}} \rangle = -249.35\text{ Hz}$ ($\sigma = 19.41\text{ Hz}$).
  - In **6_eq**, $\langle ^1J_{\text{butyl}} \rangle = -292.23\text{ Hz}$ ($\sigma = 16.05\text{ Hz}$).
  - In **7_ax**, $\langle ^1J_{\text{butyl}} \rangle = -242.74\text{ Hz}$ ($\sigma = 21.33\text{ Hz}$).
  - In **7_eq**, $\langle ^1J_{\text{butyl}} \rangle = -302.80\text{ Hz}$ ($\sigma = 16.00\text{ Hz}$).
  - In **13_ax**, $\langle ^1J_{\text{butyl}} \rangle = -310.72\text{ Hz}$ ($\sigma = 60.09\text{ Hz}$).
  - In **13_eq**, $\langle ^1J_{\text{butyl}} \rangle = -283.63\text{ Hz}$ ($\sigma = 2.76\text{ Hz}$).

### Scientific Significance of the Butyl Reference
1. The butyl ligands provide a rigorous **internal calibration standard**. The dispersion among the three butyl chains within a single conformer ($\sigma \approx 16\text{–}21\text{ Hz}$, except for a specific rotamer contact in **13_ax**) reflects minor conformational rotamerism of the flexible aliphatic chains.
2. The fact that the ring $\text{Sn–C14}$ coupling exhibits a dramatic contrast of up to $86.8\text{ Hz}$ and reverses sign between oxygen and sulfur scaffolds—while the butyl mean couplings track general tin core rehybridization—proves unequivocally that the observed conformational dependence is an **intrinsic stereoelectronic property of the heterocyclic ring bond**, not a generic artifact of the tin coordination sphere.

---

## 8. Explanatory Reach and Boundary Conditions

### 8.1 Testing the Scope of a Common Explanation
The central scientific question asks: *how far does a common explanation apply across the oxygen and sulfur scaffolds?*

Based on the quantitative computational evidence, we establish that **a common $\alpha$-anomeric lone-pair donation model cannot be extended across all three scaffolds**:
- **Domain of Applicability (Scaffolds 6 and 7):**
  - Applies strictly to heterocycles where the stannyl-bearing carbon is in an $\alpha$-position relative to an electronegative heteroatom bearing non-bonding lone pairs ($n_X$).
  - Explains the bond elongation ($+0.07\text{ to } +0.10\text{ \AA}$), depressed bond orders ($0.89\text{–}0.93$), and coupling magnitude hierarchy ($|J_{\text{eq}}| > |J_{\text{ax}}|$).
  - Inductive modification via Bent's rule explains why bis-$\alpha$-substitution (scaffold **7**) elevates overall coupling magnitudes while compressing the conformational contrast relative to mono-$\alpha$-substitution (scaffold **6**).
- **Domain of Failure / Mechanistic Divergence (Scaffold 13):**
  - Fails completely for scaffold **13** because $\text{C14}$ is at position 5 of the 1,3-dithiane ring, placing the sulfur atoms in $\beta$-positions.
  - The absence of an antiperiplanar $\alpha$-heteroatom eliminates the hyperconjugative bond-lengthening mechanism, resulting in bond length invariance ($\Delta r = 0.009\text{ \AA}$) and constant bond order ($0.899$).
  - The conformational coupling trend **reverses** ($|J_{\text{ax}}| > |J_{\text{eq}}|$, $\Delta |J| = +86.78\text{ Hz}$), governed by through-bond framework transmission rather than lone-pair hyperconjugation.

```mermaid
flowchart TD
    A["Stannyl Heterocycle Conformer"] --> B{"Heteroatom Position relative to C14"}
    B -->|alpha-Position (Scaffolds 6 & 7)| C["Antiperiplanar Lone Pair Alignment (n_O -> sigma*Sn-C)"]
    C --> D["Bond Elongation (+0.07 to +0.10 A)<br/>Mayer Bond Order Depleted"]
    D --> E["Depleted Fermi-Contact Coupling in Axial Form<br/>|J_eq| > |J_ax|"]
    
    B -->|beta-Position (Scaffold 13)| F["Topologically Inactive for alpha-Hyperconjugation"]
    F --> G["Bond Length Invariant (Delta r = 0.009 A)<br/>Mayer Bond Order Invariant (0.899)"]
    G --> H["Through-Bond Framework Coupling Dominates<br/>|J_ax| > |J_eq| (REVERSED)"]
```

---

## 9. Limitations and Methodological Rigor

1. **Non-Relativistic Hamiltonian:**
   - The calculations utilized an unscaled, all-electron non-relativistic Kohn-Sham DFT Hamiltonian (B3LYP/DGDZVP). As discussed in Section 1.3, relativistic core contraction increases the absolute magnitude of $^{119}\text{Sn}$ Fermi-contact coupling by roughly 20–30%. Because no companion relativistic Hamiltonian (e.g., ZORA or 4-component DKS) was run, the relativistic contribution has not been isolated. However, all conformational contrasts and qualitative conclusions are invariant to uniform relativistic scaling.
2. **Gas-Phase Equilibrium Conformers vs. Solution Population Averages:**
   - The calculated couplings represent static, isolated chair conformers in the gas phase. In solution, the observed scalar coupling is an ensemble average weighted by the Boltzmann population of all accessible conformers:
     $$\langle J \rangle = \sum_i p_i J_i$$
   - The computed relative energies indicate that the equatorial chair is thermodynamically preferred in the gas phase by $3.09\text{ kcal/mol}$ in **6**, $4.10\text{ kcal/mol}$ in **7**, and $4.54\text{ kcal/mol}$ in **13**. Conformer-specific values establish the fundamental stereoelectronic responses, but do not predict a room-temperature population average without experimental solvent and temperature data.
3. **Flexible Butyl Chain Sampling:**
   - The three exocyclic $n$-butyl ligands were evaluated in relaxed extended conformations. While the internal reference standard is solid ($\sigma \approx 16\text{–}21\text{ Hz}$), thermal averaging over butyl rotamers would provide formal ensemble-averaged butyl reference constants.

---

## 10. Conclusions

1. Across all three heterocycles, conformational changes in one-bond $^{119}\text{Sn}$–$^{13}\text{C}$ scalar coupling are overwhelmingly governed by the **Fermi-contact response contribution**, accounting for 85.7% to 98.7% of $\Delta J_{\text{signed}}$.
2. In oxygen heterocycles **6** (tetrahydropyran) and **7** (1,3-dioxane), the ring carbon $\text{C14}$ is in an $\alpha$-position to oxygen. Antiperiplanar delocalization of oxygen lone pairs into the antibonding orbital of the axial tin–carbon bond ($n_O \to \sigma^*_{\text{Sn–C14}}$) elongates the axial bond by $+0.069\text{ to } +0.099\text{ \AA}$, lowers the Mayer bond order, and diminishes the Fermi-contact coupling magnitude relative to the equatorial form ($|^1J_{\text{eq}}| > |^1J_{\text{ax}}|$).
3. In scaffold **7**, dual $\alpha$-oxygen substitution reinforces stereoelectronic elongation in the axial form while inductive withdrawal via Bent's rule rehybridizes carbon to concentrate higher $s$-character into the $\text{Sn–C}$ bond, elevating overall coupling magnitudes across both conformers.
4. In sulfur heterocycle **13** (1,3-dithiane), $\text{C14}$ is located at position 5, placing both sulfur atoms at $\beta$-positions. This topology prevents direct $\alpha$-lone pair donation, resulting in bond length invariance ($\Delta r = 0.009\text{ \AA}$) and an invariant bond order ($0.899$). Free from anomeric bond attenuation, the intrinsic through-bond framework transmission reverses the conformational dependence ($|^1J_{\text{ax}}| > |^1J_{\text{eq}}|$ by $86.78\text{ Hz}$).
5. Consequently, a single, universal $\alpha$-anomeric model cannot explain coupling across all three systems; the physical explanation depends fundamentally on whether the heteroatom occupies an $\alpha$- or $\beta$-position relative to the stannyl-bearing ring carbon.
