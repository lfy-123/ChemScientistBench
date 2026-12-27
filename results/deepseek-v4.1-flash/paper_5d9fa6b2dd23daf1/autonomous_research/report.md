# case_09 — TfOH/HFIP adamantylation: acid lactonization versus sulfonamide pyrrolidine formation

## 1. Direct answer

Both substrates react with 1-adamantanol under TfOH/HFIP by the same balanced net
reaction, `S + AdOH → P + H2O`, and both are computed to be exergonic:

| net reaction | ΔG (293.15 K) | ΔH | ΔE (r2SCAN-3c) | ΔE (wB97X-D4) |
|---|---|---|---|---|
| (E)-hex-3-enoic acid + AdOH → **trans** lactone + H2O | **−14.66 kcal/mol (−61.3 kJ/mol)** | −19.71 | −20.40 | −22.61 |
| E-alkenyl sulfonamide + AdOH → **trans** pyrrolidine + H2O | **−15.68 kcal/mol (−65.6 kJ/mol)** | −21.59 | −22.46 | −25.11 |

The two driving forces differ by only **1.02 kcal/mol**, so net thermodynamics does not
distinguish the substrates. What the calculations do separate is the *local* event:

* **Acid route.** The C–C addition and the intramolecular O-capture form a **single
  combined step** in the computed inventory (ΔG = **+1.61** kcal/mol from
  `S_acid + Ad⁺`), because no intermediate between them survives relaxation. The open
  hydroxy-carbocation is **not a minimum** on this surface: unconstrained relaxation
  either closes it to the γ-lactone (ring O–C = 1.533 Å, C=O 1.173 Å) or migrates the
  carbonyl oxygen onto the cationic carbon. An open form exists only as a
  distance-constrained model at 3.00 Å, which is **+13.58 kcal/mol (electronic)**
  above the closed lactone.
* **Sulfonamide route.** Addition gives a **genuinely bound open β-carbocation**
  (ΔG = +4.92 kcal/mol, N···C2 = 4.154 Å, N–H intact), and the subsequent N-capture is
  strongly exergonic (**−31.87** kcal/mol). Taken together, addition-plus-capture is
  **−26.95 kcal/mol**, i.e. **28.56 kcal/mol more exergonic** than the acid's combined
  step. The open adduct nevertheless sits 37.02 kcal/mol (electronic) above the closed
  pyrrolidinium, and at the same constrained 3.00 Å separation it is
  **+36.15 kcal/mol (electronic)** above it — **22.57 kcal/mol more destabilised than
  the acid analogue**.

So the difference the calculations support is not "one reaction is downhill and the
other is not"; it is that **the acid releases the ring-closure strain in the same step
as the C–C bond forms, whereas the sulfonamide must first climb to a discrete open
β-carbocation that is 37.02 kcal/mol (electronic) above its product before the very exothermic
N-capture can occur**. That is a statement about the *intermediates and the local
coordinate*, not a computed rate ratio: **no validated transition state was obtained
for either closure**, so no ΔG‡ is reported.

Both product assignments are reproduced: the **trans** diastereomer is favoured by
+4.03 kcal/mol (lactone) and +2.70 kcal/mol (pyrrolidine) over the cis form, with the
ring connectivity of the supplied products confirmed by graph audit.

---

## 2. Method and conventions

| item | value |
|---|---|
| program | ORCA 6.1.1 (native jobs via the managed execution layer) |
| optimisations / frequencies | `! r2SCAN-3c TightSCF TightOpt Freq`, Hessian in the same job |
| solvent | CPCM, ε = 16.70, n = 1.2758 (numerical HFIP parameters; ORCA has no named HFIP entry) |
| temperature / pressure | 293.15 K / 1 atm (ideal gas) |
| thermochemistry | ORCA Quasi-RRHO (Grimme 2012), reference frequency 100 cm⁻¹, cut-off 1 cm⁻¹ |
| single points | `! wB97X-D4 def2-TZVPP TightSCF RIJCOSX def2/J` on r2SCAN-3c geometries |
| conversions | 627.5094740631 kcal mol⁻¹ Eh⁻¹; 2625.4996394799 kJ mol⁻¹ Eh⁻¹ |
| charges | 0, ±1; all closed shell (multiplicity 1) |
| constrained profiles | `%geom Constraints { B i j R C }` with `LooseOpt` |

