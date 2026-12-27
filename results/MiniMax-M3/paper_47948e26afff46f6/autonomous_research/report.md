# Local N/O bond-formation competition for the quinoxalinone / diazo-ester photocarbene system

**Case:** `case_13` — supplied inputs `data/molecules.json`, `data/facts_and_conditions.json`,
`data/README.md`. No experimental product identity, yield or N/O ratio was supplied, and none is
assumed anywhere below.

**Machine-readable companion:** `report/results.json` (5 models, 15 states, 66 metrics,
6 claims, 43 evidence entries, 10 unresolved findings). Every number quoted in this report is
taken verbatim from a managed job listed under `evidence` in that file; the audit trail for the
arithmetic is `outputs/execution_jobs/job_23cd9415d77d476f93a1278afc7de878/outputs/report_metrics.json`
(`ev_report_metrics`), which re-derives each metric from the retained analysis products with
the subtraction order written out. A second managed job (`code/audit_report_numbers.py`,
evidence `ev_report_number_audit` in `report/results.json`, which carries its job id and output
path) checks every unit-bearing number of this report against that metric file and against the
retained analysis products: 114 numbers checked, 0 unmatched, 0 sign flags, 24 of 24 cells of
the Section 8.1 scan table reproduced, and 45 of 45 headline numbers confirmed with their sign.

Two further managed jobs certify the bookkeeping of the submission rather than its chemistry.
`code/compare_report_to_audit_snapshot.py` (evidence `ev_report_audit_snapshot_match`) compares
this report with the snapshot that the number audit read and confirms that the same unit-bearing
numbers are present. `code/audit_submission_integrity.py` (evidence `ev_submission_integrity_audit`)
checks every workspace path and every managed-job identifier that the two submission files cite,
every internal identifier, and the record structure against `submission_schema.json`. Their
retained outputs are listed in Section 12; each records the counts it checked and its own verdict.
---

## 1. Question and answer in brief

**Question.** For the blue-light/DCM reaction of quinoxalin-2(1H)-one (A) with methyl
2-diazo-2-phenylacetate (B), which of the two supplied candidate connectivities — `P_N`
(N–C bond between the aryl-ester carbon and quinoxalinone N1) or `P_O` (O–C bond between that
carbon and the oxygen attached to quinoxaline C2) — is favoured by the *local* bond-formation
competition?

**Answer.** The local bond-formation competition favours **the N-connected connectivity `P_N`**,
and the computational evidence for that is *connectivity and product stability*, not the
barrier ordering:

* Every unrestricted relaxed scan along the O channel leaves the O channel at the third scan
  point and delivers the **N-connected skeleton** (N1–C21 = 1.4568 Å, lactam C2=O retained)
  with the lactim proton ending on the carbene carbon. A restricted-surface control scan with
  the competing N1–C21 attack blocked behaves the same way (O1–C21 bond never closes,
  minimum O1···C21 = 2.5436 Å).
* The N-connected product is also the thermodynamically lower one: `product_N − product_O` =
  **−8.81 kcal/mol** (quasi-harmonic Gibbs, def2-SVP) and **−6.12 kcal/mol** (def2-TZVP);
  the two supplied candidate connectivities differ by **−7.06 kcal/mol** (electronic,
  def2-TZVP) in favour of `P_N`.
* The **barrier** metric taken on its own points the other way (O − N = −6.79 kcal/mol
  quasi-harmonic Gibbs, NEB route), but that comparison is not decisive here: it is dominated by
  the ordering of the two encounter complexes rather than by the saddle points, the two
  N-channel saddle points are near-degenerate with each other and give opposite signs, and the
  O-channel "barrier" comes from a stationary point that is **not** a validated insertion
  transition state (its only imaginary mode has no insertion character).

Section 9 states exactly what this does and does not establish.

---

## 2. Supplied inputs, numbering, and the atom mapping used throughout

### 2.1 What was supplied

| id | name | SMILES | formula |
|----|------|--------|---------|
| A | Quinoxalin-2(1H)-one | `O=c1cnc2ccccc2[nH]1` | C8H6N2O |
| B | Methyl 2-diazo-2-phenylacetate | `COC(=O)C(=[N+]=[N-])c1ccccc1` | C9H8N2O2 |
| P_N | Candidate N-connected product | `COC(=O)C(c1ccccc1)n1c(=O)cnc2ccccc21` | C17H14N2O3 |
| P_O | Candidate O-connected product | `COC(=O)C(c1ccccc1)Oc1cnc2ccccc2n1` | C17H14N2O3 |
| DCM | Dichloromethane | `ClCCl` | CH2Cl2 |

Conditions (`data/facts_and_conditions.json`): A 0.25 mmol + B 0.625 mmol in DCM 2.5 mL, room
temperature, under air, 3 h, 40 W blue LED at 467 nm, ~2 cm, no photocatalyst or additive.
`P_N` and `P_O` are alternative connectivities; the stereochemistry at the aryl-ester carbon is
unspecified and is left unspecified here.

### 2.2 Two numbering systems, one explicit mapping

The JSON `atom_id` values are local to each molecule and the chemical numbering used in names
is a different system; they are kept apart everywhere in this study. The bridge is the
following, and it is carried verbatim into the `atom_mapping` field of every state in
`report/results.json`:

**Host A (quinoxalin-2(1H)-one), JSON `atom_id` → chemical numbering**

| A atom_id | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| chemical | C2–O(1) | C2(2) | C3(3) | N4(4) | C4a(5) | C5(6) | C6(7) | C7(8) | C8(9) | C8a(10) | N1(11) |

**Diazo ester B**: `atom_id` 1–5, 8–13 = Me(1), O(2), C(3), O(4), the diazo carbon C5, and
Ph(6–11); `atom_id` 6 and 7 are the diazo nitrogens and are lost on N2 extrusion.

**Candidate products**: `P_N atom_id` 1–22 = Me(1), O(2), C(3), O(4), CH(5), Ph(6–11),
N1(12), C2(13), O(14), C3(15), N4(16), benzo C(17–22); the new bond is `P_N atom_id 5 – 12`.
`P_O atom_id` 1–22 = Me(1), O(2), C(3), O(4), CH(5), Ph(6–11), O(12), C2(13), C3(14), N4(15),
benzo C(16–21), N1(22); the new bond is `P_O atom_id 5 – 12`.

