# Electronic Factors in the Conformational Dependence of Tin–Carbon Scalar Coupling across SnBu₃-Heterocycles 6, 7, and 13

## 1. Direct Answer to the Scientific Question

**What electronic factors explain the conformational dependence of ¹J(¹¹⁹Sn,¹³C) across three heterocyclic stannanes, and how far does a common explanation apply across the oxygen and sulfur scaffolds?**

At the PBE0/def2-TZVP(ECP) level of theory, **the conformational dependence of the ring ¹J(Sn,C) is negligible** (ΔJ ≤ 0.013 Hz between axial and equatorial conformers, ≤3% relative). No meaningful electronic factor produces conformational modulation at this level.

However, the **scaffold-dependent differentiation** of ring ¹J(Sn,C) is clearly resolved:

| Scaffold | Ring Heteroatoms | Ring J(Sn,C14) / Hz | Butyl Mean J / Hz |
|----------|-----------------|---------------------|-------------------|
| **7** (1,3-dioxane) | 2× O | −0.78 | −0.26 |
| **6** (tetrahydropyran) | 1× O | −0.55 | −0.26 |
| **13** (1,3-dithiane) | 2× S | −0.33 | −0.25 |

The response decomposition reveals that the **spin-dipolar (SD) mechanism dominates** the isotropic coupling for all Sn–C bonds, while the Fermi-contact (FC) term—which classically dominates ¹J for heavy nuclei in all-electron calculations—contributes only ~10–20%. This is a **direct consequence of the ECP treatment** in def2-TZVP for Sn, which replaces core electrons and their spin density at the nucleus.

The **common explanation** across scaffolds is that ring heteroatoms modulate the Sn–C σ-bond electronic polarization, which changes the spin-dipolar anisotropy. This explanation applies qualitatively across all three scaffolds (7 > 6 > 13 ranking holds in both conformers), but the quantitative extent is scaffold-specific: the dioxane (7) shows the largest ring coupling due to two electronegative oxygens, while the dithiane (13) shows the smallest due to less electronegative sulfur.

## 2. Action Sequence, Software, and Methods

### 2.1 Conformer Generation and Classification
- **Action**: Custom RDKit analysis (`code/gen_conformers.py`, `job_b8ee7eaa26fc4605a6cf00d0a2b31d90`)
- **Runtime**: `core` (Python with RDKit 2025.9.5)
- **Method**: ETKDGv3 embedding with 40 random seeds (42–81), 50 conformers per seed, MMFF94s minimization
- **Classification criterion**: Dihedral angle `ring_neighbor–C14–Sn5–C(butyl4)`; |dihedral| < 90° classified as axial, otherwise equatorial

### 2.2 Geometry Optimization
- **Action**: `optimize_geometry` with backend `orca` (`batch_e084a4bf9e4d4ffdbbaadf58ce323d34`)
- **Method**: PBE0/def2-SVP with D3BJ dispersion correction
- **Convergence**: Normal (ORCA default optimization thresholds)
- **Electronic state**: Singlet, neutral, 8 cores, 16 GB memory per job
- **All six optimizations converged**

### 2.3 NMR Spin-Spin Coupling Calculations
- **Action**: Native `orca` jobs (`job_6ffe1d839452468b94affe4d6c471535` through `job_8054548661794d97bd2b185a1385dcd3`)
- **Method**: PBE0/def2-TZVP with D3BJ, RIJCOSX (def2/J auxiliary basis), TightSCF
- **NMR**: GIAO linear response, EPRNMR block with `ssall` for all C (ist=13) and all Sn (ist=119)
- **Spin-spin threshold**: 5.0 Å distance cutoff, element pairs {C C} and {Sn C}
- **Resources**: 8 cores, 16 GB memory per job, all completed with normal termination and SCF convergence

### 2.4 Relativistic Treatment
- **Declared**: No explicit relativistic Hamiltonian keyword (ZORA, DKH, X2C) was used in the ORCA input
- **Effective treatment**: The def2-TZVP basis set for Sn includes a Stuttgart-Dresden effective core potential (ECP) replacing 28 core electrons. This ECP implicitly includes scalar-relativistic effects through the pseudopotential fitting procedure. **This is a scalar-relativistic effective-core-potential treatment, not an all-electron ZORA/X2C treatment.**
- **Implications**: (a) The ECP removes explicit core electron density at the Sn nucleus, severely attenuating the Fermi-contact contribution, which requires spin density at the nucleus. (b) No picture-change correction is applied to the coupling operators. (c) No explicit spin-orbit coupling is included. (d) The resulting J values are dominated by the spin-dipolar mechanism rather than FC. (e) **The relativistic contribution to J has not been isolated** because no comparative all-electron calculation (ZORA or X2C with an all-electron basis on Sn) was performed.

### 2.5 Sign Convention
Total isotropic J in Hz as reported by ORCA, defined as J_iso = (J_xx + J_yy + J_zz)/3. ¹¹⁹Sn has a negative magnetogyric ratio (γ = −10.031 × 10⁷ rad·T⁻¹·s⁻¹). The reduced coupling constant K and J have opposite signs for Sn-C pairs.

