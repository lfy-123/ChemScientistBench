# Molecular explanation of BDD → 3T-CN substitution effects in the PM6 donor backbone

**Task.** Explain, with computations, how the specified backbone substitution (BDD → 3T-CN) connects to changes in donor electronic behavior and aggregation tendency, separating effects that belong to the isolated constituent units from effects that arise only when the units are incorporated into the PM6-derived backbone.

**Computational objects (per `data/inputs/system.json`).** Methyl-substituted, H-capped unit controls **BDT-F** (C20H12F2S4), **BDD** (C20H12O2S4), **3T-CN** (C15H11NS3) and the two four-unit segments **T1 = BDT-F–BDD–BDT-F–BDD** (C80H42F4O4S16, 146 atoms) and **T2 = BDT-F–BDD–BDT-F–3T-CN** (C75H41F4NO2S15, 138 atoms). All long alkyls → methyl; free backbone valences → H. The compared junction is always the bond between the **third BDT-F (position 6)** and the **fourth unit** (BDD pendant-thiophene C5 in T1; 3T-CN 5″ carbon in T2, with the unprimed 5 end H-capped). All molecules are neutral singlets, gas phase.

---

## 1. Direct answer

**The substitution does not change the donor backbone through the intrinsic frontier levels of the replaced unit — it acts through a slightly deeper, more polar, but equally conjugated and equally planar backbone.**

1. **Unit level (isolated controls):** BDD and 3T-CN are electronically near-degenerate — HOMO −5.561 vs −5.571 eV, LUMO −2.321 vs −2.253 eV (B3LYP/def2-SVP). A representation built only from isolated units would therefore *wrongly* predict no electronic consequence of the substitution. The only clear unit-level signature of 3T-CN is its large dipole (4.01 D vs 0.59 D for BDD), from the carbon-bound C≡N group. BDT-F is the strongest donor of the three (HOMO −5.341 eV).

2. **Backbone level (four-unit segments, the required comparison):**
   - **Conjugation across the compared junction is preserved.** Terminal-junction Wiberg bond order 1.221 (T2, BDT-F3–3T-CN) vs 1.217 (T1, BDT-F3–BDD); bond lengths 1.424 vs 1.421 Å; both identical, within 0.004, to the *internal* junctions of the same chains (1.214–1.218) and close to the intraring aromatic C–C reference (mean 1.33). The 3T-CN unit is electronically incorporated into the backbone exactly as BDD is.
   - **Donor energetics shift only slightly, and stabilizingly.** HOMO: −5.006 eV (T1) → −5.052 eV (T2), Δ = −0.046 eV; LUMO: −2.784 → −2.819 eV; gap 2.222 → 2.233 eV. GFN2-xTB reproduces both shifts (HOMO −9.765 → −9.809 eV; LUMO −8.553 → −8.585 eV). The backbone HOMO is a delocalized four-unit state in both chains (residue shares 9–43%, largest on the third BDT-F); the LUMO stays concentrated on the BDD dione units (50–55% on the first BDD alone).
   - **Planarity — the molecular prerequisite for π-stacking aggregation — is preserved.** Optimized junction torsions are −1.3° (T1) and +1.8° (T2). Relaxed GFN2 torsional scans of the two terminal junctions both have their global minimum at planarity, with perpendicular barriers of 7.2 kcal/mol (BDD junction) and 5.9 kcal/mol (3T-CN junction) and anti-planar shelves only ~1.7–2.0 kcal/mol higher. The substituted junction is *slightly softer* but still strongly planar-preferring (both barriers ≫ kT ≈ 0.6 kcal/mol at 300 K).
   - **The clearest new molecular property is electrostatic:** the segment dipole doubles from 1.66 D (T1) to 3.71 D (T2), inherited from the 4.01 D cyano-terminated 3T-CN unit.

**In one sentence:** the 3T-CN residue is a conjugation-preserving, slightly electron-stabilizing, strongly polar replacement for BDD — its substitution effect is invisible in isolated-unit frontier levels and only appears in the coupled backbone, where it leaves conjugation and planarity (the molecular levers of aggregation) intact while roughly doubling the segment dipole.

*Proposed (not computed) bulk implications:* the slightly deeper HOMO would weakly increase the ionization potential (relevant to V_oc) and the larger segment dipole would modify intermolecular electrostatics in the condensed phase; both require bulk/model simulations that are outside the defined scope.

---

## 2. Workflow, software and key parameters

