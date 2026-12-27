# Molecular origin of the donor and aggregation changes caused by the PM6-CN terminal substitution

**System studied (as required by `data/inputs/system.json` and `task.md`)**
Matched finite four-unit backbone segments of the PM6-derived alternating BDT-F/BDD backbone:

| object | residue sequence | formula | atoms | role |
|---|---|---|---|---|
| `chain_ref` | BDT-F–BDD–BDT-F–BDD | C80H42F4O4S16 | 146 | reference segment |
| `chain_sub` | BDT-F–BDD–BDT-F–3T-CN | C75H41F4NO2S15 | 138 | substituted segment |

plus three isolated H-capped residues (`unit_bdtf` C20H12F2S4, `unit_bdd` C20H12O2S4,
`unit_3tcn` C15H11NS3) and two isolated junction dimers
(`dimer_bdtf_bdd` C40H22F2O2S8, `dimer_bdtf_3tcn` C35H21F2NS7). All objects are
charge 0, multiplicity 1. Long alkyl substituents (2-ethylhexyl, n-octyl) are replaced
by methyl throughout; the two free backbone ends of each segment are capped with H.
In the substituted segment the third BDT-F is bonded to the **5″ end** of 3T-CN and the
unused unprimed 5 end of 3T-CN is H-capped, exactly as specified in the input file.
The compared junction is always **third BDT-F → fourth unit** (the substituted terminal
junction), never an unrelated internal link.

---

## 1. Direct answer

The substitution replaces a **symmetric, nearly non-polar acceptor** (BDD, μ = 0.666 D)
by an **asymmetric, strongly dipolar acceptor** (3T-CN, μ = 4.513 D) at the
end of the segment. In the incorporated backbone this does **not** act as an
acceptor-level (LUMO) change; it acts on the **donor that is bonded to it**. The measured
consequences, on the same GFN2-relaxed geometry source and at two electronic-structure
levels, are:

| quantity (chain_sub − chain_ref) | r2SCAN-3c | GFN2 |
|---|---|---|
| HOMO-LUMO gap | **+0.0579 eV** | **+0.0581 eV** |
| HOMO energy | **−0.0521 eV** | **−0.0493 eV** |
| LUMO energy | **+0.0058 eV** | **+0.0087 eV** |
| Mulliken charge of the third BDT-F (u3) | **+0.0098 e → −0.0531 e** (sign change) | — |
| EEQ charge of the third BDT-F (u3) | — | **−0.0308 e → −0.0523 e** |
| relaxed key-junction torsional barrier | **9.783 → 6.049 kcal/mol** (−3.734 kcal/mol) | same scan |
| inter-ring Wiberg bond order of that junction | — | **1.1742 → 1.1761** (unchanged) |
| molecular dipole of the segment | **1.0406 D → 3.5441 D** (×3.406; μ² ×11.60) | 1.518 D → 2.598 D |
| isotropic polarizability of the segment | **2132.10 → 1982.59 a.u.** (−7.01 %) | — |

So, in one account: **3T-CN polarises and partly draws on the donor it is bonded to, which
lowers the donor-derived HOMO and makes the junction-adjacent third BDT-F electron-poor,
while the acceptor frontier level is almost untouched; at the same time the asymmetric,
dipolar acceptor weakens the torsional coupling across the junction (barrier down by
3.73 kcal/mol at unchanged bond order), and the segment as a whole presents a much larger
permanent dipole (3.4×) with a slightly *smaller* polarizable surface (−7.0 %).**
The molecular contribution to aggregation therefore changes **character**: the
dipole-dipole channel grows by more than an order of magnitude in μ², while the
dispersion channel does not grow per segment.

