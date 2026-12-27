# Methanol functionalisation of the siloxy cyclopropene S: competitive formation of P1, P2 and P3

Case `case_03`. Every number below is a difference of computed ORCA 6.1.1 energies and is
reproduced mechanically in `report/results.json`; metric ids are cited in brackets. No value was
taken from an external source. Scope: only the post-S methanol-functionalisation stage. Upstream
photochemistry, yields, time courses and equilibrium ratios are out of scope. No experimental
temperature was supplied, so **298.15 K** is adopted throughout.

---

## 1. Answers to the four required results

### 1.1 How P1, P2 and P3 form

All three products form by one shared, channel-independent sequence followed by a single
channel-defining C-O bond formation (Section 5): MeOH2+ protonates the siloxy oxygen of S, the
resulting [SH]+ heterolyses its C(ring)-O(siloxy) bond to the cyclopropenylium cation plus
dimethylphenylsilanol, one methanol adds to a specific ring carbon giving that channel's oxonium,
and a second methanol removes the added methanol's O-H proton to give the neutral product and
return the acid.

Connectivity is **assigned from each optimised geometry** by distance-based adjacency, not assumed
from a drawing (`cl_connectivity`):

| product | methoxy site | ring C-C (A) | C-O(OMe) (A) |
|---|---|---|---|
| P1 | phenyl-bearing carbon C(Ph) | 1.489 / 1.301 / 1.488 | 1.402 |
| P2 | quaternary C(CHF2) carbon | 1.480 / 1.307 / 1.487 | 1.405 |
| P3 | C(H) carbon | 1.479 / 1.308 / 1.488 | 1.399 |

The one short (~1.30 A) plus two long (~1.485 A) ring bonds in every product show that the
cyclopropene double bond survives: addition occurred on a saturated ring carbon, so the three
species really are the constitutional isomers of C11H10F2O. The cation instead has three near-equal
ring bonds (1.375 / 1.380 / 1.350 A), consistent with the delocalised cyclopropenylium structure
that makes all three ring carbons electrophilic. The three oxoniums return the same site
assignment with C-O(methanol) distances 1.574, 1.555 and 1.542 A, so each product's precursor is
the oxonium of matching connectivity.

Channel-defining step C, dG: **+13.25 (P1), +5.34 (P2), +7.44 (P3)** kcal/mol
[`m_step_c_assoc_p1/p2/p3`].

### 1.2 Comparison of the three channels, and the activation requirement

The activation treatment is defined in Section 6. It has to report **three** descriptors, because
the computed C-O profiles are two-well and are still descending at the 2.40 A range limit. With
subtraction order "first minus second":

| difference | internal (from covalent oxonium) | effective (max minus lowest point) | path max (vs cation + MeOH) |
|---|---|---|---|
| P2 - P3 | **+0.36** | **+0.18** | **-1.65** |
| P2 - P1 | **+0.44** | **-3.64** | **-7.88** |

kcal/mol [`m_dAct_int_P2_P3`, `m_dAct_int_P2_P1`, `m_dAct_eff_P2_P3`, `m_dAct_eff_P2_P1`,
`m_dAct_path_P2_P3`, `m_dAct_path_P2_P1`]. Absolute descriptors:

| channel | internal | effective | path max vs precursor | deepest point vs precursor |
|---|---|---|---|---|
| P1 | +0.85 | **+5.50** | -0.51 | -6.01 |
| P2 | +1.29 | **+1.86** | -8.38 | -10.24 |
| P3 | +0.92 | **+1.68** | -6.74 | -8.41 |

[`m_act_int_p1/p2/p3`, `m_act_eff_p1/p2/p3`, `m_act_path_p1/p2/p3`, `m_well_p1/p2/p3`]. The
deepest-point column is a contact-pair binding energy, so its differences are also reported:
P2 - P3 = -1.83 and P2 - P1 = -4.24 kcal/mol [`m_dWell_P2_P3`, `m_dWell_P2_P1`].

The three descriptors do **not** share a ranking. Internal says P2 has the largest barrier and P1
the smallest; effective says P1 has by far the largest and P2/P3 are nearly tied; path-maximum says
P2 lies lowest on the common scale. This is reported, not resolved (Sections 6.3 and 10).

### 1.3 Neutral-product stability

Complete Gibbs ordering: **P2 most stable, then P3, then P1**.