| Stage | Tool / backend | Settings |
|---|---|---|
| Structure construction | RDKit 2025.09.5 (`core` runtime), managed job `build-molecules-v1/v3` | Explicit Kekulé graphs from the task identities; ETKDGv3 (seed 0x5EED); MMFF94 relaxation (3000 steps); formulas asserted |
| Geometry optimization | `optimize_geometry` Action, **xtb 6.7.1** backend, batch of 5 | GFN2-xTB, `optimization_level=tight`, charge 0, unpaired electrons 0 |
| Electronic analysis (5 molecules) | **PySCF 2.13.1** (`quantum` runtime), managed jobs | B3LYP/def2-SVP, RI-JK density fitting (def2-svp-jkfit), conv_tol 1e-9, 8 cores each; Mulliken charges, residue orbital fractions, Löwdin/Wiberg bond orders, dipoles |
| Junction torsional scans (2) | **xtb 6.7.1** native jobs | GFN2, `--opt tight`, `$constrain`/`$scan` relaxed scan, force constant 1.0, 25 points, −180→180°, on terminal-junction quadruples (1-based 83,82,135,134 for T1; 83,82,131,130 for T2) |
| Scan profiles | **tblite 0.4.0 + ASE 3.29.0** managed jobs | Restraint-free GFN2 single-point energies per scan frame + recomputed dihedrals |
| Frontier cross-check (5 molecules) | **xtb 6.7.1** native SP jobs | GFN2 single points (`--sp`) |

Temperature: 0 K (optimized structures, no thermal sampling); all calculations gas phase, neutral singlets. Total wall-clock use: ≈ 8 h of managed compute (the two 146-atom B3LYP jobs dominated, ≈ 3 h each on 8 cores).

---

## 3. Key intermediate results

### 3.1 Frontier levels

| Molecule | HOMO (B3LYP) | LUMO (B3LYP) | gap (B3LYP) | HOMO (GFN2) | LUMO (GFN2) | gap (GFN2) |
|---|---|---|---|---|---|---|
| BDT-F unit | −5.341 eV | −1.881 eV | 3.460 eV | −9.974 eV | −7.917 eV | 2.057 eV |
| BDD unit | −5.561 eV | −2.321 eV | 3.240 eV | −10.108 eV | −8.274 eV | 1.834 eV |
| 3T-CN unit | −5.571 eV | −2.253 eV | 3.318 eV | −10.081 eV | −8.094 eV | 1.987 eV |
| **T1** (…–BDD) | **−5.006 eV** | **−2.784 eV** | **2.222 eV** | −9.765 eV | −8.553 eV | 1.212 eV |
| **T2** (…–3T-CN) | **−5.052 eV** | **−2.819 eV** | **2.233 eV** | −9.809 eV | −8.585 eV | 1.224 eV |

Both levels agree on: unit ordering BDT-F > 3T-CN ≈ BDD; slight stabilization of both tetramer frontier levels by the substitution; essentially unchanged gap.

### 3.2 Junction conjugation (the compared third-BDT-F → fourth-unit bond)

| Quantity | T1 (BDT-F3–BDD) | T2 (BDT-F3–3T-CN) |
|---|---|---|
| Wiberg bond order | 1.217 | 1.221 |
| Bond length | 1.421 Å | 1.424 Å |
| Internal junctions (mean Wiberg) | 1.216 | 1.216 |
| Optimized junction torsion | −1.3° | +1.8° |
| Intraring aromatic C–C Wiberg (reference) | 1.32 (mean) | 1.33 (mean) |

The terminal junction of the substituted chain is indistinguishable from the internal junctions — full conjugation is retained.

### 3.3 Orbital localization (residue shares of the Mulliken gross population)

| Residue | T1 HOMO | T2 HOMO | T1 LUMO | T2 LUMO |
|---|---|---|---|---|
| BDT-F1 | 0.093 | 0.093 | 0.048 | 0.052 |
| BDD1 | 0.294 | 0.287 | 0.501 | 0.553 |
| BDT-F2 (third unit) | 0.433 | 0.423 | 0.227 | 0.237 |
| Unit 4 (BDD / 3T-CN) | 0.181 | 0.197 | 0.223 | 0.158 |

HOMO: delocalized over the whole backbone in both chains (a backbone property). LUMO: dominated by the BDD dione units; the 3T-CN unit carries a modest 15.8% in T2. (Finite-size note: HOMO−1 is 62% on the terminal H-capped BDT-F1 in both chains — an end effect of the 4-unit segment.)

