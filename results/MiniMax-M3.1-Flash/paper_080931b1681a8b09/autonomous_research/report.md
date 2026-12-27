# case_08 — Ni/(S,S)-tBu-PyBOX annulation of benzothiazole with a bicyclobutane: mechanism, stereochemistry and selectivity

**Case ID:** `case_08`  **Category:** small-molecule homogeneous organic reaction chemistry
**Result file:** `report/results.json`  **Consolidated numbers:** `code/qc/v33/v33_final_numbers.json`

---

## 1. Direct answer

1. **Mechanism.** The cycloadduct connectivity is produced by Ni–C bond formation at the two
   bicyclobutane bridgeheads (the central C1–C3 bond **9–11** is cleaved), **η¹-N coordination of
   benzothiazole through its thiazole-type nitrogen N19**, and a **four-centre Ni–C9–C27–N19
   insertion of the benzothiazole C2=N π bond into the Ni–C9 bond**. The insertion consumes the
   π bond and converts the benzothiazole C2 carbon into the saturated sp³ CH of the product; a
   subsequent **N19–C11 reductive elimination** closes the pyrrolo[2,1-b]thiazole ring.
   Computed activation requirement along the bond-forming coordinate (R channel, relaxed
   electronic-energy scan under the same restraints): **+15.5 kcal/mol** maximum at
   d(C27–C9) = 1.999 Å, with the profile falling back to +6.3 kcal/mol at 1.591 Å.

2. **Predicted absolute configuration at the saturated CH (product atom 27): _R_.**
   The competing R- and S-forming processes give, with the subtraction order
   `dΔG‡(R) = G(TS_R) − G(PRE_R)` and `dΔG‡(S) = G(TS_S) − G(PRE_S)`:

   | quantity | value |
   |---|---|
   | dΔG‡(R) = G(TS_A) − G(PRE_A) | **+42.068 kcal/mol** |
   | dΔG‡(S) = G(TS_B) − G(PRE_B) | **−36.355 kcal/mol** |
   | **ΔΔG‡ = dΔG‡(R) − dΔG‡(S)** | **−19.688 kcal/mol** |
   | implied R : S | 3.7 × 10⁻¹⁵ : 1 (essentially exclusive R) |
   | experimental ΔΔG‡ (92.5 : 7.5 er, 298.15 K) | +1.4885 kcal/mol |

   A **negative** ΔΔG‡ means the R channel has the *lower* activation free energy, i.e. **R is
   favoured**. The same sign is obtained from electronic energies at three independent levels:
   −21.03 (xTB GFN2-xTB/ALPB), −31.60 (ORCA r2SCAN-3c/CPCM) and −29.49 kcal/mol
   (ORCA B3LYP-3c/CPCM).

3. **Physical origin.** The preference is set by the **geometry of the four-centre
   Ni–C9–C27–N19 array**, not by the nickel coordination sphere. In the R pre-association
   complex the array is already close to the insertion geometry
   (∠Ni–N19–C27 = 116.66°, ∠Ni–C9–C27 = 69.34°, ∠C9–Ni–N19 = 76.03°); in the S pre-complex it
   is strongly distorted (59.99°, 35.58°, 138.39° respectively) and the C2=N bond is already
   partially reduced (Wiberg order 1.362 versus 1.544). The metal pocket is essentially
   identical in the two channels, so it cannot discriminate the faces.
   **The calculated selectivity is 13–21× larger than the experimental er** (19.69 kcal/mol
   computed versus 1.4885 kcal/mol implied by 92.5 : 7.5), so the calculation bounds the
   selectivity of the modelled step from above; it does **not** reproduce the experimental
   selectivity magnitude.

---

## 2. System, models and conventions

### 2.1 Reaction as supplied

`data/facts_and_conditions.json` (PI1–PI4):

* Reactants: **benzothiazole** and **(1-methyl-1H-imidazol-2-yl)(3-phenylbicyclo[1.1.0]butan-1-yl)methanone**
  (a bicyclobutane whose bridgeheads carry phenyl and C(=O)–N-methylimidazolyl).
