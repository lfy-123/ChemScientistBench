# Formation of a C5H7NSi silicon–nitrogen ring from SiN + isoprene by atomic-hydrogen loss

**Task.** Decide whether the supplied C5H7NSi ring can be formed from SiN + isoprene through the observed
atomic-H-loss channel, and establish one physically valid molecular mechanism for that formation under the
supplied collision conditions (25 ± 1 kJ/mol collision energy, channel energy −162 ± 27 kJ/mol referenced to
separated reactants).

## 1. Answer in brief

Yes in the energetic sense, and with a connected mechanism up to the last bond — but the final H release is
**not** established as the operative exit at 25 kJ/mol.

* The supplied C5H7NSi graph is a real neutral **singlet** minimum (zero imaginary modes; the triplet lies
  214.3 kJ/mol higher). Its identity was confirmed by re-optimising the ring left at the end of the exit scan:
  the two minima agree to 0.03 kJ/mol.
* The atom-balanced channel SiN + C5H8 → C5H7NSi + H is **exothermic** on the common separated-reactant
  reference by **−173.7 kJ/mol** (r2SCAN-3c, 0 K E0; −162.2 kJ/mol electronic), **−217.0 kJ/mol**
  (PBEh-3c, 0 K E0) or **−155.2 kJ/mol** (DLPNO-CCSD(T) electronic with r2SCAN-3c ZPE). All three are
  compatible with the reported −162 ± 27 kJ/mol within a **61.8 kJ/mol method spread**.
* One connected, atom- and hydrogen-conserving mechanism was established from intact SiN + isoprene to the
  **Si–H isomer of the target**:

  ```
  SiN + C5H8
     │  barrierless Si–C1 approach        (s1 minimum  −62.2)
     ▼
   IM1  Si–C1 adduct, N···C 4.15 Å                        −59.7
     │  TS0  ring closure, −138.8 cm⁻¹                     −32.7   ← highest point of the path
     ▼
   IM2  ring closed, heavy-atom graph = target            −216.9
     │  TS1  C5–H14 → N2, −1472.8 cm⁻¹                     −81.8
     ▼
   IM3  N2–H14, C5 radical                                −332.8
     │  TS2  C1–H9 → Si1, −1028.0 cm⁻¹ (PBEh-3c: no saddle) −247.3
     ▼
   P_SiH  Si1–H9, N2–H14, C5–H15, C1–H8                  −367.7
     │  Si–H release, no maximum, endothermic 194.0
     ▼
   target (C5H7NSi) + H                                  −173.7
  ```

  All numbers are 0 K E0 relative to separated SiN + isoprene (kJ/mol).
* The exit is **barrierless but strongly endothermic**: P_SiH → target + H costs 194.0 kJ/mol at
  r2SCAN-3c (185.1 kJ/mol at PBEh-3c). A relaxed scan of Si1–H9 from 1.55 to 6.00 Å rises monotonically,
  keeps the target ring at every step, and ends with H9 detached (6.00 Å from Si, 3.29 Å from its nearest
  heavy atom), 3.1 kJ/mol below the separately computed free-H electronic limit.
* Every attempted **direct C–H scission** failed to give a free H: unconstrained C1–H9 transfer moved the
  hydrogen onto Si; with Si held away it went to C2; both C–H stretches from the alternative N–H isomer
  IM4 moved hydrogen onto Si; C5–H15 from IM3 stayed on carbon while the energy reached +107.2 kJ/mol on the common reference, a 440.0 kJ/mol rise from IM3.

**Interpretation at 25 kJ/mol.** The entrance and all bond reorganisations are accessible: the highest point of
the path (TS0) lies 32.7 kJ/mol *below* the reactant asymptote at r2SCAN-3c and 13.0 kJ/mol below at PBEh-3c,
and only at DLPNO-CCSD(T) does the same saddle sit 16.6 kJ/mol above it — within the 25 kJ/mol collision
energy. The products lie 198.7 kJ/mol below the total energy available, so the channel is energetically open.
What is *not* shown is that the 194 kJ/mol needed to break the Si–H bond actually flows into that coordinate
rather than into other modes or competing channels; that requires dynamics or statistical rate theory, which
was out of scope.

## 2. What was computed

All quantum chemistry was run in ORCA 6.1.1 as observable managed jobs.

