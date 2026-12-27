# Electron acceptance by PAl12 with B(C6F5)3: evidence-bounded report

## Bottom line

**The n=0 result is minimum-validated; the requested intact-ligand n=1/n=2 family trend is not.** The selected full-composition n=1/n=2 stationary pairs yield positive conditional affinities, but every ligated final structure has imaginary modes and a broken supplied ligand bond (C26–F42). The numerical n=1/n=2 values below are therefore for **reconstructed, non-minimum structures**, not validated intact B(C6F5)3 complexes.

## Definitions and methods

- Isolated gas phase; ORCA 6.1.1 r2SCAN-3c, TightSCF/TightOpt for final structures and energies.
- Independent neutral and anionic optimizations with explicit charge and multiplicity. Free electron is the common zero and positive affinity means bound.
- \(AEA=(E+ZPE)_{neutral}-(E+ZPE)_{anion}\), using each state's own geometry and harmonic numerical-frequency ZPE (central differences, 0.005 bohr).
- Electronic-only \(AEA_{el}=E_{neutral}-E_{anion}\) is reported separately. No vertical or constrained value is substituted for it.
- Löwdin/FMO populations use core zero-based atoms 0–12, ligand A 13–46 and ligand B 47–80. Orbital eigenvalues are not total-energy affinities.
- Six decimals are arithmetic output resolution, **not** an uncertainty estimate. No density-functional, harmonic-ZPE or conformational error bar was quantified.

## Energies, states and affinities

| n | neutral state | E neutral (Eh) | ZPE neutral (Eh) | anion state | E anion (Eh) | ZPE anion (Eh) | AEAel (eV) | ΔZPE (eV) | AEA (eV) | validity |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---|
| 0 | q=0, M=2 | -3250.468481176231 | 0.01748704 | q=-1, M=3 | -3250.539925725916 | 0.01687560 | 1.944105 | 0.016638 | **1.960743** | validated minima |
| 1 | q=0, M=2 | -5458.807943616427 | 0.16921203 | q=-1, M=1 | -5458.935884750193 | 0.16856738 | 3.481456 | 0.017542 | **3.498997** | conditional: reconstructed, imaginary modes |
| 2 | q=0, M=2 | -7667.053486255953 | 0.32243173 | q=-1, M=1 | -7667.199594951052 | 0.32187199 | 3.975820 | 0.015231 | **3.991051** | conditional: reconstructed, imaginary modes |

Electron counts are PAl12: 171/172; PAl12BC18F15: 419/420; PAl12B2C36F30: 667/668 for neutral/anion. All three selected pairs have positive conditional/total-energy AEA, hence a bound added electron **at the stated structures and DFT level**. Only n=0 has both endpoints validated as minima.

### Spin correspondence and resolution

| n | selected anion | other candidate | triplet minus singlet electronic energy (eV) | other-candidate AEA (eV) |
|---|---|---|---:|---:|
| 1 | singlet | triplet | 0.033268 | 3.460883 |
| 2 | singlet | triplet | 0.399033 | 3.633592 |

The n=1 singlet–triplet separation is only 0.033268 eV and both structures are non-minimum/reconstructed; its spin ranking is therefore not a robust global ground-state assignment. The n=2 singlet is 0.399033 eV lower, but its triplet has seven imaginary modes and also reconstructs.

### Nominal ligand-count increments

| comparison | nominal value (eV) | defensible interpretation |
|---|---:|---|
| AEA(1) − AEA(0) | **+1.538254** | Arithmetic increase, but n=0 is validated and n=1 is not; not a validated intact-first-ligand effect. |
| AEA(2) − AEA(1) | **+0.492054** | Arithmetic increase between two reconstructed non-minimum pairs; not a validated intact-second-ligand effect. |

A validated resolution of either requested increment requires graph-intact, imaginary-mode-free endpoints. The present structural systematic error is unquantified and cannot be replaced by the six-decimal numerical precision.

## Structural validity

| state | imaginary modes (cm^-1) | longest supplied graph bond C26–F42 (Å) | closest B–Al contacts (Å) | framework |
|---|---|---:|---|---|
| n1_neutral | -37.72 | 3.005780 | 2.241 | reconstructed |
| n1_anion_singlet | -21.73, -11.87 | 3.116040 | 2.341 | reconstructed |
| n1_anion_triplet | -19.59 | 4.746897 | 2.357 | reconstructed |
| n2_neutral | -96.88, -11.26 | 2.995866 | 2.266, 2.490 | reconstructed |
| n2_anion_singlet | -17.47 | 3.012660 | 2.192, 2.262 | reconstructed |
| n2_anion_triplet | -44.98, -38.01, -30.44, -26.90, -24.19, -21.70, -15.28 | 4.957852 | 2.302, 2.310 | reconstructed |

The full atom count and short B–Al contacts do not establish intact ligation. The trajectory audit found no final ligated DFT structure retaining every supplied graph bond. Current-distance C26–F42 constraints preserved the broken distance and did not solve the problem. Targeted 1.40 Å constrained relaxations were interrupted before convergence; their partial structures and the inaccessible n=2-anion counterpart are not used as affinity evidence.

## Electronic redistribution

### 1. Binding neutral fragments (not electron attachment)

Loewdin fragment charges in the ligated **neutral**, referenced to neutral fragment sums, are:

| composition | core Δq (e) | ligand A Δq (e) | ligand B Δq (e) |
|---|---:|---:|---:|
| n=1 neutral | +1.806969 | −1.806969 | — |
| n=2 neutral | +2.388589 | −1.733777 | −0.654811 |

