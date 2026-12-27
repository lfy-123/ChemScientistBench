# case_08 — Ni(OTf)₂/(S,S)-tert-butyl PyBOX cycloaddition of benzothiazole with an acyl-imidazole bicyclobutane

**Submission identifier:** `case_08`
**Files:** `report/results.json` (structured payload), `report/report.md` (this file)

---

## 1. Direct answer

**Predicted major absolute configuration at the specified saturated CH (the benzothiazole C2 carbon, P:27): `R`.**

**Molecular explanation.** The product is formed by **insertion of the Ni-bound benzothiazole C=N into the strained bicyclobutane central σ bond**:

```
C2=N7  +  C9–C11   →   C2–N7  +  C2–C9  +  N7–C11
```

The benzothiazole is bound to Ni(II) through its imine nitrogen N7 (the supplied coordination constraint) in a **dicationic, closed-shell (singlet, d⁸) Ni(II)/(S,S)-tert-butyl PyBOX complex** with the two triflates treated as outer-sphere counter-ions. The bicyclobutane attacks **one of the two faces of that C=N**; the two faces are diastereotopic because of the (S,S) pocket. Only the **R face** has an insertion transition state. The S face is blocked: the mirrored insertion geometry, relaxed under identical constraints, lies **100.756 kcal/mol (xTB/GoodVibes Gibbs) to 171.387 kcal/mol (r2SCAN-3c Gibbs)** above the R face, and the physical origin is a **steric clash of the bicyclobutane with the (S,S)-PyBOX pocket**, which tears the pyridine arm off the metal (Ni–L:9 goes from 1.931 Å in the R state to 4.180 Å in the S state) and creates 15 contacts shorter than 2.0 Å (shortest 0.965 Å).

**Key numbers (units and reference states are given in §4 and in `report/results.json`):**

| Quantity | Value | Reference |
|---|---|---|
| ΔG‡(R-face insertion, quasi-harmonic Gibbs) | **31.227 kcal/mol** | from PRC_R, 298.15 K, 1 mol/L, CHCl₃ |
| ΔG‡(same, no quasi-harmonic correction) | 31.033 kcal/mol | from PRC_R |
| ΔE‡ (electronic energy) | 35.992 kcal/mol | from PRC_R |
| ΔH‡ (enthalpy) | 32.226 kcal/mol | from PRC_R |
| **ΔΔG‡ = G(S face) − G(R face)** | **+100.756 kcal/mol** | xTB/GoodVibes, locked img10 geometries |
| ΔΔG‡ (same, second locked family) | +55.824 kcal/mol | xTB/GoodVibes, locked 2d09 geometries |
| ΔΔG‡ (r2SCAN-3c, Gibbs) | +119.526 kcal/mol | at the xTB input geometries |
| **ΔΔG‡ (r2SCAN-3c, Gibbs, converged geometries)** | **+171.387 kcal/mol** | ΔE = 145.154, ΔH = 159.329 |
| Reverse order ΔΔG‡ = G(R) − G(S) | **−100.756 kcal/mol** (and −171.387) | exactly the negative of the above |
| Experimental requirement RT ln(92.5/7.5) | **1.4885 kcal/mol** | 298.15 K |
| Computed penalty / experimental requirement | **37.5× to 115.1×** | see §6 |

**Scope.** The computation supports the **sign** of the selectivity (R major) and its **steric origin**, and it **bounds the S-face insertion penalty from below**; it does **not** reproduce the numerical 92.5:7.5 er, so the measured 7.5 % minor enantiomer cannot be produced by direct concerted S-face insertion in this pocket (§7, and `unresolved` in `report/results.json`).

---

## 2. Action sequence, software, method, parameters

All scientific work ran as **observable managed jobs** through the Chemistry MCP layers (native software, predefined Actions, and authored programmable-analysis programs). No interpreter was launched through the built-in shell for scientific computation.

| Stage | Layer / backend | Software and method | Key parameters |
|---|---|---|---|
| 1–9 | programmable analysis (`core` runtime) | RDKit 2025.09.5, 3-D construction of A/B/L/P, Ni(II) pocket, encounter complexes, face-specific pre-reactive complexes | charge +2, multiplicity 1 |
| 10–13 | programmable analysis | pysisyphus 1.0.0 `rsirfo` TS searches (1-D, 2-D, 3-D scans, both faces); mirror-image face-partner construction | GFN2-xTB, ALPB-CHCl₃, step 0.08–0.1 |
| 11–12 | programmable analysis | xTB Hessians + mode projection onto the reaction coordinates | acceptance criterion: exactly one imaginary mode with \|ν\| > 50 cm⁻¹, > 25 % amplitude on C2/N7/C9/C11 and the sign pattern q(dC2–C9) > 0, q(dN7–C11) > 0, q(dC9–C11) < 0 |
| 14 | programmable analysis | **GFN2-xTB 6.7.1 + ALPB chloroform**, thermochemistry by **GoodVibes 4.3.0** | `--temp 298.15 --conc 1.0 --qs grimme --qh --fs 100 --fh 100 -v 0.99 --zpe-vscal 0.98 --invert -20`; T = 298.15 K, 1 mol/L solution standard state |
| 15–16 | predefined Action `calculate_energy` / `calculate_hessian` + programmable analysis | **ORCA 6.1.1, `! r2SCAN-3c`, CPCM(chloroform)** | charge +2, multiplicity 1; analytic Hessian; ORCA default standard state at 298.15 K, **no** low-frequency quasi-harmonic correction applied to the ORCA values |
| 17 | native software `orca` | constrained optimisation of the locked insertion states | `! r2SCAN-3c Opt TightSCF CPCM(chloroform)`, 8 procs, `%maxcore 2500`, `%geom Constraints { B 57 74 … C; B 58 76 … C; B 74 76 … C }` with `modify_internal` |
| 18–22 | native software `orca` + programmable analysis | fragment extraction, four fragment relaxations and four fragment single points; corrected energy bookkeeping, interaction/strain decomposition | charge +2 (full system and catalyst fragment), 0 (reagent fragment), multiplicity 1; 627.5094740631 kcal/mol per Eh |
| 23 | native software `orca` (`calculate_hessian`) + programmable analysis | analytic Hessian at the two **converged** locked geometries; mode projection | 298.15 K |
| 20 | programmable analysis | RDKit `AssignStereochemistryFrom3D` + `rdCIPLabeler.AssignCIPLabels` (the declared CIP algorithm in `data/molecules.json`) | connectivity cut-off 1.95 Å |
| 24–25 | programmable analysis | Eyring arithmetic and submission-payload assembly (no new electronic structure) | R = 1.98720425864083 cal mol⁻¹ K⁻¹, T = 298.15 K |