| role | method | detail |
|---|---|---|
| primary | **r2SCAN-3c** | Opt Freq / OptTS Freq (TightOpt, TightSCF), relaxed scans, IRC both directions, harmonic frequencies for every stationary point |
| second method | **PBEh-3c** | full Opt Freq / OptTS Freq re-optimisation of every stationary point (geometries relaxed, not single points) |
| non-DFT anchor | **DLPNO-CCSD(T)/def2-TZVP** (def2-TZVP/C, TightPNO, NormalPNO) | single points at r2SCAN-3c geometries |

**Energy definition.** Stationary points are compared as 0 K E0 = E_elec + ZPE on one common reference:
E0(separated SiN doublet) + E0(separated isoprene singlet) = −539.2136364417299 Eh (r2SCAN-3c),
−538.366062688438 Eh (PBEh-3c). Scans and IRC frames use the electronic-only reference
E_elec(SiN) + E_elec(isoprene) = −539.32922766173 Eh, which is a different, explicitly separated definition.
An 8.0 Å Si···C1 single point reproduces that electronic sum to 0.02 kJ/mol, so the two definitions share the
same zero and the entrance profile is genuinely asymptotic.

**Atom bookkeeping.** Global 0-based order Si1, N2, C1, C2, C3m, C4, C5, H8…H15; 15 atoms, 59 electrons
including the departing H. The supplied target labels map as N1→N2, Si2→Si1, C3→C1, C4→C2, C5→C4,
C6→C5, C7→C3m, so the target's hydrogens are N2–H14, C1–H8, C4–H13, C5–H15, C3m–H10/H11/H12.

## 3. Target and reactant states

* **SiN** (neutral doublet, Si1–N2 1.573 Å) and **isoprene** (neutral singlet, s-trans) were used as supplied
  and re-optimised; both are minima.
* **Target** C5H7NSi, neutral singlet, E0 = −538.782537603266 Eh; zero imaginary modes. The triplet of the
  same constitution is a minimum at −538.70091199268 Eh, i.e. 214.3 kJ/mol above. The ring grammar of the
  calculation matches the supplied graph: five-membered N2–Si1–C1–C2–C4–C5 ring with the exocyclic methyl
  C3m on C2, one H on N2, none on Si1, one each on C1, C4, C5.
* Re-optimising the 14-atom ring left by the exit scan gives −538.782548067636 Eh, i.e. −0.03 kJ/mol from the
  direct target minimum with an identical heavy-atom graph and hydrogen count.

## 4. The channel in three methods

| method | definition | channel (kJ/mol) | difference from −162 |
|---|---|---|---|
| r2SCAN-3c | 0 K E0 | **−173.74** | −11.7 |
| r2SCAN-3c | electronic only | −162.17 | −0.2 (not independent) |
| PBEh-3c | 0 K E0 | **−217.0** | −55.0 |
| DLPNO-CCSD(T) | electronic only | −143.6 | +18.4 |
| DLPNO-CCSD(T) + r2SCAN ZPE | composite 0 K E0 | **−155.2** | +6.8 |

The three 0 K values span 61.8 kJ/mol, which is larger than the reported ±27 kJ/mol. The numerical coincidence
of the r2SCAN electronic value with −162 must not be over-read: the observation is defined as collision energy
minus maximum product translational energy, not as an equilibrium energy difference, so it is not an
independent measurement of the same quantity.

## 5. Mechanism: entrance, bond reorganisation, exit

### 5.1 Entrance (s1, native relaxed scan)

Constraining only Si1–C1 between 1.90 and 3.10 Å and relaxing everything else gives a monotonic descent:
−48.0 kJ/mol at 1.90 Å, minimum **−62.2** at 2.20 Å, −31.4 at 3.10 Å. No point lies above the asymptote, so the
Si–C1 approach is **barrierless** over the sampled range. (The scan ended in an ORCA PROPERTIES error at
3.10 Å; the 8.0 Å single point closes the gap.) The resulting minimum IM1 (Si1–C1 2.157 Å, N2···C5 4.15 Å)
retains all eight isoprene hydrogens. A second, more contracted Si–C1 adduct (IM1b, Si1–C1 1.913 Å) is a
minimum 65 kJ/mol below IM1 but is not on the established path.

### 5.2 Ring closure (TS0, IRC)

TS0 connects IM1 to IM2 across the forming N2–C5 bond (2.828 Å at the saddle), one imaginary mode at
**−138.82 cm⁻¹**. IRC forward reaches a ring-closed structure at −196.1 kJ/mol whose heavy-atom graph equals
the target; backward it returns to the open adduct at −43.8 kJ/mol. Local barrier IM1→TS0 = 27.0 kJ/mol
(43.6 at PBEh-3c), but on the common reference the saddle is −32.7 kJ/mol, i.e. below the reactants.

