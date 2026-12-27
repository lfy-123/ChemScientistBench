# Zn/proline-catalysed Cadiot–Chodkiewicz coupling of *p*-tolylacetylene with bromo(phenyl)acetylene

**Paper ID:** `paper_cfff299c39d69520` · **Mode:** method-guided reproduction (computational reaction mechanism)
**Level of theory:** r2SCAN-3c / CPCM(ethanol), ORCA 6.1.1, `Opt`/`TightOpt` + `Freq` (quasi-RRHO), 298.15 K, 1 atm ideal-gas standard state.
**Primary data file:** `outputs/profile.json` (produced by `code/analyze_profile_v2.py`, job `job_691909fcd8dc45a5a432af8554f9373f`).

---

## 1. What was asked and what was computed

The system (`data/system.json`) is the Cs₂CO₃-mediated coupling of *p*-tolylacetylene (R1, HC≡C–C₆H₄–CH₃) with bromo(phenyl)acetylene (R2, BrC≡C–C₆H₅) using ZnEt₂ and L-proline in ethanol at 125 °C (reported at 298.15 K, 1 atm). The computed path is a **finite** one:

1. catalyst formation from the ZnEt₂ / L-proline inventory,
2. terminal-alkyne activation → zinc acetylide,
3. C–C coupling / bromide transfer → 1,3-diyne,
4. product release, retaining an identified zinc fragment.

Catalyst regeneration and cycle closure were deliberately **not** computed.

Every free energy below is a difference of ORCA "Final Gibbs free energy" values (`ΔG = ΣνⱼGⱼ × 627.5095`). Every reaction was checked to be atom-balanced from the compositions parsed out of the final geometries (11/11 steps balanced; 9/9 common-reference states balanced).

---

## 2. Which zinc/proline species is supported

| Candidate | Formula | ΔG of formation | Note |
|---|---|---|---|
| **Zn(prolinate)₂, κ²-O,O** | C₁₀H₁₆N₂O₄Zn | **−57.8** | Zn–O 2.03/2.05/2.07/2.08 Å, Zn–N 4.72/4.73 Å; Mulliken Zn +0.97 |
| Zn(prolinate)₂, designed κ²-N,O | C₁₀H₁₆N₂O₄Zn | −51.3 | relaxes to Zn–N **4.57/4.72 Å** → not an N,O chelate |
| EtZn(prolinate) (1:1 route) | C₇H₁₃NO₂Zn | −32.0 | Zn–C(ethyl) 1.95 Å, κ²-O,O prolinate |
| "Zn(0)(proline)₂" candidate | C₁₀H₁₈N₂O₄Zn | +15.7 *vs* Zn(prolinate)₂ + H₂ | contains **O–H 0.98 Å and Zn–H 1.54 Å** → Zn(II) bis(prolinate)/H₂ adduct, not Zn(0) |

Formation reaction (both ethyl groups and both ligand protons accounted for):

```
ZnEt2 + 2 L-proline  ->  Zn(prolinate)2 (kappa2-O,O) + 2 C2H6      dG = -57.8 kcal/mol
```
products and reactants both C₁₄H₂₈N₂O₄Zn.

**Conclusion (CL01/CL02).** The supported catalyst is Zn(II) bis(L-prolinate) in a carboxylate-chelated O,O form. The amine-bound N,O chelate is not a minimum at this level, and no genuine reduced-zinc species was found: the only minimum at the Zn(0)/neutral-proline composition is a dihydrogen/hydride adduct. The oxidative-addition → acetylide transfer → reductive-elimination alternative therefore has **no computed connection evidence** and is not carried forward. Zn remains formally Zn(II) throughout by ligand/electron bookkeeping; Mulliken charges (+0.48 to +1.19 e) are consistent with that but are not used as the formal assignment.

---

## 3. Terminal-alkyne activation

```
Zn(prolinate)2 + HC#CTol                                 -> Zn(prolinate)(C#CTol) + L-proline      dG = +10.9 kcal/mol
Zn(prolinate)2 + HC#CTol + Cs2CO3                        -> Zn(prolinate)(C#CTol) + Cs(prolinate) + CsHCO3   dG = -13.0 kcal/mol
Zn(prolinate)2 + HC#CTol                                 -> Zn(prolinate)(L-proline)(C#CTol)       dG = +10.1 kcal/mol
```

