# Ground-state electronic structure and oxidation-state interpretation of complex4 (C87H72Cl2N2NiO)

## Direct answer

**Ground state.** Isolated neutral complex4 is a **closed-shell singlet (S = 0)** with a **tetragonally distorted octahedral Ni coordination**: two *trans* axial chlorides (Ni–Cl 2.233 Å, Cl–Ni–Cl 172.8°) and an equatorial N2C2 donor plane (Ni–N ≈ 1.99 Å, Ni–C ≈ 1.92 Å; the trans pairs N7–Ni–C49 and N9–Ni–C59 are at 176.6°). The triplet is **+23.8 kcal/mol** above the singlet at r2SCAN-3c (+20.2 kcal/mol at GFN2-xTB; +25.1 kcal/mol at TPSSh/def2-TZVPP-D4), and the quintet is ~+55 kcal/mol (GFN2-xTB). The singlet–triplet margin (>20 kcal/mol ≈ 0.9 eV) is far larger than the spread between the three levels of theory, so the **singlet is the robust ground state** of the isolated molecule.

**Bonding model.** The bonding is highly covalent and delocalized. Mayer bond orders (r2SCAN-3c singlet): **Ni–C 1.00** (C49 0.995, C59 1.008) > **Ni–Cl 0.97** > **Ni–N 0.65**. QTAIM bond critical points: Ni–C ρ = 0.126 e/bohr³ with the smallest positive Laplacian (+0.10 au) — the most covalent Ni–ligand bond; Ni–Cl ρ = 0.077, ∇²ρ = +0.185 — polarized closed-shell with a sizable covalent component; Ni–N ρ = 0.089, ∇²ρ = +0.367 — the most polar donor–acceptor bonds, carrying most of the ligand charge (Löwdin N −0.665). Within the macrocycle, C49–C33/C59–C17 show clear partial-double character (ρ = 0.32, ∇²ρ = −0.94; Wiberg 1.33 at GFN2-xTB) — a metallacyclopentadiene-like delocalization over the Ni–C–C–C–C ring — and C91=O is a normal carbonyl (Mayer 1.96, ρ = 0.394, ∇²ρ = −0.140).

**Oxidation-state interpretation.** The self-consistent **formal account is Ni(II) (d8)**: two chloride anions (X-type) plus a **neutral** N2C2 macrocycle (two pyridine/amine-type N donors, two neutral alkene-type carba donors, one ketone O) give a neutral complex. The competing bookkeeping — carbanion C donors making the macrocycle a dianion and the metal Ni(IV) (d6) — is **excluded by the computed evidence**: the carba donors carry ≈0 Löwdin charge (−0.013, not −1), the Ni 3d Löwdin population is **8.50 electrons** (d8-like, not d6), Ni–C bonds are covalent single bonds (Mayer ≈ 1.0), and the axial Ni–Cl distance (2.233 Å) is typical of Ni(II)–Cl. At the same time, **no unique *physical* oxidation state is measurable**: the metal's net charge is near zero (Löwdin +0.34; GFN2-xTB CM5 −0.16) and the 3d population is fractional (8.50). "Ni(II)" is the correct formal label; the actual electronic structure is that of a strongly covalent, delocalized d8 center, far from ionic Ni²⁺ or Ni⁴⁺.

## What was done (action sequence, software, methods, parameters)

1. **Structure elucidation from adjacency** (managed analysis program `code/analyze_and_build_v2.py`, RDKit 2025.09.5 in the `core` runtime): parsed `data/complex4_identity.json` (165 atoms, 185 bonds), confirmed the Ni coordination set {Cl3, Cl5, N7, N9, C49, C59}, the two pyrrole rings, the Ni–C49–C33–C17–C59 metallacycle fused to two benzo rings, and the meso carbonyl C91=O75 bridging C40/C42 (21 SSSR rings: 18 six-membered + 3 five-membered). Generated a 3D start structure (ETKDGv3, seed 0xC0FFEE + UFF, with Ni repositioned onto the N2C2 donor plane and Cl on the axial normal). → `outputs/execution_jobs/job_2057060c227c4f01aa88c1f75d7127f8/outputs/complex4_start_v2.xyz`, `.../structure_report_v2.json`.
2. **Spin-state screening** (GFN2-xTB, `optimize_geometry` action, charge 0, unpaired electrons 0/2/4, optimization_level tight): E(singlet) = −247.243374 Ha, E(triplet) = −247.211199 Ha, E(quintet) = −247.156184 Ha.
3. **DFT optimization** (ORCA 6.1.1, `optimize_geometry` action, r2SCAN-3c, charge 0, multiplicity 1 and 3, Normal convergence, max 150 steps, 16 cores/40 GiB): E(singlet) = −5971.642382 Ha; E(triplet) = −5971.604505 Ha (both converged).
4. **Functional cross-check** (ORCA, `calculate_energy`, TPSSh/def2-TZVPP + D4 on the r2SCAN-3c geometries): E(singlet) = −5974.428123 Ha; E(triplet) = −5974.388056 Ha.
5. **Bonding analysis of the singlet** (all on the r2SCAN-3c optimized structure/density): Mayer bond orders (`calculate_bond_orders`, min BO 0.05), Löwdin charges (`calculate_atomic_charges`), Kohn–Sham orbitals (`calculate_orbitals`), SCF density (`calculate_correlated_electron_density`, 678 electrons confirmed) → wfn export (`export_electron_density_grid`) → QTAIM critical points (`analyze_electron_density_topology`, critic2), and a native ORCA deck (`code/gen_orca_pop_input.py` → `orca_pop_singlet.inp`, run with `submit_native_job`) printing **Löwdin reduced orbital populations** (Ni s 6.293, p 12.874, **d 8.496**).
6. **Consolidation** (`code/consolidate_evidence.py`): all numbers above were cross-checked and assembled into `outputs/execution_jobs/job_b896866cc9064b65afc32b566aec7c11/outputs/dft_evidence_summary.json`.