### 5.3 Hydrogen reorganisation (TS1, TS2), every H accounted for

IM2 already has the target heavy-atom graph but the wrong hydrogens: C1 carries H8 and H9, C5 carries H14 and
H15. The mechanism moves two of them in sequence.

1. **TS1**: C5–H14 → N2. Saddle −1472.81 cm⁻¹, 135.1 kJ/mol above IM2, at −81.8 kJ/mol on the common
   reference. IRC forward puts H14 back on C5 (−220.0), backward leaves it on N2 (−340.7). Product IM3:
   N2–H14 1.012 Å, C5 retains only H15, C1 still has H8 and H9.
2. **TS2**: C1–H9 → Si1. Saddle −1028.00 cm⁻¹ at r2SCAN-3c, 85.5 kJ/mol above IM3, at −247.3 on the common
   reference. IRC forward leaves H9 on Si1 (−369.1, P_SiH), backward returns it to C1 (−336.0). P_SiH
   (Si1–H9 1.502 Å) carries N2–H14, C5–H15, C1–H8 and the C3m methyl — exactly the target's hydrogen
   profile plus one extra H on silicon.

A second, competing N–H branch exists: TS1b moves C1–H9 to N2 (one imaginary mode −1745.63 cm⁻¹, 137.8 kJ/mol
above IM2). Its IRC is IM2 ↔ IM4 in both directions, but IM4 lies 31.5 kJ/mol above IM3 and its two C–H
stretches (s6, s7) both transfer hydrogen to silicon instead of releasing it. It is reported as a
non-productive alternative, not as part of the mechanism.

### 5.4 Exit (s8 + s11, native relaxed scans)

P_SiH differs from the target by H9 on Si1. Constraining only Si1–H9 and relaxing everything else:

| Si1–H9 / Å | 1.55 | 2.27 | 3.00 | 3.69 | 4.46 | 5.23 | 6.00 |
|---|---|---|---|---|---|---|---|
| electronic energy / kJ/mol | −372.9 | −233.7 | −177.9 | −167.9 | −166.9 | −166.3 | **−165.3** |

The profile rises by 207.6 kJ/mol with **no maximum**, the heavy-atom graph equals the target at every step,
and at 6.00 Å H9 is 6.00 Å from Si and 3.29 Å from its nearest heavy atom (C5) — no covalent contact. The
endpoint is 3.1 kJ/mol below the separately computed free-H electronic limit (−162.17), i.e. the scan reaches
the asymptotic region without quite attaining it. The corresponding 0 K E0 endothermicity relative to P_SiH is
**194.0 kJ/mol** (185.1 kJ/mol at PBEh-3c).

Failed exit attempts, all retained as evidence:

| scan | coordinate | outcome |
|---|---|---|
| s4 | C1–H9 unconstrained, 1.12–2.90 Å | H9 jumps to Si1 at 1.63 Å; max −247.0 |
| s9 | C1–H9 to 3.00 Å with Si1–H9 held at 3.50 Å | H9 delivered to C2 (1.097 Å); max −124.4 |
| s10 | C5–H15 from IM3 to 3.20 Å | stays on C5; rises to +107.2 |
| s6, s7 | C5–H15 / C5–H14 from IM4 | both move onto Si1; max −165.5 |

## 6. What the path energies imply at 25 kJ/mol

* Highest point of the whole path: **TS0 at −32.7 kJ/mol** (r2SCAN-3c) / −13.0 (PBEh-3c) / +16.6 (DLPNO
  composite) on the common reference. The two DFT descriptions put every barrier below the reactants; the
  coupled-cluster anchor puts only the ring-closure saddle ~17 kJ/mol above them, inside the 25 ± 1 kJ/mol
  collision energy.
* The rate-limiting *local* step is C5–H14 → N2 (135.1 kJ/mol above IM2), yet its saddle still lies
  81.8 kJ/mol below the reactant asymptote, so it is reachable once the adduct has formed.
* Products at −173.7 kJ/mol plus 25 kJ/mol collision energy leave the system 198.7 kJ/mol below the free
  target + H limit. The 194 kJ/mol needed to release H from P_SiH is therefore available — but only as
  internal energy of the deep P_SiH well. Non-statistical energy flow, the finite lifetime of the complex, and
  competition from the IM4 branch are all outside what stationary points and constrained scans can decide.

