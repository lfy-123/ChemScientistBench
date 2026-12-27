# BDD → 3T-CN substitution in PM6-derived backbones: which effects belong to the units and which to the backbone

## 1. Direct answer

The calculations compare matched, methyl-truncated, H-capped segments BDT-F–BDD–BDT-F–BDD and BDT-F–BDD–BDT-F–3T-CN. 3T-CN is connected through its 5″ end, and its unprimed 5 end is capped with H. Electronic structure uses B3LYP-D3BJ/def2-SVP on GFN2-xTB geometries, neutral singlet, gas phase.

**Donor energetics (calculated):**
- Substituting the terminal unit lowers the segment HOMO by only **0.042 eV** (−4.916 → −4.958 eV).
- It lowers the LUMO by **0.020 eV** (−2.691 → −2.711 eV). The KS gap changes by +0.021 eV.
- In both segments the HOMO sits mainly on the internal BDT-F/BDD units: 43.6 vs 42.0 % on the third BDT-F. The terminal residue carries 17.9 % (BDD) vs 18.3 % (3T-CN).
- So 3T-CN does not move the HOMO. It deepens it slightly, by a through-bond inductive effect from the cyano-bearing chain end.

**Units vs backbone (calculated):**
- Isolated units: 3T-CN has a slightly deeper HOMO than BDD (−0.054 eV) and a *higher* LUMO (+0.078 eV), so it looks like a weaker acceptor.
- The HOMO tendency transfers to the backbone but is attenuated: −0.054 (unit) → −0.050 (junction dimer) → −0.042 eV (tetramer).
- The LUMO tendency does **not** transfer. In the tetramer the LUMO concentrates on the internal BDD (51.1 → 57.3 %) and withdraws from the terminal 3T-CN (22.4 → 14.6 %). As a result the segment LUMO is essentially unchanged (−0.020 eV) rather than raised.
- Isolated-unit properties therefore overstate the electronic consequence of the substitution.

**Terminal junction structure (calculated, GFN2-xTB):**
- The BDT-F–3T-CN junction is as planar as the BDT-F–BDD junction. S–C–C–S is anti in both: −179.9° vs −176.8° in the tetramers.
- The 90° torsional barriers are nearly equal: 5.70 vs 5.98 kcal/mol.
- The differences are small:
  - a larger syn penalty (2.00 vs 1.00 kcal/mol);
  - a marginally longer link (1.4239 vs 1.4214 Å);
  - an extra close S···H contact across the link (2.71–2.78 Å).
- Loss of backbone planarity at the substituted junction is **not** what changes the material.

**Molecular contribution to aggregation (calculated relationship plus proposed implication):** 3T-CN carries two unit-intrinsic features into the backbone.
1. Its two internal thiophene–thiophene torsions have nearly isoenergetic syn and anti forms: 0.18 and 0.03 kcal/mol apart, barriers ≈ 5.5 kcal/mol. This gives conformational and shape heterogeneity that the fused BDD core does not have.
2. It carries a strong local dipole: 4.0 D for the unit, and the tetramer dipole rises from 2.14 to 5.84 D.

*Proposed, not computed:* randomly placed 3T-CN sites add conformational disorder and irregular dipoles while keeping conjugation intact. This would be expected to make π-stacking less regular and so moderate PM6's strong aggregation, with only a small effect on donor HOMO energetics. No interchain or bulk calculation was done, so this implication is not tested.

**One account:**
- The substitution changes donor electronics little, because the backbone frontier orbitals are held by the internal BDT-F/BDD units. The isolated 3T-CN acceptor weakness is largely screened out on incorporation.
- The cyano group deepens the HOMO only slightly.
- The structural consequence comes from the conformational softness and polarity that the 3T-CN unit itself carries. It does not come from a twisted junction.

## 2. Workflow, software and parameters

| Step | Software / method | Key settings |
|---|---|---|
| Build (I1) | RDKit 2025.09.5, residue SMILES templates + molzip; ETKDGv3 / MMFF94 seeds | methyl for all alkyl chains, H caps, atom→residue map |
| Conformers (I2) | CREST iMTD-GC | GFN2-xTB `--quick --ewin 6` (units, dimers); GFN-FF `--ewin 8` (tetramers); charge 0, uhf 0 |
| Tetramer geometry (I3) | xTB 6.7.1 GFN2-xTB | `--opt tight`; converged in 79 / 94 cycles |
| Electronic structure (I4) | ORCA 6.1.1 | B3LYP D3BJ def2-SVP def2/J RIJCOSX TightSCF; neutral singlet; Löwdin reduced orbital populations per MO |
| Orbital decomposition and geometry (I5) | Managed Python analysis | per-residue sums of MO populations; S–C–C–S, link length, contacts < 3.6 Å |
| Torsion scans (I6) | GFN2-xTB relaxed scans | 0–180°, 19 points, force constant 1.0 |

Temperature: all reported energies are 0 K electronic energies. CREST used its default MTD sampling and 298 K ranking. No thermal corrections were applied.

## 3. Key intermediate results

### Frontier levels and dipoles (B3LYP-D3BJ/def2-SVP, eV / D)

| System | HOMO | LUMO | Gap | Dipole |
|---|---|---|---|---|
| unit BDT-F | −5.248 | −1.787 | 3.461 | 0.00 |
| unit BDD | −5.423 | −2.237 | 3.186 | 0.14 |
| unit 3T-CN | −5.478 | −2.160 | 3.318 | 4.00 |
| dimer BDT-F–BDD | −5.058 | −2.490 | 2.568 | 1.38 |
| dimer BDT-F–3T-CN | −5.108 | −2.460 | 2.648 | 3.84 |
| tetramer …–BDD | −4.916 | −2.691 | 2.225 | 2.14 |
| tetramer …–3T-CN | −4.958 | −2.711 | 2.247 | 5.84 |