Thus the selected neutral reconstructed states show substantial loss of electronic population from the core atom group to ligand atom groups. The second ligand raises the positive core charge by 0.581620 e, but the two ligand groups are inequivalent. These are partition-dependent own-geometry diagnostics, not integer oxidation states or a validated intact-ligand mechanism.

### 2. Adding an electron to an already ligated cluster

Own-geometry selected-anion-minus-neutral fragment charge differences are:

| attachment | core Δq (e) | ligand A Δq (e) | ligand B Δq (e) | core share of one-electron response |
|---|---:|---:|---:|---:|
| n=1 doublet → singlet | −0.814374 | −0.185630 | — | 81.4% |
| n=2 doublet → singlet | −0.257616 | −0.288770 | −0.453622 | 25.8% |

Negative Δq denotes electronic-population gain and each row sums to −1 e within rounding. In n=1, most of the response is on the core; in n=2, 0.742392 e (74.2%) is gained on the two ligand groups. Because geometries relax and reconstruct, this is **not** a frozen-geometry vertical response and cannot by itself causally explain the nominal AEA increments.

Fragment spin sharing also changes: n=1 neutral core/ligand spins are 0.740952/0.259048; n=2 neutral core/ligand A/ligand B are 0.284886/0.230262/0.484852. The n=1 triplet has core/ligand spins 1.521843/0.478157, whereas selected singlets have zero spin by construction.

### Bonding and orbitals

Core–ligand off-diagonal Löwdin fragment bond-order sums are 4.501667 (n=1 neutral) and 4.138526 (n=1 singlet). For n=2, core–A/core–B values are 4.521610/1.345012 in the neutral and 4.525865/1.754569 in the singlet. These are sums over interfragment atom pairs, not single B–Al bond orders. They indicate strong, asymmetric interfragment electronic coupling in the reconstructed states.

| neutral state | alpha LUMO (eV) | beta LUMO (eV) | total-energy AEA (eV) |
|---|---:|---:|---:|
| n=0 | −3.1702 | −3.1641 | 1.960743 |
| n=1 | −3.7496 | −4.1477 | 3.498997 (conditional) |
| n=2 | −4.0007 | −4.8834 | 3.991051 (conditional) |

The bare anion triplet has occupied alpha frontier eigenvalues −0.7729 and −0.7007 eV and beta HOMO −1.9251 eV. The selected singlet-anion HOMOs are −2.3948 eV (n=1) and −2.9966 eV (n=2). These eigenvalues describe one-electron levels in their respective potentials; they are not substituted for total-energy AEA and do not yield the reported increments.

### Superatomic character

The calculations do **not** establish retention or loss of a complete superatomic shell configuration. Electron counts, open-shell occupations, frontier gaps and large interfragment populations are insufficient. A defensible shell assignment would require graph-intact validated minima and shell/angular-momentum-resolved orbital projections and energy ordering, followed by the same analysis on the anions.

## Research outcome and remaining work

1. **Supported:** n=0 AEA and positive binding at the stated r2SCAN-3c/harmonic-ZPE level.
2. **Conditional observations:** positive reconstructed n=1/n=2 stationary-pair affinities and nominal increases.
3. **Unresolved original question:** quantitative electron-acceptance changes caused specifically by one/two **intact** ligands at true minima.
4. Complete or replace the targeted intact-graph relaxations, release constraints, re-optimize each spin/state independently and obtain no-imaginary-mode NumFreq results. Then recompute AEA, both increments and populations on those validated endpoints.
5. Site/twist and opposite/angled/adjacent screening was not an exhaustive global search; no global ground-state claim is made.

## Provenance

`report/results.json` contains the complete state records, all energy/ZPE component quantities, spin alternatives, charge/spin/bond-order observations, executions, limitations and actual SHA256 artifact index. Key compact evidence:

- `outputs/execution_jobs/job_cf47515bf3664e30b75c6bf2ae5ac8c0/outputs/final_evidence.json` — SHA256 `f519e515f960ba6dfb9418c38e779553bad4568aa4b268a752408d942e5ec1af`.
- `outputs/execution_jobs/job_cf47515bf3664e30b75c6bf2ae5ac8c0/outputs/evidence_hashes.json` — SHA256 `f8b1d0f8c6d410d078e3dcfdd99d70ba73fbb655a909a338f27f8a85fee16fe0`.
- `outputs/execution_jobs/job_cf47515bf3664e30b75c6bf2ae5ac8c0/outputs/atom_mapping_n0.json`, `outputs/execution_jobs/job_cf47515bf3664e30b75c6bf2ae5ac8c0/outputs/atom_mapping_n1.json`, `outputs/execution_jobs/job_cf47515bf3664e30b75c6bf2ae5ac8c0/outputs/atom_mapping_n2.json` — complete atom maps and electron counts.
- Native frequency/population logs and final structures remain under their original `outputs/execution_jobs/<job_id>/` paths and are individually hash-linked in the JSON artifact index.

Managed evidence jobs: `job_f05c1fc1c6f242078a6a3bfdc4fe04a0` (affinities/populations), `job_5bdcc65e761649c7892afb9b42f97745` (graph audit), and `job_cf47515bf3664e30b75c6bf2ae5ac8c0` (compact evidence/hashes). Saved-job snapshot at 2026-12-07T13:48:27Z: 138 computation jobs (99 successful, 32 failed, 7 cancelled); aggregate core-hours were not reconstructed.
