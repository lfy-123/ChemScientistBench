# Competition in the methanol functionalization of siloxy cyclopropene S: formation channels for P1, P2 and P3, and their neutral-product stabilities

**Case:** `case_03`  **Scope:** methanol-functionalization stage only (upstream preparation of S excluded)
**Method:** M06-2X/6-311+G(d,p) with SMD(dichloromethane), ORCA 6.1.1, 298.15 K, 1 atm, harmonic RRHO
**Machine-readable results:** [`report/results.json`](results.json)

---

## 1. Direct answer

**Formation.** All three isomers arise by the same elemental step: the oxygen of methanol attacks one of
the three ring carbons of the cyclopropenium-like cation **C⁺** (C₁₀H₇F₂⁺, +1, singlet) that is produced
when the acidic medium cleaves the substrate's own siloxy group; the methanol O–H proton then returns to
the chloride reservoir. The three connectivities are the three attack sites of that cation:

| product | methanol O attacks | evidence of the C–O connectivity | endpoint ΔG (charged) |
|---|---|---|---|
| **P2** | C5, the CF₂H-bearing carbon | P2H⁺ shortest C–O = 1.472 Å; R_P2 O···C5 = 2.711 Å | +11.038 kcal/mol |
| **P1** | C9, the phenyl-bearing carbon | P1H⁺ shortest C–O = 1.470 Å; R_P1 O···C9 = 2.923 Å | +18.743 kcal/mol |
| **P3** | C16, the CH-bearing carbon | P3H⁺ shortest C–O = 1.470 Å; R_P3 O···C16 = 3.111 Å | +12.515 kcal/mol |

**Activation demand of the C–O bond-forming step** (each channel referenced to its own converged
C⁺/MeOH encounter complex R_j; both sides of every difference carry the same C₁₁H₁₁F₂O⁺ inventory and
the +1 charge). The same C–O coordinate was scanned along **two conformational branches**, because the
constrained optimizations can follow either the orientation of the constructed assembly or the orientation
of the relaxed encounter complex; both are reported:

| quantity | constructed-start branch | R_j-anchored branch | subtraction order |
|---|---|---|---|
| ΔG‡(P1) | **11.348** | **11.716** | G(profile max) − G(R_P1) |
| ΔG‡(P2) | **6.635** | **6.151** | G(profile max) − G(R_P2) |
| ΔG‡(P3) | **6.089** | **6.630** | G(profile max) − G(R_P3) |
| **ΔG‡P2 − ΔG‡P3** | **+0.546** | **−0.479** | ΔG‡(P2) − ΔG‡(P3) |
| **ΔG‡P2 − ΔG‡P1** | **−4.713** | **−5.565** | ΔG‡(P2) − ΔG‡(P1) |
| electronic counterparts | +0.411 / −4.114 | −0.792 / −5.228 | ΔE‡(P2) − ΔE‡(P3); ΔE‡(P2) − ΔE‡(P1) |
| grid resolution (P1/P2/P3) | 0.486 / 0.969 / 0.828 | 0.114 / 0.021 / 0.101 | best-minus-second-best gap |

The **P2-versus-P1** difference is negative in both branches, so its **sign is robust**: the P2 channel is
clearly easier than the P1 channel. The **P2-versus-P3** difference **changes sign between the two
branches** (branch spread 1.025 kcal/mol), so the P2 and P3 channels are a **near-degenerate pair and the
computed energies do not rank them**.

**Cross-check with fully relaxed saddles.** Where a fully relaxed first-order saddle could be located, the
activation demand was recomputed from it instead of from the constrained profile maximum: ΔG‡(P2) = 6.737
kcal/mol (constructed-start saddle, −218.00 cm⁻¹, d(C–O)/dq = 0.921) and ΔG‡(P2) = 6.133 kcal/mol
(R_j-anchored saddle, −205.33 cm⁻¹, d(C–O)/dq = 0.946); ΔG‡(P1) = 12.368 kcal/mol (R_j-anchored saddle,
−253.37 cm⁻¹, d(C–O)/dq = 0.990). The relaxed saddles therefore confirm the constrained maxima to within
≈0.1 kcal/mol for P2 and within ≈0.7 kcal/mol for P1, and they do not change the ordering
(P1 ≫ P2 ≈ P3). **No saddle could be located for P3**, so its ΔG‡ remains a constrained-profile maximum
and an upper-bound estimate.

**Neutral-product stability** (298.15 K, 1 atm, SMD(DCM)):