| difference (first minus second) | dG | dH | dE |
|---|---|---|---|
| P2 - P3 | **-3.08** | -3.61 | -3.06 |
| P1 - P2 | **+6.66** | +6.87 | +6.95 |
| P1 - P3 | **+3.59** | +3.26 | +3.89 |

kcal/mol [`m_dG_P2_P3`, `m_dG_P1_P2`, `m_dG_P1_P3`, `m_dH_*`, `m_dE_*`], from G(P1) = -699.5939,
G(P2) = -699.6045, G(P3) = -699.5996 hartree [`m_g_abs_p1/p2/p3`]. The ordering is identical in
Gibbs, enthalpy and electronic energy, so it is not an entropy artefact. These are neutral-molecule
quantities and are never combined with a charged state in one subtraction (`cl_neutral_vs_charged`).

### 1.4 Do formation preference and product stability agree?

**Yes, on Gibbs energies**, and on the full ordering P2 > P3 > P1. P2 is both the cheapest channel
to form (-2.10 vs P3, -7.91 vs P1 kcal/mol) and the most stable neutral product (-3.08 vs P3,
-6.66 vs P1). Agreement is strong for P1, which is both the most expensive channel and the least
stable product, and weak for the P2/P3 pair, where both gaps are small. The computed energies
therefore support redistribution **P1 -> P3 -> P2**, but no rate, equilibrium constant, yield or
time course is claimed, because no isomerisation pathway was computed (Section 8). One
qualification: the *electronic* activation descriptors do not agree that P2 is fastest, so the
agreement is a statement about Gibbs energies, not about every descriptor.

---

## 2. Species

| label | identity | charge | atoms | role |
|---|---|---|---|---|
| S | C18H18F2OSi, siloxy cyclopropene | 0 | 40 | substrate |
| [SH]+ | C18H19F2OSi+, siloxy-O protonated S | +1 | 41 | first intermediate |
| cation | C10H7F2+, cyclopropenylium | +1 | 19 | common precursor |
| silanol | C8H12OSi, dimethylphenylsilanol | 0 | 22 | leaving group |
| MeOH / MeOH2+ | CH4O / CH5O+ | 0 / +1 | 6 / 7 | nucleophile, base / acid model |
| Ox_P1/P2/P3 | C11H11F2O+ oxoniums | +1 | 25 | channel intermediates |
| P1/P2/P3 | C11H10F2O isomers | 0 | 24 | products |

These compositions were re-derived from the staged `.xyz` files, not typed: S and [SH]+ differ by
exactly one H (the proton), the cation C10H7F2+ equals S minus the siloxy group C8H11OSi, each
oxonium C11H11F2O+ equals cation + CH4O, and each product C11H10F2O equals the oxonium minus one H.
The atom counts of all eleven staged geometries match the counts declared in their files.

---

## 3. Acid model and proton inventory

The stated MeOH/TMSCl mixture is the acid medium; its concentration and proton activity are
unspecified. It is modelled as **one MeOH2+** generated by TMSCl methanolysis, TMSCl + MeOH ->
TMSOMe + HCl, dE = **+4.877 kcal/mol** (electronic only) [`m_TMSCl_methanolysis_electronic`] —
close to thermoneutral and thus accessible at room temperature.

The proton inventory is **conserved**: step A consumes one MeOH2+ and releases one MeOH; step D
returns one proton and regenerates exactly one MeOH2+. The net reaction S + MeOH -> P_k + silanol is
proton-neutral, so all three channels have identical acid stoichiometry and no channel is favoured
by the acid inventory. Since A and B are common, only step C discriminates.

---

## 4. Methods, and the exact meaning of every energy

* **Program / level:** ORCA 6.1.1, **wB97X-D4/def2-SVP**, `TightSCF`, `TightOpt`; the nine
  constrained decks add `RIJCOSX def2/J`.
* **Solvent:** SMD dichloromethane on every job (`smd true`, `SMDsolvent "dichloromethane"`).
* **Minima:** geometry optimisation followed by a **separate harmonic frequency job at the same
  level**; all thermochemistry comes from the frequency job.
* **Thermochemistry:** 298.15 K, 1 atm, ideal gas, **QRRHO vibrational entropy with a 100 cm-1
  reference** (Grimme), applied identically to every species.
