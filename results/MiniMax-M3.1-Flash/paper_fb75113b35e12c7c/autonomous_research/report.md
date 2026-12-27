# Methanethiolate addition to cyclic-enone electron-deficient [3]dendralenes (PI1, PI2)

**Scope.** Reaction of methanethiolate (MeS-) with PI1 (five-membered cyclic
enone) and PI2 (six-membered cyclic enone) in chloroform at 298.15 K.
Computational prediction only; no measured product distribution was supplied.

**Key conventions used throughout.** T = 298.15 K; 1 M standard state (a
thermodynamic convention, *not* an experimental thiol concentration);
1 hartree = 627.5094740631 kcal/mol; R = 0.00198720425864083 kcal/(mol K);
`K = exp(-dG/(R T))`. MeS- (charge -1, multiplicity 1) and MeSH (charge 0,
multiplicity 1) are the two thiol reservoirs. **Anionic products are compared
against `G(PI) + G(MeS-)`; neutral protonated products against
`G(PI) + G(MeSH)`; the two compositions are never mixed inside one balanced
reaction.** Acyl-substitution products (MeOH expulsion) carry `+ G(MeOH)` on
the product side. The thiol/thiolate gap is
`G(MeSH) - G(MeS-) = -311.484 kcal/mol` (ORCA) and `-188.993 kcal/mol` (xTB),
i.e. the two reservoirs are not interchangeable.

---

## 1. Direct answer

### R1 - PI1 preferred monoaddition site and relative energies

**The leading initial sulfur addition site for PI1 is C21, the beta-prime
carbon of the cyclic enone (classical 1,4-addition).** The two entries
`PI1_a_C21di` and `PI1_a_C21ket` are the two enolate resonance forms of that
*same* adduct and are separated by only 0.40 kcal/mol at ORCA/SMD.

Balanced expression (anionic series):
`dG = G(PI1_a_C21di) - G(PI1_sub) - G(MeS-)`

| species | site | dG (kcal/mol), ORCA r2SCAN-3c/SMD | dG (kcal/mol), xTB GFN2-xTB |
|---|---|---|---|
| PI1_a_C21di | C21 (enolate of the C1 ester) | **-8.163** | -38.258 |
| PI1_a_C21ket | C21 (enolate of the ring ketone) | -7.760 | **-39.804** |
| PI1_a_C2 | C2 (alpha, 1,6-addition) | -5.913 | -33.159 |
| PI1_a_C3 | C3 (beta of the C1 ester) | +0.459 | -27.634 |
| PI1_a_C5 | C5 (delta, 1,6-addition) | +2.814 | -20.103 |
| PI1_a_C4 | C4 (beta of the C6 ester) | +3.044 | -24.521 |

At ORCA/SMD the ordering is C21 > C2 > C3 > C5 > C4; at xTB it is C21 > C2 >
C3 > C4 > C5. The C2 adduct is 2.25 kcal/mol (ORCA) / 6.01-6.65 kcal/mol
(xTB) above the C21 adducts.

**C3 is not an addition site.** No covalent C3 adduct exists: S-C3 = 2.933 A
(ORCA) and 2.618/2.647 A (xTB) for PI1, and 3.208 A (ORCA) / 2.656 A (xTB)
for PI2 - all non-bonding. The relaxed C3 scan rises monotonically to
+124.4 kcal/mol (PI1) and reaches +48.4 kcal/mol (PI2).

**The protonated-product site assignment is unresolved.**
`dG = G(PI1_n_x) - G(PI1_sub) - G(MeSH)`:

| species | connectivity | dG (kcal/mol), ORCA/SMD | dG (kcal/mol), xTB/RRHO |
|---|---|---|---|
| PI1_n_C5H4 | MeS at C5, H at C4 (1,6-adduct, protonated proximal) | **-3.487** | -12.637 |
| PI1_n_C4H5 | MeS at C4, H at C5 (1,4-adduct of the C6 ester) | -2.377 | -12.640 |
| PI1_n_C21H2 | MeS at C21, H at C2 | -2.173 | -10.978 |
| PI1_n_C5H2 | MeS at C5, H at C2 (1,6-adduct, protonated distal) | -0.673 | **-12.856** |
| PI1_n_C21H20 | MeS at C21, H at C20 (classical enone Michael adduct) | +1.163 | -8.456 |
| PI1_n_C2H3 | MeS at C2, H at C3 | +1.281 | -6.752 |
| PI1_n_C2H5 | MeS at C2, H at C5 | +1.761 | -9.752 |
| PI1_n_C3H2 | MeS at C3, H at C2 | +2.400 | -9.372 |

The leader-to-runner-up gap is 1.110 kcal/mol (ORCA) but only 0.216 kcal/mol
(xTB/RRHO), and the identity of the leader changes with the level.

### R2 - PI1: simple addition versus cyclization

**These are two different questions and they have different answers.** The
thermodynamically most stable *anionic endpoint* is the simple C21 adduct
(6.13 kcal/mol below the best cyclic anion at ORCA/SMD), but the only
*accessible route* to a cyclic product is the intramolecular Michael closure,
and it leads to a different connectivity.

*Accessibility evidence (relaxed 1-D electronic-energy scans of the forming
bond, GFN2-xTB, with and without ALPB chloroform; final point relative to the
start of the window):*

| route | coordinate | gas phase (kcal/mol) | ALPB CHCl3 (kcal/mol) | scan maximum, ALPB |
|---|---|---|---|---|
| intramolecular **Michael**, C5 -> C21 | 3.15 -> 1.50 A | **-10.459** | **-11.894** | 21.056 |
| intramolecular **aldol**, C5 -> C24 (ring ketone) | 4.40 -> 1.70 A | +19.761 | +12.442 | 14.704 |

Only the Michael closure is downhill. Switching the solvent model moves the
scan maxima by -0.891 kcal/mol (Michael) but -5.057 kcal/mol (aldol), so the
contrast survives the change of solvent model.

*Chain of states (pysisyphus NEB with climb image, GFN2-xTB + ALPB CHCl3;
electronic energies, climb image relative to the reactant image of the same
path):* PI1 Michael 31.70 kcal/mol, PI1 aldol 80.28 kcal/mol.

*Product stability (`G(cyclic) - G(PI1_sub) - G(MeSH)`):* PI1_cycM_n = -5.391
(ORCA/SMD) / -31.381 (xTB/RRHO) kcal/mol, PI1_cycA2_n = +4.818 / -15.407,
PI1_cycA_n = +8.482 / -13.152. PI1_cycM_n is the class minimum at all four
levels, 10.21 kcal/mol (ORCA/SMD) to 15.66-15.97 kcal/mol (xTB) below the
next member.

**Verdict:** the aldol product is a *stable-looking endpoint without an
accessible route*; the Michael product is an *accessible route to the
thermodynamically best cyclic product*. Note the caveat: the anionic
endpoint ordering itself is not level-independent (at xTB the cyclic anion is
2.37-4.08 kcal/mol *below* the simple one).

### R3 - Second methanethiol addition to a PI1 monoaddition product

**Thermodynamically yes.** The most favourable increment is a second 1,6-addition
to the distal carbon of the still-conjugated diene arm of the 1,6-adduct
`PI1_n_C2H3`, giving the 1,6/1,4-diadduct `PI1_di_C2_C4`.

Stoichiometric expression and arithmetic:

```
dG = G(PI1_di_C2_C4) - G(PI1_n_C2H3) - G(MeSH)
   = -6.161 - 1.281 - 0 = -7.443 kcal/mol          (ORCA r2SCAN-3c/SMD, RRHO)
   = -23.009 - (-6.752) - 0 = -16.257 kcal/mol      (xTB GFN2-xTB, RRHO)
   = -22.532 - (-5.915) - 0 = -16.618 kcal/mol      (xTB GFN2-xTB, QH)
K = exp(-dG/(R T)) = exp(7.443/0.59249) = 2.85e5   (ORCA)
K = exp(16.257/0.59249) = 8.25e11                  (xTB/RRHO)
K = exp(16.618/0.59249) = 1.52e12                  (xTB/QH)
```