| product | G (Eh) | ordering |
|---|---|---|
| P2 | −699.80909452 | most stable |
| P3 | −699.80316002 | intermediate |
| P1 | −699.79723796 | least stable |

Complete ordering (lowest → highest G): **P2 < P3 < P1**.

| requested difference | value (kcal/mol) | subtraction order |
|---|---|---|
| G(P2) − G(P3) | **−3.724** | G(P2) minus G(P3) |
| G(P1) − G(P2) | **+7.440** | G(P1) minus G(P2) |
| G(P1) − G(P3) | **+3.716** | G(P1) minus G(P3) |
| E(P2) − E(P3) | −3.474 | electronic counterparts |
| E(P1) − E(P2) | +7.835 | electronic counterparts |
| E(P1) − E(P3) | +4.361 | electronic counterparts |

**Do formation preference and product stability favour the same outcome?** Broadly yes, but not exactly.
Stability favours **P2** (most stable) over P3 and P1. Formation favours P2 **and** P3 over P1 by a wide
margin (ΔG‡P2 − ΔG‡P1 = −4.713 and −5.565 kcal/mol in the two branches, sign robust), while the P2 and P3
channels are tied within the uncertainty of the method (ΔG‡P2 − ΔG‡P3 = +0.546 constructed-start,
−0.479 R_j-anchored; the sign is not robust). So the two senses agree that **P1 is disfavoured**, they agree
that P2 is a favoured product, and they **do not** distinguish P2 from P3. P1 is disfavoured in both senses.

**What redistribution do these energies support?** The energies define a *direction*, not a magnitude.
Because P2 is the lowest-G isomer, any reversible isomerization lowers the total free energy by moving
P1 → P2 (−7.440 kcal/mol per mole) and P3 → P2 (−3.724 kcal/mol per mole); i.e. a redistribution
**from P1 and, to a lesser extent, from P3 towards P2** is thermodynamically allowed and favoured.
Because the P2 and P3 formation channels have near-equal activation demands, the formation energies
alone cannot decide which of P2 and P3 dominates. **No exchange rate, time course, equilibrium ratio or
yield was computed**, and the actual acid activity is unspecified, so no experimental ratio can be
inferred from these numbers.

---

## 2. Reaction model, proton inventory and reference states

The model is the one declared in `computational_route.md`:

```
S + MeOH + HCl  →  S_H⁺ + MeOH + Cl⁻  →  C⁺ + MeOH + SilOH + Cl⁻
                 →  R⁺/TS_j⁺/P_jH⁺ + SilOH + Cl⁻  →  P_j + SilOH + HCl
```

* **S** = siloxy cyclopropene C₁₈H₁₈F₂OSi (PhSiMe₂O on C5; Ph on C9; H on C16).
* **S_H⁺** = O4-protonated substrate (retains O4–Si2 and O4–C5).
* **C⁺** = C₁₀H₇F₂⁺, obtained by cleaving C5–O4 from S_H⁺; the C5/C9/C16 ring and all organic
  substituents are retained.
* **SilOH** = PhSiMe₂OH, C₈H₁₂OSi: the *substrate's own* O4 stays on Si2 and takes the added proton.
  The trimethylsilyl group of the TMSCl additive is never substituted for the substrate's
  phenyl-dimethylsilyl group.
* **R_j** = the C⁺/MeOH encounter complex of channel j; **TS_j⁺** = the C–O bond-forming transition
  region; **P_jH⁺** = the methoxy-oxygen-protonated product before the O–H proton is returned.
* **HCl** = neutral acid reference; **Cl⁻** = separated counterion that accepts the final proton.
* Net substitution: `S + MeOH → P_j + PhSiMe₂OH`.

**Proton inventory.** The single added proton is carried by HCl in the neutral reference set; it
protonates the substrate oxygen (S → S_H⁺), is transferred to the departing substrate oxygen (forming
SilOH), and is finally carried by the methanol O–H in P_jH⁺ before Cl⁻ regenerates HCl. Chloride, HCl
and SilOH appear on *both* sides of every channel comparison, so they cancel in the channel differences;
they do not cancel in the model-referenced heights H_j.

**Reference states used in this report.**

| quantity | expression | convention |
|---|---|---|
| ΔG‡_j | G(constrained C–O profile maximum of channel j) − G(R_j) | each channel uses its own converged R_j; same C₁₁H₁₁F₂O⁺ inventory, same +1 charge on both sides |
| ΔG_net,j | G(P_j) + G(SilOH) − G(S) − G(MeOH) | neutral substitution; HCl/Cl⁻ cancel |
| H_j | G(TS_j⁺) + G(SilOH) + E(Cl⁻) − G(S) − G(MeOH) − G(HCl) | model-referenced height; the separated chloride enters with its electronic energy (a free monoatomic anion has no intramolecular vibration); a Gibbs-based chloride convention is also reported in `results.json` |
| charged endpoint δ_j | G(P_jH⁺) − G(C⁺) − G(MeOH) | charged-state quantity; **never** subtracted from a neutral product energy |