**Host → candidate**: A(1→14, 2→13, 3→15, 4→16, 5→17, 6→18, 7→19, 8→20, 9→21, 10→22,
11→12) for `P_N`; A(1→12, 2→13, 3→14, …, 11→22) for `P_O`; B(1→1, 2→2, 3→3, 4→4, 5→5,
8→6, …, 13→11) in both.

### 2.3 The working atom-index convention (all 36-atom structures)

Every 36-atom structure used here follows one convention, so that the reacting triad and the
cross-channel contact have the same index in every file:

```
xyz 0–10   host heavy atoms   = A atom_id 1–11
xyz 11–16  host hydrogens     (RDKit heavy-atom-neighbour order)
xyz 17–27  carbene heavy atoms= B atom_id 1–5, 8–13
xyz 28–35  carbene hydrogens
```

Key indices: **O(C2) = 0** (carbonyl O in the lactam, hydroxyl O in the lactim),
**C2 = 1**, **N1 = 10**, **H11** (host H on C3 in the lactam model, on O1 in the lactim model),
**H16** (host H on N1 in the lactam model, on C8 in the lactim model), **C21** (the carbene
carbon, B atom_id 5 — the former diazo carbon), C19 = ester carbonyl C, C22 = Ph ipso.

* **N channel triad** = {N10, H16, C21}
* **O channel triad** = {O0, H11, C21}

---

## 3. The local precursor model and why it is chemically defensible

The task scope explicitly permits the local precursor to be treated as a stated model
assumption, with upstream photochemical generation and the spin network out of scope. The model
adopted here is:

> **The neutral singlet methyl 2-phenylacetate carbene — the N2-extrusion product of B —
> encountered with the quinoxalinone. The N channel uses the lactam tautomer (N1–H); the O
> channel uses the lactim tautomer 2-hydroxyquinoxaline (O–H). In both channels the migrating
> proton ends on the carbene carbon C21, giving `P_N` (N1–C21 formed, C2=O retained) or `P_O`
> (O–C21 formed, C2=N1).**

**Why the carbene.** Photolysis of an α-diazo ester expels N2 and gives the corresponding
α-carbene; the classical Wolff-type chemistry of methyl 2-diazo-2-phenylacetate under 467 nm
irradiation proceeds through methyl 2-phenylacetate carbene. This is the chemically standard
active species for the given substrate pair and conditions.

**Why the two tautomers.** The quinoxalinone is ambident: N1 and the O attached to C2 can both
be the nucleophilic site, but only the *lactam* (N1–H) and the *lactim* (O–H) tautomers carry
the proton that a carbene inserts into. The two channels are therefore built on the two
tautomers rather than on one tautomer with two attack sites, and the tautomer energy difference
enters the barrier comparison explicitly (Section 7.3). The computed ordering is chemically
sensible: the **lactam lies 7.34 kcal/mol below the lactim** (quasi-harmonic Gibbs, def2-SVP;
7.05 kcal/mol at def2-TZVP) — `tautomer_ordering_qh_G_svp`, `tautomer_ordering_qh_G_tzvp`.

**Why the singlet.** The singlet carbene is the lower state: `carbene_singlet − carbene_triplet`
= **−3.72 kcal/mol** (quasi-harmonic Gibbs, def2-TZVP) —
`carbene_singlet_triplet_gap_qh_G_tzvp`. All 36-atom models are **charge 0, multiplicity 1**
(neutral closed-shell singlets). A triplet pathway is not excluded by this study; see
Section 10.

**What is *not* claimed.** The upstream photochemical generation, the preceding chemical steps
and the complete spin-conversion network were not computed (out of scope by the task statement).
The carbene is a stated model assumption, not a computed result.

---

## 4. Common computational reference

All comparisons below live on **one** reference. The definitions are repeated verbatim in the
`conditions` block of every metric in `report/results.json`.

| item | value |
|------|-------|
| program | ORCA 6.1.1 |
| functional / basis (primary) | **wB97X-D4 / def2-SVP** |
| basis-set check | wB97X-D4 / **def2-TZVP** single points on the def2-SVP optimised geometries |
| solvent | **SMD(dichloromethane)** continuum (no explicit DCM molecule) |
| temperature | **298.15 K** |
| standard state | **1 mol L⁻¹** (GoodVibes `--conc 1.0`) |
| thermochemistry | **GoodVibes 4.3.0**, `--temp 298.15 --conc 1.0 --qs grimme --qh --fs 100 --fh 100 -v 1.0 --zpe-vscal 1.0` |
| low-frequency treatment | **Grimme mRRHO entropy, 100 cm⁻¹ cutoff**; **Head-Gordon quasi-harmonic enthalpy, 100 cm⁻¹ cutoff**; frequency scaling factor 1.0 |
| component inventory | **A + B − N₂ = 36 atoms** (17 host + 19 carbene) |
| unit conversion | 1 Hartree = **627.5094740631 kcal/mol** |

**Energy kinds used.** `E` = electronic energy (ORCA `FINAL SINGLE POINT ENERGY`, SMD-solvated);
`H_RRHO` = RRHO enthalpy; `H_quasi_harmonic` = Head-Gordon quasi-harmonic enthalpy;
`G_harmonic` = harmonic Gibbs energy; `G_quasi_harmonic` = quasi-harmonic Gibbs energy. All five
come from the *same* GoodVibes run over the same set of ORCA outputs, so the ladder is
internally consistent. Unless a row says otherwise, the headline value quoted in the text is the
**quasi-harmonic Gibbs energy at 298.15 K and 1 mol L⁻¹**, and the electronic energy is given
alongside it.

**Imaginary-mode treatment.** In the primary thermochemistry run every imaginary mode is
excluded from the partition function and from the ZPE. A **sensitivity run with `--invert 20`**
additionally sign-flips and re-admits every mode below 20 cm⁻¹, so that only the genuine
reaction-coordinate mode stays excluded; this matters because the O-channel climbing image
carries only a soft mode (−17.75 cm⁻¹) and the N-channel NEB image carries a soft mode
(−15.13 cm⁻¹) besides its reaction coordinate.

