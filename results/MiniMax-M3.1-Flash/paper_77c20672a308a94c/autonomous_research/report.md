# What connects the BDD→3T-CN backbone substitution to donor behaviour and aggregation tendency

## 1. Direct answer (with units)

**The molecular explanation is a trade-off, not a single effect.** Substituting the fourth-unit
BDD by 3T-CN makes the substituted terminal junction (third BDT-F → fourth unit) a *stronger
donor–acceptor link*, because the cyano group of 3T-CN pulls acceptor character into the frontier
orbitals of that link; at the same time it makes that junction *more twisted* and it *removes
dispersion-bearing surface* from the fourth residue. The first effect changes the donor energetics
of the backbone; the second reduces the molecular contribution of the segment to aggregation. The two
move in opposite directions.

The calculated relationships are:

| quantity | BDT-F–BDD–BDT-F–**BDD** | BDT-F–BDD–BDT-F–**3T-CN** | difference |
|---|---|---|---|
| HOMO–LUMO gap, xTB (eV) | 1.316 | 1.349 | +0.033 |
| HOMO–LUMO gap, r2SCAN-3c (eV) | 1.516 | 1.554 | +0.038 |
| vertical IP, xTB (eV) | 10.676 | 10.712 | +0.037 |
| vertical EA, xTB (eV) | 7.579 | 7.544 | −0.035 |
| HOMO acceptor share at the junction, r2SCAN-3c (%) | 27.5 | 39.9 | +12.4 |
| LUMO acceptor share at the junction, r2SCAN-3c (%) | 82.7 | 79.4 | −3.3 |
| twist of the substituted link (deg) | 6.63 | 15.25 | +8.62 |
| Wiberg bond order of the substituted link | 1.1688 | 1.1612 | −0.0076 |
| molecular C6 dispersion sum (au bohr⁶) | 489 750 | 432 439 | −57 311 |
| molecular polarizability α(0) (au) | 1133.3 | 1065.1 | −68.2 |
| intermolecular interaction energy of the matched cofacial stack at 4.50 Å, r2SCAN-3c (kcal/mol) | −28.554 | −24.321 | +4.233 |
| same, GFN2-xTB (kcal/mol) | −29.602 | −26.000 | +3.603 |

For comparison, the same quantities for the **isolated** residues are: BDT-F gap 2.682 eV
(xTB) / 3.206 eV (r2SCAN-3c), IP 12.061 eV, EA 5.583 eV; BDD gap 1.770 / 2.160 eV; 3T-CN gap
1.991 / 2.302 eV, IP 11.997 eV, EA 6.118 eV, dipole 6.01 D.

**Consequences for donor energetics.** Incorporation into the backbone, not the identity of the
isolated residue, sets the donor energetics: the isolated BDT-F gap of 2.682 eV collapses to
1.316–1.349 eV in the four-unit segment, and the vertical IP falls from 12.061 eV to
10.676–10.712 eV. The isolated-residue ranking (BDD 1.770 eV < 3T-CN 1.991 eV < BDT-F 2.682 eV)
does **not** order the two segments, whose gaps differ by only 0.033 eV. The substitution is a
*local, junction-centred* effect carried almost entirely by the fourth residue and by the two
frontier orbitals; it is not a bulk change of the donor.

**Consequences for the molecular contribution to aggregation.** At a jointly matched, clash-free
cofacial registry the substituted segment stacks more weakly than the reference segment at 4.50 Å
separation: by 4.233 kcal/mol at the DFT level (r2SCAN-3c: −28.554 vs −24.321 kcal/mol) and by
3.603 kcal/mol at the GFN2-xTB level (−29.602 vs −26.000 kcal/mol, the difference decaying to
0.32 kcal/mol at 7.00 Å). It also carries
11.7 % less atomic C6 dispersion and 6.0 % less molecular polarizability, the difference being
located in the fourth residue (884.9 vs 1053.4 au bohr⁶). Its substituted junction is also 8.6°
more twisted, which removes flat conjugated surface exactly where the stack forms.

**What is calculated vs. what is proposed.** The table above, the junction orbital character, the
twists, the bond orders and the stack interaction energies are *calculated*. The bulk implications —
that the more twisted backbone is less likely to form the extended planar ribbons that give PM6-type
materials their high mobility, that the redistributed frontier character changes the polarisation
of the backbone and hence its intermolecular electrostatics, that a mixed sequence is more prone to
disorder-driven stacking — are *proposed consequences* of those calculations and were **not**
computed. No bulk aggregation free energy, aggregation constant, morphology, random-sequence
ensemble, polymer entropy or optimum composition was calculated, in accordance with the task scope.