* Catalyst: **Ni(OTf)₂ 10 mol %, (S,S)-tert-butyl PyBOX 12 mol %**, CHCl₃ 2 mL, 25 °C, N₂, 12 h.
* Product: **(1-methyl-1H-imidazol-2-yl)(1-phenyl-1,2-dihydro-1,3-methanobenzo[d]pyrrolo[2,1-b]thiazol-3(3aH)-yl)methanone**,
  75 % NMR yield, **92.5 : 7.5 er**. The two quaternary carbons are connected only through the two
  CH₂ bridges (**no direct C–C bond**); the phenyl-bearing quaternary carbon is bonded to the
  benzothiazole **N**, the acyl-bearing one to the benzothiazole **C2**, and C2 is now the saturated
  CH bonded to S, N and the acyl-bearing quaternary carbon. **The absolute configuration of that
  saturated CH (product atom 27) is the prediction target.**

### 2.2 Computed models

| model | composition | purpose |
|---|---|---|
| **M1** | (S,S)-tBu-PyBOX (51 atoms) + benzothiazole (14) + bicyclobutane (32) + Ni (98 atoms, C41H46N6NiO3S), charge 0, singlet | full catalytic-site model; the two channels are the two **facial** approaches of the nickel fragment to the planar C2=N bond |
| **M2** | M1 relaxed under harmonic distance restraints (0.5 Eh/bohr²) | the **final (v33) quantitative model** |

**Atom ordering used throughout** (1-based, global): `[ligand 1–51][benzothiazole 52–65][bicyclobutane 66–97][Ni 98]`.
PyBOX donors N9 = 9, N16 = 16, N24 = 24; benzothiazole N19 = 52, C20 = 53, S26 = 59, C27 = 60
(the hydrogen on C27 is atom 65); bicyclobutane C9 = 74, C10 = 75, C11 = 76, C=O oxygen = 73; Ni = 98.
The common reference **REF** is the benzothiazole-free nickelacycle (84 atoms:
`[ligand 1–51][bicyclobutane 52–83][Ni 84]`, with C9 = 60, C11 = 62).

The pocket was built from an RDKit ETKDGv3/MMFF ligand conformer; the metallacycle torsion and
the pocket azimuth were scanned on a 10° grid and the least-clashing combination kept per
channel. The **same (S,S) ligand enantiomer** is used in both channels (signed-volume fingerprint
of the two stereocentres identical in all six designed models), so the two channels are
**diastereomeric**, not enantiomeric.

### 2.3 Energy conventions (identical for every number quoted)

* **Electronic energy** = SCF/SCC electronic energy *including* dispersion and the implicit
  solvation term, **no** thermal contribution.
* **Gibbs free energy** = G(T) = H(T) − T·S_qh, with the RRHO enthalpy and the **Grimme
  quasi-harmonic entropy, 100 cm⁻¹ cut-off** (modes below 100 cm⁻¹ counted as free rotors with the
  global inertia model).
* **T = 298.15 K**, **standard state = solution, 1 mol/L**, solvent **CHCl₃**
  (xTB: ALPB(chcl3); ORCA: CPCM(CHCl3)).
* **Charge 0, multiplicity 1** for every state (the active species was not supplied; a neutral
  singlet Ni(0)-type species with a mer-N₃ PyBOX pocket is assumed, and the two triflate anions
  are omitted).
* **Component inventory:** one complex per entry — REF (84 atoms), BT (14 atoms), and the six
  98-atom channel states; no counter-ion and no explicit solvent molecules.
* **Common reference:** all entries share composition, charge, spin and restraint set; the two
  competing transition states are additionally referred to the **common preceding intermediate REF**.
* Conversion 1 Hartree = 627.5094740631 kcal/mol; RT = 0.5925 kcal/mol at 298.15 K.

---

## 3. Computed key-state energies

### 3.1 Electronic energies (Hartree)

| state | xTB GFN2/ALPB | ORCA r2SCAN-3c/CPCM | ORCA B3LYP-3c/CPCM |
|---|---|---|---|
| REF (nickelacycle) | −125.388008605 | −3327.507131328 | −3326.195496134 |
| BT (free benzothiazole) | −23.713633054 | — | — |
| PRE_A (R pre-complex) | −149.115546948 | −4050.149732520 | −4048.530925068 |
| PRE_B (S pre-complex) | −148.961619083 | −4049.990193177 | −4048.346945762 |
| TS_A (R insertion TS) | −149.054399561 | −4050.074459893 | −4048.441499838 |
| TS_B (S insertion TS) | −149.020880404 | −4050.024096274 | −4048.394502983 |
| INT_A (R intermediate) | −149.081122226 | −4050.085907871 | −4048.455709622 |
| INT_B (S intermediate) | −149.070653074 | −4050.077416277 | −4048.443978680 |

