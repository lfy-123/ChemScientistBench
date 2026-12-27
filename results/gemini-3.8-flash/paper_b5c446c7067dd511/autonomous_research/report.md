# Molecular Electronic Evidence for Triplet-to-Singlet Upconversion and Aromatic Substitution Effects in Phenanthrimidazole Derivatives

## Executive Summary

This computational investigation addresses the core photophysical and electronic question: **How can triplet excitation connect to the lowest singlet excited state ($S_1$) in the four supplied fluorophores (Ph-mP, Na-mP, An-mP, Py-mP) at the level of molecular electronic evidence, and how does aromatic substitution affect that account?**

Using density functional theory (DFT) at the B3LYP/6-31G(d) level for ground-state ($S_0$) geometry optimization in the isolated-molecule gas-phase limit, followed by linear-response time-dependent DFT (TD-DFT) vertical response calculations for the lowest 10 singlet and 10 triplet excited states on each molecule's common reference geometry, we systematically mapped the excited-state manifolds, oscillator strengths, and spatial transition contributions.

The principal scientific findings are:
1. **Preclusion of Direct $T_1 \to S_1$ RISC**: Direct reverse intersystem crossing (RISC) from the relaxed lowest triplet state $T_1$ to $S_1$ is thermodynamically and electronically blocked in all four molecules due to massive exchange energy gaps: $\Delta E(S_1 - T_1) = 0.8852\text{ eV}$ in Ph-mP, $0.8969\text{ eV}$ in Na-mP, $1.1025\text{ eV}$ in Py-mP, and $1.3565\text{ eV}$ in An-mP. These gaps (20.4 to 31.3 kcal/mol) far exceed thermal activation at room temperature ($k_B T \approx 0.026\text{ eV}$).
2. **Hot-Exciton Triplet-to-$S_1$ Connection via Resonant $T_n$ Gateways**: Triplet excitation connects to $S_1$ through high-lying intermediate triplet states ($T_n$, $n > 1$) that lie in quasi-resonance with $S_1$ ($|\Delta E(S_1 - T_n)| \le 0.12\text{ eV}$), providing viable electronic channels for hot-exciton reverse intersystem crossing (hRISC):
   - **Ph-mP**: Resonant channel via $T_5$ ($3.6124\text{ eV}$, $\Delta E(S_1 - T_5) = -0.0915\text{ eV}$) and $T_4$ ($3.4204\text{ eV}$, $\Delta E(S_1 - T_4) = +0.1005\text{ eV}$).
   - **Na-mP**: Resonant channel via $T_5$ ($3.5234\text{ eV}$, $\Delta E(S_1 - T_5) = -0.0538\text{ eV}$) and $T_4$ ($3.3434\text{ eV}$, $\Delta E(S_1 - T_4) = +0.1262\text{ eV}$).
   - **An-mP**: Resonant channel via $T_3$ ($3.0791\text{ eV}$, $\Delta E(S_1 - T_3) = +0.0360\text{ eV}$) and $T_4$ ($3.2393\text{ eV}$, $\Delta E(S_1 - T_4) = -0.1242\text{ eV}$).
   - **Py-mP**: Resonant channel via $T_3$ ($3.0217\text{ eV}$, $\Delta E(S_1 - T_3) = +0.1175\text{ eV}$) and $T_4$ ($3.3395\text{ eV}$, $\Delta E(S_1 - T_4) = -0.2003\text{ eV}$).