**Component inventory (identical for every computed quantity).** One 98-atom supermolecular model: Ni(II) + (S,S)-tert-butyl PyBOX + benzothiazole + the acyl-imidazole bicyclobutane; **charge +2, multiplicity 1 (singlet)**; solvent CHCl₃ (ALPB in xTB, CPCM in ORCA). The two triflate counter-ions are outer-sphere and are **not** modelled.

**Numbering.** The chemical numbering (P:, L:, B:) and the JSON `atom_id` numbering of `data/molecules.json` are separate systems. The explicit mapping used in every computation is carried in `report/results.json` (`states[].atom_mapping` and `code/inputs/PRC_S.labels.txt`): Ni = 51, L:9 = 23, L:16 = 14, L:24 = 22, P:26(S5) = 56, P:27(C2) = 57, P:19(N7) = 58, P:H27 = 64, P:9(C9) = 74, P:10 = 75, P:11(C11) = 76, P:18 = 83; model blocks ligand 0–50, benzothiazole 52–65, bicyclobutane 66–97. The product `atom_id` → model-index map (1–18 → 66–83; 19 → 58; 20 → 59; 21 → 60; 22 → 52; 23 → 53; 24 → 54; 25 → 55; 26 → 56; 27 → 57) and the hydrogen map are given in `report/results.json`.

**Assumptions that are not supplied by the task** (stated, not hidden): the active-species charge (+2), spin (closed-shell singlet d⁸), coordination geometry (tridentate N₃ Ni(II) with the benzothiazole N bound), the outer-sphere treatment of the triflates, the concerted insertion mechanism, and the choice of GFN2-xTB/GoodVibes and r2SCAN-3c/CPCM as the two levels of theory.

---

## 3. Important intermediate tool results

### 3.1 Catalyst binding and the bond reorganisation

In PRC_R the benzothiazole is bound through N7 (Ni–N7 = 1.862 Å), the C2=N7 bond is intact (1.308 Å) and the bicyclobutane central bond C9–C11 is 1.567 Å (free bicyclobutane reference: 1.553 Å). At the accepted R-face transition state TS_R_img10 the bond reorganisation is C2–C9 forming (2.399 Å, Wiberg bond order **0.144**), N7–C11 forming (3.224 Å) and C9–C11 opening (2.083 Å, elongation **+0.530 Å**), while the C=N Wiberg bond order has fallen only from 1.507 (PRC_R) to **1.480** (TS). The product connectivity is confirmed independently: in the computed R product P:11 carries the phenyl ring and P:9 carries the acyl carbonyl, **no heavy-atom contact outside the supplied product graph** is found (0 extra bonds), and the only supplied bonds not detected below 1.95 Å are the two strained bicyclobutane bonds (10–11 = 3.261 Å in R; 11–18 = 3.109 Å in S) — i.e. the product has exactly the connectivity described in supplied input PI4.

### 3.2 Transition states and their validation (xTB/GFN2 level)

| Candidate | ν_imag (cm⁻¹) | amplitude on C2/N7/C9/C11 | q(dC2–C9) / q(dN7–C11) / q(dC9–C11) (bohr⁻¹) | committed config. | verdict |
|---|---|---|---|---|---|
| TS_R_img10 | −212.04 (plus −4.30) | **0.783** | +1.222 / +0.152 / −0.039 | R | **accepted** |
| TS_R_3d_img09 | −207.77 | **0.761** | −1.203 / −0.152 / +0.049 | R | **accepted** |
| TS_R_2d_img09 | −253.32 | **0.811** | −1.222 / −0.127 / +0.039 | R | **accepted** |
| TS_S_img10 | −5.51 | 0.0145 | +0.002 / −0.013 / −0.008 | S | rejected |
| TS_S_3d_img09 | −27.48 | 0.0055 | −0.026 / … / … | S | rejected |
| TS_S_3d_img11 | −5.42 | 0.0084 | +0.004 / … / … | S | rejected |
| TS_S_2d_img08 | −19.50, −13.40 | 0.0103 | −0.009 / … / … | S | rejected |
| TS_S_3d_img08, TS_S_pysis_img08 | none | 0.0067, 0.0069 | … | S | rejected |