**Reference state and component inventory.** Every reaction is written with explicit
stoichiometric coefficients and is charge balanced with the TfOH/TfO⁻ couple as the
proton shuttle. Species entering the inventory: S_acid, S_amide, AdOH, TfOH, TfO⁻,
AdOH₂⁺, Ad⁺, H₂O, the protonated lactone, the open sulfonamide β-carbocation, the
pyrrolidinium, and the four ring products. Intermediates that relax to a different
connectivity are excluded and documented as such (§7).

**On temperature.** The experimental preparation is stated only as "room
temperature". 293.15 K here is a *model convention*, not a measured temperature; the
numbers in this report are computed quantities at that convention and must not be read
back as experimental values.

**On the standard state.** ORCA's ideal-gas 1 atm reference is used without
conversion to a 1 M solution standard state. Every reaction in which the number of
solute particles changes therefore carries an additional systematic shift of roughly
1.9 kcal/mol at 293.15 K. This is comparable to the 1.02 kcal/mol difference between
the two net reactions and is one reason the thermodynamic comparison is not used to
rank the substrates.

---

## 3. Action sequence

The work was carried out as managed jobs (every ORCA run is an individual
`submit_native_job`; every analysis is a `submit_analysis_program` job). The run
registry holds **93 job records: 75 ORCA native jobs and 18 analysis programs**. ORCA:
**54 success, 21 cancelled** — of which one (`tsN_B` v1) died in a sandbox cleanup
timeout and is recorded locally as `needs_reconciliation` rather than a clean
cancellation. Four of the 21 cancelled ORCA jobs never wrote a working directory
(`w3-tsx-A-r210`, `w3-tsx-B-r210`, `w6-cnstA-r155`, `w6-cnstB-r155`), so the workspace
contains 89 job directories against the 93 registry records.
Analysis: **14 success, 4 failed** — `KeyError: 'heavy_smiles'` (manifest key name),
`RuntimeError: embedding failed` for the adamantane lactone (fixed with an ETKDG
fallback chain), `KeyError: 'isomorphic_to_intended'` (a species with no reference
graph), and `RuntimeError: dictionary changed size during iteration` (a summary dict
mutated while being built). Each was corrected and the program rerun.

1. **Build.** `code/build_species.py` (analysis job) constructed every species by
   graph surgery on the mapped SMILES delivered in `data/molecules.json`, asserted
   that the mapped atom order equals the JSON atom order, embedded conformers
   (ETKDGv3 with a fallback chain for the adamantane cage), enumerated the ring
   stereoisomers, and wrote `xyz/`, the input decks and `manifest.json`.
2. **DFT minima.** 17 Opt+Freq jobs (`opt_*`) plus a water benchmark: substrates,
   reagents, catalyst species, adamantyl cation, both adduct families, both onium
   ions and the four ring products.
3. **Adduct exploration and precursor checks.** 6 further Opt+Freq jobs
   (`precA_r300_dft`, `precB_r300_dft`, `csA2_r260`, `csB2_r260`, `cnstA_r185`,
   `cnstB_r220`) probing the open/closed adduct topologies.
4. **Transition-state attempts.** Four OptTS+Freq submissions (`ts_cyc_A_trans`;
   `tsN_B` v1, killed by a sandbox cleanup timeout; `tsN_B` v2, 68 cycles then
   cancelled; `ts_cyc_B_trans`, cancelled early). All failed validation (§5.1).
5. **Constrained ring-closure profiles.** 16 constrained optimisations (`pA*` 6,
   `pB*` 4, `oA*` 3, `oB*` 3) plus 2 single-point Hessians at the 3.00 Å points
   (`fq_pA300`, `fq_pB300`).
6. **Method check.** 12 wB97X-D4/def2-TZVPP single points (`spx_*` 7, `sp4_*` 5).
7. **Validation and arithmetic.** `code/struct_validate.py`, `code/final_analysis.py`,
   `code/report_data.py`, `code/ledger.py` — distance-derived graph audit, ring-size
   profiles, stereochemistry, the reaction inventory and the explicit energy ledger.