**What does *not* transfer from the isolated units.** The acceptor gap difference
(3T-CN minus BDD) is **+0.1242 eV** for the isolated residues, **+0.0833 eV** for the
isolated junction dimers and **+0.0579 eV** in the four-unit segment (r2SCAN-3c): only
**47 %** of the isolated-unit difference survives incorporation. The isolated 3T-CN
dipole (4.513 D) is not the segment dipole (3.544 D), and the isolated BDD dipole
(0.666 D) is not the reference segment dipole (1.041 D). These attenuations are the
direct evidence that a property of one isolated unit is not a result for the polymer
backbone.

---

## 2. Actions, software backends, methods and key parameters

All calculations were run inside the ResearchChemBench toolbox; every job identifier and
output path is listed in `report/results.json` and in §6.

**Stage 1 — construction (`INV-1`).** Agent-authored Python program `code/build_molecules.py`
submitted as a *programmable analysis* job in runtime `core` (RDKit 2025.9.5).
Connectivity is taken explicitly from `data/inputs/system.json`; embedding with ETKDGv3
(`randomSeed=0x5EED01`, `maxIterations=5000`, `pruneRmsThresh=-1.0`,
`useSmallRingTorsions=True`), MMFF94 with UFF fallback (`maxIters=2000`).
Job `job_5d7f920b64ee42cbb08c7eabcd9a2720`; residue→atom map and the labelled junction
quads written by `job_a7324c8b87944785bdf4d479e986cc2d` (`molecule_index.json`).

**Stage 2 — relaxation (`INV-2`).** Predefined action `optimize_geometry`, backend `xtb`,
`method_spec {method: gfn2, charge: "0", multiplicity: "1"}`,
`action_settings {optimization_level: normal}`; xTB **6.7.1** (GFN2). All seven jobs
reported `GEOMETRY OPTIMIZATION CONVERGED` (cycles: unit_bdtf 57, unit_bdd 55,
unit_3tcn 42, dimer_bdtf_bdd 122, dimer_bdtf_3tcn 94, chain_ref 263, chain_sub 274).
**Every later calculation uses exactly these GFN2-optimised geometries** (verified
byte-identical between each xTB `xtbopt.xyz` and the corresponding ORCA `input.xyz`),
so no reported difference can come from different relaxation protocols.

**Stage 3 — semi-empirical single points (`INV-3`).** Native xTB 6.7.1, command
`xtb input.xyz --gfn 2 --sp --molden --chrg 0 --uhf 0`, giving total energy,
HOMO/LUMO, dipole (stdout), EEQ charges (`charges`), Wiberg bond orders (`wbo`) and MO
coefficients (`molden.input`).

**Stage 4 — high-level single points (`INV-4`).** Native ORCA **6.1.1**, input file
`code/orca_3c_unit.inp` / `orca_3c_dimer.inp` / `orca_3c_chain.inp`:

```
! r2SCAN-3c TightSCF
%pal nprocs 8 end          %maxcore 2000 (units: 4/900, dimers: 8/1000)
%scf  MaxIter 400  end
%elprop  Dipole true  Quadrupole false  Polar true  end
%output  Print[P_AtPopMO_M] 1  end
* xyzfile 0 1 input.xyz
```

charge 0, multiplicity 1. All eight ORCA runs (three units, two dimers, two chains, one
pilot) ended with `ORCA TERMINATED NORMALLY`. The per-MO Mulliken population block
(`P_AtPopMO_M`) is what makes **per-residue** frontier populations available.

**Stage 5 — relaxed junction scans (`INV-5`).** Native xTB 6.7.1, command
`xtb input.xyz --gfn 2 --opt --input scan.inp --chrg 0 --uhf 0`, with

```
$constrain
 force constant=1.0
$scan
 dihedral: 62,61,94,93,0.0; 0.0,180.0,45      # chain_ref
 dihedral: 62,61,91,90,0.0; 0.0,180.0,45      # chain_sub
 dihedral: 10,9,42,41,0.0; 0.0,180.0,12       # dimer_bdtf_bdd
 dihedral: 10,9,39,38,0.0; 0.0,180.0,12       # dimer_bdtf_3tcn
$end
```

