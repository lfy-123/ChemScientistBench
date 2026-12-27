# Molecular explanation of 3T-CN substitution in the PM6-derived backbone

## Direct answer

Under the public matched model (methyl side chains, H-capped ends, identical
connection sites), replacing the fourth BDD residue by 3T-CN in the finite
chain BDT-F–BDD–BDT-F–(BDD | 3T-CN) produces two separable, calculated effects:

1. **A large residue-intrinsic polarity** that survives incorporation. The
   isolated H-capped units have GFN2-xTB dipole moments of **1.249 D (BDT-F)**,
   **0.089 D (BDD)** and **2.262 D (3T-CN)**. In the backbone, the whole
   four-unit chain dipole rises from **0.622 D (reference chain)** to
   **7.85 D (substituted chain)**. A matched control in which the nitrile
   C≡N is replaced by C–H on the identical skeleton drops the chain dipole to
   **2.35 D**, so **≈5.5 D of the chain dipole is the C≡N bond contribution**;
   the remaining 2.35 D is the polar asymmetry of the substituted backbone
   segment itself.

2. **Essentially unchanged backbone electronics and local junction geometry.**
   At the matched terminal junction (third BDT-F → fourth unit), the C–C bond
   length changes only from 1.4228 Å to 1.4238 Å and the inter-ring dihedral
   stays anti (178.41° vs −179.30°); junction angles change by ≤ 2.4°.
   Whole-chain frontier levels shift only marginally: ΔHOMO = −0.010 eV,
   ΔLUMO = −0.032 eV, Δgap = −0.023 eV (GFN2-xTB).

**Calculated account.** The carbon-bound nitrile of 3T-CN (Mulliken +0.114 e on
C, −0.232 e on N) is the dominant polarity source; its electronic asymmetry
reaches both backbone connection atoms of the residue (−0.246 e at the
double-primed C5 that bonds to the third BDT-F vs +0.021 e at the H-capped
unprimed C5). Because the nitrile acts mainly as an in-plane dipole on the
pendant terthiophene rather than as a strong backbone acceptor, the donor
frontier levels of the segment are barely affected while the segment dipole
increases ~13-fold.

**Proposed bulk implication (hypothesis, not computed).** Unit dipoles of this
size, oriented in-plane on an aggregating backbone, would add electrostatically
between co-facial chains; the calculated result is *consistent with* (but does
not establish) strengthened dipole-driven aggregation on 3T-CN substitution.
No bulk aggregation free energy, morphology, random-sequence ensemble or device
quantity was computed — these are out of scope.

**Effects this model cannot separate.** (i) Donor energetics vs aggregation
polarity share the same nitrile origin and would need intermolecular
calculations to deconvolute; (ii) the finite-chain H caps and terminal-junction
position contribute to the 2.35 D residual dipole and cannot be separated from
the pure repeat-unit contribution without longer/periodic models; (iii) real
2-ethylhexyl/n-octyl side-chain effects are outside the methyl convention.

## Action sequence, software and parameters

| Step | Software (backend) | Method / settings | Result |
|---|---|---|---|
| Model building | RDKit 2025.09.5 + ASE 3.29.0 in managed runtime `core` | identity mapped SMILES from `data/inputs/identity_graphs.json`; ETKDGv3 (seed 0xF00D) + MMFF pre-relax | 5 models, formulas verified (`C80H42F4O4S16`, `C75H41F4NO2S15`, …) |
| Geometry optimization | xTB 6.7.1 via `optimize_geometry` (backend `xtb`) | GFN2-xTB, `optimization_level=normal`, charge 0, 0 unpaired e⁻ | 5/5 converged (58, 62, 43, 302, 221 iterations) |
| Dipoles | xTB 6.7.1 via `calculate_dipole_moment` | GFN2-xTB single point on optimized geometries | unit + chain + CN→CH control dipoles |
| Mulliken charges | xTB 6.7.1 via `calculate_atomic_charges` | GFN2-xTB | skeleton/port/feature-atom partitions |
| Junction & torsion analysis | managed programs `code/analyze_junction.py`, `code/torsion_survey.py` | geometric junction localization, pattern-verified unit segmentation | junction geometry, inter-ring dihedrals |
| Frontier levels | managed program `code/frontier_levels.py` | parsed from xTB optimization stdout (final converged SCF) | HOMO/LUMO/gap for all 5 systems |
| CN attribution | RDKit build + xTB opt + dipole of CN→CH variant | identical skeleton, one N→H | 7.85 D → 2.35 D |

Temperature: not applicable (0 K potential-energy surfaces; no thermostat used).
All molecular models and analyses ran in managed analysis jobs or native xTB
jobs; no unmanaged interpreter was used for any scientific calculation.

