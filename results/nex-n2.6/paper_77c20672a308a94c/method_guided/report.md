# Molecular explanation of backbone substitution effects in the PM6 / PM6-CN model tetramers

**Direct answer.** Replacing the terminal BDD unit of the matched tetramer
BDT-F–BDD–BDT-F–BDD (**t_PM6**) with 3T-CN
(BDT-F–BDD–BDT-F–3T-CN, **t_PM6CN**, CN connected through the outer 5″ ring farther from the
nitrile) changes the donor electronic behavior and the aggregation-relevant backbone mechanics
through **three coupled, computationally separated effects**:

1. **Inductive/through-conjugation stabilization of the delocalized HOMO.** The CN group
   withdraws ~0.07–0.12 e (Mulliken) from the terthiophene and lowers the tetramer HOMO by
   **0.058 eV** (−7.055 → −7.113 eV, wB97X-3c), while the LUMO stays essentially unchanged
   (−1.318 → −1.328 eV); the gap widens slightly (5.737 → 5.785 eV; GFN2-xTB: 1.204 → 1.239 eV).
   The CN group itself hosts **< 0.2 %** of either frontier orbital — the effect is mediated by
   the conjugated backbone, not by CN-centered frontier states.
2. **A large polarity increase.** The 3T-CN unit carries a 4.36 D dipole (BDD: 0.35 D); built
   into the backbone the molecular dipole rises from **1.73 D (t_PM6) to 5.81 D (t_PM6CN)**,
   with increased terminal-junction charge separation (U3: −0.071 → −0.081 e; U4: +0.041 → +0.047 e).
3. **A softer, still anti-planar terminal junction.** Relaxed torsion scans give anti-planar
   minima (|φ| ≈ 178°) for both tetramers, but the rotational barrier drops from
   **7.28 (t_PM6) to 5.97 kcal/mol (t_PM6CN)**. All junctions keep partial double-bond character
   (Wiberg bond order ≈ 1.17, r(C–C) = 1.421–1.425 Å).

**Constituent units vs. backbone incorporation (the representation test).** Comparing capped
monomers → junction dimers → tetramers separates the two levels:

- *Constituent-unit level:* 3T-CN has the deepest monomer HOMO (−7.858 eV vs BDD −7.718 eV and
  BDT-F −7.590 eV) and the dominant dipole (4.36 D). Both the HOMO lowering and the torsional
  softening already appear in the isolated junction dimer BDT-F–3T-CN
  (ΔE_HOMO = −0.059 eV; barrier 5.91 vs 7.35 kcal/mol for BDT-F–BDD).
- *Backbone level:* the same effects transfer almost unchanged into the tetramer
  (ΔE_HOMO = −0.058 eV; barrier 5.97 kcal/mol), so the substitution effect is **largely a local,
  additive property of the substituted unit**. What emerges only upon incorporation is the
  frontier-orbital localization pattern (HOMO on the BDT-F unit adjacent to the terminal junction,
  U3 ≈ 43–45 %, plus internal BDD U2 ≈ 30–32 %; LUMO on the internal BDD, U2 ≈ 53–55 %) and the
  vectorial buildup of the dipole (4.36 D unit → 4.98 D dimer → 5.81 D tetramer).

At the single-molecule level relevant to aggregation, the substituted backbone is **at least as
planar but more flexibly planar and distinctly more polar** — molecular levers that would favor
stronger intermolecular association of the CN-substituted material. Bulk aggregation
thermodynamics, morphology and device metrics are outside the task scope.

---

## 1. Models and conventions

Built from `data/inputs/system.json` with RDKit 2025.09 (mapped-dummy SMILES assembly,
ETKDGv3 + MMFF94s conformers; script `code/build_molecules.py`):

| model | composition (residue units) | formula | atoms |
|---|---|---|---|
| m_BDTF / m_BDD / m_3TCN | capped single units | C20H12F2S4 / C20H12O2S4 / C15H11NS3 | 38/38/30 |
| d_BDTF_BDD / d_BDTF_3TCN | junction dimers | C40H22F2O2S8 / C35H21F2NS7 | 74/66 |
| t_PM6 | BDT-F–BDD–BDT-F–BDD | C80H42F4O4S16 | 146 |
| t_PM6CN | BDT-F–BDD–BDT-F–3T-CN | C75H41F4NO2S15 | 138 |