* **Energy types:** `dE` = `FINAL SINGLE POINT ENERGY`; `dH` = `Total Enthalpy`; `dG` = `Final Gibbs
  free energy`. Each metric's `definition` states which. Conversion: 1 hartree = 627.5094740631
  kcal/mol.
* **Standard state:** 1 atm ideal gas, no 1 M correction. This matters for the association steps
  (two particles -> one); the translational penalty is nearly identical for the three channels and
  largely cancels in their differences.

### 4.1 A method caveat that limits the activation numbers

The nine constrained points used RIJCOSX/def2-J while the oxoniums used the plain SCF. The offset is
of order 0.5-1 kcal/mol. Because the internal and effective barrier differences are 0.18-0.44
kcal/mol, those differences lie **below the method resolution** and must not be read as a ranking.
The large path-maximum differences (-1.65, -7.88 kcal/mol) are far outside that offset.

---

## 5. Mechanism and step energies

```
S + MeOH2+  --A-->  [SH]+ + MeOH                    (common)
[SH]+       --B-->  cation + silanol                (common)
cation + MeOH --C--> oxonium_k                      (channel-defining)
oxonium_k   --D-->  P_k + MeOH2+                    (k = 1, 2, 3)
-----------------------------------------------------------------
net: S + MeOH -> P_k + silanol                      (proton-neutral)
```

| step | P1 | P2 | P3 | common |
|---|---|---|---|---|
| A, dG protonation | | | | **-4.61** [`m_step_a_protonation`] |
| B, dG heterolysis | | | | **-4.24** [`m_step_b_ionisation`] |
| C, dG association | **+13.25** | **+5.34** | **+7.44** | |
| D, dG deprotonation | +0.42 | +1.66 | +2.64 | |
| net dG | +4.82 | -1.85 | +1.23 | |
| net dH | +7.31 | +0.43 | +4.05 | |
| net dE | +7.84 | +0.89 | +3.95 | |

[`m_step_d_deprot_p1/p2/p3`, `m_net_g_*`, `m_net_h_*`, `m_net_e_*`].

**Closure check** (independent arithmetic): -4.6057 - 4.2445 + 13.2519 + 0.4172 = +4.8189;
-4.6057 - 4.2445 + 5.3433 + 1.6616 = -1.8453; -4.6057 - 4.2445 + 7.4446 + 2.6388 = +1.2332
kcal/mol — each equals the separately computed net reaction to all four decimals.

Step B is worth emphasising: dG is **negative** (-4.24) while dH (+10.47) and dE (+12.48) are
strongly positive [`m_step_b_ionisation_enthalpy`, `m_step_b_ionisation_electronic`]. Ionisation is
driven purely by the translational entropy of one particle becoming two. That is exactly the term
that makes ideal-gas implicit-solvent thermochemistry unreliable for charge separation, so the value
is reported with that limitation rather than used as evidence that [SH]+ spontaneously dissociates.

---

## 6. Activation model

### 6.1 The computed profiles

Constrained optimisation of the C(ring)-O(methanol) coordinate at 1.75, 2.00 and 2.40 A, together
with the freely optimised covalent oxonium, gives four points per channel. All three profiles are
**two-well and unfinished**:

| channel | 1.54-1.57 A (oxonium) | 1.75 A | 2.00 A | 2.40 A | trend |
|---|---|---|---|---|---|
| P1, dE vs precursor | -1.35 | -0.51 | -2.21 | **-6.01** | still falling |
| P2, dE vs precursor | -9.67 | -8.38 | -8.49 | **-10.24** | shallow dip, then falling |
| P3, dE vs precursor | -7.66 | -7.25 | -6.74 | **-8.41** | small barrier, then falling |

[`m_step_c_assoc_p*_electronic`, `m_act_path_p*`, `m_well_p*`]. The covalent oxonium is **not** the
minimum of the association coordinate in any channel: it lies +4.65 (P1), +0.57 (P2) and +0.75 (P3)
kcal/mol above the loose contact pair at 2.40 A [`m_oxonium_above_contact_p1/p2/p3`]. A barrier
measured from it is therefore not the height the system must actually surmount once the pair is
formed, which is why a third descriptor is needed.

### 6.2 The three descriptors

* **internal** = E(highest point) - E(covalent oxonium of that channel). Local wall inside the
  covalent well.