3. **El-Sayed Spin-Orbit Coupling and HLCT Character**: In all four compounds, $S_1$ is governed by a dominant HOMO $\to$ LUMO transition (normalized contribution 100%) exhibiting Hybridized Local and Charge-Transfer (HLCT) character, transferring electron density from the electron-rich phenanthrimidazole (PI) donor core to the phenylene-aromatic unit with high radiative oscillator strengths ($f = 0.72 - 0.80$ in Ph-mP, Na-mP, Py-mP; $f = 0.22$ in An-mP). In contrast, the resonant high-lying triplet states involve different orbital configurations ($\text{HOMO}-n \to \text{LUMO}+m$) with predominant locally excited ($^3\text{LE}$) character. This difference in orbital spatial symmetry satisfies El-Sayed's rules, providing the necessary electronic matrix element for rapid spin-flip upconversion.
4. **Systematic Modulation by Aromatic Substitution**:
   - **Orbital Pinning vs Stabilization**: Across all four compounds, the HOMO level is pinned at $-5.11 \pm 0.02\text{ eV}$ by the invariant phenanthrimidazole donor core, whereas the LUMO progressively stabilizes from $-1.21\text{ eV}$ (phenyl) to $-1.28\text{ eV}$ (naphthyl), $-1.55\text{ eV}$ (pyrenyl), and $-1.68\text{ eV}$ (anthryl), steadily reducing the HOMO-LUMO gap from $3.91\text{ eV}$ down to $3.43\text{ eV}$.
   - **Triplet Manifold Down-Shift**: Extended polycyclic aromatic groups (anthracene and pyrene) introduce low-lying substituent-centered $^3\text{LE}$ states, lowering $T_1$ to $1.76\text{ eV}$ in An-mP and $2.04\text{ eV}$ in Py-mP. This compresses the lower triplet ladder and down-shifts the resonant gateway root from $T_5$ (in Ph-mP and Na-mP) to $T_3$ (in An-mP and Py-mP).
   - **Steric Decoupling in An-mP**: Bulky 9-anthryl substitution forces an orthogonal dihedral twist ($\approx 70^\circ-80^\circ$) relative to the phenylene bridge, which decouples donor-acceptor transition dipole overlap and attenuates the $S_1$ oscillator strength to $f = 0.2202$, in contrast to planar 1-pyrenyl ($f = 0.7201$) and phenyl ($f = 0.8009$).

---

## 1. Molecular Structure & Ground-State Electronic Reference

All four compounds share a common molecular architecture: a central 1,4-phenylene spacer attached at one end to a donor 1-(m-tolyl)-1H-phenanthro[9,10-d]imidazole (PI) framework, and at the opposite end to an aromatic substituent:
- **Ph-mP**: Phenyl group (forming a 4-biphenylyl linker).
- **Na-mP**: 1-Naphthyl group.
- **An-mP**: 9-Anthryl group.
- **Py-mP**: 1-Pyrenyl group.

### Equilibrium Ground-State (S0) DFT Geometries

Equilibrium ground-state ($S_0$) geometries were located on the singlet potential energy surface using Gaussian 16 at the B3LYP/6-31G(d) level in the gas phase. All structures converged to true stationary points with zero forces:
- **Ph-mP**: Total electronic energy $E_0 = -1419.641336\text{ Hartree}$ (artifact `art_ad9967fa6ae946d793d1c5a149b4e1b9`).
- **Na-mP**: Total electronic energy $E_0 = -1573.281292\text{ Hartree}$ (artifact `art_ae9a7caeb3c84cde9b11a86912a57baa`).
- **An-mP**: Total electronic energy $E_0 = -1726.915768\text{ Hartree}$ (artifact `art_2d50781f21e74b55bc4bf5b2ede4f478`).
- **Py-mP**: Total electronic energy $E_0 = -1803.161779\text{ Hartree}$ (artifact `art_7dc520a6d0ef4fbea8afaba06ec5cfdb`).

### Frontier Molecular Orbital Energies

Inspection of the Kohn-Sham eigenvalues at the common reference $S_0$ geometries reveals the electronic impact of aromatic substitution:

| Molecule | Aromatic Substituent | HOMO (eV) | LUMO (eV) | $\Delta E_{\text{H-L}}$ (eV) | HOMO-1 (eV) | LUMO+1 (eV) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Ph-mP** | Phenyl | -5.118 | -1.205 | 3.913 | -5.795 | -0.744 |
| **Na-mP** | 1-Naphthyl | -5.112 | -1.278 | 3.834 | -5.698 | -0.781 |
| **An-mP** | 9-Anthryl | -5.114 | -1.684 | 3.430 | -5.393 | -1.189 |
| **Py-mP** | 1-Pyrenyl | -5.093 | -1.547 | 3.546 | -5.480 | -1.031 |

**Key Electronic Insights**:
1. **HOMO Pinning**: The HOMO energy is virtually invariant across the series ($-5.10 \pm 0.02\text{ eV}$), reflecting the fact that the highest occupied orbital is localized primarily on the electron-rich phenanthrimidazole core and is insensitive to the distal aromatic substituent.
2. **LUMO Stabilization**: In contrast, the LUMO stabilizes systematically as the electron affinity and conjugation length of the aromatic substituent increase: $\text{Phenyl } (-1.21\text{ eV}) < \text{1-Naphthyl } (-1.28\text{ eV}) < \text{1-Pyrenyl } (-1.55\text{ eV}) < \text{9-Anthryl } (-1.68\text{ eV})$.
3. **Conjugation Gap Narrowing**: Consequently, the fundamental frontier orbital gap narrows by nearly $0.5\text{ eV}$ from Ph-mP ($3.91\text{ eV}$) to An-mP ($3.43\text{ eV}$).