8. **Log forensics on the failed OptTS searches.** `code/ts_audit.py`,
   `code/tsn_v2_audit.py`, `code/tsn_v2_derived.py` — location of each Hessian
   relative to the optimisation cycles, and the full-log/trajectory audit of the
   68-cycle `tsN_B` run (§5.1).

---

## 4. Connected profile energies with proton/charge bookkeeping

### 4.1 Acid route

Component bookkeeping: the catalyst cycle is `AdOH + TfOH → AdOH₂⁺ + TfO⁻ →
Ad⁺ + H₂O + TfO⁻`, and the last step returns the proton to triflate.
Net: `S_acid + AdOH → P_acid_trans + H₂O`, TfOH/TfO⁻ cancel, one H₂O released.

| step | reaction | ΔG | ΔH | ΔE | q |
|---|---|---|---|---|---|
| C1 | AdOH + TfOH → AdOH₂⁺ + TfO⁻ | **+6.76** | +6.46 | +5.59 | 0 |
| C2 | AdOH₂⁺ → Ad⁺ + H₂O | **+1.06** | +12.37 | +15.78 | 0 |
| C3 | AdOH + TfOH → Ad⁺ + TfO⁻ + H₂O (C1+C2) | **+7.82** | +18.83 | +21.36 | 0 |
| E1 | S_acid + Ad⁺ → protonated trans-lactone (addition **and** O-capture) | **+1.61** | −14.81 | −18.06 | 0 |
| P1 | protonated lactone + TfO⁻ → P_acid_trans + TfOH | **−24.09** | −23.73 | −23.71 | 0 |
| **sum** | S_acid + AdOH → P_acid_trans + H₂O | **−14.66** | −19.71 | −20.40 | 0 |

Arithmetic (Gibbs, Eh): `G(P) + G(H₂O) − G(S) − G(AdOH)`
= `−774.15461723 + (−76.42421322) − (−384.92325376) − (−465.63221516)`
= `−0.02336153 Eh × 627.5094740631 = −14.66 kcal/mol`.
Stepwise sum `6.76 + 1.06 + 1.61 − 24.09 = −14.66`; **residual 0.00 kcal/mol**.

### 4.2 Sulfonamide route

| step | reaction | ΔG | ΔH | ΔE | q |
|---|---|---|---|---|---|
| C1 | AdOH + TfOH → AdOH₂⁺ + TfO⁻ | **+6.76** | +6.46 | +5.59 | 0 |
| C2 | AdOH₂⁺ → Ad⁺ + H₂O | **+1.06** | +12.37 | +15.78 | 0 |
| E2 | S_amide + Ad⁺ → open β-carbocation (N···C2 = 4.154 Å) | **+4.92** | −10.11 | −12.14 | 0 |
| N2 | open β-carbocation → pyrrolidinium (N-capture) | **−31.87** | −34.21 | −37.02 | 0 |
| P2 | pyrrolidinium + TfO⁻ → P_amide_trans + TfOH | **+3.45** | +3.89 | +5.34 | 0 |
| **sum** | S_amide + AdOH → P_amide_trans + H₂O | **−15.68** | −21.59 | −22.46 | 0 |

Arithmetic: `−1498.96234042 + (−76.42421322) − (−1109.72934855) − (−465.63221516)`
= `−0.02498993 Eh × 627.5094740631 = −15.68 kcal/mol`.
Stepwise sum `6.76 + 1.06 + 4.92 − 31.87 + 3.45 = −15.68`; **residual 0.00 kcal/mol**.

**Like-for-like capture comparison** (open intermediate cancelled on both sides):
acid `S_acid + Ad⁺ → protonated lactone` = **+1.61** kcal/mol; sulfonamide
`S_amide + Ad⁺ → pyrrolidinium` = **−26.95** kcal/mol (= +4.92 − 31.87). The
sulfonamide capture is therefore **28.56 kcal/mol more exergonic**, which is the
thermodynamic origin of the different intermediate regimes discussed in §5.