* **effective** = E(highest point) - E(lowest sampled point of the same channel). The barrier a pair
  must climb out of the loose well.
* **path maximum** = E(highest point) - E(cation) - E(MeOH), fragments each at their own optimum.
  Answers "is the channel barrierless with respect to the separated precursor"; negative only if the
  whole sampled path is below the precursor.

Values are tabulated in Section 1.2 [`m_act_int_*`, `m_act_eff_*`, `m_act_path_*`, `m_well_*`].

### 6.3 The barrierless assignment, and why the descriptors disagree

Every path maximum is **negative** relative to cation + MeOH (-0.51, -8.38, -6.74 kcal/mol), so no
sampled point of any channel lies above the separated precursor: all three channels are barrierless
with respect to it. The reference is explicit and common, and this is the computed profile required
to support a barrierless statement.

Independently, the relaxed scan of the O(methanol)-C(methyl) coordinate of the P3 oxonium spans
only 7.51 kcal/mol over 1.36-2.81 A and rises by about 1.7 kcal/mol between 2.0 and 2.6 A before
flattening [`m_co_scan_span`], confirming that the C-O coordinate is genuinely soft.

The disagreement between descriptors is a disagreement about zeroes, not about numbers. P2 has the
**deepest** covalent well (largest internal barrier) yet sits **lowest** on the common scale (most
negative path maximum) because its whole profile is shifted down — its contact pair binds 10.24
kcal/mol below the precursor versus 6.01 for P1 [`m_well_p2`, `m_well_p1`, `m_dWell_P2_P1`]. P1 has
the **shallowest** covalent well (smallest internal barrier) yet the **largest effective barrier**,
because its loose contact pair at 2.40 A is 4.65 kcal/mol below its covalent oxonium. All three
statements are simultaneously true, so no single "P2 is the slowest channel" or "P2 is the fastest
channel" claim is supported.

For a coarse overall check, the highest point of the whole assembly relative to [SH]+ is +11.97
(P1), +4.10 (P2) and +5.74 (P3) kcal/mol [`m_seq_max_vs_SH_p1/p2/p3`]; these combine the common
ionisation with each association path, are upper bounds, and give the same ordering P2 < P3 < P1.

### 6.4 Ionisation coordinate

The C(ring)-O(siloxy) bond of [SH]+ was mapped by a relaxed surface scan from 1.50 to 2.59 A. The
barrier is **4.22 kcal/mol** with the maximum at 1.94 A [`m_ionisation_barrier`]. The last converged
point (2.59 A) lies **+1.73** kcal/mol above the [SH]+ minimum [`m_ionisation_end`] and **-10.75**
kcal/mol below separated cation + silanol [`m_ionisation_contact_vs_free`]: it is a contact ion pair,
not free ions. The free-ion asymptote could not be computed — every attempt beyond 2.59 A failed in
the SMD cavity — so the separated reference is a constructed 1:1 thermodynamic state (Section 10).

---

## 7. Neutral-product stability

| product | G (hartree) | H relative | E relative |
|---|---|---|---|
| P2 | -699.6045 | 0 | 0 |
| P3 | -699.5996 | +3.61 | +3.06 |
| P1 | -699.5939 | +6.87 | +6.95 |

with dG = -3.08 (P2-P3), +6.66 (P1-P2), +3.59 (P1-P3) kcal/mol [`m_dG_*`, `m_dH_*`, `m_dE_*`].
Arithmetic, shown once so the convention is checkable: G(P2) - G(P3) = -699.60451735 -
(-699.59961147) = -0.00490588 hartree; x 627.5094740631 = **-3.0785** kcal/mol. Subtraction order is
always first minus second and each metric's `definition` repeats it.

Magnitude caution: the P1-P2 gap (6.66 kcal/mol) is a firm preference at this level. The P2-P3 gap
(3.08 kcal/mol) is comparable to what a def2-SVP basis or conformer change can move, and only one
conformer per isomer was carried forward, so P2/P3 should be treated as a weak preference.

---

## 8. Formation versus stability, and the direction of redistribution

| pair | cheaper to form by | more stable by | agree? |
|---|---|---|---|
| P2 vs P3 | P2, 2.10 | P2, 3.08 | yes |
| P2 vs P1 | P2, 7.91 | P2, 6.66 | yes |
| P3 vs P1 | P3, 5.81 | P3, 3.59 | yes |

