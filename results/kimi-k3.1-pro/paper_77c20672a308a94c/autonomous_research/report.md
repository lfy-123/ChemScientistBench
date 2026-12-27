# BDD-to-3T-CN substitution in a PM6-derived finite backbone

## Direct response

The calculations support a **modest and context-dependent electronic response**, not a simple “nitrile lowers every frontier level” explanation.

1. **Isolated-unit effect.** At PBE0/def2-SVP/D3BJ on the original tight GFN2-xTB geometries, 3T-CN relative to BDD has
   - ΔHOMO = **−0.0450 eV**;
   - ΔLUMO = **+0.0950 eV**;
   - Δ(HOMO–LUMO gap) = **+0.1400 eV**.
   Thus the computed HOMO is only slightly more negative, while the LUMO becomes less negative and the molecular Kohn–Sham gap increases.

2. **Matched-junction effect.** The third-BDT-F/fourth-unit controls preserve this direction at both near-planar geometry selections:
   - original junctions: ΔHOMO = **−0.0539 eV**, ΔLUMO = **+0.0484 eV**, Δgap = **+0.1023 eV**;
   - lowest-sampled c3 junctions: ΔHOMO = **−0.0366 eV**, ΔLUMO = **+0.0741 eV**, Δgap = **+0.1107 eV**.

3. **After incorporation into the specified four-unit chains, the signs reverse.**
   - ΔHOMO = **+0.0195 eV**;
   - ΔLUMO = **−0.0284 eV**;
   - Δgap = **−0.0479 eV**.
   This is not a clean intrinsic substituent effect: the independently optimized chains have different global torsions. Moreover, **55.6%/55.2% of the HOMO and 78.9%/76.9% of the LUMO** in the BDD/3T-CN chains lie on the *unchanged internal BDD residue*. The terminal fourth residue carries only 0.432%/0.264% of the respective LUMOs. The chain-level sign reversal therefore cannot be attributed uniquely to nitrile electronics.

4. **Aggregation-oriented molecular evidence is qualified.** Isolated 3T-CN is much more polar than BDD (5.46683 versus 0.05314 D), and the original junction and chain comparisons have larger dipoles after substitution (+1.96210 and +3.27129 D). But the lowest-sampled junction pair gives **−0.75754 D**, so dipole change is conformation dependent. Both chemistries access near-planar terminal junction motifs and have only small terminal Mayer-order differences. These results make conformation-dependent intermolecular polarity a reasonable hypothesis for further packing studies, but **do not determine the sign or magnitude of bulk aggregation**.

The defensible explanation is consequently a combination of small local orbital shifts, geometry-sensitive polarity, and backbone/conformational coupling. The finite models cannot separate all of these contributions, and they do not establish polymer band edges, packing free energies, morphology, or device behavior.

## Molecular identities and conventions

All identities came from `data/inputs/system.json`; no input file was modified. Every long 2-ethylhexyl or octyl substituent was replaced by methyl in both chains and unit controls. Both unused terminal backbone valences were capped with H without changing the conjugated skeleton.

The final graph job was `job_cdf782016f3d472c92ae6c276a27a0de`. RDKit sanitization, atom maps, neutral charge, zero radical electrons, and ring counts were checked before calculations.

| Object | Formula | Total atoms, including H |
|---|---|---:|
| BDT-F | C20H12F2S4 | 38 |
| BDD | C20H12O2S4 | 38 |
| 3T-CN | C15H11NS3 | 30 |
| BDT-F–BDD–BDT-F–BDD (`chain_BDD`) | C80H42F4O4S16 | 146 |
| BDT-F–BDD–BDT-F–3T-CN (`chain_3TCN`) | C75H41F4NO2S15 | 138 |
| BDT-F–BDD junction control | C40H22F2O2S8 | 74 |
| BDT-F–3T-CN junction control | C35H21F2NS7 | 66 |

The substituted terminal link is **third BDT-F CORE_9 to 3T-CN R5 (5″)**. In `chain_3TCN` this is atom 82 to atom 122, zero based. The unprimed L5 end remains H capped. The BDD comparison uses the corresponding terminal PL5 site.

Primary identity evidence: `outputs/execution_jobs/job_cdf782016f3d472c92ae6c276a27a0de/outputs/molecular_identity.json`.

## Action sequence, software, and parameters

### 1. Graph construction and verification