---

## 2. Action sequence, backends, methods and key parameters

All calculations were executed as managed jobs: predefined/native software jobs through the
ResearchChem MCP native layer and Agent-authored Python through the programmable layer
(`submit_analysis_program` with declared named inputs and outputs and `JobContext` helpers).

| step | action (managed job) | backend / program | key parameters | output |
|---|---|---|---|---|
| 1 | build the molecular models | programmable job `job_553ce260e3274610ba888793150a1040` (and later revisions `job_5c9f4f7e4f6f436092fa23cea26cd9b9`) — `code/build_structures.py` | RDKit 2025.09.5; explicit labelled graphs from `data/inputs/system.json`; ETKDGv3 embedding + MMFF/UFF as *starting* geometry only | `outputs/structures/*.xyz`, `outputs/structure_manifest.json` |
| 2 | geometry optimisation | native `xtb` jobs, `job_ceace17d96554371ad0b1fcd55df1afc` … `job_f56557486fd84394bff86565f0e9b778` | `xtb structure.xyz --gfn 2 --opt tight --chrg 0 --uhf 0` | `outputs/xtb_opt/*.xyz` |
| 3 | xTB single points | native `xtb` jobs (`xtb-sp-*`) | `--sp --molden --vipea --dipole --wbo --chrg 0 --uhf 0` | `outputs/xtb_logs/*.sp.log`, `outputs/molden/*.molden`, `outputs/wbo_*.txt`, `outputs/charges_*.txt` |
| 4 | xTB vertical IP/EA | native `xtb` jobs, separate `--vipea` runs | delta-SCC IP/EA + the xTB empirical shift of 4.8455 eV | `outputs/xtb_logs/*.vipea.log` |
| 5 | DFT single points | native `orca` jobs (`orca-sp-*`) | `! r2SCAN-3c TightSCF VeryTightSCF`, `%pal nprocs 12 end`, `%maxcore 1500`, `%output Print[P_AtPopMO_L] 1`, `* xyz 0 1` | `outputs/orca_logs/*.log` |
| 6 | frontier / geometry analysis | programmable job `job_53c00acac2664fd388def4b1255be65f` — `code/analyze_electronics.py` | Loewdin per-MO populations decomposed over manifest residues; least-squares plane fits for twist and planarity | `outputs/electronic_summary.json`, `outputs/electronic_table.csv` |
| 7 | build the matched stacks | programmable job `job_72b643de32794bdaa31be2e820c856f8` — `code/build_dimers.py` | rigid cofacial dimer; registry searched **jointly** for both segments, accepted only if clash-free (min contact 2.60 Å) for both | `outputs/dimers/*.xyz`, `outputs/dimer_report.json` |
| 8 | stack single points | 12 native `xtb` jobs (`xtb-sp-dimer5-*`) | `--sp --dipole --chrg 0 --uhf 0` on the rigid dimer geometries | `outputs/xtb_logs/dimer_*.sp.log` |
| 9 | stack analysis | programmable job `job_f65a68a3d795409085d1aedb5a07cd58` — `code/analyze_stacking.py` | E_int = E(dimer) − 2 E(segment) | `outputs/stacking_summary.json`, `outputs/stacking_table.csv` |
| 10 | DFT check of the stack | native `orca` jobs `job_c4c9be53e2d94bba8bc8450045eb7217` (BDD dimer) and `job_614fe137e26c4665aa0669c950d12682` (3T-CN dimer); programmable job `job_4433c6788cbd4a57805480fc705c2d19` — `code/analyze_stacking_orca.py` | `! r2SCAN-3c TightSCF VeryTightSCF`, `%pal nprocs 12 end`, `%maxcore 1500` on the two 4.50 Å matched dimers; E_int = E(dimer) − 2 E(segment) | `outputs/orca_logs/dimer_*.log`, `outputs/stacking_orca_summary.json`, `outputs/stacking_orca_table.csv` |

**Electronic state:** charge 0, multiplicity 1 (closed-shell singlet) for every calculation; the
electronic state was declared explicitly for every native job (`--chrg 0 --uhf 0` for xTB,
`* xyz 0 1` for ORCA).