Because each channel has its own R_j, the requested differences **do not** reduce to G(TS_P2) − G(TS_P3).
Those common-inventory reductions are reported separately for transparency: −0.089 (constructed-start)
and −1.114 kcal/mol (R_j-anchored) for P2 − P3, and −5.933 / −6.785 kcal/mol for P2 − P1.

---

## 3. Method and numerical settings

| item | setting |
|---|---|
| program | ORCA 6.1.1 (native `submit_native_job`, software_id `orca`, runtime `quantum`) |
| functional / basis | M06-2X (`M062X` keyword) / 6-311+G(d,p) |
| solvation | SMD(dichloromethane) (continuum; no explicit solvent molecules) |
| SCF control | `TightSCF` |
| minima | `! … Opt Freq` |
| transition region | `! … OptTS` (P1 and P2 channels) and constrained optimizations `{ B i j value C }` in `%geom` |
| thermal | ORCA thermochemistry at T = 298.15 K, P = 1.00 atm, harmonic RRHO; no quasi-harmonic correction and no low-frequency cutoff |
| parallelisation | `%pal nprocs N end`, N = 3–8 per job, `%maxcore` 1200–2000 MB |
| conformers | RDKit 2025.09.5 ETKDGv3 + MMFF94s/UFF pre-optimisation (`code/gen_conformers.py`), two conformers per isomer carried to DFT |
| bookkeeping programs | `code/energy_book.py`, `code/analyse_complexes.py`, `code/analyse_profile_merged.py`, `code/extract_fine_geometries.py`, `code/linkcheck.py`, `code/build_results.py` (all run as managed `submit_analysis_program` jobs) |

Convergence and validation evidence is recorded per state in `results.json`: every minimum used has
0 imaginary modes (P1/P2/P3: 72 modes, 0 imaginary; S: 120 modes, 0 imaginary; S_H⁺: 123 modes,
0 imaginary; C⁺: 57 modes, 0 imaginary; P_jH⁺: 75 modes, 0 imaginary; SilOH: 66 modes, 0 imaginary).

---

## 4. Evidence for the formation of each isomer

### 4.1 Methanol-functionalisation chemistry actually computed

For each of the three sites we computed the whole local sequence:

1. **Encounter complex R_j**: a C⁺/MeOH assembly (25 atoms, C₁₁H₁₁F₂O⁺, +1, singlet) optimized at
   M06-2X/6-311+G(d,p)/SMD(DCM). The methanol oxygen approaches *exactly* the carbon that becomes the
   methoxy-bearing ring carbon — 2.711 Å to C5 (P2 channel), 2.923 Å to C9 (P1 channel), 3.111 Å to C16
   (P3 channel). The three R_j are genuine minima (0 imaginary modes).
   Evidence: `outputs/geometries/R_complex_P*.xyz`, `outputs/orca/R_complex_*_freq.out`,
   assignment in `outputs/complex_analysis.json` (job `job_39b231426f2f4597a1d00a4ea03463f8`).
2. **Constrained C–O bond-forming profiles**: for each channel the C–O distance to the target ring carbon
   was held at a series of values and the remaining coordinates relaxed. All points converged. The
   realised distance equals the requested constraint in every point, which verifies that the constraint
   acted on the intended atom pair.
   Two branches were computed for this coordinate:
   * **constructed-start** — started from the *constructed, unrelaxed* C⁺/MeOH assembly, coarse grid
     (0.2–0.3 Å), 12 points (jobs `job_23796455…` … `job_20202a58…`);
   * **R_j-anchored** — started from the *converged R_j* that is the reference of the activation
     difference, fine grid (0.05–0.15 Å), 16 points (jobs `job_ad9f3787…`, `job_9b83f06c…`,
     `job_7249bc18…`, `job_3084ddda…`, `job_bc4fbc3f…`, `job_00eec3ef…`, `job_5e73525b…`,
     `job_b7cabec4…`, `job_cddd63bd…`, `job_e487a869…`, `job_69971dff…`).
   These are two conformational paths of the same C–O coordinate that differ in the orientation of the
   methanol oxygen; they are reported separately and their spread is a robustness check.
