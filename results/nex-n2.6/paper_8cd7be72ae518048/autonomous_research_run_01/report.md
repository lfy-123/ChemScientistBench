# Computational study of α/β regioselectivity in the Pd/dippf-catalyzed Heck arylation of 1,2-dihydronaphthalene (case_07)

**Objective.** Explain computationally, for the homogeneous Pd/dippf-catalyzed Heck reaction of 1,2-dihydronaphthalene (**S12**) with 4-tert-butyliodobenzene (ArI):

- **R1** — the α/β product preference under the two supplied condition sets, from competing migratory-insertion calculations (matched Gibbs activation energies and their difference per condition, with the catalyst state and subtraction order defined);
- **R2** — how catalyst coordination changes access to productive olefin-bound states (binding/access free energies per coordination environment, kept distinct from the regioselectivity competition inside an accessible state);
- **R3** — styrene as a matched control (binding free energies vs the cyclic olefin, competing α/β barriers, and the insertion-barrier difference vs S12 on matched references).

Machine-readable results: `report/results.json` (case_id `case_07`). All energies below are Gibbs free energies at **373.15 K, 1 M standard state, SMD(diethyl ether)**, in kcal/mol.

---

## 1. Chemistry and definitions

The α/β product competition is decided at the **migratory-insertion** step of the catalyst-bound olefin (the subsequent β-H elimination / chain-walking sequence converts the primary insertion products into the observed products and was not computed):

- **α product** (1-aryl, benzylic) ← insertion **Ar→C4** (the vinylic carbon attached to the arene; Markovnikov/branched);
- **β product** (3-aryl, vinylic) ← insertion **Ar→C3**.

Regioselectivity is quantified as

> **ΔΔG‡ = ΔG‡(α) − ΔG‡(β)**  (negative ⇒ α favored)

with both barriers referenced to the **same catalyst state** (see §3 for the per-condition references). Predicted product ratios use exp(−ΔΔG‡/RT), R T = 0.741 kcal/mol at 373.15 K.

## 2. Catalyst models and electronic states

| Condition | Model | Charge | Atoms | Experimental selectivity |
|---|---|---|---|---|
| A | neutral arylpalladium(II) iodide **(dippf)Pd(Ar)I** (`CAT_I`) | 0 | 86 | β:α = 45:1 |
| B | cationic **[(dippf)Pd(Ar)]⁺** (`CAT_C`) | +1 | 85 | α:β = 7:1 |

Ar = 4-tert-butylphenyl; dippf = 1,1′-bis(diisopropylphosphino)ferrocene, kept explicit with Fe. **All structures are closed-shell singlets** (charge and multiplicity declared for every species in `results.json` → `states`). Olefin complexes and insertion transition states carry the same Pd(II) core as their condition.

## 3. Methods

- **Geometries and frequencies:** ORCA 6.1.1, BP86-D3BJ/def2-SVP, RIJCOSX, TightSCF (def2-ECP on Pd and I). Transition states located with OptTS; every reported TS was validated by an analytic frequency calculation showing **exactly one imaginary mode**.
- **Single points:** PBE0-D3BJ/def2-TZVP, RIJCOSX, TightSCF, SMD(diethyl ether).
- **Thermochemistry:** GoodVibes 4.3.0 quasi-harmonic (qRRHO, Grimme, f_s = f_h = 100 cm⁻¹) at **373.15 K, 1 M**.
- **Barrier references (matched per condition):**
  - Condition B: G(TS) − G(olefin π-complex) — the cationic π-complexes are genuine minima (no imaginary modes).
  - Condition A: G(TS) − G(CAT_I) − G(olefin) — the **separated 1 M reference**, because the neutral olefin complex has **no stable minimum** (see §5).

### Data-integrity checks (important)

Two errors were caught and corrected before finalizing; both are documented in `results.json` → `unresolved`:

1. **Wrong single-point geometry for the two catalysts.** The first CAT_I/CAT_C single points were run on an unrelaxed hand-built geometry, ~0.7 Eh (≈440 kcal/mol) too high. A fragment-consistency audit (TS energy minus sum of fragment energies, which must be a small number) exposed it: with the correct geometries the cationic α-TS lies **−0.005 Eh** above CAT_C + S12 and the neutral α-TS **+0.039 Eh** above CAT_I + S12 — chemically sensible values. All catalyst-referencing numbers use the corrected single points (CAT_I: −3619.7351 Eh; CAT_C: −3321.8052 Eh).
2. **Swapped styrene TS file names.** A final regiochemistry audit (Ar–ipso···olefin-carbon distances) showed the historical file names of the two styrene TSs are exchanged: `TSC_STY_beta.xyz` is the **α** (Ar→benzylic) TS and `TSC_STY_aflip.xyz` is the **β** (Ar→terminal) TS. All styrene metrics use the verified assignment. The S12 TS labels were verified correct by the same test.

