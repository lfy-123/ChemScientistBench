# case_12 — Mechanism and diastereoselectivity of the thioxanthone-sensitised rearrangement of a 2-(2-phenylallyl)cyclopentanone

## 1. Direct answer

**Question.** How does substrate **S** (methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate, C16H18O3) reach the connectivity of
methyl 5-oxo-7-phenylbicyclo[5.1.0]octane-1-carboxylate under 395 nm irradiation with 10 mol% thioxanthone in DMSO, and is the *cis* or the
*trans* relative configuration formed?

**Answer.** The reaction is a **triplet sensitisation → 5-exo-trig radical addition → β-scission ring expansion → 3-exo-trig ring closure**
sequence:

1. **State access.** The 395 nm photon carries 3.139 eV (72.4 kcal/mol). Thioxanthone (TXO) has a computed vertical T1 at 2.837 eV
   (65.4 kcal/mol) and the substrate's vertical T1 lies at 3.569 eV (82.3 kcal/mol); the substrate's S1 is at 4.171 eV. Only TXO can be
   excited by this photon, so the reaction must be sensitised. TXO's T1 is an n,π* state (Mulliken spin 0.43 e on S, 0.45 e on O); the
   substrate's T1 is alkene-localised (spin 1.00 e on the terminal carbon C8). The vertical triplet gap is 0.732 eV = **16.9 kcal/mol** uphill,
   but relaxation of the substrate triplet recovers 24.5 kcal/mol, so the **adiabatic** triplet gaps are 63.0 (TXO) and 61.6 (S) kcal/mol —
   degenerate to 1.5 kcal/mol at def2-SVP (−1.47) and 0.5 kcal/mol at def2-TZVP (+0.50).
2. **Bond changes.** C8 (terminal alkene carbon) adds to the ketone carbon C18; the resulting bicyclic adduct **INT1** (C8–C18 = 1.54 Å,
   C18–O19 1.34 Å, spin on O19 0.83 e and C7 0.75 e) lies **−9.0 kcal/mol** below the relaxed substrate triplet, with an electronic barrier
   of **≈5.8 kcal/mol** along the constrained C8···C18 coordinate. β-Scission of the original C5–C18 bond with carbonyl reformation
   (C18–O19 back to 1.22 Å) gives the ring-expanded 1,3-diradical **INT2** (radical centres C5 0.90 e and C7 0.79 e) **−15.2 kcal/mol**
   below INT1 and **barrierless** within the sampled window (every point on the C5–C18 coordinate 1.59–2.72 Å lies ≤ 0.2 kcal/mol above INT1).
   C5–C7 closure then forms the cyclopropane. Applying exactly these changes to the S graph gives a graph **isomorphic** to the supplied
   product with **19/19 heavy-atom bonds preserved** and only C5–C18 broken.
3. **Configuration.** **The *cis* product is predicted.** The T1/S0 crossing is reached from INT2 at essentially no cost (−23.3 kcal/mol for
   *cis*, −23.5 for *trans* vs the substrate triplet, i.e. 0.9 and 0.3 kcal/mol above the respective INT2 minima), so the C5–C7 bond is formed
   on the **closed-shell singlet** surface. There, at matched geometries, *cis* is lower by **6.2 kcal/mol** (broken-symmetry singlet, C5–C7 =
   2.35 Å) and **11.8 kcal/mol** (closed-shell singlet, 2.10 Å). Independently, ***cis*-P is 28.4 kcal/mol (electronic), 28.5 (Gibbs) and
   27.9 (def2-TZVP) more stable** than *trans*-P. Formation preference and product stability therefore agree on *cis*, but they are separate
   quantities: the closure step is what selects, the product energy only confirms.
4. **Reconciliation with contrary evidence.** On the **triplet** surface the differences are small and change sign with distance
   (*cis* lower by 1.94 kcal/mol at 2.35 Å, 0.44 at 2.10 Å, but *trans* lower by 1.39 at 1.90 Å), the *trans* crossing is marginally lower
   (0.21 kcal/mol), and at the precursor geometries the broken-symmetry singlet is 1.7 kcal/mol below the triplet for *cis* but 0.6 above it for
   *trans*. These are all few-kcal/mol triplet-surface/conformational effects on a bond that is not yet formed. They lose to the 6–12 kcal/mol
   singlet preference, and the closed-shell singlet closure started from the *trans* precursor at 2.35 Å **relaxes into the *cis* arrangement**
   (final dihedral +4°), i.e. the trans singlet closure is not even a stationary structure at that separation.