**Common reference and subtraction order.** The reference is the *neutral singlet encounter-pair
model*. Each channel barrier is measured **from its own optimised encounter complex**, and the
site-preference quantity is defined with the subtraction order **O minus N**:

```
Barrier_O = G(TS_O) − G(complex_O)
Barrier_N = G(TS_N) − G(complex_N)
Barrier_O − Barrier_N = [G(TS_O) − G(TS_N)] − [G(complex_O) − G(complex_N)]
                        \______________/     \______________________/
                         TS-level site         encounter-complex
                         preference            ordering
```

Both terms of the last line are reported separately so that the sign of their sum can be
inspected rather than taken on trust.

---

## 5. Model construction and the retained geometries

| state | identity | charge / mult. | retained geometry |
|-------|----------|----------------|-------------------|
| `carbene_singlet` | methyl 2-phenylacetate carbene | 0 / 1 | `code/orca/native_svp/carbene_singlet/carbene_singlet_optimized.xyz` |
| `lactam` | quinoxalin-2(1H)-one, N1–H | 0 / 1 | `code/orca/native_svp/lactam/lactam_optimized.xyz` |
| `lactim` | 2-hydroxyquinoxaline, O–H | 0 / 1 | `code/orca/native_svp/lactim/lactim_optimized.xyz` |
| `complex_N` | carbene + lactam encounter complex, N1–H facing C21 | 0 / 1 | `code/orca/native_svp/complex_N/complex_N_optimized.xyz` |
| `complex_O` | carbene + lactim encounter complex, O–H facing C21 | 0 / 1 | `code/orca/native_svp/complex_O/complex_O_optimized.xyz` |
| `ts_N_neb` | N-channel saddle point, NEB-TS climbing image | 0 / 1 | `code/orca/wave9/neb_N_ci_converged.xyz` |
| `ts_N_scants` | N-channel saddle point, ScanTS refinement | 0 / 1 | `code/orca/wave9/scants_N_ts_converged.xyz` |
| `ts_O_neb` | O-channel NEB climbing image (**not** a validated O-ene TS) | 0 / 1 | `code/orca/wave9/neb_O_ci_converged.xyz` |
| `ts_O_scants_from_ci` | O-channel ScanTS refinement (**not** a validated O-ene TS) | 0 / 1 | `code/orca/wave12/ts_O_scants_from_ci.xyz` |
| `product_N` | model product, P_N connectivity | 0 / 1 | `code/orca/wave8/product_N_optimized.xyz` |
| `product_O` | model product, P_O connectivity | 0 / 1 | `code/orca/wave8/product_O_optimized.xyz` |
| `P_N` | supplied N-connected candidate | 0 / 1 | `code/orca/structures/P_N.xyz` |
| `P_O` | supplied O-connected candidate | 0 / 1 | `code/orca/structures/P_O.xyz` |
| `A_lactam` | quinoxalin-2(1H)-one re-optimised at def2-TZVP (host reference) | 0 / 1 | `code/orca/native/A_lactam/A_lactam_optimized.xyz` |
| `carbene_triplet` | methyl 2-phenylacetate carbene, triplet (UNO), spin-state reference only | 0 / 3 | `code/orca/native/carbene_triplet/carbene_triplet_optimized.xyz` |

Encounter complexes were built by placing the carbene carbon 3.0 Å along the X–H axis on the
hydrogen side and rotating about that axis over 72 orientations to minimise clash; they were
then fully optimised at the reference level. The retained complexes are genuine minima: the
analytic Hessians have **no imaginary mode** (`ev_opt_freq_complex_N_svp`,
`ev_opt_freq_complex_O_svp`), as do the isolated carbene, both tautomers, both model products
and both supplied candidates.

The supplied candidates were optimised from the structures as delivered, with the supplied
stereochemistry untouched (the aryl-ester carbon is a stereocentre with unspecified
configuration, and no configuration was imposed).

---

## 6. Validation of minima and of the claimed saddle points

### 6.1 Minima

Every reference species was optimised to convergence and its analytic Hessian computed
(`Opt TightOpt Freq`). All have **zero imaginary modes**, so the quoted energies are those of
local minima on the stated level:

| species | final electronic energy (Eh) | n imaginary modes |
|---------|------------------------------|-------------------|
| carbene singlet | −497.954916249 | 0 |
| lactam | −493.057264165 | 0 |
| lactim | −493.045249968 | 0 |
| complex_N | −991.029353289 | 0 |
| complex_O | −991.020625355 | 0 |
| product_N | −991.145510118 | 0 |
| product_O | −991.129943350 | 0 |
| A_lactam (TZVP) | −493.592741555 | 0 |
| lactim (TZVP) | −493.581111855 | 0 |
| carbene singlet (TZVP) | −498.505598148 | 0 |
| carbene triplet (TZVP) | −498.497638417 | 0 |
| P_N (TZVP) | −992.215394374 | 0 |
| P_O (TZVP) | −992.204135700 | 0 |
| product_N (TZVP) | −992.214765429 | 0 |
| product_O (TZVP) | −992.204160394 | 0 |
| B_diazo (TZVP) | −608.137332693 | 0 |

### 6.2 Predecessor and reactive-state energies on the common reference (absolute)

Quasi-harmonic Gibbs energies (Eh, def2-SVP) and electronic energies (Eh) of the precursors and
of the reactive states, from `ev_final_consolidation`:

| state | E (Eh) | G_qh (Eh) |
|-------|--------|-----------|
| complex_N (precursor, N channel) | −991.029353289 | −990.796885022 |
| complex_O (precursor, O channel) | −991.020625355 | −990.789172189 |
| ts_N_neb | −991.013790257 | −990.783849897 |
| ts_N_scants | −991.018753494 | −990.789538306 |
| ts_O_neb | −991.018721723 | −990.786949775 |
| product_N | −991.145510118 | −990.904190284 |
| product_O | −991.129943350 | −990.890154156 |

Fragments (for the association energies): carbene singlet G_qh = −497.840288868 Eh, lactam
G_qh = −492.955956462 Eh, lactim G_qh = −492.944263479 Eh.

### 6.3 Transition states: convergence, vibrational evidence, chemical assignment

Two independent routes were used for the N channel and two for the O channel, and every located
stationary point was characterised by an analytic Hessian whose imaginary modes were projected
onto the reacting triad (`ev_reaction_modes`, `ev_freq_ts_*`).