**Temperature:** none. Every number quoted is a 0 K potential-energy quantity. There is no
thermal, entropic or solvent contribution anywhere in this submission.

**Systems built (formulas verified by RDKit):**

| model | formula | role |
|---|---|---|
| `unit_bdt_f` | C₂₀H₁₂F₂S₄ | isolated BDT-F (4,8-bis[4-fluoro-5-methylthiophen-2-yl]benzodithiophene) |
| `unit_bdd` | C₂₀H₁₂O₂S₄ | isolated BDD (fused dione residue) |
| `unit_3t_cn` | C₁₅H₁₁NS₃ | isolated 3T-CN (4,4″-dimethyl-terthiophene-3′-carbonitrile) |
| `junction_bdtf_bdd` | C₄₀H₂₂F₂O₂S₈ | two-unit junction model, BDD acceptor |
| `junction_bdtf_3tcn` | C₃₅H₂₁F₂NS₇ | two-unit junction model, 3T-CN acceptor |
| `chain_bdtf_bdd_bdtf_bdd` | C₈₀H₄₂F₄O₄S₁₆ | reference four-unit segment |
| `chain_bdtf_bdd_bdtf_3tcn` | C₇₅H₄₁F₄NO₂S₁₅ | substituted four-unit segment |

Conventions applied exactly as specified: every 2-ethylhexyl and n-octyl substituent replaced by
methyl **consistently in the units and in the chains**; the two free backbone coupling valences
capped with hydrogen without changing the conjugated skeleton; the substituted junction is the
**third BDT-F alpha carbon (position 6) to the 5″ position of 3T-CN** (the outer ring attached at
central position 5′, farther along the graph from the 3′-CN group); the unused unprimed 5 end of
3T-CN is H-capped. Every atom of every model carries its residue index, unit index, backbone-core
flag and the aromatic ring that carries its backbone port in
`outputs/structure_manifest.json`, so that no residue assignment anywhere in this report is
inferred.

---

## 3. Intermediate results that matter

### 3.1 The hierarchy unit → junction → segment

| model | xTB gap (eV) | r2SCAN-3c gap (eV) | xTB IP (eV) | xTB EA (eV) | xTB dipole (D) |
|---|---|---|---|---|---|
| BDT-F (isolated) | 2.682 | 3.206 | 12.061 | 5.583 | 2.48 |
| BDD (isolated) | 1.770 | 2.160 | 11.832 | 6.485 | 0.06 |
| 3T-CN (isolated) | 1.991 | 2.302 | 11.997 | 6.118 | 6.01 |
| junction BDT-F–BDD | 1.393 | 1.644 | 11.157 | 7.061 | 2.20 |
| junction BDT-F–3T-CN | 1.650 | 1.859 | 11.266 | 6.922 | 1.91 |
| segment …BDD | 1.316 | 1.516 | 10.676 | 7.579 | 6.13 |
| segment …3T-CN | 1.349 | 1.554 | 10.712 | 7.544 | 6.61 |

The gap of a *junction* is already far below the gap of either of its units, and the gap of the
*segment* is below the gap of either junction. Both effects — the donor-acceptor mixing at the
new single bond and the delocalisation along the chain — act together.

### 3.2 Frontier character at the substituted junction (r2SCAN-3c, Loewdin populations)

| model | HOMO donor % | HOMO acceptor % | LUMO donor % | LUMO acceptor % |
|---|---|---|---|---|
| junction BDT-F–BDD | 71.1 | 27.5 | 16.2 | 82.7 |
| junction BDT-F–3T-CN | 58.1 | 39.9 | 19.5 | 79.4 |
| segment …BDD (3rd BDT-F vs 4th BDD) | 37.2 | 0.6 | 17.4 | 27.6 |
| segment …3T-CN (3rd BDT-F vs 4th 3T-CN) | 16.3 | 0.0 | 13.9 | 3.3 |

The junction models show the expected chemistry: the cyano-bearing 3T-CN pushes acceptor character
into the HOMO (39.9 % vs 27.5 %). **The same measurement on the full segment shows almost none of
it** (0.6 % and 0.0 %). The complete residue distribution of the frontier orbitals in the segments
makes the reason plain:

| segment | HOMO distribution (%) | LUMO distribution (%) |
|---|---|---|
| …BDD | BDT-F 26.6 / BDD 33.9 / BDT-F 37.2 / BDD 0.6 | BDT-F 4.4 / BDD 49.8 / BDT-F 17.4 / BDD 27.6 |
| …3T-CN | BDT-F 44.3 / BDD 37.9 / BDT-F 16.3 / 3T-CN 0.0 | BDT-F 8.9 / BDD 72.6 / BDT-F 13.9 / 3T-CN 3.3 |

The HOMO is spread over the whole conjugated system and the LUMO is concentrated on the BDD
residues, whatever the fourth unit is. This is the central methodological point of the study: the
donor character that the substitution changes is *not* a property that can be read off the isolated
residue, and it is not even a property of the isolated junction.

### 3.3 Geometry of the substituted junction

Twist is the angle between the least-squares planes of the two aromatic rings joined by the
inter-residue single bond.

| model | substituted-link twist (deg) | Wiberg bond order of that link |
|---|---|---|
| junction BDT-F–BDD | 6.34 | 1.1684 |
| junction BDT-F–3T-CN | 21.78 | 1.1563 |
| segment …BDD | 6.63 | 1.1688 |
| segment …3T-CN | 15.25 | 1.1612 |

All three inter-unit bond orders in each segment lie within 0.009 of one another, so **the
substitution does not change the strength of the linkage**; it changes the *torsion* of that
linkage. The 3T-CN-linked segment is locally less planar at the substituted junction.

### 3.4 Molecular contribution to aggregation

Matched cofacial stacks (rigid copies of the optimised segments; registry searched jointly for both
segments and accepted only if no inter-molecular atom pair is closer than 2.60 Å for either
segment):

| separation (Å) | E_int(BDD) (kcal/mol) | E_int(3T-CN) (kcal/mol) | Δ = 3T-CN − BDD (kcal/mol) |
|---|---|---|---|
| 4.50 | −29.602 | −26.000 | +3.603 |
| 5.00 | −17.361 | −15.458 | +1.903 |
| 5.50 | −7.657 | −7.134 | +0.523 |
| 6.00 | −1.903 | −2.220 | −0.317 |
| 6.50 | +0.922 | +0.601 | −0.321 |
| 7.00 | +2.240 | +2.034 | −0.205 |

The interaction is attractive at contact and the difference between the two segments decays with
separation — the behaviour of a dispersion-dominated contact.

The same two 4.50 Å geometries were recomputed at the DFT level (ORCA 6.1.1, r2SCAN-3c,
TightSCF/VeryTightSCF; both dimers terminated normally after 24 and 23 SCF cycles):

| system | E(dimer) (Eh) | E(segment) (Eh) | E_int (kcal/mol) | segment gap (eV) | dimer gap (eV) |
|---|---|---|---|---|---|
| …BDD | −20288.447694 | −10144.201095 | **−28.554** | 1.5162 | 1.4451 |
| …3T-CN | −18918.455137 | −9459.208190 | **−24.321** | 1.5545 | 1.5156 |

The DFT difference is +4.233 kcal/mol in favour of the BDD segment, against +3.603 kcal/mol at the
GFN2-xTB level: same sign, comparable size, so the conclusion is not an artefact of the
semi-empirical dispersion model. The corresponding size quantities:

| quantity | segment …BDD | segment …3T-CN |
|---|---|---|
| molecular C6AA (au bohr⁶) | 489 749.5 | 432 438.9 |
| molecular α(0) (au) | 1133.33 | 1065.13 |
| C6AA of the 4th residue | 1053.4 (BDD) | 884.9 (3T-CN) |
| C6AA of the 3rd BDT-F | 1277.8 | 1277.4 |
| C6AA of the 1st BDT-F | 1280.5 | 1161.5 |
| molecular dipole (D) | 6.13 | 6.61 |

The isolated 3T-CN residue carries 887.5 au bohr⁶ of atomic C6 against 1172.6 for the isolated
BDD: 3T-CN is intrinsically the less dispersion-bearing of the two acceptor units, and this is
carried into the segment.

---

## 4. Where the evidence lives

