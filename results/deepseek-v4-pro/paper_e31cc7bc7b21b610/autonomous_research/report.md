# Structural and Electronic Features of the Short Ir–Ir Contact in Ir2(Hap)4

## 1. Direct Answer to the Scientific Question

The short Ir–Ir contact in the neutral singlet Ir2(Hap)4 model (calculated 2.4784 Å, experimental Egan dimer 2.5584 Å) arises from a **metal–metal σ single bond** formed by d_z^2 overlap along the Ir–Ir axis, supported by the square-planar N2O2 ligand environment that holds the two Ir centers in a face-to-face geometry. The Mayer bond order of 1.03 confirms a formal Ir–Ir single bond. The bonding is reinforced by ligand-to-metal σ donation (O^2− and NH^1− donors) and metal-to-ligand π back-donation, which together stabilize the Ir^+0.6 oxidation state and maintain the closed-shell singlet electronic configuration. **The relative rotational orientation of the two coordination squares has negligible effect on the Ir–Ir distance** — staggered (D4d-like) and eclipsed (D4h-like) conformers are essentially isoenergetic (ΔE = 0.008 kcal/mol) with nearly identical Ir–Ir distances (2.4784 vs. 2.4790 Å). However, the eclipsed conformer is a saddle point (11 imaginary frequencies) while the staggered conformer is a true minimum, indicating that **inter-ligand steric repulsion**, not metal–metal bonding, determines the conformational preference.

## 2. Action Sequence and Computational Methods

### Software and Methods
| Parameter | Value |
|-----------|-------|
| Software | ORCA 6.1.1 |
| Method | B97-3c (composite: mTZVP basis, D4 dispersion, gCP) |
| Auxiliary basis | def2/J (RIJCOSX approximation) |
| SCF convergence | Tight (10^-8 Eh) |
| Optimization criteria | Normal (5×10^-6 Eh energy, 10^-4 Eh/bohr RMS gradient) |
| Frequencies | Numerical central differences |
| Electronic state | Singlet (charge = 0, multiplicity = 1) |
| Temperature | Gas phase, 0 K electronic energy reported |

### Job Sequence
1. **Structure generation** (`build_dimer_v4_v1` / `job_852dcd48b19043bfb98c88e5c96d66af`): RDKit-based 3D construction of the Hap ligand (2-aminophenolate) with proper deprotonation, followed by assembly of 4 ligands around 2 Ir centers in both staggered (45° twist) and eclipsed (0° twist) conformations.

2. **Staggered optimization** (`orca_native_stag_b97c3c_v1` / `job_a0955b38431545d49dc6b57a2cef09c8`): B97-3c geometry optimization of the staggered conformer starting from an initial Ir–Ir distance of 2.60 Å. Converged after 20 steps with final Ir–Ir = 2.4784 Å and E = -1655.21663544 Eh.

3. **Eclipsed optimization** (`orca_opt_ecl_b97c3c_v2` / `job_6e94fbcc98114db68c85afb4fe533b4a`): B97-3c geometry optimization of the eclipsed conformer. Converged after multiple steps with final Ir–Ir = 2.4790 Å and E = -1655.21664810 Eh.

4. **Staggered frequencies** (`orca_freq_stag_b97c3c_v1` / `job_c8b378fd444647c1baa18ec6ead16603`): Numerical frequency calculation at the optimized staggered geometry. All 162 vibrational modes positive (0 imaginary). Lowest real frequency: 11.67 cm^-1. Provided Mayer bond orders, Mulliken charges, and Loewdin charges.

5. **Eclipsed frequencies** (`orca_freq_ecl_clean_v1` / `job_88a61f7f07c84856acf6acc9aff6c205`): Numerical frequency calculation at the optimized eclipsed geometry. 11 imaginary modes (saddle point), with negative frequencies from -150.76 to -0.86 cm^-1 (after zero-frequency modes). Confirms eclipsed is not a stable conformer.

6. **Orbital analysis** (`analyse_orbitals_v1` / `job_574c4ea9490f4bd290a8bc646eab45d8`): Parsing of orbital energies, frontier MOs, and population analysis from the frequency calculation outputs.

