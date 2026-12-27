# Dye 2a: acid–base optical and NMR response — which molecular changes, and net proton exchange vs internal rearrangement?

**Paper:** `paper_988bc12ae3768679` · **Run:** autonomous computational research, 2026-12-10
**Machine-readable companion:** `report/results.json` (validated against `submission_schema.json`, contract `open-research.batch5.v2`)

---

## 1. Research question

> Which molecular changes explain the combined acid–base optical and NMR observations of dye 2a, and what evidence distinguishes net changes in proton inventory from internal proton or bonding rearrangements within the same inventory?

Observations to explain (supplied, unchanged):

| condition | UV-Vis λmax (water) | tracked-H ¹H NMR (DMSO vs TMS) |
|---|---|---|
| acid (pH 2) | 350 nm | 6.95 ppm |
| neutral | — | 6.80 ppm |
| base (pH 14) | 440 nm | 6.10 ppm |

Tracked protons: the four aromatic H atoms adjacent to the two phenolic OH groups (parent atom ids **45, 46, 55, 56**). The C30N6O4 skeleton and the supplied atom mapping (1–60) are preserved in every candidate.

## 2. Candidate species

From the mapped SMILES (RDKit, explicit-H parse) we built **16 structures** — the neutral parent plus every chemically distinct tautomer, deprotonation and protonation site — all re-optimized and vibrated with GFN2-xTB/ALPB-water:

* **Tautomers (unchanged C30H20N6O4 inventory):** HYD1 (one arm azo→quinone-hydrazone), **HYD2** (both arms; phenol H59→N33, H60→N34), LACTIM (core N11–H8 → carbonyl O9).
* **Net proton loss:** PHENO1 (O58–H59 removed, −1), PHENO2 (both phenol OH, −2), BNH (lactam N11–H8, −1).
* **Net proton gain (+1):** AZH_a (azo N34, core-side), AZH_b (azo N35, phenol-side), OXH (carbonyl O9), CPH4 (bridge carbon C4; C1=C4 → C1–C4, conjugation-breaking), CP1 (arylidene C1), HYD2OX (quinoid O58 of the hydrazone form), HYD2IZ (hydrazone imine N36), HYD2AZ (hydrazone amine N33).
* **Net proton gain (+2):** AZH2_cc (N34+N33), AZH2_pp (N35+N36).
* Reference: TMS for NMR.

## 3. Methods

* **Thermochemistry:** GFN2-xTB/ALPB-water optimization + analytical Hessian for every conformer; free energies combined through **balanced proton-reference reactions** (X + H₃O⁺ → XH⁺ + H₂O, and pure tautomerizations) so that proton inventory is handled without hidden offsets.
* **Optics:** ORCA 6.1.1 full TD-DFT, CAM-B3LYP/def2-SVP, **CPCM(water)** to match the aqueous measurements (12 singlet states, xTB geometries, TightSCF). PBE0/def2-SVP run on P0/PHENO2/HYD2 as a functional-sensitivity check; TDA used only to screen the expanded acid set.
* **NMR:** ORCA 6.1.1 PBE0/def2-SVP GIAO with **CPCM(DMSO)** to match the DMSO observations; δ = σ(TMS) − σ(sample) with σ(TMS) computed at the same level (31.771 ppm). ORCA nucleus indexing was verified 0-based against the parent atom map (rows 44, 45, 54, 55 = parent H45, H46, H55, H56).
* **Spatial character:** orca_2json exports (MO coefficients + overlap) → fragment Mulliken populations (core / aryl linkers / azo N pairs / phenoxy arms) for HOMO−5…LUMO+2.
* All aggregation ran as managed-runtime programs (`code/analyze_results.py`, `code/analyze_acid.py`, `code/mo_fragments.py`); raw per-job evidence remains under `outputs/execution_jobs/<job_id>/`.

Consistency notes, reported transparently: the computed absolute NMR δ of the neutral parent (7.22 ppm) sits **+0.42 ppm** off the observed neutral value (6.80 ppm) — a systematic method offset, so **shift changes relative to the neutral parent** are the primary discriminator (anchored absolute values are also tabulated). PBE0 red-shifts the CT bands by 50–170 nm relative to CAM-B3LYP but preserves the species ordering, so all conclusions rest on within-method comparisons.

## 4. Base response (pH 14): an internal rearrangement, not deprotonation

**Assignment: the bis-hydrazone tautomer HYD2 — no net proton exchange.**

| evidence | observed | HYD2 (computed) | next-best alternatives |
|---|---|---|---|
| λmax | 440 nm | **465.3 nm** (S1 = brightest, f = 3.28, HOMO 136a→LUMO 137a, w = 0.775) | LACTIM 447.6 nm (+9.2 kcal, K≈10⁻⁷); BNH 426.1 nm (pKa 17.1); PHENO1/2 **639/609 nm** |
| Δδ (tracked H, vs neutral) | **−0.70 ppm** | **−0.65 ppm** (anchored δ 6.15 vs obs 6.10) | PHENO1 −0.48, PHENO2 −0.96, HYD1 −0.33 |
| thermodynamics | — | tautomerization **−1.32 kcal** (K ≈ 9:1) | deprotonation +21.0/+24.7/+23.3 kcal → pKa 15.4/18.1/17.1 (≤4% at pH 14) |