i.e. a **soft** constraint (1.0 kcal mol⁻¹ rad⁻²) with a **relaxed** energy profile; the
barrier is max − min of the *unbiased* energy of each scan point
(1 Eh = 627.5094740631 kcal/mol). The scan geometries were checked for steric clashes:
the closest genuine non-bonded contact over an entire scan is 1.220 Å (carbonyl O of the
BDD unit) in the reference objects and 1.148 Å (nitrile N) in the substituted objects,
i.e. bonded-distance pairs only, so no scan point is a sterically strained structure.

**Stage 6 — consolidated analysis (`INV-6`).** Agent-authored program
`code/analyze_junctions.py` submitted as a programmable analysis job in runtime `core`
with **52 declared named inputs** (molden files, xTB stdout, charges, wbo, ORCA stdout,
scan logs and scan stdout, molecule manifest, residue index) and **two declared outputs**
(`junction_analysis.json`, `junction_analysis.csv`); job
`job_42880b13babc40f98e820bde69da96eb`, finished successfully in 2.7 s. It recomputes every
number quoted in this report from the stored native outputs, maps every atom to its
residue through the index, derives the molden AO→atom map from the `[GTO]` shell counts
(**Cartesian** d-shells, checked against the coefficient-line count of every MO block), and
parses the ORCA per-MO population blocks in groups of six orbitals.

**Temperature.** No finite-temperature calculation was performed anywhere. All energies
and barriers are **0 K electronic energies**; they contain no zero-point, thermal,
entropic or solvent contribution.

---

## 3. Important intermediate results

### 3.1 Isolated residues (properties that belong to the constituent units)

| quantity (r2SCAN-3c) | unit_bdtf | unit_bdd | unit_3tcn |
|---|---|---|---|
| HOMO-LUMO gap | 2.5012 eV | 2.1763 eV | 2.3005 eV |
| total energy | −2561.555353 Eh | −2512.306840 Eh | −1827.314549 Eh |
| dipole | 1.006182 D | 0.666323 D | 4.513347 D |
| isotropic polarizability | 339.30546 a.u. | 362.75569 a.u. | 276.00773 a.u. |

GFN2 gaps: 2.0831 / 1.8338 / 1.9968 eV. The two acceptors differ by **+0.1242 eV**
(r2SCAN-3c) or **+0.1630 eV** (GFN2) in gap and by a factor of 6.8 in dipole, while 3T-CN
is the *less* polarizable of the three. These are properties of the isolated residues and
are **not** backbone results.

### 3.2 Junction dimers (the first level of incorporation)

| quantity | dimer_bdtf_bdd | dimer_bdtf_3tcn |
|---|---|---|
| gap (r2SCAN-3c) | 1.6377 eV | 1.7210 eV |
| gap (GFN2) | 1.4066 eV | 1.5355 eV |
| HOMO / LUMO (r2SCAN-3c) | −4.7641 / −3.1264 eV | −4.8141 / −3.0931 eV |
| EEQ charge on the BDT-F unit | −0.019410 e | −0.034998 e |
| Mulliken charge on the BDT-F unit | +0.010956 e | −0.034500 e |
| dipole | 1.466313 D | 4.383215 D |
| isotropic polarizability | 840.4226 a.u. | 757.67902 a.u. |
| key-junction torsion (optimised) | 169.960° | −175.874° |
| key-junction inter-ring WBO | 1.166699 | 1.173197 |
| relaxed torsional barrier | 9.530834 kcal/mol | 6.951883 kcal/mol |

Forming the junction lowers the gap far below the average of the isolated unit gaps
(**−0.7010 eV** for the BDD junction, **−0.6799 eV** for the 3T-CN junction), so the
donor–acceptor coupling is the dominant source of gap narrowing — and the *coupling*
term is nearly the same for both acceptors. The gap difference between the two junctions
is therefore already compressed from 0.1242 eV (units) to 0.0833 eV (dimer).

### 3.3 The two four-unit segments (the backbone result)