### Spin-gap arithmetic (E_triplet − E_singlet)

| Level | Singlet (Ha) | Triplet (Ha) | Δ (Ha) | Δ (kcal/mol) |
|---|---|---|---|---|
| GFN2-xTB (optimized) | −247.243374 | −247.211199 | +0.032175 | **+20.19** |
| r2SCAN-3c (optimized) | −5971.642382 | −5971.604505 | +0.037878 | **+23.77** |
| TPSSh/def2-TZVPP-D4 (SP) | −5974.428123 | −5974.388056 | +0.040067 | **+25.14** |

(1 Ha = 627.509 kcal/mol. Quintet − singlet at GFN2-xTB: +0.087190 Ha = +54.71 kcal/mol.)

## Key intermediate results

- **Composition/identity preserved**: 165 atoms, C87H72Cl2N2NiO, charge 0, in every optimized structure; 678 electrons = 2 × 339 occupied Kohn–Sham orbitals (closed shell).
- **Geometry (r2SCAN-3c singlet)**: Ni–Cl 2.233/2.233 Å; Ni–N7 1.989, Ni–N9 1.988 Å; Ni–C49 1.921, Ni–C59 1.920 Å; C91–O 1.230 Å; C49–C33 1.382 Å (partial double), C33–C17 1.416 Å.
- **Mayer bond orders**: Ni–C 0.995/1.008; Ni–Cl 0.971/0.966; Ni–N 0.647/0.647; C91–O 1.961; N7–C10 1.353 (pyridine-type N=C); N7–C40 1.444; C49–C33 0.869; C33–C17 1.107.
- **Löwdin charges**: Ni +0.337; Cl −0.122/−0.122; N7/N9 −0.665; C49/C59 −0.013; O75 −0.454; C91 +0.298. (GFN2-xTB CM5: Ni −0.159, Cl −0.30, N −0.08, C49/C59 +0.06 — same qualitative picture, different partition.)
- **Ni Löwdin reduced orbital populations**: s 6.293, p 12.874, **d 8.496** (dz² 1.579, dxz 1.697, dyz 1.863, dx²−y² 1.864, dxy 1.493).
- **QTAIM BCPs**: Ni–C ρ 0.126 / ∇²ρ +0.101; Ni–Cl ρ 0.077 / ∇²ρ +0.185; Ni–N ρ 0.089 / ∇²ρ +0.367; C49–C33 ρ 0.321 / ∇²ρ −0.939; C91–O ρ 0.394 / ∇²ρ −0.140 (all au).
- **Frontier orbitals**: HOMO −5.069 eV, LUMO −3.868 eV, KS gap 1.201 eV (r2SCAN-3c).
- **Triplet character** (GFN2-xTB): one Ni–C contact breaks (Wiberg 0.29, 2.13 Å) and Cl–Ni–Cl bends to 145° — the open-shell state destabilizes the strong equatorial Ni–C bonding, reinforcing the singlet preference.

## Interpretation (formal bookkeeping vs fractional populations)

*Formal count (integer bookkeeping).* Chlorides are X-type anions (−1 each). The macrocycle admits a **neutral** Lewis structure consistent with the computed bond pattern (N7=C10/N9=C34, C49=C33/C59=C17 partial doubles in the metallacycle, C91=O; all atoms with normal valences, no N–H or donor C–H). Charge neutrality then requires **Ni(+2), d8**. The alternative scheme — treating C49/C59 as carbanions (macrocycle dianion) — would force **Ni(IV), d6**; it is rejected because (i) the carba donors carry ≈0 charge, (ii) the Ni 3d population is 8.50, not ≈6, (iii) Ni–C Mayer ≈ 1.0 is a covalent single bond, and (iv) axial Ni–Cl 2.233 Å is Ni(II)-like.