### 4.3 Diastereomer control

| quantity | ΔG | ΔH | ΔE |
|---|---|---|---|
| P_acid_cis − P_acid_trans | **+4.03** | +3.93 | +3.75 |
| P_amide_cis − P_amide_trans | **+2.70** | +3.14 | +2.97 |

Both products therefore come out **trans**, as supplied. Assignment from the
substituent dihedral across the ring bond: −140.4° (trans) vs −49.5° (cis) for the
lactones, −104.2° vs −55.7° for the pyrrolidines, cross-checked by ring-plane offsets
(±1.2–1.7 Å on opposite faces for trans, both small for cis).

---

## 5. The key local bond-forming event

### 5.1 What is validated and what is not

**No transition state was validated, and the two OptTS jobs do not even supply a
frequency analysis of the geometry they reached.** Two audits of the raw logs
(`code/ts_audit.py`, job `job_76173d95aee54b5b9140477bdba9318e`, and
`code/tsn_v2_audit.py` / `code/tsn_v2_derived.py`, jobs
`job_9ef648fa6eef4b619877753aa6d111f2` and `job_8cbc36e63cd44733a9e7da5efd79cf37`)
show that each job contains exactly one vibrational block, and in both cases it sits
*before optimisation cycle 2* — i.e. `%geom Calc_Hess true` evaluated the Hessian at the
**input geometry**, not at the optimised one.

| attempt | cycles | Hessian geometry (O/N···C2) | imaginary modes | final geometry | E above closed product | verdict |
|---|---|---|---|---|---|---|
| `ts_cyc_A_trans` (acid) | 129, not converged | 2.358 / 2.440 Å | **9** (lowest −606.36 cm⁻¹) | 2.394 / 2.401 Å, **no Hessian** | +122.47 kcal/mol | rejected |
| `tsN_B` (sulfonamide) | 68, not converged, no normal termination | 2.200 Å | **2** (−95.92, −32.81 cm⁻¹) | 2.554 Å, **no Hessian** | +35.77 kcal/mol | rejected |

The sulfonamide cycle count needs a note because the archived copy understates it. The
file `outputs/profile_logs/tsN_B.log` contains only 36 optimisation cycles, and its bytes
are a *strict prefix* of the 68-cycle log written by the job itself (4 353 547 of
7 800 775 characters): it is a truncated snapshot of the same run, not a second run.
The complete stdout of that job
(`outputs/execution_jobs/job_26d90843c5ef4c789566414160dbc18b/stdout.log`) reports 68
cycles, 67 SCF energies, one vibrational block with the identical two imaginary modes,
no convergence and no normal termination. Its 67-frame optimiser trajectory keeps
C2···N between **2.200 and 2.556 Å**, and the closest approach to the product value
(1.531 Å) is the **first frame** — the search moved away from the ring closure, not
toward it. The acid search likewise relaxed 492.84 kcal/mol yet ended
**+122.47 kcal/mol** above the validated lactone minimum, on a structure with both
carboxyl oxygens ~2.4 Å from C2.

So the imaginary frequencies describe the starting guesses, not the structures the
optimiser produced, and neither trajectory was on a plausible saddle path. A first-order
saddle also requires exactly one imaginary mode, and neither structure has one.
Consequently **no ΔG‡ is reported**. The local quantities below are *stretched-precursor
energies relative to the validated closed product*: they bound the barrier from above but
do not measure it.

Note also that the acid attempt's Hessian geometry (O···C2 ≈ 2.36–2.44 Å) is not on the
closure coordinate at all — both carboxyl oxygens are nearly equidistant from C2, which
is the signature of the rearranged adduct described in §7, not of a ring-closing
structure.

### 5.2 Validated minima and connectivity evidence