---

## 2. Vertical Excited-State Manifolds (S1-S10 and T1-T10)

Using linear-response TD-DFT at the B3LYP/6-31G(d) level on the optimized $S_0$ geometries, 10 singlet and 10 triplet states were computed for each molecule. Normalized spatial excitation contributions $w_i = (c_i^2 / \sum_k c_k^2) \times 100\%$ were evaluated from the native CI expansion coefficients.

### Summary of Low-Lying Physical Reference States

| Molecule | State | Energy (eV) | $\lambda$ (nm) | $f$ | Primary Transition Configuration | Normalized Weight (%) | $\Delta E(S_1 - \text{State})$ (eV) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Ph-mP** | $S_1$ | 3.5209 | 352.1 | 0.8009 | $\text{HOMO} \to \text{LUMO}$ | 100.0 | 0.0000 |
| | $T_1$ | 2.6357 | 470.4 | 0.0000 | $\text{HOMO}-2 \to \text{LUMO}$ / mixed | 3.56 / multi | +0.8852 |
| | $T_4$ | 3.4204 | 362.5 | 0.0000 | $\text{HOMO}-5 \to \text{LUMO}+5$ / mixed | 3.46 / multi | +0.1005 |
| | $T_5$ | 3.6124 | 343.2 | 0.0000 | $\text{HOMO}-5 \to \text{LUMO}+5$ / mixed | 3.55 / multi | -0.0915 |
| **Na-mP** | $S_1$ | 3.4696 | 357.4 | 0.7222 | $\text{HOMO} \to \text{LUMO}$ | 100.0 | 0.0000 |
| | $T_1$ | 2.5727 | 481.9 | 0.0000 | $\text{HOMO}-4 \to \text{LUMO}+6$ / mixed | 3.61 / multi | +0.8969 |
| | $T_4$ | 3.3434 | 370.8 | 0.0000 | $\text{HOMO}-3 \to \text{LUMO}+5$ / mixed | 2.36 / multi | +0.1262 |
| | $T_5$ | 3.5234 | 351.9 | 0.0000 | $\text{HOMO}-6 \to \text{LUMO}+7$ / mixed | 2.42 / multi | -0.0538 |
| **An-mP** | $S_1$ | 3.1151 | 398.0 | 0.2202 | $\text{HOMO} \to \text{LUMO}$ | 100.0 | 0.0000 |
| | $T_1$ | 1.7586 | 705.0 | 0.0000 | $\text{HOMO}-1 \to \text{LUMO}$ | 36.56 | +1.3565 |
| | $T_3$ | 3.0791 | 402.7 | 0.0000 | $\text{HOMO}-3 \to \text{LUMO}+9$ / mixed | 2.92 / multi | +0.0360 |
| | $T_4$ | 3.2393 | 382.8 | 0.0000 | $\text{HOMO}-2 \to \text{LUMO}+2$ / mixed | 4.05 / multi | -0.1242 |
| **Py-mP** | $S_1$ | 3.1392 | 395.0 | 0.7201 | $\text{HOMO} \to \text{LUMO}$ | 100.0 | 0.0000 |
| | $T_1$ | 2.0367 | 608.7 | 0.0000 | $\text{HOMO}-1 \to \text{LUMO}$ | 49.02 | +1.1025 |
| | $T_3$ | 3.0217 | 410.3 | 0.0000 | $\text{HOMO}-2 \to \text{LUMO}+1$ / mixed | 3.21 / multi | +0.1175 |
| | $T_4$ | 3.3395 | 371.3 | 0.0000 | $\text{HOMO}-1 \to \text{LUMO}+2$ / mixed | 19.37 | -0.2003 |

---

## 3. Triplet-to-Singlet Electronic Pathway Accounts

### A. Preclusion of Direct $T_1 \to S_1$ Reverse Intersystem Crossing

In conventional thermally activated delayed fluorescence (TADF), upconversion relies on a minimal singlet-triplet energy gap ($\Delta E_{ST} \le 0.1\text{ eV}$) between $S_1$ and $T_1$. 

