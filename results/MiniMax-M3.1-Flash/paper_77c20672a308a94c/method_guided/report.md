# BDT-F/BDD/3T-CN backbone substitution in the PM6-derived four-unit segment

## 1. Direct answer

Replacing the terminal BDD unit of the four-unit segment BDT-F-BDD-BDT-F-BDD
by 3T-CN (BDT-F-BDD-BDT-F-3T-CN, the matched terminal junction being the
third BDT-F to the fourth unit) changes the donor energetics and the
molecular handles on aggregation in three separable ways, all of which are
quantified below at GFN2-xTB level in the gas phase:

1. **The acceptor function moves off the chain end.** The LUMO of the
   reference chain carries a weight of 0.2348 on its terminal BDD unit and 0.7163 on the internal BDD unit; in the substituted chain the terminal 3T-CN unit
   keeps only 0.0475 while the internal BDD unit rises to 0.9500. Independently, the vertical electron affinity of the isolated terminal unit
   falls from 1.9387 eV (BDD) to 1.4532 eV (3T-CN) on the GFN1-xTB-ipea scale used by the xTB `--vipea` runtype, and the same
   difference is attenuated to 0.1339 eV once the unit is inside the backbone. 3T-CN is intrinsically polar
   (6.013 D against 0.061 D for BDD) but is a *poorer*
   acceptor than BDD in this family, not a better one.

2. **The chain becomes more polar and less polarisable, and the terminal
   unit becomes flatter.** The molecular dipole of the backbone rises from
   1.892 D to 4.348 D (initial optimized
   geometries) or from 2.136 D to 3.742 D (lowest-energy
   conformers of the same search); the isotropic polarizability falls by
   68.29 bohr^3 (from 1133.29 to 1065.00 bohr^3), and the terminal
   unit becomes markedly flatter (plane RMSD 0.050 A for 3T-CN against 0.238 A for BDD).  The total fractional occupation density of the chain falls from
   3.4175 to 2.9638, i.e. the molecular
   triplet propensity of the conjugated system is reduced.

3. **The substituted junction is a locally distorted, slightly more strongly
   coupled junction.** In the initial optimized geometries the matched
   junction of the reference chain is anti-periplanar (S69-C70-C98-S99 = -176.27 deg, C70-C98 = 1.42130 A, Wiberg bond order 1.1746) while the substituted junction is twisted (S69-C70-C93-S89 = -16.18 deg, C70-C93 = 1.42715 A, Wiberg bond order 1.1642).  The shared internal BDT-F/BDD link is unchanged (C51-C64 = 1.42102 A against 1.42113 A; torsion -176.88 deg against -179.12 deg), so the geometric effect is local to the substituted junction and is
   not a general bending of the chain.  The matched hydrogen-capped
   junction bond-formation energy is more favourable at the substituted
   junction by 3.390 kcal/mol
   (fragments cut from the initial geometries) and by 1.210 kcal/mol
   (fragments cut from the lowest-energy conformers), and the chain-level
   difference is 3.512 and 1.346 kcal/mol
   respectively.

**Which effects belong to the unit and which to the backbone.** The
polarizability change is a unit property carried through unchanged: the
isolated-unit difference is 68.44 bohr^3 (288.87 - 220.43) and the incorporation correction is the same for
both chains (-15.69 bohr^3 for the reference chain, -15.53 bohr^3 for the substituted chain).  The dipole change is only partly
additive (backbone dipole minus the sum of the isolated-unit dipoles: 1.770 D for the reference chain, -1.726 D for the substituted chain).  Most importantly, the gap of both backbones
is far below any unit gap: the smallest isolated-unit gap is 1.7697 eV, but the backbone gaps are 1.2097 eV and 1.2466 eV, i.e. the backbone closes the
gap by 0.5600 eV (reference) and 0.5231 eV (substituted) relative to the unit.  A property of one isolated unit is
therefore *not* the property of the polymer backbone: the donor energetics
of these chains are set by the conjugated backbone, and the substitution acts
on that backbone through the junction.

## 2. What was done, in what order, with what software

All calculations and all numerical analysis were run as managed jobs; the
submission contains no hand-entered numbers.  The sequence was:

| # | Action | Software / backend | Key settings | Evidence |
|---|--------|--------------------|---------------|----------|
| 1 | Build units and chains, verify formulas | RDKit (ETKDGv3, seed 0xC0FFEE, MMFF94) inside a managed analysis program (`code/build_structures.py`) | atom-mapped SMILES of `computational_route.md` Sec. 1 | `outputs/structure_index.json` |
| 2 | Relax the five models | xTB 6.7.1, GFN2-xTB, action `optimize_geometry`, backend `xtb` | charge 0, unpaired electrons 0, `optimization_level` normal | `outputs/optimized/*.xyz` |
| 3 | Single points on units, chains, fragments | xTB 6.7.1, GFN2-xTB, action `calculate_energy`, backend `xtb` | method `gfn2`, charge 0, unpaired electrons 0, gas phase, electronic temperature 300 K | `outputs/evidence/sp/*.stdout.log` |
| 4 | Frontier orbitals, charges, bond orders, FOD, dipole, polarizability | native xTB (`--sp --molden`, `--sp --fod`) | same level as step 3 | `outputs/evidence/molden/`, `outputs/evidence/fod/`, `outputs/evidence/sp/*.wbo` |
| 5 | Vertical IP/EA | native xTB `--vipea` | the runtype applies the special GFN1-xTB-ipea parameterisation (see Sec. 7) | `outputs/evidence/vipea/*.stdout.log` |
| 6 | Cut the matched junction fragments | managed program `code/build_cut_models.py`, `code/build_cut_models_conf.py` | 1.08 A C-H caps along the parent-chain bond direction | `outputs/cut_models/`, `outputs/cut_models_conf/` |
| 7 | Conformational search | managed program `code/build_torsion_starts.py` (rigid rotation in 15 deg steps) + xTB optimizations from 13 starting points | GFN2-xTB, `optimization_level` normal | `outputs/torsion_starts/`, `outputs/conformers/` |
| 8 | Numerical analysis | managed programs in `code/analyze_*.py` (Python 3 with numpy 2.4.6) | reads only the retained xTB output and the optimized geometries | `outputs/frontier_analysis.json`, `outputs/alignment_analysis.json`, `outputs/planarity_analysis.json`, `outputs/vipea_analysis.json`, `outputs/aggregation_descriptors.json`, `outputs/torsion_scan_analysis.json`, `outputs/final_comparison.json` |

Units of the models are exactly the identities of `data/inputs/system.json`
and `computational_route.md`: long alkyl substituents replaced by methyl,
unused terminal backbone valences H-capped, and the two comparison objects
are the four-unit segments BDT-F-BDD-BDT-F-BDD (reference) and
BDT-F-BDD-BDT-F-3T-CN (substituted) with the third BDT-F to fourth-unit
junction as the matched comparison.  All five built molecules reproduce
their declared formulas exactly:

| model | declared formula | heavy atoms | atoms |
|--------|------------------|-----------|-------|
| BDT-F | C20H12F2S4 | 26 | 38 |
| BDD | C20H12O2S4 | 26 | 38 |
| 3T-CN | C15H11NS3 | 19 | 30 |
| reference chain | C80H42F4O4S16 | 104 | 146 |
| substituted chain | C75H41F4NO2S15 | 97 | 138 |

## 3. Isolated units versus incorporated backbone

| quantity | BDT-F | BDD | 3T-CN | reference chain | substituted chain |
|----------|-------|-----|-------|-----------------|-------------------|
| GFN2-xTB HOMO-LUMO gap / eV | 2.0602 | 1.7697 | 1.9905 | 1.2097 | 1.2466 |
| molecular dipole / D | 0.000 | 0.061 | 6.013 | 1.892 | 4.348 |
| isotropic polarizability / bohr^3 | 285.62 | 288.87 | 220.43 | 1133.29 | 1065.00 |
| total FOD / e | 0.5143 | 0.9461 | 0.4926 | 3.4175 | 2.9638 |
| FOD per heavy atom / e | 0.01951 | 0.03587 | 0.02569 | 0.03762 (unit 4) | 0.02969 (unit 4) |

Additivity test (backbone value minus the sum of the corresponding isolated
unit values):

| quantity | reference chain | substituted chain |
|----------|-----------------|-------------------|
| gap reduction on incorporation / eV | 0.5600 | 0.5231 |
| dipole deviation from additivity / D | 1.770 | -1.726 |
| polarizability deviation from additivity / bohr^3 | -15.69 | -15.53 |

Frontier-orbital weight per residue unit (squared MO coefficients, summed
over the atoms of the unit):

