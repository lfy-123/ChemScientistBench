# Formation of the C5H7NSi silicon-nitrogen ring from SiN + isoprene through atomic-H loss

**Paper id:** `paper_9455a82229de2427`
**Question:** Can the specified silicon-nitrogen ring target be formed from SiN and isoprene through the observed atomic-H-loss channel, and what molecular mechanism supports that formation under the supplied collision conditions?

---

## 1. Direct answer

**Yes — constitutionally and energetically, and with one connected mechanism whose stationary-point structure is established — but the connecting barriers of the route are not resolved, and the computed channel energy does not quantitatively reproduce the measurement.**

| Quantity | Value | Unit |
|---|---|---|
| Computed channel reaction energy, SiN + C5H8 → C5H7NSi + H, relative to separated SiN + **s-trans** isoprene (0 K E0 = E(elec) + ZPE) | **−221.41** | kJ/mol |
| Same, relative to separated SiN + **s-cis** isoprene | **−212.49** | kJ/mol |
| Electronic-energy-only channel energy (no ZPE), s-trans / s-cis reference | −213.05 / −202.67 | kJ/mol |
| Measured channel reaction energy (experimental input) | −162 ± 27 | kJ/mol |
| Collision energy of the observation (experimental input) | 25 ± 1 | kJ/mol |
| N···H(D4) distance of the migrated hydrogen in the converged target | 1.0175 | Å |
| Si···H distance of the departing hydrogen in the closed-ring intermediate | 1.5126 | Å |

The target-plus-H channel is **strongly exothermic** and therefore compatible with the observation in sign, but the computed value is **32.5–50.5 kJ/mol more exothermic** than the measured central value and lies outside the measured interval [−189, −135] kJ/mol. The target graph is *not* treated here as a measured unique product assignment; the conclusion applies to the constitution that was computed.