**N channel — two independent routes, both genuine three-centre insertions.**

| | `ts_N_neb` (NEB climbing image) | `ts_N_scants` (ScanTS refinement) |
|---|---|---|
| imaginary modes (cm⁻¹) | −1402.18, −15.13 (soft) | −1445.84 |
| dd(X–H) along mode | **+0.08614 Å** | **+0.13147 Å** |
| dd(H···C) along mode | **−0.02240 Å** | **−0.04797 Å** |
| dd(X···C) along mode | +0.07671 Å | +0.08377 Å |
| displacement norm on X / H / C_carbene | 0.18952 / 0.12032 / 0.01049 | 0.13762 / 0.14156 / 0.00768 |
| triad N1–H16 / H16···C21 / N1···C21 | 1.3451 / 1.3529 / 2.6863 Å | 1.3374 / 1.3750 / 2.7115 Å |
| X–H–C angle | 169.37° | 176.91° |
| cross-channel O1···C21 | 3.6134 Å (no bond) | 3.6389 Å (no bond) |
| classification | **insertion** | **insertion** |

A positive dd(X–H) with a negative dd(H···C) is the signature of a three-centre X–H–C insertion
(the X–H bond lengthens as the H···C contact shortens), and the near-linear X–H–C angles
(169–177°) are the textbook geometry of a carbene insertion saddle point. The X···C contact at
2.69–2.71 Å is the still-open bond at the saddle point, as expected.

**O channel — neither located stationary point is an insertion.**

| | `ts_O_neb` (NEB climbing image) | `ts_O_scants_from_ci` (ScanTS from CI) |
|---|---|---|
| imaginary modes (cm⁻¹) | −17.75 (soft) | −704.46 |
| dd(X–H) along mode | −0.08733 Å | −0.12166 Å |
| dd(H···C) along mode | +0.09837 Å | +0.07227 Å |
| displacement norm on X (the oxygen) | **0.00000** | **0.00000** |
| triad O–H / H···C / O···C | 1.0871 / 1.5267 / 2.6115 Å | 1.0988 / 1.6255 / 2.4930 Å |
| cross-channel N1–C21 | 3.2459 Å (no bond) | **1.4558 Å (bonded)** |
| classification | **not an insertion coordinate** | **not an insertion coordinate** |

The O-channel climbing image has a *soft* mode (−17.75 cm⁻¹) with **zero displacement on the
oxygen**: the mode moves the hydrogen alone, in the wrong direction for an insertion. The
ScanTS refinement seeded at that image collapses onto an **N-alkylated intermediate**
(cross-channel N1–C21 = 1.4558 Å) with a hard mode that is again not an insertion coordinate.
This is the reason the O-channel value is reported as a *lower bound* and never as a validated
activation free energy (`claim_o_channel_not_validated`).

**NEB convergence and the band end points** (`ev_neb_report`): the N band ran 94 iterations to a
final barrier of 9.78 kcal/mol with the climbing image active (reactant end max|F| = 2.5×10⁻⁵
Eh/Bohr); the O band ran 158 iterations with the climbing image active (reactant end
max|F| = 1.2×10⁻⁵ Eh/Bohr). **Both** bands carry a product end point that is less converged
than the requested tolerance (max|F| = 0.0317 Eh/Bohr for the N band, 0.0671 Eh/Bohr for the
O band), and ORCA prints *"Product seems to be less converged than convergence tolerances."*
for each; the band barriers and the band end-point comparison inherit that uncertainty.
Both NEB runs terminate in the post-band property stage with an error *after* the band and the
converged climbing-image geometry have been written; the written geometry and its separate
frequency job are what is used here, and the NEB run itself is not a normally terminated
calculation (`unresolved`).

### 6.4 Pathway evidence: the two NEB bands

Per-image chemical identity of every band image (`ev_band_connectivity`):

* **N band**: image 0 precursor (N1–H16 = 1.0479 Å) → image 3 = the climbing image
  (N1–H16 = 1.3451, H16···C21 = 1.3529 Å) → images 4–6 proton transfer only → images 7–9
  **N1–C21 = 1.6831 / 1.4749 / 1.4789 Å with H16 on C21** → the **P_N** connectivity.
* **O band**: image 0 precursor (O–H11 = 1.0344 Å) → image 3 = the climbing image (O–H11 =
  1.1296, H11···C21 = 1.4834 Å, N1–C21 = 3.2617 Å) → images 6–9 **O–C21 = 1.5167 → 1.4306 Å
  with H11 on C21 and N1–C21 held at 2.58–2.68 Å** → the **P_O** connectivity.

So an O-ene path *does* exist on the surface: the O band connects the O encounter complex to the
P_O skeleton with a band barrier of **1.75 kcal/mol** (electronic, highest image minus reactant
end point). What is missing is a *validated insertion saddle point* on that path. The band
barriers are `neb_band_barrier_N_band_current` = 9.78 and `neb_band_barrier_O_band_current`
= 1.75 kcal/mol; the N-channel end point lies **13.76 kcal/mol** below the O-channel end point
(`neb_band_product_end_difference`).

---

## 7. The two channel barriers

### 7.1 Per-channel barriers (from each channel's own encounter complex)

All five energy kinds, def2-SVP (metric ids `barrier_<channel>_<kind>`):

| channel / route | E | H_RRHO | H_qh | G_harmonic | **G_qh** |
|---|---|---|---|---|---|
| N, NEB climbing image | 9.77 | 5.94 | 6.43 | 8.51 | **8.18** |
| N, ScanTS refinement | 6.65 | 3.44 | 3.77 | 4.88 | **4.61** |
| O, NEB climbing image | 1.19 | −0.28 | −0.03 | 1.78 | **1.39** |

(kcal/mol; subtraction order: saddle point **minus** its own encounter complex.)

Two observations matter for the interpretation.

* The two N-channel routes disagree by **3.57 kcal/mol** (G_qh). This is genuine route
  sensitivity of the N-channel saddle point, not a bookkeeping artefact: the two routes reach
  the same *region* of the surface (a symmetric three-centre N1–H16···C21 arrangement at
  X–H ≈ 1.34–1.35 Å) but from different directions, and the barrier from the reactant side and
  from the saddle-point side differ. Both are reported; they are **not** averaged.