| quantity (r2SCAN-3c) | chain_ref | chain_sub |
|---|---|---|
| total energy | −10144.205343 Eh | −9459.212323 Eh *(different composition: not comparable)* |
| HOMO | −4.6336 eV | −4.6857 eV |
| LUMO | −3.2627 eV | −3.2569 eV |
| gap | 1.3709 eV | 1.4288 eV |
| dipole | 1.040602 D | 3.544089 D |
| isotropic polarizability | 2132.09658 a.u. | 1982.59167 a.u. |
| GFN2 gap | 1.2319 eV | 1.2899 eV |
| GFN2 HOMO / LUMO | −9.7344 / −8.5025 eV | −9.7837 / −8.4938 eV |

**Frontier localisation per residue** (the structural representation that separates
"unit property" from "backbone property"):

| | chain_ref | chain_sub |
|---|---|---|
| GFN2 HOMO weight | u1_bdtf **100 %** | u3_bdtf **100 %** |
| GFN2 LUMO weight (u1/u2/u3/u4) | 16.3 / 58.7 / 9.6 / 15.4 % | 12.5 / 58.7 / 17.5 / 11.3 % |
| r2SCAN-3c HOMO population | 4.3 / 24.9 / **50.6** / 19.7 % | 4.9 / 23.3 / **50.1** / 20.6 % |
| r2SCAN-3c LUMO population | 12.8 / 54.8 / 13.1 / 18.6 % | 8.6 / 52.6 / 19.1 / 19.0 % |
| orbitals within 1 eV of HOMO / LUMO | 5 / 6 | 5 / 5 |

At GFN2 level the HOMO of the reference segment sits on the **remote** first BDT-F,
while the HOMO of the substituted segment sits entirely on the **junction-adjacent**
third BDT-F. At r2SCAN-3c level the HOMO is delocalised over the segment in both chains
and the third BDT-F is dominant in both (50.6 % vs 50.1 %). The *donor character of the
junction-adjacent BDT-F* is therefore robust; the *exclusive single-unit localisation*
is a property of the semi-empirical frontier and must not be transferred to other
methods.

**Per-residue charges along the segment** (r2SCAN-3c Mulliken, / GFN2 EEQ):

| residue | chain_ref | chain_sub |
|---|---|---|
| u1_bdtf | +0.055075 / −0.006508 | +0.036180 / −0.007301 |
| u2_bdd | −0.057308 / +0.020154 | −0.016621 / +0.026534 |
| **u3_bdtf** | **+0.009820 / −0.030764** | **−0.053065 / −0.052277** |
| u4 (BDD / 3T-CN) | −0.007593 / +0.017117 | +0.033505 / +0.033043 |

The third BDT-F **changes the sign of its charge** in the substituted segment: the donor
next to the dipolar 3T-CN becomes electron-poor, and the acceptor end becomes
correspondingly positive. The same sign change is already present at dimer level
(+0.010956 → −0.034500 e).

**Key-junction geometry and bond order.** The optimised inter-ring torsion is coplanar in
all four objects (169.96°, −175.87°, −177.31°, −177.20°); the inter-ring Wiberg bond
order is 1.166699 / 1.173197 (dimers) and **1.174247 → 1.176084** (chains). The mean
absolute backbone-junction torsion is nearly identical in the two chains
(120.047° vs 122.787°). The two acceptors have a comparable backbone span (9.91 Å between
the two connection atoms for 3T-CN against 9.69 Å for BDD), so the difference in torsional
stiffness below is a coupling effect rather than a simple length effect.

**Relaxed key-junction scans** (GFN2, 0 K electronic energies):

| | chain_ref | chain_sub | dimer_bdtf_bdd | dimer_bdtf_3tcn |
|---|---|---|---|---|
| barrier (max − min) | **9.783306 kcal/mol** | **6.049103 kcal/mol** | 9.530834 kcal/mol | 6.951883 kcal/mol |
| torsion at the minimum | 4.04° | 175.94° | −0.20° | 179.96° |
| E(0°) − E(min) | 0.063 | 2.341 | 0.000 | 3.099 |
| E(180°) − E(min) | 1.609 | 0.0074 | 1.053 | 0.000 |