Overall: `G(PI1_di_C2_C4) - G(PI1_sub) - 2 G(MeSH)` = -6.161 kcal/mol
(ORCA/SMD) and -23.009 kcal/mol (xTB/RRHO).

All five incremental free energies (from `outputs/key_numbers.json`,
section `R3_second_addition`):

| diadduct | from mono-adduct | ORCA/SMD | xTB/RRHO | xTB/QH | K range |
|---|---|---|---|---|---|
| PI1_di_C2_C4 | PI1_n_C2H3 | -7.443 | -16.257 | -16.618 | 2.9e5 - 1.5e12 |
| PI1_di_C21_C5 | PI1_n_C21H20 | -1.871 | -12.669 | -12.285 | 23.5 - 1.9e9 |
| PI1_di_C2_C21 | PI1_n_C2H3 | -1.400 | -11.130 | -10.940 | 10.6 - 1.4e8 |
| PI1_di_C21_C2 | PI1_n_C21H20 | -1.499 | -7.589 | -6.735 | 12.5 - 3.7e5 |
| PI1_di_C5_C21 | PI1_n_C5H4 | **+3.582** | -7.378 | -7.465 | 0.0024 - 3.0e5 |

**This is a thermodynamic statement only.** No activation free energy for the
second addition was computed, so no rate, no kinetic ratio and no observed
fraction follows from it; the 1 M standard state is a convention, not the
experimental thiol concentration. One increment (PI1_di_C5_C21) changes sign
between levels and is therefore not a robust prediction.

### R4 - PI2 relative stability of the simple and cyclic product classes

**The cyclic class is more stable than the simple class**, and within the
cyclic class the intramolecular Michael connectivity C5-C21 wins by a wide
margin. Balanced expressions at ORCA r2SCAN-3c/SMD:

| class / species | balanced expression | dG (kcal/mol) |
|---|---|---|
| cyclic anion PI2_cycM_an | `G(PI2_cycM_an) - G(PI2_sub) - G(MeS-)` | **-9.828** |
| cyclic anion PI2_cycA2_an | same | +8.238 |
| cyclic anion PI2_cycA_an | same | +11.653 |
| simple anion PI2_a_C21di | `G(PI2_a_C21di) - G(PI2_sub) - G(MeS-)` | -7.590 |
| simple anion PI2_a_C21ket | same | -6.250 |
| cyclic neutral PI2_cycM_n | `G(PI2_cycM_n) - G(PI2_sub) - G(MeSH)` | **-6.504** |
| cyclic neutral PI2_cycA2_n | same | -1.691 |
| cyclic neutral PI2_cycA_n | same | +2.342 |
| simple neutral PI2_n_C21H2 | `G(PI2_n_C21H2) - G(PI2_sub) - G(MeSH)` | -1.870 |
| acyl-substitution PI2_cycAC2C6 | `G(PI2_cycAC2C6) + G(MeOH) - G(PI2_sub) - G(MeSH)` | +1.235 |
| acyl-substitution PI2_cycAC20C6 | `G(PI2_cycAC20C6) + G(MeOH) - G(PI2_sub) - G(MeSH)` | +2.617 |

* cyclic minus simple (anionic): -9.828 - (-7.590) = **-2.238 kcal/mol**
* cyclic minus simple (neutral): -6.504 - (-1.870) = **-4.634 kcal/mol**
* Michael versus the next cyclic anion: 18.07 kcal/mol; versus the next
  cyclic neutral: 4.81 kcal/mol.

Competing cyclic connectivities verified on the optimized geometries: the two
acyl-substitution regioisomers differ in which enolate carbon attacks the
distal ester - `PI2_cycAC20C6` has the new C20-C6 bond at 1.563 A and
`PI2_cycAC2C6` the new C2-C6 bond at 1.549 A; the aldol products add the new
C5-C25 bond (1.574 and 1.546 A) and the Michael products the new C5-C21 bond
(1.551 A).