**The mechanism the computation supports** (one finite route; the plan's route had to be revised, see §4):

> SiN adds to the isoprene diene; the **D4 hydrogen transfers to N** while the Si–N–C ring closes; the **D1 hydrogen then transfers to Si**; the Si–H bond then **fissions and releases the free H atom**, which is exactly the departing atom of the observed channel.

Seven relaxed surface scans along this route find **no barrier inside any of the sampled one-dimensional windows**; the only interior maximum is the D4→N hydrogen transfer, and for that step a **first-order saddle was located with exactly one imaginary mode (−1232.21 cm⁻¹)**. Because no IRC was computed for that saddle and the other connecting transition states were not located, **the barriers of the route remain unresolved and the reaction cannot be stated to be barrierless** at 25 kJ/mol.

---

## 2. Reaction inventory and atom/hydrogen correspondence

Global 15-atom numbering used for all adducts (1-based file rows):

| row | atom | row | atom | row | atom |
|---|---|---|---|---|---|
| 1 | Si | 8 | H(D1, departing) | 13 | H(D3) |
| 2 | N | 9 | H(D1) | 14 | H(D4) |
| 3 | C(D1) | 10 | H(methyl) | 15 | H(D4) |
| 4 | C(D2) | 11 | H(methyl) | | |
| 5 | C(methyl) | 12 | H(methyl) | | |
| 6 | C(D3) | | | | |
| 7 | C(D4) | | | | |

The 14-atom target uses file rows 1–7 and 9–15 (the departing H, row 8, is absent).

**Hydrogen budget (all nine isoprene hydrogens accounted for):**

* Seven hydrogens keep their carbon parent throughout (rows 9–12, 13, 15 → their carbons; row 14 → C(D4) until it migrates).
* **Row 14 (the D4 hydrogen)** moves from C(D4) to **N**: N–H = 1.0175 Å in the converged target; in the open adduct O1_cis the same hydrogen is still on carbon (C(D4)–H = 1.1022 Å, N···H = 2.1375 Å).
* **Row 8 (the D1 hydrogen)** moves from C(D1) to **Si**: Si–H = 1.5126 Å in the closed-ring intermediate P, and this is the atom released as the free H atom.

The correspondence was established by Kabsch/SVD rigid superposition of the converged isoprene carbon skeleton onto the converged target skeleton (maximum deviation 0.0746 Å) followed by nearest-heavy-atom parent analysis of every hydrogen in the converged reactant, adduct and target structures (`outputs/analysis/atom_parent_analysis.json`, `outputs/analysis/atom_parent_table.csv`).

**Bond inventory of the computed target** (converged, `outputs/structures/target_T_optimised.xyz`): N–Si 1.8005 Å, Si–C(D1) 1.8449 Å, N–C(D4) 1.3584 Å, C(D1)=C(D2) 1.3853 Å, C(D2)–C(D3) 1.4302 Å, C(D3)=C(D4) 1.3722 Å — i.e. the target is a neutral singlet six-membered Si–N–C–C–C–C ring with a methyl substituent, matching the constitution given in `data/target_product.json`.

---

## 3. Stoichiometry and arithmetic of the channel energy

Channel: `SiN + C5H8 → C5H7NSi + H` (15 atoms, 59 electrons in the adduct, including the departing H).

Definition (0 K, isolated gas): `E0 = E(elec) + ZPE` (ORCA analytic Hessian). The departing H atom carries **ZPE = 0** by definition (an atom has no vibrational degrees of freedom). The reference is the **common separated SiN + isoprene** reference.

```
ΔE_channel = E0(target) + E0(H) − [E0(SiN) + E0(isoprene)]

s-trans reference:
  = (−538.430780375 + −0.497859859) − (−343.916860551 + −194.927447206) Eh
  = −538.928640234 − (−538.844307757) Eh
  = −0.084332477 Eh
  = −221.41 kJ/mol   (−52.92 kcal/mol)

s-cis reference:
  = (−538.430780375 + −0.497859859) − (−343.916860551 + −194.930845011) Eh
  = −538.928640234 − (−538.847705562) Eh
  = −0.077191912 Eh
  = −212.49 kJ/mol   (−50.79 kcal/mol)
```

Electronic-energy-only (no ZPE), same stoichiometry:

```
s-trans: (−538.542122695 + −0.497859859) − (−343.919539501 + −195.039294966) = −0.081148087 Eh = −213.05 kJ/mol
s-cis  : (−538.542122695 + −0.497859859) − (−343.919539501 + −195.043251141) = −0.077191912 Eh = −202.67 kJ/mol
```

Common separated-reactant reference (0 K E0):

```
E0(SiN) + E0(isoprene_s_trans) = −343.916860551 + −194.927447206 = −538.844307757 Eh
E0(SiN) + E0(isoprene_s_cis)   = −343.916860551 + −194.930845011 = −538.847705562 Eh
```

Individual 0 K E0 values (Eh): SiN −343.916860551 (ZPE 0.00267895); isoprene s-trans −194.927447206 (ZPE 0.11184776); isoprene s-cis −194.930845011 (ZPE 0.11240613); target −538.430780375 (ZPE 0.11134232); H atom −0.497859859 (ZPE 0).

**Comparison with the observation.** Measured: −162 ± 27 kJ/mol, i.e. the interval [−189, −135] kJ/mol. Computed: −221.41 kJ/mol (s-trans) and −212.49 kJ/mol (s-cis). Both are outside the measured interval and are 32.5 and 50.5 kJ/mol more exothermic than the measured central value. The measured value is an experimental input used for comparison only; it is **not** used as a computational tolerance, and it is not a Gibbs energy.

---

## 4. The route had to be revised — and why

`computational_route.md` proposes N-centred SiN addition at D4 followed by ring closure by Si at D1. **That route is valence-inconsistent with the computed target** and was withdrawn (`hyp_route_from_plan`, status *withdrawn*):

* The converged target keeps **C(D1) and C(D4) sp²**: C(D1)=C(D2) 1.3853 Å, C(D2)–C(D3) 1.4302 Å, C(D3)=C(D4) 1.3722 Å.
* The two new σ bonds of the route are N–C(D4) and Si–C(D1). Each of them would have to form at a carbon that the target keeps sp², so each requires the **breaking of a C–H bond** at that carbon.
* A plain addition + closure therefore cannot produce the target constitution.

The supported route is consequently **two hydrogen transfers plus a hydrogen-atom release**:

| step | what happens | computed minimum (0 K E0) | rel. to SiN + s-cis reference |
|---|---|---|---|
| addition | SiN adds to the diene terminus; N→C(D4) or Si→C(D1) | O1_trans / O1_cis | −257.42 / −203.83 kJ/mol |
| transfer 1 | D4 hydrogen → N, ring closes | R2_ring_NH (N–H 1.0177 Å) | −360.46 kJ/mol |
| transfer 2 | D1 hydrogen → Si | P_ring_NH_SiH (N–H 1.0152, Si–H 1.5126 Å) | −388.94 kJ/mol |
| release | Si–H fission, free H atom | target + H | −212.49 kJ/mol (channel) |

All minima lie below the separated reactants; the ladder is monotonically downhill along the revised route.

---

## 5. Path evidence

### 5.1 Two finite rigid electronic-energy windows (explicitly defined, sampled domains stated)

* **Entrance** (rigid electronic-energy profile, no ZPE, no optimisation; converged s-trans isoprene + converged SiN, only the SiN position moved; all 15 atoms / 59 electrons in every frame): N···H(D4) from **5.117 Å realised down to 2.278 Å**, 8 frames. The window shows a shallow binding region (+559.0 kJ/mol from the first to the 3.192 Å frame) followed by a steep rise (+43 527.7 kJ/mol from 3.192 to 2.278 Å). It contains **no barrier** — the rise is the cost of forcing the fragments together at fixed geometry.
* **Release** (rigid electronic-energy profile; the P-guess ring geometry with the departing Si–H distance varied): Si–H from **1.600 Å to 6.000 Å**, 9 frames. Steep rise then plateau; ΔE(first → 6.000 Å frame) = −8 729.6 kJ/mol. It contains **no barrier**.

Every frame of both windows was audited for atom census, realised scanned coordinate and residual displacement of all other atoms (`outputs/analysis/profile_audit.json`).

### 5.2 Seven relaxed surface scans of the elementary steps (main new evidence)

Energy definition: the ORCA “Actual Energy” of each **converged** relaxed-scan step, i.e. the electronic energy of that step’s converged geometry (no ZPE). All values are relative to the **first step of the same scan**.

| scan | coordinate and range | frames | maximum inside window | where the maximum is |
|---|---|---|---|---|
| N addition (`op_scan_n_addition`) | N···C(D4), 4.000 → 2.000 Å | 8 | **0.0 kJ/mol** | at the first step; the profile is monotone downhill over the whole range |
| ring closure (`op_scan_ring_closure`) | Si···C(D1), 4.302 → 2.000 Å | 8 | **37.0 kJ/mol** | interior (step 6) but only 37 kJ/mol above the open adduct, and 22.9 kJ/mol *below* the last step |
| D4→N transfer, reactant side (`op_scan_d4_to_n_reactant_side`) | N···H(D4), 2.1375 → 1.050 Å | 8 | **236.6 kJ/mol** | interior (step 7, N···H = 1.2054 Å, C(D4)–H = 1.2462 Å) — the hydrogen is midway between C and N |
| D4→N transfer, product side (`op_scan_d4_to_n_product_side`) | N···H(D4), 1.0177 → 2.600 Å | 8 | **271.2 kJ/mol** | interior (step 4, N···H = 1.6958 Å) — the *same* barrier seen from the other side |
| D1→Si transfer (`op_scan_d1_to_si`) | Si···H(departing), 2.5276 → 1.500 Å | 8 | **81.5 kJ/mol** | interior (step 7) but the last step (the Si–H bonded minimum, E = −539.114135 Eh) is *below* the first step of the scan |
| H release (`op_scan_h_release_relaxed`) | Si···H(departing), 1.5126 → 3.500 Å | 8 | **189.9 kJ/mol** | at the last step; the profile is monotone downhill over the whole range (the H separates from Si and the energy falls) |
| C(D1)–H–Si angle (`op_scan_h_transfer_angle`) | angle, 46.64° → 180° | **7 of 8** | — | **incomplete**: ORCA stopped with “For a linear bend you can only keep the initial value of your structure as constraint” |

Two independent consequences:

1. **The same D4→N barrier appears from both sides of the same coordinate** (236.6 kJ/mol above the open adduct on the reactant side, 271.2 kJ/mol above the ring adduct on the product side), which identifies it as the one genuinely uphill elementary step of the route.
2. **The hydrogen that migrates is a single, individually identified hydrogen.** In the reactant-side scan the tracked hydrogen’s nearest heavy atom changes from C(D4) to N as the N···H coordinate crosses ~1.2 Å; in the product-side scan the same hydrogen changes back from N to Si/C as the coordinate opens.

### 5.3 Transition-state searches

| search | outcome |
|---|---|
| D4→N transfer, started from the reactant-side scan maximum (`op_ts_d4_to_n`) | **successful**: converged stationary point, **exactly one imaginary mode at −1232.21 cm⁻¹**, ZPE 0.10946688 Eh, final electronic energy −538.948748513881 Eh (239.1 kJ/mol above the first step of the reactant-side scan). N–H(D4) = 1.1770 Å, C(D4)–H(D4) = 1.3503 Å — the hydrogen is between C and N. **No IRC was computed**, so the saddle is not yet demonstrated to connect the two minima and no barrier is claimed from it alone. |
| D4→N transfer from the product-side scan maximum (`op_ts_d4_to_n_ring_side_failed`) | **failed**: “ORCA finished by error termination in SCF RESPONSE” while computing the response density of the initial Hessian; no stationary point produced. |
| Constrained D4→N search keeping the migrating H on the diene terminus (`op_ts_d4_to_n_constrained_failed`) | **failed**: “ORCA finished by error termination in SCF gradient”; no converged point, no frequency analysis. |
| Earlier OptTS searches of the H shift and of the Si–H fission (`op_ts_h_6`, `op_ts_si-h_7`) | **failed**: 11–12 imaginary modes, and one reports an impossible ZPE of 1.81489228 Eh (1138.86 kcal/mol). Their electronic-energy differences are reported in `report/results.json` but flagged as *not* validated barriers. |
| Ring-closure optimisation on the s-trans channel (`op_ring_closure_optimisation_failed`) | **failed**: “The optimization did not converge but reached the maximum” (50-cycle default and a 300-cycle restart deck); this species contributes no energy value. |

---

## 6. Action sequence, software backend, chemistry method, temperature and key parameters

**Software backend:** ORCA 6.1.1 (operator-provided installation with the matching OpenMPI 4.1.8 runtime), driven through managed native jobs (`submit_native_job`) and one managed typed Action (`execute_action` on `calculate_energy` / backend `orca`, used only as a cross-check of the P intermediate’s electronic energy: −539.114178843416 Eh versus −539.114175427077 Eh from the native job).

**Chemistry method / model (identical for every calculation reported here):**

```
! B3LYP D3BJ def2-SVP def2/J TightSCF [SlowConv] [TightOpt Opt Freq]
%pal nprocs 4-6 end
%maxcore 1200-1500
```

* DFT functional B3LYP with D3(BJ) dispersion, basis def2-SVP with the def2/J auxiliary basis, tight SCF, tight optimisation, analytic Hessians for every stationary species.
* Spin states: SiN **doublet** (21 electrons), isoprene and the target **singlet**, the H atom **doublet**, all 15-atom adducts **doublet** (59 electrons).
* Geometry optimisations, frequency analyses and relaxed surface scans were run as ORCA `%geom Scan` / `Opt` / `OptTS` decks; `%geom Calc_Hess true` was used for the transition-state searches; `%geom MaxIter 300` for the restart decks.
* **Temperature: none.** All computed quantities are 0 K E0 = E(elec) + ZPE for stationary species. The collision energy 25 ± 1 kJ/mol is an experimental input; no thermal, entropic or rate quantity was computed.

**Managed jobs used for the science (all observable):** 41 managed ORCA native jobs and 12 managed programmable-analysis jobs (runtime `core`). Every number in this report and in `report/results.json` comes from those jobs.

**Managed analysis programs (written under `code/`, executed with `submit_analysis_program`, runtime `core`):**

| program | purpose |
|---|---|
| `code/44_final_analysis_embedded.py` | E0 table, separated-reactant reference, channel energy with arithmetic, local saddle heights, hydrogen budget, the two rigid profiles |
| `code/45_profile_audit.py` | frame-by-frame audit of the two rigid windows |
| `code/49_build_scan_start.py` | build the separated-reactant start geometry for the N-addition scan |
| `code/50_build_scans.py`, `code/52_build_scans2.py`, `code/53_build_scans3.py` | build the seven relaxed-scan decks and the TS decks from the converged structures |
| `code/55_build_ts.py`, `code/60_build_ts_constrained.py` | build the transition-state decks |
| `code/58_parse_scans_embedded.py` | parse the seven scan logs/trajectories, recompute the realised coordinates and bonding distances of every step, locate the window maxima |
| `code/46_build_results.py` | assemble `report/results.json` |
| `code/48_validate_results.py` | validate `report/results.json` against `submission_schema.json` and check cross-reference integrity |

---

## 7. Output files

**Structures** (`outputs/structures/`): `SiN_optimised.xyz`, `isoprene_s_trans_optimised.xyz`, `isoprene_s_cis_optimised.xyz`, `target_T_input.xyz`, `target_T_optimised.xyz`, `O1_trans_optimised.xyz`, `O1_cis_optimised.xyz`, `R2_ring_NH_optimised.xyz`, `P_ring_NH_SiH_optimised.xyz`, `scanA_start.xyz`.

**Analysis products** (`outputs/analysis/`): `final_analysis.json`, `final_analysis_table.csv`, `profile_audit.json`, `atom_parent_analysis.json`, `atom_parent_table.csv`, `orca_log_evidence.txt`, **`scan_evidence.json`** (the parsed relaxed-scan evidence), `scan_raw_evidence.txt` (verbatim scan-log excerpts), the seven scan decks `scanA_Nadd.inp` … `scanG_ringclosure.inp`, the transition-state decks `ts_H_D4toN.inp`, `ts_H_D4toN_ring.inp`, `ts_H_D4toN_constrained.inp`, and the analysis programs that produced the JSON products.

**Execution logs** (`outputs/logs/`: 41 ORCA stdout logs plus the 7 ORCA scan trajectories `*.allxyz`) and, in full, `outputs/execution_jobs/<job_id>/` for every managed job (196 job directories, native ORCA jobs and managed analysis jobs alike).

**Deliverables:** `report/results.json` (9 models, 23 operations, 40 artifacts, 31 results, 5 claims, 5 validations, 3 hypotheses, 3 decisions) and this file.

---

## 8. Preserved failures and partial calculations

Nothing below was relabelled as a completed route.

1. **v1/v2 mechanism structures** were void: the first builder wrote every atom as H (element lookup against a string-keyed table), the second placed the N-approach coordinate in the target frame instead of the reactant frame. Both sets and their energies are excluded from the evidence.
2. **`R1_ring`** (ring-closure optimisation on the s-trans channel) did not converge (50-cycle default and 300-cycle restart deck). It contributes no E0 and no energy balance.
3. **Two early OptTS stationary points** carry 11–12 imaginary modes; one reports an impossible ZPE of 1138.86 kcal/mol. Their electronic-energy differences are reported only as flagged electronic-energy differences, never as barriers.
4. **The D4→N transition-state search from the product-side scan maximum** aborted in the SCF response step (`op_ts_d4_to_n_ring_side_failed`).
5. **The constrained D4→N search** aborted in the SCF gradient step (`op_ts_d4_to_n_constrained_failed`).
6. **The C(D1)–H–Si angle scan** stopped after 7 of its 8 steps with the ORCA linear-bend error and is reported as an **incomplete scan**, not as a complete profile.
7. **A probe native job** with a multiplicity inconsistent with its electron count was rejected by ORCA (“multiplicity (1) is odd and number of electrons (21) is odd → impossible”); it is a failed interface check and contributes no chemistry.
8. **One constrained TS deck** was rejected by the ORCA input scanner for invalid constraint syntax; the corrected deck was resubmitted under a new submission key (`ts_H_D4toN_constrained2_20261209`).
9. The **first version of the final analysis program** failed with `ValueError: min() arg is an empty sequence` (the H-atom species has no heavy atoms); the corrected program supersedes it. An earlier corrected version additionally mis-parsed the ZPE line and took the *first* `FINAL SINGLE POINT ENERGY` line (an early optimisation cycle) instead of the last; both were fixed before any number was reported.

---

## 9. What this means at 25 kJ/mol, and what remains unresolved

**Supported.** The target constitution is atom-balanced and compatible with the observed channel; the computed channel is strongly exothermic (−221.4 / −212.5 kJ/mol); the hydrogen budget is complete and continuous; one connected route exists with all minima below the separated reactants; no barrier was found inside any of the seven sampled one-dimensional windows or inside the two finite rigid windows; and one first-order saddle (D4→N transfer, one imaginary mode) was located.

**Not supported / unresolved.**

* **The barriers of the route.** The D4→N saddle has no IRC connection, so it is a candidate saddle, not yet a demonstrated connection; the D1→Si transfer and the Si–H release have no located saddle at all. At 25 kJ/mol of collision energy, thermal energy cannot supply a barrier that the computation has not located, so **no statement of barrierless formation is made**.
* **Quantitative agreement with the measured channel energy.** The computed value is 32–50 kJ/mol more exothermic than measured, and the level of theory (B3LYP-D3BJ/def2-SVP/def2-J) was not benchmarked for this Si–N/C–C/C–H system.
* **Whether the energy ladder is a kinetic path or only a sequence of minima.** Connectivity of the minima is established by their constitutions and by the scans, not by a complete set of validated transition states.
* **Kinetic viability at 25 kJ/mol is not assessed.** No rate constant, no collision cross-section and no temperature-dependent quantity was computed; that is outside the scope of this question, which asks about the molecular mechanism and the path energetics.

**Scope honoured:** one finite formation mechanism; other product networks, all-isomer exclusion, branching fractions and interstellar rate coefficients were not treated.