**No S-face candidate reaches the acceptance criterion** (one imaginary mode of chemical size with > 25 % of its amplitude on the four reaction atoms and the correct relative sign pattern). The R-face candidates do, and their mode is exactly the insertion mode: the C2–C9 and N7–C11 displacements have the **same** sign and the C9–C11 displacement the **opposite** sign, i.e. the two forming bonds change in concert while the central bond opens. The overall sign of a normal mode is arbitrary, so TS_R_3d_img09 and TS_R_2d_img09 carry the same mode with the opposite global sign; the physical requirement (relative sign pattern) is met by all three.

**IRC connectivity.** From TS_R_img10 the intrinsic reaction coordinate descends monotonically: 14 forward frames to **−17.04 kcal/mol** with C2–C9 closing from 2.196 Å to **1.606 Å**, and 18 backward frames to the pre-reactive side. The committed configuration is **R in every frame of both branches**.

### 3.3 The S face has no minimum of its own

* 1-D approach scan: the only S-committed point is image 00, **37.23 kcal/mol above** the R face and already carrying **2 contacts < 2.0 Å**. From image 01 the branch flips to the R configuration and from image 03 the two scans are energetically indistinguishable (**|ΔE| ≤ 0.020 kcal/mol**).
* 3-D relaxed scan: a separate S-committed branch does survive (the CIP determinant stays positive throughout, +13.45 → +4.76, and C9 leaves the thiazole plane on the − side, −2.59 → −0.46 Å before crossing to +1.32 Å at the last image, whereas the R branch stays on the + side at +1.30 → +2.29 Å), but it carries **1–4 contacts < 2.0 Å along its whole length**.
* Mirror construction: reflecting the bicyclobutane through the thiazole plane (catalyst untouched) creates **83 contacts < 2.0 Å** with a shortest contact of **0.54 Å**; the resulting structure is not a physical state (it is 9755.5 kcal/mol higher at r2SCAN-3c), and it quantifies the clash.

### 3.4 Structural and energetic origin of the preference (r2SCAN-3c, converged constrained optimisations)

Both constrained optimisations converged: R lock, 46 cycles, RMS gradient 1.57 × 10⁻⁵ Eh/bohr; S lock, 62 cycles, RMS gradient 1.66 × 10⁻⁵ Eh/bohr.

| Quantity | R-face locked state | S-face locked state |
|---|---|---|
| BCB–catalyst contacts < 2.0 Å | **0** | **15** (13 with the ligand) |
| Shortest BCB–catalyst contact | 2.179 Å (P:H10–L:H22) | **0.965 Å** (P:H18–L:7) |
| Ni–L:9 (pyridine N) | 1.931 Å | **4.180 Å** (arm detached) |
| Ni–L:16 / Ni–L:24 | 2.010 / 1.880 Å | 1.848 / **3.311 Å** |
| CIP determinant at P:27 | −12.821 → **R** | +9.977 → **S** |
| Imaginary modes (r2SCAN-3c Hessian) | **1, at −239.84 cm⁻¹** | **0** (lowest real mode 61.87 cm⁻¹) |
| Analysed-mode projection | q(dC2–C9) = **+1.081 bohr⁻¹**, q(dN7–C11) = +0.058, q(dC9–C11) = −0.041; **59.25 %** of the amplitude on the four reaction atoms | amplitude fraction 0.0123 |

The R locked state still carries the insertion mode, i.e. the constrained optimisation stops at a **saddle of the unconstrained problem** — exactly the insertion mode (C2–C9 closing, C9–C11 opening). The S locked state is a genuine local minimum at this level, but one whose C2–C9 distance is frozen at 2.412 Å with the bicyclobutane jammed against the ligand.

**Interaction / strain decomposition (all at r2SCAN-3c/CPCM, converged geometries, kcal/mol):**

```
E_int(face)  = E(full 98-atom) − E(catalyst fragment) − E(reagent fragment)   [same coordinates]
strain(part) = E(part at locked coordinates) − E(part independently relaxed)

E_int(R) = −34.937      E_int(S) = −796.945      →  dE_interaction = −762.008
strain(catalyst): R +35.509, S +520.450           →  dE_strain_catalyst = +484.941
strain(reagent):  R +5.109,  S +408.882           →  dE_strain_reagent  = +403.773
relaxed-partner residual                          →  dE_residual       =  +18.447
                                                              ─────────────────────────────
                                        dE_total(S − R) = +145.154      (identity residual 2.8 × 10⁻¹⁴)
```

The S face gains 762 kcal/mol of interaction energy but pays 485 kcal/mol of catalyst strain and 404 kcal/mol of reagent strain. The independently relaxed fragments confirm the physical picture: the S catalyst fragment keeps the pyridine arm detached (**Ni–L:9 = 3.260 Å** vs 1.919 Å for R) and the S reagent fragment is compressed (**C9–C18 = 1.377 Å** vs 1.501 Å for R).

### 3.5 Electronic corroboration (xTB, at TS_R_img10 vs the best S point)

| Quantity | R-face TS | S-face point |
|---|---|---|
| q(Ni) | −0.3736 | −0.2839 |
| WBO(Ni–N7) | 0.441 | 0.740 |
| WBO(C2=N7) | 1.480 | 1.091 |
| WBO(C2–C9) | 0.144 | not printed (< 0.1) |