The acetylide product is **three-coordinate** Zn: two carboxylate O (2.07, 2.04 Å) and the alkynyl C (1.93 Å); the pyrrolidine N–H is retained and neither ligand carries a carboxyl proton (Mulliken Zn +0.53). The proton inventory therefore closes only if the departing proline is protonated (neutral variant) or if Cs₂CO₃ takes the proton to CsHCO₃ while Cs(prolinate) leaves (carbonate variant). The two descriptions of the activation product — dissociated proline (+10.9) and the O-protonated adduct (+10.1) — differ by less than the method error, which is why the local barrier is reported against the coupling precursor rather than against either activation product.

**No saddle exists on the scanned proton-transfer coordinate.** A 10-point relaxed scan of the O(carboxylate)···H(terminal alkyne) distance (3.05 → 0.98 Å) rises **monotonically**:

| r(O···H) / Å | 3.05 | 2.82 | 2.59 | 2.36 | 2.13 | 1.90 | 1.67 | 1.44 | 1.21 | 0.98 |
|---|---|---|---|---|---|---|---|---|---|---|
| ΔE / kcal mol⁻¹ | 0.00 | 0.16 | 0.60 | 1.56 | 3.23 | 4.95 | 6.55 | 9.60 | 13.29 | 16.13 |

C–H lengthens 1.072 → 2.010 Å while O–H shortens to 0.98 Å (C–H···O angle at the steepest point 172.9°). Two independent `OptTS` attempts (a constraint-built guess and the scan maximum) both failed to converge along this valley, with initial Hessians showing 2–17 negative eigenvalues. The activation is therefore reported as a **barrierless-in-shape proton relocation whose cost is its reaction free energy** (+10.9 kcal/mol neutral, −13.0 kcal/mol with the carbonate reservoir), with the caveat that a saddle could exist off the one-dimensional scan path.

---

## 4. C–C coupling and the diyne

```
Zn(prolinate)(C#CTol) + BrC#CPh  ->  Zn(prolinate)Br + CH3-C6H4-C#C-C#C-C6H5      dG = -54.3 kcal/mol
```

A relaxed scan of the forming C(sp)–C(sp) distance (2.40 → 1.36 Å, six constrained points) shows a clean maximum at **1.98 Å**; an independent `Freq` at that unrelaxed maximum gives one imaginary mode at −424.98 cm⁻¹. `OptTS` started from the maximum converged in 11 cycles to a genuine first-order saddle:

* **one** imaginary mode, **−386.95 cm⁻¹**;
* mode composition: 0.374 on the alkynyl carbon C25, 0.534 on the brominated carbon C34 → **91 % of the mode on the two forming sp carbons**;
* geometry at the saddle: C25–C34 **2.06 Å**, C34–Br **1.87 Å**, Zn–C25 1.92 Å, Zn···Br **3.05 Å** — the new C–C bond is half formed while Br is still bound to C34 and has *not* yet moved to Zn. C–C formation and bromide transfer are therefore concerted but not synchronous.

Product connectivity (optimised, TightOpt + DefGrid3, zero imaginary modes): p-tolyl-C(ipso) 1.412 Å – C7≡C8 **1.222 Å** – C8–C9 **1.347 Å** (new central single bond) – C9≡C10 **1.221 Å** – C10–C(ipso phenyl) 1.413 Å, with three H on the methyl carbon. That is the mapped unsymmetrical 1,3-diyne **p-Tol–C≡C–C≡C–Ph**.

Product release from the second-shell adduct:

```
Zn(prolinate)Br...diyne  ->  Zn(prolinate)Br + diyne     dG = -6.3 kcal/mol
```
(adduct: Zn···C25 2.37 Å with both C≡C bonds intact, no imaginary mode). The **retained zinc species is Zn(prolinate)Br** (κ²-O,O prolinate + Br on Zn, Mulliken Zn +1.00), which carries the ligand and halide inventory.

**Zinc oxidation state.** Formal Zn(II) from the start (ZnEt₂) to the end (Zn(prolinate)Br); the acetylide stays Zn(II) with the alkynyl as an anionic X-type ligand. No Zn(I)/Zn(0) state appears anywhere on the computed path.

---

## 5. Balanced profile at 298.15 K (common reference)