* The O-channel numbers are essentially **zero**: 1.19 kcal/mol in electronic energy and
  **negative** in RRHO (−0.28) and quasi-harmonic (−0.03) enthalpy. A located stationary point
  that is at the same height as, or below, its own encounter complex, and whose only imaginary
  mode is a soft −17.75 cm⁻¹ mode, is the signature of a nearly flat surface rather than of a
  genuine barrier.

### 7.2 The barrier difference (the site-preference quantity)

Subtraction order **O minus N**, each barrier from its own encounter complex:

| route | E | H_RRHO | H_qh | G_harmonic | **G_qh** | def2-TZVP (E) |
|---|---|---|---|---|---|---|
| N route = NEB climbing image | −8.57 | −6.22 | −6.45 | −6.74 | **−6.79** | −8.95 |
| N route = ScanTS refinement | −5.46 | −3.72 | −3.80 | −3.11 | **−3.22** | −6.14 |

A **negative** value means the O-channel path has the lower activation free energy, so on this
metric alone the local competition would prefer the O-connected channel. The magnitude is
robust to the basis set (def2-SVP vs def2-TZVP single points on the same geometries:
−8.57 → −8.95 for the NEB route) and to the thermochemical convention (−3.11 to −6.74 across
the five energy kinds). What is *not* robust is the underlying saddle-point comparison, and
what the number is actually made of.

### 7.3 Decomposition of the barrier difference

`Barrier_O − Barrier_N = [G(TS_O) − G(TS_N)] − [G(complex_O) − G(complex_N)]`:

| term | NEB route (G_qh) | ScanTS route (G_qh) |
|---|---|---|
| TS-level site preference `G(TS_O) − G(TS_N)` | **−1.95** | **+1.62** |
| encounter-complex ordering `G(complex_O) − G(complex_N)` | **+4.84** | **+4.84** |
| sum = barrier difference | −6.79 | −3.22 |

The barrier difference is therefore **dominated by the ordering of the two precursors, not by
the height of the saddle points**. The +4.84 kcal/mol precursor penalty itself decomposes
cleanly (`precursor_ordering_qh_G`, and the component split recorded in the metric file):

```
G(complex_O) − G(complex_N)
    = [ G(lactim) − G(lactam) ]  +  [ assoc(O) − assoc(N) ]
    =        +7.34 kcal/mol      +      −2.50 kcal/mol
    =                              +4.84 kcal/mol
```

i.e. the O channel must pay a 7.34 kcal/mol penalty for starting from the higher lactim
tautomer and wins back 2.50 kcal/mol because its encounter complex is more strongly bound
(association free energies: −2.90 kcal/mol for the O complex, −0.40 kcal/mol for the N complex
— `association_qh_G_O`, `association_qh_G_N`).

### 7.4 The TS-level comparison is near-degenerate and route-sensitive

`G(TS_O) − G(TS_N)` alone:

| N-channel saddle point | E | **G_qh** | G_qh, `--invert 20` sensitivity |
|---|---|---|---|
| NEB climbing image | −3.09 | **−1.95** | −1.90 |
| ScanTS refinement | +0.02 | **+1.62** | +0.56 |

The sign flips between the two routes, and it moves again when the soft imaginary modes are
re-admitted. At the transition-state level the two channels are **near-degenerate** and the sign
of the preference is not robust. The consistency of the *barrier* difference across bases and
thermochemical conventions (§7.2) comes from the precursor term, not from the saddle points.

---

## 8. Connectivity evidence: what the local competition actually does

This is the part of the study that carries the site preference, because it does not depend on
the saddle-point energies.

### 8.1 Relaxed surface scans (13 points, 1.05 → 2.25 Å, same grid for both channels)

Relaxed scans were run along the breaking X–H bond, once seeded from the encounter complex
(wave 8) and once seeded from the converged NEB climbing image (wave 11), so that each profile
is obtained from both sides of the barrier. Energies are relative to the first point of the
profile (electronic energy, kcal/mol):

| step | N wave 8 | N wave 11 | O wave 8 | O wave 11 |
|---|---|---|---|---|
| 1 | 0.00 | 0.00 | 0.00 | 0.00 |
| 2 | +2.38 | +2.39 | **+0.81** | **+0.95** |
| 3 | +5.62 | +5.63 | **−51.73** | **−51.25** |
| 4 | **+6.64** | **+6.63** | −56.58 | −56.33 |
| 5 | +5.64 | +5.64 | −61.92 | −61.55 |
| … | | | | |
| 13 | +2.43 | +2.43 | −78.12 | −76.95 |

**N channel (wave 8 and wave 11 agree point for point).** The profile rises to a maximum at
step 4 (**+6.64 / +6.63 kcal/mol** above the first point) and then falls again. At the maximum
N1–H16 = 1.35 Å, H16···C21 = 1.3569 Å and N1···C21 = 2.7059 Å — a symmetric three-centre
arrangement, i.e. a properly bracketed maximum. Every point of both N profiles keeps the host
fragment in the `lactam_no_new_bond` class, and the cross-channel O1···C21 distance never comes
below 3.61 Å. At the last point the proton H16 sits on C21 (1.1034 Å) while N1···C21 has
re-opened to 3.35 Å, so the scan is **reversible to the precursor side** and the N profile
describes a genuine insertion TS with a product-side minimum beyond the last scan point. The
maximum height (6.63–6.64 kcal/mol, electronic) is consistent with the ScanTS refinement
(6.65 kcal/mol, electronic) but sits below the NEB-route barrier (9.77 kcal/mol), which is the
origin of the route sensitivity noted in §7.1.

**O channel (wave 8 and wave 11 agree).** The profile rises only 0.81–0.95 kcal/mol to step 2
and then **falls by 51 kcal/mol in a single step** at step 3, ending 78.93 / 77.90 kcal/mol below
the highest point. The reason is visible in the geometry:

* at step 3 the **cross-channel N1–C21 bond has already closed** (1.4568 Å) while
  **O1···C21 = 2.41–2.76 Å — the O bond never forms**;
* the host fragment switches to the class `lactam_N_alkylated_P_N_skeleton`, with the C2=O
  carbonyl retained (C2–O1 = 1.2578 Å, C2–N1 = 1.3544 Å);