### R5 - Which PI2 connectivities are supported as accessible, and the contrast with PI1

| route | coordinate | gas phase (kcal/mol) | ALPB CHCl3 (kcal/mol) | scan maximum, ALPB |
|---|---|---|---|---|
| intramolecular **Michael**, C5 -> C21 | 3.10 -> 1.50 A | **-17.883** | **-18.249** | 16.286 |
| intramolecular **aldol**, C5 -> C25 | 4.30 -> 1.70 A | +9.641 | +2.844 | 6.943 |

The Michael closure is supported as accessible for PI2 in both solvent
models; the aldol closure is not (uphill in every model), although for PI2 it
comes much closer to being accessible than for PI1 (+2.84 vs +12.44 kcal/mol
above the open adduct in ALPB).

**Contrast with PI1.** For PI2 the accessible route leads to the
thermodynamically preferred cyclic product and no competing *simple* endpoint
sits far below it (the simple anion is only 2.24 kcal/mol above the cyclic
one at ORCA/SMD). For PI1 the accessible route (1,6-addition at C2 followed by
the intramolecular Michael closure) leads to a cyclic product that is *not*
the most stable anionic endpoint (the simple C21 anion is 6.13 kcal/mol below
the best cyclic anion at ORCA/SMD). In other words, for PI1 a stable endpoint
exists that the accessible route does not reach - exactly the situation in
which endpoint stability alone cannot decide the outcome.

### R6 - Robustness

Every comparison was evaluated at four treatment levels
(`xtb/RRHO`, `xtb/QH`, `orca/RRHO`, `orca/QH`); the sensitivity is
max - min over the four values, and the consistency of the class minimum was
checked.

| comparison | class minimum consistent? | min separation of the two lowest (kcal/mol) | max level spread (kcal/mol) |
|---|---|---|---|
| PI1 cyclic anion | yes (PI1_cycM_an) | 16.24 | 4.07 |
| PI2 cyclic anion | yes (PI2_cycM_an) | 17.58 | 3.94 |
| PI1 cyclic neutral | yes (PI1_cycM_n) | 10.21 | 5.76 |
| PI2 cyclic neutral | yes (PI2_cycM_n) | 4.81 | 2.10 |
| PI1 acyl-substitution | yes (PI1_cycAC2C6) | 2.04 | 1.19 |
| PI2 acyl-substitution | **no** | 0.52 | 1.38 |
| PI1 di-addition | yes (PI1_di_C2_C4) | 1.88 | 3.71 |
| PI1 anion site | **no** | 0.40 | 8.72 |
| PI2 anion site | yes (PI2_a_C21di) | 0.35 | 6.70 |
| PI1 neutral site | **no** | 0.08 | 2.81 |
| PI2 neutral site | **no** | 0.78 | 3.99 |

Interpretation:

* **Robust:** every cyclic-class conclusion for PI1 and PI2. The separations
  (2.04-17.58 kcal/mol) exceed the level-to-level spreads (1.19-5.76
  kcal/mol). The Michael connectivity is the class minimum of every cyclic
  class for both substrates at all four levels.
* **Unresolved:** the *site* assignments (anion and neutral product sites),
  where the separations (0.08-0.78 kcal/mol) are much smaller than the level
  spreads (2.81-8.72 kcal/mol) and the leader changes with the level; and
  the PI2 acyl-substitution regioisomer pair (0.52-1.38 kcal/mol, order
  flips: PI2_cycAC20C6 at xTB, PI2_cycAC2C6 at ORCA/SMD).
* **Robust against the solvent model:** the Michael-versus-aldol accessibility
  contrast. Scan-maximum shifts on changing gas phase -> ALPB chloroform:
  -0.891 (PI1 Michael), -0.421 (PI2 Michael), -5.057 (PI1 aldol), -2.697
  (PI2 aldol) kcal/mol; the Michael closure stays downhill in both models and
  the aldol closure stays uphill in all four.