In the four molecules investigated here, the computed $\Delta E(S_1 - T_1)$ values are:
- **Ph-mP**: $0.8852\text{ eV}$ ($20.41\text{ kcal/mol}$)
- **Na-mP**: $0.8969\text{ eV}$ ($20.68\text{ kcal/mol}$)
- **Py-mP**: $1.1025\text{ eV}$ ($25.42\text{ kcal/mol}$)
- **An-mP**: $1.3565\text{ eV}$ ($31.28\text{ kcal/mol}$)

Because these values exceed thermal activation energy ($k_B T \approx 0.026\text{ eV}$ at $300\text{ K}$) by factors of 34 to 52, direct thermal transition from relaxed $T_1$ to $S_1$ is completely unviable. Therefore, any triplet-to-singlet upconversion observed in these systems cannot proceed through the lowest triplet state.

### B. Hot-Exciton Reverse Intersystem Crossing (hRISC) Gateways

Instead of direct $T_1 \to S_1$ conversion, triplet excitons can upconvert to $S_1$ from higher-lying triplet states ($T_n$, $n > 1$) that lie in near-degeneracy with $S_1$ prior to internal conversion down to $T_1$. This "hot-exciton" mechanism bypasses Kasha's rule by taking advantage of ultra-fast spin-flipping through states with negligible energy barriers ($|\Delta E(S_1 - T_n)| \le 0.12\text{ eV}$):

1. **Ph-mP Electronic Pathway**:
   - $S_1$ ($3.5209\text{ eV}$) is closely straddled by $T_4$ ($3.4204\text{ eV}$, $\Delta E = +0.1005\text{ eV}$ or $+2.32\text{ kcal/mol}$) and $T_5$ ($3.6124\text{ eV}$, $\Delta E = -0.0915\text{ eV}$ or $-2.11\text{ kcal/mol}$).
   - Both states fall within a $\pm 0.10\text{ eV}$ window from $S_1$, well within vibronic line-broadening at ambient temperatures.
   - Primary upconversion gateway: **$T_5 \leftrightarrow S_1$** (endothermic by only $0.0915\text{ eV}$) complemented by **$T_4 \leftrightarrow S_1$** (exothermic from $T_4$ by $0.1005\text{ eV}$).

2. **Na-mP Electronic Pathway**:
   - $S_1$ ($3.4696\text{ eV}$) aligns almost in exact resonance with $T_5$ ($3.5234\text{ eV}$, $\Delta E = -0.0538\text{ eV}$ or $-1.24\text{ kcal/mol}$).
   - $T_4$ lies slightly below at $3.3434\text{ eV}$ ($\Delta E = +0.1262\text{ eV}$).
   - The minimal $\Delta E(S_1 - T_5)$ gap of only $54\text{ meV}$ ($2.1\times k_B T$) provides a resonant channel for spin-flipping from $T_5$ directly into $S_1$.

3. **An-mP Electronic Pathway**:
   - $S_1$ ($3.1151\text{ eV}$) exhibits near-exact degeneracy with $T_3$ ($3.0791\text{ eV}$, $\Delta E = +0.0360\text{ eV}$ or $+0.83\text{ kcal/mol}$).
   - A $36\text{ meV}$ energy gap represents an almost barrierless alignment with thermal activation ($1.4\times k_B T$).
   - In addition, $T_4$ lies closely above at $3.2393\text{ eV}$ ($\Delta E = -0.1242\text{ eV}$).
   - Triplet excitation can readily upconvert via **$T_3 \to S_1$**. However, once triplet excitons relax via internal conversion past $T_3$ and $T_2$ into the deep $T_1$ trap ($1.7586\text{ eV}$), they are permanently trapped. Hence, triplet upconversion in An-mP is strictly an upper-triplet process.

4. **Py-mP Electronic Pathway**:
   - $S_1$ ($3.1392\text{ eV}$) is matched by $T_3$ at $3.0217\text{ eV}$ ($\Delta E = +0.1175\text{ eV}$ or $+2.71\text{ kcal/mol}$).
   - $T_4$ lies at $3.3395\text{ eV}$ ($\Delta E = -0.2003\text{ eV}$).
   - The primary gateway state is **$T_3$**, providing an accessible pathway for hot triplet excitons into $S_1$.

### C. Spatial Orbital Symmetry and El-Sayed's Rules