- RDKit 2025.09.5 in the managed `core` runtime.
- Independently sanitized the aromatic BDT core rather than manually forcing a Kekulé pattern.
- Constructed the supplied BDD graph explicitly and the required 5,5″-connected 3T-CN residue.
- Preserved residue labels through cap-H removal and atom reindexing.
- Program: `code/build_and_verify_molecules.py`.
- Outputs: `outputs/execution_jobs/job_cdf782016f3d472c92ae6c276a27a0de/outputs/structures/` and the identity JSON above.

### 2. Initial and conformer geometries

- Starting structures: deterministic ETKDGv3 embeddings with random coordinates followed by MMFF94s pre-relaxation.
- Five additional starts per object were generated with deterministic seeds and combined with the original start, giving six sampled structures per object.
- All 42 tight optimizations (seven originals and 35 alternatives) converged at **GFN2-xTB tight**, neutral singlet (`charge=0`, `unpaired_electrons=0`).
- xTB version: 6.7.1.
- Conformer preparation: `code/prepare_conformer_batch.py`, job `job_acb325c78a244617ba90ef9870c73226`.
- Original four-unit energies were −279.959295798965 Eh (`chain_BDD`) and −260.262953211421 Eh (`chain_3TCN`). They are listed for provenance only; the formulas differ, so total energies are not a substitution or stability energy.

### 3. Electronic structure

- ORCA 6.1.1 `calculate_orbitals` actions.
- **PBE0/def2-SVP/D3BJ**, gas phase, neutral singlet, on tight GFN2-xTB geometries.
- Three isolated units and two original junction controls; two lowest-sampled c3 junction controls; both original four-unit chains.
- All seven final DFT native outputs used here show SCF convergence and normal ORCA termination.
- MO coefficients, basis-shell data, and overlap matrices were exported using `orca_2json` with `code/orca_mo_export.json.conf`.
- Residue MO populations use \(p_\mu=c_\mu(Sc)_\mu\), summed over basis functions by atom and then residue. Every reported orbital normalization \(c^TSc\) was within \(10^{-5}\) of one.
- Dipoles were parsed from ORCA property files and converted with 2.541746473 D per atomic unit. Earlier parser versions were superseded and are not cited.
- Analysis: `code/analyze_electronic_structure.py`, final job `job_b4614a4531ce4a829d116a6d7baf2441`.
- Geometry/conformer/DFT consolidation: `code/analyze_geometry_and_scans.py`, job `job_0695340f2a0343d199ad3baeac6e045e`.
- Four-unit MO analysis: `code/analyze_chain_orbitals.py`, job `job_a87d6740fd4d41aeb2896b95caf797ed`.

### 4. Relaxed torsion scan

- pysisyphus RFO with GFN2-xTB, xTB initial Hessian, `gau_loose`, maximum 80 cycles.
- Thirteen target points from 0° to 180° at 15° intervals.
- BDD junction job `job_87a9ee3bf8784cc1ae04ac97e312bf6f` completed all 13 points with converged native status.
- The corresponding 3T-CN job `job_4065bc5b8a974824a2e0562db2161a27` failed at backend runtime because xTB SCC did not converge (`crashed_calculator_000/.sccnotconverged`). No comparative 3T-CN barrier is reported.

## Electronic results

### Original isolated units and matched junctions

All values are Kohn–Sham eigenvalues in eV, not measured ionization energies or electron affinities.

| Object | HOMO | LUMO | Gap | Dipole (D) |
|---|---:|---:|---:|---:|
| BDT-F | −5.8297 | −1.5546 | 4.2751 | 1.82207 |
| BDD | −5.7905 | −2.2882 | 3.5023 | 0.05314 |
| 3T-CN | −5.8355 | −2.1932 | 3.6423 | 5.46683 |
| BDT-F–BDD | −5.5307 | −2.5195 | 3.0112 | 0.93971 |
| BDT-F–3T-CN | −5.5846 | −2.4711 | 3.1135 | 2.90181 |

| Direct difference, 3T-CN minus BDD chemistry | ΔHOMO (eV) | ΔLUMO (eV) | Δgap (eV) | Δdipole (D) |
|---|---:|---:|---:|---:|
| Isolated units | −0.0450 | +0.0950 | +0.1400 | +5.41369 |
| Original matched junctions | −0.0539 | +0.0484 | +0.1023 | +1.96210 |
| Lowest-sampled c3 junctions | −0.0366 | +0.0741 | +0.1107 | −0.75754 |
| Original four-unit chains | +0.0195 | −0.0284 | −0.0479 | +3.27129 |

