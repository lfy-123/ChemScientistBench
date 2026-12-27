# Research Report: Structural and Electronic Features of the Short Ir–Ir Contact in Ir₂(Hap)₄

## Model Identity and Scope

**Model:** Ir₂(Hap)₄, C₂₄H₂₀Ir₂N₄O₄, 54 atoms. The Hap ligand is the truncated core of the full Egan bidentate iminoxolene ligand, retaining the O–donor, N–donor, and aromatic ring framework but omitting straps and tBu substituents. This model represents the essential coordination environment and is not the full Egan complex.

**Electronic state:** Neutral, charge 0, multiplicity 1 (closed-shell singlet) throughout. Stability verified (internal, real-to-complex, and RKS-to-UKS tests at both DFT minima).

**Method:** PBE0-D3(BJ)/def2-SVP, Gaussian 16 C.01; def2-ECP on Ir (60-electron ECP, scalar relativistic); Int=UltraFine; SCF=(XQC,MaxCycle=400,Tight); unscaled harmonic frequencies; RRHO thermochemistry at 298.15 K, 1 atm ideal gas. Bonding analysis: PySCF 2.13.1 RKS PBE0/def2-SVP with density fitting and Lowdin population basis. No explicit spin-orbit coupling.

**Experimental reference:** Egan dimer Ir–Ir = 2.5584(4) Å, diamagnetic.

---

## 1. Structure and Metal–Ligand Environment

### Staggered minimum (global minimum)

PBE0-D3(BJ)/def2-SVP optimization from the tw90 xTB-preoptimized start converged to a staggered structure with **N₄–Ir1–Ir2–N₂₈ dihedral = −90.13°**.

| Quantity | Value |
|---|---|
| Ir–Ir distance | **2.5083 Å** |
| E(SCF) | −1652.74683777 Eh |
| G(298 K, 1 atm) | −1652.398813 Eh |
| Imaginary frequencies | **0** |
| Lowest real frequency | 3.73 cm⁻¹ |

Metal–ligand environment per Ir (square-planar N₂O₂):
- Ir–N ≈ 1.936 Å (×2); Ir–O ≈ 2.004 Å (×2)
- O–Ir–O ≈ 172.6°; N–Ir–N ≈ 168.6° (nearly linear trans pairs)
- Ir displaced 0.16 Å out of its N₂O₂ plane **toward** the partner Ir
- N₂O₂ planes parallel, centroid separation ≈ 2.83 Å
- Ligand metrics: C–O ≈ 1.304 Å, C–N ≈ 1.354 Å (quinonoid/iminoxolene character)

**No bridging or apical donor contacts:** shortest trans-unit donor distance 3.31 Å; Mayer bond orders to opposite-unit donors <0.05. The N₂O₂ clamp preorganizes the metals but does not bridge them.

The tw0-start DFT run collapsed to this same staggered minimum (Ir–Ir 2.5086 Å, twist −90.15°), confirming the eclipsed arrangement is not a local DFT minimum on the unbiased surface.

### Second minimum (~75° twist)

Optimization from the tw45 start converged to a distinct minimum at **twist −75.28°**:

| Quantity | Value |
|---|---|
| Ir–Ir distance | 2.5138 Å |
| E(SCF) | −1652.74674875 Eh |
| G(298 K, 1 atm) | −1652.398402 Eh |
| ΔE vs staggered | +0.056 kcal/mol |
| ΔG vs staggered | +0.26 kcal/mol |
| Imaginary frequencies | **0** |

Confirmed by independent Freq-only job on the optimized geometry (same E, same lowest frequency 4.67 cm⁻¹). Effectively degenerate with the staggered minimum; the two structures differ in dihedral by 15° and in Ir–Ir by 0.5 pm.

---

## 2. Net Metal–Metal Bonding Account

### Electronic stability

Both minima are stable closed-shell singlets. Internal stability, real-to-complex rotation, and RKS-to-UKS perturbation tests all pass, confirming the closed-shell description is appropriate.

### Bond orders

| Index | Staggered | Twisted (~75°) |
|---|---|---|
| Mayer Ir–Ir | 0.790 | 0.776 |
| Wiberg–Lowdin Ir–Ir | 0.865 | 0.864 |
| dσ–dσ Wiberg–Lowdin | 0.248 | 0.248 |
| dπ–dπ Wiberg–Lowdin | 0.121 | — |
| s/p–dσ mixing | ~0.13 | — |
| dδ–dδ Wiberg–Lowdin | ~0.003 | — |

Bond orders near 0.8–0.9 are consistent with a single Ir–Ir bond. The dominant contribution to the Wiberg–Lowdin index is dσ–dσ (0.248), with significant s/p–dσ cross terms (~0.13) from relativistic s/p mixing into the Ir valence d manifold.

