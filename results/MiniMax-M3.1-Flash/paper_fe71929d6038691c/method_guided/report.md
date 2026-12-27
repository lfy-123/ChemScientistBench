# Ligand-handedness of the intact ruthenium dimer anion [{RuCl(BIPHEP)}2(mu-Cl)3]-

**System.** Intact monoanion C72H56Cl5P4Ru2 (charge -1, singlet) with two unsubstituted
BIPHEP ligands and the intact triply chlorido-bridged Ru2Cl5 core; salt partner
diethylammonium; comparison temperature 298.15 K.
**Inputs.** `data/inputs/system.json`, `data/inputs/crystal_structures/structure_03.cif`
(C 2/c, No. 15; 183.1 K).

---

## 1. Direct answer

**The two accessible relative ligand-handedness arrangements are NOT thermodynamically
equivalent at 298 K. The same-handed (RR/SS) arrangement is the lower-energy one; the
opposite-handed (RS) arrangement is the higher-energy, less populated one.**

With the conventions stated in `computational_route.md`
(`DeltaG = G(opposite-handed) - G(same-handed)`, `K(opposite/same) = exp(-DeltaG/RT)`,
`RT = 0.59248 kcal/mol` at 298.15 K):

| Model / level | DeltaG (kcal/mol) | DeltaG (kJ/mol) | DeltaG/RT | K(opposite/same) | opposite-handed share of a two-state ensemble |
|---|---|---|---|---|---|
| GFN2-xTB + GoodVibes **RRHO**, conformer 1 | **+1.2558** | +5.254 | 2.12 | **0.1201** | 10.7 % |
| GFN2-xTB + GoodVibes **RRHO**, conformer 2 | +1.3028 | +5.451 | 2.20 | 0.1109 | 10.0 % |
| GFN2-xTB + GoodVibes **quasi-harmonic**, conformer 1 | **+0.6170** | +2.582 | 1.04 | **0.3530** | 26.1 % |
| GFN2-xTB + GoodVibes **quasi-harmonic**, conformer 2 | +0.6735 | +2.818 | 1.14 | 0.3209 | 24.3 % |
| ORCA PBE0-D4/CPCM(MeCN), **ORCA-relaxed** geometries (electronic energy only) | **+2.8281** | +11.833 | 4.77 | 0.0085 | - |

Arithmetic (explicit, so it can be checked):

```
DeltaG = G(opposite-handed) - G(same-handed)
       = (-221.681380776 Eh) - (-221.683381972 Eh)        (RRHO, GoodVibes)
       =  0.002001196 Eh
       =  0.002001196 Eh x 627.5094740631 kcal/mol/Eh
       =  +1.2558 kcal/mol

K(opposite/same) = exp(-DeltaG/RT) = exp(-1.2558 / 0.59248) = exp(-2.1195) = 0.1201
two-state share of the opposite-handed state = 1/(1+exp(+2.1195)) = 0.1072
```

**Magnitude relative to RT.** The RRHO difference is 2.12 RT and the quasi-harmonic
difference 1.04 RT. Both are of order RT, i.e. the preference is real but modest: it is a
factor of roughly 8 (RRHO) or 3 (quasi-harmonic) in favour of the same-handed
arrangement, not an exclusive preference. The DFT cross-check on relaxed geometries is
larger (4.77 RT).

**What this does NOT say.** This is a relative-stability statement between two
arrangements under a stated two-state model with one representative conformer per
arrangement. It is not an absolute solution population, it says nothing about the
barrier or rate of interconversion, and it makes no prediction about catalytic
behaviour. An exhaustive conformer search was out of scope and was not performed.

---

## 2. The three things that must be kept apart

The task requires three distinct statements; conflating them would be a category error.

**(a) Intramolecular relative handedness of one anion.** The intact anion recovered from
the crystal is **same-handed**: both BIPHEP biaryl axes carry the same axial sign
(+1, +1; pseudoscalar magnitude ~7.06; biaryl torsion -52.23 deg). The
opposite-handed arrangement is a different, chemically valid stereoisomer of the same
composition and charge, constructed and validated below. It is the *comparison* between
these two that the thermodynamic numbers quantify.