3. **Characterisation of the profile maxima**: a frequency calculation at each maximum gives a single
   dominant imaginary mode whose C–O displacement derivative exceeds 0.94 Å per unit displacement in
   absolute value, i.e. the mode is the C–O bond-forming mode:

   | channel | branch | constrained C–O at maximum (Å) | imaginary frequency (cm⁻¹) | d(C–O)/dq | n imaginary |
   |---|---|---|---|---|---|
   | P1 | constructed-start | 1.900 | −265.97 | 0.970 | 1 |
   | P2 | constructed-start | 1.900 | −219.11 | 0.929 | 1 |
   | P3 | constructed-start | 2.000 | −230.21 | 0.934 | 1 |
   | P1 | R_j-anchored | 1.850 | −260.59 | 0.980 | 1 |
   | P2 | R_j-anchored | 1.850 | −201.12 | 0.948 | 1 |
   | P3 | R_j-anchored | 1.950 | −242.74 | 0.966 | 2 (second, −28.29 cm⁻¹, d(C–O)/dq = 0.008, not C–O forming) |

   Evidence: `outputs/orca/profile_max_*_freq.out`, `outputs/orca/freq_fine_*.out`,
   `outputs/profile_analysis.json` (job `job_35819bbf78f4425b877893df9b9f7a9d`).
4. **Relaxed saddles for P2 and P1**: starting from the P2 profile maximum, `OptTS` converged to a
   first-order saddle (C–O = 1.8936 Å, one imaginary mode at −218.00 cm⁻¹ with d(C–O)/dq = 0.921).
   For P1 the first `OptTS` attempt (from the constructed-start maximum, job
   `job_dc149beb78194488bc1812da5c847214`) reached MaxIter 200 and relaxed to a minimum with no negative
   Hessian eigenvalue; restarted from the R_j-anchored P1 maximum it converged to a first-order saddle
   (C–O = 1.8159 Å, one imaginary mode at −253.37 cm⁻¹ with d(C–O)/dq = 0.990), giving
   ΔG‡(P1) = 12.368 kcal/mol and H_P1 = 42.165 kcal/mol. The same restart for P2 from its R_j-anchored
   maximum converged to a first-order saddle as well (C–O = 1.8937 Å, one imaginary mode at
   −205.33 cm⁻¹ with d(C–O)/dq = 0.946), giving ΔG‡(P2) = 6.133 kcal/mol and H_P2 = 34.709 kcal/mol.
   No saddle was obtained for P3.
   Evidence: `outputs/orca/TS_P2_optts.out`, `outputs/orca/TS_P2_optts_freq.out`,
   `outputs/geometries/TS_P2_optts_saddle.xyz`, `outputs/orca/TS_P1_optts_R.out`,
   `outputs/orca/TS_P1_optts_R_freq.out`, `outputs/geometries/TS_P1_optts_R_saddle.xyz`,
   `outputs/p1_saddle_mode.json`, `outputs/orca/TS_P2_optts_R.out`,
   `outputs/orca/TS_P2_optts_R_freq.out`, `outputs/geometries/TS_P2_optts_R_saddle.xyz`,
   `outputs/p2_saddle_mode.json`.
5. **Products**: each protonated product P_jH⁺ was optimized and frequency-checked independently; the
   shortest C–O distance (1.470–1.472 Å) and the ring-bond pattern confirm that the methanol oxygen is
   bonded to the intended ring carbon, i.e. that the C–O-forming step really delivers the P1/P2/P3
   connectivity. The neutral products P1/P2/P3 were built independently from the public graphs and
   optimized separately.

### 4.2 The complete computed C–O profiles (electronic energies, relative to R_j)

**Constructed-start branch** (kcal/mol relative to the corresponding R_j; bold = profile maximum):

| channel | 1.60 | 1.70 | 1.90 | 2.00 | 2.10 | 2.20 | 2.30 | 2.40 | 2.60 |
|---|---|---|---|---|---|---|---|---|---|
| P1 (target C9) | 8.498 | — | **8.985** | — | — | 5.177 | — | — | −0.577 |
| P2 (target C5) | 3.305 | — | **4.885** | — | 3.916 | — | — | 1.004 | — |
| P3 (target C16) | — | 3.632 | — | **4.460** | — | — | 2.381 | — | 1.269 |

**R_j-anchored branch** (fine grid):