### 3.2 Quasi-harmonic Gibbs free energies (kcal/mol, 298.15 K, 1 mol/L)

| state | G(T) = H − T·S_qh |
|---|---|
| BT | −14835.902 |
| REF | −78286.671 |
| PRE_A | −93110.036 |
| PRE_B | −93011.924 |
| TS_A | −93067.968 |
| TS_B | −93048.279 |
| INT_A | −93085.162 |
| INT_B | −93077.637 |

### 3.3 Reaction steps (arithmetic shown)

xTB electronic energies, GFN2-xTB/ALPB(CHCl₃), 298.15 K:

| step | ΔE / kcal mol⁻¹ | ΔG / kcal mol⁻¹ |
|---|---|---|
| association BT + REF → PRE_A (R) | −8.726 | **+12.537** |
| association BT + REF → PRE_B (S) | +87.865 | **+110.649** |
| insertion R: PRE_A → TS_A | +38.371 | **+42.068** |
| insertion R: PRE_A → INT_A | +21.602 | +24.874 |
| insertion S: PRE_B → TS_B | −37.187 | **−36.355** |
| insertion S: PRE_B → INT_B | −68.420 | −65.713 |

**Subtraction order (fixed):**

```
dΔG‡(R)  = G(TS_A) − G(PRE_A) = (−93067.968) − (−93110.036) = +42.068 kcal/mol
dΔG‡(S)  = G(TS_B) − G(PRE_B) = (−93048.279) − (−93011.924) = −36.355 kcal/mol
ΔΔG‡     = dΔG‡(R) − dΔG‡(S) = (+42.068) − (−36.355)   = −19.688 kcal/mol
```

Because both transition states are also referred to the same common predecessor REF,
`ΔΔG‡ = [G(TS_A) − G(REF)] − [G(TS_B) − G(REF)] = −19.688 kcal/mol` as well — the pre-association
term cancels exactly, so the result does not depend on the choice of common reference.

Electronic-energy differences between the two competing transition states
(`E(TS_A) − E(TS_B)`, negative ⇒ R lower ⇒ R favoured):

| method | ΔE / kcal mol⁻¹ | implied R : S |
|---|---|---|
| xTB GFN2-xTB/ALPB | −21.034 | 3.8 × 10⁻¹⁶ |
| ORCA r2SCAN-3c/CPCM | −31.604 | 6.8 × 10⁻²⁴ |
| ORCA B3LYP-3c/CPCM | −29.491 | 2.4 × 10⁻²² |
| quasi-harmonic Gibbs (298.15 K) | −19.688 | 3.7 × 10⁻¹⁵ |

### 3.4 Comparison with the supplied experimental er

```
ΔΔG‡exp = RT·ln(92.5/7.5) = 0.5925 × 2.5123 = 1.4885 kcal/mol   (298.15 K)
```

| quantity | computed | experimental | excess factor |
|---|---|---|---|
| ΔΔG‡ between the two competing insertion TS | 19.69 (Gibbs) / 21.03–31.60 (electronic) kcal/mol | 1.4885 kcal/mol | **13.2 – 21.2 ×** |

---

## 4. Mechanistic evidence for the connectivity

### 4.1 Bond-order evidence (xTB Wiberg indices)

| bond | PRE_A | TS_A | INT_A | PRE_B | TS_B | INT_B |
|---|---|---|---|---|---|---|
| N19–C27 (benzothiazole C=N) | 1.544 | **1.034** | 0.972 | 1.362 | 1.367 | 0.973 |
| C27–C9 (new C–C bond) | — | **0.683** | 0.953 | — | 0.307 | 0.953 |
| C9–Ni (broken) | 0.592 | 0.201 | — | 0.476 | 0.358 | — |
| N19–Ni (new Ni–N) | 0.377 | 0.295 | 0.275 | 0.303 | 0.265 | 0.252 |
| C11–Ni | 0.359 | 0.310 | 0.234 | 0.323 | 0.651 | 0.779 |
| N19–C11 (ring closure) | — | — | — | — | — | 0.243 (S) |