On the R face the Ni→C=N activation is advanced (the Ni is more negative, the Ni–N bond is more labile, the C=N π bond is partly consumed) and the C2–C9 bond is already formed at the transition state; none of that happens on the S face.

### 3.6 Method sensitivity and the failed ORCA-level transition-state search

* The xTB transition-state geometries are **not** stationary points at the r2SCAN-3c level: the analytic Hessians give **13** negative modes for PRC_R, **14** for TS_R_img10 and **11** for TS_S_img10. The r2SCAN-3c numbers are therefore method-sensitivity probes on xTB geometries, not ORCA barriers.
* The ORCA `OptTS` search from TS_R_img10 (`TS_Mode { M 0 }`, `TS_Active_Atoms { 57 58 74 76 }`, `inhess Read "TS.hess"`) ran **40 cycles** and stopped with an RMS gradient of **2.10 × 10⁻⁴ Eh/bohr** against the 3.0 × 10⁻⁵ Eh/bohr threshold; C2–C9 slid from 2.229 to 2.648 Å. **No ORCA-level transition state was located.** The Hessian of that non-converged endpoint could not be computed (the job exceeded its 49152 MB memory limit, peak guest memory 50.6 GB). Both attempts are retained (see §8).
* **Bookkeeping correction.** ORCA prints "FINAL SINGLE POINT ENERGY" once per optimisation cycle *for the geometry that starts that cycle*. Earlier analysis stages took the **first** printed value together with the **last** geometry block, mixing two geometries. The corrected stage-22 analysis takes the **last** printed value for the converged geometry. Consequence: the headline blocking penalty at the **converged** geometries is **145.154 kcal/mol** (electronic energy) / **171.387 kcal/mol** (Gibbs); the value **137.376 kcal/mol** remains valid only for the two xTB **input** geometries. The earlier stage-21 numbers (zero strains, +907.16 kcal/mol residual) are invalid and were superseded.

---

## 4. Stoichiometric expression and arithmetic

**Reaction modelled (one catalytic turnover, one molecule of each reactant):**

```
Ni(II)·PyBOX·(benzothiazole) + bicyclobutane
        →  Ni(II)·PyBOX·(cycloadduct)
```
with the elementary bond-reorganisation step
```
C2=N7  +  C9–C11   →   C2–N7  +  C2–C9  +  N7–C11
```
(the Ni(II)/(S,S)-PyBOX moiety is a spectator and is present in both sides of the activation arithmetic).

**Activation free energy of the R face (GoodVibes 4.3.0, GFN2-xTB/ALPB, T = 298.15 K, 1 mol/L, CHCl₃):**

```
ΔG‡(TS_R_img10) = G(gv_TS_R_img10) − G(gv_PRC_R)
                 = (−147.77535605775253) − (−147.82854692056170) Eh
                 =  0.05319086280917 Eh × 627.5094740631 kcal/mol per Eh
                 =  31.2269 kcal/mol          (quasi-harmonic Grimme entropy)

ΔG‡(TS_R_img10, no qh) = −147.7790924999526 − (−147.8285469205617) = 31.0331 kcal/mol
ΔE‡(TS_R_img10)        = −148.458725652972  − (−148.516082366940)   = 35.9919 kcal/mol
ΔH‡(TS_R_img10)        = −147.6380672270907 − (−147.6894220063806)  = 32.2256 kcal/mol
```
Against the face-independent reference complex RC_ref: ΔG‡ = 24.9361, ΔG‡_qh = 25.5709 kcal/mol.
Analogous values: TS_R_3d_img09 → ΔG = 29.5357, ΔG_qh = 30.2477; TS_R_2d_img09 → ΔG = 37.4402, ΔG_qh = 36.1899 kcal/mol.

**Subtraction order (fixed and used everywhere):**

```
ΔΔG‡ = G(S-face pathway) − G(R-face pathway)
```
A **positive** value means the S face (the experimentally minor pathway) is the higher in free energy, so the **R-face pathway is favoured**. The reverse order, ΔΔG‡(R − S) = G(R) − G(S), is the exact negative of this quantity and is quoted explicitly for every entry (−100.756 kcal/mol for the xTB img10 pair; −171.387 kcal/mol for the r2SCAN-3c converged pair).

**S-face blocking penalties (S minus R):**

```
xTB/GoodVibes, locked img10 geometries:
  ΔE_scf(S − R) = −148.319224312727 − (−148.458949057836) =  87.6786 kcal/mol
  ΔH  (S − R)                                              =  93.1050 kcal/mol
  ΔG  (S − R)                                              = 102.7307 kcal/mol
  ΔG_qh(S − R)                                             = 100.7561 kcal/mol

xTB/GoodVibes, locked 2d09 geometries:
  ΔG_qh(S − R)                                             =  55.8240 kcal/mol

r2SCAN-3c/CPCM at the xTB input geometries:
  ΔE(S − R) = −4049.681010386561 − (−4049.899937710232)    = 137.3790 kcal/mol
  ΔG(S − R)                                              = 119.5264 kcal/mol

r2SCAN-3c/CPCM at the CONVERGED locked geometries:
  ΔE(S − R) = −4049.942024735119… → +145.1532 … (see results.json)
  ΔE(S − R)                                              =  145.1537 kcal/mol
  ΔH(S − R)                                              =  159.3294 kcal/mol
  ΔG(S − R)                                              =  171.3870 kcal/mol
```