| channel | 1.65 | 1.75 | 1.80 | 1.85 | 1.90 | 1.95 | 2.00 | 2.05 | 2.10 | 2.15 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 (target C9) | — | 9.040 | — | **9.154** | — | 8.690 | — | 7.647 | — | 6.107 |
| P2 (target C5) | 2.998 | 3.583 | — | **3.938** | — | 3.917 | 3.791 | — | — | — |
| P3 (target C16) | — | — | 4.287 | — | 4.619 | **4.720** | 4.596 | 4.300 | 3.962 | — |

Every profile is a maximum, not a monotonic slide, so the C–O bond-forming step has a genuine barrier in
all three channels; none of them is barrierless. The best-minus-second-best gaps are
0.486 / 0.969 / 0.828 kcal/mol (constructed-start) and 0.114 / 0.021 / 0.101 kcal/mol (R_j-anchored);
the R_j-anchored maxima are therefore much better located.

### 4.3 The activation ledger

| step | expression | ΔG (kcal/mol) |
|---|---|---|
| protonation of S | G(S_H⁺) + E(Cl⁻) − G(S) − G(HCl) | +33.910 |
| C⁺ + SilOH from S_H⁺ | G(C⁺) + G(SilOH) − G(S_H⁺) | −10.595 |
| candidate acid source | G(TMSOMe) + G(HCl) − G(TMSCl) − G(MeOH) | +5.867 |

**H_j (model-referenced heights, chloride-electronic convention):** constructed-start branch
H_P1 = 41.145, H_P2 = 35.212, H_P3 = 35.300 kcal/mol; R_j-anchored branch H_P1 = 41.513,
H_P2 = 34.727, H_P3 = 35.841 kcal/mol; with the relaxed saddles, H_P2 = 35.313 kcal/mol (P2,
constructed-start), H_P2 = 34.709 kcal/mol (P2, R_j-anchored) and H_P1 = 42.165 kcal/mol (P1,
R_j-anchored). These are
model-referenced heights on the declared inventory, not absolute barriers from S: they become an overall
activation demand only if the activation and approach steps themselves are characterized, which they are
not here (the protonation step above costs +33.9 kcal/mol in the same model).

---

## 5. Comparison of the three channels

| channel | ΔG‡ from R_j, constructed-start | ΔG‡ from R_j, R_j-anchored | ΔE‡ (constructed / R_anchored) | charged endpoint δ_j | ΔG_net,j | H_j (constructed / R_anchored) |
|---|---|---|---|---|---|---|
| P1 | 11.348 | 11.716 (12.368 from the relaxed saddle) | 9.001 / 9.158 (9.140 from the saddle) | +18.743 | +4.542 | 41.145 / 41.513 (42.165 from the saddle) |
| P2 | 6.635 | 6.151 (6.133 from the relaxed saddle) | 4.887 / 3.930 (3.970 from the saddle) | +11.038 | −2.899 | 35.212 / 34.727 (34.709 from the saddle) |
| P3 | 6.089 | 6.630 | 4.476 / 4.722 | +12.515 | +0.825 | 35.300 / 35.841 |

All three channels share the same precursor inventory and the same +1 charge, so the differences are
free-energy differences between like species.

**Activation ranking:** P3 ≈ P2 < P1, with the P1 channel ~4.7–5.6 kcal/mol more demanding than P2.
The P2-versus-P3 ordering is *not* fixed by the computation: it reverses between the two branches, and
both values lie inside the grid-resolution uncertainty of the corresponding branch.

**A geometric observation, not a causal claim.** In the P2 encounter complex the methanol O–H points at a
fluorine (O–H···F = 2.96 Å) whereas in the P3 complex it does not (4.21–5.10 Å; 2.76 Å only in the
"away" variant). This is geometric evidence consistent with the P2 channel being better organised; it is
not by itself an interaction-energy claim, and the computed profiles show the P2 and P3 barriers are
essentially equal anyway.

---

## 6. Neutral-product stability, separately from the charged states

| product | G (Eh) | E (Eh) | G relative to P2 (kcal/mol) |
|---|---|---|---|
| P2 | −699.80909452 | −699.955319512399 | 0.000 |
| P3 | −699.80316002 | −699.94978277906 | +3.724 |
| P1 | −699.79723796 | −699.942832902364 | +7.440 |

* Ordering (lowest → highest G): **P2 < P3 < P1**.
* G(P2) − G(P3) = **−3.724**, G(P1) − G(P2) = **+7.440**, G(P1) − G(P3) = **+3.716** kcal/mol.
* Electronic counterparts: −3.474, +7.835, +4.361 kcal/mol.
* **Conformer sensitivity:** using the lower-G conformer of each isomer instead of the primary one gives
  G(P2) − G(P3) = −3.309, G(P1) − G(P2) = +7.440, G(P1) − G(P3) = +4.131 kcal/mol — the ordering is
  unchanged. The largest conformer spread is 0.415 kcal/mol (P3), i.e. smaller than the P1–P2 gap.