### Channel decomposition (matched-d signed intermetal density)

Decomposition of occupied MOs into σ (dz²), π (dxz, dyz), and δ (dxy, dx²−y²) channels relative to the Ir–Ir axis:

| Channel | Net density | Bonding part | Antibonding part | Assessment |
|---|---|---|---|---|
| σ | **+0.49** | +0.91 | −0.42 | **Net bonding** |
| π | **−0.43** | +0.89 | −1.32 | **Net antibonding** |
| δ | **~+0.01** | +1.49 | −1.48 | Cancels |

The σ channel is net bonding because the σ-bonding MO (HOMO−23/HOMO−22, ~67% Ir d, ~−0.365 Eh) is occupied while σ* (LUMO+2, ~50% Ir d, ~38% ligand) is empty.

The π channel is net antibonding because both the π-bonding and π*-antibonding MOs are occupied. The iminoxolene ligands mix strongly (~60–75% ligand C/N/O) into the dxz/dyz manifold, filling both π and π* symmetry MOs, with the antibonding component dominating.

The δ channel nearly cancels because δ and δ* are both filled with near-equal occupation.

**Key conclusion:** Only the σ channel provides net bonding. The π and δ channels are occupied throughout (fully filled even when formally antibonding), so the net bonding reduces to the unique occupied/empty pair in the σ manifold.

### HOMO–LUMO gap

- Staggered minimum: **2.44 eV** (HOMO −0.202 Eh, LUMO −0.114 Eh)
- Second minimum: **2.39 eV**
- Eclipsed saddle: 1.90 eV (compressed by orientation forcing)

### Ir–Ir stretch mode

| Structure | ν(Ir–Ir) | μ (amu) | k (mdyn/Å) |
|---|---|---|---|
| Staggered | 156.8 cm⁻¹ | 16.17 | **0.2342** |
| Second minimum | 156.4 cm⁻¹ | — | 0.2321 |
| Eclipsed saddle | 141.1 cm⁻¹ | 23.99 | 0.2812 |

The force constant 0.23 mdyn/Å is small, consistent with a weak single bond. By comparison, strong Ir–Ir multiply-bonded dimers have force constants in the range 1–3 mdyn/Å.

---

## 3. Orientation Test: How the Relative Arrangement Constrains the Account

### Eclipsed symmetric stationary point

Optimization from the eclipsed xTB start with Gaussian default symmetry converged to a **second-order saddle**:

| Quantity | Value |
|---|---|
| Ir–Ir distance | 2.6518 Å |
| E(SCF) | −1652.73462559 Eh |
| ΔE vs staggered | **+7.7 kcal/mol** |
| Imaginary modes | 2 (at −43.04 and −32.26 cm⁻¹) |
| HOMO–LUMO gap | 1.90 eV |

**Character of imaginary modes:** Dominant atoms are peripheral aromatic H atoms (Ir squared-displacement share 0.012 and 0.003 respectively). These are ligand-framework torsional modes, not Ir–Ir stretch. The saddle is on the torsional coordinate, not along the Ir–Ir axis.

This point was confirmed by an independent constrained-dihedral route (frozen donor dihedrals D 4 1 2 28 F and D 3 1 2 27 F): E = −1652.73462481 Eh, identical to within 8×10⁻⁷ Eh, same two imaginary frequencies.

### Constrained 45° point

Frozen-dihedral optimization at ~45° yields a **constrained-relaxed point**, not a genuine minimum:

| Quantity | Value |
|---|---|
| Ir–Ir distance | 2.5459 Å |
| Twist | −46.6° |
| ΔE vs staggered | +1.25 kcal/mol |
| HOMO–LUMO gap | 2.25 eV |
| Lowest mode | 4.70 cm⁻¹ |

This is reported as a constrained structure, not a free conformer.

### Orientation–property trend

Moving from staggered to eclipsed: Ir–Ir lengthens by 0.14 Å, the electronic energy rises by 7.7 kcal/mol, and the HOMO–LUMO gap compresses by 0.54 eV. The constraint on what is mechanistically responsible: the π* MOs are ligand-mixed and their occupation pattern depends on how well the two N₂O₂ units overlap when rotated. In the staggered arrangement the dxz/dyz channels from the two halves are misaligned, reducing the π* antibonding density and thereby allowing the net σ bond to dominate. In the eclipsed arrangement the π channels are aligned, raising π* antibonding density and lengthening/weakening the Ir–Ir bond.

---

## 4. Constrained Distance Scan

Six PBE0-D3(BJ)/def2-SVP constrained Ir–Ir scan points from the staggered minimum. Unit B (Ir2 + ligands 3/4 + N–H atoms) translated rigidly along the Ir–Ir axis to the target, then all DOF relaxed with only the Ir–Ir distance frozen.

All six points converged (normal termination, optimization_converged = true).