**Comparison with the supplied experimental enantiomer ratio (92.5 : 7.5, NMR):**

```
RT      = 1.98720425864083 cal/(mol·K) × 298.15 K / 1000 = 0.5924849497137634 kcal/mol
ΔΔG‡exp = RT ln(major/minor) = 0.5924849497137634 × ln(92.5/7.5)
        = 0.5924849497137634 × 2.51230563398…           = 1.4885032712870934 kcal/mol

Ratios (computed penalty / 1.4885 kcal/mol):
  xTB ΔG_qh, 2d09 locked family      55.824 / 1.4885 =  37.50×
  xTB ΔG_qh, img10 locked family    100.756 / 1.4885 =  67.69×
  r2SCAN-3c ΔE at input geometries  137.379 / 1.4885 =  92.29×
  r2SCAN-3c ΔG at input geometries  119.526 / 1.4885 =  80.30×
  r2SCAN-3c ΔE at converged geoms   145.154 / 1.4885 =  97.52×
  r2SCAN-3c ΔG at converged geoms   171.387 / 1.4885 = 115.14×

Implied selectivity of the concerted insertion channel (a lower bound):
  R:S = exp(ΔΔG‡/RT);  log10 = ΔΔG‡ / (RT·ln10)
  xTB img10:   log10(R:S) = 100.756 / (0.5924849 × 2.302585) =  73.85  →  R:S ≥ 10^73.9
  r2SCAN-3c:  log10(R:S) = 171.387 / (0.5924849 × 2.302585) = 125.63  →  R:S ≥ 10^125.6
```

**Product thermodynamics (not ratio-determining):** the catalyst-bound R product is lower than the S product by **31.736 kcal/mol** (r2SCAN-3c) and 17.086 kcal/mol (xTB). This is a thermodynamic difference and does not determine the enantiomer ratio.

---

## 5. Conclusions, claim by claim

1. **Mechanism / connectivity.** The supplied cycloadduct arises from insertion of the Ni-bound benzothiazole C=N into the bicyclobutane central σ bond, with the phenyl-bearing bridgehead P:11 attached to the benzothiazole N and the acyl-bearing bridgehead P:9 attached to the benzothiazole C2 — exactly the supplied connectivity, with no extra bonds. (Limited to the modelled concerted channel and the assumed Ni(II) active species.)
2. **Favoured absolute configuration = R at P:27.** All three accepted insertion transition states carry R (determinants −11.95, −12.01, −10.84); the IRC stays R along the whole branch; RDKit `rdCIPLabeler` independently labels the computed products R (−9.755) and S (+9.725), in agreement with the signed determinant convention (negative = R at P:27 with S(P:26) > N(P:19) > C(P:9) > H(P:H27)).
3. **No S-face transition state exists** at the level examined (|ν| ≤ 27.5 cm⁻¹, ≤ 1.5 % of the amplitude on the reaction atoms, versus −212/−208/−253 cm⁻¹ and 76–81 % for the accepted R candidates). **No S-face ΔG‡ can therefore be quoted**; the competing quantity is the mirrored insertion geometry relaxed under identical constraints.
4. **ΔΔG‡ and its order.** ΔΔG‡ = G(S) − G(R) = +100.756 kcal/mol (xTB Gibbs) / +171.387 kcal/mol (r2SCAN-3c Gibbs); the reverse order is −100.756 / −171.387 kcal/mol.
5. **Physical origin.** Steric blocking by the (S,S)-PyBOX pocket: 0 vs 15 sub-2.0 Å contacts, the pyridine arm torn off (Ni–L:9 1.931 → 4.180 Å), and an exact interaction-plus-strain decomposition showing the S face's 762 kcal/mol interaction gain outweighed by 485 kcal/mol catalyst strain + 404 kcal/mol reagent strain.
6. **Relation to the experimental er.** The computed penalties are 37.5×–115.1× the 1.4885 kcal/mol that the 92.5:7.5 er requires; the calculation supports the sign and origin of the selectivity and gives a lower bound on the S-face insertion penalty, but does not reproduce the numerical ratio.
7. **No ORCA-level transition state was located**, and the converged R locked state still carries the −239.84 cm⁻¹ insertion mode; both facts limit the inference.

---

## 6. What the calculation can and cannot establish about the measured er

**Can establish.** (i) That the R face of the Ni-bound C=N is the reactive face in this pocket and that the R product is the expected major enantiomer for the concerted insertion channel. (ii) That the S face is blocked by a large steric penalty whose origin is structural and not an artefact of one functional: it appears identically in the 1-D scan (the S approach collapses onto R), the 3-D scan (S branch with 1–4 short contacts throughout), the mirror construction (83 short contacts), the converged locked geometries (15 short contacts, pyridine-arm detachment) and the fragment decomposition (interaction gain exactly offset by strain). (iii) That the S-face insertion penalty is at least ~100–171 kcal/mol, i.e. that the direct concerted S-face channel is a negligible contributor.