Reference inventory: **Zn(prolinate)₂ + HC≡C–C₆H₄–CH₃ + BrC≡C–C₆H₅** (C₂₇H₂₉BrN₂O₄Zn; every state below was checked to have exactly this composition once the free molecules it carries are included).

| State | ΔG / kcal mol⁻¹ |
|---|---|
| Zn(prolinate)₂ + HC≡CTol + BrC≡CPh | 0.0 |
| Zn(prolinate)₂···HC≡CTol pre-complex | +2.8 |
| Zn(prolinate)(C≡CTol) + L-proline | +10.9 |
| Zn(prolinate)(L-proline)(C≡CTol) (O-protonated) | +10.1 |
| Zn(prolinate)(C≡CTol)···BrC≡CPh encounter + L-proline | +17.4 |
| **TS2 (C–C coupling / Br transfer) + L-proline** | **+39.4** |
| Zn(prolinate)Br + diyne + L-proline | −43.5 |
| Zn(prolinate)Br···diyne + L-proline | −37.1 |
| Zn(prolinate)(C≡CTol) + Cs(prolinate) + CsHCO₃ (carbonate reservoir) | −13.0 |
| Zn(prolinate)Br + diyne + Cs(prolinate) + CsHCO₃ (carbonate reservoir) | −67.3 |

Whole finite path from the precatalyst mixture: **−101.3 kcal/mol** (neutral proline variant) or **−125.1 kcal/mol** (carbonate reservoir variant).

---

## 6. Principal activation demand: local barrier versus common-reference height

| Quantity | Value |
|---|---|
| Local barrier, G(TS2) − G(encounter complex) | **21.9 kcal/mol** |
| Height above the common reference, G(TS2 + proline) − G(Zn(prolinate)₂ + HC≡CTol + BrC≡CPh) | **39.4 kcal/mol** |
| TS2 relative to the separated coupling reactants | 28.5 kcal/mol |
| Bromoalkyne association penalty (separated → encounter) | **+6.6 kcal/mol** |
| Activation step (Zn(prolinate)₂ + alkyne → acetylide + proline) | **+10.9 kcal/mol** |

The **C–C coupling step carries the principal activation demand** of the tested product-forming transformations: it is the only step for which a converged saddle exists, and its 21.9 kcal/mol local barrier is by far the largest intermediate-referenced barrier (activation has no barrier at all on the scanned coordinate; release costs 6.3 kcal/mol).

The **17.4 kcal/mol gap** between the two numbers is fully accounted for by the two off-path penalties that the common reference contains but the local barrier does not:

```
39.4 (common reference)  =  21.9 (local barrier)
                          + 10.9 (endergonic activation: reference -> acetylide + proline)
                          +  6.6 (unfavourable bromoalkyne association into the encounter complex)
                          = 39.4 ✓
```

Interpretation: the local barrier answers *"how hard is the bond-making event from its own precursor"*; the common-reference height answers *"how high must the system climb from the starting catalyst/reactant mixture"*. Because the activation step is uphill and the encounter complex is not even bound, the second is much larger. Using the 39.4 kcal/mol figure as an apparent rate parameter would additionally require an explicit population/activity assumption for the catalyst + free-alkyne reference, which is not made here.

---

## 7. Conditional temperature effect (298.15 K vs 398.15 K)

Eyring model: `k(T) = κ (k_B T / h) exp(−ΔG‡/RT)`, with `ΔG‡ = 21.9 kcal/mol` (the computed local coupling barrier) **held constant** at both temperatures, `κ = 1`, unit activity of the encounter complex, and a unimolecular step so that `t₁/₂ = ln 2 / k`.

| T / K | k / s⁻¹ | t₁/₂ |
|---|---|---|
| 298.15 | 5.3 × 10⁻⁴ | 1.3 × 10³ s (0.36 h) |
| 398.15 | 7.7 | 0.090 s (2.5 × 10⁻⁵ h) |

Rate ratio 398/298 = **1.4 × 10⁴**, i.e. the 100 K increase accelerates the elementary coupling step by about four orders of magnitude.