*Fractional (computed) picture.* Every actual descriptor is continuous: Löwdin Ni +0.34 (CM5 −0.16), N −0.67, Cl −0.12; Ni 3d population 8.50. The gap between "formal +2" and "computed ≈0" is the signature of strong covalent/delocalized bonding — exactly what the Mayer/QTAIM analysis shows. **The oxidation state is therefore a formal label (Ni(II)); the physical charge on nickel is near zero and no operationally measurable oxidation state beyond the formal account is defined by the electronic evidence.**

## Output files (evidence paths)

- Start structure & connectivity analysis: `outputs/execution_jobs/job_2057060c227c4f01aa88c1f75d7127f8/outputs/complex4_start_v2.xyz`, `.../structure_report_v2.json`
- xTB optimizations & bonding: `outputs/execution_results/831d3dd8584bb319897ccce6cc0efc3a2590d306ea57bb574d35bcc7fc17bd48.json` (S), `.../f324a48635ad8b0ed237c3b62967a7756cf56ca43df3f5fcdb0e2da0e41091e5.json` (T), `.../2202051754cb1b3c1d84796810528c5a0d32c6efa8c5e2be8c9b3c24ab5f6735.json` (Q); `outputs/execution_jobs/job_add27822d95441f696c45a7490428710/outputs/xtb_bonding_analysis.json`
- r2SCAN-3c optimizations: `outputs/execution_results/b33f64de13dc36423bc538426f0432ba770e9d102f9c2af41260b9b4b9fd81b7.json` (S), `.../f4f8fda6c4b220d05d9753afe83374b18c7b13d75eca2cdad1f5f45b55434bad.json` (T); structures `outputs/execution_jobs/job_429d83b142214553ad75d8b09fae7e69/_tool_artifacts/objects/art_57736f6507f848b08bf1739e112c3557.json`, `outputs/execution_jobs/job_c647e0facd354256a1bc38f7afef35f8/_tool_artifacts/objects/art_1a95c2694af84e568d3a7436aab699d7.json`
- TPSSh single points: `outputs/execution_results/d5e11edc096199d9bfd4f490b92e6d0339393632cddfacaa64abf93aa6b09095.json` (S), `.../1d58533b0b694b5d4a07a620d82b994f13ceb56d4607326838f9bdb783001170.json` (T)
- Bonding analyses: `outputs/execution_jobs/job_80ad6ff6b21641f896c3a176ac191224/_tool_artifacts/objects/art_9aa8919afb3a49cbb1c530130395352a.json` (Mayer), `outputs/execution_jobs/job_86e1070749cb4f9e96c134302485492b/_tool_artifacts/objects/art_5fd212c3285843ca98d621b1f2d2dbef.json` (Löwdin), `outputs/execution_jobs/job_559106101ebb474c9138b7b8d023d3d5/_tool_artifacts/objects/art_56d22854dc444fca97ea8220ff4ac190.json` (orbitals), `outputs/execution_jobs/job_ca2c80285c324475ab5f95eb7bceb4b4/_tool_artifacts/objects/art_a5bc606b38304082aac86d204d1dd520.json` (QTAIM)
- Native population run: `outputs/execution_jobs/job_ac2fcc54c3c44c9cbe5376591deeab46/outputs/orca_pop_singlet.inp` (input), `outputs/execution_jobs/job_1d506f17a8d84811b8a15de5bd171015/stdout.log` (output with Ni 3d population)
- Consolidated summary: `outputs/execution_jobs/job_b896866cc9064b65afc32b566aec7c11/outputs/dft_evidence_summary.json`
- Analysis programs: `code/analyze_and_build.py`, `code/analyze_and_build_v2.py`, `code/analyze_xtb_bonding.py`, `code/gen_orca_pop_input.py`, `code/consolidate_evidence.py`

## Limitations

- All energies are 0 K electronic energies of the **isolated gas-phase molecule**: no zero-point/thermal terms and no solvation or condensed-phase effects (per task scope; any medium extension would be a separate labeled model).
- Spin gaps come from Kohn–Sham DFT (two functionals) plus GFN2-xTB screening; the ±5 kcal/mol spread bounds the method uncertainty but is not a formal error bar.
- No Hessian/frequency runs: the stationary points are verified by optimizer convergence only.
- Population analyses (Löwdin, CM5) and Mayer indices are partition/basis-dependent; NPA/NBO was not available. Absolute charges should be read comparatively.
- MO coefficients were not exported, so per-orbital metal/ligand composition was not decomposed; the Ni 3d count rests on the Löwdin reduced orbital populations.
- QTAIM search covered bond critical points only (no ring/cage CPs, so the Poincaré–Hopf sum check does not apply).
- No multireference diagnostics (e.g., CASSCF) were computed; the large closed-shell gap and method-consistent behavior argue against strong multireference character but do not prove it.
- Withdrawn exploratory route: RDKit `rdDetermineBonds` could not assign Lewis bond orders for this metal-adjacent framework; all bonding conclusions were therefore established by the quantum-chemical calculations themselves.