The first three rows provide the local unit/junction evidence. The fourth row is an incorporation result at independently optimized geometries and must not be interpreted as the same controlled comparison.

Authoritative source: `outputs/execution_jobs/job_b4614a4531ce4a829d116a6d7baf2441/outputs/electronic_structure_summary.json`.

### Bond orders, charges, and orbital localization

The original terminal-link Mayer orders are 1.19770 (BDD junction) and 1.18394 (3T-CN junction), a difference of only −0.01377. At c3 they are 1.20073 and 1.18474, difference −0.01599. In the original four-unit chains the difference is +0.00595. These small, geometry-dependent changes do not support a uniquely much more double-bond-like 3T-CN link.

Original-junction residue charges are small and method dependent:

| Junction | BDT-F Mulliken (e) | Fourth-unit Mulliken (e) | BDT-F Löwdin (e) | Fourth-unit Löwdin (e) |
|---|---:|---:|---:|---:|
| BDD | −0.005997 | +0.005997 | −0.011687 | +0.011687 |
| 3T-CN | −0.032689 | +0.032689 | −0.007727 | +0.007727 |

The larger Mulliken partition for 3T-CN is not reproduced to the same magnitude by Löwdin analysis, so a strong charge-transfer claim is unwarranted.

Original-junction BDT-F residue shares of the normalized MO populations are:

| Orbital | BDD junction | 3T-CN junction |
|---|---:|---:|
| HOMO on BDT-F | 0.325676 | 0.325633 |
| LUMO on BDT-F | 0.153375 | 0.174827 |

The HOMO partition is almost unchanged, while BDT-F's LUMO share increases by about 2.15 percentage points. At c3 the HOMO BDT-F shares are 0.332348 and 0.334575.

### Four-unit chain orbitals

Both chain DFT calculations completed normally:

| Chain | HOMO (eV) | LUMO (eV) | Gap (eV) | Dipole (D) | Terminal Mayer order |
|---|---:|---:|---:|---:|---:|
| `chain_BDD` | −5.4545 | −2.6481 | 2.8064 | 2.11729 | 1.134888 |
| `chain_3TCN` | −5.4350 | −2.6765 | 2.7585 | 5.38858 | 1.140840 |

Native outputs:
- `outputs/execution_jobs/job_ba5169e7a36445da864d11e709914ba1/outputs/calculate_orbitals/orca/1956ccdcc89c/job.out`
- `outputs/execution_jobs/job_7d418661707843ccbfa43a0d124ff011/outputs/calculate_orbitals/orca/71c6cac9ba19/job.out`

Residue localization is recorded in `outputs/execution_jobs/job_a87d6740fd4d41aeb2896b95caf797ed/outputs/chain_mo_summary.json`. The frontier levels are dominated by the unchanged internal BDD site, which is a concrete reason not to equate the chain differences with a pure terminal nitrile effect.

## Geometry and conformational proxies

### Measured terminal junctions

| Geometry | Bond length (Å) | Signed dihedral (°) | Distance from nearest planar motif (°) |
|---|---:|---:|---:|
| Original BDD junction | 1.422899 | +4.3756 | 4.3756 |
| Original 3T-CN junction | 1.425267 | −2.7654 | 2.7654 |
| c3 BDD junction | 1.422606 | +1.2441 | 1.2441 |
| c3 3T-CN junction | 1.425315 | −1.8571 | 1.8571 |
| Original `chain_BDD` terminal link | 1.426915 | −175.8856 | 4.1144 |
| Original `chain_3TCN` terminal link | 1.428704 | +164.0770 | 15.9230 |
| Lowest-sampled `chain_BDD` c4 terminal link | 1.426880 | +172.1059 | 7.8941 |
| Lowest-sampled `chain_3TCN` c3 terminal link | 1.425534 | −2.9220 | 2.9220 |

The signed convention uses the smallest-index heavy ring neighbor on each side. Syn (near 0°) and anti (near 180°) motifs both occur across the samples. Their absolute torsions should be compared by distance to the nearest planar motif, not by treating 0° and 180° as distant conformations.

### Sampled conformer energies

| Object | Six-structure GFN2 energy span (kcal/mol) |
|---|---:|
| BDT-F | 0.71926 |
| BDD | 3.53905 |
| 3T-CN | 1.14842 |
| BDD junction | 6.35815 |
| 3T-CN junction | 2.20416 |
| `chain_BDD` | 15.52887 |
| `chain_3TCN` | 7.64588 |

