# Ligand handedness and diastereomer thermodynamics of [{RuCl(BIPHEP)}2(mu-Cl)3]-

**System** C72H56Cl5P4Ru2(-), charge -1, multiplicity 1, face-sharing bioctahedral Ru2Cl5
core (3 mu2-Cl, 2 terminal Cl), two unsubstituted 2,2'-bis(diphenylphosphino)-1,1'-biphenyl
(BIPHEP) ligands. **T** = 298.15 K, ideal gas at 1 atm, rigid-rotor/harmonic-oscillator
thermochemistry, no symmetry number, isolated anion (no counterion, no solvent).

**Reference structure** `data/inputs/crystal_structures/structure_03.cif`
(C 2/c; a = 20.0511, b = 18.2582, c = 21.2160 A; beta = 103.976 deg; Z = 4; measured at
183.1 K).

---

## 1. Direct answer

**The two ligand-handedness arrangements are not strongly differentiated at 298 K.** Every
electronic-structure level used here places the meso (P,M) diastereomer between -11.0 and
+1.5 kJ/mol relative to the homochiral (M,M / P,P) form - four estimates spanning
12.5 kJ/mol - and the sign of the difference depends on the level:

| level | quantity | d(meso - homochiral) | implied meso population |
|---|---|---|---|
| GFN2-xTB//GFN2-xTB | dG, RRHO at 298.15 K | **-6.28 kJ/mol** | 0.86 |
| GFN2-xTB thermochemistry at the r2SCAN-3c geometries | dG | **-3.51 kJ/mol** | 0.67 |
| r2SCAN-3c single points on xTB geometries + xTB thermal correction | dG | **+1.49 kJ/mol** | 0.22 |
| r2SCAN-3c//r2SCAN-3c | dE, electronic only | **-10.99 kJ/mol** | (0.98 if read as dG) |
| degenerate baseline | dG = 0 | 0 | 0.33 |

The populations already include the fact that the homochiral diastereomer is **two**
enantiomers and meso is **one** species: p(meso) = K/(K+2) with K = exp(-dG/RT). At exact
degeneracy the homochiral pair would hold 2/3 of the molecules; meso must be 1.72 kJ/mol
(= RT ln 2) lower in Gibbs energy merely to reach parity.

**The measured crystal contains the homochiral diastereomer, and it is C2-symmetric.** The
space-group operation relating the two halves is `-x, y, -z+1/2`; its linear part has
determinant **+1.0** (a proper two-fold rotation) and it reproduces all **68** atoms of one
{RuCl(BIPHEP)} half with **0.000 A** maximum deviation. Proper and mirror-allowed
superpositions of the two ligands both give 0.000 A, i.e. the ligands are related by a
rotation, not by a reflection. The biphenyl twist is -107.22 deg on both ligands and the
chirality pseudoscalar (Ru-mid).[(P1-mid) x (ipso1-ipso2)] is -2.50 on both. **All four
independent anions in the unit cell are homochiral; none is meso.**

**The molecular reason for the small residual difference is symmetry breaking at the
ligand-ligand interface, not a change in the inorganic core.** The homochiral anion has two
identical ligands (superposition RMSD 0.001 A), both P-Ru-P bites at 95.5 deg, three
Ru-Cl-Ru bridges spanning only 0.5 deg, and a closest inter-ligand H...H contact of 2.70 A.
In meso the two halves become inequivalent (proper-fit ligand RMSD 3.44 A against a
mirror-allowed 0.73 A), the bites split to 95.5/93.2 deg, the bridges splay over 3.4 deg,
and one H...H contact closes to 2.37 A, inside twice the hydrogen van der Waals radius
(2.40 A). Ru-Ru (3.28-3.29 A), Ru-Cl (2.37-2.47 A) and Ru-P (2.25-2.27 A) are essentially
unchanged.

---

## 2. What was done

All calculations ran as managed Chemistry-toolbox jobs; every number below is traceable to a
job directory under `outputs/execution_jobs/`.

### 2.1 Crystal to molecular anion (crystallographic consistency)

`code/build_candidates.py` (job `job_414e09f479794bc28a704ecfaedd7ff3`) parses the CIF,
applies all eight C 2/c operations to the 79-site asymmetric unit, merges images closer than
0.10 A, builds a distance-based bond graph with element-pair cutoffs, and enumerates
connected components. Minimum-image unwrapping along the bond graph is essential: without it
the bridging chloride on the crystallographic two-fold axis splits the anion into fragments
of 120 and 4 atoms.

Result: **624 atoms per cell**, **four independent anions** C72H56Cl5P4Ru2 (Ru-Ru 3.320 A),
four diethylammonium cations C4H12N, **zero oxygen sites**. The four C4H10O solvent molecules
of the formula are not in the deposited model.