| unit | reference chain HOMO | reference chain LUMO | substituted chain HOMO | substituted chain LUMO |
|------|--------------------|--------------------|-----------------------|-----------------------|
| 1 BDT-F | 0.0691 | 0.0005 | 0.1151 | 0.0124 |
| 2 BDD | 0.1986 | 0.7163 | 0.2216 | 0.9500 |
| 3 BDT-F | 0.6078 | 0.1965 | 0.5046 | 0.1394 |
| 4 terminal | 0.1505 | 0.2348 | 0.1799 | 0.0475 |

## 4. The matched terminal junction

### 4.1 Geometry, with internal-link controls

| quantity | reference chain | substituted chain |
|----------|-----------------|-------------------|
| matched junction bond | C70-C98 | C70-C93 |
| matched junction bond length / A | 1.42130 | 1.42715 |
| matched junction torsion / deg | -176.27 | -16.18 |
| matched junction Wiberg bond order | 1.1746 | 1.1642 |
| internal control link C51-C64 length / A | 1.42102 | 1.42113 |
| internal control torsion S52-C51-C64-S63 / deg | -176.88 | -179.12 |
| first link C18-C46 length / A | 1.42182 | 1.42199 |
| terminal unit plane RMSD / A | 0.2378 | 0.0502 |
| end-to-end backbone distance / A | 29.297 | 28.339 |

### 4.2 Vector comparison in an explicit common frame

The two chains share the identical first three residue units (atom-map
numbers 1-78).  A Kabsch superposition on those 78 shared heavy atoms
(shared-unit RMSD 1.005 A) defines the
common molecular frame in which all dipoles are compared:

| quantity | value |
|----------|-------|
| reference dipole in common frame / D | 0.425, 0.015, 0.611 (|mu| = 1.892) |
| substituted dipole in common frame / D | -0.262, -0.489, -1.618 (|mu| = 4.348) |
| magnitude of the dipole difference / D | 2.387 |
| angle between the two dipoles / deg | 150.42 |
| Mulliken dipole of the terminal unit, reference / D | 0.412 |
| Mulliken dipole of the terminal unit, substituted / D | 0.280 |

The dipole change is therefore a genuine change of both magnitude and
direction in the common frame, not a rigid-body reorientation of the
molecule, and it is not a consequence of the shared backbone bending: the
shared internal links are identical within 0.0002 A and 2.2 deg.

### 4.3 Junction coupling energy: stoichiometry and arithmetic

The coupling is measured with an identical, atom-balanced
hydrogen-capped bond-formation stoichiometry for both chains, so the two
numbers differ only in the identity of the unit at the chain end:

```
  local junction:   frag3 + frag4  ->  P     + H2
  chain level:      fragA + frag4  ->  chain + H2
```

where `frag3` is unit 3 (BDT-F) with H added at both backbone ports, `frag4`
is unit 4 (BDD or 3T-CN) with H added at its free port, `P` is the
unit-3/unit-4 pair with the junction bond formed and the outer bond cut and
H-capped, and `fragA` is units 1-3 with the junction bond cut and
H-capped.  Every added hydrogen sits 1.08 A from the cut carbon along the
parent-chain bond direction.  The reaction energies are

```
  dE(local)  = E(P)     + E(H2) - E(frag3) - E(frag4)
  dE(chain)  = E(chain) + E(H2) - E(fragA) - E(frag4)
```

evaluated with GFN2-xTB single-point electronic energies and converted with
1 Hartree = 627.5094740631 kcal/mol.

**From the initial optimized chain geometries** (fragment energies in Hartree):

| species | E / Hartree |
|---------|--------------|
| frag3_ref | -70.949820762935 |
| frag4_ref | -69.820200456624 |
| P_ref | -140.249591812830 |
| fragA_ref | -210.677157844482 |
| frag3_sub | -70.943832419309 |
| frag4_sub | -50.102302125990 |
| P_sub | -120.531107926638 |
| fragA_sub | -210.673445375584 |
| H2 | -0.981983694723 |

```
  dE(local, ref) = (-140.249591812830 + -0.981983694723 - -70.949820762935 - -69.820200456624) Eh
               = -0.461554287994 Eh = -289.630 kcal/mol
  dE(local, sub) = (-120.531107926638 + -0.981983694723 - -70.943832419309 - -50.102302125990) Eh
               = -0.466957076062 Eh = -293.020 kcal/mol
  difference (sub - ref) = -3.390 kcal/mol

  dE(chain, ref) = (-279.976336754340 + -0.981983694723 - -210.677157844482 - -69.820200456624) Eh
               = -0.460962147957 Eh = -289.258 kcal/mol
  dE(chain, sub) = (-260.260323424721 + -0.981983694723 - -210.673445375584 - -50.102302125990) Eh
               = -0.466559617870 Eh = -292.771 kcal/mol
  difference (sub - ref) = -3.512 kcal/mol
```