**This is a conditional illustration, not a computed 398 K quantity.** No 398.15 K frequencies or thermal corrections, no temperature-dependent dielectric, and no activity coefficients were computed; ΔG‡(T) was *not* derived from thermal terms. The numbers are elementary-step timescales, **not** a measured rate, a steady-state turnover frequency, or a catalytic-cycle energy span. If the 39.4 kcal/mol common-reference height were used instead, the same formula would give 8.9 × 10⁻¹⁷ s⁻¹ at 298 K and 2.1 × 10⁻⁹ s⁻¹ at 398 K, but only under an additional (unjustified) assumption that the reference state is fully populated.

---

## 8. Validation and known weaknesses

**Checks that passed**
* All 11 reaction steps atom-balanced; all 9 common-reference states balanced against the reference inventory.
* All 23 species used are closed-shell singlets (charge 0, multiplicity 1), SCF converged, ORCA terminated normally.
* All minima free of imaginary modes, except two explicitly flagged shallow minima with |ν| < 15 cm⁻¹ (Zn(prolinate)(C≡CTol) −11.0; O-protonated adduct −10.7) that are torsional librations.
* Coupling saddle: exactly one imaginary mode, correct mode character, cross-checked by an independent `Freq` at the unrelaxed scan maximum.

**Failures and how they were handled**

| Attempt | Outcome | Action |
|---|---|---|
| First "diethylzinc"/"EtZn(prol)" builders | Zn + ethane adducts (odd electron count) | rebuilt ethyl as C₂H₅; re-optimised |
| Zn(prolinate)(C≡CTol), TightOpt DefGrid3 | numerically corrupt Hessian (−8.7 × 10⁵ cm⁻¹) | discarded; used `Freq`-only on the converged geometry |
| Diyne first optimisation | soft −19 cm⁻¹ torsional mode | TightOpt + DefGrid3 → clean minimum |
| Activation `OptTS` (constraint guess) | 17 negative Hessian eigenvalues, drifted, no convergence | cancelled after 71 cycles |
| Activation `OptTS` (scan maximum) | 2–3 negative eigenvalues, no convergence | cancelled; consistent with "no saddle on this path" |
| Coupling `OptTS` (constraint guess) | 14 negative Hessian eigenvalues | superseded by scan-based search |
| Pre-coupling `Opt` | gradient converged, displacement criterion not met in 141 cycles | `Freq` on that geometry: no imaginary mode → genuine minimum |
| Activation scan | 10/10 points completed, then ORCA aborted in the trailing PROPERTIES step | last energy and geometry had already been stored; used |
| Coupling scan (2.40 → 1.36 Å) | last point (1.36 Å) not converged, job cancelled | maximum at 1.98 Å already identified |

**Limitations**
* r2SCAN-3c + CPCM continuum; no explicit ethanol, no counter-ion pairing/aggregation; several kcal/mol uncertainty, most important for the endergonic activation step.
* Ideal-gas 1 atm standard state with quasi-RRHO; no conversion to a 1 M reference and no activity coefficients for the Cs salts.
* No IRC for the coupling saddle; connection rests on the relaxed scan, the encounter complex at 4.08 Å and the product side of the scan.
* The activation step has no saddle on the scanned coordinate only; a saddle could exist off that path.
* Two soft minima (|ν| < 15 cm⁻¹) carry numerically soft torsional modes.
* The 398.15 K estimate holds ΔG‡ fixed; no 398 K thermal corrections were computed. No TOF, no catalytic cycle, no catalyst regeneration.
* The carbonate-assisted activation is a thermodynamic reservoir comparison, not a located base-assisted transition state.

---

## 9. Evidence index

| Artefact | Path |
|---|---|
| Parsed profile, atom balances, scans, barriers, Eyring | `outputs/profile.json` |
| Analysis program | `code/analyze_profile_v2.py` |
| ORCA outputs (23 species) | `outputs/orca_logs/*.log` |
| Final geometries | `code/freq/*.xyz` |
| ORCA input decks | `code/dft/*.inp`, `code/scan/*.inp`, `code/ts2b/*.inp`, `code/freqmax/*.inp` |
| Relaxed-scan point geometries | `outputs/scans/*.xyz` |
| Rejected / non-converged outputs | `outputs/failed_numeric/*.log` |
| Structure builders | `code/build_structures_v2.py`, `code/build_ethylzinc.py`, `code/build_saddles.py` |

Full machine-readable models, operations (with job IDs), artefacts (with SHA-256), results, claims, validations and limitations are in `report/results.json`.