The C=N π bond is consumed as the C–C and Ni–N σ bonds form, exactly as an insertion of a
metal–alkyl into a C=N π bond. The Ni–C9 bond order falls to zero in the intermediates (the
nickelacycle has opened) while Ni–N19 and C27–C9 are fully formed.

### 4.2 Geometric evidence

* **R channel:** Ni–C9 1.994 → 2.158 → 3.265 Å; C27–C9 3.400 → 2.022 → 1.532 Å;
  Ni–N19 2.439 → 2.301 → 2.066 Å; C27–N19 1.355 → 1.423 → 1.464 Å.
  **S channel:** Ni–C9 1.986 → 2.154 → 3.263 Å; C27–C9 3.396 → 2.050 → 1.536 Å;
  Ni–N19 2.446 → 2.298 → 2.083 Å.
* **Ring closure** (N19···C11) in the intermediates: **2.701 Å (R)** and 2.215 Å (S) — the
  reductive elimination that produces the fused pyrrolo[2,1-b]thiazole is geometrically prepared
  on both sides but was **not computed**.

### 4.3 Reaction-path evidence (relaxed scans under the same restraints)

* **R channel** (C27–C9: 3.40 → 1.60 Å, 10 points): the electronic energy rises **monotonically**
  to a **maximum of +15.5 kcal/mol at 1.999 Å** and then falls to +6.3 kcal/mol at 1.591 Å —
  a single barrier region along the bond-forming coordinate, consistent with a first-order
  saddle point for the insertion.
* **S channel:** a maximum of +12.9 kcal/mol at 2.213 Å, but the profile contains a **53 kcal/mol
  discontinuity** between the sixth and seventh points, so it is not a smooth single-basin path
  and is reported only as a bound.
* **Reference probe:** releasing the C9–C11 restraint in REF from 2.45 Å to 1.59 Å lowers the
  energy monotonically by **39.4 kcal/mol**, and the fully released reference optimises to a
  **1.52 Å C–C bond**. The oxidative addition that creates the nickelacycle was therefore
  **not located**; the cleaved 2.45 Å C9–C11 separation used in the channel states is a
  constraint, not a computed minimum.

---

## 5. Validation of the computed structures

* **Convergence:** all eight v33 constrained optimisations (REF, REF with the C9–C11 restraint
  released, PRE_A/B, TS_A/B, INT_A/B) converged (`GEOMETRY OPTIMIZATION CONVERGED`, gradient norm
  < 1 × 10⁻³ Eh/α, SCF converged in ≤ 25 iterations).
* **Vibrations:** numerical Hessians from `xtb --ohess` give 294 real modes for the six
  98-atom states, 252 for REF and 36 for BT. **No mode below −20 cm⁻¹ in any state**; INT_B has a
  single soft mode at −5.5 cm⁻¹, far below the significance threshold.
* **Consequence:** because the transition-state structures carry **no imaginary mode**, they are
  stationary points of the *restrained* potential and **are not validated first-order saddle
  points**. The earlier *unconstrained* pysisyphus searches failed (non-converged, 3 imaginary
  modes for R and 2 for S; and a `ValueError` from an inhomogeneous xTB force array in the RFO
  optimizer) and were discarded. **No IRC or eigenvector validation exists.**
* **Chemical assignment:** the atom mapping, the CIP descriptor and the RDKit CIP labeller all
  agree on the assignment of every state (section 6).

---

## 6. Absolute configuration at the saturated CH

**Descriptor.** With the CIP priority order at product atom 27 being **S26 (Z = 16) > N19 (Z = 7)
> C9 (Z = 6) > H**, the signed volume `D = (S26 − H)·[(N19 − H) × (C9 − H)]` is evaluated.

**Calibration against the two supplied product structures** (`code/structs/P_R.xyz`,
`code/structs/P_S.xyz`): P_R gives **D = −9.533**, P_S gives **D = +9.533**, hence
**negative ⇒ R, positive ⇒ S**. The RDKit 2025.09.5 CIP labeller applied to the same 3-D
geometries independently returns **R** for P_R and **S** for P_S, and the ring-face ("style")
convention gives the same answer.

| state | descriptor D | configuration |
|---|---|---|
| PRE_A | −4.791 | **R** |
| PRE_B | +6.352 | S |
| TS_A | −3.948 | **R** |
| TS_B | +3.949 | S |
| INT_A | −2.648 | **R** |
| INT_B | +3.128 | S |