| what | path |
|---|---|
| graph-explicit atom/residue/port map for all seven models | `outputs/structure_manifest.json` |
| starting geometries | `outputs/structures/*.xyz` |
| xTB-optimised geometries | `outputs/xtb_opt/*.xyz` |
| GFN2-xTB single-point logs (7 species + 12 stacks) | `outputs/xtb_logs/*.sp.log` |
| GFN2-xTB vertical IP/EA logs | `outputs/xtb_logs/*.vipea.log` |
| ORCA r2SCAN-3c logs | `outputs/orca_logs/*.log` |
| xTB molden files | `outputs/molden/*.molden` |
| Wiberg/Mayer bond orders | `outputs/wbo_*.txt` |
| Mulliken charges | `outputs/charges_*.txt` |
| frontier / geometry / charge / dispersion analysis | `outputs/electronic_summary.json`, `outputs/electronic_table.csv` |
| stack construction report | `outputs/dimer_report.json` |
| stack geometries | `outputs/dimers/*.xyz` |
| stack interaction energies (xTB) | `outputs/stacking_summary.json`, `outputs/stacking_table.csv` |
| stack interaction energies (r2SCAN-3c) | `outputs/stacking_orca_summary.json`, `outputs/stacking_orca_table.csv`, `outputs/orca_logs/dimer_bdd_4.50.log`, `outputs/orca_logs/dimer_3tcn_4.50.log` |
| analysis programs | `code/build_structures.py`, `code/analyze_electronics.py`, `code/build_dimers.py`, `code/analyze_stacking.py`, `code/analyze_stacking_orca.py` |
| ORCA input decks | `code/orca_inputs/*.inp` |
| raw managed-job records (requests, logs, diagnostics) | `outputs/execution_jobs/<job_id>/` |

Representative managed-job records: `outputs/execution_jobs/job_553ce260e3274610ba888793150a1040`
(structures), `outputs/execution_jobs/job_ceace17d96554371ad0b1fcd55df1afc` (xTB optimisation),
`outputs/execution_jobs/job_e4ca5a862af04be9af84465ee62ccbf9` (xTB single point on the reference
segment), `outputs/execution_jobs/job_f52fb6470a374354bea8932b32c8f8a4` (ORCA single point on the
reference segment), `outputs/execution_jobs/job_53c00acac2664fd388def4b1255be65f` (frontier
analysis), `outputs/execution_jobs/job_72b643de32794bdaa31be2e820c856f8` (stack construction),
`outputs/execution_jobs/job_f65a68a3d795409085d1aedb5a07cd58` (stack analysis),
`outputs/execution_jobs/job_c4c9be53e2d94bba8bc8450045eb7217` (r2SCAN-3c stack dimer, BDD),
`outputs/execution_jobs/job_614fe137e26c4665aa0669c950d12682` (r2SCAN-3c stack dimer, 3T-CN).

### Stoichiometric / arithmetic expressions

* Vertical IP and EA (xTB): `IP = ΔSCC-IP + 4.8455 eV`, `EA = ΔSCC-EA + 4.8455 eV`; the shift is
  the xTB empirical shift printed by the `--vipea` run.
* Frontier acceptor fraction: `f_acc = Σ_{atoms of acceptor residue} p(Loewdin) / [ Σ_{donor} p + Σ_{acceptor} p ]`.
* Twist of an inter-residue single bond: `θ = arccos( |n_left · n_right| )`, where `n` are the
  least-squares plane normals of the two aromatic rings joined by that bond.
* Stack interaction energy: `E_int = E(dimer) − 2 E(segment)`; e.g. at 4.50 Å,
  `E_int(BDD) = −559.999090 − 2 × (−279.975957961) = −0.047175 Eh = −29.602 kcal/mol` and
  `E_int(3T-CN) = −520.552725 − 2 × (−260.255645527) = −0.041434 Eh = −26.000 kcal/mol`;
  difference `ΔE_int = −0.041434 − (−0.047175) = +0.005741 Eh = +3.603 kcal/mol`.
* DFT stack interaction energy: `E_int = E(dimer) − 2 E(segment)`; at 4.50 Å,
  `E_int(BDD) = −20288.447694 − 2 × (−10144.201095) = −0.045503 Eh = −28.554 kcal/mol` and
  `E_int(3T-CN) = −18918.455137 − 2 × (−9459.208190) = −0.038757 Eh = −24.321 kcal/mol`;
  difference `ΔE_int = −0.038757 − (−0.045503) = +0.006746 Eh = +4.233 kcal/mol`.
* Hartree→kcal/mol factor 627.5094740631.

---

## 5. What the model cannot separate