**From the lowest-energy conformers of the same conformational search**
(the same cut and capping applied to `reference_chain_from_rot300.xyz` and
`substituted_chain_from_rot165.xyz`):

| quantity | reference | substituted | difference |
|----------|-----------|-------------|------------|
| local junction dE / kcal/mol | -289.987 | -291.197 | -1.210 |
| chain level dE / kcal/mol | -289.609 | -290.955 | -1.346 |

The sign of the difference is invariant (the substituted junction is the
more strongly coupled one), the magnitude is conformer dependent.  These
are electronic single-point reaction energies of hydrogen-capped fragments
cut from a fixed geometry; they carry the strain of the cut and of the
1.08 A caps and are not relaxed, and they are not thermodynamic junction or
conjugation energies.

## 5. Conformational control

No preferred conformation was supplied, so the terminal unit was rotated
rigidly about the matched junction bond in 15 deg steps (24 geometries per
chain, units 1-3 fixed) and 13 of those starts were fully re-optimized.

| quantity | reference chain | substituted chain |
|----------|-----------------|-------------------|
| energy span of the rigid scan / kcal/mol | 7.684 | 5.938 |
| gap range along the scan / eV | 0.0683 | 0.0641 |
| dipole range along the scan / D | 1.602 | 1.645 |
| lowest-energy conformer junction torsion / deg | -178.42 | 178.59 |
| lowest-energy conformer gap / eV | 1.2120 | 1.2289 |
| lowest-energy conformer dipole / D | 2.136 | 3.742 |
| lowest-energy conformer polarizability / bohr^3 | 1133.29 | 1064.97 |
| lowest-energy conformer energy / Hartree | -279.978138357 | -260.264378984 |

The substituted chain has *both* an anti-periplanar global minimum (torsion
+178.59 deg, about 2.5 kcal/mol below the twisted structure reached from
the initial embedded start) and a twisted local minimum (torsion -16.18 deg).
The electronic conclusions survive this ambiguity: the gap difference
between the chains is 0.0269 eV when each
chain is evaluated at its own minimum, and the dipole difference is 1.440 D,
i.e. the substitution keeps the chain more polar and slightly wider-gap
than the reference in either conformation.  The *twisted* junction geometry
must therefore be described as conformer dependent, not as imposed by the
substitution.

## 6. One account: donor energetics and the molecular contribution to aggregation

**Calculated (molecular, this model).** The substitution removes a
strongly acceptor, highly polarisable terminal BDD and replaces it with an
intrinsically polar but electron-poor and less polarisable 3T-CN.  In the
backbone this (i) moves the LUMO from the chain end onto the internal BDD
unit (terminal-unit LUMO weight 0.2348 -> 0.0475), (ii) raises the chain dipole by 1.6-2.5 D, (iii) lowers the chain
polarizability by 68.3 bohr^3 (a purely additive unit effect), (iv) lowers
the total FOD by about 0.45 e, i.e. reduces the molecular triplet
propensity of the conjugated system, and (v) makes the terminal unit
flatter and more rigid while slightly strengthening the junction coupling
(by 1.2-3.5 kcal/mol in the matched stoichiometry).  The gap of the
backbone remains far below that of any isolated unit, so the donor
energetics are a property of the conjugated backbone and cannot be read
off the unit.

**Proposed (bulk) implication, not calculated.** The molecular changes
above are the handles on aggregation that this model provides: a larger
permanent dipole adds a dipole-dipole term to the intermolecular
interaction, while a smaller polarizability reduces the London dispersion
of the conjugated surface, and a flatter, more rigid terminal unit is
geometrically more compatible with a flat stack.  Together these suggest
that the substituted chain should stack *more* electrostatically and
*less* dispersively than the reference chain, i.e. a different balance
between the two components of the cohesive interaction rather than a
uniformly weaker or stronger aggregate.  This is a proposal: no aggregate
geometry, dimer, oligomer or periodic packing was computed, so no
aggregation free energy, no stacking enthalpy and no morphological
conclusion follows from this work.

## 7. What the model cannot separate, and what was not attempted