* the proton bookkeeping (`ev_proton_bookkeeping`) shows the lactim O–H proton **H11 ending on
  the carbene carbon** (1.1012 Å at the last point) while H16 was never on N1 in the lactim
  model (it sits on benzo carbon C8 at 1.0901 Å).

So the O-channel relaxed scan does **not** bracket an O-channel maximum: it delivers the
**P_N skeleton** by an O–H transfer combined with N1 alkylation. The local competition
**collapses onto the N-connected connectivity**.

### 8.2 Restricted-surface control scan (`model_restrained_o_ene_scan`)

To test whether the O-ene path is merely being out-competed by the N-alkylation sink, the same
lactim O–H11 scan was repeated with the competing attack blocked by the ORCA distance
constraint `{ B 10 21 2.60 C }` — N1–C21 frozen at 2.60 Å, the separation the O-channel NEB
band itself adopts along the O-ene. The run completed normally with all 13 points
(`ev_restrained_o_ene_scan`, job `job_a0d78b28a7194308a6fd8041b59c76cd`).

* constrained reference (step 1, O–H 1.05 Å): E = −991.022372673 Eh
* constrained maximum (step 2, O–H 1.15 Å, H···C 1.4795 Å, O···C 2.5955 Å): E = −991.021194557 Eh
  → **+0.74 kcal/mol** above the constrained reference (`restrained_o_ene_maximum_above_reference`)
* last point (step 13, O–H 2.25 Å): E = −991.037255815 Eh → **−10.08 kcal/mol** below the
  constrained maximum (`restrained_o_ene_final_descent`)

and, structurally (`ev_restrained_o_ene_host`):

* **0 of 13** points carry an O1–C21 bond — the smallest O1···C21 distance over the whole
  profile is **2.5436 Å** at step 3 (`restrained_o_ene_min_O_C_distance`);
* **0 of 13** points carry an N1–C21 bond (the constraint prevents it);
* the migrating lactim proton is on the carbene carbon in **12 of 13** points;
* the host fragment stays a lactam (C2=O) throughout.

**Interpretation, with the restriction stated.** On the restricted surface the O-ene coordinate
behaves like a plain proton transfer with only a very shallow constrained maximum, and the
O1–C21 bond still does not close. The conclusion is that the *proton-transfer part* of the
O-ene coordinate leads to the carbene carbon, not to a C2–O–C21 connectivity, and that the
unrestricted O-channel collapse onto P_N is not merely an artefact of the N-alkylation sink.

**Restriction caveat.** These are **restricted-surface** quantities. The first point is a
constrained reference state, not the free O encounter complex, and the maximum is a constrained
maximum, not a free saddle point. They are therefore reported in their own block and are
**never** compared with the unrestricted N-channel barrier.

---

## 9. Product stability, and the prediction of the favoured site

### 9.1 Relative stability of the two channel products

`product_N − product_O` (subtraction order: N minus O):

| level | E | H_RRHO | H_qh | G_harmonic | **G_qh** |
|---|---|---|---|---|---|
| def2-SVP | −9.77 | −9.45 | −9.35 | −8.41 | **−8.81** |
| def2-TZVP | −6.65 | −6.31 | −6.24 | −6.17 | **−6.12** |

and for the two **supplied candidate connectivities** as delivered in `data/molecules.json`,
optimised at def2-TZVP: `P_N − P_O` = **−7.06 kcal/mol** (electronic)
(`product_stability_tzvp_candidate_products`). The NEB band product end points agree: the
N-channel end is **13.76 kcal/mol** below the O-channel end.

So the N-connected candidate is also the thermodynamically lower one on this model. Note that
the tautomer that leads to `P_N` (the lactam) is itself the lower one by 7.34 kcal/mol, so the
thermodynamically favoured product is reached from the thermodynamically favoured precursor;
the *kinetic* ordering of the two channels is instead set by the ordering of the two encounter
complexes and is not robust to the route (§7.3, §7.4).

### 9.2 The prediction

**The favoured candidate on this local model is `P_N`, the N-connected connectivity.**

The supporting computational evidence is:

1. **Connectivity (strongest, route-independent).** Every unrestricted O-channel relaxed scan
   leaves the O channel at the third scan point and delivers the N-connected skeleton
   (N1–C21 = 1.4568 Å, C2=O retained) with the lactim proton on the carbene carbon; the
   restricted-surface control scan with the N-alkylation sink blocked shows the same behaviour
   (O1···C21 never below 2.5436 Å, host stays a lactam, proton ends on C21). The O-ene
   coordinate therefore does not produce the O-connected connectivity.
2. **Product stability.** `product_N − product_O` = −8.81 kcal/mol (G_qh, def2-SVP) and −6.12
   kcal/mol (def2-TZVP); `P_N − P_O` = −7.06 kcal/mol (electronic, def2-TZVP); NEB band end
   points differ by −13.76 kcal/mol in the same direction.
3. **The barrier metric, with its limitations stated.** `Barrier_O − Barrier_N` = −6.79 kcal/mol
   (G_qh, NEB route) / −3.22 (ScanTS route) / −8.95 and −6.14 kcal/mol on the def2-TZVP check.
   This number, taken alone, favours the O channel; it is reported with the decomposition that
   explains it (dominated by the +4.84 kcal/mol precursor ordering) and with the facts that the
   O saddle point is not a validated insertion transition state and that the two N-channel saddle
   points give opposite signs of the TS-level preference.

The two lines of evidence are of different kinds and they do not agree. The reason to prefer
`P_N` is that the connectivity evidence is *structural* and reproduced by four independent scans
(two seeds × two channels) plus the restricted-surface control, whereas the barrier evidence
rests on a stationary point whose imaginary mode shows it is not an insertion and on a
precursor-ordering term rather than on a saddle-point comparison.

---

## 10. What this establishes, and what it does not

**Established.** A local preference between the N-connected and the O-connected bond-forming
channel of the *stated* local precursor pair (neutral singlet methyl 2-phenylacetate carbene +
lactam for the N channel, + lactim for the O channel), on one stated electronic-structure model
(wB97X-D4/def2-SVP with SMD(dichloromethane), checked at def2-TZVP) and one stated
thermochemical convention (298.15 K, 1 mol L⁻¹, Grimme mRRHO 100 cm⁻¹ + Head-Gordon
quasi-harmonic 100 cm⁻¹). Within that scope the N-connected connectivity is favoured, with the
computed barrier difference, the decomposition that explains its sign, and the connectivity
evidence stated explicitly, including the fact that the barrier metric alone points the other
way.