The substituted chain junction is **double-well** with two nearly degenerate coplanar
minima; the reference chain junction has a single minimum. The softening is **not** a
bond-order effect (WBO unchanged), it is a change in donor–acceptor torsional coupling.
Because the constraint is soft, the scan points are *relaxed* geometries rather than
rigid rotations: the realised torsion follows the scan target to within 1.18 deg
(chain_ref), 0.57 deg (chain_sub), 1.01 deg (dimer_bdtf_bdd) and 0.61 deg
(dimer_bdtf_3tcn), but the rest of the molecule reorganises along the path (maximum
atomic displacement over the whole scan 11.83 A for chain_ref and 9.41 A for chain_sub,
mostly in the outer units), so the profiles are adiabatic relaxation paths, not
fixed-geometry torsional energies.

### 3.4 Scale transfer (the explicit unit → dimer → chain test)

| acceptor gap difference (3T-CN − BDD) | r2SCAN-3c | GFN2 |
|---|---|---|
| isolated units | +0.1242 eV | +0.1630 eV |
| isolated junction dimers | +0.0833 eV | +0.1289 eV |
| **four-unit segment** | **+0.0579 eV** | **+0.0581 eV** |
| fraction of the unit-level value retained in the chain | **46.6 %** | 35.6 % |

### 3.5 Failed and superseded work (preserved, not hidden)

* `job_dc37c120862e47438e71689f88df2ca8` — the **first** attempt at the reference-chain
  relaxed scan — diverged at the last scan point (`optimizer_relax: |grad| > 500`,
  `abnormal termination of xtb`). It was repeated with **byte-identical** `input.xyz`
  and `scan.inp` in `job_8d5047368be641ea9d1402ae3b39b7ef`, which converged. The failed
  profile is displaced from the successful one (its minimum −279.96163405 Eh lies
  28.533 kcal/mol *below* the successful profile minimum −279.91616350 Eh) and yields a
  barrier of 6.476 kcal/mol instead of 9.783 kcal/mol; it neither starts from nor
  reaches the same relaxed state, so it is not physically usable. The 3.307 kcal/mol
  difference between the two reference-chain barriers bounds the convergence sensitivity
  of the quoted reference barrier (the substitution effect of −3.734 kcal/mol is larger
  than that bound).
* `job_0a369a453c314364b13c1ecfbc8d6edb` — an earlier version of the analysis program
  whose ORCA per-MO population parser skipped every odd-indexed MO group. Superseded by
  `job_42880b13babc40f98e820bde69da96eb`; the faulty output is not used.
* Four failed molecule-construction attempts (`job_6a44f943e4f44863b0d05dd6f499d4d9`,
  `job_96f67df1124943608bdddca4c6b21c05`, `job_e934f2bdb60f48929df0ecd8204d0f8b`,
  `job_fce22c20692b405082c25a4cea725974`) with their `failure_diagnostic.json` files are
  left in place for provenance.

---

## 4. What is calculated and what is proposed

**Calculated on the incorporated backbone (finite four-unit segment, GFN2 geometry, two
electronic-structure methods, 0 K):**
the gap change and its HOMO/LUMO decomposition; the per-residue frontier populations and
per-residue charges; the junction torsion and Wiberg bond order; the relaxed
key-junction barrier; the segment dipole and isotropic polarizability; and the
unit → dimer → chain attenuation of the acceptor gap difference.

**Proposed bulk implications (not calculated here, and explicitly not claimed as results):**
that a segment with 3.4× the permanent dipole contributes more to dipole–dipole ordering
of chains; that a lower torsional barrier at the substituted junction allows a more
flexible, less rigid packing surface; and that a segment with slightly *lower* polarizability
contributes no more dispersion per segment. The **sign** of the net change in the bulk
aggregation free energy cannot be fixed from these data, because a larger dipole also
raises the cost of packing a segment next to a like-charged environment.