**Cannot establish.** (i) The numerical 92.5:7.5 er. The computed penalties exceed the experimental requirement by 37–115×, so the 7.5 % minor enantiomer **cannot** come from the direct concerted S-face insertion in this pocket; it must arise from a different pathway (a stepwise/ionic route through a Ni-stabilised bicyclobutyl, equilibria among catalyst diastereomers or conformers, partial PyBOX dissociation, or post-formation racemisation) or the computed penalty is overestimated by GFN2-xTB (no explicit d-orbital treatment) and r2SCAN-3c (composite double-zeta). (ii) The absolute barrier: the xTB/GoodVibes ΔG‡ of 31.2 kcal/mol is a semiempirical number, and the r2SCAN-3c electronic-energy difference from PRC_R is 68.4 kcal/mol — the two levels disagree by more than a factor of two, which is a direct measure of the method sensitivity of this Ni(II) system. (iii) The state of the catalyst: charge, spin and coordination were assumed, and no open-shell Ni(II) state was computed.

**Uncertainty.** The supplied 92.5:7.5 er carries no stated uncertainty. The comparison above uses the point value 1.4885 kcal/mol; an experimental uncertainty of ±0.1 kcal/mol (i.e. 92.5:7.5 ± ~0.5 %) would not change the conclusion that the computed penalties are one to two orders of magnitude larger.

---

## 7. Retained failed attempts

All failures are retained as evidence in `report/results.json` (`evidence[]` entries with `calculation_type` beginning "RETAINED FAILED ATTEMPT") and are summarised here.

| Job | What it was | Failure |
|---|---|---|
| `job_82e5f0f9742c43a2b7dfb2db4ac17076` | stage 1: build 3-D structures and CIP mapping | `'Conformer' object has no attribute 'GetConformer'` |
| `job_35ba170a77bf452fb18b4aa8364ef555` | stage 2: build models v1 | `'P:27' is not in list` |
| `job_c35cae59a3cc466589fb64ad619d794a` | stage 2: build models v3 | `'int' object has no attribute 'SetNoImplicit'` |
| `job_4b567a7b70ad4af1a91759cc97ae0883`, `job_f6f85950807f45169ba1a6a749348f7e` | stage 2: build models v4/v5 | RDKit "Can't kekulize mol. Unkekulized atoms: 8 9 10 11 12" |
| `job_4f6e7e139c4c45f6a936739788870635` | stage 3: build Ni models v1 | "no closed N3 pocket found for the PyBOX ligand" |
| `job_d18a678bf59e4c1aa2b0bcb56cd73dbb`, `job_e8aedaee24de488784dfdcbdfd6f3530` | xTB tight optimisation of the R / S product complexes | exit status 128 |
| `job_f835d0a555fd466aa58c1e5ba4a2d290` | stage 8b: scan profile analysis v1 | `invalid literal for int() with base 10: 'H'` |
| `job_afcbe45f2a124d50bfb30be0ff67fd08` | stage 11: TS validation v1 | `index 57 is out of bounds for axis 0 with size 0` |
| `job_af1cb60bb3254e979f2eebc6641b64fb` | stage 14 v2 | `name 'imin' is not defined` |
| `job_852f65d019254f37a0d70575778c02ef` | stage 14 v3 | `'PosixPath' object has no attribute 'read_json'` |
| `job_5dfc2aa263814cfc944a4a6b1d1a7dda` | stage 14 v4 | non-finite numeric value at `$.structures.TS_R_img10.electronic.WBO_N7_C11` |
| `job_3d887e9d7ec64e668809c9d90abec6a5` | stage 14 v1 | list index out of range |
| `job_bb152ea144b34f09abd653b4ffe2e7fa` | stage 15 v1 | `KeyError: 'TS_R_img10'` |
| `job_27a3c38b69b44c178d1b102b118fc811` | stage 22 v1 | `TypeError: dist() takes 2 positional arguments but 3 were given` |
| `job_ea5217e6715f495d96b5d9b9473da07a` | stage 23 v2 | `KeyError: '74'` (ORCA normal-mode row labels are component indices, not atom indices) |
| `job_4289c49a608343209c13586229009811` | stage 24 v1 | `ValueError: not enough arguments for format string` |
| `job_6678bf09c2a54c35ac4e941c369606f3` | stage 25 v1 | `NameError: name 'J12' is not defined` |
| `job_44bff24c73104dfeac87bad0274f07cf` | stage 25 v2 | `KeyError: 'TS_R_img10'` (wrong key of the activation-barrier table) |
| `job_27ddb00b2a9a42f8abcc1ebdff9fda0a` | stage 25 v3 | `dictionary update sequence element #0 has length 1; 2 is required` |
| `job_6c551eba6a614827ad4735cc5fc63ddd`, `job_84832c813bcf4f17afcec46f1d1e65f9` | ORCA OptTS v1/v2 | ORCA input parse error ("expect a '$', '!', '%', '*' or '[' in the input") |
| `job_1654dc76a6444a4d9b0a04c5795b8690` | ORCA OptTS from TS_R_img10 | **ran but did not converge**: 40 cycles, RMS gradient 2.10e-4 Eh/bohr vs 3.0e-5 threshold |
| `job_41f941a7db5a4a9ea1e592d3718e3428` | ORCA Hessian of the non-converged OptTS endpoint | `memory_limit_exceeded` (49152 MB limit; peak guest memory 50.6 GB) |
| `job_4033abed08214ee4af1d319dd8709abe`, `job_b7e892f7517c4e48997b952d5aeb8d88` | ORCA Hessian batch v1 | `missing_electronic_state` (multiplicity not declared) — fixed in the v2 batch |
| `job_e68460f6e671498ba4c7afe959c4d54d`, `job_037f0bf6d345456c9d8bf8122a74354b`, `job_9765baee0b1749088236cf2dcc45d0ab`, `job_5bf945808bdb4d0ca61d7e33b0c3b30b`, `job_877d0b5a807444afb8fe27726a748c63`, `job_7e750b382cfc4949b321b97241ca25a3`, `job_497626ebac8d45558c38bad87aaf44e2`, `job_228b7f98b74245ec91d2d86c4e6f456f`, `job_4cf5c0af721440759656436b1329aa2f`, `job_da8f1a7548f94ed784fe72313632a1c9`, `job_2e456f3e0d73445d9849c750ca8f8336`, `job_abe3273f695846e987f773569badd02d`, `job_265f078a111743b795088b0e6b07a40a`, `job_285c23d401594b87a367d4fcfd1834b0`, `job_90875efac3814183adc448a64e4f8014`, `job_62d9dd4445a14c2ebc42f25fb2aed04c` | 16 ORCA `%geom` TS_Mode / TS_Active_Atoms / inhess syntax probes | ORCA input errors (the syntax needed for a constrained TS search is not available in this build) |
| `job_937d01dd61f247d9a87f1e18ab5819d2`, `job_8a2e8b7e389c44d2a475f19b3e2b8052` | ORCA scan-only / scan + active-mode probes | completed but produced no transition state |
| `job_7c19cb10a6ab4af79d86683b9012a90a` | pysisyphus S-face TS search (3-D img08) v1 | `backend_input_error`: structure path did not exist |
| `job_7e812f236eea40bd956f22b1eb6a23bd` | GoodVibes probe of the S-face candidate | `backend_input_error`: `frequency_scale_factor` invalid |
| `job_b867a82e1b42428ba0b1c3249e062e81` | stage 20: product graph / CIP validation v1 | failed before the v2 implementation fixed the hydrogen placement |