**(b) Enantiomeric composition of the sample.** C 2/c is centrosymmetric, and the intact
anion has no inversion centre of its own, so each crystallographically unique anion is
accompanied in the cell by its inversion image. The four anions per cell have axial
patterns `[+1,+1]`, `[+1,+1]`, `[-1,-1]`, `[-1,-1]`: **the sample is racemic** - both
enantiomers of the *same-handed* dimer are present. **All four anions in the cell are
same-handed; no opposite-handed anion crystallises.** The racemic crystal is therefore
not evidence about the relative handedness of a single anion.

**(c) Surrounding salt environment.** The nearest diethylammonium donates to one
terminal chloride (N...Cl 3.286 A; N-H...Cl 2.480 A at 18.3 deg - a well-directed
hydrogen bond) and to one bridging chloride (N...Cl 3.199 A; N-H...Cl 2.770 A at 66.3 deg
and 2.817 A at 70.2 deg), plus two weaker contacts at 2.985 A/102.4 deg and 3.092 A/110.6
deg; eight cation-anion N-H...Cl contacts are shorter than 3.2 A. These are **geometrical
observations on the experimental crystal only**: no counterion quantum calculation was
performed, no energetic contribution is assigned to them, and they are **not** used to
explain the intramolecular preference. The four crystallisation ethers of the formula
unit are absent from the asymmetric unit and were not modelled.

---

## 3. Action sequence, backends and settings

All scientific work ran as observable managed jobs (typed chemistry Actions, native
software layer, and the programmable analysis layer). Built-in file tools were used
only for inspection and report authoring.

| # | Action | Backend / runtime | Settings | Key output |
|---|---|---|---|---|
| 1 | CIF recovery, symmetry expansion, identity and handedness | programmable, runtime `core` | declared C 2/c operation list used unchanged (verified to close as a group); periodic minimum-image bonding; BFS unwrapping; 27-cell cation translation scan | `outputs/execution_jobs/job_8ec821ddb72c4031aa1d8f16585d8f0f/outputs/summary.json` |
| 2 | Candidate construction (same-handed + 2 opposite-handed) | programmable, runtime `core` | mirror of one complete BIPHEP in the Ru-P-P plane; 0-355 deg P-P axis scan, 5 deg steps, both flip choices | `outputs/execution_jobs/job_6d08f89242f24b45a469268c4845280b/outputs/candidates_build.json` |
| 3 | (failed) naive-mirror relaxation | xtb 6.7.1 | `--gfn 2 --chrg -1 --uhf 0 --opt tight` | `outputs/execution_jobs/job_1a7b527a77f743ee80b55c157df498b6/.../stdout.log` |
| 4 | Relaxation of the 3 candidates | xtb 6.7.1 via `optimize_geometry` | GFN2-xTB, charge -1, uhf 0, tight optimisation, gas phase | `outputs/optimized/*.xyz` |
| 5 | Hessians (3 states) | xtb 6.7.1 via `calculate_hessian` | GFN2-xTB analytical Hessian on the optimized geometries | `outputs/execution_jobs/job_edb3b1b64b4c466ca7fc9d560cd3a6f3/.../stdout.log` (+ opp, oppalt) |
| 6 | Thermochemistry (3 states x 2 models) | GoodVibes 4.3.0 via `derive_thermochemistry` | T = 298.15 K; `standard_state = solution_1mol_l` (1.0 M); `entropy_model = grimme`, `entropy_frequency_cutoff_cm1 = 100`; `enthalpy_model = head_gordon`, `enthalpy_frequency_cutoff_cm1 = 100`; `free_rotor_inertia_model = global`; scale factors 1; `symmetry_correction = false`; `imaginary_frequency_policy = retain` | `outputs/thermo/thermo_*.json` |
| 7 | Point-group / symmetry-number test | programmable, runtime `core` | C2 axis perpendicular to Ru-Ru scanned over 360 deg in 1 deg steps; inversion through the Ru-Ru midpoint | `outputs/execution_jobs/job_e7a6f7c8ab9146e38d0cb43d625e67d1/outputs/symmetry_axis_scan.json` |
| 8 | DFT relaxation of the 3 states | ORCA 6.1.1 via `optimize_geometry` | `! PBE0 def2-SVP Opt D4 CPCM(acetonitrile)`, `%pal nprocs 14`, `! TightOpt`, `%geom MaxIter 300`, `* xyz -1 1` | `outputs/execution_jobs/job_5a64c33d38c940b395820db237ff80d7/.../job.out` (+ the two others) |
| 9 | DFT single points on xTB and on relaxed geometries | ORCA 6.1.1 via `calculate_energy` | as above, single point | `outputs/orca_sp/sp_*.out` |
| 10 | Common-definition crowding + superposition for all 6 structures | programmable, runtime `core` | one shared descriptor set; Kabsch superposition, element-preserving permutation | `outputs/execution_jobs/job_cda36fe3e3824a71a965e0cc52753bac/outputs/handedness_report.json` |
| 11 | Final arithmetic for the report | programmable, runtime `core` | re-parses every GoodVibes JSON and ORCA output and re-derives all quoted numbers | `outputs/execution_jobs/job_6e26878ee4974271a51efdac9c08328b/outputs/final_report_numbers.json` |