`code/cell_chirality.py` (job `job_d8774ef5277f484faaf494a8525e5f5f`) repeats the
classification independently for each of the four anions: two are (M,M) (twist -107.22 deg,
pseudoscalar -2.499) and two are (P,P) (+107.22 deg, +2.499). This is the expected
consequence of a centrosymmetric space group, and it is the distinction between
*intramolecular* handedness (all four are homochiral) and *enantiomeric composition* (the
crystal is racemic).

### 2.2 Building the three stereoisomers

`code/build_candidates.py` writes three candidates in identical atom order:

* **homochiral** - the measured geometry;
* **enantiomer** - the whole anion reflected in the plane containing the Ru-Ru axis and the
  axial mu2-Cl (pseudoscalars -2.499 to +2.499);
* **meso** - ligand 2 replaced by the mirror image of ligand 1 taken through its own chelate
  plane (Ru, P1, P2). This moves Ru, P1 and P2 by **0.000 A**, so the Ru2Cl5P4 core and every
  Ru-P vector are preserved exactly and only the ligand's axial handedness is inverted. The
  four P-aryl torsions are then re-scanned in 10 deg steps to relieve the clash created by the
  rigid mirror image; a residual 2.695 A contact is left for the quantum relaxation.

All three have 154 bonds and the same bond set.

### 2.3 Relaxation and verification

* GFN2-xTB 6.7.1, `optimize_geometry` tight: homochiral (job `job_1ddb6d8c4abb4312aa7e566c7545180c`),
  meso (`job_1096308c292543cfa195004c8ddb55ab`), enantiomer
  (`job_f23eba9d49d14cc2b6ad36bb15181f39`). All converged.
* `calculate_hessian` (`job_16743dd8136f413bb6f210d4870e81d8`, `job_25e9273db7bf44e28816fedc9086966e`,
  `job_7e73391228ef42239544df130bda7f84`): **411 modes, zero imaginary frequencies** for all
  three - genuine minima.
* `code/check_optimised_geometries.py` re-derives the ligand partition and handedness from
  each relaxed structure: homochiral -2.896/-2.896, enantiomer +2.901/+2.901, meso
  -2.646/+3.793. Stereochemistry survives relaxation.
* `code/integrity_and_salt.py` compares bond sets explicitly: the only difference from the
  starting geometry is the Ru...Ru pair (3.320 to 3.284-3.291 A), which crosses the 3.30 A
  bookkeeping cutoff. No chemical bond is formed or broken.

### 2.4 Thermochemistry at four levels

`code/final_thermochemistry.py` (job `job_21746e61717b471b93fa82689c68fa26`) combines:

* **A** GFN2-xTB//GFN2-xTB full RRHO free energies at the xTB minima.
* **B** GFN2-xTB single point + GFN2 RRHO thermal correction at the r2SCAN-3c geometry.
  Both members were obtained; the homochiral one required a 17 944 s Hessian after an earlier
  attempt was cancelled at 20 027 s (see section 5).
* **C** r2SCAN-3c single points on the xTB geometries plus the GFN2 thermal correction
  evaluated at the same geometry.
* **D** r2SCAN-3c//r2SCAN-3c electronic energies at the DFT minima.

The arithmetic, in Hartree to kJ/mol (1 Ha = 2625.4996394799 kJ/mol):

```
A:  G(homochiral) = -221.673817586578   G(meso) = -221.676208746968
    dG = (-221.676208746968 + 221.673817586578) * 2625.4996394799 = -6.278 kJ/mol
    E:  -222.597934383477 vs -222.599738862224 -> dE = -4.739 kJ/mol
    H:  -221.485425681991 vs -221.487540060430 -> dH = -5.551 kJ/mol
    K = exp(6.278 / (0.008314462618 * 298.15)) = 12.60
    p(meso) = K/(K+2) = 0.863 ; p(homochiral pair) = 0.137

B:  G(homochiral) = -221.662845108404   G(meso) = -221.664181356608
    dG = -3.508 kJ/mol ; K = 4.12 ; p(meso) = 0.673
    (GFN2 energies at the DFT geometries lie 43.88 / 45.67 kJ/mol above the xTB minima)

C:  dE(r2SCAN-3c on xTB geometries)
      -6633.429740207595 vs -6633.430892876529 -> +3.026 kJ/mol
    plus (G-E) from level A: -495.35 vs -494.62 kJ/mol -> net dG = +1.488 kJ/mol
    K = 0.548 ; p(meso) = 0.215

D:  -6633.459098164593 vs -6633.454912870621 -> dE = -10.988 kJ/mol
```