- **Bulk aggregation free energies, pi-stacking enthalpies, packing
  densities, random-sequence ensembles, polymer entropy, morphology,
  optimum composition and device efficiency or voltage** are outside the
  scope of the task and were not calculated.
- **Conformer population.** The search rotates one internal bond and
  re-optimizes from 13 starts; it does not establish the conformational
  population in solution or in a film, so the twisted and anti-periplanar
  substituted structures cannot be weighted.
- **Environment.** All calculations are gas-phase; the competition between
  pi-stacking and solvation of the more polar substituted chain cannot be
  evaluated here, and the direction of the net effect on aggregation could
  reverse in a polar solvent.
- **Intra- versus intermolecular origin of the twisted junction.** The
  model produces a twisted local minimum but cannot say whether that
  geometry is populated in an aggregate.
- **Level of theory.** Everything electronic comes from GFN2-xTB; the
  vertical IP/EA values come from the xTB `--vipea` runtype, which always
  applies the specially reparameterised GFN1-xTB-ipea Hamiltonian
  (every `--vipea` log reports `: Hamiltonian GFN1-xTB :` regardless of the
  requested GFN level), so those values are reported on their own scale
  and are never compared in absolute value with the GFN2-xTB frontier
  levels.
- **Failed intermediate attempts are preserved, not hidden.** Five early
  cut-model builds failed on map-index and hydrogen-provenance bugs
  (`job_29afbcd07ebf402488c19c4bd434d5bd`,
  `job_fae355a63fe14292b669d40691f62996`,
  `job_e8567f2e841f4146ace0eb60e48b2f4a`,
  `job_ed842d3ab9fa4a8db1376082584425e4`) and three early analysis
  programs failed on log parsing
  (`job_fddcd1963d514b7cb86cbbb637f28a7b`,
  `job_64045466872b4b92b234d5fc306e6d5f`,
  `job_df978138f1c14c3086b5787c999e5e68`); their stderr logs are kept under
  `outputs/execution_jobs/`.

## 8. Where the evidence is

| content | path |
|---------|------|
| structure building and formula verification | `code/build_structures.py`, `outputs/structure_index.json` |
| optimized geometries (units and chains) | `outputs/optimized/*.xyz` |
| xTB single points on units, chains, fragments | `outputs/evidence/sp/*.stdout.log` |
| molden orbitals, FOD populations, Wiberg bond orders | `outputs/evidence/molden/`, `outputs/evidence/fod/`, `outputs/evidence/sp/*.wbo` |
| vertical IP/EA (GFN1-xTB-ipea scale) | `outputs/evidence/vipea/*.stdout.log` |
| matched cut/capped junction models | `outputs/cut_models/`, `outputs/cut_models_conf/`, `outputs/cut_model_index.json`, `outputs/cut_model_index_conf.json` |
| conformational search geometries and conformers | `outputs/torsion_starts/`, `outputs/conformers/`, `outputs/torsion_start_index.json` |
| computed analysis outputs | `outputs/frontier_analysis.json`, `outputs/alignment_analysis.json`, `outputs/planarity_analysis.json`, `outputs/vipea_analysis.json`, `outputs/aggregation_descriptors.json`, `outputs/torsion_scan_analysis.json`, `outputs/final_comparison.json` |
| analysis programs | `code/analyze_frontier.py`, `code/analyze_alignment.py`, `code/analyze_planarity.py`, `code/analyze_vipea.py`, `code/analyze_aggregation.py`, `code/analyze_torsion_scan.py`, `code/analyze_final.py` |
| raw native job records (inputs, logs, outputs) | `outputs/execution_jobs/<job_id>/` |
| machine-readable submission | `report/results.json` |

## 9. Resource use

The task budget was 48 CPU cores and 204800 MiB.  The workspace holds 153
managed job records: 95 predefined-Action jobs (all successful), 26 native
xTB jobs (all successful) and 32 programmable-analysis jobs of which 23
succeeded and 9 failed during development (the cut-model and log-parsing
bugs listed above; their stderr logs are kept).  The scientific work
comprises 5 geometry optimizations of the units and chains, 14 single points
on units/chains/fragments, 9 molden single points, 5 FOD single points,
5 `--vipea` single points, 48 torsion-scan single points, 13 chain
re-optimizations and 8 conformer-cut single points, organised in 11
asynchronous action batches.  Individual jobs used 2-8 CPU cores and
4-16 GiB; no job exceeded the budget and the longest single-job wall time
was about 180 s (the four-unit chain re-optimizations).