---

## 4. Step-by-step findings

### 4.1 Recovery of the intact anion and the salt (investigation I1)

Applying the eight declared `C 2/c` operations to the asymmetric unit gives 624 atoms in
8 molecular components: **4 intact anions and 4 diethylammonium cations**. Every anion
has formula C72H56Cl5P4Ru2, net charge -1, **3 bridging** and **2 terminal** chlorides,
2 P per Ru, Ru...Ru 3.425 A. This confirms the composition and coordination framework
before any energy comparison is attempted.

The crystallographic anion is **same-handed** (axial signs +1, +1). Handedness is
defined by the pseudoscalar `t = u . (v1 x v2)` where `u` is the unit biaryl-axis vector
(Ca -> Cb), `v1 = Pa - Ca` and `v2 = Pb - Cb`, the P atoms being those on the 2'-ortho
carbon of each half (in BIPHEP the phosphorus sits on the adjacent, not the axis,
carbon). The sign is invariant under exchange of the two halves of a ligand and flips
under any mirror.

### 4.2 Candidate construction and a preserved failure (I2, I3)

The opposite-handed candidate was built by **reflecting one complete BIPHEP ligand
through the plane spanned by its Ru centre and its two P atoms**. Because Ru and both P
atoms lie in that plane they are numerically unchanged, so the Ru2Cl5 core, the Ru-P
bonds and the whole coordination framework are preserved exactly; only the ligand's
axial handedness changes.

*Failed attempt (preserved):* the naive single mirror placed a chloride **0.521 A** from
a carbon of the flipped ligand, and the xTB SCF would not converge (`backend_process_
failed`, xTB exit code 1). Rather than guessing, the clash was located with a dedicated
fragment / closest-contact program (`code/analyze_candidates.py`), and the generator was
rewritten to **scan the P-P torsion**: a rigid rotation about the P-P axis is a proper
rotation and therefore leaves the axial handedness unchanged, so a 0-355 deg scan in
5 deg steps over both flip choices stays entirely within the opposite-handed
configuration space while removing the clash. The selected conformers are the least
crowded of the scanned set; the full 144-point scan is in `candidates_build.json`.

### 4.3 Relaxation, stationary-point validation and thermochemistry (I4)

All three GFN2-xTB optimizations converged and all three Hessians contain **411 modes
with 0 imaginary frequencies** - genuine local minima, so the geometries can be used as
thermodynamic states.

Free energies at 298.15 K (1 mol/L solution standard state), from
`outputs/execution_jobs/job_6e26878ee4974271a51efdac9c08328b/outputs/final_report_numbers.json`:

```
G(same-handed)      = -221.683381972 Eh   (RRHO)
G(opposite-handed)  = -221.681380776 Eh   (RRHO)
DeltaG              =  +0.002001196 Eh  =  +1.2558 kcal/mol =  +5.254 kJ/mol
DeltaG/RT           =  2.1195
K(opposite/same)     =  exp(-2.1195) = 0.1201
```

The alternative opposite-handed conformer (mirror of the other ligand) gives
DeltaG = +1.3028 kcal/mol, K = 0.1109 under RRHO and +0.6735 kcal/mol, K = 0.3209 under
the quasi-harmonic treatment: **the two independent constructions of the opposite-handed
arrangement agree closely**, which is the robustness check.