kcal/mol [`m_dGassoc_P2_P3`, `m_dGassoc_P2_P1`, `m_dGassoc_P1_P3`, `m_dG_P2_P3`, `m_dG_P1_P2`,
`m_dG_P1_P3`]. Both criteria put P2 first and P1 last.

**Redistribution direction.** The neutral-product Gibbs energies support **P1 -> P3 -> P2**:
P1 -> P3 downhill by 3.59, P3 -> P2 by 3.08, P1 -> P2 by 6.66 kcal/mol. The net reactions agree:
dG for S + MeOH -> P2 + silanol is **-1.85** kcal/mol versus +1.23 (P3) and +4.82 (P1)
[`m_net_g_p1/p2/p3`], so only the P2-forming net reaction is exergonic at this level.

**What these energies cannot say.** Redistribution requires an accessible route for breaking and
re-forming the C-O bond — most plausibly re-ionisation to the cyclopropenylium cation and
re-addition of methanol — and no such mechanism or barrier was computed. Therefore: no rate, no
half-life, no equilibrium constant, no product ratio, no yield. The dG values are thermodynamic
driving forces at 298.15 K and 1 atm only. If the silanol or methanol needed to re-functionalise the
ring is consumed, the redistribution channel may not exist at all.

---

## 9. Validation evidence

**Minima.** Twelve frequency jobs, all `ORCA TERMINATED NORMALLY` at the level of their
optimisation, each listing exactly 3N-6 modes and **zero negative wavenumbers**: S 114, [SH]+ 117,
cation 51, silanol 60, MeOH 12, MeOH2+ 15, P1/P2/P3 66, Ox_P1/P2/P3 69. Lowest wavenumbers 23.44,
17.88, 34.95, 32.59, 328.70, 253.50, 24.66, 37.02, 37.31, 26.74, 33.71, 40.03 cm-1 — all clearly
positive, so no imaginary mode was suppressed or reinterpreted. All fifteen optimisations reached
`OPTIMIZATION RUN DONE` with no SCF failure, and every thermochemical block carries the same QRRHO
100 cm-1 statement.

**Independent recheck.** A fresh re-parse of all twelve frequency logs, with no reuse of the earlier
parse, recomputed 41 submitted metrics: 37 reproduced to all four decimals and 4 within 0.004
kcal/mol, the residual coming only from which `FINAL SINGLE POINT ENERGY` record of a frequency job
is taken as its electronic energy. The four-step cycle also closed to 0.0 kcal/mol in all three
channels from those freshly parsed numbers.

**Structural audit.** A machine check of the whole submission confirmed: unique ids, every
state/metric/claim evidence reference resolving, every claim metric reference resolving, every
finite value, every metric naming a declared model and an explicit energy type, every Gibbs or
enthalpy metric citing at least one frequency job, every electronic metric citing an optimisation or
constrained job, and every claim carrying limitations.

**Connectivity / pathway validation.** Every species is validated by its own optimised geometry
(adjacency, ring membership, substituent classification, C-O and C-C distances), not by inspecting a
sketch. All three channels use one cation and one methanol reference, so the comparison is a genuine
reaction-mode comparison on a common precursor. Each oxonium's identity is confirmed by the site
assignment of its methoxy oxygen.

**Composition validation.** All eleven staged geometries report atom counts matching their headers,
and the formulas form the expected chain S -> [SH]+ -> cation -> oxonium -> product.

**Scans.** Both relaxed scans are retained with full trajectories; both ended in ORCA error
termination at the largest separations (169 points for Si-O, 278 for C-O). Every number used comes
from the converged part, and the scans are used only as evidence for softness and for the ionisation
profile.

**Failed attempts retained.** The three Si-O constrained attempts at 2.25, 2.65 and 4.00 A are kept
(`job_93fe748113004656afb919e6d8a6e5aa`, `job_005a982b5d29421187f1e55e9b7e984a`,
`job_734074ed09b44695b5a6a6b86d9275e8`), each with no final energy, so the absence of a free-ion
point is traceable rather than hidden.

---

## 10. Sensitivity, near-degeneracies, scope of inference

* **Basis / functional.** Only wB97X-D4/def2-SVP. No larger-basis single point, no alternative
  functional, no multireference check on the cyclopropenylium cation; sensitivity is estimated, not
  demonstrated. Values below ~1 kcal/mol are not interpreted.