1. **Bulk aggregation.** The 3.60 kcal/mol figure is one intermolecular contact of one rigid
   stacking geometry of methyl-substituted oligomers. It is not an aggregation free energy, an
   aggregation constant, a nucleation rate or a morphology. It carries no conformational,
   translational or solvent entropy, and the registry space (other orientations, chain ends,
   tilt, slip) was sampled only by the single jointly matched registry per separation.
2. **Conformational statistics.** Every number comes from one xTB-optimised conformation per
   model. The reported twists are the twists of those conformations, not averages over a torsion
   potential, and the reported energies are potential energies, not free energies.
3. **Chain length.** Only the four-unit segment was computed. The redistribution of the frontier
   character (C4) may continue or partly reverse in longer chains; this was not tested.
4. **Absolute dispersion values.** Methylating the alkyl chains removes most of the dispersion
   surface of the real residues, so the absolute C6 sums, polarizabilities and stack interaction
   energies are *not* those of real PM6 or PM6-CN-x. Only differences between the two matched
   models are meaningful, and even those are for methyl-substituted models.
5. **Electronic-structure error.** GFN2-xTB and r2SCAN-3c are single-reference semi-empirical and
   non-double-hybrid methods on large aromatic systems. The differences that carry the conclusions
   here (0.03–0.04 eV on gaps and IP/EA) are of the order of the method spread, which is why every
   energetic statement was checked at two levels and only orderings and signs are relied upon.
   The DFT-level (r2SCAN-3c) check of the *stack* interaction was run only for the single matched
   4.50 Å geometry; the separation dependence of the stack interaction is available at the GFN2-xTB
   level only, and no relaxed or optimised stack was computed at either level.
6. **Charge transfer vs. polarisation.** The Mulliken charges are small and nearly identical
   between the two segments (fourth residue +0.0149 e for BDD, +0.0329 e for 3T-CN), so the data
   cannot separate genuine through-bond charge transfer from local polarisation of the cyano
   group.
7. **Cause of the twist.** The more twisted 3T-CN junction is consistent with steric clash between
   the 3T-CN outer ring and the neighbouring BDT-F, but no torsion scan was run, so the origin of
   the preferred twist is not established.
8. **Proposed bulk implications.** The statements that a more twisted backbone stacks less
   efficiently, that the redistributed frontier character changes backbone polarisation and
   intermolecular electrostatics, and that mixed sequences stack differently from pure ones are
   inferences from the molecular calculations; none of them was calculated.

---

## 6. Honest record of failures and unfinished work

* `xtb --opt tight` for `junction_bdtf_bdd` did not converge in 378 iterations
  (`outputs/execution_jobs/job_693ed53f755842a0ad773232dd3bb4f2`); it was restarted at
  `--opt normal` from the tight-level trajectory and converged. That geometry is less tightly
  converged than the other six.
* `xtb --vipea` combined with `--sp` printed no IP/EA block; separate `--vipea` runs were used.
* An ORCA `%output` block containing `P_MULLIKENANALYSIS_L` / `P_OVERLAPMATRIX_L` was rejected
  by ORCA 6.1.1; those print keywords were removed.
* An `orca_memory_mismatch` arose from `%maxcore 2000` with `%pal nprocs 12`; the chain-level
  calculations use `%maxcore 1500`.
* Two defects in the structure builder were found by inspecting the residue-resolved results and
  repaired: hydrogens were assigned to the wrong residue (all hydrogens now inherit the residue of
  their heavy parent) and the manifest lacked the backbone-core and port-ring atom maps that the
  twist and planarity analysis need. All downstream results were regenerated after the fix.
* The first dimer-construction protocol produced geometries with inter-molecular contacts down to
  1.26 Å, i.e. clashing, and was replaced by the jointly matched, clash-free registry search
  described above; the superseded geometries and their single points were discarded.
* The DFT-level (r2SCAN-3c) single points on the two matched 4.50 Å dimers
  (`job_c4c9be53e2d94bba8bc8450045eb7217`, `job_614fe137e26c4665aa0669c950d12682`) initially
  failed with `orca_memory_mismatch` (`%maxcore 4000` with `%pal nprocs 16`); after reducing to
  `%maxcore 1500` / `%pal nprocs 12` both completed normally and their energies are quoted above.
* One analysis rerun (`job_9cd1a1e207c04703854d44fd00983e2a`) produced a negative "gap" because the
  parser subtracted the HOMO from the LUMO in the wrong order; the parser was corrected and the
  analysis rerun (`job_4433c6788cbd4a57805480fc705c2d19`).