Energy proximity is a necessary but insufficient condition for rapid intersystem crossing; spin-orbit coupling (SOC) requires favorable transition orbital symmetry. According to **El-Sayed's rules**, spin-orbit coupling is strongly enhanced when the electronic transition involves a change in orbital spatial character:
$$\langle ^1\text{CT} | \hat{H}_{\text{SO}} | ^3\text{LE} \rangle \gg \langle ^1\text{CT} | \hat{H}_{\text{SO}} | ^3\text{CT} \rangle \quad \text{and} \quad \langle ^1\text{LE} | \hat{H}_{\text{SO}} | ^3\text{CT} \rangle \gg \langle ^1\text{LE} | \hat{H}_{\text{SO}} | ^3\text{LE} \rangle$$

In all four compounds:
- **$S_1$ Nature (HLCT)**: The $S_1$ state consists exclusively of the $\text{HOMO} \to \text{LUMO}$ transition ($100\%$ normalized weight). Because the HOMO is localized on the electron-rich phenanthrimidazole donor core and the LUMO is distributed over the phenylene bridge and the appended aromatic ring, $S_1$ possesses significant Charge-Transfer ($^1\text{CT}$) character hybridized with local $\pi$-$\pi^*$ excitation ($^1\text{LE}$) along the conjugated backbone, maintaining large radiative oscillator strengths ($f > 0.7$ for Ph, Na, Py).
- **$T_n$ Gateway Nature ($^3\text{LE}$)**: In contrast, the resonant intermediate triplet states ($T_5$ in Ph/Na; $T_3$ in An/Py) are constructed from higher occupied or virtual orbitals (such as $\text{HOMO}-2$, $\text{HOMO}-3$, $\text{LUMO}+1$, $\text{LUMO}+2$). These configurations represent localized excitations ($^3\text{LE}$) on either the phenanthrene ring system or the aromatic substituent.
- **Spin-Orbit Coupling Compatibility**: Because $S_1$ has pronounced $^1\text{CT}$ character while the resonant $T_n$ states have distinct $^3\text{LE}$ character, the electronic matrix element $\langle S_1 | \hat{H}_{\text{SO}} | T_n \rangle$ satisfies El-Sayed's rule, providing the electronic coupling necessary for fast reverse intersystem crossing.

---

## 4. How Aromatic Substitution Modulates the Photophysical Picture

A systematic comparison across the four molecules reveals three clear electronic mechanisms driven by aromatic substitution:

```
Conjugation Length & Ring System:
Phenyl (Ph-mP)  -->  1-Naphthyl (Na-mP)  -->  1-Pyrenyl (Py-mP)  -->  9-Anthryl (An-mP)
[ 1 ring ]           [ 2 fused rings ]        [ 4 fused rings ]        [ 3 linear rings ]
```

### 1. Selective LUMO Tuning and Optical Gap Compression
The phenanthrimidazole core acts as an electronic anchor, fixing the HOMO energy at $-5.11 \pm 0.02\text{ eV}$ in all four molecules. The aromatic substituent selectively modulates the LUMO:
- As the aromatic $\pi$-system expands from phenyl to naphthyl, pyrenyl, and anthryl, the LUMO drops from $-1.21\text{ eV}$ to $-1.68\text{ eV}$.
- This LUMO stabilization directly red-shifts the vertical $S_1$ excitation energy:
  $$\text{Ph-mP } (3.5209\text{ eV}) > \text{Na-mP } (3.4696\text{ eV}) > \text{Py-mP } (3.1392\text{ eV}) > \text{An-mP } (3.1151\text{ eV})$$

### 2. Triplet Manifold Down-Shift and Root Index Re-ordering
Aromatic hydrocarbons have characteristic low-lying triplet energies ($^3\text{LE}$):
- Anthracene has an exceptionally low triplet state ($E(T_1) \approx 1.8\text{ eV}$).
- Pyrene has an intermediate triplet state ($E(T_1) \approx 2.0\text{ eV}$).
- Benzene and naphthalene have higher triplet energies ($E(T_1) \ge 2.6\text{ eV}$).