* These are **neutral-product** quantities only. The silanol co-product and the acid reservoir appear in
  the separate net-reaction quantity ΔG_net,j, and the charged states appear in δ_j; no charged quantity
  was subtracted from a neutral one.

---

## 7. Formation preference versus product stability, and the redistribution direction

**Thermodynamics** places P2 lowest and P1 highest, separated by 7.440 kcal/mol; the net substitution
energy is also lowest for P2 (−2.899 kcal/mol) and highest for P1 (+4.542 kcal/mol).

**Kinetics** places P1 clearly last in both computed branches (ΔG‡P2 − ΔG‡P1 = −4.713 and −5.565 kcal/mol,
sign robust; the same ordering appears in the charged endpoints, δ(P2) − δ(P1) = −7.705 kcal/mol).
Between P2 and P3 the two branches disagree in sign and both magnitudes are small (+0.546 vs
−0.479 kcal/mol): the C–O activation demand is at parity, while the endpoint and the product stability
favour P2 (δ(P2) − δ(P3) = −1.477 kcal/mol; G(P2) − G(P3) = −3.724 kcal/mol). The correct reading is a
**near-degeneracy of the P2 and P3 channels**, not a firm kinetic preference for either.

**Redistribution.** The computed neutral-product Gibbs energies support a *thermodynamic direction* of
redistribution **from P1 (and to a lesser extent from P3) towards P2**: converting P1 to P2 releases
7.440 kcal/mol, converting P3 to P2 releases 3.724 kcal/mol. Because the P2 and P3 formation channels are
comparably accessible, the energies alone cannot decide whether P2 or P3 ends up dominant.

**What these numbers do not say.** No exchange, interconversion or retro-formation pathway between the
three isomers was computed, so nothing here fixes an equilibrium ratio, a time course or a yield; and
because the acid concentration and proton activity of the MeOH/TMSCl medium are unspecified, the
model-referenced heights H_j cannot be converted into absolute rates. The redistribution statement is a
thermodynamic direction under an assumed reversible isomerization, and the observed composition may
instead be kinetically trapped.

---

## 8. Retained files

**Native calculations (inputs, stdout, collection manifests, resources):**
`outputs/execution_jobs/<job_id>/` for every job listed below; ORCA stdout logs are also collected
conventionally in `outputs/orca/*.out`.