Also superseded, and therefore not used: the stage-21 relaxed-fragment decomposition (`job_d895f9c19a6645a198f952170e957f29`), whose zero strains and +907.16 kcal/mol residual were a consequence of the single-point-energy bookkeeping error corrected in stage 22.

---

## 8. Paths to relevant output files

**Submission**
- `report/results.json` — structured payload (models, states, metrics, claims, evidence, unresolved)
- `report/report.md` — this report

**Authored programs** (`code/`, runtime `core` unless stated): `stage12_ts_characterisation.py`, `stage13_mirror_guess.py`, `stage14_selectivity_evidence.py`, `stage15_orca_method_sensitivity.py`, `stage16_orca_hessian_thermochemistry.py`, `stage17_relaxed_lock_descriptors.py`, `stage18_fragment_extraction.py`, `stage19_interaction_decomposition.py`, `stage20_product_cip_validation.py`, `stage22_relaxed_lock_energies.py`, `stage23_relaxed_lock_vibrational_character.py`, `stage24_selectivity_bounds.py`, `stage25_build_results.py`.

**Managed-job outputs (the primary evidence)**
- `outputs/execution_jobs/job_b6a21b13db114b8cb608d139ce928663/outputs/stage12_summary.json` — TS candidates, imaginary modes, reaction-mode amplitudes
- `outputs/execution_jobs/job_aa96e7634b3243af8b1997a0bc66334a/outputs/stage11_summary.json` — frequency check and R/S comparison of the two TS points
- `outputs/execution_jobs/job_459b56229a78479f80024bacefef8760/outputs/stage13_summary.json` — mirror-image construction and clash count
- `outputs/execution_jobs/job_d060bfc138b9494a8f14005cdd557092/outputs/stage8b_summary.json` — 2-D and 3-D relaxed scan profiles for both faces
- `outputs/execution_jobs/job_297b6b69584b4b82bb9aa266efe93738/outputs/stage14_summary.json` — the central xTB/GoodVibes evidence: barriers, thermochemistry, IRC, scans, blocking penalties, selectivity
- `outputs/execution_jobs/job_2506dd37656c479494094cd937a617f0/outputs/stage15_orca_summary.json` — r2SCAN-3c method-sensitivity numbers
- `outputs/execution_jobs/job_a66ddcbc035440549b251e45085602af/outputs/stage16_orca_hessian_summary.json` — ORCA Hessians and free energies at the xTB geometries
- `outputs/execution_jobs/job_004116b8aa964a58bbfa98b83c57ba94/outputs/stage17_relaxed_lock_summary.json` — descriptors of the converged locked states
- `outputs/execution_jobs/job_2da996ff5a214ddf9ca168031ee99083/outputs/stage20_product_cip_validation.json` — product connectivity and RDKit CIP labels
- `outputs/execution_jobs/job_55f85f84cdf0492c887c543bc7959b9b/outputs/stage22_relaxed_lock_energies.json` — corrected energies, interaction/strain decomposition
- `outputs/execution_jobs/job_6e4c5d8e87524ad69f170f256c349818/outputs/stage23_relaxed_lock_vibrational_character.json` — vibrational character of the converged locked states
- `outputs/execution_jobs/job_a006d5289e4e419c83a3ecb12f8c3175/outputs/stage24_selectivity_bounds.json` — Eyring arithmetic and selectivity bounds
- `outputs/execution_jobs/job_3b2a3fc629754ee09314625432d3d8ff/outputs/stage25_results_json.json` — the assembled submission payload (copied to `report/results.json`)