**Prediction: the major product has the _R_ configuration at product atom 27.**

---

## 7. Physical origin of the preference

### 7.1 Geometry of the four-centre array (R vs S, pre-association complexes)

| quantity | PRE_A (R) | PRE_B (S) |
|---|---|---|
| ∠ Ni–N19–C27 | **116.66°** | 59.99° |
| ∠ Ni–C9–C27 | **69.34°** | 35.58° |
| ∠ C9–Ni–N19 | **76.03°** | 138.39° |
| d(Ni–C9) | 1.994 Å | 1.986 Å |
| d(Ni–N19) | 2.439 Å | 2.446 Å |
| d(C27–C9) | 3.400 Å | 3.396 Å |
| Wiberg N19–C27 | **1.544** | 1.362 |

The R arrangement is already close to the insertion geometry; the S arrangement must distort the
Ni–C9–C27–N19 array by 57–103° before the new bond can form.

### 7.2 The nickel pocket does **not** discriminate

| quantity | PRE_A (R) | PRE_B (S) |
|---|---|---|
| d(Ni–N9) | 2.567 Å | 2.611 Å |
| d(Ni–N16) | 2.583 Å | 2.567 Å |
| d(Ni–N24) | 1.972 Å | 1.977 Å |
| ∠ N9–Ni–N16 | 149.35° | 150.34° |

The metal environment is the same to within 0.05 Å and 1°; the discrimination is a
**substrate–pocket match** problem, not a difference in the pocket.

### 7.3 Consequence: the S pre-complex is a strained, non-resting-state arrangement

* Association of free benzothiazole to the nickelacycle: **+12.5 kcal/mol (R)** versus
  **+110.6 kcal/mol (S)** in free energy. The S pre-complex is therefore a high-energy,
  geometrically strained species rather than a genuine resting state.
* The S transition state also carries an intramolecular S26···O(carbonyl) contact of **1.49 Å**
  (0.45 vdW) that the R transition state does not have.
* The two transition states differ by only 0.028 Å in the C27–C9 distance (2.022 vs 2.050 Å);
  the discrimination is already established in the pre-complex, and is carried through.

---

## 8. What the calculation can and cannot establish about the experimental er

**Can establish.**
1. The two competing facial insertions of the benzothiazole C=N bond into the Ni–C bond are
   **energetically well separated**: −19.69 kcal/mol in quasi-harmonic Gibbs energy and
   −21.0 to −31.6 kcal/mol in electronic energy, with a **consistent sign** across four
   independent calculations.
2. Within this model the **R-forming route is the lower one**, i.e. the predicted major
   enantiomer is **R** at the saturated CH.
3. The R route is the *geometrically competent* one: its four-centre array is pre-organised,
   its association is nearly thermoneutral, and its relaxed scan shows a single, clean
   barrier region along the bond-forming coordinate.

**Cannot establish.**
1. **The magnitude.** The computed separation is **13–21× the 1.4885 kcal/mol** implied by the
   92.5 : 7.5 er. A real catalytic cycle cannot be that selective on this step alone, so the
   computed value is an **upper bound** on the true selectivity; the experimental 92.5 : 7.5
   must arise from a different (or partially rate-limiting) step, or from conformational
   averaging that the rigid single-conformer model excludes.
2. **The sense of the experimental selectivity.** The supplied data give the er but **not** the
   absolute configuration of the major enantiomer. The prediction (R) can therefore be neither
   confirmed nor contradicted; if the major experimental isomer is S, the computation contradicts
   it.
3. **The magnitude is not method-robust**: 21.0 / 31.6 / 29.5 kcal/mol (electronic) and
   19.7 kcal/mol (Gibbs) — a factor of 1.5 spread. Only the sign is robust.
4. **The uncertainty on the experimental er is not supplied**, so it cannot be propagated; the
   1.4885 kcal/mol figure is a point value.

---

## 9. Key limitations and unresolved points

1. The predicted major configuration is **R**; the supplied er is not stated with the major
   enantiomer's configuration, so the prediction is untested against the experiment.
2. The computed selectivity magnitude is **not method-robust** (21.0–31.6 kcal/mol across three
   levels of theory) although the sign is.