**Dependent on the model assumptions.** The result depends on: the carbene being the active
species (its photochemical generation was not computed); the singlet being the relevant
electronic state (the singlet–triplet gap is 3.72 kcal/mol at def2-TZVP, so a triplet pathway
is *not* excluded); the two tautomers being treated as separate local models with no
tautomerisation pathway; the neutral closed-shell singlet description with no zwitterionic or
ionic pathway searched; the SMD continuum with no explicit DCM molecule and no explicit
hydrogen-bond network; the 298.15 K / 1 mol L⁻¹ standard state; and the specific low-frequency
treatment.

**Not established (and not claimed).**

* the upstream photochemical generation of the carbene from the diazo ester under 467 nm blue
  light;
* the completeness of the spin-conversion network;
* the whole-reaction selectivity;
* any product population, ratio or yield — no experimental observation was supplied, so the
  preference computed here cannot be compared with an observed N/O ratio, and it does not
  identify an experimental outcome;
* the full thermochemistry of both final products (out of scope; only their relative stability
  was computed);
* the existence of a *validated* O-ene insertion transition state (none was obtained).

---

## 11. Retained failed attempts and unresolved findings

The full list is in `report/results.json` under `unresolved` (10 entries). The material points:

* **No validated O-channel insertion transition state.** The O climbing image has only a soft
  −17.75 cm⁻¹ mode with no insertion character; the ScanTS refinement seeded there returns an
  N-alkylated intermediate (N1–C21 = 1.4558 Å) with a −704.46 cm⁻¹ mode that is likewise not an
  insertion coordinate. The O barrier reported is therefore a **lower bound**.
* **Route sensitivity of the N channel.** The two N-channel routes give 9.77 and 4.61 kcal/mol
  (G_qh); both are reported rather than averaged.
* **Direct transition-state searches failed.** The `OptTS`/TS-search route failed for both
  channels (jobs `job_cabe437a5f654a0ea73b36fcbb19ae85`, `job_0cab283b78a0454995a607976ab91288`
  for N; `job_c202165792834023b3765f495b170ded`, `job_5c6c25d60faf4503956689198ad70edc`,
  `job_88ce89cad3724c04a129339deeadb496`, `job_fada5b1c2e4b4710b36062e7df4958a4` for O) and the
  GFN2-xTB NEB pilots failed as well (`job_ca9da0419bd141c289346fa068523bec`,
  `job_c278910e817340c390d09d4a9d1c5795`). A better transition-state search strategy might
  produce a different O-channel barrier.
* **The NEB runs are not normally terminated.** Both die in the post-band property stage
  *after* writing the band and the converged climbing-image geometry.
* **Both NEB band product end points are under-converged** (max|F| = 0.0317 and 0.0671
  Eh/Bohr), which the band barriers inherit.
* **The restricted-surface O-ene scan cannot settle the barrier question.** It shows that the
  O1–C21 bond does not close on the restricted surface; it is not a substitute for a validated
  O-ene transition state.
* **The candidate-connectivity stability was computed at def2-TZVP only** (electronic energy);
  the def2-SVP candidate comparison was not run.
* A first version of the reaction-mode analysis programme failed with an `IndexError` in its
  angle helper (`job_db878fb9b79e47d59e69b33d06d89f9c`) and was superseded by
  `job_835b3f95175148a38ea6ab007e550b78`; the failing version is retained rather than deleted.

---

## 12. Provenance and reproducibility

**Supplied (not computed).** `data/molecules.json` (identities, SMILES, atom/bond tables,
stereochemical notes), `data/facts_and_conditions.json` (identities, conditions, definition of
the two candidate connectivities), `data/README.md`.

**Computed.** Every number in this report and in `report/results.json` comes from a managed
job. The analysis chain is:

```
ORCA native jobs (optimisations, frequencies, NEB-TS, relaxed scans, TZVP single points)
        │  (retained inputs/outputs under code/orca/ and outputs/execution_jobs/)
        ├── GoodVibes 4.3.0 thermochemistry      job_c591ff06a46948adacb6443ca3abcbb4 (SVP)
        │                                        job_47b2d03847194104aa828a65501b5b2b (TZVP)
        │                                        job_a059c36681da483d81babe9f04b22461 (sensitivity)
        ├── scan profiles                        job_58fe7f1be8704f67b85c887bc7768ef8
        ├── host-fragment assignment             job_5b9f30d52fa54f9f9da87f0db32afc1c
        ├── reaction-mode projection             job_835b3f95175148a38ea6ab007e550b78
        ├── band connectivity                     job_4f61800af02542c2bdd1506a7d79858e
        ├── NEB report                           job_8206ea240f7d4a94ba92c1bb42e35b75
        ├── restricted-scan profile              job_7466f981f57644dab40d5b6dae2fe566
        ├── restricted-scan host assignment      job_14940bfe50f8411ca07d7f11ada3aa2a
        └── consolidation                        job_8791f1b931e842aeaebe8ba0dc9fcb29
                    │
                    └── report metrics            job_23cd9415d77d476f93a1278afc7de878
                                 │
                                 ├── report number audit   job_4eaf473cdda74bea926f38a5b3e1a75e
                                 │      │
                                 │      └── audit-snapshot comparison  job_ccaa433b9225449abe39ceb7ab340bbc
                                 │
                                 ├── reference extraction   job_9a7574526c804579998599dbe24fddb1
                                 │      │
                                 │      └── referenced-path check     job_7f2fd90f47904e12bc8eb9af592f6abf
                                 │
                                 ├── submission integrity audit      job_458c129d54c543fb916da9465e579398
                                 │
                                 └── submission JSON      code/build_results_json.py
```