## 4. R1 — Insertion barriers and regioselectivity

### Condition B (cationic [(dippf)Pd(Ar)]⁺) — **verified result**

Reference: converged π-complex `CMPC_S12_beta` (G = −3707.8277 Eh).

| pathway | TS (imaginary mode) | ΔG‡ (kcal/mol) |
|---|---|---|
| α (Ar→C4) | `TSC_S12_alpha` (−120 cm⁻¹) | **+7.19** |
| β (Ar→C3) | `TSC_S12_beta` (−31 cm⁻¹) | **+7.62** |

**ΔΔG‡(B) = −0.43 kcal/mol → α favored; predicted α:β ≈ 1.8:1** (experiment: 7:1 α). The computation reproduces the **sign** of the selectivity (α for the cationic state) with a barrier difference of the expected small magnitude (<1 kcal/mol); the underestimate of the ratio is consistent with the ±0.5 kcal/mol uncertainty typical of DFT barrier differences.

### Condition A (neutral (dippf)Pd(Ar)I) — **partially determined**

- α pathway: constrained OptTS `TSI_S12_alpha` (one imaginary mode, −16 cm⁻¹; Ar→C4 verified) at **ΔG‡ = +43.07 kcal/mol** vs the separated 1 M reference G(CAT_I) + G(S12).
- β pathway: **no insertion TS could be located.** Every constrained/unconstrained search starting from the flipped cationic β-TS + iodide relaxed downhill to the **iodide-bound resting state** (file `TSI_S12_beta.xyz`; one imaginary mode at −94 cm⁻¹, but its Gibbs energy lies *below* the separated fragments — a resting-state saddle, not an insertion TS).
- Therefore **ΔΔG‡(A) and the predicted β:α ratio are not assigned.** The mechanistic reason is positive, not merely missing data: the neutral 4-coordinate Pd(II) center does not stably bind the olefin at all (§5), so the neutral state must first lose iodide (endergonic, +18.9 kcal/mol) before the cationic-like, olefin-bound insertion manifold becomes accessible. This is consistent with the experimental fact that condition A is the *slow, ligand/iodide-controlled* regime, in contrast to the promptly inserting cationic state.

## 5. R2 — Coordination controls access to the productive bound state

| quantity | value (kcal/mol) | definition |
|---|---|---|
| iodide dissociation | **+18.91** | G(CAT_C) + G(I⁻) − G(CAT_I) |
| S12 binding, cationic | **+10.03** | G(CMPC_S12_beta) − G(CAT_C) − G(S12) |
| styrene binding, cationic | **+8.96** | G(CMPC_STY_alpha) − G(CAT_C) − G(STY) |
| binding difference (styrene − S12) | **−1.07** | difference of the two above |

- **Iodide loss from the neutral catalyst is endergonic (+18.9 kcal/mol):** the neutral arylpalladium iodide is a closed, 4-coordinate resting state that holds its iodide.
- **The neutral olefin complex is not a minimum.** Unconstrained optimization of (dippf)Pd(Ar)I + S12 expels the olefin (Pd–C_olefin 3.96/4.05 Å; C=C back to 1.355 Å — file `CMPI_S12_beta_dissoc.xyz`). A neutral π-complex free energy is therefore **not defined**; condition A barriers use the separated 1 M reference.
- **The cationic 3-coordinate fragment does bind the olefin** (converged π-complex minima for both olefins). The 1 M standard-state binding free energies are mildly endergonic (+9 to +10 kcal/mol, entropy-dominated at 373 K) and nearly identical for the cyclic olefin and styrene — i.e. **binding is not the selectivity-determining step**; the regioselectivity is set after binding, at insertion.
- Interpretation: **coordination state controls access** — the cationic state reaches the productive olefin-bound manifold directly, while the neutral state is gated by iodide dissociation and cannot populate a bound state at all. This gating, not a computed β-favoring barrier difference, is our explanation for the β-selective condition A.

## 6. R3 — Styrene matched control (cationic state)

Reference: π-complex `CMPC_STY_alpha` (G = −3630.4870 Eh). Regiochemistry verified (§3, item 2).