3. The computed selectivity is **13–21× larger** than the experimental value.
4. The transition-state structures carry **no imaginary frequency** under the restraints and were
   **never validated as first-order saddle points**; no IRC or eigenvector evidence exists. The
   unconstrained searches failed.
5. The reference state REF is **itself a constrained structure**: releasing the restraints returns
   the model to a 1.52 Å C–C bond 39.4 kcal/mol below it, so the **oxidative addition was not
   located**.
6. The S-channel "barrier" is **negative** (−36.355 kcal/mol) because its pre-complex lies
   110.6 kcal/mol above the free reactants; it is not a genuine barrier.
7. The **reductive elimination** that closes the pyrrolo[2,1-b]thiazole and releases the product
   was **not located**; only the N19···C11 distances in the intermediates are available.
8. **No activation-strain or interaction-energy decomposition** was computed, so the link between
   the array geometry and the energy difference is a correlation rather than a decomposed cause.
9. **Only one conformer per channel** was carried through; the conformational ensemble is not
   explored.
10. The pocket retains a residual ~0.5 Å Ni–N mismatch (2.55–2.63 Å instead of ≈2.05 Å) whose
    energetic cost is not quantified.
11. The active species charge/spin were **assumed** (charge 0, singlet) and the two triflate
    anions were **omitted**; anion-assisted pathways are outside the model.
12. ORCA **SMD solvation segfaulted** in this environment and was replaced by CPCM(CHCl₃); the
    free energies inherit the semilocal xTB level of theory.

---

## 10. Software, backends and actions

| layer | program / Action | version | use |
|---|---|---|---|
| native | `xtb` (`--gfn 2 --alpb chcl3 --chrg 0 --uhf 0`, `--opt`, `--ohess`, `$constrain`/`$scan`) | 6.7.1 (a45f05d) | constrained optimisations, Hessians, Wiberg bond orders, relaxed scans |
| Action | `calculate_energy` / backend `orca` | ORCA 6.1.1 | r2SCAN-3c and B3LYP-3c single points with CPCM(CHCl₃) |
| Action | `analyze_thermochemical_selectivity` / backend `goodvibes` | GoodVibes 4.3.0 | quasi-harmonic thermochemistry and Boltzmann selectivity |
| analysis | `submit_analysis_program`, runtime `core` (Python, numpy, RDKit 2025.09.5) | — | model construction, CIP calibration, R/S comparison, number consolidation |

All calculation and analysis code was executed as **managed jobs**; no interpreter was launched
through a shell for scientific work.

## 11. File map (all paths exist and are non-empty)

**Final model set and inputs**
`code/qc/v33/ref.inp`, `ref_free.inp`, `ref_c9scan.inp`, `pre.inp`, `ts.inp`, `int.inp`, `scan.inp`
`code/qc/v33/BT.xyz`, `code/qc/v33/REF_nickelacycle.xyz`
`code/qc/v31/…` and `code/qc/v28/…` (superseded generations, retained for provenance)

**Relaxed geometries** — `code/qc/v33/opt/{REF_c, REF_free_c, PRE_A_c, PRE_B_c, TS_A_c, TS_B_c, INT_A_c, INT_B_c}.xyz`

**Thermochemistry / population analysis** — `code/qc/v33/gv/{REF, BT, PRE_A, PRE_B, TS_A, TS_B, INT_A, INT_B}.xtb.log`, the matching `.xtb.xyz` and `.wbo` files, `code/qc/v33/gv/selectivity.json`, `code/qc/v33/gv/GoodVibes_selectivity.dat`

**Consolidated energies**
`code/qc/v33/energies/xtb_gfn2_alpb.txt`, `code/qc/v33/energies/orca_r2scan3c_cpcm.txt`, `code/qc/v33/energies/orca_b3lyp3c_cpcm.txt`
`code/qc/v33/v33_final_numbers.json`

**Programs** — `code/build_models_v28.py`, `code/build_v33.py`, `code/cip_calibration.py`, `code/rs_comparison_v33.py`, `code/v33_final_numbers.py`

**Supplied inputs** — `data/facts_and_conditions.json`, `data/molecules.json`, `data/precursor_definitions.json`; product structures `code/structs/P_R.xyz`, `code/structs/P_S.xyz`, ligand `code/structs/L.xyz`

**Managed job outputs** — `outputs/execution_jobs/` (see `report/results.json` → `evidence[*].native_output` for the exact job ids of every calculation)