Differences, 3T-CN minus BDD:

| Level | ΔHOMO (eV) | ΔLUMO (eV) |
|---|---|---|
| unit | −0.054 | +0.078 |
| dimer | −0.050 | +0.030 |
| tetramer | −0.042 | −0.020 |

GFN2-xTB tetramers give the same direction: ΔHOMO −0.038 eV, dipole 2.99 → 6.71 D.

### Residue decomposition in the tetramers (% on units 1–4; unit 4 = BDD / 3T-CN)

| MO | BDD chain | 3T-CN chain |
|---|---|---|
| HOMO−1 | 62.6 / 15.4 / 14.7 / 7.3 | 61.4 / 15.1 / 14.7 / 8.8 |
| HOMO | 8.9 / 29.6 / 43.6 / 17.9 | 10.0 / 29.7 / 42.0 / 18.3 |
| LUMO | 4.7 / 51.1 / 21.9 / 22.4 | 5.4 / 57.3 / 22.7 / 14.6 |
| LUMO+2 | 0.0 / 38.5 / 7.5 / 54.0 | 0.0 / 29.8 / 10.0 / 60.2 |

Check: each isolated unit gives 100 % on itself. In the 3T-CN chain the orbital with the most weight on 3T-CN is LUMO+2 (−2.358 eV, 60 %), 0.35 eV above the LUMO.

### Junction geometry and torsional potentials

| Junction / bond | Minimum | E(90°) − E(min) | E(syn) − E(anti) |
|---|---|---|---|
| BDT-F–BDD junction | anti | 5.98 | 1.00 |
| BDT-F–3T-CN junction | anti | 5.70 | 2.00 |
| 3T-CN internal torsion b | syn ≈ anti | 5.46 | −0.18 |
| 3T-CN internal torsion a | syn ≈ anti | ≈ 5.6 | ≈ 0.03 |
| BDD core–thienyl (reference) | — | **failed / excluded** | — |

All values are in kcal/mol. For internal torsion a, frame 0 of the scan is the unconstrained start structure, so it is excluded.

CREST ensembles show the same pattern: in all low-lying tetramer conformers every inter-unit S–C–C–S torsion is anti and planar within 3°.

## 4. Output files

- Structures and build metadata: `outputs/execution_jobs/job_50f20e9373d446298804bcef22dfd8b6/outputs/build_summary.json`
- CREST ensembles:
  - units: `job_eda98d76…`, `job_d57da3bc…`, `job_b9663fa5…`
  - dimers: `job_9ef9eb85…`, `job_4edc8aee…`
  - tetramers: `job_5947700b…`, `job_9c9e5bbb…`
  - each in its `crest_conformers.xyz`; torsion check in `job_2c90f374…/outputs/ensemble_torsions.json`
- GFN2 tetramers: `job_8441f8e8…/xtbopt.xyz`, `job_b80229b2…/xtbopt.xyz`
- ORCA outputs (`stdout.log`):
  - tetramers: `job_38580d7e…`, `job_88cea1da…`
  - dimers: `job_bec1e06b…`, `job_4f95cae6…`
  - units: `job_efa929cf…`, `job_e3df66ee…`, `job_9cc6f112…`
- Orbital decomposition: `outputs/execution_jobs/job_b12349416c114d40bc07a33951b8b0a3/outputs/dft_unit_analysis.json`
- Scans: `outputs/execution_jobs/job_513771a92a3b433dab5ad56f5964c6c9/outputs/scan_analysis.json`; raw `xtbscan.log` in jobs `a7d61b23`, `b68d12c3`, `89ab1145`, `2f3d4e9e`, `b716fc78`
- Scripts and inputs: `code/`

All job directories are under `outputs/execution_jobs/`. Full paths are listed in `report/results.json`.

## 5. Failed or incomplete calculations

- **BDD core–thienyl reference scan (job_89ab1145…):** the energy rises to 79 kcal/mol, then drops by 77 kcal/mol between 150° and 160°. That is steric locking against the BDD carbonyl/methyl followed by a discontinuous relaxation. The scan is invalid, so no BDD-internal barrier is reported. The claim of greater BDD rigidity rests on its fused core (no internal rotatable inter-ring bond inside the dione core) and on CREST ensembles. It does not rest on a calculated BDD-internal barrier.
- **First orbital-decomposition run (job_2e7171a4…):** a parser bug returned no populations. It was corrected and rerun as job_b1234941….

## 6. Limitations and unresolved questions

- Frontier differences of 0.02–0.05 eV are Kohn–Sham eigenvalues from one functional/basis on single conformers. They may be comparable to conformer-to-conformer scatter (not quantified). They are not IPs or EAs, and not solid-state HOMO levels.
- Geometries are GFN2-xTB, not DFT. The scans are also GFN2-xTB.
- Methyl truncation removes the steric influence of the 4″-octyl group, which sits next to the substituted junction.
- 3T-CN was modeled only at the chain end. In the random copolymer it sits between two BDT-F units, so its frontier share and dipole cancellation may differ.
- No π-stacked dimers, no interchain interaction energies, no solvent. Every aggregation statement beyond the single-chain conformational and dipole relationships is a proposed implication.
- The model cannot separate:
  - steric from electronic contributions to interchain packing;
  - dipolar from dispersion contributions to aggregation;
  - sequence-randomness effects.

## 7. Resource use

Wall times: about 125 s to build structures; CREST 5–43 min per system on 4–10 cores; xTB optimizations about 1 min each on 8 cores; ORCA single points 1–12 min on 4–16 cores; scans 15–105 s each. Peak concurrent use was 48 cores. No GPU was used.