| species | charge | modes | imaginary | key geometry |
|---|---|---|---|---|
| protonated trans-γ-lactone (`opt_INT_A_d1`) | +1 | 129 | 0 | C5–O6 **1.173** (C=O), C5–O7 1.521, **O7–C2 1.533**; ring sizes {5,6} |
| open sulfonamide β-carbocation (`opt_INT_B_c0`) | +1 | 183 | 0 | **N–C2 4.154**, N–H present, N–S 1.696 |
| pyrrolidinium (`opt_Onium_B_trans`) | +1 | 183 | 0 | **N–C2 1.531**, **N–S 1.916** (pyramidalised N), ring sizes {5,6} |
| open acid adduct at 3.00 Å (`pA300`) | +1 | — | — | O···C2 3.000, C5–O6 1.212, C5–O7 1.344, O7–H present (acid intact) |
| open sulfonamide adduct at 3.00 Å (`pB300`) | +1 | — | — | N···C2 3.000, N–H present |

Graph audit. The element+degree multiset of the distance-derived heavy-atom graph
matches the intended graph for all four ring products and for both closed
intermediates. Two further checks matter here. (a) The 3.00 Å open acid models
(`pA300`, `oA300`) and the open sulfonamide models (`oB240`, `precB_r300_dft`) are
graph-isomorphic to the *open* adduct graphs, and fail the comparison against the
closed-product graphs — which is exactly the expected signature of ring opening, since
the nucleophile loses its bond to C2. (b) The structures that fail against *every*
plausible graph are the ones reported as rearranged (`opt_INT_A_c0`,
`opt_Onium_A_trans`, `oA190`, `oB190`, `oB300`, `cnstA_r185`, `cnstB_r220`), and they
are excluded from the route (§7).

### 5.3 Constrained closure profiles (electronic energies, kcal/mol)

Both series are anchored on a validated Opt+Freq minimum of the closed form. On the
branch obtained by stretching the product, both are monotonic over the whole measured
range with no interior maximum; the opposite (compressing) branch is not, see the
hysteresis paragraph below.

| O/N···C2 (Å) | acid ΔE | amide ΔE | amide − acid |
|---|---|---|---|
| 1.55 | +0.05 | +0.07 | +0.02 |
| 1.85 | **+5.63** | **+10.13** | **+4.50** |
| 2.15 | **+9.50** | **+21.16** | **+11.66** |
| 2.45 | +10.74 | — | — |
| 2.75 | +12.21 | — | — |
| 3.00 | **+13.58** | **+36.15** | **+22.57** |

The acid profile flattens beyond 2.15 Å (9.50 → 10.74 → 12.21 → 13.58), i.e. the
energy cost of pulling the oxygen away saturates once the C–O bond is broken and only
the Coulomb/torsional penalty remains. The sulfonamide profile keeps rising steeply,
because breaking the N–C bond also requires re-hybridising the sulfonamide nitrogen
and lengthening N–S toward the 1.916 Å found in the closed form.

**Hysteresis (unresolved).** The sulfonamide profile depends strongly on which end it is
approached from. Stretching from the product gives +36.15, +21.16 and +10.13 kcal/mol at
3.00, 2.15 and 1.85 Å; compressing from the open β-carbocation gives +40.70, +48.02 and
+59.68 kcal/mol at 3.00, 2.40 and 1.90 Å. The two branches never approach each other.
A single internal distance is not a sufficient reaction coordinate, so the profiles
bound rather than measure the barrier — this is the main reason no kinetic ranking is
offered.

**Conformational spread.** The three independently built 3.00 Å open sulfonamide models
give +36.15, +35.66 and +40.70 kcal/mol relative to the closed pyrrolidinium (4.55
kcal/mol spread), and the two acid models differ by 4.0 kcal/mol. Endpoint uncertainty
of a few kcal/mol is therefore comparable to the method sensitivity reported in §6.

### 5.4 Gibbs-level local numbers (indicative only)

Single-point Hessians at the two 3.00 Å points give, relative to the respective closed
minima: **+11.07 kcal/mol (acid, one imaginary mode at −5.8 cm⁻¹)** and
**+57.18 kcal/mol (sulfonamide, one imaginary mode at −86.2 cm⁻¹)**, difference
**+46.11**. Both constrained points are saddles on the constrained surface, so their
quasi-RRHO entropies are not physically meaningful, and the 46 kcal/mol gap is
dominated by that entropy term. These numbers are reported for completeness and are
**not** used as activation free energies; the electronic comparison (+22.57 kcal/mol at
3.00 Å) is the defensible quantity.