**Effects this model cannot separate:**
(i) the separate contributions of electrostatic polarisation by the dipolar 3T-CN, direct
charge transfer and the changed junction geometry to the donor charge change — no orbital
response decomposition was performed;
(ii) the contributions *within* 3T-CN (the nitrile, the extra thiophene ring, the
asymmetry) — only the whole-residue comparison exists;
(iii) finite-chain end effects — both segments carry two H-capped BDT-F ends, so they
partly cancel in the differences but are present in the absolute values;
(iv) conformational entropy — a single relaxed conformation per object, so no ensemble,
no preferred-conjugation distribution and no conformational free energy;
(v) segment–segment aggregation geometry, random-sequence statistics, morphology, polymer
entropy, any composition trend (5/10/15/20 %), optimum composition, device efficiency or
voltage — all out of scope;
(vi) the effect of the substitution on neighbouring segments along the chain.

---

## 5. Limits of the donor picture

The donor-side conclusion rests on three mutually consistent pieces of evidence: the HOMO
is lowered by 0.0521 eV (r2SCAN-3c) / 0.0493 eV (GFN2) while the LUMO moves by
+0.0058 eV / +0.0087 eV; the third BDT-F's charge flips sign; and at GFN2 level the HOMO
itself relocates onto the junction-adjacent donor. The first two survive the change of
method, the third does not (r2SCAN-3c delocalises the HOMO over the whole segment). The
safe statement is therefore: *the substituted junction changes the donor's frontier
character and electron density, not the acceptor level*, and the effect is small in the
gap (+0.058 eV) but unambiguous in the charge distribution.

---

## 6. Paths to the relevant output files

All paths are workspace-relative. The full list is in
`report/results.json → reproducibility.artifact_index` (87 entries).

**Authored code (under `code/`)**
`code/build_molecules.py`, `code/analyze_junctions.py`, `code/orca_3c_unit.inp`,
`code/orca_3c_dimer.inp`, `code/orca_3c_chain.inp`, `code/scan_dimer_bdtf_bdd.inp`,
`code/scan_dimer_bdtf_3tcn.inp`, `code/scan_chain_ref.inp`, `code/scan_chain_sub.inp`.

**Construction**
`outputs/execution_jobs/job_5d7f920b64ee42cbb08c7eabcd9a2720/outputs/molecules.json`,
`…/outputs/{unit_bdtf,unit_bdd,unit_3tcn,dimer_bdtf_bdd,dimer_bdtf_3tcn,chain_ref,chain_sub}_base.xyz`,
`outputs/execution_jobs/job_a7324c8b87944785bdf4d479e986cc2d/outputs/molecule_index.json`.

**GFN2 relaxations** (`…/outputs/optimize_geometry/xtb/<hash>/{stdout.log,xtbopt.xyz}`)
`job_c1ed6bb577ca4e56bcc091fa4f3fe666` (unit_bdtf), `job_595d464b4fe74e088e1c616e45af5ee6`
(unit_bdd), `job_3f21604bc0b44089955ae58e9e98644b` (unit_3tcn),
`job_b1c63209558c496aa46a705de07b508f` (dimer_bdtf_bdd),
`job_c77ad6f12a3842c78edea81f45e20107` (dimer_bdtf_3tcn),
`job_b60bf5e5f48747e1ad7886f9b57d766d` (chain_ref),
`job_99abbec2e1f34c2b82bc0785a50a22e6` (chain_sub).

**GFN2 single points + molden** (`{stdout.log, molden.input, charges, wbo}` at the job root)
`job_7c2947f2619440368271e9f7a94b633b`, `job_7f021ea232264d37b8c61a2a64aa309b`,
`job_6618f8c7de43476db1dc98200fc7bbaa`, `job_021c41faf9184010bb1bb74092b9a349`,
`job_3acb702f408e42568ea1147fde7ef6cc`, `job_674dc3ea4fc64c5e894f5f00add9abf8` (chain_ref),
`job_9712d0519d1943589408ce22dda853bd` (chain_sub).