## Key intermediate results

**Isolated units (GFN2-xTB, optimized geometries):**

| Unit | dipole (D) | note |
|---|---|---|
| BDT-F | 1.249 | F-substituted BDT core |
| BDD | 0.089 | nearly apolar dione |
| 3T-CN | 2.262 | nitrile-dominated |

Nitrile charges (isolated 3T-CN): C +0.1144 e, N −0.2323 e.
3T-CN backbone-port charges: double-primed C5 (chain side) −0.2465 e;
unprimed C5 (H-capped) +0.0211 e.

**Chains (GFN2-xTB, optimized geometries):**

| Quantity | reference chain | substituted chain |
|---|---|---|
| Total energy (hartree) | −279.971026 | −260.255588 |
| Dipole (D) | 0.622 (rechecked: 0.622) | 7.85 |
| HOMO (eV) | −9.8029 | −9.8125 |
| LUMO (eV) | −8.5354 | −8.5678 |
| Gap (eV) | 1.2675 | 1.2447 |
| Terminal-junction C–C bond (Å) | 1.4228 | 1.4238 |
| Terminal-junction inter-ring dihedral (°) | 178.41 | −179.30 |

Backbone torsion survey (J1 = BDT-F–BDD, J2 = BDD–BDT-F, J3 = terminal):
reference J1 −8.35°, J2 −7.68°, J3 178.41°; substituted J1 −175.5°, J2 −0.72°,
J3 −179.30°. J1/J2 differences reflect the overall fold of the finite chain,
not local substitution; both terminal junctions are essentially planar (anti).

**CN→CH control:** with-CN 7.85 D, CN→CH 2.35 D → nitrile contribution ≈ 5.5 D.

## Output files

- Built models: `outputs/execution_jobs/job_72d1ad418a0f48ca8361b6112c26bf7d/outputs/structures/` (`build_log.json`, `unit_*.xyz`, `reference_chain.xyz`, `substituted_chain.xyz`)
- Optimized geometries: `xtbopt.xyz` under the five optimization job directories (see `reproducibility.artifact_index` in `report/results.json`)
- Analyses: `outputs/execution_jobs/job_e7f8aed542084a0194b24e618039914c/outputs/analysis/unit_electronics.json`, `outputs/analysis/unit_dipoles.json`, `outputs/execution_jobs/job_7e985d4d783d454e910bddc5d19e624d/outputs/analysis/junction_analysis.json`, `outputs/execution_jobs/job_f51a2c7b8a03443a8b35eb008655e1d3/outputs/analysis/torsion_survey.json`, `outputs/execution_jobs/job_761e2011a54543a9a109ec767d40e29d/outputs/analysis/frontier_levels.json`, `outputs/analysis/dipole_cn_attribution.json`
- Scripts: `code/build_structures.py`, `code/analyze_units.py`, `code/analyze_junction.py`, `code/torsion_survey.py`, `code/frontier_levels.py`, `code/build_cn_variant.py`

## Failures, deviations and unresolved questions

- Three early build submissions failed (RDKit kekulization of the fused BDD
  dione when adding caps manually; an output-path contract error); repaired by
  using the identity SMILES' explicit port hydrogens as caps. Logs retained in
  `outputs/execution_jobs/job_d2af1346af4047f9bbf76bc4ce24bffa/`,
  `job_96caa9563bf4433aaab700e385e1f697/`, `job_deef785d1e2343fcab453279ea296139/`.
- One optimization batch failed validation for a missing required
  `optimization_level` setting before the corrected batch succeeded
  (`batch_fc5fff5fc8e146f4bd5ac99b3a189ac6` vs `batch_c2af70aba8364faa910c521f5cf7aa23`).
- A CN→CH-variant batch failed on workspace-path staging (structures had to be
  referenced at their job-output paths) and was resubmitted successfully.
- The xTB xyz atom order is RDKit-canonical, not identity order; junction atoms
  were therefore located geometrically (bonded inter-unit C–C pairs) after
  pattern-verifying unit segmentation. Junction charges in the chain
  (0.031/+0.012 e) are much smaller than the isolated-unit port charges,
  showing charge transfer at the formed bonds.
- Single-conformation results: no conformer ensemble was sampled; the torsion
  survey separates local junction geometry from overall chain shape, but
  conformational uncertainty on dipole magnitudes is not quantified.
- Frontier-level deltas of 0.01–0.03 eV are within GFN2 numerical variation;
  they are reported as "no substantial change", not as significant shifts.
- Unresolved: intermolecular (stacking) calculations to connect the unit dipole
  to aggregation thermodynamics; longer/periodic models to remove cap effects;
  side-chain-resolved models — all explicitly out of the computed scope here.