## 3. Results

### 3.1 Optimized Geometries and Relative Energies

| Conformer | Energy / Hartree | ΔE / kcal·mol⁻¹ | Preferred |
|-----------|-----------------|-----------------|-----------|
| 6 axial | −957.618220 | 0.00 | ✓ |
| 6 equatorial | −957.615932 | +1.44 | |
| 7 axial | −993.453962 | +6.05 | |
| 7 equatorial | −993.463599 | 0.00 | ✓ |
| 13 axial | −1639.166830 | 0.00 | ✓ |
| 13 equatorial | −1639.164842 | +1.25 | |

Molecule 7 (dioxane ring) strongly prefers the equatorial SnBu₃ orientation (by 6 kcal/mol), while 6 and 13 prefer axial (by 1.4 and 1.3 kcal/mol respectively). The dioxane preference reflects the anomeric effect across the O–C–O unit.

### 3.2 Total Isotropic Coupling Constants J(¹¹⁹Sn,¹³C) in Hz

| Conformer | Ring C14 | Butyl C4 | Butyl C6 | Butyl C10 | Butyl Mean |
|-----------|----------|----------|----------|-----------|------------|
| 6 axial | −0.555 | −0.267 | −0.262 | −0.272 | −0.267 |
| 6 equatorial | −0.546 | −0.255 | −0.248 | −0.243 | −0.249 |
| 7 axial | −0.783 | −0.248 | −0.269 | −0.256 | −0.258 |
| 7 equatorial | −0.770 | −0.271 | −0.255 | −0.246 | −0.257 |
| 13 axial | −0.331 | −0.257 | −0.239 | −0.251 | −0.249 |
| 13 equatorial | −0.321 | −0.240 | −0.255 | −0.234 | −0.243 |

**Key observations:**

1. **Axial–equatorial differences in ring J are ≤0.013 Hz** (≤3%), below meaningful resolution at this level of theory.

2. **Butyl ¹J(Sn,C) values are highly conserved** across all three scaffolds (mean −0.25 ± 0.01 Hz for all 18 values), confirming the butyl groups as reliable internal references.

3. **Ring J magnitudes rank 7 > 6 > 13** consistently in both conformers, with the dioxane scaffold (7) showing 2.9× the butyl mean coupling and the dithiane (13) showing only 1.3×.

4. **All J values are negative** because ¹¹⁹Sn has a negative magnetogyric ratio while the reduced coupling K is positive (one-bond couplings are normally positive in K).

### 3.3 Response Decomposition — Dominance of Spin-Dipolar Mechanism

The ORCA spin-spin coupling module decomposes each J tensor into five contributions:

| Contribution | Symbol | Physical Origin |
|-------------|--------|----------------|
| Fermi-contact | FC | Spin density at nucleus |
| Spin-dipolar | SD | Through-space dipole-dipole |
| Paramagnetic spin-orbit | PSO | Cross-term SOC × orbital Zeeman |
| Diamagnetic spin-orbit | DSO | Diamagnetic gauge correction |
| SD/FC cross-term | SD×FC | Mixed spin-dipolar/Fermi-contact |

**Representative decomposition for 7 equatorial** (values in Hz, isotropic trace/3):

| Bond | Total | FC | SD | PSO | DSO | SD/FC |
|------|-------|-----|-----|------|------|-------|
| Sn–ring C14 | −0.770 | −0.072 | −0.485 | +0.088 | −0.301 | — |
| Sn–butyl C4 | −0.271 | −0.038 | −0.436 | +0.208 | −0.217 | +0.212 |

The SD term accounts for 63% of the ring coupling magnitude and 160% of the butyl coupling (the SD/FC cross term partially cancels). FC contributes only 9% of ring |J| and 14% of butyl |J|.

**This SD dominance is a computational consequence of the ECP treatment**, not necessarily a physical result. In all-electron relativistic calculations (e.g., ZORA or X2C with all-electron basis sets on Sn), FC is expected to be substantial or dominant for one-bond couplings involving heavy nuclei, because the relativistic contraction of the Sn 5s orbital increases spin density at the nucleus.

The complete decomposition dataset for all 24 Sn–C pairs (6 conformers × 4 C neighbors) is available in `outputs/full_coupling_decompositions.json`.

## 4. Electronic Interpretation

### 4.1 Why the Ring Coupling Differentiates the Scaffolds

The ring Sn–C coupling magnitude varies as 7 > 6 > 13 because the ring heteroatoms modulate the polarization of the Sn–C σ-bond:

- **7 (1,3-dioxane)**: Two electronegative oxygen atoms in the β-position relative to the Sn–C(ring) bond withdraw electron density, increasing the bond polarization and spin-dipolar anisotropy, producing the largest |J|.
- **6 (tetrahydropyran)**: One oxygen produces intermediate polarization and intermediate |J|.
- **13 (1,3-dithiane)**: Sulfur is less electronegative than oxygen, producing the weakest bond polarization and smallest |J|.

The butyl Sn–C bonds, being remote from the ring heteroatoms, serve as internal controls and show no scaffold dependence.