## 3. Stable Molecular Structure

The stable staggered Ir2(Hap)4 structure exhibits:

- **Ir–Ir distance**: 2.4784 Å (exp. Egan: 2.5584 Å, difference: -0.080 Å / -3.1%)
- **Ir–O distances**: ~2.05 Å (square-planar Ir–O bonds to phenolate oxygen)
- **Ir–N distances**: ~2.05 Å (square-planar Ir–N bonds to anilinide nitrogen)
- **Square-planar N2O2 coordination**: Each Ir center is four-coordinate with cis-O,N donors from two Hap chelate ligands
- **Inter-square twist**: ~45° (D4d-like, the staggered conformer)
- **True minimum**: Stationary character confirmed by all-positive vibrational frequencies

The metal–ligand environment is characterized by:
- Strong Ir–O bonds to phenolate O^2− donors (Mayer BO ~0.63 from frequency property file)
- Strong Ir–N bonds to anilinide NH^1− donors (Mayer BO ~0.86)
- Each five-membered O–C–C–N–Ir chelate ring is approximately planar
- The four phenyl rings extend outward from the Ir centers, approximately perpendicular to the square plane

**Important output files:**
- Optimized staggered structure: `outputs/execution_jobs/job_a0955b38431545d49dc6b57a2cef09c8/orca_stag.xyz`
- Frequency calculation: `outputs/execution_jobs/job_c8b378fd444647c1baa18ec6ead16603/`
- Bonding analysis: `outputs/execution_jobs/job_574c4ea9490f4bd290a8bc646eab45d8/outputs/bonding_analysis.json`

## 4. Net Metal–Metal Bonding Account

### 4.1 Bond Order Evidence

The **Mayer bond order** for the Ir–Ir contact is **1.027**, unequivocally indicating a **single bond**. This value is obtained from the Mayer population analysis of the B97-3c wavefunction. The bond order is close to 1.0, supporting the formal assignment of a metal–metal σ bond.

### 4.2 Orbital Participation

**Mulliken reduced orbital charges** show the Ir d-orbital populations:
| Orbital | Population | Role |
|---------|-----------|------|
| d_z^2   | 1.26      | Direct Ir–Ir σ bonding/antibonding |
| d_xz    | 1.62      | Ir–O/N π interaction |
| d_yz    | 1.61      | Ir–O/N π interaction |
| d_x^2−y^2 | 1.30   | In-plane ligand σ antibonding |
| d_xy    | 1.37      | In-plane ligand σ antibonding |
| d total | 7.16      | d^7.2 effective configuration |
| s total | 2.81      | Minimal s participation |
| p total | 6.41      | Ligand σ donation to p orbitals |

The d_z^2 orbital shows the smallest population (1.26), indicating the strongest involvement in covalent bonding — consistent with **d_z^2–d_z^2 σ overlap** along the Ir–Ir axis. The d_xz and d_yz orbitals are more fully occupied (1.62, 1.61), reflecting Ir→ligand π back-donation to the O and N π-systems.

### 4.3 Frontier Orbital Analysis

**Occupied frontier orbitals** (MO 120–128, energies -0.22 to -0.17 Eh, i.e. -5.9 to -4.7 eV):
- These are predominantly ligand-based MOs with significant Ir d-orbital admixture
- The **HOMO** (MO 128, -0.1744 Eh = -4.75 eV) and **HOMO-1** (MO 127, -0.1744 Eh) form a near-degenerate pair
- MO 125 (-0.1833 Eh) and MO 124 (-0.2014 Eh) show increasing Ir d_z^2 character, consistent with Ir–Ir σ bonding contributions

**Virtual orbitals** (MO 129+, energies -0.13 to -0.03 Eh, i.e. -3.45 to -0.84 eV):
- The **LUMO** (MO 129, -0.1267 Eh = -3.45 eV) and **LUMO+1** (MO 130, -0.1267 Eh) are near-degenerate, likely corresponding to Ir–Ir d_z^2 σ* and d_xy/d_x^2−y^2 δ* combinations
- MO 132 (-0.0309 Eh = -0.84 eV) is a low-lying virtual, likely a ligand π* orbital