Enantiomer control (a pair that must be exactly degenerate for one achiral Hamiltonian):
dG = **+0.057 kJ/mol** (xTB), dE = -0.022 kJ/mol (xTB), dE = **-0.433 kJ/mol** (r2SCAN-3c
single points). The protocol noise floor is therefore at most 0.5 kJ/mol, two orders of
magnitude below the xTB diastereomer difference and well below the method spread.

### 2.5 Conformational sampling

`code/make_conformers.py` identifies ten rotors (eight P-aryl groups, two biphenyl hinges)
from the bond graph and generates six additional torsion combinations per diastereomer from
the r2SCAN-3c relaxed parents. All 12 were re-optimised at GFN2-xTB tight (batch
`batch_65b38e2c26e944f780ee53636d10ebc1`, all `converged`). `code/conformer_spread.py`
confirms that **every rotamer retains its stereochemistry** (homochiral all (M,M), meso all
(P,M); 155 bonds; minimum inter-ligand heavy contact 3.21-3.29 A) and gives:

| diastereomer | energy spread | Boltzmann-mean dE | effective conformers |
|---|---|---|---|
| homochiral | 1.49 kJ/mol | 0.87 kJ/mol | 5.75 |
| meso | 2.37 kJ/mol | 0.53 kJ/mol | 5.65 |

The spread is of the same order as the xTB diastereomer difference, which is why the ranking
is reported as unresolved rather than as a number.

### 2.6 Salt environment

`code/integrity_and_salt.py` finds, for every anion, one short cation contact:
**N1-H1...Cl3 (terminal), N...Cl 3.209 A, H...Cl 2.418 A, N-H...Cl 161.4 deg**. The Cl...N
vector makes **91.7 deg** with the Ru-Cl bond, so the cation approaches sideways, not along
the Ru-Cl axis. A second contact to the bridging Cl4 is 3.224 A. **No oxygen site exists in
the deposited model**, so the four diethyl ether molecules of the crystal formula are absent
from both the calculations and the structural analysis.

---

## 3. Scope and interpretation

The question has three distinct parts, and they are answered separately:

1. **Intramolecular relative handedness.** Settled crystallographically and reproducibly: the
   measured anion is homochiral (M,M), C2-symmetric, with a proper two-fold relating the
   halves. This is a molecular property, not a packing accident - all four anions in the cell
   show it.
2. **Enantiomeric composition of the sample.** Not determined. The space group is
   centrosymmetric and the cell contains two (M,M) and two (P,P) anions; the crystal is
   therefore racemic (or racemically twinned) and cannot by itself indicate an enantiomeric
   excess. No measurement of bulk chirality was attempted.
3. **The surrounding salt.** Characterised geometrically only: one charge-assisted N-H...Cl
   hydrogen bond per anion, no modelled solvent, no lattice energy. Any statement that the
   cation or the solvent *selects* a diastereomer is unsupported by this work.

**Transfer to the salt.** The gas-phase free energies omit exactly the interactions that
differ most between diastereomers in a crystal - the anion-cation hydrogen bond and the
solvent. Because the two diastereomers differ mainly by one H...H contact at the ligand
interface, a lattice environment able to donate a hydrogen bond to a terminal chloride can
plausibly shift the balance by several kJ/mol, which is the entire size of the computed
difference. The conclusion that the two arrangements are close in energy is therefore robust;
any numerical preference is not transferable.

---

## 4. Key intermediate results

| quantity | value | source |
|---|---|---|
| independent anions per cell | 4 (C72H56Cl5P4Ru2) | build_report.json |
| determinant of half-to-half operation | +1.0 | build_report.json |
| atoms matched / max deviation | 68 / 0.000 A | build_report.json |
| anions homochiral vs meso | 4 vs 0 | cell_chirality.json |
| biphenyl twist (crystal) | -107.22 deg, both ligands | build_report.json |
| Ru-Ru, crystal / xTB / DFT | 3.320 / 3.290 / 3.364 A | build_report, geometry_check, dft_geometry_check |
| imaginary frequencies | 0 of 411 (all three isomers) | Hessian stdout logs |
| homochiral ligand superposition | 0.001 A (xTB), 0.000 A (DFT) | geometry_check, dft_geometry_check |
| meso proper / mirror-allowed ligand RMSD | 3.439 / 0.727 A (xTB) | structural_fingerprint |
| closest H...H, homochiral / meso (xTB) | 2.703 / 2.369 A | structural_fingerprint |
| N...Cl hydrogen bond | 3.209 A, N-H...Cl 161.4 deg | integrity_and_salt |
| enantiomer control residual | at most 0.43 kJ/mol | thermochemistry_final |

---

## 5. Failures, gaps and how they were handled

* **GoodVibes quasi-harmonic thermochemistry** (job `job_d6dcf6dbd76a4909bf05838c3e5468ba`)
  failed: it rejected the xTB frequency file as "may not have terminated normally". Both
  input variants (g98.out alone; g98.out with the paired structure) were tried. All
  thermochemistry therefore comes from the **native xTB RRHO block** printed in the Hessian
  logs, which is internally consistent across the three isomers.