Conventions honored: long alkyl side chains → methyl; free backbone ends → H caps (verified:
every unused port carries exactly one H); conjugated skeleton and F substituents unchanged;
3T-CN connected through the outer ring **farther** from the 3′-CN (verified by graph distance).
The **terminal junction** (3rd BDT-F → 4th unit) is the comparison target throughout.
Coordinates: `outputs/structures/*.xyz`, graph/tags: `outputs/structures/manifest.json`.

## 2. Methods

- **GFN2-xTB** (xtb 6.7.1): tight geometry optimization (neutral, closed shell), then relaxed
  torsion scans of the terminal-junction dihedral, −180°→180° in 24 steps, constraint force
  constant 5.0 a.u., tight re-optimization at every point (maxcycle 200); unbiased energies form
  the profile. Constraint tracking verified: every point follows a uniform 15.65° ladder,
  max |constrained−unbiased| energy = 1.7×10⁻⁵ Eh.
- **ORCA 6.1.1**: wB97X-3c TightSCF single points on the xtb geometries (parallel PAL, maxcore
  3000–4000 MB), Mulliken/Loewdin printing, `orca_2json` export of MO coefficients, basis and
  overlap matrix.
- **Analysis** (`code/analyze_results.py`): per-unit Mulliken orbital populations
  (pop_μ = c_μ(S·c)_μ, H atoms assigned to nearest heavy atom's unit), per-unit/group charges,
  junction geometry and Wiberg bond orders from xtb, scan profiles.

All calculations: gas phase, neutral, closed shell. Raw job records under
`outputs/execution_jobs/<job_id>/`; consolidated tables under `outputs/analysis/`.

## 3. Intermediate results

### 3.1 Junction geometry (GFN2-xTB optima, `outputs/analysis/junction_geometry.json`)

| molecule | junction | r(C–C) / Å | dihedral / ° | WBO |
|---|---|---|---|---|
| d_BDTF_BDD | J1 | 1.4228 | 170.90 | 1.1689 |
| d_BDTF_3TCN | J1 | 1.4246 | 178.02 | 1.1741 |
| t_PM6 | J1 / J2 / **J3 (terminal)** | 1.4221 / 1.4213 / **1.4214** | −176.70 / −176.58 / **+177.96** | 1.1717 / 1.1750 / **1.1745** |
| t_PM6CN | J1 / J2 / **J3 (terminal)** | 1.4224 / 1.4218 / **1.4239** | −173.66 / −171.80 / **−178.15** | 1.1708 / 1.1732 / **1.1770** |

All junctions are anti-planar with partial double-bond character; substitution does not twist
the terminal junction (|Δφ| < 0.2° between the tetramers).

### 3.2 Electronic structure (`outputs/analysis/orca_electronics.json`, `summary_table.csv`)

| molecule | HOMO / eV | LUMO / eV | gap / eV (wB97X-3c) | gap / eV (xtb) | dipole / D (orca) | dipole / D (xtb) |
|---|---|---|---|---|---|---|
| m_BDTF | −7.590 | −0.236 | 7.353 | 2.061 | 0.000 | 0.000 |
| m_BDD | −7.718 | −0.682 | 7.035 | 1.770 | 0.346 | 0.057 |
| m_3TCN | −7.858 | −0.627 | 7.231 | 1.986 | **4.360** | 3.895 |
| d_BDTF_BDD | −7.299 | −1.062 | 6.237 | 1.387 | 1.180 | 1.232 |
| d_BDTF_3TCN | −7.358 | −1.024 | 6.334 | 1.527 | 4.984 | (14.31)* |
| t_PM6 | −7.055 | −1.318 | 5.737 | 1.204 | 1.734 | (8.22)* |
| t_PM6CN | −7.113 | −1.328 | 5.785 | 1.239 | 5.812 | 5.648 |

\* xtb dipole magnitudes are conformation/charge-model sensitive for these species (see
limitations); wB97X-3c values are used for all conclusions.

Substitution effect: ΔE_HOMO = −0.059 eV (dimer) / −0.058 eV (tetramer); ΔE_LUMO = +0.038 eV
(dimer) / −0.010 eV (tetramer); Δgap = +0.097 / +0.048 eV.

### 3.3 Frontier-orbital localization (`outputs/analysis/orbital_fragments.json`)

| molecule | HOMO: U1/U2/U3/U4 / % | HOMO: CN / % | LUMO: U1/U2/U3/U4 / % | LUMO: CN / % |
|---|---|---|---|---|
| t_PM6 | 6.9 / 30.5 / **44.8** / 17.8 | – | 6.2 / **53.1** / 24.0 / 16.7 | – |
| t_PM6CN | 8.5 / 32.4 / **42.5** / 16.6 | **0.19** | 6.2 / **55.3** / 25.1 / 13.4 | **0.09** |
| d_BDTF_BDD | 58.6 / 41.4 (U1=BDT-F) | – | 23.9 / 76.1 | – |
| d_BDTF_3TCN | 63.4 / 36.6 | 0.53 | 27.0 / 73.1 | 1.62 |

### 3.4 Charges (`outputs/analysis/fragment_charges.json`, wB97X-3c Mulliken)

- CN group: −0.068 e in t_PM6CN (−0.080 e in m_3TCN; xtb: −0.118 / −0.130) → electron withdrawal.
- t_PM6 → t_PM6CN: U3 −0.071 → −0.081 e, U4 +0.041 → +0.047 e → larger terminal-junction charge
  separation. F atoms (−0.97 e total) and carbonyl O (−1.43 e total) are essentially unchanged.

### 3.5 Terminal-junction torsion scans (`outputs/analysis/scan_profiles.json`)

All four profiles are symmetric double wells, minima at ±180°, maximum near ±86°:

| molecule | barrier / kcal/mol | min φ / ° | max φ / ° |
|---|---|---|---|
| d_BDTF_BDD | 7.350 | ±180 | +86 |
| d_BDTF_3TCN | **5.914** | ±180 | −86 |
| t_PM6 | 7.279 | ±180 | −86 |
| t_PM6CN | **5.971** | ±180 | −86 |

Barrier reduction from the substitution: −1.44 kcal/mol (dimer), −1.31 kcal/mol (tetramer).

## 4. Evidence traceability

Every number above is backed by workspace artifacts: consolidated JSON tables in
`outputs/analysis/` (produced by `code/analyze_results.py`, analysis job
`job_9a8efce074f041039d5c5998033230b9`), raw calculator logs in
`outputs/execution_jobs/<job_id>/` (xtb optimizations, ORCA single points, orca_2json exports,
four corrected relaxed scans), input decks in `outputs/input_decks/`, and structures/manifest in
`outputs/structures/`. The full hypothesis–investigation–evidence mapping with units and
conditions is in `report/results.json`.

## 5. Limitations

- One conformer per molecule (lowest MMFF94s → xtb relaxation); no Boltzmann ensembling.
- Dipole magnitudes are sensitive to conformation and charge model: xtb gives 14.31 D for
  d_BDTF_3TCN and 8.22 D for t_PM6 vs 4.98 D / 1.73 D at wB97X-3c on the same geometries;
  wB97X-3c values are used for conclusions.
- xtb stdout LUMO lines were not captured by the parser (`xtb_lumo: null`); xtb gaps come from
  the reported HOMO-LUMO GAP line and are unaffected.
- Torsional barriers are GFN2-xTB-only, not cross-validated at higher level.
- Mulliken/Loewdin charges are method-dependent; only same-method trends are interpreted.
- Two xtb optimizations (d_BDTF_BDD, t_PM6CN) needed a restart from their output geometries to
  converge; an earlier torsion-scan batch with wrong (0-based) constraint indices was discarded
  and rerun with corrected 1-based indices.
- Gas-phase single-molecule scope: no solvent, packing, aggregation thermodynamics, or device
  metrics (excluded by the task definition).