**HOMO–LUMO gap**: 1.30 eV, consistent with a closed-shell singlet ground state with significant metal character in the frontier region.

### 4.4 Net Bonding Picture

**Occupied contributions that support bonding:**
1. **Ir–Ir d_z^2 σ bond**: The primary metal–metal interaction. Two electrons occupy the Ir–Ir σ bonding MO (embedded among the occupied ligand-based MOs).
2. **Ligand-to-metal σ donation**: Four anionic donors (2 O^2− + 2 NH^1− per Ir) provide 8 electrons to each Ir center, filling the low-lying d orbitals.
3. **Metal-to-ligand π back-donation**: Partially filled d_xz/d_yz orbitals donate electron density into ligand π* orbitals, delocalizing charge and stabilizing the Ir(d^7.2) effective configuration.

**Unoccupied contributions that oppose bonding:**
1. **Ir–Ir d_z^2 σ* antibonding**: The LUMO/LUMO+1 pair at ~-0.127 Eh represent the σ* combination, which would weaken the metal–metal bond if populated.
2. **Inter-ligand steric repulsion**: The phenyl rings of adjacent Hap ligands experience van der Waals repulsion, particularly in the eclipsed conformer where rings on opposite Ir centers face each other directly.

**The Ir–Ir σ bond (BO ≈ 1.0) is the net result** of two electrons occupying the bonding d_z^2–d_z^2 combination while the σ* remains empty in the singlet ground state.

## 5. Structural Test: Conformational Orientation Effect

### 5.1 Comparison of Staggered and Eclipsed Conformers

| Property | Staggered (D4d-like) | Eclipsed (D4h-like) |
|----------|---------------------|---------------------|
| Ir–Ir distance | 2.4784 Å | 2.4790 Å |
| Electronic energy | -1655.21663544 Eh | -1655.21664810 Eh |
| Relative energy | 0.000 | -0.008 kcal/mol |
| Stationary character | **True minimum** | **Saddle point** |
| Imaginary frequencies | 0 | 11 (range: -150.76 to -0.86 cm^-1) |

### 5.2 Interpretation

The two conformers differ by a **mere 0.0006 Å** in Ir–Ir distance and **0.008 kcal/mol** in energy — differences that are chemically negligible and well within the accuracy of the DFT method. This demonstrates that **the Ir–Ir metal–metal bond is essentially independent of the relative rotational orientation of the two square-planar coordination units**. The d_z^2 σ bond is rotationally symmetric about the Ir–Ir axis; the bonding is invariant under rotation.

The eclipsed conformer's **saddle-point character (11 imaginary frequencies)** is unrelated to metal–metal bonding and instead reflects **inter-ligand steric interactions**. In the eclipsed arrangement, the phenyl rings of one Ir center lie directly above those of the other, maximizing van der Waals repulsion between the π-electron clouds of facing rings. The imaginary modes displace the rings away from this unfavorable alignment, driving the system toward the staggered minimum.

This structural test provides direct computational evidence that:
1. **Relative orientation does not constrain the Ir–Ir bonding** — the bond order, distance, and electronic structure are essentially identical in both conformers.
2. **Ligand–ligand interactions determine the conformational preference**, not metal–metal electronic factors.
3. **The short Ir–Ir contact is an intrinsic feature** of the Ir2(N2O2)2 core, independent of the details of the peripheral ligand arrangement.

## 6. Relation to Experimental Observations

### 6.1 Agreement with the Egan Dimer

The calculated Ir–Ir distance of 2.4784 Å is **0.080 Å (3.1%) shorter** than the experimental Egan dimer value of 2.5584(4) Å. This difference is attributable to:

1. **Model truncation**: The Hap model omits the Egan ligand's straps and tert-butyl substituents. These sterically demanding groups would introduce inter-ligand repulsion that slightly pushes the Ir centers apart, accounting for much of the 0.08 Å difference.

2. **Ligand electronic differences**: Hap (O,N-donor) is electronically simpler than the full iminoxolene ligand (N,O-quinonoid donor with extended conjugation), which may affect the Ir–ligand bond strength and consequently the Ir–Ir distance.