### 4.4 Decomposition of the free-energy difference (I6, E7)

At the RRHO level, DeltaG = +1.2558 kcal/mol decomposes as

| Contribution | Value (kcal/mol) | Direction |
|---|---|---|
| DeltaE_electronic (GFN2-xTB) | +0.9494 | against the opposite-handed state |
| DeltaH_vibrational (ZPE + thermal) | -0.2247 | for the opposite-handed state |
| T DeltaS_total | -0.5311 | for the opposite-handed state |
| of which statistical symmetry R ln(sigma_same/sigma_opp) | +0.4107 | for the opposite-handed state |

So the same-handed state wins on electronic energy and on the vibrational/thermal
contribution, and **loses** 0.41 kcal/mol because it is C2-symmetric (sigma = 2) while
the opposite-handed states are C1 (sigma = 1). Removing the symmetry number entirely
would widen the gap to **+1.6664 kcal/mol (K = 0.060)**.

The symmetry numbers were **not** taken on trust. An independent geometric test
(rotating a candidate C2 axis perpendicular to Ru-Ru over 360 deg in 1 deg steps and
matching atoms one-to-one) gives a best-fit RMS residual of **0.0027 A** for the
same-handed state - numerical noise, a genuine C2 - versus **2.6646 / 2.6686 A** for
the opposite-handed states, i.e. no C2 at all. The inversion test through the Ru-Ru
midpoint fails for the same-handed state too (RMS 4.5947 A), as it must, since the
anion is not centrosymmetric.

### 4.5 Independent DFT cross-check - and an honest disagreement (I5)

Three ORCA 6.1.1 PBE0-D4/CPCM(MeCN) TightOpt relaxations were run from the three xTB
geometries; **all three converged** (the same-handed one needed about 11 h of wall time
on 14 cores).

```
ORCA on the COMMON xTB geometries:
  E(same)     = -6626.831618642 Eh
  E(opposite) = -6626.834866646 Eh      DeltaE = -2.0382 kcal/mol   (K = 31)  <-- opposite sign

ORCA on the ORCA-RELAXED geometries:
  E(same)     = -6626.865740775 Eh
  E(opposite) = -6626.861233945 Eh      DeltaE = +2.8281 kcal/mol   (K = 0.0085)
  E(opposite alt) = -6626.861256207 Eh  DeltaE = +2.8141 kcal/mol   (K = 0.0087)
  E(opposite) vs E(opposite alt): 0.014 kcal/mol  -> the two conformers are essentially degenerate
```

**The two levels disagree in sign when evaluated on the same geometries.** This is
reported, not averaged away. The reason is geometry strain: on relaxation the
same-handed state gains **21.41 kcal/mol** (from -6626.831619 Eh on the xTB geometry to
-6626.865741 Eh relaxed) whereas the opposite-handed state gains only **16.55 kcal/mol**
(from -6626.834867 Eh to -6626.861234 Eh). The 4.87 kcal/mol difference in relaxation
gain is exactly what reverses the ordering.

**Interpretation.** The xTB geometries carry ~4.9 kcal/mol of extra strain in the
same-handed arrangement relative to the DFT minimum, so the xTB free-energy comparison
understates the true preference. The relaxed-geometry DFT result agrees in **sign** with
the xTB free energy and is **larger** in magnitude, so the qualitative conclusion
(same-handed preferred) is supported at both levels, while the numerical value of the
preference is method-dependent and best quoted as a range: **+0.6 to +1.3 kcal/mol**
(semiempirical free energies, 1.0-2.2 RT) to **+2.8 kcal/mol** (DFT relaxed electronic
energy, 4.8 RT).

### 4.6 Are the two opposite-handed constructions the same state? (I6, E11)

This was tested rather than assumed, and the assumption turned out to be wrong.

```
RMSD (Kabsch, all 139 atoms, element-preserving permutation):
  opposite-handed vs opposite-handed-alt, xTB        : 2.0684 A
  opposite-handed vs same-handed (control), xTB        : 1.6339 A
  opposite-handed vs opposite-handed-alt, ORCA        : 1.8885 A
  opposite-handed vs same-handed (control), ORCA       : 1.6450 A
```