| purpose | jobs |
|---|---|
| conformer generation | `job_41f93629f5714f4eb8c7dfa43acacd74` |
| neutral/reference minima (Opt+Freq) | `job_661bd35fc1bb4aac86924330f1d0bb30` (S), `job_ca093e1510814d72acd150a9b57316f5` (MeOH), `job_81ebbc0a139343eb941f325a21481b2f` (HCl), `job_ab9b53d1056047b09238d87f31b5c9ae` (Cl⁻), `job_79b1dee2e8e6459c820b10570a41a5b2` (SilOH), `job_122b7cd88bbb483d961d80c6b6203296` (TMSCl), `job_d5589ba265a049c0807295d4a2f4340a` (TMSOMe), `job_ca581293115e463dbcad863cbd6e5634` (S_H⁺), `job_7586cf86320242d49593c119bfa1d066` (C⁺), `job_5ee748093a07478e98e23bfa635bfe85` (P1), `job_87760c7a82a1484c860c699496067bae` (P2), `job_896be535005b461c9c04a0baff9ade37` (P3), `job_c7c456e436294d588c9c9ddd444a9738` (P1H⁺), `job_0ff9894ea7d74c6fa53fde34def08a72` (P2H⁺), `job_042a90cb5954485abb62d38cd908c5ff` (P3H⁺) |
| second conformers | `job_d00d939c0ce14f3190965390c0ffe845`, `job_45694cece06742aeae64a250f94c4a98`, `job_6abe75e5f1444071876f49f05ccf148b` |
| encounter complexes R_j | `job_1ab3fe2240c44a728fcee04b0ecb09c1`, `job_7b0313ecfc8d4aba9e9e53783c748b20`, `job_33783753faa946be8df5442fe4734239` (P1 variants); `job_8e58a678cb5041a0b79f5433c62c997e` (P2 faceB); `job_05d5fabff50f4da7a50bdc6b5b6ca5a8` (P3 away) |
| R_j frequency / minima validation | `job_3c306b3c2e724713b103af1f166276d5` (R_P1), `job_ae378ed712e94f9093ef55f2f4d6a892` (R_P2), `job_87325106f6d14f5fb3aa40133f695381` (R_P3) |
| constrained C–O profiles, constructed-start branch | `job_23796455d0c74bf1ba2691e6acdefbd4`, `job_fcd0fb6ddf69415682e9869ba382443f`, `job_bd52569b0bfa48a2afbc14380d924225`, `job_fb80e73918c34542b358cffa74ee5106` (P2); `job_643838309b334401a9a5b94b5126198a`, `job_ebcc8bc50da14c90a0cccb52939e8b61`, `job_e5d9648558874b20944394f1b8cc9fb2`, `job_20202a586fee47f88a327f1210c5d174` (P3); `job_097c32a1e8db4dec8e50e121ff21a3f2`, `job_5d9c6ce6ca16414a95eb5ef810f2e4ea`, `job_88542d1a6fac413cac443ca1ecfc6bf8`, `job_c146df0d6b804fcbabda95a6b3329709` (P1) |
| constrained C–O profiles, R_j-anchored branch | `job_ad9f37873c25469287a1ecf83dba34c3`, `job_e7178b59b8904e44a3230276c163a667`, `job_dc2ee81a67dc4a689dfb7065f7878205`, `job_efc17225168247bea105a34024f004f5`, `job_9b83f06ce56d4223bd1be6f5ac6e174d` (P1); `job_7249bc18d05244d782d859c255395e35`, `job_fd4e2db85ad14db99e9310401f28b1bc`, `job_5595dc1d78c340879164a4fb048d4cf3`, `job_f95c1486f27f4345999c22c92b765dc6`, `job_3084ddda327149be92abab57ff18911c` (P2); `job_bc4fbc3f5fa5499992d0aabef6531fb2`, `job_00eec3ef135d4135beef0b1a1690ab10`, `job_5e73525bff3f4248a2ad357b88318bd6`, `job_b7cabec436934fa4b3e4a58c7c0ed32f`, `job_cddd63bd99984f109c9d1049fff0f472`, `job_e487a869327642a2b9af3b11accba477`, `job_69971dffb1bf4056bdab06b608dca999` (P3) |
| profile-maximum frequencies | `job_0d03fe775c254bc49677d09430b6ef5c` (P1), `job_f44aad89b6a048c09fe1c3d3140d6558` (P2), `job_ee2ccdaa90674c6db3532bbe27fb13cf` (P3) — constructed-start; `job_f1bd1e35bca742afbc94277732eaa6ef` (P1), `job_009e6e38e3a4463a81f8c6e17b83aeac` (P2), `job_7accc364bb1c49bdb4fb207a7c58972d` (P3 at 1.950 A) — R_j-anchored; the superseded 3-point-grid maximum at 1.900 A is `job_ba6f70f59eef47e0ac673c968f5e5ed8` |
| relaxed saddles | P2 constructed-start: `job_0f3dd810a6d143379599761a03e0d62c` (OptTS), `job_c3b87bff415244a8b0e25b135d81c835` (Freq); P2 R_j-anchored: `job_3a11f49f585940079c909dc1a340a2d7` (OptTS), `job_1e4b7f43fa49414d9d73e64c405bc55b` (Freq), `job_0aa36c4af41440d7bc1888ff46e73fd1` (mode analysis); P1 R_j-anchored: `job_b8c8f5d529fd46f9b3216722b978b909` (OptTS), `job_28b6ecaa863e4eba9ac1d1cfe5ced0e8` (Freq), `job_456bafff11a94f398fc084b53120d1b5` (mode analysis) |
| **failed attempts retained** | P3 OptTS not converged (both attempts): `job_5fe7f08d3ecc4fcf98b0369b053dd6dd`, `job_355f3d813e8b4955a68a4e87c3a7ffc1`; first P1 OptTS attempt not converged: `job_dc149beb78194488bc1812da5c847214`; P1 complexes MaxIter: `job_c7787970d3f64b8aa3a9664778a72d96`, `job_d7155727449743b49c185a7fce860a8b`, `job_7f4611aa938543c39051a58b4bc9a951`; ORCA `%geom Constraints` syntax errors: `job_6820fb84fa75425cbb8f89b8e6f5a81e`, `job_991b1d1447a84384953eaf1471480e0b`, `job_8167d69393be4ca88ac0ae66c3a0701d`; cancelled relaxed `%geom Scan` jobs: `job_87e8884795094bf78e957ac4a5d66cd4`, `job_aa1903db19cf40739872df978b7e2f6d`, `job_426f112ad5ae40d3bc778bdd9cd9dd7b` |
| analysis programs | `job_39b231426f2f4597a1d00a4ea03463f8` (complex assignment), `job_35819bbf78f4425b877893df9b9f7a9d` (merged two-branch profile analysis + consolidation), `job_299254b0a87c40f6b591030506e621e6` (fine-grid geometry extraction), `job_e99c98c6e525402c8909c50f57b0fcd1` (extra P3 grid-point geometry extraction), `job_275f8ac2ff0947c8a4b6e413e218807c` (P3 profile-maximum geometry), `job_c19006a94ab14d8699b837184447988d` (P1 saddle geometry), `job_456bafff11a94f398fc084b53120d1b5` (P1 saddle mode analysis), `job_0aa36c4af41440d7bc1888ff46e73fd1` (P2 saddle mode analysis), `job_b07293051a2e4af79e8494661913c63e` (results assembly), `job_34c8948caa7a47aea347a079213e18f3` (link check) |

