# Static hyperpolarizability and tensor character of four helicenes
### paper_746e066c163800d8 — autonomous computational study (completed 2026-12-12)

## 1. Direct answer

All four neutral singlet helicenes possess a sizable static (ω = 0) first hyperpolarizability, but it is **not monotonic in molecular size**. At B3LYP/def2-SVPD on the GFN2-xTB conformer geometries (field amplitude F = 0.002 a.u., gas phase):

| Molecule | Formula | β_HRS (a.u.) | β_HRS (10⁻³⁰ esu) | ‖β(J=1)‖ | ‖β(J=3)‖ | ρ = ‖β₃‖/‖β₁‖ | DR | Gap (eV) | μ (D) | terminal-ring twist |
|---|---|---|---|---|---|---|---|---|---|---|
| compound_1 | C30H18 | 675.7 | **5.84** | 1081.2 | 1437.5 | 1.33 | 3.36 | 2.63 | 2.42 | 75.1° |
| compound_3 | C36H20 | 1970.2 | **17.02** | 3649.6 | 3111.0 | 0.85 | 4.84 | 0.64 | 1.55 | 58.3° |
| compound_5 | C48H24 | 167.0 | **1.44** | 207.8 | 438.2 | 2.11 | 2.37 | 2.00 | 0.53 | 25.3° |
| compound_7 | C52H24 | 131.3 | **1.13** | 164.4 | 343.3 | 2.09 | 2.39 | 1.58 | 0.60 | 14.3° |

(Unit conversion: 1 a.u. of β = 8.6393×10⁻³³ esu.)

**The structure–response relationship.** The family splits into two regimes that track molecular geometry rather than size:

1. **Twisted helical members** (compound_1, compound_3; terminal-ring plane angles 75°/58°): the tensor is *mixed dipolar/octupolar* (ρ ≈ 0.9–1.3), the molecule is polar (μ ≈ 1.5–2.4 D), and β_HRS is large (5.8–17.0×10⁻³⁰ esu). compound_3 combines the smallest HOMO–LUMO gap (0.64 eV) with the largest response — gap-driven enhancement of the amplitude.
2. **Larger, nearly planar members** (compound_5, compound_7; twist 25°/14°): the tensor is *strongly octupolar-dominated* (ρ ≈ 2.1), the molecule is nearly non-polar (μ ≈ 0.5–0.6 D), and β_HRS is small (1.1–1.4×10⁻³⁰ esu) despite more conjugation.

**Why amplitude-dominance ≠ HRS intensity.** β_HRS weights the dipolar (J=1) part ~7× more strongly than the octupolar (J=3) part per unit squared norm: ⟨β_ZZZ²⟩ = ⅕‖β₁‖² + (2/35)‖β₃‖², ⟨β_XZZ²⟩ = (1/45)‖β₁‖² + (4/105)‖β₃‖². The planar members are not "weak" molecules — their total tensor norms are comparable per atom to compound_1 — but their response is stored in the octupolar channel, which orientational averaging largely suppresses in the HRS observable. That is the physical basis of the non-monotonic size trend.

**Limits of the comparison (quantified).** The ordering is *not* robust to method choices:
- **Geometry**: relaxing geometries at the B3LYP-3c level (which removes the xTB overtwisting: 75.1°→48.8° for compound_1, 58.3°→46.0° for compound_3) reduces β_HRS by ~8× for the twisted members (compound_1: 675.7→91.0 a.u. at F=0.002; compound_3: 1991.9→258.0 a.u.) and **reorders the family**; compound_3's tensor character flips from dipolar-dominated (ρ=0.85) to octupolar-dominated (ρ=2.73). The planar members change by only ≲2° in twist and stay octupolar.
- **Field amplitude**: F = 0.002→0.005 a.u. changes β_HRS by −11.7% (compound_1, overtwisted geometry), −1.1% (compound_3), −3.7% (compound_5), −3.1% (compound_7); at F = 0.01 a.u. compound_1 rises +68% with 6% Kleinman violation (outside the linear regime). The F→0 intercept for compound_1 from the two lowest fields is 658.6 a.u.
- **Functional**: CAM-B3LYP gives −55% for compound_1 (ρ 1.24→1.96). **Grid**: level 3→4 changes nothing (0.0%). **Basis**: a def2-SVP (no diffuse) check failed with SCF pathology and was cancelled — diffuse-function sensitivity is unquantified.

So: the *two-regime mechanism* (twist/symmetry sets tensor character; gap/conjugation sets amplitude; HRS weighting suppresses octupolar molecules) is supported. A *unique method-independent ranking*, and a *uniquely isolated single structural cause* (twist vs symmetry vs gap), are not resolvable from these four members — compound_3's classification is geometry-ambiguous.

## 2. What was done (action sequence, backends, parameters)