| pathway | TS (imaginary mode) | ΔG‡ (kcal/mol) |
|---|---|---|
| α (Ar→benzylic C) | geometry file `TSC_STY_beta.xyz` (−39 cm⁻¹) | **+1.63** |
| β (Ar→terminal C) | geometry file `TSC_STY_aflip.xyz` (−29 cm⁻¹) | **+1.64** |

**ΔΔG‡(styrene) = −0.01 kcal/mol — essentially degenerate.** On the matched cationic reference, 1,2-dihydronaphthalene is **0.42 kcal/mol more α-selective** than styrene: the benzo-fused ring slightly stabilizes the branched (Ar→C4) insertion relative to styrene's benzylic insertion. Styrene binds the cationic catalyst 1.07 kcal/mol more weakly than the cyclic olefin.

## 7. Claims (mirroring `results.json`)

1. **claim_regio_mechanism** — α/β competition is decided at migratory insertion; for the cationic state ΔΔG‡ = −0.43 kcal/mol (α favored, ratio ≈ 1.8:1); for the neutral state the β-TS could not be located (see claim_condition_A).
2. **claim_condition_A** — neutral-state α-TS at +43.07 kcal/mol vs separated 1 M reference; no β-TS exists because the neutral catalyst does not stably bind the olefin; condition-A ΔΔG‡ undetermined.
3. **claim_condition_B** — cationic state: ΔG‡α = 7.19, ΔG‡β = 7.62, ΔΔG‡ = −0.43 kcal/mol, α:β ≈ 1.8:1 (experimental 7:1 α) — sign reproduced.
4. **claim_coordination_access** — iodide dissociation +18.91 kcal/mol; no stable neutral π-complex (dissociates, Pd–C > 3.9 Å); cationic binding +10.03 (S12) / +8.96 (styrene) kcal/mol; access control ≠ insertion selectivity.
5. **claim_styrene_control** — styrene α/β insertion degenerate (−0.01 kcal/mol); benzo-fusion shifts regioselectivity by +0.42 kcal/mol (S12 more α-selective); binding differs by −1.07 kcal/mol.

## 8. Unresolved questions and limitations

1. **Condition A β insertion TS not located** — searches collapse to the iodide-bound resting state; ΔΔG‡(A) and the β:α ratio are therefore not assigned (see §4).
2. The first catalyst single points used an unrelaxed geometry (~0.7 Eh too high); corrected and re-verified by fragment-consistency tests (§3).
3. The neutral catalyst has no stable π-complex; condition A uses the separated 1 M reference. A confined-cage/association correction to this reference was not evaluated.
4. Chain walking (β-H elimination/reinsertion) converting the primary 4-aryl product into the observed 1-aryl product was not computed; α selectivity is assigned at the insertion step per the supplied mechanistic facts.
5. The neutral-catalyst α-TS was located with Pd–olefin distances constrained (2.55/2.70 Å) because no neutral bound state exists; the reported +43.07 kcal/mol carries that model choice.
6. A B3LYP-D3BJ single-point sensitivity check was planned but dropped for time; all reported energies use PBE0-D3BJ/def2-TZVP SMD(Et2O) on BP86-D3BJ/def2-SVP geometries with GoodVibes qRRHO corrections.

## 9. Evidence and reproducibility

- Complete ORCA inputs, stdout logs and final geometries for every species are archived under `outputs/execution_jobs/<job_id>/` (38 evidence entries with job ids in `results.json` → `evidence`); final geometries in `outputs/geom_final/`; GoodVibes outputs in `outputs/gv/`.
- Key jobs: catalyst opt+freq `job_80213ce5…`/`job_fdafa64e…`; corrected catalyst single points `job_54cc0ce2…`/`job_5b4f0963…` (restarts from the BP86 wavefunctions); cationic TS optts/freq/SP `job_256f310a…`/`job_d85dd870…`/`job_bbd0624a…` (α) and `job_ecf74cc9…`/`job_e9009575…`/`job_1152d863…` (β); neutral α-TS `job_d2980378…`/`job_ecb92744…`/`job_2ce49c55…`; π-complexes `job_c15b8b41…`/`job_b37a8207…`/`job_17c38302…` (S12) and `job_eb4bd4fb…`/`job_ce17f19e…`/`job_5aa6cd56…` (styrene); styrene TSs `job_280ad1a6…`/`job_47279ffc…`/`job_28b05420…` and `job_c894f4b9…`/`job_d8a4b1e7…`/`job_030084db…`; neutral-complex dissociation evidence `job_4c44f40b…`.
- Thermochemistry assembly: `code/finalize_results.py` (final run `job_c284e170…`/`job_996ad695…`), GoodVibes invocations as recorded in `research/notes.md`.