The overall transformation is an isomerisation (C16H18O3 → C16H18O3, no atoms gained or lost) that is slightly **endergonic**:
ΔE = +1.97, ΔH(298 K) = +2.72, ΔG(298 K) = +4.02 kcal/mol (def2-SVP; ΔE = +4.90 kcal/mol at def2-TZVP), consistent with a photochemical
step that stores the strain of the bicyclo[5.1.0]octane.

---

## 2. What was computed, and how

| item | value |
|---|---|
| software | ORCA 6.1.1 (all DFT); xTB 6.7.1 GFN2 (path finding only) |
| functional / dispersion | B3LYP / D4 |
| basis | def2-SVP (all geometries, frequencies, profiles); def2-TZVP single points |
| auxiliary / acceleration | def2/J with RIJCOSX |
| solvation | SMD, solvent = DMSO |
| charge / multiplicity | 0 / 1 unless stated; triplets 0 / 3; broken-symmetry singlets UKS with `FlipSpin 6, FinalMs 0` |
| temperature / pressure | 298.15 K / 1 atm (ORCA harmonic thermochemistry) |
| geometry convergence | `Opt` default (Tight), `TightSCF` |
| constrained scans | `%geom Constraints { B i j value C }`, zero-based indices, `C` = very tight |
| crossing search | `Opt SurfCrossOpt` with `%mecp Mult 1; brokenSym 1,1` |
| TD-DFT | B3LYP/def2-SVP, 6 triplet roots (`nroots 6, triplets true`) |
| atom namespace | S `mapped_smiles` ids 1–19 + 18 H; ORCA indices are 0-based, so constraint `B 7 17` = atoms 8 and 18 |

All quantum chemistry was run through managed jobs (`submit_native_job`); all parsing/derivation was run as a programmable analysis job
(`submit_analysis_program`, Python 3.11 + numpy) that reads only declared inputs. No shell interpreter was used for science, `data/` was
read-only, and no network was used.

### 2.1 Action sequence (chronological, native jobs)