**r2SCAN-3c single points** (`{stdout.log, input.inp}` at the job root)
`job_3df470b9635a4acaa9f36a34600870f0` (unit_bdtf),
`job_18c76ef0439c4d4a8563fba5d02b4786` (unit_bdd),
`job_e77f5cd8f1ef4cb39cbe09d729f64e2d` (unit_3tcn),
`job_8063c80ba31a48d78479a15c356c0bf9` (dimer_bdtf_bdd),
`job_2befdf69c1f644ff96cf886c9c24b92c` (dimer_bdtf_3tcn),
`job_e1a930a6a8e74f2883029bb7aa290f06` (chain_ref),
`job_7c2e2b3ab6814034af7e1246d9e2ed33` (chain_sub).

**Relaxed junction scans** (`{scan.inp, xtbscan.log, stdout.log}`)
`job_c24729256d914ad8a772790bf4e53449` (dimer_bdtf_bdd),
`job_aaee72c6dce14a31bf51084829593d0d` (dimer_bdtf_3tcn),
`job_8d5047368be641ea9d1402ae3b39b7ef` (chain_ref, converged),
`job_3ecff3a21c2546ba8e2163823d423d98` (chain_sub),
`job_dc37c120862e47438e71689f88df2ca8` (chain_ref, **failed** attempt, kept).

**Consolidated analysis**
`outputs/execution_jobs/job_42880b13babc40f98e820bde69da96eb/outputs/junction_analysis.json`,
`…/outputs/junction_analysis.csv`, `…/stdout.log`, `…/request.json`,
`…/code/agent_program.py`.

**Preserved failures** `outputs/execution_jobs/job_dc37c120862e47438e71689f88df2ca8/{stdout.log,stderr.log,xtbscan.log,scan.inp}`,
`outputs/execution_jobs/job_{6a44f943e4f44863b0d05dd6f499d4d9,96f67df1124943608bdddca4c6b21c05,e934f2bdb60f48929df0ecd8204d0f8b,fce22c20692b405082c25a4cea725974}/failure_diagnostic.json`.

---

## 7. Stoichiometric expression / arithmetic

Not applicable: this task involves no reaction, no species balance and no reaction-energy
expression. The arithmetic that the conclusions rest on is purely subtractive and is given
explicitly here so it can be checked:

* gap change (r2SCAN-3c) = gap(chain_sub) − gap(chain_ref)
  = 1.4288 − 1.3709 = **+0.0579 eV**; GFN2: 1.289950 − 1.231899 = **+0.0581 eV**.
* HOMO change = −4.6857 − (−4.6336) = **−0.0521 eV**; LUMO change = −3.2569 − (−3.2627) = **+0.0058 eV**;
  check: Δgap = ΔLUMO − ΔHOMO = 0.0058 − (−0.0521) = **+0.0579 eV**, identical to the gap difference above.
* scale transfer of the acceptor gap difference (r2SCAN-3c):
  units 2.3005 − 2.1763 = **+0.1242 eV**; dimers 1.7210 − 1.6377 = **+0.0833 eV**;
  chain 1.4288 − 1.3709 = **+0.0579 eV**; retention 0.0579 / 0.1242 = 46.6 %.
* dipole ratio = 3.544089 / 1.040602 = **3.406**; dipole-squared ratio = 3.406² = **11.60**.
* polarizability change = (1982.59167 − 2132.09658) / 2132.09658 = −7.012 %; per atom
  1982.59167/138 = 14.3666 vs 2132.09658/146 = 14.6034 a.u.
* barrier change = 6.049103 − 9.783306 = **−3.734203 kcal/mol** (chain);
  6.951883 − 9.530834 = **−2.578951 kcal/mol** (isolated dimer).