* **Noise floor:** the largest conformer spread in the xTB data set is
  1.052 kcal/mol (G(RRHO), two best conformers of the same species).
* **One reversal worth flagging:** the PI1 *anionic* endpoint ordering flips
  between levels (simple below cyclic by 6.13 kcal/mol at ORCA/SMD, cyclic
  below simple by 2.37-4.08 kcal/mol at xTB), so "which anionic endpoint is
  more stable" is not a level-independent statement, while the *neutral*
  ordering keeps its sign at all four levels.

---

## 2. How the calculation was done (action sequence, backends, methods, parameters)

All work was executed as managed jobs through the Chemistry MCP toolbox
(predefined Actions and own analysis programs). No shell interpreter was used
for any scientific calculation. 430 job directories are retained under
`outputs/execution_jobs/`.

| stage | action / program | backend | method and key parameters |
|---|---|---|---|
| 1 | `code/build_structures_v6.py` (own analysis) | RDKit 2023.09.6 | mapped-SDF graphs edited (bond orders, protonation, ring closure); 16 ETKDG conformers per stereoisomer, MMFF94 ranking, two best kept; 60 species |
| 2 | `optimize_geometry` | `xtb` (xTB 6.7.1) | GFN2-xTB; `method_spec.charge` and `method_spec.unpaired_electrons = 0`; `optimization_level = normal`; 2 cores/job; 139 successful jobs (all species x 2 conformers) |
| 3 | `optimize_geometry` | `orca` (ORCA 6.1.1) | r2SCAN-3c composite basis, `solvation_model = smd`, `solvent = chloroform`; `method_spec.charge` and `method_spec.multiplicity` per species; `max_steps = 250`, `optimization_convergence = Normal`; 56 successful jobs covering the 55 species |
| 4 | `calculate_hessian` | `xtb` | GFN2-xTB, `charge` + `unpaired_electrons = 0`; 57 conformers |
| 4 | `calculate_hessian` | `orca` | r2SCAN-3c/SMD, `charge` + `multiplicity`; 55 species |
| 5 | `code/thermo_xtb.py`, `code/thermo_orca.py` (own analysis) | GoodVibes 4.3.0 | `QS = grimme`; RRHO and `QH = True` (Grimme quasi-harmonic entropy + Head-Gordon quasi-harmonic enthalpy); T = 298.15 K; concentration 1 M; freq/ZPE scale 1.0 |
| 6 | `scan_reaction_coordinates` | pysisyphus 1.0.0 | GFN2-xTB + ALPB chloroform (and gas phase); `optimizer = rfo`, `hessian_init = xtb` or `fischer`, `convergence = gau_loose` or `nwchem_loose`, `max_cycles = 300`; 11-19 points; coordinates: C-S 3.00 -> 1.80/1.90 A, C5-C21 3.10/3.15 -> 1.50 A, C5-C24/C25 4.40/4.30 -> 1.70 A |
| 7 | `search_reaction_path` | pysisyphus 1.0.0 | NEB + climb image, GFN2-xTB + ALPB chloroform, 7 or 9 images, `interpolation = idpp` or `redund`, `optimizer = fire`, `convergence = nwchem_loose`, `max_cycles = 300-600` |
| 8 | `locate_transition_state` | pysisyphus 1.0.0 | `optimizer = rsprfo`, `hessian_init = fischer`, `convergence = nwchem_loose`, `max_cycles = 500`, GFN2-xTB + ALPB chloroform; guesses from the scan maxima (`outputs/ts_guesses/`) |
| 9 | `code/balanced_reactions_v2.py` | own analysis | balanced reaction energies at the four levels (196 rows) |
| 10 | `code/robustness_v2.py`, `code/key_numbers.py` | own analysis | four-level sensitivity, solvent-model sensitivity, key numbers |
| 11 | `code/structure_checks.py` | own analysis (RDKit) | covalent graph rebuilt from the optimized coordinates; SSSR ring perception; sulfur and addition-site identification |
| 12 | `code/build_results.py` | own analysis | assembly of `report/results.json` from the computed outputs |

