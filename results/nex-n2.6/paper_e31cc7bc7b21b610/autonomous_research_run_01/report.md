# What holds the short Ir–Ir contact together in Ir₂(Hap)₄?

**Paper:** `paper_e31cc7bc7b21b610` · **Model:** neutral singlet Ir₂(Hap)₄ (C24H20Ir2N4O4, 54 atoms, connectivity from `data/Hap_core_identity.json`) · **Full machine-readable record:** `report/results.json`

---

## 1. Direct answer

In the gas-phase neutral singlet Ir₂(Hap)₄ model, the short Ir–Ir contact is a **genuine, formally single metal–metal bond between two low-spin Ir(II) d⁷ centers**, embedded in a very specific ligand-imposed geometry:

- **Structure (r²SCAN-3c optimization, verified minimum):** Ir–Ir = **2.5003 Å** (second independent optimization: 2.4991 Å) versus the experimental Egan value **2.5584(4) Å** — reproduced to 0.058 Å. Each Ir is **five-coordinate**: an N2O2 basal plane (Ir–N 1.952 Å, Ir–O 2.023 Å, O–Ir–N bite 79.9°) plus the *other Ir as the apical fifth donor* (Ir protrudes 0.194 Å out of its N2O2 plane). The two coordination planes are **parallel** (inter-plane angle 0.24°) and **staggered by ~90°** (twist 90.8° / 89.5° in the two optimizations). Harmonic Hessian: **0 imaginary modes** (ZPE 0.401884 Eh; G−E(el) 0.346805 Eh at 298.15 K).
- **Bonding account (wavefunction analysis validated against ORCA's own printed bond orders, at r²SCAN-3c, r²SCAN/def2-TZVP and PBE0/def2-TZVP):**
  - Mulliken d-population **6.99–7.19 e⁻ per Ir** → Ir(II) d⁷–d⁷; Ir Mulliken charges +0.54 to +0.72.
  - **Mayer bond order Ir–Ir = 1.128 / 0.951 / 0.930** (three levels) — a single bond, not a multiple bond.
  - The net bonding is carried by a **deeply occupied, ~91 %-metal Ir–Ir σ(dz²–dz²) bonding MO at ≈ −9 eV** plus smaller filled **π-type** Ir–Ir bonding orbitals. Channel decomposition of the occupied overlap population (r²SCAN/def2-TZVP): **σ +0.263, π +0.182, δ −0.009, ligand-dominated +0.002 e⁻** (total +0.44 e⁻). The **δ channel is net-nonbonding because both δ and δ\*** combinations are filled.
  - **Ligands participate strongly:** frontier orbitals are 25–75 % ligand (HOMO/HOMO−1 are mixed Ir–Ir π/ligand orbitals, 42 % metal); the low-lying **unoccupied** antibonding acceptors — LUMO/LUMO+1 (−3.58 eV, mixed M–L π\*, 34 % metal) and LUMO+2 (−3.41 eV, Ir–Ir σ\*, 59 % metal) — **remain empty**, which is why the net bond order stays near 1.
  - EDA-NOCV between the two neutral doublet Ir(Hap)₂ units: ΔE_int = −363.3 kcal/mol (electrostatic −473.9, Pauli +1790.7, orbital −1212.8, ΔE₀(XC) −458.9, dispersion −6.5 kcal/mol); leading NOCV channels ±1.00e (−237.5), ±0.97e (−210.3), ±0.88e (−97.7 kcal/mol). *Supplementary only — this fragment interaction includes ligand–ligand contacts and is not a unique Ir–Ir bond energy.*
- **Finite orientation test (constrained r²SCAN-3c optimizations at fixed O–Ir1–Ir2–O dihedral):** the **~90° staggered arrangement is the minimum**; eclipsing all four anionic donor pairs and the aromatic rings costs **+113.4 kcal/mol at 0°** (Ir–Ir stretched to 2.683 Å) and **+125.4 kcal/mol at 180°**, with +89.8 (30°), +71.1 (60°), +1.5 kcal/mol (120°). Crucially, the **Mayer bond order only falls from 1.13 to 0.97** across the whole scan — the bond persists at every orientation.

**Conclusion:** the short contact reflects a **robust Ir–Ir σ bond (formal order ~1) reinforced by π contributions in a ligand-rich, redox-non-innocent environment**, while the *geometry* of the contact — parallel planes, ~90° stagger — is **constrained by inter-unit donor/ring repulsion**, not by torsionally rigid multiple bonding (refuting a Re2Cl8-type δ-bond picture). The closed-shell singlet (gap 1.4–2.4 eV, all electrons paired) is consistent with the reported **diamagnetism**; other spin states were outside the allowed scope, so no singlet–triplet ordering is claimed. No global-minimum claim is made: two independent starting basins were checked and both converged to the same motif.

---

## 2. Objects

| id | object | charge/mult | notes |
|---|---|---|---|
| `obj_egan_exp` | Experimental Egan dimer, Ir₂(strapped bis-iminoxolene)₂, C88H104Ir2N4O12 | 0 / 1 | X-ray Ir–Ir 2.5584(4) Å; diamagnetic (observations only) |
| `obj_model` | Neutral singlet Ir₂(Hap)₄, C24H20Ir2N4O4 | 0 / 1 | Hap = C6H5NO aminophenolate/iminoxolene; straps/tBu removed; atom numbering of the supplied connectivity preserved |
| `obj_optF` / `obj_optA` | r²SCAN-3c optimized structures from the two screening basins | 0 / 1 | same motif; ΔE = 0.065 kcal/mol |
| `obj_scan` | Five dihedral-constrained optimizations (0/30/60/120/180°) | 0 / 1 | constrained stationary points (residual force along the fixed dihedral only) |

## 3. Action sequence, software and parameters

1. **Build** (`code/build_structure.py`, RDKit 2025.09.5 / numpy 2.4.6, managed Python job): ETKDG embed of Hap⁻, Kabsch rigid placement of four ligands around two Ir (idealized N2O2, Ir–Ir 2.60 Å) + unbiased full-molecule ETKDG starts → 7 candidates, formula verified.
2. **Screen** (xTB 6.7.1, GFN2, `--opt tight`, 7 parallel jobs): two basins — low (Ir–Ir 2.553–2.555 Å, Wiberg 0.70) and high (2.663 Å, +1.2 kcal/mol).
3. **Optimize** (ORCA 6.1.1, `! r2SCAN-3c Opt TightOpt`, def2-mTZVP + D3(BJ) + gCP, def2-ECP-60MDF on Ir; PAL32/PAL16, %maxcore 3500, MaxIter 150): both basins → same motif, Ir–Ir 2.5003/2.4991 Å.
4. **Frequencies** (ORCA, `! r2SCAN-3c Freq`, 31 cores): 0 imaginary modes; ZPE and 298.15 K Gibbs correction.
5. **Reorient + single points** (rigid proper rotation: Ir1 at origin, Ir2 on +z, unit-1 O donor on +x; energy reproduced to 7.5×10⁻⁵ Eh): `! r2SCAN def2-TZVP D3BJ` and `! PBE0 def2-TZVP D3BJ RIJCOSX`.
6. **Wavefunction export + analysis** (`orca_2json` MOCoefficients/Basisset/S; `code/mo_analysis.py` managed Python job): atom-level Mayer bond orders (ORCA convention, exact match to ORCA's printed values), Mulliken charges/d-populations (ECP-reduced valences), per-MO signed Mulliken overlap populations OP(Ir1–Ir2) = 2·occ·Σ C C S with σ/π/δ attribution over all occupied MOs, frontier-MO composition including unoccupied orbitals.
7. **EDA-NOCV** (ORCA, `! r2SCAN def2-TZVP D3BJ EDA`, two neutral doublet Ir(Hap)₂ fragments, FRAG1_SF=TRUE).
8. **Torsion test** (`code/make_scan_geometries.py`, `code/scan_*.inp`, `code/process_scan.py`): unit 2 rotated about the Ir–Ir axis; constrained optimizations with `%geom Constraints { D 22 0 1 35 C }` (0-based O_A–Ir1–Ir2–O_C); PAL8; achieved dihedrals within 0.01° of targets.

Resources (from managed job records): 47 engine starts, ≈55 700 s wall, ≈170.5 core-hours (48-core / 204800 MB envelope).

## 4. Key intermediate results

**Structure** (`outputs/analysis/geom_optF.json`, `geom_optA.json`):

| quantity | opt_F | opt_A |
|---|---|---|
| Ir–Ir (Å) | 2.5003 | 2.4991 |
| twist (°) | 90.8 | 89.5 |
| inter-plane angle (°) | 0.24 | ~0 |
| Ir–N / Ir–O mean (Å) | 1.952 / 2.023 | — |
| E (Eh, incl. D3+gCP) | −1655.229492 | −1655.229388 |

**Bonding** (`outputs/analysis/mo_summary_sp3c.json`, `mo_summary_sptz.json`, `mo_summary_sppbe0.json`, `frontier_mos_sp3c.csv`):

| quantity | r²SCAN-3c | r²SCAN/TZ | PBE0/TZ |
|---|---|---|---|
| Mayer BO Ir–Ir | 1.128 | 0.951 | 0.930 |
| d-population per Ir | 6.99 | 7.19 | 7.16 |
| Ir Mulliken charge | +0.72 | +0.54 | — |
| gap (eV) | 1.38 | 1.39 | 2.43 |

**Torsion scan** (`outputs/analysis/torsion_scan.json`):

| dihedral target (°) | achieved (°) | Ir–Ir (Å) | ΔE (kcal/mol) | Mayer BO |
|---|---|---|---|---|
| 0 | 0.0 | 2.683 | +113.4 | 0.972 |
| 30 | 30.0 | 2.589 | +89.8 | 1.001 |
| 60 | 60.0 | 2.541 | +71.1 | 1.110 |
| 89.1 (unconstrained opt) | 89.1 | 2.500 | 0 | 1.128 |
| 120 | 120.0 | 2.521 | +1.5 | 1.110 |
| 180 | 180.0 | 2.575 | +125.4 | 1.000 |

## 5. Relation to experiment and model limits

The truncated model reproduces the experimental short contact to 0.058 Å and rationalizes it as an Ir(II)–Ir(II) σ bond with π reinforcement; the ~90° staggered parallel-plane motif is the energetic consequence of keeping the four anionic donors and aromatic rings of the two units apart. Limits: straps/tBu groups and crystal packing omitted; gas phase; scalar-relativistic ECP without SOC; single spin state (scope); Mulliken/Mayer partition sensitivity (Mayer validated against ORCA output; the signed overlap population changes sign between the smallest and larger basis and is used only qualitatively); EDA includes ligand–ligand contacts; the torsion test is finite (5 points + optimum, not a complete surface; 30/60° points sit in higher constrained minima than 120°, reflecting a flat, anisotropic bottom); no global-minimum claim.

## 6. Failed attempts (all superseded)

Five ORCA submissions failed on input syntax before any science was affected (PAL31 invalid shorthand; `Pop` not an ORCA 6.1 keyword; explicit values not allowed after `C` in Constraints; `%scf MaxCycle` renamed) — each diagnosed from logs and rerun corrected; one EDA attempt failed on %Frag placement (moved after the coordinate section); two analysis jobs failed on a regex mismatch and an uninitialized list and were fixed and rerun. No reported result relies on a failed job.

## 7. Artifact index (sha256 in `report/results.json`)

- Structures: `outputs/structures/opt_F_optimized.xyz`, `opt_A_optimized.xyz`, `opt_F_reor.xyz`, `cand_F_xtbopt.xyz`, `build_summary.json`; scan geometries under `outputs/execution_jobs/job_*/scan_*.xyz`
- Analysis: `outputs/analysis/geom_optF.json`, `geom_optA.json`, `mo_summary_sp3c.json`, `mo_summary_sptz.json`, `mo_summary_sppbe0.json`, `frontier_mos_sp3c.csv`, `torsion_scan.json`, `xtb_screen.json`
- Native inputs: `code/opt_F.inp`, `opt_A.inp`, `freq_F.inp`, `sp_r2scan3c.inp`, `sp_r2scan_tz.inp`, `sp_pbe0_tz.inp`, `eda_irir.inp`, `scan_000.inp` (scan_030/060/120/180 analogous)
- Native outputs: `outputs/execution_jobs/job_*/stdout.log` (frequency, single points, EDA), `job_c708663d…/opt_F.xyz`
- Code: `code/build_structure.py`, `characterize_geometry.py`, `mo_analysis.py`, `make_scan_geometries.py`, `process_scan.py`