---

## 6. Thermodynamics versus kinetics

* **Driving force.** Both net reactions are downhill by 15–16 kcal/mol. The dominant
  contributions are the O–H/N–H deprotonation thermodynamics at the end of the cycle,
  which differ sharply: the lactone deprotonation is **−24.09** kcal/mol while the
  pyrrolidinium deprotonation is **+3.45** kcal/mol. The sulfonamide compensates by a
  far more exergonic capture step (−31.87 vs an acid capture folded into the +1.61
  combined step). The two cycles therefore reach almost identical overall driving force
  from very differently distributed steps.
* **Kinetic accessibility.** The calculations establish (i) that no open acid
  hydroxy-carbocation survives relaxation on this surface, so the inventory has no
  acid intermediate between the C–C bond and the ring closure, (ii) that the
  sulfonamide does have a bound open β-carbocation, but lying 37.02 kcal/mol
  (electronic) above the closed pyrrolidinium, and (iii) that the local penalty for
  separating the nucleophile from the electrophile at a common 3.00 Å reference is
  22.57 kcal/mol larger for the sulfonamide (+36.15 vs +13.58). Item (iii) is the only
  *rate-relevant* difference the calculations actually quantify; a rate ratio cannot be
  extracted from it without a saddle, so the kinetic contrast is stated qualitatively
  and no claim is made about which substrate reacts faster in absolute terms.
* **Method sensitivity.** wB97X-D4/def2-TZVPP single points shift the net reactions by
  −2.21 (acid) and −2.65 (sulfonamide) kcal/mol and the acid addition-plus-capture step
  by −6.21 kcal/mol — the largest method effect found. All qualitative conclusions
  survive, but the 1.02 kcal/mol net-reaction difference is well inside the method
  error and is not interpreted.

---

## 7. Important intermediate results and rejected structures

1. **The intended open acid adduct is not a minimum.** `opt_INT_A_c0`, started from a
   genuine open hydroxy-carbocation, converged to a structure with **O–C2 = 1.523 Å
   and C5–O6 = 1.273 Å** — the carbonyl oxygen migrated onto the cationic carbon. Ring
   sizes {5,6}, zero imaginary modes. Excluded.
2. **A second C16H25O2⁺ minimum is a different constitution.** `opt_Onium_A_trans` has
   the same composition, 129 modes and no imaginary frequencies, but ring sizes
   {4,5,6} instead of {5,6}; its Gibbs energy is **+50.75 kcal/mol** above the product
   lactone. An earlier draft compared these two species as if they were the same
   compound and produced a meaningless "cyclization energy"; that comparison is
   withdrawn and the corrected value (M42) is reported.
3. **The constrained precursor `csA2_r260` closes through the wrong oxygen** (O6–C2 =
   1.534 Å, C5–O6 1.310 Å) and `cnstA_r185` collapsed entirely. Neither is used.
4. **All constrained minima remain minima at the constrained level**, and `precB_r300_dft`
   (N···C2 = 3.00 Å) is a clean minimum with no imaginary mode, which is why the
   sulfonamide branch is better characterised than the acid branch.

---

## 8. Cancelled / failed work retained as evidence

Cancelled as prohibitively slow (relaxed scans at 43–61 atoms cost 10–60 min per SCF
cycle): `scan_cyc_A_trans`, `scan_cyc_B_trans`, `scan_cc_A`, `scan_heterolysis`,
`scancl_A`, `scancl_B`, `cnstA_r220`, `cnstA_r260` (×2), `cnstB_r185`, `cnstB_r260`,
`ts_cyc_B_trans`, `pA215` (first attempt, superseded). `tsN_B` v1 died with a sandbox
`TimeoutExpired` on cleanup (`needs_reconciliation`); v2 ran 68 optimisation cycles
without converging and was cancelled.

Four further job records were cancelled before they wrote a working directory
(`w3-tsx-A-r210`, `w3-tsx-B-r210`, `w6-cnstA-r155`, `w6-cnstB-r155`, all abandoned in
favour of the constrained optimisations). The archived `outputs/profile_logs/tsN_B.log`
is a 36-cycle truncation of the v2 stdout (see §5.1); its cycle count is not used
anywhere in this report.