Three independent evidence classes converge on HYD2. The decisive exclusions are the phenolates: their phenolate→core charge-transfer character (LUMO 68% on the dione core, HOMO 51% on the phenoxy arms for PHENO2) puts them at 609–639 nm — far redder than the observed 440 nm — and their deprotonation pKa (15.4/18.1) makes them essentially unpopulated at pH 14 anyway. The mono-hydrazone HYD1 (−0.74 kcal) cannot be fully excluded as a minor component, but its NMR signature (−0.33 ppm) matches the base observation less well than HYD2 (−0.65 ppm).

**Answer to the inventory question (base side):** the principal optical switch into the base form is achieved **without any net proton exchange with the medium** — it is an internal proton/bonding rearrangement (azo ↔ quinone-hydrazone tautomerization).

## 5. Acid response (pH 2): NMR-consistent protonation, optics unresolved

The acid NMR shift is small (+0.15 ppm). The most favorable protonation, **azo N34 (AZH_a, −13.1 kcal)**, reproduces it (**+0.12 ppm**; anchored δ 6.92 vs observed 6.95). AZH_b (+0.06) and OXH (+0.04) are not excluded by NMR alone but fit worse.

The optics are not reproduced by any accessible protonated form:

| candidate (site) | ΔG of protonation (kcal) | λmax computed (nm) | verdict vs 350 nm |
|---|---|---|---|
| AZH_a (azo N34) | **−13.1** | 499.4 (full TD-DFT) | mismatch (+149 nm) |
| AZH_b (azo N35) | −12.9 | 538.2 (full TD-DFT) | mismatch |
| OXH (carbonyl O9) | −0.4 | 632.8 (full TD-DFT) | mismatch |
| AZH2_cc (2nd proton, N34+N33) | −9.0 (2nd step) | 474.3 (TDA) | mismatch |
| AZH2_pp (2nd proton, N35+N36) | −6.6 (2nd step) | 514.8 (TDA) | mismatch |
| HYD2OX (quinoid O58 of HYD2) | −5.3 | 483.5 (TDA) | mismatch |
| HYD2IZ (hydrazone imine N36) | +4.9 | 513.6 (TDA) | mismatch + endergonic |
| HYD2AZ (hydrazonium N33) | +31.5 | — | endergonic |
| CP1 (arylidene C1) | +6.7 | 738.4 (TDA) | mismatch + endergonic |
| **CPH4 (bridge C4)** | **+11.7** | **402.7 (full TD-DFT; 387.8 TDA)** | closest, still +53 nm, endergonic |

Every thermodynamically accessible protonation keeps the band red (474–633 nm). The only conjugation-breaking (blue-shifting) protonation — at the central bridge carbon, which converts C1=C4 into a single bond and quenches the visible CT band (f: 1.72 → 0.63 at 548 nm) — moves the spectrum toward the observation (402.7 nm) but remains 53 nm short and is endergonic, so it cannot dominate at equilibrium. **The 350 nm acid band is therefore left unassigned; this mismatch is retained rather than explained away** (`claim_acid_optics_unresolved`). Explanations outside the molecular scope (aggregation/H-banding of the neutral dye, specific acid co-solvation, excited-state proton transfer) were not testable within the present scope and are listed as remaining questions.

## 6. Why the phenolate hypothesis fails (mechanism)

Fragment Mulliken analysis explains the optical discrimination mechanistically: in every form the LUMO sits on the central dione core (58.6% for P0, 68.0% for PHENO2, 39.8% for HYD2). Deprotonating the phenols turns them into powerful donors (PHENO2 HOMO: 51% on the phenoxy arms vs 26% for P0), creating an ultra-low-energy donor→core CT state at 609–772 nm. Hydrazone formation instead removes the phenolic donors (they become quinoid acceptor rings), keeping the bright band a localized π→π* near 465 nm — which is what the experiment shows at pH 14.

## 7. Conclusions

1. **Base form = bis-hydrazone tautomer HYD2, formed by internal proton rearrangement with no net proton exchange** — supported jointly by optics (465 vs 440 nm), NMR (−0.65 vs −0.70 ppm) and thermochemistry (−1.32 kcal vs +21…+25 kcal for every deprotonation route). Phenolate, lactam-anion and lactim alternatives are rejected.
2. **Acid form = net protonation is consistent with the NMR (+0.15 ppm, best match azo-N-protonated AZH_a)** but the 350 nm acid absorption maximum is **not reproduced** by any of the 11 tested protonation sites/states; the assignment is retained as **unresolved** with quantified mismatches.
3. The combined evidence therefore **separates net proton inventory changes (acid-side NMR response) from internal rearrangement (base-side optical/NMR response)** — the principal color switch is tautomerization, not deprotonation.

Overall assessment: **partial** — the base response and the proton-inventory discrimination are fully supported; the acid-form optical assignment remains open.

## 8. Limitations and failed attempts

* Method error bars: ±20 nm (TD-DFT vertical), ±3 kcal (xTB), ±0.3 ppm absolute NMR (relative shifts ≈ ±0.1); implicit solvation only; conformer coverage 2–4 per species.
* Recovered failures (full list in `results.json.failure_report`): ORCA 6.1 `TDDFT` simple-keyword input errors (→ `%tddft` block), two MPI-aborted NMR jobs (rerun), an RDKit valence error in the first C-protonation build, two aggregation-script KeyErrors, and one balanced-reaction argument-order bug in `analyze_results.py` v1 — all fixed and rerun before any number entered this report.
* Resource use: 133 engine starts, ≈82.3 allocated core-hours, ≈2.7 h session wall-clock (48-core budget, 204.8 GB, no GPU).
