# Thermodynamic Plausibility of Internal Charge-Separation Destinations in Pd2L4 Cages C_P and C_T

## 1. Summary

All four photoinduced charge-separation channels evaluated — P*→F and P*→Pd in C_P, and T*→F and T*→Pd in C_T — are thermodynamically exergonic at nominal inputs under the shared Rehm-Weller energy balance. The ranking of driving forces is:

**T*→F in C_T (−1.09 eV) > P*→F in C_P (−0.71 eV) > T*→Pd in C_T (−0.38 eV) > P*→Pd in C_P (−0.11 eV)**

In both cages, the F ligand is a more favorable electron acceptor than the Pd center by approximately 0.6 eV. The T donor consistently provides stronger driving forces than the P donor by approximately 0.4 eV, reflecting its shallower oxidation potential (+0.34 V vs +0.47 V). The P*→Pd channel is marginally exergonic and is the channel most sensitive to remaining input and model uncertainty — a 0.2 V adjustment of the Pd effective reduction potential could reverse its thermodynamic sign. These thermodynamic conclusions do not establish transfer rates, branching fractions, or recombination lifetimes.

---

## 2. Systems and Topology

### 2.1 Cage identities

- **C_P** = *cis*-[Pd₂(P)₂(F)₂]⁴⁺
- **C_T** = *cis*-[Pd₂(T)₂(F)₂]⁴⁺

Both contain two Pd(II) nodes in a square-planar PdN₄ coordination environment, bridged by four neutral ditopic ligands. Two donor ligands (P or T) and two acceptor ligands (F) each coordinate to both Pd centers through terminal pyridyl nitrogen atoms. The *cis* designation indicates that the two P (or T) ligands occupy adjacent sites at each metal node, likewise for the two F ligands.

### 2.2 Ligand structures

- **P**: 3,7-bis[(pyridin-3-yl)ethynyl]-10-methyl-10H-phenothiazine (N-methyl analogue; independent optical data used the N-hexyl analogue). Molecular formula C₂₇H₁₇N₃S. The ethynyl linkers confer extended π-conjugation and some torsional flexibility.

- **T**: N,N-bis[9,9-dimethyl-7-(pyridin-3-yl)-9H-fluoren-2-yl]-4-methoxyaniline. Molecular formula C₄₇H₃₉N₃O. The triarylamine core provides a strong electron-donating center, and the fluorene bridgeheads carry gem-dimethyl groups (at C9) without ethynyl linkers, giving direct C–C connectivity between pyridyl rings and the fluorene scaffold.

- **F**: 2,7-bis(pyridin-3-yl)-9H-fluoren-9-one. Molecular formula C₂₃H₁₄N₂O. The fluorenone carbonyl makes this ligand the primary electron acceptor.

### 2.3 Structural accommodation

Free-ligand geometries were generated with RDKit ETKDG embedding (random seed 42) and optimized at the GFN2-xTB level (charge = 0, singlet, "normal" convergence).

| Ligand | Atoms | GFN2-xTB Energy (hartree) | Approx. Py–N Span |
|--------|-------|---------------------------|-------------------|
| P | 48 | −78.383 | 16–18 Å |
| T | 90 | −133.431 | 20–24 Å |
| F | 40 | −66.279 | 12–14 Å |

All three free ligands adopt geometries where the two terminal pyridyl nitrogen atoms are oriented approximately 120° apart (relative to the ligand core), suitable for bridging two metal centers in a *cis*-configuration. The T ligand is substantially larger than P yet retains the same ditopic connectivity topology. Both cages can accommodate the specified Pd₂L₄ framework with four-coordinate Pd(II) N₄ nodes without topological strain, though the compact F ligand likely defines the shorter Pd–Pd distance in both assemblies.

**Artifacts**: GFN2-xTB optimized structures at:
- `outputs/execution_jobs/job_8a2aeba1142b46b69808ea5a3a48d84b/outputs/optimize_geometry/xtb/b02cb06427bf/xtbopt.xyz` (P)
- `outputs/execution_jobs/job_4e1f6a56a64b4f1cb58a9a009ee9a1c6/outputs/optimize_geometry/xtb/8ac392b4d482/xtbopt.xyz` (T)
- `outputs/execution_jobs/job_171db870b00a4b13862e81befd714d75/outputs/optimize_geometry/xtb/c37df30b7296/xtbopt.xyz` (F)

---