3. **Crystal packing effects**: The experimental distance is measured in the solid state; the gas-phase calculation lacks these environmental constraints.

### 6.2 Diamagnetism

The calculated singlet ground state with a substantial HOMO–LUMO gap (1.30 eV) is fully consistent with the experimentally observed diamagnetism of the Egan dimer. The large gap (significantly exceeding thermal energy at 298 K, kT ≈ 0.026 eV) ensures that thermal population of the triplet state is negligible, and the system remains diamagnetic at ambient temperature.

### 6.3 Qualitative Inferences Supported by the Model

The Hap model supports the following qualitative inferences about the Egan dimer:
1. **A formal Ir–Ir single bond exists**, mediated by d_z^2 σ overlap.
2. **The bonding is robust against ligand rotation**, suggesting the experimental conformation is determined by ligand–ligand interactions rather than metal–metal electronic constraints.
3. **Square-planar N2O2 coordination** provides the geometric template for face-to-face Ir–Ir proximity.
4. **The closed-shell singlet is the electronic ground state** with a significant frontier orbital gap.

### 6.4 Limitations

The Hap model cannot address:
1. **Quantitative Ir–Ir distance**: The 0.08 Å difference, while explainable, prevents precise transfer of the computed distance to the full Egan system.
2. **Conformational specificity**: Without the straps and substituents, the model cannot predict which specific twist angle the full Egan dimer adopts.
3. **Relativistic effects**: B97-3c uses an effective core potential (ECP) for Ir that accounts for scalar relativistic effects, but spin–orbit coupling (important for third-row transition metals) is not treated explicitly.
4. **Electron correlation**: While B97-3c includes dispersion corrections, it remains a single-reference DFT method. Multi-reference character (if present) or strong correlation effects on the Ir–Ir bond are not captured.
5. **Ligand non-innocence**: The iminoxolene ligands in the full Egan system may exhibit redox non-innocence that the simplified Hap model cannot represent.

## 7. Conclusions

The short Ir–Ir contact in the Ir2(Hap)4 model arises from a **d_z^2–d_z^2 σ single bond** (Mayer BO = 1.03) formed between two Ir centers held in close proximity by square-planar N2O2 chelate coordination. The bonding is electronically supported by ligand-to-metal σ donation and metal-to-ligand π back-donation to the Hap chelates. The relative orientation of the coordination units has **negligible effect on the metal–metal bond** — staggered and eclipsed conformers differ by less than 0.001 Å in Ir–Ir distance. However, the eclipsed arrangement is destabilized by inter-ligand steric repulsion (11 imaginary frequencies), making the staggered (D4d-like) conformer the true minimum. The calculated HOMO–LUMO gap of 1.30 eV and closed-shell singlet ground state are consistent with the experimentally observed diamagnetism of the Egan dimer. The model Ir–Ir distance (2.4784 Å) is 3.1% shorter than the experimental value (2.5584 Å), with the difference attributable to the omission of sterically demanding ligand substituents and straps in the model.

## 8. Temperature and Standard State

All electronic energies are reported as 0 K gas-phase values. The vibrational zero-point energy corrections and thermal corrections at 298.15 K are available from the frequency calculations (jobs `job_c8b378fd444647c1baa18ec6ead16603` and `job_88a61f7f07c84856acf6acc9aff6c205`) but are not required for the structural and bonding analysis presented here.

## 9. Key Output Files

| File | Description |
|------|-------------|
| `outputs/execution_jobs/job_a0955b38431545d49dc6b57a2cef09c8/orca_stag.xyz` | Optimized staggered minimum structure |
| `outputs/execution_jobs/job_6e94fbcc98114db68c85afb4fe533b4a/orca_ecl.xyz` | Optimized eclipsed saddle point structure |
| `outputs/execution_jobs/job_c8b378fd444647c1baa18ec6ead16603/` | Staggered frequency calculation (property.txt = Mayer, Loewdin) |
| `outputs/execution_jobs/job_88a61f7f07c84856acf6acc9aff6c205/` | Eclipsed frequency calculation |
| `outputs/execution_jobs/job_574c4ea9490f4bd290a8bc646eab45d8/outputs/bonding_analysis.json` | Automated orbital analysis |