Both opposite-handed structures carry the axial sign pattern `[-1,+1]`, so they are the
**same opposite-handed arrangement**, but their RMSD to each other is **larger** than
their RMSD to the same-handed control. They are therefore **two distinct conformational
minima of the same opposite-handed arrangement** (they differ in the rotation of the
mirrored ligand about its own P-P axis, whose sense is reversed when the parent's C2
operation maps one ligand onto the other), not two copies of one identical state. They
are used as **two independent representative conformers** for a robustness check, and
they are **not** counted as a twofold degeneracy. An earlier working note that claimed
they were superimposable was corrected once the measurement contradicted it.

### 4.7 Inter-ligand crowding: geometric evidence, not a cause (I7, E10)

One common descriptor set applied to all six compared structures
(`outputs/execution_jobs/job_cda36fe3e3824a71a965e0cc52753bac/outputs/handedness_table.csv`):

| Structure | min inter-ligand C...C / A | n(C...C) <= 3.6 A | closest ring-centroid / A | intramolecular C-H...Cl (< 2.8 A) |
|---|---|---|---|---|
| same-handed (xTB) | **3.236** | 8 | 4.164 | 8 |
| opposite-handed (xTB) | 3.375 | 7 | 4.244 | 10 |
| opposite-handed alt (xTB) | 3.357 | 7 | 4.250 | 10 |
| same-handed (ORCA relaxed) | 3.521 | 2 | 5.157 | 10 |
| opposite-handed (ORCA relaxed) | 3.459 | 5 | 4.721 | 8 |
| opposite-handed alt (ORCA relaxed) | 3.458 | 5 | 4.720 | 8 |
| *crystal (experimental)* | *3.528* | *2* | *4.578* | *8* |

**Crowding does not explain the preference, and the reason is instructive.** On the
geometries used for the free-energy comparison (xTB) the *energetically preferred*
same-handed state is the **more crowded** one (3.236 A versus 3.375/3.357 A), i.e. the
crowding ordering runs *opposite* to the energetic ordering. Only after DFT relaxation
does the ordering flip (3.521 A versus 3.459 A) and become consistent with the energy
ordering. The intramolecular C-H...Cl contact counts are likewise inconsistent with the
preference at both levels (8 vs 10 at xTB, 10 vs 8 at ORCA). The crystallographic anion
is the least crowded structure of all, which is consistent with the crystal packing but
was not quantified energetically.

**No separately quantified inter-ligand interaction energy was computed.** The
descriptors above are geometric evidence only; they cannot be converted into an
energetic contribution, and geometric compatibility plus total thermodynamics support
the same-handed preference without proving a unique cause. This is stated as an
unresolved question in §6.

### 4.8 Salt contacts, examined separately (I8)

Nearest diethylammonium (27-cell lattice-translation scan to place the cation in the
correct frame):

| Contact | Distance / A | N-H...Cl angle / deg | Chloride type |
|---|---|---|---|
| N...Cl | 3.199 | - | bridging (Cl4) |
| N...Cl | 3.286 | - | terminal (Cl3) |
| N-H...Cl | 2.480 | 18.3 | terminal (Cl3) |
| N-H...Cl | 2.770 | 66.3 | bridging (Cl4) |
| N-H...Cl | 2.817 | 70.2 | bridging (Cl4) |
| N-H...Cl | 2.985 | 102.4 | bridging (Cl4) |
| N-H...Cl | 3.092 | 110.6 | terminal (Cl3) |

Eight cation-anion N-H...Cl contacts are shorter than 3.2 A. The one to the terminal
chloride is a well-directed hydrogen bond; the one to the bridging chloride is
geometrically weaker (66-70 deg). These contacts describe the **solid-state salt
environment**; no energetic contribution is assigned and they are not used in the
intramolecular argument.

---

## 5. Model assumptions

1. **Two-state model.** One representative conformer per arrangement; the two
   opposite-handed conformers are treated as a robustness check, not summed, and their
   statistical weights are not added to the equilibrium constant. No full conformational
   ensemble was enumerated (out of scope).
2. **Electronic state.** Charge -1, multiplicity 1 for every molecular calculation
   (strict electronic-state policy: charge and multiplicity declared explicitly in every
   request).