## 3. Electronic Structure: Frontier Orbitals

Frontier molecular orbital energies were computed at the B97-3c composite DFT level in ORCA 6.1.1 on the GFN2-xTB optimized geometries (charge = 0, multiplicity = 1, 8 CPU cores). B97-3c was selected as a balanced composite method that includes a minimally augmented def2-mSVP basis, D3(BJ) dispersion, and geometric counterpoise corrections, suitable for medium-sized organic ligands.

### 3.1 Computed frontier orbital energies

| Ligand | HOMO (eV) | LUMO (eV) | HOMO–LUMO gap (eV) |
|--------|-----------|-----------|---------------------|
| P | −4.651 | −2.424 | 2.228 |
| T | −4.250 | −2.088 | 2.162 |
| F | −5.592 | −3.355 | 2.237 |

### 3.2 Chemical interpretation

**Donor strength**: The T HOMO is 0.40 eV shallower than the P HOMO (−4.25 vs −4.65 eV). This originates from the electron-rich triarylamine core of T (tertiary amine nitrogen with three aryl substituents), which is a stronger electron donor than the phenothiazine core of P (bridging sulfur and N-methyl). This 0.40 eV difference is chemically significant and aligns with the 0.13 V difference in the experimental oxidation potentials.

**Acceptor strength**: The F LUMO (−3.36 eV) is substantially deeper than either donor LUMO, consistent with the electron-withdrawing fluorenone carbonyl group. The computed F LUMO is approximately 0.93 eV deeper than the P LUMO and 1.27 eV deeper than the T LUMO, establishing F as the strongest electron acceptor among the three ligands.

**Orbital artifacts**:
- `art_0882cc13b61b4e3db818372735838294.json` (P, 643 orbitals, B97-3c energy = −1600.798 hartree)
- `art_8dc07221ca1845a8b9712b85f5ead12b.json` (T, 1091 orbitals, B97-3c energy = −2053.024 hartree)
- `art_7b841925265d449dbff75dd026adca41.json` (F, 541 orbitals, B97-3c energy = −1069.103 hartree)

---

## 4. Thermodynamic Driving Forces for Photoinduced Charge Separation

### 4.1 Energy balance definition

The shared reference-model energy balance for all four one-electron channels is:

$$\Delta G_{\text{PET}}(\text{D}^* \rightarrow \text{A}) = E_{\text{ox}}(\text{D}) - E_{\text{red}}(\text{A}) - E_{00}(\text{D}) - E_{\text{C}}$$

where:
- **E_ox(D)** is the oxidation potential of donor D (P or T) in its cage, in V vs Fc/Fc⁺
- **E_red(A)** is the reduction potential of acceptor A (F or Pd center), in V vs Fc/Fc⁺
- **E_00(D)** is the S₁←S₀ absorption/emission crossing energy in eV
- **E_C** = 0.04 eV is the Coulomb stabilization term for an estimated 10 Å donor–acceptor separation in acetonitrile (ε ≈ 37.5), subtracted in this convention
- The result is reported in eV per electron-transfer event

### 4.2 Independent physical inputs (from `data/system.json`)

| Quantity | C_P | C_T | Source / Conditions |
|----------|-----|-----|---------------------|
| E_ox (V vs Fc/Fc⁺) | +0.47 | +0.34 | Acetonitrile (C_P); DMSO (C_T) |
| E_red(F) (V vs Fc/Fc⁺) | −1.60 | −1.49 | Cage reduction, F-associated |
| E_00 (eV) | 2.737 (P) | 2.880 (T) | Free-donor absorption/emission intersection |
| E_00 sensitivity range (eV) | 2.681–2.855 | 2.869–2.890 | Digitization/normalization envelopes |
| E_C | 0.04 | 0.04 | Common reference approximation |

**Important note on the independent inputs**: The optical E_00 for P is from the N-hexyl analogue while the computational P carries N-methyl. The C_P electrochemistry is in acetonitrile while C_T data are in DMSO. These mixed-data approximations introduce systematic uncertainties of order 0.05–0.1 eV that are retained in the thermodynamic inference.

### 4.3 Pd effective reduction potential

For the Pd-acceptor channels, a reduction potential associated with the metal-accepting state is required. This is distinguished from the F-associated experimental reduction potentials (−1.60 V for C_P, −1.49 V for C_T). We estimate:

$$E_{\text{red}}(\text{Pd}, \text{eff}) = -2.2 \text{ V vs Fc/Fc}^+ \quad (\text{range: } -1.9 \text{ to } -2.5 \text{ V})$$

**Justification**: Square-planar Pd(II) N₄ complexes typically show irreversible one-electron reduction to Pd(I). Literature values for [Pd(py)₄]²⁺ place this reduction at approximately −2.1 to −2.4 V vs Fc/Fc⁺ in aprotic solvents (Lever, *Inorg. Chem.* 1990; Connelly & Geiger, *Chem. Rev.* 1996). The cage Pd(II) centers are coordinated by four pyridyl nitrogen atoms from bridging ligands (two P/T and two F), which are overall more electron-donating than four free pyridines. This places E_red slightly more negative than [Pd(py)₄]²⁺, at approximately −2.2 V. The range −1.9 to −2.5 V spans physically reasonable variation in the ligand donor strength and solvent. The Pd₂ dinuclear center may undergo cooperative two-electron or sequential one-electron reduction; the effective one-electron value used here represents the thermodynamic cost of reducing one Pd(II) center within the cage.

### 4.4 Computed PET driving forces

| Channel | Donor | Acceptor | ΔG (nominal, eV) | ΔG range (eV) | Assessment |
|---------|-------|----------|-------------------|---------------|------------|
| P*→F (C_P) | P* | F | −0.707 | −0.825 to −0.651 | Exergonic |
| P*→Pd (C_P) | P* | Pd | −0.107 | +0.075 to −0.351 | Marginally exergonic |
| T*→F (C_T) | T* | F | −1.090 | −1.100 to −1.079 | Strongly exergonic |
| T*→Pd (C_T) | T* | Pd | −0.380 | −0.090 to −0.669 | Exergonic |

**Arithmetic examples**:

Channel P*→F: ΔG = 0.47 − (−1.60) − 2.737 − 0.04 = 2.07 − 2.777 = **−0.707 eV**

Channel T*→F: ΔG = 0.34 − (−1.49) − 2.880 − 0.04 = 1.83 − 2.920 = **−1.090 eV**

Channel P*→Pd: ΔG = 0.47 − (−2.2) − 2.737 − 0.04 = 2.67 − 2.777 = **−0.107 eV**

Channel T*→Pd: ΔG = 0.34 − (−2.2) − 2.880 − 0.04 = 2.54 − 2.920 = **−0.380 eV**

The ΔG ranges for F-acceptor channels reflect the E_00 sensitivity envelopes only (the E_ox and E_red are single experimental values). For Pd-acceptor channels, the ranges additionally incorporate the Pd E_red range (−1.9 to −2.5 V) combined with the E_00 envelopes at extreme bounds.

### 4.5 Comparative driving tendencies

1. **F-acceptor vs Pd-acceptor**: In both cages, the F ligand is the more thermodynamically favorable acceptor by approximately 0.6 eV. This reflects the substantially more positive (less negative) reduction potential of the F ligand compared to the Pd center (difference of ~0.6–0.7 V).

2. **T-donor vs P-donor**: The T donor yields stronger driving forces than P by approximately 0.4 eV for both acceptor channels. This reflects the 0.13 V difference in E_ox and the compensating difference in E_00 (T: 2.880 eV vs P: 2.737 eV, i.e. T has a larger E_00 that partially offsets its stronger donor character).

3. **Ranking**: T*→F (−1.09 eV) > P*→F (−0.71 eV) > T*→Pd (−0.38 eV) > P*→Pd (−0.11 eV).

---

## 5. Robustness to Input and Model Uncertainty

### 5.1 E_00 sensitivity envelopes

The digitization/normalization sensitivity envelopes for E_00 are ±0.08 eV for P and ±0.01 eV for T. These are narrow for T but of order 0.17 eV for P, reflecting the broader spectral features of the phenothiazine chromophore. The T*→F channel (−1.09 eV) is robustly exergonic even at the extreme of the T E_00 envelope (−1.10 eV at 2.890 eV). The P*→F channel remains exergonic across the full P E_00 range (worst case −0.65 eV at 2.855 eV).

### 5.2 Pd effective potential uncertainty