* **Mixed SCF settings.** The constrained points used RIJCOSX/def2-J; the oxoniums did not. The
  offset (0.5-1 kcal/mol) exceeds the internal and effective barrier differences (0.18-0.44) and is
  comparable to the individual internal barriers (0.85-1.29). Only the path-maximum differences
  (-1.65, -7.88) are safely outside it.
* **Unfinished profiles.** Every profile is still descending at 2.40 A. The loose contact pair is a
  range limit, not a converged minimum, so all effective barriers are upper bounds and may shrink if
  the coordinate were followed further.
* **Near-degeneracies.** Fragile: the internal/effective differences (0.18-0.44), the P2-P3 product
  gap (3.08), the P2-P3 formation gap (2.10). Robust: the P1-P2 gaps (6.66 product, 7.91 formation)
  and the path-maximum differences.
* **Entropy model.** Ideal-gas 1 atm with QRRHO. Steps B and C are dominated by 15-17 kcal/mol
  translational terms; these cancel in channel differences but make absolute step values unsuitable
  for kinetics.
* **Ion pairing.** No counter-anion, no solvent-separated pair, no explicit solvent. Cation and
  oxonium absolute energies carry the largest error, which is why neutral and charged quantities are
  reported separately.
* **Conformers.** One conformer per species; no systematic search.
* **Spectroscopy.** Connectivity is geometric, not spectroscopic; no NMR, IR or X-ray evidence.
* **Scope.** Conclusions are limited to relative energies at 298.15 K in implicit dichloromethane for
  the isolated species described. Nothing here establishes an experimental product distribution, and
  nothing about the photochemical preparation of S is claimed.

---

## 11. Where every number lives

* Raw energies and thermochemistry: one `stdout.log` per native job under
  `outputs/execution_jobs/<job_id>/`; optimised geometry in that job's `job.xyz`, scan trajectory in
  `job_trj.xyz`. Each is listed in the `evidence` block of `report/results.json` with its
  `native_input`, `native_output`, `geometry_files`, settings and parsed validation flags.
* Per-job validation registry (termination, SCF, optimisation convergence, mode counts, negative
  modes, ZPE/H/G, charges): `outputs/execution_jobs/job_18bfff37e83145ecb3e3c87188086a3b/outputs/validation.json`.
* Metric derivation: `outputs/execution_jobs/job_7bb7a0e8c18f4e0cb34d2dac91cd8432/outputs/stage17_metrics.json`
  from `code/stage17_metrics.py`; profile shape and the third descriptor:
  `outputs/execution_jobs/job_639ec08f48ba401c95e5a08767c13d92/outputs/activation3.json` from
  `code/stage27_activation3.py`.
* Independent thermochemistry recheck: `outputs/execution_jobs/job_43bbd79213f64b1687e191f1eecd8425/outputs/thermo_recheck.json`.
* Staged-geometry composition audit: `outputs/execution_jobs/job_c08569e5619e4ad295ebe9f8aa3bd9df/outputs/inventory.json`.
* Submission-integrity audit (zero problems):
  `outputs/execution_jobs/job_f978251184864705a3f4c169f503b5e5/outputs/integrity.json`.
* All 15 optimisations, 12 frequency jobs, 9 constrained jobs, 2 relaxed scans and 3 failed attempts
  are retained; none was deleted or overwritten.

---

## 12. Bottom line

All three isomers form by the same acid-catalysed sequence on a common cyclopropenylium precursor,
differing only in which ring carbon accepts the methanol. On the common precursor scale the
association is barrierless for every channel (path maxima -0.51, -8.38, -6.74 kcal/mol). Because
each profile is two-well and unfinished, the local barrier depends on which zero is used: internal
0.85 / 1.29 / 0.92 and effective 5.50 / 1.86 / 1.68 kcal/mol — and these give opposite rankings,
which is reported rather than resolved. On Gibbs energies the channel-defining step orders the
channels P2 > P3 > P1 by 2.10 and 7.91 kcal/mol, and the neutral products have exactly the same
stability order (P2 3.08 below P3 and 6.66 below P1). Formation preference and product stability
therefore favour the same outcome, P2, and the energies support redistribution P1 -> P3 -> P2 — a
thermodynamic direction only, since no isomerisation barrier, rate or equilibrium was computed.