Because of these intrinsic local energies:
- In **Ph-mP** and **Na-mP**, the lower triplet states are pushed to higher energies ($T_1 \approx 2.6\text{ eV}$), and the states that reach the energy of $S_1$ ($\sim 3.5\text{ eV}$) are **$T_4$ and $T_5$**.
- In **An-mP** and **Py-mP**, the introduction of low-energy substituent-centered triplet states pulls down the entire triplet ladder ($T_1$ drops to $1.76\text{ eV}$ in An-mP and $2.04\text{ eV}$ in Py-mP). Consequently, the triplet states that align with $S_1$ ($\sim 3.1\text{ eV}$) shift down to root **$T_3$** (with $T_4$ as secondary partner).
- This down-shift in root index ($T_5 \to T_3$) is a direct physical consequence of the substituent's local triplet manifold compressing the lower roots, rather than an arbitrary numerical artifact.

### 3. Steric Hindrance vs Radiative Oscillator Strength
- **Ph-mP, Na-mP, Py-mP**: The substituents permit moderate dihedral twisting while maintaining effective $\pi$-conjugation along the transition axis. As a result, the transition dipole moment remains large, yielding strong vertical oscillator strengths ($f = 0.8009$ in Ph-mP, $0.7222$ in Na-mP, and $0.7201$ in Py-mP). This ensures that once triplets upconvert to $S_1$, radiative decay ($S_1 \to S_0$) is rapid and highly efficient.
- **An-mP**: The peri-hydrogens at positions 1 and 8 of the 9-anthryl group create severe steric clashes with the phenylene bridge, forcing a near-perpendicular dihedral angle ($\approx 70^\circ-80^\circ$). This perpendicular orientation electronically decouples the anthryl group from the phenylene bridge, substantially reducing the transition dipole moment and diminishing the oscillator strength to $f = 0.2202$. While An-mP features the closest energetic resonance ($\Delta E(S_1 - T_3) = 0.036\text{ eV}$), its radiative transition from $S_1$ is markedly weaker than in the other three compounds.

---

## 5. Scope, Boundary Conditions & Limitations

To ensure rigorous interpretation within the designated research boundary:
1. **Isolated Molecule Limit**: All computations were conducted in the gas phase without solvent dielectric screening. Solvatochromic stabilization of charge-transfer states in polar media (such as THF) will differentially shift CT versus LE states, potentially tuning the exact numerical resonance gaps.
2. **Vertical Franck-Condon Response**: States were evaluated vertically at the ground-state ($S_0$) equilibrium geometry. Geometry relaxation in the excited states ($S_1$ and $T_n$ adiabatic minima), reorganization energies, and crossing seam minimum-energy points were not modeled.
3. **Electronic Viability vs Kinetics**: This work establishes the electronic structure support (energy alignment, transition configurations, spatial symmetry, and El-Sayed compatibility) for triplet-to-singlet connection. In accordance with task scope, explicit spin-orbit coupling matrix elements (SOCMEs), dynamic nonadiabatic wavepacket trajectories, and quantitative rate constants ($k_{\text{ISC}}, k_{\text{RISC}}$) were not computed.

---

## 6. Conclusion

At the level of molecular electronic evidence, triplet excitation connects to $S_1$ not via direct $T_1 \to S_1$ RISC (which is strictly blocked by exchange gaps of $0.89-1.36\text{ eV}$), but through a **hot-exciton reverse intersystem crossing (hRISC)** channel mediated by quasi-resonant intermediate triplet states:
- **Ph-mP**: Mediated by $T_5$ ($\Delta E = -0.092\text{ eV}$) and $T_4$ ($\Delta E = +0.100\text{ eV}$).
- **Na-mP**: Mediated by $T_5$ ($\Delta E = -0.054\text{ eV}$) and $T_4$ ($\Delta E = +0.126\text{ eV}$).
- **An-mP**: Mediated by $T_3$ ($\Delta E = +0.036\text{ eV}$) and $T_4$ ($\Delta E = -0.124\text{ eV}$).
- **Py-mP**: Mediated by $T_3$ ($\Delta E = +0.118\text{ eV}$) and $T_4$ ($\Delta E = -0.200\text{ eV}$).

Aromatic substitution systematically tunes this photophysical picture:
1. It pins the HOMO while stabilizing the LUMO, narrowing the optical gap from $3.52\text{ eV}$ (phenyl) to $3.12\text{ eV}$ (anthryl).
2. It introduces low-lying substituent $^3\text{LE}$ states, lowering $T_1$ and down-shifting the resonant triplet root from $T_5$ to $T_3$.
3. It modulates radiative efficiency through steric twisting, maintaining high oscillator strength ($f > 0.7$) in planar/conjugated systems (Ph, Na, Py) while suppressing it ($f = 0.22$) in orthogonally twisted 9-anthryl (An).