3. **Environment.** GFN2-xTB frequencies and energies are gas-phase; the 1 mol/L solution
   standard state is applied inside GoodVibes. The DFT level uses CPCM(acetonitrile) as
   the implicit solvent. The two levels therefore do not have identical solvation
   treatment, which is one reason the numerical spread is quoted as a range.
4. **Thermal treatment.** 298.15 K throughout; RRHO and quasi-harmonic (Grimme entropy,
   Head-Gordon enthalpy, 100 cm-1 cutoffs) are both reported; no specific cutoff was
   imposed. Lowest modes are 10.74 / 15.19 / 15.11 cm-1 - floppy Ru-P-P / phenyl
   torsions - and they are the main source of the spread between the two treatments.
5. **Symmetry numbers.** Taken from the xTB point groups (c2 for the same-handed state,
   c1 for the opposite-handed states) and independently verified geometrically.
6. **Reference conventions.** `DeltaG = G(opposite-handed) - G(same-handed)`;
   `K(opposite/same) = exp(-DeltaG/RT)`; `RT = 0.59248 kcal/mol` at 298.15 K. Magnitude
   judged relative to RT, not only by sign.
7. **Crowding descriptors.** One common definition for every compared structure:
   shortest inter-ligand heavy-atom and C...C distance; counts of inter-ligand C...C
   pairs within 4.2 A and 3.6 A; shortest phenyl-ring-centroid separation; intramolecular
   C-H...Cl contacts with d(H...Cl) < 2.8 A and their C-H...Cl angles.
8. **Structure recovery.** The declared C 2/c operation list was used unchanged (it was
   verified to close as a group); components were recovered by periodic minimum-image
   bonding and BFS unwrapping so that complete molecules, not fragments, are compared.

---

## 6. Uncertainties and unresolved questions

1. **The xTB-vs-ORCA sign disagreement on common geometries** (section 4.5) is resolved
   as geometry strain (a 4.87 kcal/mol difference in relaxation gain) but the
   *quantitative* preference remains method-dependent: +0.6 to +1.3 kcal/mol
   (semiempirical free energies) versus +2.8 kcal/mol (DFT relaxed electronic energy).
   An ORCA-level Hessian and ORCA-level free energies would settle this and were not
   run (analytical Hessians on 139 atoms at this level are far beyond the budget).
2. **The molecular cause of the preference is not identified.** Crowding is inconsistent
   with it at the xTB level and consistent with it only after DFT relaxation; no
   separately quantified inter-ligand interaction energy (deformation / activation-strain
   or fragment decomposition) was computed. A decomposition would be the natural next
   test.
3. **Low-frequency modes.** The 10.7-15.2 cm-1 Ru-P-P / phenyl torsions are floppy; the
   RRHO and quasi-harmonic treatments bracket their treatment (+1.26 vs +0.62 kcal/mol).
4. **Conformational completeness.** Each ORCA relaxation was started from a single xTB
   geometry; other local minima of either arrangement may exist and were not searched.
   The two opposite-handed conformers that *were* found are nearly degenerate
   (0.014 kcal/mol at ORCA level), which is reassuring but not exhaustive.
5. **Solid-state versus solution.** The crystal was measured at 183.1 K and is a
   solid-state environment; the thermodynamic comparison is at 298.15 K. The observed
   same-handed arrangement is consistent with the computed preference but is not by
   itself a statement about the solution equilibrium, and no crystal-packing energy was
   computed.
6. **Salt environment.** No counterion quantum calculation was performed (out of scope),
   so the diethylammonium N-H...Cl contacts carry no computed energetic weight. The four
   crystallisation ethers are absent from the asymmetric unit and were not modelled.
7. **Scope boundaries respected.** No interconversion barrier or rate, no absolute
   solution population, no ligand-exchange rate, no catalytic property and no
   exhaustive conformer search is inferred from these numbers.

---

## 7. Actual resource use

* **53 managed jobs** in total: 46 succeeded, 7 failed. Every failure is preserved with
  its log (biaryl-axis identification with a carbon-only graph; ligand partition
  returning an empty list; XYZ parser offset; two GoodVibes field-selection errors; the
  xTB SCF non-convergence on the naive mirror; and one report-numbers job whose input
  paths were not staged - the last one was corrected by embedding the inputs in the
  program).