* **ORCA re-optimisation of the enantiomer** (job `job_25f7e884f8b54488916002acd8d672d9`)
  ran 27 608 s and produced only `.tmp` files, no `.out`; it was cancelled. The enantiomer
  degeneracy is established instead by the xTB pair (0.057 kJ/mol) and by the ORCA single
  points (-0.43 kJ/mol), which is sufficient for a control.
* **Homochiral GFN2 Hessian at the r2SCAN-3c geometry** needed two attempts: the first
  (`job_e9ae3bb703d54a91811d2b2eab374b55`) was cancelled at 20 027 s, and the second
  (`job_19cfdb902c4c4c21b2f9530ce9670e74`) completed in 17 944 s. Level B is therefore
  complete, but only as single points on the DFT surface: the GFN2 energy rises by 43.88
  (homochiral) and 45.67 (meso) kJ/mol on going from the xTB minima to the r2SCAN-3c
  geometries, and the RRHO thermal correction there is 2411.20 / 2410.64 kJ/mol against
  2426.27 / 2424.73 at the xTB minima. These numbers show that the two surfaces relax to
  structurally different points, which is the origin of the sign change between levels A and
  C: level B still favours meso (-3.51) while the r2SCAN-3c single points at the xTB
  geometries favour homochiral (+3.03), so the electronic-structure method and the geometry
  each move the answer by several kJ/mol.
* **Conformational space** was sampled by torsion rotamers only (seven per diastereomer), not
  exhaustively. Ring flips, correlated multi-rotor moves and rotamer pairing between the two
  ligands of one anion were not enumerated.
* **r2SCAN-3c optimisations** used Normal convergence (RMS gradient threshold 1e-4 Eh/bohr;
  achieved 1.8e-5 and 1.4e-5) and no r2SCAN-3c frequencies were computed, so the DFT minima
  are not verified as minima by Hessians.
* **Not attempted** (out of scope by task definition): lattice energy, crystal packing,
  solvent model, counterion quantum calculation, interconversion pathways and rates, ligand
  exchange, catalytic relevance.

---

## 6. Resource use

About 100 managed jobs were submitted over the run: 3 GFN2-xTB geometry optimisations of the
stereoisomers, 3 GFN2-xTB Hessians, 12 GFN2-xTB conformer optimisations, 1 GFN2-xTB Hessian
at a DFT geometry, 3 ORCA r2SCAN-3c single points, 2 completed ORCA r2SCAN-3c re-optimisations
plus 1 cancelled, and 10 JobContext-managed analysis programs. Aggregate wall time across all
job records is 39.4 h and aggregate user CPU 326 core-hours. The largest single
consumers were the two ORCA re-optimisations (11 593 s homochiral, 16 301 s meso), the
cancelled enantiomer re-optimisation (27 608 s) and the three GFN2 Hessians at DFT
geometries (20 027 s cancelled, 20 541 s and 17 944 s completed). Peak concurrency was 12 GFN2 jobs at 4 cores
each.

---

## 7. Files

* Candidates: `outputs/execution_jobs/job_414e09f479794bc28a704ecfaedd7ff3/outputs/candidates/`
* Relaxed geometries: `job_1ddb6d8c4abb4312aa7e566c7545180c`, `job_1096308c292543cfa195004c8ddb55ab`,
  `job_f23eba9d49d14cc2b6ad36bb15181f39` (GFN2-xTB); `job_f9f78b3e842f4567b898275b23c8481f`,
  `job_178b1a6d85e3426fa3a8218a5d406ebb` (ORCA)
* Hessians and thermochemistry logs: `job_16743dd8136f413bb6f210d4870e81d8`,
  `job_25e9273db7bf44e28816fedc9086966e`, `job_7e73391228ef42239544df130bda7f84`,
  `job_064886484edb4334b246c49b448815e4`, `job_19cfdb902c4c4c21b2f9530ce9670e74`
* Analysis JSON (all under `outputs/execution_jobs/<job>/outputs/analysis/`):
  `cell_chirality.json`, `geometry_check.json`, `dft_geometry_check.json`,
  `thermochemistry.json`, `thermochemistry_final.json`, `conformer_spread.json`,
  `structural_fingerprint.json`, `integrity_and_salt.json`
* Programs: `code/build_candidates.py`, `code/cell_chirality.py`,
  `code/check_optimised_geometries.py`, `code/check_dft_geometries.py`,
  `code/make_conformers.py`, `code/conformer_spread.py`, `code/structural_fingerprint.py`,
  `code/integrity_and_salt.py`, `code/final_thermochemistry.py`

Full machine-readable record: `report/results.json`.