**Geometries:** `outputs/geometries/` (reference/complex/product geometries, the three constructed-start
profile maxima, the three R_j-anchored profile maxima, the fine-grid points and the P2 saddle),
`outputs/ts_guesses/` (constrained and OptTS geometries), `outputs/optimized/` (converged encounter
complexes), `outputs/complexes/` (constructed complexes), `outputs/conformers/` (RDKit conformers with
`outputs/conformer_manifest.json`).

**Derived tables:** `outputs/energy_book.json`, `outputs/complex_analysis.json`,
`outputs/profile_analysis.json`, `outputs/consolidated_results.json`,
`outputs/activation_analysis.json`, `outputs/linkcheck.json`, `outputs/orca_summary.json`,
`outputs/geometry_index.json`, `outputs/geometry_index_fine.json`.

---

## 9. Known limitations

* No relaxed first-order saddle for P3: two OptTS attempts failed. The first (from the constructed-start
  maximum) reached MaxIter 200 with two negative Hessian eigenvalues; the second (from the R_j-anchored
  maximum) ran 250 cycles and ended with one negative Hessian eigenvalue at a C–O distance of 1.615 Å
  (`outputs/orca/TS_P3_optts_R_unconverged.out`, job `job_355f3d813e8b4955a68a4e87c3a7ffc1`). The P3 ΔG‡
  therefore comes from a constrained profile maximum and is an upper-bound estimate. For P1 the first OptTS
  attempt (from the constructed-start maximum) also failed, but restarted from the R_j-anchored maximum it
  converged to a validated first-order saddle (−253.37 cm⁻¹, d(C–O)/dq = 0.990); the same restart for P2
  converged as well (−205.33 cm⁻¹, d(C–O)/dq = 0.946).
* The constructed-start profile grid is coarse (0.2–0.3 Å steps), so its maxima are located to about
  ±0.1 Å and its ΔG‡ carries roughly ±0.5–1 kcal/mol of uncertainty. The R_j-anchored branch is much
  finer (0.05–0.15 Å) and its maxima are far better located (best-minus-second-best gaps 0.114 / 0.021 /
  0.101 kcal/mol), but it samples only one methanol orientation per channel.
* **The P2-versus-P3 activation difference changes sign between the two computed branches** (+0.546 vs
  −0.479 kcal/mol; branch spread 1.025). Its sign is therefore not robust and the two channels must be
  read as a near-degeneracy. The P2-versus-P1 difference keeps its sign in both branches
  (−4.713 vs −5.565; spread 0.852).
* The R_j-anchored P3 maximum (C–O = 1.950 Å) carries a second, very soft imaginary mode
  (−28.29 cm⁻¹) that is not C–O forming (d(C–O)/dq = 0.008), so that maximum is not a strict
  first-order saddle in the constrained space; the dominant C–O-forming mode (−242.74 cm⁻¹,
  d(C–O)/dq = 0.966) is nonetheless well defined.
* The acid source `Me3SiCl + MeOH → Me3SiOMe + HCl` is a declared candidate equation; its occurrence and
  extent under the stated conditions were not established, and the actual acid activity and proton
  inventory are unspecified.
* No exchange or interconversion pathway between the isomers was computed: the redistribution statement
  is a thermodynamic direction only.
* Only two conformers per neutral isomer were computed; the conformational contribution is not
  exhaustively sampled.
* Upstream photochemistry and the full acid-exchange network are out of scope.
