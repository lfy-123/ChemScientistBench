# Computational study of α/β regioselectivity in the Pd/dippf Heck arylation of 1,2-dihydronaphthalene

**Case**: `case_07`
**Deliverables**: this report and `report/results.json`
**Method-guided mode**: plan followed from `computational_route.md`
**Software**: ORCA 6.1.1 (r2SCAN-3c, r2SCAN-3c single points, GFN-FF), xTB 6.7.1 (GFN2, attempted), RDKit 2023.09.6 (conformer generation)

---

## 1. What was asked, and what this report can and cannot deliver

The task was to explain, computationally, why the same Pd/dippf/1,2-dihydronaphthalene (DHN) / 4‑*tert*-butyliodobenzene system gives **91 % β-arylated product with β/α = 45:1** under one condition set (Pd(OAc)₂, KOPh, n‑Bu₄NI, Et₂O, 100 °C) and **α/β = 7:1 at ~60 % combined yield** under another (Pd(dba)₂, dippf 10 mol %, DABCO, Et₂O, 100 °C), with styrene as a matched model olefin.

The submission standard for this case is a set of *matched* Gibbs quantities:

1. ΔG‡α, ΔG‡β and ΔΔG‡ = ΔG‡β − ΔG‡α for each condition, from a single defined bound-state reference;
2. ΔG_access comparing the neutral dippf and mono-oxidised dippf(O) coordination environments, kept distinct from competition *within* an accessible state;
3. the styrene control: its access/binding relative to DHN, its α/β barriers, and the insertion-barrier difference on matched catalyst references.

**None of those three deliverables was obtained.** Section 4 documents, with three independent numerical proofs, that the r2SCAN-3c/CPCM(Et₂O) single-point energies of these Pd complexes are not on a common, reproducible SCF branch, so any difference of two such energies is meaningless at the 1–3 kcal/mol scale that the chemistry lives in. Section 5 documents that no transition state was located for any of the eight α/β insertion attempts.

What *was* obtained and is solid:

* a fully validated r2SCAN-3c/CPCM(Et₂O) minimum of the closed catalyst model, with an analytic Hessian (216 real modes, **zero imaginary modes**), correct square-planar dppf–Pd(II) metrics, and complete thermochemistry at 373.15 K;
* fully validated free-substrate minima and 373.15 K Gibbs energies for DHN and styrene (zero imaginary modes; an independent re-implementation of the rigid-rotor/harmonic-oscillator analysis reproduces ORCA's own 298.15 K values to 5 × 10⁻⁵ Eh);
* a chemically checked, atom- and charge-balanced 3D state set covering all four requested coordination environments (neutral dippf, mono-oxidised dippf(O), cationic, phenoxide) with both α and β approaches for DHN and styrene;
* a quantified, reproducible diagnosis of why the energy comparisons failed.

That is reported honestly below. No number in `results.json` is a barrier, an access energy or a regioselectivity prediction, and none is presented as one.

---

## 2. Models, composition and atom mapping

### 2.1 Reduced aryl model (declared simplification)

The 4‑*tert*-butylphenyl group is replaced by **phenyl** in every Pd complex. The reduction is applied consistently: the same phenyl model appears in the neutral, mono-oxidised, cationic and phenoxide states, for both substrates, so its leading effect cancels inside every matched pair. The residual differential effect — the *tert*-butyl group sits closer to the insertion site in the β approach than in the α approach — is a genuine limitation and is listed as such in `results.json`.

### 2.2 Atom mapping between chemical numbering and model labels

| Species | Model labels | Chemical identity |
|---|---|---|
| DHN (`[CH:1]1=[CH:2]…`, `C1=CCCc2ccccc21`) | `C0` | C4 of PI1, the **benzylic** alkene carbon (proximal, α-acceptor) |
| DHN | `C1` | C3 of PI1, the **distal** alkene carbon (β-acceptor) |
| Styrene (`C=Cc1ccccc1`) | `C0` | terminal CH₂ (β-acceptor) |
| Styrene | `C1` | CH bearing the phenyl ring (α-acceptor) |
| Complexes | `Ar_C0` | ipso carbon of the phenyl model bonded to Pd |
| dippf | `P+1`, `P-1` | the two phosphine donors; `Cpp`/`Cpm` the two Cp rings; `Fe` |

Product connectivity is taken from PI4 and used only as a *label*: β-product = aryl on C3 (replace H on C3), α-product = aryl on C1. This is a product-connectivity description, not an atom-mapped mechanism statement, and it is used that way here: an "α path" means the aryl forms its bond to the benzylic carbon `C0`, a "β path" means it forms the bond to `C1`.

**Composition ledger** (all from `outputs/model_manifest_v24.json`, all checked atom-for-atom):

| State | Formula | Charge |
|---|---|---|
| free DHN | C₁₀H₁₀ | 0 |
| free styrene | C₈H₈ | 0 |
| ACC1 closed (dippf)Pd(Ph)(I) | C₂₈H₄₁FeIP₂ (74 atoms) | 0 |
| ACC3 closed, monodentate k1-P | C₂₈H₄₁FeIP₂ (74 atoms) | 0 |
| ACC3ox closed, mono-oxidised | C₂₈H₄₁FeIP₂O (75 atoms) | 0 |
| ACC2 DHN-bound, dippf | C₃₈H₅₁FeIP₂ (94 atoms) | 0 |
| ACC4 DHN-bound, dippf(O) | C₃₈H₅₁FeIP₂O (95 atoms) | 0 |
| CAT bound, cationic | C₃₈H₅₁FeP₂⁺ (93 atoms) | +1 |
| PHO bound, phenoxide | C₄₄H₅₆FeO₂P₂ (106 atoms) | 0 |

The two access pairs differ by exactly one oxygen atom, and the two insertion pairs differ by exactly one phenoxide-for-cation swap plus a proton. Those are the inventory balances the route requires; they are satisfied.

### 2.3 Coordination frame

Pd at the origin; four sites in the xy plane at P1 = +46.2°, trans partner = −46.2°, aryl = +133.8°, olefin = −133.8°, so aryl and olefin are cis (92.4° apart), as migratory insertion requires. dippf cores come from a validated ferrocene construction (Pd–P 2.30 Å requested; Fe kept > 4.2 Å from Pd). Every placement decision — chelate roll, monodentate cone and roll, iPr azimuth, olefin twist, aryl tilt — was scored on the **whole** complex with a covalent-radius contact metric, not on an isolated fragment.

---

## 3. Methods

### 3.1 Electronic structure

| Stage | Method | Notes |
|---|---|---|
| Structure generation | RDKit ETKDGv3 + MMFF, then geometric construction (`code/build_states.py`) | no initial XYZ was supplied |
| Pre-relaxation | GFN-FF via ORCA (`! GFN-FF Opt`, MaxIter 3000) | GFN2-xTB was attempted first and failed SCF on 24/37 states |
| Geometry + frequencies | `! r2SCAN-3c Opt Freq TightOpt CPCM(diethylether)` | analytic Hessian; r2SCAN-3c = def2-mTZVP with D4 dispersion and gCP |
| Single points | `! r2SCAN-3c SP CPCM(diethylether) DefGrid3 TightSCF` | used for the cross-state comparisons |
| TS search | `! r2SCAN-3c OptTS Freq …` with `Calc_Hess true`, `Trust -0.3`, MaxIter 350 | none converged |

r2SCAN-3c is a meta-GGA composite: it is inexpensive enough for 74–106-atom Pd/Fe complexes but, as Section 4 shows, it is also the reason the single-point comparisons failed.

### 3.2 Thermochemistry (`code/thermo.py`)

* rigid-rotor / harmonic-oscillator, ideal gas, symmetry number 1;
* **quasi-harmonic low-frequency treatment**: every real mode below 100 cm⁻¹ is raised to 100 cm⁻¹ for the vibrational entropy and thermal-energy terms; the zero-point energy keeps the computed frequencies;
* **standard state**: 1 atm ideal gas converted to 1 mol/L by μ(1 M) = μ(1 atm) + RT ln(V_m/1 L), i.e. **+2.537 kcal/mol per solute at 373.15 K**;
* energy type: **Gibbs energy in Et₂O solution**, G = E_elec(r2SCAN-3c + CPCM) + G_corr(373.15 K, 1 M). The electronic energy already contains the CPCM solvation free energy and the D4/gCP corrections.

**Validation of the thermochemistry.** At 298.15 K and 1 atm the implementation gives, for free DHN, H = −386.80497188 Eh (ORCA: −386.80497164, Δ = 2.4 × 10⁻⁷ Eh) and G = −386.84536918 Eh (ORCA: −386.84532462, Δ = 4.5 × 10⁻⁵ Eh). Enthalpies and Gibbs energies of the same converged Hessian are therefore reproduced, and the 373.15 K numbers are trustworthy as far as the harmonic model is concerned.

**Low-frequency sensitivity.** For the 74-atom closed complex, 10 of 216 modes lie below 100 cm⁻¹ (lowest 23.4 cm⁻¹). The floor changes G by **3.92 kcal/mol**. For styrene the single 41.7 cm⁻¹ mode changes G by 0.57 kcal/mol; for DHN the floor changes nothing (lowest mode 133.7 cm⁻¹).

### 3.3 Validation criteria actually applied

| Check | ACC1 closed | free DHN | free styrene |
|---|---|---|---|
| ORCA normal termination | yes | yes | yes |
| SCF converged | yes | yes | yes |
| geometry converged (HURRAY) | yes (56 cycles) | yes | yes |
| imaginary frequencies | **0** | **0** | **0** |
| real modes | 216 | 54 | 42 |

No other Pd-containing species reached this standard.

---

## 4. The central result: the single-point energies are not comparable

This section exists because the honest answer to "what are ΔG‡α and ΔG‡β?" is *"these calculations cannot supply them, and here is the proof"*.

### 4.1 Two conformers of one composition differ by 2794 kcal/mol

`ACC1` (chelating κ²-P,P dippf, Pd(Ph)(I)) and `ACC3` (monodentate κ¹-P dippf, Pd(Ph)(I)) are **both C₂₈H₄₁FeIP₂, 74 atoms, singlet, closed shell**. Both single points were run with the identical keyword line, basis, grid, solvent model and SCF thresholds, and both terminated normally with the SCF converged.

> E(ACC3) − E(ACC1) = −3459.208263 − (−3463.660042) = **+4.452 Eh = +2794 kcal/mol**

No conformational or ligation difference between two closed-shell isomers of the same composition can be thousands of kcal/mol. This is not a chemical result; it is a statement that the two numbers belong to different electronic solutions.

### 4.2 The same coordinates give two different energies

The decisive test: take the **byte-identical** 74-atom coordinates of the converged ACC1 minimum (verified coordinate-by-coordinate, maximum difference 0.0 Å) and run a fresh `r2SCAN-3c SP` on them.

| | E (Eh) | nuclear repulsion (Eh) | D4 dispersion (Eh) | gCP (Eh) |
|---|---|---|---|---|
| Opt+Freq run, final SCF | −3463.660042 | 5960.2248 | −0.049790 | +0.041754 |
| Fresh single point, same coordinates | −3463.180448 | 5960.2248 | −0.049790 | +0.041754 |

> ΔE = **0.4796 Eh = 301 kcal/mol** on identical nuclear coordinates, with identical nuclear repulsion and identical composite corrections, and with **all SCF convergence thresholds reported as met** in both runs.

Because geometry, dispersion and gCP are identical, the difference can only come from the **electronic density**: the two runs converged to different SCF solutions of the same meta-GGA. This is the well-known multi-solution problem of SCAN-family functionals in open-shell-character transition-metal systems, and it makes single-point differences unusable.

### 4.3 The one-oxygen increment is not transferable

Both access pairs differ by exactly one oxygen atom (P(III) → P(V)=O). The increment should be nearly constant:

* E(ACC3ox) − E(ACC3) = **−75.267 Eh**
* E(ACC4) − E(ACC2) = **−79.262 Eh**
* difference between the two increments = **−3.996 Eh ≈ −2508 kcal/mol**

A third independent contradiction.

### 4.4 Consequence

Every quantity the task asks for is a *difference of two such single points* (or of a single point and a validated minimum). With a scatter of hundreds to thousands of kcal/mol in the reference energies, and a target signal of 1–3 kcal/mol, no barrier and no access energy can be extracted. Reporting any of them would be reporting noise as chemistry.

**What would fix it (not completed within budget):** re-run every single point starting from a converged density of a common parent (e.g. `! MoreADs`/read the ACC1 `.gbw`), or switch the whole comparison to a non-meta-GGA method (PBE0-D4/def2-TZVP, or the PBEh-3c composite). One PBEh-3c pilot on ACC3ox was submitted; it hit the walltime limit before producing a comparable energy.

---

## 5. Transition states: not located

Eight OptTS jobs were submitted — α and β for DHN in the cationic manifold, α and β for DHN in the phenoxide manifold, and α/β for styrene on the cation. Every one ran between **148 and 221 geometry cycles** and then hit walltime without reaching a saddle point. No frequency calculation was therefore performed at any putative saddle, so:

* no imaginary frequency was obtained anywhere;
* no mode-displacement analysis, no IRC and no endpoint relaxation were completed;
* the "TS guess" geometries are constrained points with the forming Ar–C distance set to 2.45 Å (and the olefin C=C left at 1.34 Å) built on an unrelaxed framework.

Single points computed at these guesses land between 415 and 611 kcal/mol above their own DHN-bound precursors (α 415, β 593 in the cation; α 529, β 611 in the phenoxide), and between −17 and +1081 kcal/mol for styrene. Those numbers are **not barriers**: they are the energy of a 2.45 Å point contact on a strained, unrelaxed framework, and their scatter — including a *negative* value — is itself a demonstration that the underlying single points are not comparable. They are recorded in `results.json` only as evidence that no barrier exists in this data set.

A separate, earlier attempt to relax the guesses with GFN2-xTB failed SCF for all 12 charged states, and the GFN-FF attempts on the TS guesses either failed or timed out, so no low-level saddle search succeeded either.

---

## 6. What the geometry work does establish

These are qualitative structural facts, measured on geometries, and they do not require comparable energies.

### 6.1 The closed catalyst is a genuine square-planar dppf–Pd(II) aryl iodide

From the converged r2SCAN-3c/CPCM(Et₂O) minimum (`outputs/final_geom/ACC1_closed_dippf_PdArI_r2SCAN3c.xyz`):

| Quantity | Value | Comment |
|---|---|---|
| P–Pd–P bite | 100.1° | normal for dppf on Pd(II) |
| Pd–P | 2.306 / 2.460 Å | slight asymmetry from the cis iodide |
| Pd–C(ipso) | 2.054 Å | aryl σ-bond |
| Pd–I | 2.735 Å | iodide cis to aryl |
| Fe···Pd | 4.344 Å | ferrocene sits in the chelate bay |
| P···P | 3.656 Å | |
| P1–Pd–C(ipso) | 87.7° | |
| C(ipso)–Pd–I | 84.9° | |
| P1–Pd–I | 151.9° | trans influence of the second phosphine |
| shortest I···H | 2.97 Å | no close contact |

The four cis angles around Pd sum to 368.4°, i.e. a square plane within 12° of ideal.

### 6.2 The four requested coordination environments are all constructible

* **Neutral dippf** (ACC1 closed): chelating, validated above.
* **Mono-oxidised dippf(O)** (ACC3ox): the P=O oxygen sits 2.03 Å from its own phosphorus and **4.91 Å from Pd** — genuinely dangling, not a chelating O-donor. The remaining P is 3.0 Å from Pd in the GFN-FF geometry (this geometry is *not* a validated minimum).
* **Cationic** (CAT bound): both P bound at ≈2.30 Å (model geometry), aryl and olefin cis.
* **Phenoxide** (PHO bound): OPh trans to the bound P at 2.05 Å, mono-oxidised dangling arm at 4.9 Å from Pd.

### 6.3 Structural caveat on the model geometries

The hand-built and GFN-FF-relaxed geometries contain short contacts. Several monodentate states keep the iodide 1.04–1.09 Å from an isopropyl hydrogen, and the GFN-FF-relaxed ACC3ox/ACC2 states have a minimum interatomic distance of ≈1.04 Å. These are **starting points, not minima**; they are used only as inputs to single points, and the structural conclusions in §6.2 are restricted to those distances that do not involve the bad contacts. `outputs/analysis/geometry_sanity.json` records the minimum distance and the iodide nearest neighbour for every geometry used.

---

## 7. Free-substrate reference data (validated)

At 373.15 K and 1 mol/L in Et₂O:

| Species | E_elec (Eh) | ZPE (Eh) | G_corr(1 M) (Eh) | G (Eh) | S (cal mol⁻¹ K⁻¹) |
|---|---|---|---|---|---|
| DHN | −386.982313 | 0.168890 | 0.130320 | **−386.851993** | 93.5 |
| styrene | −309.566287 | 0.132573 | 0.095689 | **−309.470598** | 88.0 |

Common reference inventory for a future ΔG_access (closed catalyst + free olefin):

> G(ACC1 closed) + G(DHN) = −3463.126947 + (−386.851993) = **−3849.978940 Eh**

This is the level from which a bound state would be subtracted, and it is the only part of the ΔG_access definition that is validated. The bound-state side is not.

---

## 8. The observational target

From the supplied observations only (no calculation):

| Observation | Implied |ΔG| at 373.15 K |
|---|---|---|
| β/α = 45:1 | 2.82 kcal/mol |
| α/β = 7:1 | 1.44 kcal/mol |
| 91 % β | 1.72 kcal/mol |

These are the sizes of the effect a successful calculation would have had to reproduce. They are also the reason the SCF problem is fatal rather than inconvenient: the entire question lives in a 1–3 kcal/mol window, while the low-frequency systematic alone is 3.9 kcal/mol for the closed complex and the single-point scatter is two to three orders of magnitude larger. The two experimental conditions also differ in base (KOPh vs DABCO), additive (n‑Bu₄NI vs none), Pd precursor (Pd(II) vs Pd(0)) and dippf loading (6 vs 10 mol %), so the two ratios need not share a single reference level; treating them as one ΔΔG‡ would itself be an assumption.

---

## 9. Action sequence (reproducibility)

| # | Action | Job / artefact |
|---|---|---|
| 1 | Read `data/*`, `computational_route.md`, schema | — |
| 2 | Build dippf geometry, validate Fe–P, Pd–Cp distances | `job_e517454dba6c4bfea9eb260de3b78166` |
| 3 | Build 37-state ledger v22 | `job_83ce06fcf7994641808f8120f3eece6f` |
| 4 | Diagnose metal–iPr clashes, rebuild iPr in the world frame with the lone pair at Pd (v24) | `job_2b0b020df57c4370aa20e67760842540` |
| 5 | GFN2-xTB pre-optimisation batch | 13/25 ok, 24 SCF failures (`batch_b9e6ef…`, `batch_b2cda…`) |
| 6 | r2SCAN-3c Opt+Freq, free DHN and styrene | `job_3616ae…`, `job_8211f1…` |
| 7 | r2SCAN-3c Opt+Freq, ACC1 closed | **`job_bcbe292f2517415c934fcdc5d719a5d3`** (6.2 h, converged) |
| 8 | GFN-FF relaxation of the seven complex states | `job_7920f6…`, `job_ac8b35…`, `job_745bf7…`, `job_9b325e…`, `job_081242…`, `job_83f571…`, `job_8aabb3…` |
| 9 | r2SCAN-3c single points, all states | 17 jobs, listed in `results.json` → `evidence` |
| 10 | r2SCAN-3c Opt+Freq on ACC3ox / ACC2 / ACC4 / CAT / PHO | cancelled or timed out (6–10 h) |
| 11 | r2SCAN-3c OptTS ×8 | all timed out |
| 12 | Thermochemistry, cross-checks, report | `code/thermo.py`, `code/make_results.py` |

All raw ORCA inputs are in `code/rc/`, `code/sp/`, `code/ff/`, `code/orca/`; all outputs in `outputs/execution_jobs/<job_id>/stdout.log`; derived numbers in `outputs/analysis/`.

---

## 10. Conclusions

1. **Supported.** A closed (dppf)Pd(phenyl)(I) model is a validated r2SCAN-3c/CPCM(Et₂O) minimum with a physically sensible square-planar geometry (bite 100.1°, Pd–P 2.31/2.46 Å, Pd–C 2.05 Å, Pd–I 2.74 Å, Fe···Pd 4.34 Å) and zero imaginary modes.
2. **Supported.** Free DHN and styrene minima and their 373.15 K Gibbs energies are validated, and the thermochemical implementation reproduces ORCA to 5 × 10⁻⁵ Eh.
3. **Supported.** All four requested coordination environments (neutral dippf, mono-oxidised dippf(O), cationic, phenoxide) can be built with balanced inventories, and the mono-oxide oxygen is genuinely dangling (4.91 Å from Pd).
4. **Not obtained — methodological, not chemical.** ΔG‡α, ΔG‡β, ΔΔG‡, ΔG_access (dippf vs dippf(O)) and the styrene/DHN insertion comparison could not be computed: r2SCAN-3c/CPCM single-point energies of these Pd complexes are not on a common SCF branch (same-composition conformers differ by 2794 kcal/mol; identical coordinates give 301 kcal/mol different energies; the P=O increment is inconsistent by 4.0 Eh).
5. **Not obtained.** No α or β insertion saddle was located for either substrate in either manifold; the eight OptTS runs used their walltime without converging, and no guess geometry has a frequency.
6. **Unresolved.** Which coordination state dominates under each condition, and therefore how access cost and in-state competition combine to give 45:1 versus 7:1, remains open. The present evidence establishes the infrastructure and the diagnostics, not the mechanism, and it does not reproduce — and must not be read as reproducing — the supplied 45:1 and 7:1 ratios.

The clear next step, if this work continues, is to rebuild the whole energy layer on a method that does not suffer meta-GGA multi-solution behaviour (PBE0-D4/def2-TZVP, or PBEh-3c, with per-state conformer search), and only then to attempt the OptTS searches. The geometry set, the atom/charge ledgers and the validated thermochemistry produced here are directly reusable for that.