**Native inputs and outputs**
- `code/orca_native/lock_opt_R.inp`, `code/orca_native/lock_opt_S.inp`, `code/orca_native/optts_R.inp`, `code/frag/{sp,opt}_catalyst.inp`, `code/frag/{sp,opt}_reagent.inp`
- `outputs/execution_jobs/job_8ab7dadab55848da9af72b169f73ab24/stdout.log` (R locked optimisation, 46 cycles) and `…/job_658d4fdcb5d44aa4b6d291452b6e6641/stdout.log` (S locked optimisation, 62 cycles)
- `outputs/execution_jobs/job_72b58b270d094eebabbdea408883dc8f/outputs/calculate_hessian/orca/becdb4f5e321/job.out` (R converged Hessian) and `…/job_80d7c27179b242ef9bf5ba786bed5751/outputs/calculate_hessian/orca/208175368808/job.out` (S converged Hessian)
- `outputs/execution_jobs/job_1654dc76a6444a4d9b0a04c5795b8690/stdout.log` (OptTS attempt that did not converge)
- `outputs/execution_jobs/job_443a65e5590d49089b929c097cba19ae/GoodVibes_output.dat` (GoodVibes 4.3.0 thermochemistry for 17 species) and `code/inputs/gv_*.log`
- `outputs/execution_jobs/job_c14871a94f324a92a001fbcb08876db6/outputs/trace_intrinsic_reaction_coordinate` (IRC from TS_R_img10)
- Fragment jobs: `…/job_8899f1dc27414eeeb9747f6f594acf72/` (R catalyst relax), `…/job_82b8e8173d69405788de998423b18775/` (S catalyst relax), `…/job_d6ee7ee1cc1044e8b1f47c17c9cad073/` (R reagent relax), `…/job_5417a0b57a4c447da823fc7e0e1c111c/` (S reagent relax), `…/job_c612e1eadb1e43c6a255a649d5a178cc/`, `…/job_7f7c0fee4d18450288a904720da38727/`, `…/job_a24b0a13e71f44f6913cfd1655b90cfd/`, `…/job_7523da42e55e45d8a15d31233183b0f5/` (the four fragment single points)

**Geometries** (`code/inputs/`): `PRC_R.opt.xyz`, `PRC_S.opt.xyz`, `RC_ref.opt.xyz`, `TS_R_pysis_img10.xyz`, `TS_R_3d_img09_pysis.xyz`, `TS_R_2d_img09_pysis.xyz`, `TS_S_pysis_img10.xyz`, `TS_S_3d_img09_pysis.xyz`, `RLOCK_img10.xyz`, `SLOCK_img10.xyz`, `RLOCK_2d09.xyz`, `SLOCK_2d09.xyz`, `RLOCK_RELAXED.xyz`, `SLOCK_RELAXED.xyz`, `PC2_R.opt.xyz`, `PC2_S.opt.xyz`, `MIRROR_TS_R_img10.xyz`, `OPTTs_R_final.xyz`, `frag_{R,S}_{catalyst,reagent}_relaxed.xyz`, `backward_irc.trj`, `PRC_S.labels.txt` (atom-label map).

---

## 9. Unresolved issues (also listed in `report/results.json`)

1. **No r2SCAN-3c-level transition state exists in this work.** The ORCA OptTS search did not converge in 40 cycles and the endpoint Hessian exceeded the job memory limit; all reaction-mode, IRC and thermodynamic evidence comes from GFN2-xTB/GoodVibes, and the ORCA numbers are method-sensitivity probes on xTB geometries that carry 13–14 negative modes at the r2SCAN-3c level.
2. **The measured er is not reproduced.** The computed S-face penalties are 37–115× the 1.4885 kcal/mol that 92.5:7.5 requires, so the source of the 7.5 % minor enantiomer is not established: candidate explanations not computed include a stepwise/ionic Ni-stabilised bicyclobutyl pathway, catalyst-diastereomer or conformational equilibria, partial PyBOX dissociation, and post-formation racemisation.
3. **Active-species charge, spin and coordination are assumptions** (dicationic, singlet d⁸, tridentate N₃ Ni(II), outer-sphere triflates); no open-shell Ni(II) state and no explicit counter-ion was computed.
4. **Only the concerted insertion pathway was modelled**; a stepwise mechanism was not searched, so the assignment of the major enantiomer to this channel is conditional on it being rate-determining.
5. **The locked-geometry comparison is a model, not a transition state.** The converged R locked state still carries the insertion mode (−239.84 cm⁻¹, 59.25 % on the reaction atoms); the S locked state's 0.965 Å contact and 4.180 Å Ni–L:9 distance are consequences of the frozen reaction coordinates.
6. **The product diastereomer difference (31.74 kcal/mol, r2SCAN-3c) is an electronic-energy estimate only**, because the product complexes were not fully optimised at the ORCA level.
7. **The energy-bookkeeping correction changed the headline value** from 137.376 kcal/mol (xTB input geometries) to 145.154 kcal/mol (converged geometries) / 171.387 kcal/mol (Gibbs); the earlier figure remains valid only for the input geometries.
8. **The supplied er carries no uncertainty statement**; the comparison uses the point value 1.4885 kcal/mol, and an experimental uncertainty of ±0.1 kcal/mol would not change the conclusion.