| Step | Tool (managed layer) | Settings | Result |
|---|---|---|---|
| 3D structures | RDKit ETKDGv3+MMFF94s (`outputs/code/structgen.py`, analysis job, runtime `core`) | 10 conf., seed 0xC0FFEE | OK for compound_5/7; **failed** for compound_1/3 (300 seeds) |
| 3D structures (fallback) | Open Babel `obabel -ismi … --gen3d` (native job) | unmapped canonical SMILES | compound_1/3 structures |
| Pre-opt | xTB GFN2 `optimize_geometry` | tight | CREST no longer aborts |
| Conformers | CREST 3.0.2 `generate_conformer_ensemble` | GFN2-xTB, 6 kcal/mol window | 8/1/1/1 conformers; lowest used |
| DFT geometries | ORCA `optimize_geometry` | B3LYP-3c, NormalOpt | all converged (sensitivity variant) |
| **β_HRS** | **PySCF 2.13.1** (`outputs/code/beta_ff.py`, analysis job, runtime `quantum`) | B3LYP/def2-SVPD, DF, grid 3, conv_tol 1e-11; 19-point finite-field dipole derivatives (F=0.005 & 0.002 a.u.) | 15 production jobs, all SCF converged |
| Validation | same program | benzene, F=0.005 | α=67.5 a.u. (exp ≈69); β_HRS=0.011 a.u. ≈ 0 (D6h) ✓ |
| Analysis | numpy (`outputs/code/analyze.py`, runtime `core`) | invariants, corrected averages, MC cross-check (4×10⁵ rotations), descriptors | `outputs/response/final_analysis.json` |

**Conventions.** μ_i(F) = μ_i + α_ij F_j + ½β_ijk F_j F_k; β_ijk = ∂²μ_i/∂F_j∂F_k at F=0 by 19-point finite differences (β_ijj from diagonal fields, β_ijk from ±j±k cross fields); field enters as h_core → h_core + F·r; μ = Σ_A Z_A R_A − Tr(P·r). Irreducible decomposition: τ_a = β_abb, ‖β(J=1)‖² = (3/5)|τ|², ‖β(J=3)‖² = β:β − ‖β(J=1)‖²; ρ = ‖β₃‖/‖β₁‖; DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩ (limits 9 → 3/2).

**Quality control that changed the answer.** (i) The first-written isotropic-averaging constants were wrong (a diagonal ⟨R⁶⟩ term had been dropped); the Monte-Carlo rotational average of the raw tensors caught it (39% mismatch), the constants were corrected to 2/35 and 4/105, and all reported observables were recomputed from the invariant norms — analytic vs MC now agree to ≤0.2% for every molecule. (ii) The Kleinman-violation diagnostic (‖β_ijk−β_ikj‖/‖β‖) is ≤0.44% at F=0.002 but 5.96% at F=0.01 for compound_1, defining the trustworthy field range. (iii) Benzene validates the pipeline quantitatively (α) and by symmetry (β≈0).

## 3. Key intermediate results (files)

- Structure/geometry: `outputs/structures/compound_{1,3}_obabel.xyz`, `compound_{1,3}_xtbopt.xyz`, `compound_*_crest_min.xyz` (response geometries), `compound_*_dftopt.xyz` (B3LYP-3c variant), `benzene_obabel.xyz`.
- Raw response (per-molecule JSON: SCF records, α, β tensor, norms, MC check): `outputs/response/compound_<N>__main.json` (F=0.005) and `compound_<N>__field002.json` (F=0.002, primary); variants `compound_1__{field010,grid4,camb3lyp,dftgeom,dftgeom_f002}.json`, `compound_3__dftgeom.json`, `benzene__validation.json`.
- Structure descriptors: `outputs/response/descriptors.json`, `descriptors_dftgeom.json`.
- Merged analysis: `outputs/response/final_analysis.json` (main table, sensitivity table, quality checks, definitions) and `final_table.csv`.
- Code: `outputs/code/{structgen,beta_ff,analyze,descriptors}.py`.
- Full machine-readable submission: `report/results.json` (methods, models, executions with validation blocks, measurements, findings, evidence with SHA-256, resources, conclusion, incomplete_work).

## 4. Resource use and scope decisions

33 managed jobs; ≈58 h wall (of the 96 h budget), ≈2100 core-h, peak 3.8 GB per job (limit 32 GB). Because single response jobs cost 2.5–30 h in the sandboxed runtime, the sensitivity matrix was deliberately asymmetric: field/grid/functional/geometry probes on compound_1, geometry probe on compound_3, field probes on all members; the compound_5/7 DFT-geometry and CAM-B3LYP jobs and the def2-SVP job were cancelled to protect the primary series.

## 5. Limitations and incomplete work

1. **Basis-set sensitivity unquantified** — the def2-SVP attempt failed with SCF convergence pathology (single field SCFs up to 11 h; field energies scattered ~0.04 Ha) and was cancelled. Recovery: SOSCF or smaller starting field with the same script (`--basis def2-svp`).
2. **No DFT-geometry / CAM-B3LYP values for compounds 5 and 7** — their geometries are nearly identical between xTB and DFT (twist changes ≤2°), so the effect is expected small, but it is untested.
3. **Geometry ground truth unknown** — no experimental structures; the 8× geometry effect on the twisted members means absolute values (and the ordering) are geometry-conditioned. Both geometry sources are reported.
4. **compound_3's 0.64 eV gap** makes its single-reference B3LYP value the least reliable (possible biradicaloid character not independently checked); its tensor classification flips with geometry (ρ 0.85 ↔ 2.73).
5. **Four members cannot uniquely isolate a cause** — twist, effective symmetry and gap are confounded; no constrained-geometry scans or additional derivatives were in scope.
6. Out of scope and not attempted: finite-frequency response, solvent/bulk performance, prediction of new derivatives, torsion grids.