### 3.4 Terminal-junction torsional scans (GFN2, restraint-free profile energies)

| | T1 junction (BDT-F3–BDD) | T2 junction (BDT-F3–3T-CN) |
|---|---|---|
| Global minimum | planar (0°) | planar (0°) |
| Barrier at ±90° | 7.2 kcal/mol | 5.9 kcal/mol |
| Anti-planar shelf (180°) | 1.72 kcal/mol | 1.93 kcal/mol |

Both junctions strongly prefer planarity; the 3T-CN junction is somewhat softer but retains a planar, conjugated minimum. Internal junctions stayed within 5° of planarity in every scan frame; the scan endpoints relaxed to the same planar structure (consistency check).

### 3.5 Dipoles

BDT-F unit ≈ 0.00 D (symmetric); BDD unit 0.59 D; 3T-CN unit 4.01 D; T1 1.66 D; T2 3.71 D.

---

## 4. What belongs to the units and what belongs to the backbone

- **Belongs to the isolated units:** the near-degeneracy of BDD and 3T-CN frontier levels; BDT-F being the strongest donor; the large 3T-CN dipole from the C≡N group; the low BDD LUMO.
- **Only appears upon incorporation:** the delocalized, raised backbone HOMO (−5.34/−5.56/−5.57 eV in the units → −5.01/−5.05 eV in the segments); the LUMO concentrating on BDD units rather than on the substituted unit; the equality of terminal and internal junction bond orders (electronic integration of 3T-CN); the torsional stiffness of the junction; and the twofold increase of the segment dipole when the polar 3T-CN unit terminates an otherwise weakly polar backbone.
- **Cannot be separated with this model:** side-chain (2-ethylhexyl/n-octyl) effects (methyl proxy used), sequence/composition statistics of the 5–20% PM6-CN-x family, and any bulk packing quantity — these are outside the defined computational objects.

## 5. Aggregation discussion (molecular contribution only)

The computed molecular levers for aggregation are (i) backbone planarity, (ii) junction torsional stiffness, (iii) π-conjugation/bond order, and (iv) the segment dipole. (i)–(iii) are **preserved** by the substitution (planar minima, moderate barriers 5.9–7.2 kcal/mol, junction Wiberg ≈ internal), so the substituted backbone keeps the flat, strongly coupled geometry that supports π-stacking. (iv) **changes**: the dipole doubles, which in the condensed phase would alter dipole–dipole contributions to packing — a *proposed* implication, not a computed bulk result. No dimers, crystals, morphologies or aggregation free energies were computed (out of scope).

## 6. Failed/partial attempts and unresolved questions

- `build-molecules-v1` failed (nitrile valence error in the 3T-CN graph) — repaired and rerun as v2/v3; the final graphs pass formula and valence checks.
- Electronic-analysis v1/v2/v4 runs failed on analysis bugs (AO-index slicing, virtual-orbital occupation weights) — fixed and rerun as v5; the reported partitioning is validated internally (fractions sum to 1; Wiberg references: C=O 2.03–2.10, C≡N 3.11).
- Unresolved/possible extensions: full conformer ensembles (only 1D junction scans), explicit π-stacking dimers, longer segments, DFT-level re-optimization, and composition/sequence averaging for the real 5–20% PM6-CN-x materials.

## 7. Artifacts

- Built structures and atom maps: `outputs/structures/*.xyz`, `outputs/structures/atom_maps.json`
- Optimized geometries: `outputs/structures/opt/*.xyz` (source job logs under `outputs/execution_jobs/<opt job id>/`)
- Electronic analyses (B3LYP/def2-SVP): `outputs/electronic/{bdtf_unit,bdd_unit,t3cn_unit,tetramer_pm6,tetramer_pm6cn}.json`
- Scan inputs, logs and profiles: `outputs/scan/scan_pm6.inp`, `outputs/scan/scan_pm6cn.inp`, `outputs/scan/scan_profile_tetramer_pm6.json`, `outputs/scan/scan_profile_tetramer_pm6cn.json`, plus `outputs/execution_jobs/job_63c85af523b542298df0339cf1f47dac/xtbscan.log` and `outputs/execution_jobs/job_bd721480cf424257956f1d93695a3539/xtbscan.log`
- GFN2 SP cross-checks: `outputs/execution_jobs/job_8f44c2a323b64153b86aecd154a1cdab/stdout.log` and the four sibling job logs listed in `report/results.json` (`reproducibility.artifact_index`)

Full structured conclusions with per-quantity definitions, conditions and units: `report/results.json`.