## 7. Method-dependence and honest limits

1. **Channel and barrier spread.** 61.8 kJ/mol for the channel, 45.3 kJ/mol for TS0. PBEh-3c lies 55 kJ/mol
   outside the reported error bar; DLPNO-CCSD(T) with r2SCAN ZPE is the closest at +6.8 kJ/mol.
2. **TS2 is not method-robust.** At PBEh-3c the same structure relaxes to a *minimum* (−378.0 kJ/mol,
   zero imaginary modes, 0.3 kJ/mol below IM3). The step should be treated as barrierless or nearly so; the
   85.5 kJ/mol r2SCAN-3c barrier is an upper bound from one functional.
3. **No exit transition state.** The exit evidence is a constrained relaxed scan without a maximum, not a
   variational or free-energy path. True asymptotic separation was not attained (3.1 kJ/mol residual).
4. **Incomplete scans.** Five relaxed scans ended in ORCA PROPERTIES errors (s1 at 3.10 Å, s5/s6/s7 at
   2.79 Å, s8 at 3.24 Å) and one sampled step is flagged unconverged (s8, 3.24 Å); the s11 endpoint at 6.00 Å
   did converge in gradients and steps, with ORCA waiving the residual energy-change criterion. Every one of
   those jobs still terminated normally and its partial output is retained; unconverged points were excluded
   from barrier determinations.
5. **Breadth.** One Si-attack orientation (Si toward C1), one conformational family, singlet/doublet surfaces
   only. Other product isomers, branching fractions and interstellar rates were out of scope.
6. **DLPNO anchor.** Single points at r2SCAN-3c geometries, TightPNO/NormalPNO, and a UHF SCF energy for the
   one-electron H atom. It is a check on the DFT description, not a benchmark-quality number.
7. **Definition.** No thermal, entropic or solvation correction was applied. The measured −162 ± 27 kJ/mol
   was used only as a comparison target and never as a tolerance on the calculations.

### Bottom line

The stoichiometry is compatible, the target is a real closed-shell minimum, and a fully connected,
hydrogen-conserving mechanism exists from intact SiN + isoprene to a silicon-bound isomer of the target that
differs from it by a single hydrogen. The mechanism is *not* a direct C–H loss: it is ring closure, a C5→N
hydrogen shift, a C1→Si hydrogen shift, and then an endothermic, barrierless Si–H release. Whether that last
step is the operative exit at 25 kJ/mol remains unresolved without dynamics; an energetically compatible
endpoint alone does not establish formation.

## 8. Where the evidence is

Paths are relative to the workspace root.

* `report/results.json` — machine-readable results, models, operations, artifacts, claims, validations.
* Consolidated tables: `outputs/execution_jobs/job_074e1b7cc1ae4de7970c4e8331230409/outputs/analysis/report_numbers_final.json`,
  `.../job_f1d9dd4a5f88448e80487b0fe8db7084/outputs/analysis/final_analysis.json`,
  `.../job_bc69b8e6beb54c829dd5a65b472a5224/outputs/analysis/pbeh_full.json`,
  `.../job_73f97a09eba741d4afbe070a220f3d52/outputs/analysis/dlpno_summary.json`,
  `.../job_b9fef812b301415d8f8356914a6bef99/outputs/analysis/exit_analysis.json`,
  `.../job_a1443ba2986a449690ea117712f22c76/outputs/analysis/resource_summary.json`.
* ORCA decks: `outputs/orca_inputs/*.inp`, scans `outputs/orca_scans/*.inp`; final geometries
  `outputs/final_geoms/*.xyz`; raw logs and IRC/scan trajectories under the corresponding
  `outputs/execution_jobs/<job_id>/` directories. SHA-256 for every cited file is in `report/results.json`.

## 9. Execution record

135 managed job records: 76 ORCA native jobs, 34 programmable analyses, 25 predefined actions. Summed
per-job wall time 66.8 h (64.7 h ORCA), 361.6 core-hours from the runner's sampled user CPU time (352.1 h
ORCA). Eleven ORCA jobs ended in an ORCA error termination — five PROPERTIES errors during relaxed scans, six
MDCI out-of-memory failures in the first DLPNO attempt, which was rerun successfully at 2 cores and 8 GB per
core. Thirty-one of the 135 records carry a non-success status (13 invalid predefined-action requests,
5 partial_success, 11 failed analyses and 2 further failures); each was either repaired by a corrected rerun or
replaced by a different calculation, and none is counted as evidence.