The smaller spans after substitution are observations for these six starts, not proof of a globally flatter surface or a stiffness trend. Different minima and different chain folding also contribute.

The BDD relaxed scan gives E(90°)−E(0°) = **6.80190 kcal/mol** and E(180°)−E(0°) = **1.75799 kcal/mol**. It is a one-dimensional electronic-energy profile, not a torsional free energy. The failed 3T-CN scan prevents a matched barrier comparison.

Full numerical details and native result paths: `outputs/execution_jobs/job_0695340f2a0343d199ad3baeac6e045e/outputs/geometry_summary.json`.

## What can and cannot be said about aggregation

**Calculated molecular relationships:**

- 3T-CN introduces a large isolated-molecule dipole relative to the nearly nonpolar BDD control.
- Polarity changes persist in the original junction and chain selections but reverse in the lowest-sampled junction pair.
- Both terminal chemistries adopt near-planar motifs in the small conformer sample.
- Terminal bond lengths and Mayer orders differ only modestly.
- Local frontier-level shifts do not transfer unchanged to the four-unit chain.

**Proposed but untested bulk implication:** conformation-dependent dipoles and torsional preferences could alter intermolecular packing or aggregation. This requires explicit intermolecular and environment-dependent calculations to test.

**Not established here:** aggregation free energy, aggregation direction or strength, polymer conformational entropy, random-sequence composition effects, morphology, optimal 3T-CN percentage, device efficiency, or voltage. Methyl substitution also removes long-side-chain steric and entropic effects that can be important in the real materials.

## Failed, superseded, and incomplete work

- **Scientific numerical failure:** 3T-CN relaxed scan `job_4065bc5b8a974824a2e0562db2161a27`, xTB SCC nonconvergence. Diagnostic: `outputs/execution_jobs/job_4065bc5b8a974824a2e0562db2161a27/status.json`. No 3T-CN scan values are supplied.
- **Resolved chemical-construction failures:** early manual BDT Kekulé attempts failed sanitization. They were replaced by the independently sanitized core and the final verified graph job above.
- **Resolved execution/input failures:** initial raw workspace paths in batch children, hyphenated managed-input names, artifact-wrapper assumptions, and invalid ensemble/result-JSON orbital inputs were corrected. They are not scientific results.
- **Superseded analysis:** earlier electronic-analysis versions had incorrect dipole parsing. Only final job `job_b4614a4531ce4a829d116a6d7baf2441` is used for the original five-object electronic table.
- No saved successful chain DFT or conformer result was discarded: the recovered chain DFT jobs, all 25 recovered unit/chain conformer jobs, and the two chain MO exports were inspected and incorporated.

## Reproducibility and output index

Machine-readable evidence and stable cross-links are in `report/results.json`.

Principal outputs:

- Identity: `outputs/execution_jobs/job_cdf782016f3d472c92ae6c276a27a0de/outputs/molecular_identity.json`
- Five-object electronic analysis: `outputs/execution_jobs/job_b4614a4531ce4a829d116a6d7baf2441/outputs/electronic_structure_summary.json`
- Geometries, conformers, chain DFT, and BDD scan: `outputs/execution_jobs/job_0695340f2a0343d199ad3baeac6e045e/outputs/geometry_summary.json`
- Chain residue orbital populations: `outputs/execution_jobs/job_a87d6740fd4d41aeb2896b95caf797ed/outputs/chain_mo_summary.json`
- Best-sampled junction DFT: `outputs/execution_results/f3de5cfb621a2956e31094bebc584a8a9ba8e539daeddca37ba3c29ea518d708.json` and `outputs/execution_results/6852523dcc3c7001e736098db5d3975a5dd02236ec59cfd481e5bde5c487ed7d.json`
- BDD scan: `outputs/execution_jobs/job_87a9ee3bf8784cc1ae04ac97e312bf6f/_tool_artifacts/objects/art_608381d4749f44f49c2b40583c787927.json`
- Failed 3T-CN scan: `outputs/execution_jobs/job_4065bc5b8a974824a2e0562db2161a27/status.json`

Resource settings are recorded per job in `outputs/execution_jobs/<job_id>/status.json`. DFT jobs requested 8 cores and 20–24 GB; unit/junction/chain conformer jobs requested 2–4 cores and 4–8 GB; analysis/export jobs requested up to 4 cores and 20 GB. No GPU was used. The resource envelope was 48 logical cores and 204800 MiB.