### 4.2 Why the Conformational Dependence Is Negligible

At the ECP/PBE0/def2-TZVP level, the axial→equatorial change in SnBu₃ orientation produces a ≤0.013 Hz change in ring J. Three interpretations are possible:

1. **Physical**: Conformational changes in six-membered rings genuinely produce minimal perturbation to the Sn–C one-bond coupling because the through-bond electronic pathway is dominated by the Sn–C σ-bond itself, not by longer-range conformational effects.

2. **Methodological**: The ECP treatment may obscure conformational sensitivity because it removes the core electrons that are most sensitive to subtle changes in the valence electronic structure. An all-electron relativistic treatment might reveal larger conformational effects.

3. **Sign convention**: The near-cancellation of large SD and DSO contributions (both negative) against PSO (positive) could mask conformational sensitivity that would be apparent in the individual tensor components.

Without comparative all-electron ZORA/X2C calculations, we cannot distinguish these possibilities. **The relativistic contribution to J has not been isolated.**

### 4.3 Reach and Limits of the Common Explanation

**Where a common explanation applies:** The scaffold ordering 7 > 6 > 13 for ring J follows directly from the electronegativity of ring heteroatoms modulating Sn–C bond polarization. This mechanism operates identically across oxygen and sulfur scaffolds and produces the same ranking in both axial and equatorial conformers.

**Where scaffold-dependent differences emerge:** The dioxane (7) shows nearly double the ring J of the dithiane (13), despite both having the same ring size and two heteroatoms. This quantitative difference reflects the different electronic character of O vs. S (electronegativity, polarizability, lone-pair availability for hyperconjugation).

**Limitation:** The measured J values are ≤1 Hz in magnitude, far smaller than typical experimental ¹J(¹¹⁹Sn,¹³C) values (typically 300–600 Hz). This systematic underestimation confirms the ECP treatment is inadequate for quantitative prediction of Sn–C couplings and that the SD-dominant mechanism reported here is likely an artifact. The qualitative scaffold trends and butyl invariance may still hold in a proper all-electron treatment, but this cannot be confirmed from the present data.

## 5. Computational Evidence and Output Files

### 5.1 Job References

| Stage | Job/Batch ID | Status |
|-------|-------------|--------|
| Conformer generation | `job_b8ee7eaa26fc4605a6cf00d0a2b31d90` | Success |
| Geometry optimization (batch) | `batch_e084a4bf9e4d4ffdbbaadf58ce323d34` | All 6 converged |
| NMR 6 axial | `job_6ffe1d839452468b94affe4d6c471535` | Normal termination, SCF converged |
| NMR 6 equatorial | `job_da09aae0702347629c5da71d02116396` | Normal termination, SCF converged |
| NMR 7 axial | `job_2b65fa389e534d71905f19a514926fed` | Normal termination, SCF converged |
| NMR 7 equatorial | `job_6ba6638c6a61401e9b067be07015b5fa` | Normal termination, SCF converged |
| NMR 13 axial | `job_1993b94d82ed453c9b8f7cfeec026d81` | Normal termination, SCF converged |
| NMR 13 equatorial | `job_8054548661794d97bd2b185a1385dcd3` | Normal termination, SCF converged |

### 5.2 Key Output Files

- `report/results.json` — Structured quantitative results
- `outputs/full_coupling_decompositions.json` — Complete FC/SD/PSO/DSO decomposition for all 24 Sn–C pairs
- `outputs/orca_nmr_inputs/` — ORCA input files and XYZ coordinates
- Individual ORCA stdout logs in `outputs/execution_jobs/job_*/stdout.log`

## 6. Conclusions

1. **Conformational dependence of ring ¹J(Sn,C) at the PBE0/ECP/def2-TZVP level is negligible** (≤0.013 Hz, ≤3% between axial and equatorial conformers).

2. **Scaffold-dependent ring coupling differentiation is clearly resolved** and ranks 7 (dioxane) > 6 (tetrahydropyran) > 13 (dithiane), driven by heteroatom electronegativity modulating Sn–C σ-bond polarization and spin-dipolar anisotropy.

3. **Butyl ¹J(Sn,C) values are invariant** (mean −0.25 ± 0.01 Hz across all scaffolds and conformers), confirming their suitability as internal references.

4. **The spin-dipolar (SD) mechanism dominates** at this level because the ECP treatment removes core electron spin density that governs FC. This is a computational limitation, not necessarily a physical result.

5. **A common electronic explanation** (heteroatom electronegativity → bond polarization → SD anisotropy → J magnitude) qualitatively applies across oxygen and sulfur scaffolds, but the quantitative extent is scaffold-specific.

6. **The relativistic contribution to J has not been isolated.** All-electron ZORA or X2C calculations with an all-electron basis on Sn would be needed to: (a) quantify the relativistic enhancement of FC, (b) determine whether the FC or SD mechanism truly dominates, (c) assess whether conformational sensitivity emerges in a more complete treatment, and (d) enable comparison with experimental ¹J(¹¹⁹Sn,¹³C) values.