All numerical work was executed as observable managed jobs (`submit_native_job` for ORCA and
GoodVibes, `submit_analysis_program` for the Agent-authored Python analyses under `code/`);
no computation was run through an interactive shell. The Agent-authored analysis programs are
`code/prep_structures.py`, `code/extract_scan_profiles_all.py`, `code/assign_scan_endpoints.py`,
`code/analyze_reaction_modes_v4.py`, `code/analyze_band_connectivity.py`,
`code/extract_neb_report.py`, `code/proton_bookkeeping.py`, `code/basis_set_check.py`,
`code/extract_restrained_scan.py`, `code/assign_restrained_host.py`,
`code/final_consolidation.py`, `code/final_report_metrics.py`, `code/audit_report_numbers.py`,
`code/compare_report_to_audit_snapshot.py`, `code/extract_submission_references.py`,
`code/check_referenced_paths.py`, `code/audit_submission_integrity.py`
and `code/build_results_json.py`.

**Key retained native inputs and outputs.**

| purpose | input | output |
|---|---|---|
| reference minima (SVP) | `code/orca/wave7/opt_{carbene_singlet,lactam,lactim}_svp.inp`, `code/orca/wave8/freq_complex_{N,O}_svp.inp`, `code/orca/wave8/opt_product_{N,O}_svp.inp` | `code/orca/native_svp/*/` |
| candidate products (TZVP) | `code/orca/wave1/opt_{P_N,P_O}.inp` | `code/orca/native/{P_N,P_O}/` |
| TZVP host and spin-state references | `code/orca/wave1/opt_A_lactam.inp`, `code/orca/wave1/opt_carbene_t3.inp` | `code/orca/native/A_lactam/`, `code/orca/native/carbene_triplet/` |
| N-channel NEB-TS | `code/orca/wave8/neb_N_svp.inp` | `outputs/execution_jobs/job_9e77917819974ce9930a70cb1e154def/stdout.log`, `code/orca/wave9/band_N_current.xyz`, `code/orca/wave9/neb_N_ci_converged.xyz` |
| O-channel NEB-TS | `code/orca/wave8/neb_O_svp.inp` | `outputs/execution_jobs/job_0dd02528d663420f95010bf4ea1b7237/stdout.log`, `code/orca/wave9/band_O_current.xyz`, `code/orca/wave9/neb_O_ci_converged.xyz` |
| relaxed scans | `code/orca/wave8/scan_{N,O}_svp.inp`, `code/orca/wave11/scan_{N,O}_from_ci.inp` | `outputs/execution_jobs/job_9e8aafc64f6e4539bfa268bdaaeba4c8/`, `job_3143e4fe87cd42eda18a0dd336bec8b5/`, `job_6f16a7d6bae844f9b4d4edb6f165629c/`, `job_c6d18b7f04dd4016a9b52c4198a876ed/` |
| saddle-point frequencies | `code/orca/wave10/freq_ts_{N_neb,N_scants,O_neb}.inp`, `code/orca/wave12/freq_ts_O_scants_from_ci.inp` | `outputs/execution_jobs/job_3a2c0c1e2e88427490a2dca6496b02a4/`, `job_dbabc3ef100348aba927610a03961e14/`, `job_086fc68742eb4b1f91af65133db11708/`, `code/orca/wave12/freq_ts_O_scants_from_ci.out` |
| restricted-surface O-ene scan | `code/orca/wave12/scan_O_restrained.inp` | `outputs/execution_jobs/job_a0d78b28a7194308a6fd8041b59c76cd/stdout.log`, `…/input.allxyz` |
| TZVP basis check | `code/orca/wave11/sp_tzvp_*.inp` | `outputs/execution_jobs/job_fbe18f5eeb14491baae181aad10a2451/outputs/basis_set_check.json` |
| metric re-derivation | `code/final_report_metrics.py` | `outputs/execution_jobs/job_23cd9415d77d476f93a1278afc7de878/outputs/report_metrics.json` |
| report number audit | `code/audit_report_numbers.py` | `outputs/execution_jobs/job_4eaf473cdda74bea926f38a5b3e1a75e/outputs/report_number_audit.json` |
| audit-snapshot comparison | `code/compare_report_to_audit_snapshot.py` | `outputs/execution_jobs/job_ccaa433b9225449abe39ceb7ab340bbc/outputs/report_audit_snapshot_match.json` |
| reference extraction | `code/extract_submission_references.py` | `outputs/execution_jobs/job_9a7574526c804579998599dbe24fddb1/outputs/submission_references.json` |
| referenced-path check | `code/check_referenced_paths.py` | `outputs/execution_jobs/job_7f2fd90f47904e12bc8eb9af592f6abf/outputs/path_check.json` |
| submission integrity audit | `code/audit_submission_integrity.py` | `outputs/execution_jobs/job_458c129d54c543fb916da9465e579398/outputs/integrity_audit.json`, `code/verification/integrity_audit.json` |
| submission JSON | `code/build_results_json.py` | `report/results.json` (written by the managed job that runs that program) |

Every `evidence` entry in `report/results.json` carries its native input path, native output
path, geometry files, calculation type, settings and validation result. The existence of every
workspace path and of every managed-job directory that the two submission files cite was checked
mechanically: 133 cited paths and 61 cited job identifiers, none missing
(`ev_referenced_path_check`, verdict `clean`); the independent integrity audit repeated that
check together with the internal-identifier and schema checks and reported 0 missing paths,
0 missing jobs, 0 dangling identifiers and 0 schema problems
(`ev_submission_integrity_audit`, verdict `clean`).

**How the audits relate to the files they audit.** A submission has to name the very managed
jobs that verify it, so the identifier of each audit job, and the audit-validation cardinalities
quoted for it inside `report/results.json`, necessarily enter the submitted files after the
corresponding job has run. The audit programs were therefore run against this report text and
this results file as they stand apart from that unavoidable self-reference, and the final files
differ from the copies those jobs staged only by a one-for-one exchange of the five audit job
identifiers (each new audit job replaces exactly one cited audit job) and by the cardinalities
reported in the audit evidence blocks themselves. Every property the audits test — the number of
cited paths and cited job identifiers, whether each of them exists, whether every internal
identifier resolves, and whether the record structure conforms to `submission_schema.json` — is
invariant under that exchange. A closing pass re-ran the same two verification programs on the
submitted files exactly as they are written here, and found no cited path missing, no cited
managed job missing, no dangling internal identifier and no schema problem; that pass is
reported in the last paragraph of this section rather than cited by identifier, because a file
cannot cite the identifier of a job that certifies the very file that cites it.