| d(Ir–Ir) Å | E(SCF) Eh | ΔE kcal/mol |
|---|---|---|
| 2.30 | −1652.73443314 | +7.78 |
| 2.40 | −1652.74391559 | +1.83 |
| **2.508 (min)** | **−1652.74683777** | **0.00** |
| 2.60 | −1652.74522392 | +1.01 |
| 2.75 | −1652.73866109 | +5.13 |
| 2.95 | −1652.72813529 | +11.73 |
| 3.20 | −1652.71221561 | +21.73 |

The scan shows a clear potential energy well: steeply repulsive at compression (wall character from d orbital repulsion), minimum near 2.508 Å, and monotonically rising on extension (loss of σ bonding and dispersion). This confirms the Ir–Ir interaction is a genuine PES minimum, not a geometry-forced contact.

---

## 5. Relation to Experimental Observation

The experimental Egan dimer has Ir–Ir = 2.5584(4) Å and is diamagnetic. The model gives:

- Ir–Ir = 2.508 Å (0.050 Å shorter than experiment)
- Mayer bond order 0.79, Wiberg–Lowdin 0.86 (single-bond-like)
- Force constant 0.23 mdyn/Å (weak)
- Closed-shell singlet ground state (consistent with diamagnetism)
- Potential well confirmed by scan

The model qualitatively supports a Ir–Ir single bond assignment. The 0.050 Å discrepancy is consistent with the following model limitations:
1. **Truncated Hap core** (no straps, no tBu): crystal packing and steric effects of the full ligand are absent
2. **Gas phase** vs crystal: intermolecular forces in the solid likely stretch the Ir–Ir contact slightly
3. **def2-SVP** basis: inadequate description of the diffuse Ir d tail; def2-TZVP typically gives longer metal–metal distances
4. **No explicit SOC**: spin-orbit coupling in 5d metals (Ir, Z=77) affects d-orbital energies and may push the minimum to longer distances
5. **PBE0 functional**: systematic DFT errors in predicting metal–metal distances

Stronger conclusions (unique experimental bond order, quantitative distance agreement) are beyond the scope of this model.

---

## 6. Limitations

1. Truncated Hap ligand: straps and tBu substituents absent
2. Gas-phase only: no crystal packing, solvent, or counter-ions
3. def2-SVP basis: moderate; larger basis needed for quantitative accuracy
4. PBE0 functional only: other functionals not tested
5. Scalar relativistic ECP without explicit SOC: SOC affects d-orbital splitting in 5d metals
6. Population-representation dependence: Mulliken occupied overlap population total negative (−0.314) conflicts with channel-level σ/π assignments; Lowdin decomposition used as primary evidence; NBO/QTAIM not computed
7. Single spin state: triplet and open-shell singlet not investigated
8. Finite orientation test: three points only; complete orientational surface not mapped
9. Constrained scan: rigid initial displacement; not a fully relaxed PES
10. Dispersion not separately decomposed: D3BJ included in all energies but contribution to Ir–Ir binding not quantified separately

---

## Calculation Artifacts

All native inputs, outputs, and structures are preserved at their original paths under `outputs/execution_jobs/<job_id>/`. Key paths:

- Staggered minimum structure: `outputs/execution_jobs/job_8ff3b4afeb144fe0be1800ba8673d0ff/outputs/dft_tw90_opt.xyz`
- Second minimum structure: `outputs/execution_jobs/job_464b2134c83d40be9ae5456a0d1987d6/outputs/dft_tw45_opt.xyz`
- Eclipsed saddle structure: `outputs/execution_jobs/job_1b458ba17a3c4b25b6e82d74130bad09/outputs/dft_ecl_sym_opt.xyz`
- Bonding analysis (staggered): `outputs/execution_jobs/job_0dc1da5839f24db092deef78f95e16c0/outputs/bonding_tw90min.json`
- Channel decomposition (staggered): `outputs/execution_jobs/job_3d2035610b264c30b28d56bb259d4eb7/outputs/channels_tw90min.json`
- Mode analysis: `outputs/execution_jobs/job_9a437a06d24e48f882221e77060ebe68/outputs/mode_analysis.json`
- Scan energies (d230/d240/d260): `outputs/execution_jobs/job_3db1c51313e349c5b7fb9eb8be5e5c19/outputs/scan_energies_partial.json`
- Scan energy d275: `outputs/execution_jobs/job_91b15747c53c4e9d94603717eb462db7/outputs/scan_energies_d275.json`
- Scan energy d295: `outputs/execution_jobs/job_1495798540b54685b57f1a0a7ab3be09/outputs/scan_energies_d295.json`
- Scan energy d320: `outputs/execution_jobs/job_7bed1101db02432db208fd7631994c26/outputs/scan_energies_d320.json`