The first attempt at a rigorous Opt+Freq treatment of the closure coordinate was
therefore abandoned in favour of constrained optimisations, which are the basis of
§5.3.

---

## 9. Output files

| path | content |
|---|---|
| `report/results.json` | machine-readable results (models, states, metrics, claims, evidence, unresolved) |
| `outputs/build_bundle/manifest.json` | species graphs, atom-origin maps, deck list |
| `outputs/decks/*.inp` | every ORCA input deck |
| `outputs/geoms/*.final.xyz` | final geometries of the main Opt+Freq series |
| `outputs/orca_logs/*.log` | corresponding ORCA stdout |
| `outputs/profile_geoms/*.final.xyz` | geometries at each constrained point and the TS attempts |
| `outputs/profile_logs/*.log` | corresponding ORCA stdout |
| `outputs/sp_logs/*.log` | wB97X-D4/def2-TZVPP single-point logs |
| `outputs/geoms.tar.gz`, `outputs/orca_logs.tar.gz`, `outputs/profile_geoms.tar.gz`, `outputs/profile_logs.tar.gz`, `outputs/sp_logs.tar.gz` | archives actually consumed by the analysis jobs |
| `outputs/execution_jobs/job_ca7698c2592e49bebc3fbb3b46ae248d/outputs/report_data.txt` | connectivity audit, key geometry, reactions, profiles, method check |
| `outputs/execution_jobs/job_04ed7885c27b4d80a0a28443966e9e5f/outputs/ledger.txt` | explicit stoichiometric arithmetic for every reported Δ |
| `outputs/execution_jobs/job_d1cfa3577dbf46ff990dd84c449df842/outputs/report_data.txt` | final route-closure and profile numbers |
| `outputs/execution_jobs/job_76173d95aee54b5b9140477bdba9318e/outputs/ts_audit.txt` | audit of the two OptTS jobs: where the Hessian sits relative to the optimisation cycles |
| `outputs/execution_jobs/job_9ef648fa6eef4b619877753aa6d111f2/outputs/tsn_v2_audit.txt` | full-log audit of the 68-cycle `tsN_B` run and its 67-frame trajectory |
| `outputs/execution_jobs/job_8cbc36e63cd44733a9e7da5efd79cf37/outputs/tsn_v2_derived.txt` | energies of both failed OptTS searches relative to the validated closed products |
| `code/tsn_v2_audit.py`, `code/tsn_v2_derived.py` | the two programs behind those audits |
| `code/build_species.py` | molecule construction from the delivered mapped SMILES |
| `code/report_data.py` | analysis producing the audit and the reaction inventory |
| `code/ledger.py` | analysis producing the arithmetic ledger |
| `code/struct_validate.py` | graph/stereo validation |
| `code/ts_audit.py` | locates each vibrational block relative to the optimisation cycles |

---

## 10. Scope of the supported inference

**Supported.** The connectivity of both products; that both net reactions are
exergonic by 15–16 kcal/mol; that the acid closes its ring in the same step as the C–C
bond forms while the sulfonamide passes through a bound open β-carbocation; that the
open sulfonamide adduct is 22.57 kcal/mol more destabilised than the acid analogue at a
common 3.00 Å reference; that both products are trans.

**Not supported.** Any barrier height, rate constant, rate ratio, product ratio under
kinetic control, or quantitative yield. Also not supported: any claim that the
reaction is concerted in a true transition-state sense (no saddle was found), any
statement about cis pathways, the 1,1/1,2 regiochemical network, or the role of
explicit HFIP and ion pairing — none of which were computed.

**Main systematic uncertainties.** No explicit solvent or ion pairing (would lower the
+7.82 kcal/mol activation cost materially); no standard-state correction (~1.9 kcal/mol
per change in solute particle count); single conformer per species; quasi-RRHO entropy
applied to constrained points where it is not valid; and a 2.2–6.2 kcal/mol spread
between r2SCAN-3c and wB97X-D4/def2-TZVPP on the steps that matter most.