* **Total user CPU time: ~360 hours**, of which ~140 h in the single most expensive job
  (the ORCA PBE0-D4/CPCM(MeCN) TightOpt of the same-handed anion on 14 cores, 10.9 h
  wall time), ~114 h for the alternative opposite-handed ORCA relaxation (9.0 h wall)
  and ~91 h for the first opposite-handed ORCA relaxation (7.1 h wall). The GFN2-xTB
  optimisations, Hessians and GoodVibes runs account for ~6 h, and the five DFT single
  points for ~8 h.
* Memory: peak process-group RSS ~44 GB per ORCA job (limits 45 GB, envelope 204.8 GB);
  GPU not used (envelope has none).
* All analysis programs ran in the `core` Python 3.11 runtime with numpy 2.4.6; no
  `site-packages` were spliced between environments, and no scientific calculation was
  run through a built-in shell.

---

## 8. Artifact index

All paths are workspace-relative and were verified to exist.

**Structure recovery and salt**
`outputs/execution_jobs/job_8ec821ddb72c4031aa1d8f16585d8f0f/outputs/summary.json`,
`.../anion_experimental.xyz`, `.../anion_meso.xyz`, `.../salt_assembly.xyz`,
`.../contacts.csv`

**Candidates**
`outputs/execution_jobs/job_6d08f89242f24b45a469268c4845280b/outputs/candidates_build.json`,
`.../anion_same_handed.xyz`, `.../anion_opposite.xyz`, `.../anion_opposite_alt.xyz`

**Optimized geometries (xTB)**
`outputs/optimized/same_handed_gfn2.xyz`,
`outputs/optimized/opposite_handed_gfn2.xyz`,
`outputs/optimized/opposite_handed_alt_gfn2.xyz`

**Thermochemistry**
`outputs/thermo/thermo_{same,opp,oppalt}_{rrho,qh}.json`

**DFT**
`outputs/execution_jobs/job_5a64c33d38c940b395820db237ff80d7/outputs/optimize_geometry/orca/d0056b5fa547/job.out`,
`outputs/execution_jobs/job_f3c3323e52c54d39ad2e955df66ef446/outputs/optimize_geometry/orca/d6cb335ccbe6/job.out`,
`outputs/execution_jobs/job_ee7bf3aed0284c0c91f722cd202c90b6/outputs/optimize_geometry/orca/9d3c525e64de/job.out`,
`outputs/orca_relaxed/{same_handed,opposite_handed,opposite_handed_alt}_orca.xyz`,
`outputs/orca_sp/sp_{same,opp,oppalt}.out`,
`outputs/orca_sp/sp_relaxed_{same,opp,oppalt}.out`

**Analysis outputs**
`outputs/execution_jobs/job_e7a6f7c8ab9146e38d0cb43d625e67d1/outputs/symmetry_axis_scan.json`,
`outputs/execution_jobs/job_cda36fe3e3824a71a965e0cc52753bac/outputs/handedness_report.json`,
`outputs/execution_jobs/job_cda36fe3e3824a71a965e0cc52753bac/outputs/handedness_table.csv`,
`outputs/execution_jobs/job_7a2b7334f9484e8c9cf250c4e65fbd21/outputs/final_analysis.json`,
`outputs/execution_jobs/job_7a2b7334f9484e8c9cf250c4e65fbd21/outputs/crowding_table.csv`,
`outputs/execution_jobs/job_09dac995cc6e4bbc9dbfeadf9d50ceea/outputs/consolidated_results.json`,
`outputs/execution_jobs/job_6e26878ee4974271a51efdac9c08328b/outputs/final_report_numbers.json`

**Failed attempts preserved**
`outputs/execution_jobs/job_1a7b527a77f743ee80b55c157df498b6/outputs/optimize_geometry/xtb/838d1f8b1dd6/stdout.log`,
`outputs/execution_jobs/job_0bf5dbd96ad046fd9327c06b9b470490/outputs/summary.json`

**Authored code**
`code/cif_recovery.py`, `code/build_candidates.py`, `code/analyze_candidates.py`,
`code/final_analysis.py`, `code/symmetry_axis_scan.py`, `code/symmetry_test.py`,
`code/consolidate.py`, `code/superposition.py`, `code/report_numbers.py`,
`code/orca_structure_check.py`, `code/handedness_check.py`, `code/final_report_numbers.py`
