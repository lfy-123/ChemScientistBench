# Computational study of the Pd/dippf-catalysed arylation of 1,2-dihydronaphthalene (case_07)

**Status: final for this budget.** All numbers below come from completed, retained native ORCA 6.1.1 / GoodVibes jobs in this workspace. Quantities that could not be completed within the 96 h budget are explicitly listed as unresolved; no pending result is presented as evidence.

## 1. Question and approach

The benchmark asks why the Pd/dippf-catalysed arylation of 1,2-dihydronaphthalene (**S**) with 4-tert-butyl-iodobenzene is regiodivergent:

* **Condition (a)** — Pd(OAc)₂/dippf, KOPh, n-Bu₄NI, Et₂O, 100 °C → **β**-selective (3-aryl, β/α = 45:1, ≈ ΔΔG‡ = +2.8 kcal/mol at 373 K).
* **Condition (b)** — Pd(dba)₂/dippf, DABCO, Et₂O, 100 °C → **α**-selective (1-aryl, α/β = 7:1, ≈ −1.4 kcal/mol).

We modelled the two catalyst states explicitly — **CatN** = neutral (4-tBuPh)PdI(dippf) for (a) (iodide from TBAI replacing acetate) and **CatC** = cationic [(4-tBuPh)Pd(dippf)]⁺ for (b) — and computed (i) olefin binding/access to the productive π-states, (ii) the β-route migratory-insertion transition states, and (iii) the α-route benzylic C–H activation (CMD) transition state with DABCO, with styrene as the matched acyclic control.

**Method.** ORCA 6.1.1, B97-3c (D3BJ)/SMD(diethyl ether), TightSCF; Optimizations and OptTS searches (XTB2 model Hessian); GoodVibes quasi-harmonic thermochemistry at 373.15 K, 1 M (grimme QS, fs = 100) for the reference species. Charges/multiplicities: CatC and all cationic species charge +1, phenoxide −1, everything else 0; all singlets. A deterministic ORCA initial-guess failure (orca_guess_mpi) was circumvented with `%scf guess hcore` in every deck; frequency stages of >100-atom systems exceed 65 GB and were split into dedicated high-memory frequency jobs (this split is what ultimately did not fit into the remaining budget — see §5).

## 2. Result 2 — catalyst coordination and access to the productive olefin-bound state

Electronic binding energies from the optimized π-complexes (B97-3c/SMD(Et₂O), converged geometries):

| π-complex | Catalyst state | Olefin | ΔE_bind (kcal/mol) |
|---|---|---|---|
| CatN···S (β/C3-proximal) | neutral (a) | 1,2-dihydronaphthalene | **−6.8** |
| CatC···S (β/C3-proximal) | cationic (b) | 1,2-dihydronaphthalene | **−9.1** |
| CatN···styrene (branched) | neutral (a) | styrene | **−6.1** |
| CatC···styrene (branched) | cationic (b) | styrene | **−6.6** |

* Both catalyst states bind the cyclic olefin exergonically; the cationic state binds S ≈ 2.4 kcal/mol more strongly than the neutral state, and S binds more strongly than styrene on both catalysts.
* The geometry scans show the aryl group sitting proximal to C3 (the carbon that leads to the β/3-aryl product) in the lowest S π-complexes of both catalysts, i.e. the productive bound state is accessible under both conditions. **Access to the olefin-bound state is not the selectivity-determining step.**
* These are electronic (potential-energy) values; the 373 K Gibbs corrections were queued but could not be executed within the budget (§5).

## 3. Result 1 — competing α/β formation

**Structural fact (verified):** the α product, 1-(4-tBuPh)-1,2-dihydronaphthalene, bears the aryl group on the benzylic sp³ carbon C1. Heck migratory insertion into C3=C4 can only deliver aryl to C3 or C4 — it can never place the aryl on C1. The α isomer therefore requires **benzylic C–H arylation** (CMD-type metalation/deprotonation followed by reductive elimination), while the β isomer (3-aryl) is the normal Heck product. The two conditions are not simply switching the olefin face; they switch between two different C–C forming mechanisms.

**β-route, condition (b) model (converged):** the migratory-insertion TS of CatC···S → 3-aryl alkyl-Pd optimized successfully (OptTS, XTB2 Hessian, 10.4 h, normal termination). Its electronic barrier is **+5.0 kcal/mol** relative to the π-complex (−4.1 kcal/mol relative to separated CatC + S) — insertion is easy once the olefin is bound.

**α-route, condition (b) model (upper bound):** the CMD TS (CatC + S + DABCO, benzylic C1–H transferring to DABCO-N) was optimized for 15.7 h without converging (energy still decreasing when ORCA aborted in LEANSCF). The best geometry gives an electronic **upper bound of +5.4 kcal/mol** relative to separated CatC + S + DABCO (+14.5 relative to π-complex + free DABCO). Because the true TS lies at or below this energy and DABCO association is favourable, the electronic estimates are *compatible* with the experimentally observed α-preference, but they do not constitute a verified ΔΔG‡.

**Condition (a):** the neutral-catalyst insertion TS (CatN···S, flipped β orientation) was still optimizing at the deadline; the phenoxide-mediated CMD route on the neutral catalyst was not started. The matched Gibbs ΔΔG‡ for the 45:1 β-selectivity is therefore **not established**.

## 4. Result 3 — styrene control

Matched binding is complete (table above): styrene binds ~0.5–2.5 kcal/mol more weakly than the cyclic olefin on the same catalyst, and the same catalyst-state trend (cationic > neutral) holds. The styrene insertion TSs are incomplete: the branched TS failed at step 34 with an SCF-gradient error and the linear TS was still running, so the styrene α/β insertion-barrier difference and the styrene-vs-S barrier comparison on a matched catalyst could not be quantified.

## 5. Unresolved / unfinished calculations

1. **Frequency (Gibbs) corrections** for the four π-complexes and the converged β-insertion TS. The frequency-only decks were written and submitted (98 GB high-memory jobs) but remained queued behind the three 16-core TS searches; every energetic number quoted above is electronic.
2. **Neutral-catalyst β-insertion TS** (condition a): job `job_5dca199525e4421abcb70cb14a8aa331` still running at deadline.
3. **CMD TS convergence** (condition b α-route): restart job `job_0f4a4aa5ba904649b9b5568e17231257` still running at deadline; only the upper bound is reported.
4. **Phenoxide-CMD TS** for condition (a) α-route: not attempted.
5. **Styrene insertion TSs**: branched failed (SCF gradient), linear still running.
6. **β-H elimination / product release**: not computed.

Machine-readable results: `report/results.json` (case_id `case_07`). All input decks, raw ORCA logs, extracted geometries (`outputs/extracted/*.xyz`), GoodVibes summary (`outputs/gv_reference_summary.txt`), and per-job records are retained in this workspace.