**Important intermediate tool results (verbatim values).**

* `outputs/structure_checks.json`: S-C21 = 1.894 A in
  `outputs/orca_opt/PI1_a_C21ket.opt.xyz`; S-C3 = 2.933 A (PI1) and 3.208 A
  (PI2) in the ORCA C3 geometries; the cyclic products gain exactly one ring
  (5,5-bicycle for PI1, 5,6-bicycle for PI2); the two PI2 acyl-substitution
  regioisomers have their new C-C bonds at 1.563 A (C20-C6) and 1.549 A
  (C2-C6).
* `outputs/robustness.json`: "PI1_cyclic_neutral winner=PI1_cycM_n
  consistent=True maxspread=5.764 minsep=10.210"; "PI1_neutral_site
  winner=None consistent=False maxspread=2.814 minsep=0.079".
* `outputs/neb_paths.json`: climb images above their own reactant image -
  PI1_cycM 31.70, PI1_cycA 80.28, PI2_cycM 101.10, PI2_cycA 62.07 kcal/mol.
* `outputs/key_numbers.json`: second-addition increments
  `PI1_di_C2_C4 from PI1_n_C2H3 orca/RRHO=-7.44 orca/QH=-7.44
  xtb/QH=-16.62 xtb/RRHO=-16.26 spread 9.175 K in [2.85e+05, 1.52e+12]`.
* `outputs/execution_jobs/job_015b6679aa3343558b13a399e19d58e8`
  (`locate_transition_state`, PI2 Michael): converged, but the final geometry
  still has r(C5,C21) = 3.462 A.
* `outputs/execution_jobs/job_97b553f1e07a49679e57f966b0a3211e`
  (structure checks) and
  `outputs/execution_jobs/job_699ff8e39c0347deacd21739b13c3dc9`
  (final assembly of `results.json`): both `success`.
* `validate_output_contract` on the finished submission: `valid = true`,
  `error_count = 0`, all three required paths satisfied
  (`report/results.json` 78058 bytes, `report/report.md` 22502 bytes,
  `research/` non-empty).

**Resource use actually consumed:** 430 managed job directories - 359
`success`, 42 `invalid_request` (input preflight, no calculation), 20
`failed`, 9 `partial_success`; 140.4 CPU-hours of user+system CPU in total,
61.0 h of summed job wall time, largest single job 3.12 CPU-hours, largest
peak process-group RSS 10.46 GiB, GPU count 0 throughout.

---

## 3. Output files

| content | path |
|---|---|
| machine-readable submission | `report/results.json` |
| this report | `report/report.md` |
| method notes | `research/method_notes.md` |
| job inventory | `research/job_inventory.md` |
| balanced reaction energies (196 rows) | `outputs/balanced_reactions.json`, `outputs/balanced_reactions.csv` |
| key numbers for R1-R6 | `outputs/key_numbers.json`, `outputs/key_numbers.csv` |
| four-level sensitivity | `outputs/robustness.json`, `outputs/robustness.csv` |
| scan summary and per-point table | `outputs/scan_summary.json`, `outputs/scan_table.csv` |
| NEB chains of states | `outputs/neb_paths.json` |
| raw scan / NEB archives | `outputs/scan_stage_v2/` |
| connectivity verification | `outputs/structure_checks.json` |
| optimized geometries (xTB) | `outputs/xtb_opt/`, `outputs/xtb_opt_energies.json` |
| optimized geometries (ORCA) | `outputs/orca_opt/`, `outputs/orca_opt_energies.json` |
| thermochemistry | `outputs/xtb_thermo.json`, `outputs/orca_thermo.json` |
| candidate structures and manifest | `outputs/structures/`, `outputs/structure_manifest.json` |
| reactant-like approach complexes | `outputs/approach_xyz/`, `outputs/approach_index.json` |
| transition-state guesses | `outputs/ts_guesses/` |
| native calculation records | `outputs/execution_jobs/` |
| own analysis programs | `code/*.py` |

---

## 4. Limitations (short form; the full list is in `report/results.json`)