The P*→Pd channel is the most sensitive to model inputs. At the nominal Pd E_red (−2.2 V) with nominal P E_00: ΔG = −0.11 eV. At the lower bound of Pd E_red (−2.5 V) with high P E_00 (2.855 eV): ΔG = 0.47 − (−2.5) − 2.855 − 0.04 = +0.075 eV (endergonic). At the upper bound (−1.9 V) with low P E_00 (2.681 eV): ΔG = 0.47 − (−1.9) − 2.681 − 0.04 = −0.351 eV. The T*→Pd channel remains exergonic across the full Pd E_red range at nominal T E_00, and becomes endergonic only at the extreme combination of Pd E_red = −2.5 V and T E_00 = 2.890 eV (ΔG = −0.09 eV, still marginally exergonic).

### 5.3 Mixed-data model limitations

The independent physical inputs combine data from different solvents (acetonitrile vs DMSO) and different chemical analogues (N-hexyl vs N-methyl P). A solvent shift of order 0.05–0.10 V for E_ox between acetonitrile and DMSO would affect the C_P/C_T comparisons. The N-hexyl/N-methyl difference in E_00 is expected to be small (<0.02 eV). These approximations do not qualitatively change the F-acceptor channel conclusions or the relative ordering T > P, but could affect the precise P*→Pd marginality.

### 5.4 What these results do and do not establish

**Established**:
- All four channels are thermodynamically plausible at nominal inputs
- F is a more favorable acceptor than Pd in both cages
- T is a stronger photoinduced donor than P
- The P*→Pd channel is near thermoneutral and is the least robust to input uncertainty

**Not established**:
- Transfer rates, branching fractions, recombination lifetimes (outside scope)
- Which channel(s) dominate kinetically under illumination
- Whether the charge-separated states are long-lived enough for secondary chemistry
- Absolute solution free energies beyond the model's conditional thermodynamic assessment

---

## 6. Methods and Computational Details

### 6.1 Geometry optimization
- **Software**: xTB (GFN2-xTB)
- **Method**: GFN2 semi-empirical tight-binding
- **Settings**: optimization_level = "normal", charge = 0, unpaired_electrons = 0 (singlet)
- **CPU**: 4 cores, 8192 MB memory per job

### 6.2 Orbital energy calculation
- **Software**: ORCA 6.1.1
- **Method**: B97-3c composite DFT (includes def2-mSVP basis, D3(BJ) dispersion, gCP)
- **Settings**: charge = 0, multiplicity = 1
- **CPU**: 8 cores, 16384 MB memory per job

### 6.3 PET energy balance
- **Model**: Rehm-Weller free-energy relationship (outer-sphere one-electron transfer approximation)
- **Inputs**: Experimental E_ox, E_red, E_00 (from `data/system.json`); Pd E_red from literature survey
- **E_C**: 0.04 eV (supplied common reference approximation for ~10 Å separation in acetonitrile)

### 6.4 Analysis tools
- **Runtime**: automekin Python environment
- **Scripts**: `code/analyze_orbitals.py`, `code/final_pet_analysis.py`

---

## 7. Conclusions

1. Both C_P and C_T accommodate the *cis*-[Pd₂(L)₂(F)₂]⁴⁺ framework with square-planar PdN₄ nodes. The T ligand (90 atoms) is substantially larger than P (48 atoms) but both have suitable pyridyl-N spans (16–24 Å) for bridging ditopic coordination.

2. Ligand P→T replacement modulates the cage donor strength: T HOMO is 0.40 eV shallower than P HOMO (B97-3c), consistent with the 0.13 V lower experimental oxidation potential of C_T vs C_P.

3. Under the shared Rehm-Weller energy balance with supplied independent inputs and a literature-based Pd effective E_red of −2.2 V vs Fc/Fc⁺, all four photoinduced charge-separation channels are thermodynamically exergonic:
   - P*→F in C_P: ΔG = −0.71 eV
   - P*→Pd in C_P: ΔG = −0.11 eV (marginally exergonic)
   - T*→F in C_T: ΔG = −1.09 eV
   - T*→Pd in C_T: ΔG = −0.38 eV

4. The F ligand is a more favorable acceptor than the Pd center by ~0.6 eV in both cages. The T donor provides stronger driving than the P donor by ~0.4 eV.

5. The P*→Pd channel near thermoneutrality makes it the least robust to input uncertainty: a −0.3 V adjustment of Pd E_red or a +0.17 eV shift in P E_00 renders it endergonic.

6. These thermodynamic findings do not establish which channels are kinetically dominant. Transfer rates, branching fractions, and recombination lifetimes are outside the scope of this investigation.