| # | purpose | decks | representative job |
|---|---|---|---|
| 1 | S0/T1 minima of S and TXO, frequencies | `inp_s0_S`, `inp_t1_S`, `inp_s0_TXO`, `inp_t1_TXO` | `job_e8b9bc3276654a8388e0403ce5ae54cc` |
| 2 | products *cis*/*trans* minima + frequencies | `inp_p_cis`, `inp_p_trans` | `job_a7ed94a1fd5a4acbb8ff76072485245e` |
| 3 | vertical triplets (UKS at S0 geometry) and TD-DFT roots | `inp_uksT_vert_*`, `inp_tddft_*_trip` | `job_ceed53b426904f13a18d4d643d226301` |
| 4 | conformer search for INT1/INT2 precursors (RDKit ETKDG/MMFF, then DFT) | `inp_int1_T`, `inp_int2T_{cis,trans}{0..3}` | `job_ea697d32a5014e9ea250a0177cf8c04e` |
| 5 | C8–C18 addition profile, dual-constrained (C8–C18 and C3–C5) | `inp_pull_{2p10,2p40,2p70,3p00,3p40}` | `job_f04d3b51843a4c8c8d36e116c3b1768f` |
| 6 | C5–C18 β-scission profile | `inp_cleavfix_{2p00,2p43,2p72}` | `job_e3f018b247cd4b1ea2dc469e55671463` |
| 7 | C5–C7 closure on T1 (cis/trans × 2.35/2.10/1.90 Å) | `inp_closeT_{cis,trans}_*` | `job_733bbebccf584970be560a5aeb0a67d5` |
| 8 | C5–C7 closure on S0 (RKS) and BS singlet | `inp_closes_*`, `inp_bsc_*` | `job_c80bd050c87444e9aaaaa8551ddb7384` |
| 9 | T1/S0 MECP (cis, trans) | `inp_mecp_cis`, `inp_mecp_trans` | `job_839760277fbb43909c815acff8f78e61` |
| 10 | singlet/BS single points at the triplet precursor geometries | `inp_spS_int2*`, `inp_spBS_int2*` | `job_4b42682d78cc4212ad47a80c23e0acf5` |
| 11 | def2-TZVP single points (all stationary points) | `inp_tzvp_*`, `inp_tzvpvert_*` | `job_de58c8e31ccb4f90a2c08139be340bda` |
| 12 | GFN2 relaxed scans (path finding; see §7) | `inp_xtb_add_T`, `inp_xtb_cleav_T`, `inp_xtb_close_{cis,trans}_T` | `job_cab52f0e77b3489c82d568eb07171694` |

Analysis jobs: `job_73250564b75248379c071bc646160ec7` (all numbers, → `outputs/final_metrics.json`),
`job_eca2c7a38e1742cbb2134208feb3e6e5` (graph isomorphism, stereochemical descriptors, spin populations, vibrational check,
→ `outputs/execution_jobs/job_eca2c7a38e1742cbb2134208feb3e6e5/outputs/structural_checks.json`).

---

## 3. Result 1 — Access to the reactive state

**Total energies (hartree, B3LYP-D4/def2-SVP/SMD DMSO):**

| species | E | E(T1) − E(S0) |
|---|---|---|
| TXO S0 | −972.772171 | — |
| TXO T1 | −972.671729 | **63.03 kcal/mol = 2.733 eV** (adiabatic) |
| TXO, UKS triplet at the S0 geometry | −972.665501 | **66.94 kcal/mol = 2.902 eV** (vertical) |
| S S0 | −845.177930 | — |
| S T1 | −845.079833 | **61.56 kcal/mol = 2.669 eV** (adiabatic) |
| S, UKS triplet at the S0 geometry | −845.040799 | **86.05 kcal/mol = 3.731 eV** (vertical) |

**Vertical excitation energies from TD-DFT** (same geometries, same functional/basis/solvent, 6 triplet roots):

| | S1 | T1 |
|---|---|---|
| thioxanthone | 3.596 eV (345 nm) | **2.837 eV (437 nm)** |
| substrate S | 4.171 eV (297 nm) | **3.569 eV (347 nm)** |

Definitions used: *vertical* = energy difference at the fixed S0 equilibrium geometry, no relaxation, no ZPE; *adiabatic* = difference of the
separately optimised S0 and T1 minima, electronic only (ZPE-corrected values are given below).

**Interpretation.**

* The photon (3.139 eV) lies **below** both the TXO S1 (3.596 eV) and the substrate S1 (4.171 eV) computed here. Direct excitation of S is
  therefore excluded, and TXO is the only species that can absorb; the 395 nm absorption must come from the red tail of the TXO band. The
  0.46 eV overestimate of TXO's S1 is a known hybrid-functional error and is listed as an unresolved point.
* The photon energy (3.139 eV) is **above** the TXO T1 (2.837 eV) and **below** the substrate T1 (3.569 eV), so energy transfer from ³TXO* to S is
  uphill in the vertical approximation by **0.732 eV = 16.9 kcal/mol**.
* On relaxation the substrate triplet drops far more than the sensitizer: TXO T1 relaxation = 66.94 − 63.03 = **3.91 kcal/mol**
  (n,π*: spin 0.43 e on S, 0.45 e on O — the excitation is localised on the C=S/C=O chromophore), whereas S T1 relaxation =
  86.05 − 61.56 = **24.49 kcal/mol** (π,π* on the alkene: spin 1.00 e on C8, 0.41 e on C7, remainder on the phenyl ring). The adiabatic gaps
  are therefore nearly equal: 63.03 vs 61.56 kcal/mol, Δ = **−1.47 kcal/mol** (S above TXO), which becomes **+0.50 kcal/mol** with
  def2-TZVP single points (61.32 vs 61.82 kcal/mol), and **−2.14 kcal/mol** after harmonic ZPE correction of the SVP surfaces.
* Consequence: triplet–triplet energy transfer is thermodynamically feasible only if it is coupled to the substrate's own triplet relaxation
  coordinate — the "uphill" label applies to the vertical step, not to the relaxed pair. The calculation supports a *Type II* (endergonic,
  exergonic-back) sensitisation but does not by itself prove it; the alternative Type I (electron transfer) route was not computed.

**Why the alkene and not the ketone is the reactive chromophore of S:** the relaxed triplet localises 1.00 e on C8, the terminal CH2 of the
alkene. The ketone of S is a cyclopentanone whose triplet would be n,π* and, as the TXO case shows, would relax by only ~4 kcal/mol. The
28-electron count and the spin distribution both say the alkene is the lower triplet.

---

## 4. Result 2 — Bond formation, cleavage and ring expansion

### 4.1 The skeletal sequence, verified as a graph transformation

Applying to the supplied S graph

1. **form C8–C18** (alkene terminal carbon → ketone carbon),
2. **break C5–C18** (the original ring bond),
3. **form C5–C7** (cyclopropane closure),
4. reduce **C7=C8** (2 → 1) and **C18=O19** (2 → 1),

gives a graph that is **isomorphic to the supplied P_cis graph** (`graph_isomorphic_after_transformation: true`), with
**19 of 19 heavy-atom bonds preserved**, exactly one bond broken (C5–C18), two bonds formed (S-namespace C8–C18 and C5–C7), one bond-order
change that survives into the product (C7=C8, 2.0 → 1.0), and one bond-order change that is transient (C18=O19, 2.0 → 1.0 in the
intermediate, back to 2.0 in the product). The derived mapping (S → P) is
1→1, 2→2, 3→3, 4→4, 5→5, 6→19, 7→12, 8→11, 9→13, 10→14, 11→15, 12→16, 13→17, 14→18, 15→6, 16→7, 17→8, 18→9, 19→10.
This is a *verification* of the proposed bond changes, not an assumption: the isomorphism search was exhaustive over element- and
degree-compatible mappings, and an earlier version that omitted the C5–C7 closure failed the same assertion.

### 4.2 Energy ladder (kcal/mol, B3LYP-D4/def2-SVP/SMD DMSO, electronic)

Referenced to the relaxed substrate triplet (T1_S), with the S0 minimum as a second reference:

| state | ΔE vs T1_S | ΔE vs S0 |
|---|---|---|
| S0 (substrate minimum) | −61.56 | 0.00 |
| **T1_S** (substrate triplet) | 0.00 | +61.56 |
| **INT1** (bicyclic adduct diradical) | **−9.04** | +52.52 |
| **INT2** *cis* (ring-expanded diradical) | **−24.21** | +37.35 |
| **INT2** *trans* | −23.76 | +37.80 |
| **MECP** *cis* (T1/S0 crossing) | −23.28 | +38.28 |
| **MECP** *trans* | −23.49 | +38.07 |
| **P_cis** (product) | −59.59 | **+1.97** |
| **P_trans** | −31.22 | +30.34 |

### 4.3 C8–C18 addition (5-exo-trig)

Constrained triplet optimisations with **two** distance constraints (C8–C18 = *d* and C3–C5 = 1.52 Å, the latter added after the first
single-constraint scans drifted into an ester migration — see §7):

| C8–C18 / Å | ΔE vs T1_S |
|---|---|
| 3.00 | −2.26 |
| 2.70 | −2.21 |
| 2.40 | +1.96 |
| 2.10 | **+3.55** |

The highest point on the approach is +3.55 kcal/mol, i.e. an **activation energy of 5.81 kcal/mol relative to the separated end of the
profile (3.00 Å)** and 3.55 kcal/mol relative to the relaxed triplet. With INT1 at −9.04 kcal/mol the step is exergonic by 12.6 kcal/mol
from the barrier top and by 6.8 kcal/mol from the separated end of the coordinate. All other coordinates were fully relaxed at each
point, so these are constrained-coordinate energies, not variational transition states.

Why the adduct is a diradical rather than a closed-shell ketone: the Mulliken spin in INT1 is 0.83 e on O19 and 0.75 e on C7, with C8–C18
formed (1.54 Å) and C18–O19 lengthened to 1.34 Å. The new C–C bond is made at the expense of the C=O π bond — this is the "1,5-diradical"
of the route plan, though the spin sits on oxygen and C7 (an alkoxy/alkyl pair), not on two carbons.

### 4.4 β-Scission / ring expansion

| C5–C18 / Å | ΔE vs T1_S | ΔE vs INT1 |
|---|---|---|
| 1.59 (INT1) | −9.04 | 0.00 |
| 2.00 | −8.87 | **+0.17** |
| 2.43 | −19.83 | −10.79 |
| 2.72 | −23.23 | −14.19 |

The profile is monotonically downhill after the first point: the driving force from INT1 to INT2 is **−15.17 kcal/mol** and the largest
barrier on the scanned coordinate is **+0.17 kcal/mol**. The step is therefore effectively barrierless. It is also the step that makes the
reaction possible at all: the strain of the five-membered ring plus the alkoxy radical is relieved by opening to the eight-membered ring
C5–C6–C7–C8–C18–C17–C16–C15, and the carbonyl is restored (C18–O19 returns to 1.22 Å).

### 4.5 C5–C7 closure — and where the singlet surface takes over

| C5–C7 / Å | T1 *cis* | T1 *trans* | RKS singlet *cis* | RKS singlet *trans* | BS singlet *cis* | BS singlet *trans* |
|---|---|---|---|---|---|---|
| 2.52 / 2.55 (INT2 minima) | −24.21 | −23.76 | — | — | — | — |
| 2.35 | −21.41 | −19.46 | −27.95 | (−27.79, collapsed to *cis*) | **−29.40** | **−23.16** |
| 2.10 | −6.11 | −5.67 | **−36.91** | **−25.13** | −36.91 | — |
| 1.90 | +16.26 | +14.87 | −44.13 | — | — | — |

The **triplet** surface rises steeply as the radical centres approach: from −24.2 kcal/mol at 2.52 Å to +16.3 at 1.90 Å. The **singlet**
surfaces fall. The T1/S0 crossing, located directly with `SurfCrossOpt`, sits at **C5–C7 = 2.58 Å (*cis*)** and **2.54 Å (*trans*)**, at
−23.28 and −23.49 kcal/mol, with residual T1/S0 gaps of +0.029 and −0.029 kcal/mol. That is only 0.93 (*cis*) and 0.27 (*trans*) kcal/mol
above the corresponding INT2 minimum, so the crossing is thermally accessible and the C5–C7 bond is made **after** intersystem crossing, on
the singlet surface, not on the triplet.

Single-point checks at the triplet precursor geometries confirm the ordering: closed-shell singlet minus triplet = +6.84 kcal/mol (*cis*,
C5–C7 = 2.52 Å) and +20.68 (*trans*, 2.55 Å); broken-symmetry singlet minus triplet = −1.67 (*cis*) and +0.55 (*trans*). The *cis*
precursor already has the singlet slightly below the triplet at the geometry where the triplet is a minimum; the *trans* precursor does not.

---

## 5. Result 3 — cis versus trans

### 5.1 Definition of the local precursor and of the descriptor

The "local precursor" is the ring-expanded 1,3-diradical **INT2** in one of two conformers, differing only in the orientation of the
C5-ester and the C7-phenyl relative to the forming cyclopropane (C5, C6, C7):

| conformer | ester/ring/phenyl dihedral (C3–C5–C7–C9) | plane descriptor (ester, phenyl) | assignment |
|---|---|---|---|
| INT2 *cis*0 | −30.3° | −1.17, −1.12 Å | *cis* |
| INT2 *cis*2 | +173.6° | +0.98, −1.12 Å | *trans*-like |
| INT2 *trans*0 | −117.7° | −0.03, +1.21 Å | *trans* |
| supplied P_cis | **+1.7°** | +1.28, +1.23 Å | *cis* (calibration) |
| supplied P_trans | **+165.9°** | −1.32, +1.24 Å | *trans* (calibration) |

The descriptor (|dihedral| < 90° = *cis*; sign of the two out-of-plane distances equal = *cis*) reproduces both supplied candidates, so it is
calibrated, not assumed. Note that the second "cis" conformer generated by the conformer search (**cis2**, −24.73 kcal/mol, i.e. 0.5 kcal/mol
*below* cis0) is actually *trans*-like by the descriptor; it is reported but not used as a *cis* datum.

### 5.2 Matched differences at the same geometry and method

| comparison | geometry | ΔE(*cis*) − ΔE(*trans*) |
|---|---|---|
| triplet closure | C5–C7 = 2.35 Å | **−1.94** (*cis* lower) |
| triplet closure | 2.10 Å | −0.44 |
| triplet closure | 1.90 Å | +1.39 (*trans* lower) |
| **BS singlet closure** | **2.35 Å** | **−6.24** |
| **RKS singlet closure** | **2.10 Å** | **−11.78** |
| T1/S0 crossing | MECP | +0.21 (*trans* crossing lower) |
| INT2 precursor | minima | −0.45 (SVP) / **+0.50** (TZVP) |

Every number here is a difference of two calculations at the *same* constraint distance with the *same* method, each referenced to the same
T1_S zero, so no cancellation of method error between the two diastereomers is needed.

### 5.3 Prediction

**Formation preference: *cis*.** The bond that decides the configuration is formed on the singlet surface after the crossing, where the
*c*s arrangement is lower by **6.2 kcal/mol** (BS singlet, 2.35 Å) to **11.8 kcal/mol** (closed-shell singlet, 2.10 Å). The strongest single
piece of evidence is the behaviour of the closed-shell singlet constrained optimisation started from the *trans* precursor at 2.35 Å: it
converges to a geometry with dihedral +4°, i.e. it rotates into the *cis* manifold and lands at −27.79 kcal/mol, essentially the *cis* value
(−27.95). A *trans* singlet closure that does not survive its own geometry optimisation cannot be the origin of a *trans* product.

**Product stability: also *cis*, by a much larger margin.** ΔE(*cis* − *trans*) = **−28.36 kcal/mol**, ΔG(298 K) = **−28.49**, def2-TZVP ΔE =
**−27.93**. The magnitude difference (≈3–12 kcal/mol kinetic vs ≈28 kcal/mol thermodynamic) is the reason these two must be reported
separately: the thermodynamic preference would still predict *cis* even if the closure step were non-selective, so it cannot be used as
evidence for the mechanism. The kinetic preference is the mechanistic result; the thermodynamic one is a consistency check.

---

## 6. Result 4 — How the selectivity precursor connects to the skeletal pathway

The chain is: **photon → ³TXO* → ³S* (alkene-localised, spin on C8) → C8–C18 addition → INT1 (O19/C7 diradical) → β-scission →
INT2 (C5/C7 diradical, configuration already set by the precursor conformation) → T1/S0 crossing at C5–C7 ≈ 2.5 Å →
singlet C5–C7 closure → bicyclo[5.1.0]octane.**

Three pieces of computed evidence tie the selectivity to the pathway rather than treating it as a separate postulate:

1. **The configuration is carried by INT2, not by the crossing.** The two INT2 conformers differ by 0.45 kcal/mol at def2-SVP and 0.50 at
   def2-TZVP (sign changes with basis), and the two crossings differ by 0.21 kcal/mol. A precursor population that is essentially 1:1 cannot
   give a selective reaction unless the *subsequent* step discriminates — and it does, by 6–12 kcal/mol on the singlet surface. This is
   exactly the "matched activation" comparison the question asks for, and it is the only comparison in the whole set that is larger than the
   method uncertainty.
2. **The crossing is not a barrier.** The MECP lies 0.9 (*cis*) / 0.3 (*trans*) kcal/mol above the INT2 minimum, while closing to 2.10 Å on the
   triplet costs 18 kcal/mol. So the system crosses at large C5–C7 separation and closes afterwards. This is what makes the singlet-surface
   preference mechanistically relevant: had the closure occurred on the triplet, the small and sign-changing triplet differences would have
   predicted little or no selectivity (and, at 1.90 Å, the wrong one).
3. **The product connectivity closes the loop.** The graph isomorphism confirms that the singlet closure product with the C5–C7 bond is exactly
   the supplied bicyclic skeleton, so the state that carries the selectivity is the state that produces the observed connectivity. No
   alternative skeletal step (1,2-acyl migration, 1,5-H transfer) is needed to explain the connectivity, and none was found to be lower in
   energy on the scanned coordinates — though neither was explicitly computed (see §7).

**Contrary evidence that was reconciled rather than dropped:** the *trans* triplet closure is 1.4 kcal/mol lower at 1.90 Å, the *trans* MECP
is 0.2 kcal/mol lower, and the *trans* BS singlet is above the triplet at the precursor geometry (+0.55) whereas the *cis* one is below
(−1.67). Taken alone, these would suggest either no selectivity or a slight *trans* preference. They are all triplet-surface or
precursor-geometry effects of ≤2 kcal/mol, they change sign with the constraint distance, and none of them survives the switch to the
singlet surface where the bond is actually made.

---

## 7. Arithmetic, stoichiometry and provenance of each number

**Reaction stoichiometry.** S = C16H18O3 (16 C, 3 O, 18 H; 37 atoms with hydrogens), P_cis = P_trans = C16H18O3. The transformation is a
pure isomerisation: **no atom is added or removed**, so no atom-balance or stoichiometric correction enters any reaction energy, and every
intermediate (INT1, INT2) has the same 37 atoms. All relative energies are therefore literal differences of total energies.

**Definitions of the reported differences** (all kcal/mol unless stated; 1 hartree = 627.5094740631 kcal/mol):

```
ΔE(add)       = E(INT1) − E(T1_S)                     = −845.094238858274 − (−845.079833384732) = −9.0396
Ea(add)       = E(pull@2.10) − E(pull@3.00)           =  3.5479 − (−2.2601)                      =  5.8080
ΔE(β-scission)= E(INT2 cis0) − E(INT1)                = −845.118413719536 − (−845.094238858274) = −15.1700
Ea(β-scission)≤ max[E(cleav@2.00,2.43,2.72)] − E(INT1) = 0.1690
ΔE(INT2 cis)  = E(INT2 cis0) − E(T1_S)                = −24.2095
ΔE(INT2 trans)= E(INT2 trans0) − E(T1_S)              = −23.7563
E(MECP cis)   = −845.116924393169 − E(T1_S)           = −23.2750   (residual T1−S0 = +0.029)
E(MECP trans) = −845.117260821278 − E(T1_S)           = −23.4861   (residual T1−S0 = −0.029)
ΔΔE(BS, 2.35) = −29.4026 − (−23.1578)                 = −6.2448
ΔΔE(RKS,2.10) = −36.9093 − (−25.1275)                 = −11.7819
ΔE(products)  = E(P_cis) − E(P_trans)                 = −845.174788390399 − (−845.129588181774) = −28.3636
ΔE(reaction)  = E(P_cis) − E(S0_S)                    = −845.174788390399 − (−845.177930377853) = +1.9716
ΔH(reaction)  = H(P_cis) − H(S0_S)  (298.15 K)        = (−844.848570) − (−844.8529082)          = +2.7223
ΔG(reaction)  = G(P_cis) − G(S0_S)  (298.15 K)        = (−844.90900871) − (−844.91541665)        = +4.0210
```

(Thermal corrections: ZPE(S0) = 0.30636, ZPE(P_cis) = 0.30829 hartree, no imaginary frequencies in either.)

**eV ↔ kcal/mol.** 1 eV = 23.060548 kcal/mol. 3.139 eV × 23.060548 = 72.38 kcal/mol; 2.837 eV = 65.42; 3.569 eV = 82.30;
0.732 eV = 16.88. 395 nm ↔ 1239.841984/395 = 3.1388 eV.

**Where each class of number comes from.**

* Total energies: the last `FINAL SINGLE POINT ENERGY` of each ORCA output *after* the D4 correction block. For TD-DFT jobs this line is **not**
  the SCF total (it differs by ~0.074 Eh), so TD-DFT numbers are used **only** for the excitation energies printed in the `STATE n:` blocks,
  never as absolute references. The vertical UKS gaps are internally consistent: they use the same geometry, basis, CPCM/SMD and D4 terms for
  both states.
* Harmonic thermochemistry: the `THERMO` block at 298.15 K (`H`, `G`, `ZPE`) of the frequency jobs.
* Spin populations: `MULLIKEN ATOMIC CHARGES AND SPIN POPULATIONS`, parsed for all 37 atoms; `sum|spin|` = 3.02 (T1_S), 2.01 (T1_TXO),
  2.00 (INT1), 2.02 (INT2 cis0), consistent with triplet diradicals.
* Vibrations: negative modes were read from the `VIBRATIONAL FREQUENCIES` block. ORCA's "Total number of imaginary perturbations" counter
  reads **0 even when a mode is imaginary**, so that counter was not used. T1_S has one imaginary mode at **−265.43 cm⁻¹** (phenyl/C7–C9
  torsion); every other stationary point used has zero imaginary modes.
* Geometries: all archived in `outputs/geom/` (`*_opt.xyz`, `*_final.xyz`, `*_min.xyz`, `MECP_*.xyz`).

---

## 8. Failed and discarded attempts (retained, not hidden)

| job | failure | resolution |
|---|---|---|
| several `inp_tzvp_*` v1 | `DEF2-TZVP/J` not recognised → ORCA INPUT ERROR | replaced by `def2/J`, resubmitted; all TZVP jobs succeeded |
| `job_63686ec4603849e59c5461ab19729044`, `job_d570bcead20c4e548668310df405844e`, `job_fb6e04f2c2444b259e9a2946b9983b7a` | same v1 TZVP input error | superseded by the successful TZVP singles |
| `job_c02c842de2d84274982ec068393134be`, `job_c96ea9124cc84a49b94a8ab8eb0ebe7f` | `Print[P_REDORBPOPMO_L]` typo → INPUT ERROR | not needed; Mulliken spin from the SCF outputs sufficed |
| `job_39a1f638f49f46de8726dc148046f940` | structural check assertion: mapping length mismatch | iterative rewrite of the mapping search |
| `job_41ed71f4d1d444eaa5cde0f37c16c7d8` | `TypeError: keys must be str … not tuple` in JSON dump | keys made strings |
| `job_100cf71ed3994aba8d0aa0fd133b6bf7` | `KeyError: Undeclared input name` | all logs restaged as declared inputs |
| `job_cab52f0e77b3489c82d568eb07171694` (xTB addition scan), `inp_addfix_*` single-constraint B3LYP runs | **chemically invalid**: the ester carbon C3 migrated from C5 to C8 (C3–C5 broken, C3–C8 1.51 Å) and H26 transferred to O19 (O–H 1.7–1.9 Å) | discarded; addition rebuilt from Kabsch-aligned interpolation between T1_S and INT1 and re-optimised with **both** C8–C18 and C3–C5 constrained (`inp_pull_*`) |
| `job_45b42aa98e3c46d982abd36e4c24d54e` (xTB closure scan) | cancelled; same class of artefact | replaced by direct constrained DFT closure series |
| trans MECP | hit `MaxIter 100`; surfaces degenerate (residual −0.029 kcal/mol) but stationarity not certified | reported with the caveat; see below |

---

## 9. Limitations (also listed in `results.json → unresolved`)

1. **TXO S1 vs photon.** Computed S1 = 3.596 eV > 3.139 eV. The 395 nm absorption is assigned to the band tail; the computed S1 is likely
   0.2–0.4 eV too high. Direct substrate excitation remains excluded regardless (S1 = 4.171 eV).
2. **Uphill vertical TTET.** 0.73 eV (16.9 kcal/mol) vertical mismatch; only the relaxed-pair degeneracy (≤1.5 kcal/mol) makes transfer
   plausible. No TTET rate, no diffusion, no solvent reorganisation, no Type I (electron-transfer) alternative.
3. **T1_S is a saddle**, not a minimum (−265 cm⁻¹). All triplet references are to this point; the true T1 minimum is lower and was not
   located. This shifts every T1_S-referenced number by a common amount and does not affect any *difference* between diastereomers.
4. **trans MECP not converged** (100 cycles, residual −0.03 kcal/mol). cis MECP converged in 31 cycles.
5. **Single-reference DFT for the crossing.** Broken-symmetry UKS, no CASSCF/NEVPT2. Closed-shell singlet energies at stretched C5–C7 carry
   zwitterionic character and probably overestimate the cis/trans difference relative to the BS values (which is why both are reported:
   −11.8 vs −6.2 kcal/mol).
6. **No transition states.** Every activation energy is a constrained-coordinate energy difference; no frequency verifies a first-order
   saddle and no IRC connects a constrained point to a product.
7. **No 1,5-H transfer / 1,2-acyl migration** was computed as a competing pathway. The β-scission is barrierless and exergonic by 15 kcal/mol,
   so the skeletal route does not need them, but they are not excluded.
8. **One precursor conformer per diastereomer** on the triplet surface (plus cis2). The SVP/TZVP sign change of the INT2 cis–trans
   difference (0.45 vs 0.50 kcal/mol) shows the precursor conformers are degenerate; a fuller conformational search could move the
   triplet-surface numbers but not the 6–12 kcal/mol singlet preference.
9. **Harmonic thermochemistry at def2-SVP only**; the TZVP refinement is electronic. The Gibbs numbers for a flexible eight-membered ring carry
   the usual harmonic error.
10. **Two xTB scans discarded** for an ester-migration artefact; only DFT numbers are used in every conclusion.

---

## 10. Output files

| file | content |
|---|---|
| `report/results.json` | machine-readable models, states, 65 metrics, 9 claims, 56 evidence records, unresolved list |
| `report/report.md` | this document |
| `outputs/final_metrics.json` | all parsed energies, distances, spin checks, thermochemistry, convergence flags (from `job_73250564b75248379c071bc646160ec7`) |
| `outputs/execution_jobs/job_eca2c7a38e1742cbb2134208feb3e6e5/outputs/structural_checks.json` | graph isomorphism + atom mapping, cis/trans descriptors, spin populations, vibrational check |
| `outputs/geom/*.xyz` | every optimised/constrained geometry quoted here (`S0_S_opt`, `T1_S_opt`, `S0_TXO_opt`, `T1_TXO_opt`, `INT1T_final`, `INT2T_{cis0,cis2,trans0}_min`, `MECP_{cis,trans}`, `Pcis_opt`, `Ptrans_opt`, `pull_*`, `cleav_*`, `Tclose_*`, `Sclose_*`, `BSclose_*`) |
| `outputs/profiles.json` | T1/S0 and T1/BS gap profiles from the (later superseded) scan single points |
| `code/inp_*.inp` | every native ORCA input deck |
| `code/final_metrics.py`, `code/structural_checks.py` | the two analysis programs |
| `code/log_index.json` | tag → job id for all 54 parsed ORCA logs |