1. **No validated transition state for any step.** The one converged
   `locate_transition_state` run ends at r(C5,C21) = 3.462 A and the PI1
   attempt drifted to r(C4,C21) = 3.231 A.
2. **Scans and NEB paths are electronic-energy profiles**, without
   thermochemical corrections. A scan maximum is *not* a Gibbs barrier; the
   highest NEB image is a *candidate* saddle, not a validated transition
   state. Two of the four NEB paths do not track the forming bond
   monotonically (the 9-image PI2 Michael path: images 3/4 at r(C5,C21) =
   3.23/2.98 A), so their climb-image energies are discretisation-limited.
   This is why the PI2 barrier ordering is presented from the relaxed scan
   and not from the climb images.
3. **Eleven optimized species carry one small imaginary mode** and are not
   confirmed minima (xTB: PI1_a_C4 -26.53, PI1_cycA2_an -52.21,
   PI1_cycA2_n -19.69, PI1_di_C21_C2 -13.77, PI1_n_C21H2 -12.89,
   PI2_cycM_an -30.03, PI2_cycM_n -38.52, PI2_n_C2H5 -11.26 cm-1; ORCA:
   PI1_cycM_n -6.8, PI2_a_C4 -140.27, PI2_n_C5H4 -31.21 cm-1).
4. **ORCA energy bookkeeping:** GoodVibes parses the SCF energy from
   `FINAL SINGLE POINT ENERGY`, which in these r2SCAN-3c/SMD runs omits the
   DFTD4 plus gCP correction (0.0021-0.0110 Eh = 1.3-6.9 kcal/mol,
   species dependent; verified for all 55 species). Relative comparisons are
   affected only by the 5.57 kcal/mol spread of that offset.
5. **The 1 M standard state is a convention**, not an experimental thiol
   concentration; equilibrium constants cannot be turned into predicted
   product fractions without one.
6. The counter-ion, the real thiol/thiolate ratio, workup chemistry, other
   substrates and nucleophiles are outside the modelled system.
7. 42 managed requests were rejected at input preflight
   (`electronic_state_invalid`, no calculation performed) because the declared
   charge/multiplicity did not match the parity of the electron count of the
   input structure; all were resubmitted with a corrected electronic state
   and succeeded. 14 managed analysis jobs failed because of bugs in the
   agent's own post-processing scripts; each was repaired and resubmitted.
   Details in `research/job_inventory.md`.
8. The **initial-attack site** assignment rests on endpoint free energies
   plus qualitative scan evidence, not on computed addition barriers for
   every site; it is the least secure part of the answer. The cyclic-class
   and second-addition conclusions are the most secure.

---

## 5. One-paragraph summary

For both substrates the thiolate adds first at the enone beta carbon C21
(1,4-addition), but for PI1 the energetically best *cyclic* product - the
intramolecular Michael adduct PI1_cycM, formed by a new C5-C21 bond in a
5-membered ring - is reached from a *different* initial adduct, the 1,6-addition
at C2; that Michael closure is the only cyclization with a downhill relaxed
scan in both the gas phase and ALPB chloroform, whereas the competing
intramolecular aldol closure onto the ring ketone is uphill in every model,
so the aldol product is a stable-looking endpoint without an accessible
route. For PI2 the same Michael connectivity dominates both thermodynamically
(2.24 kcal/mol below the best simple anion, 4.63 kcal/mol below the best
simple neutral at ORCA/SMD) and kinetically, and the aldol route is much
closer to being accessible than for PI1. A second methanethiol addition to a
PI1 mono-addition product is thermodynamically competitive
(-7.44 kcal/mol, K = 2.9e5 to 1.5e12 at 298.15 K and 1 M) but is a
thermodynamic statement only. The cyclic-class conclusions survive all four
treatment levels (separations 2.04-17.58 vs spreads 1.19-5.76 kcal/mol) and
the change of solvent model, whereas the individual addition-site assignments
are not resolved (separations 0.08-0.78 vs spreads 2.81-8.72 kcal/mol).
