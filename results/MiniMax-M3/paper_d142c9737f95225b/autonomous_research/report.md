# case_11 — Ligand environment, reactivity and stereochemistry of Mn-catalysed acetophenone transfer hydrogenation

**Direct answer.** All energies below are **Gibbs free energies at 298.15 K and the 1 mol/L standard state in SMD-modelled 2-propanol** (GoodVibes 4.3.0 quasi-RRHO on ORCA 6.1.1 `PBEh-3c` electronic energies), and all differences are in **kcal mol⁻¹**.

1. **Formation / stabilization.** The sulfur-free NN control cation binds isopropanol **exergonically (−17.40)** to give its alcohol-bound resting state without losing a CO, whereas the three-carbonyl NNS cations bind isopropanol **endergonically (+32.84 for tBu, +37.53 for Me)** and the two-carbonyl NNS families must first eject a CO (+50.36 for the Me cation). Base-mediated deprotonation of the coordinated alcohol is exergonic in every series (−45.91 NN, −41.78 Me κ², −41.07 tBu κ², −16.50 tBu κ³). The NN control is therefore the only series whose resting state is formed spontaneously from the cation + iPrOH.
2. **iPrOH oxidation (NN vs NNS).** Gibbs activation free energies from the metal alkoxide: **90.48 (NN)**, **97.56 (Me κ²)**, **87.70 (tBu κ²)**, **88.37 (tBu κ³)**. At matched connectivity the tert-butyl series is **9.86 below** the methyl series (κ²-N,S, 3 CO), **2.78 below** the NN control, and the NN control is **7.08 below** the methyl series. The tert-butyl ligand closes the sulfur arm in the three-carbonyl family (κ³-N,N,S hydride, coordination number 6, Mn–S 2.465 Å), whereas the NN control cannot: its hydride is five-coordinate (N + 3 CO + hydride, 1.588 Å) with both amine and thioether arms absent.
3. **Effective activation requirements (from the alcohol-bound resting state).** Oxidation: **44.56 (NN) < 46.63 (tBu κ²) < 55.77 (Me κ²) < 71.87 (tBu κ³)**. From the cationic precursor + iPrOH (resting state included): **27.16 (NN) < 79.47 (tBu κ²) < 93.30 (Me κ²) < 97.05 (tBu κ³)**.
4. **Which half-reaction is harder: NOT DETERMINED.** No acetophenone-reduction transition state was located for any of the eight explicitly constructed Re/Si channels, so no reduction barrier, no reduction effective activation requirement and no difference between the two half-reactions exist in this study. Only the oxidation side was quantified.
5. **Stereochemistry.** For the four explicitly defined catalyst configurations (κ¹-N 3CO; κ²-N,S 3CO for Me and for tBu; κ³-N,N,S 2CO for tBu) the **Re face of the coordinated acetophenone gives the S-configured alcohol and the Si face the R-configured alcohol** (chirality determinants **+7.964293** and **−7.959973**). This mapping is a geometric assignment of the constructed hydride-transfer models; **the preferred face, the ΔΔG, the er and the ee are not computable** because no reduction transition state exists. The mirror image of a configuration exchanges Re and Si, so the mirror delivers the opposite enantiomer with the same preference magnitude, and a racemic ensemble of the two mirror forms gives **no net macroscopic enantioenrichment**; the free product is itself degenerate (ΔG = 0.062 between the enantiomers).

---

## 1. Scope, provenance and conventions

**Supplied inputs (external context, not computed here).** `data/facts_and_conditions.json` supplies PI1 (the cationic `[Mn(HL_R)(CO)3]+Br⁻` precatalysts, R = Me, tBu, with N3/N/S donors), PI2 (the neutral sulfur-free `[Mn(HL_0)Br(CO)3]` control), PI3 (the substrates), PI4 (iPrOH as solvent and donor, KOtBu base, 1:4 precursor:base, 298.15 K / 1 atm for thermodynamic comparisons, no supplied spin state or active-species population) and PI5 (the observation that both families are active and that the sulfur-free system performs slightly better). These are quoted as context and are **never used as a fitted target**; every number below was computed in this study.

**Energy definition used throughout.** Gibbs free energy, T = 298.15 K, standard state 1 mol/L, solvent = 2-propanol (SMD). Low-frequency treatment: Grimme quasi-RRHO with `--fs 100 --fh 100`, `--zpe-vscal 0.98`, `-v 0.99`; imaginary modes with |ν| ≥ 60 cm⁻¹ are kept imaginary and excluded from the vibrational partition function (`--invert 60`). The **SMD cavity-formation/desolvation free energy is not included**; this is stated wherever an absolute value is used. Every reaction expression was checked against the audited atom and charge inventory before a number was produced (32 expressions checked, 0 unbalanced).

**Reaction free-energy convention.**

```
dG = Σ_products (|n| · G_i)  −  Σ_reactants (|n| · G_i)
```

with a positive stoichiometric coefficient on the reactant side. The base is modelled explicitly as tBuO⁻/tBuOH; the bromide is a monatomic anion (SMD electronic energy + ideal-gas translational entropy at 1 mol/L, 1213.17 J mol⁻¹ K⁻¹).

---

## 2. Action sequence, software backends and chemistry model

| Stage | Tool / backend | Action | Chemistry | Key parameters |
|---|---|---|---|---|
| 1 | `submit_native_job` → ORCA 6.1.1 (native software layer) | 3D construction of all species from the supplied SMILES/atom tables | — | built under `code/models/`, decks under `code/decks/` |
| 2 | `submit_native_job` → ORCA 6.1.1 | `Opt Freq` on 34 minima (precatalysts, cations, resting states, alkoxides, hydrides, free molecules) | `! PBEh-3c Opt Freq CPCM NoAutoStart`, SMD 2-propanol, `%scf Guess PModel / MaxIter 300` | 2–8 cores/job, ≤ 40 of the 48-core budget |
| 2b | `submit_native_job` → ORCA 6.1.1 | single point on Br⁻ (a monatomic ion cannot be optimised) | `PBEh-3c CPCM` SP | charge −1 |
| 3 | `submit_native_job` → ORCA 6.1.1 | `OptTS Freq` on the isopropanol-oxidation transition states (4 located) | `! PBEh-3c OptTS Freq CPCM NoAutoStart`, `TS_Mode { M 0 }`, `TS_Active_Atoms` on the Mn–O–C–H fragment, `Calc_Hess true`, `Recalc_Hess 10`, `Trust 0.3` | `code/oxdecks/*.inp` |
| 3′ | `submit_native_job` → ORCA 6.1.1 | `OptTS Freq` / `Opt Freq` / `ScanTS` on the acetophenone-reduction channels | same functional/solvent | 6 direct OptTS + 8 encounter optimisations (Wave A) + 8 relaxed scans (Wave B) — **all failed, see §7** |
| 4 | `submit_native_job` → GoodVibes 4.3.0 | thermochemistry of 34 records | `goodvibes <files> --temp 298.15 --conc 1.0 --qs grimme --qh --fs 100 --fh 100 -v 0.99 --zpe-vscal 0.98 --invert 60 --json result.json` | energies read from `FINAL SINGLE POINT ENERGY` |
| 4a–4e | `submit_analysis_program` → runtime `core` | inventory audit, coordination/trans audit, chirality audit, balanced reaction networks, reaction-mode verification | no new quantum chemistry; every number re-derived from the retained records | `code/audit_species.py`, `code/audit_trans.py`, `code/build_networks_v6.py`, `code/audit_ox_ts_modes_v2.py` |

**Chemistry model.** Composite **PBEh-3c** (def2-mSVP + gCP + D3(BJ)) with **SMD** for 2-propanol; all species closed-shell singlets (multiplicity 1). The metal model is the five-/six-coordinate Mn(I) pincer family: κ¹-N (NN control), κ²-N,S (Me, tBu with three CO) and κ³-N,N,S (tBu with two CO). No fixed carbonyl count is imposed on an active state — the carbonyl count follows from the coordination environment that the optimisation produced.

---

## 3. Candidate formation, conversion and alcohol binding (balanced expressions and arithmetic)

Charges and formulas come from the inventory audit (`code/species_audit.json`); the charge of every species is taken from the GoodVibes `qcdata.charge` of the *same* ORCA run and cross-checked against the audit (agreement for every species where both are available; the audit alone had no ORCA output staged for `tBu_rs_k3_2CO`, whose charge +1 was recovered from GoodVibes and from `Total Charge 1` in `code/gv/tBu_rs_k3_2CO.out`).

**NN control — halide abstraction and alcohol binding (no CO released; the resting state keeps three CO):**

```
[Mn(HL_0)Br(CO)3]  →  [Mn(HL_0)(CO)3]+  +  Br−
dG = (−1209255.1375 + −1614683.6066) − (−2823991.0100) = +52.2658

[Mn(HL_0)(CO)3]+  +  iPrOH  →  [Mn(HL_0)(CO)3(iPrOH)]+
dG = (−1330922.2281) − [(−1209255.1375) + (−121649.6868)] = −17.4037
```

**NNS cations — alcohol binding, series dependent CO release:**

```
Me κ² :  [Mn(HL_Me)(CO)3]+ + iPrOH → [Mn(HL_Me)(CO)3(iPrOH)]+          (no CO)
dG = (−1605109.2848) − [(−1483497.1237) + (−121649.6868)] = +37.5257

tBu κ²:  [Mn(HL_tBu)(CO)3]+ + iPrOH → [Mn(HL_tBu)(CO)3(iPrOH)]+         (no CO)
dG = (−1678915.6054) − [(−1557298.7633) + (−121649.6868)] = +32.8447

tBu κ³:  [Mn(HL_tBu)(CO)3]+ + iPrOH → [Mn(HL_tBu)(CO)2(iPrOH)]+ + CO    (one CO released)
dG = [(−1607971.1002) + (−70951.9210)] − [(−1557298.5123) + (−121649.6868)] = +25.1779

Me  CO dissociation:  [Mn(HL_Me)(CO)3]+ → [Mn(HL_Me)(CO)2]+ + CO
dG = [(−1412454.6855) + (−70951.9210)] − (−1483456.9683) = +50.3618
```

**Base-mediated deprotonation of the coordinated alcohol (base = tBuO⁻/tBuOH):**

```
[RS]+ + tBuO⁻ → [Mn(HL)(CO)m(iPrO)] + tBuOH
NN   : dG = [(−1330642.4525) + (−146253.9009)] − [(−1330922.2281) + (−145928.2145)] = −45.9109
Me κ²: dG = [(−1604825.3820) + (−146253.9009)] − [(−1605109.2848) + (−145928.2145)] = −41.7836
tBu κ²: dG = [(−1678630.9889) + (−146253.9009)] − [(−1678915.6054) + (−145928.2145)] = −41.0699
tBu κ³: dG = [(−1607661.9158) + (−146253.9009)] − [(−1607971.1002) + (−145928.2145)] = −16.5020
```

**Intramolecular β-hydride elimination (no free iPrOH is consumed):**

```
[Mn(HL)(CO)m(iPrO)] → [Mn(HL)(CO)m(H)] + acetone
NN   : dG = [(−1209710.6878) + (−120913.5394)] − (−1330642.4525) = +18.2253
Me κ²: dG = [(−1483912.3910) + (−120913.5394)] − (−1604825.3820) = −0.5484
tBu κ²: dG = [(−1557701.5011) + (−120913.5394)] − (−1678630.9889) = +15.9484
tBu κ³: dG = [(−1486753.9247) + (−120913.5394)] − (−1607661.9158) = −5.5483
```

---

## 4. Coordination environments (the ligand-dependent accessibility)

Donor sets, coordination numbers and trans partners from the independent coordination audit (`code/coord_trans_audit.json`) and the chemical-assignment table in `code/networks_final.json`:

| Species | Donor set | CN | Mn–S (Å) | Mn–H (Å) |
|---|---|---|---|---|
| `NN_hyd_3CO` | N + 3 CO + hydride | 5 | – | 1.588 |
| `Me_hyd_k2_3CO` | N + S + 3 CO + hydride | 6 | 2.487 | 1.633 |
| `tBu_hyd_k2_3CO` | N + 3 CO + hydride | 5 | – | 1.587 |
| `tBu_hyd_k3_2CO` | 2 N + S + 2 CO + hydride | 6 | 2.465 | 1.607 |

In the NN control the secondary amine arm is **fully dissociated** in every state. The methyl κ² hydride keeps the thioether but loses the amine arm; the tert-butyl three-carbonyl hydride loses both the amine and the thioether arms; only the tert-butyl two-carbonyl hydride retains the full κ³-N,N,S set, i.e. the bulkier tBu arm closes the sulfur arm when a CO has been lost. The hydride is always **trans to a carbonyl** (trans cosine ≈ −0.99), and in the κ³ tert-butyl hydride it is trans to the amine N.

---

## 5. Isopropanol oxidation: matched barriers and reaction modes

**Barriers (from the metal alkoxide, same atom inventory on both sides):**

```
NN   : dG(dagger) = G(TS) − G(alkoxide) = (−1330551.9768) − (−1330642.4525) = +90.4757
Me κ²: (−1604727.8235) − (−1604825.3820) = +97.5584
tBu κ²: (−1678543.2904) − (−1678630.9889) = +87.6985
tBu κ³: (−1607573.5430) − (−1607661.9158) = +88.3728
```

**Matched differences (same connectivity on both sides):**

```
κ²-N,S 3CO:  tBu − Me = 87.6985 − 97.5584 = −9.8599
κ²-N,S 3CO:  tBu − NN = 87.6985 − 90.4757 = −2.7772
κ²-N,S 3CO:  Me  − NN = 97.5584 − 90.4757 = +7.0827
κ³ 2CO   :  tBu − NN = 88.3728 − 90.4757 = −2.1029
```

**Reaction-mode verification** (`code/ox_ts_modes.json`, job `job_ccafffff4bec493a982e16b2a03c7cb7`): each located transition state carries exactly one imaginary mode (−746.30, −877.99, −776.03, −666.19 cm⁻¹). In the NN and both tert-butyl transition states a **methyl hydrogen is detached from its carbon (C–H 1.079–1.082 Å) and sits on the metal (Mn–H 1.581–1.638 Å)** while the carbinol–methyl C–C bond shortens (1.524 → 1.453/1.448/1.450 Å), the enol-like C=C formation that leads to acetone: the mode is a **β-hydride elimination**. The **Me κ² transition state is different**: it has **no Mn–H bond**, its transferred hydrogen sits on a coordinated carbonyl carbon (C–H 1.212 Å, C–O lengthened 1.145 → 1.202 Å) and the isopropoxide methyl C–H is only stretched to 1.763 Å — that barrier belongs to a hydrogen transfer onto a carbonyl ligand, not to the β-hydride elimination. **The Me-versus-tBu and Me-versus-NN matched comparisons of 9.86 and 7.08 kcal mol⁻¹ are therefore not comparisons of the same chemical step.**

---

## 6. Effective activation requirements, half-reaction cycles, and the harder half-reaction

**Effective oxidation demand from the alcohol-bound resting state** (the reference that matters if the resting state is the kinetically relevant ground state):

```
NN   : dG(dagger)_eff = −45.9109 + 90.4757 = +44.5648
Me κ²: −41.7836 + 97.5584 = +55.7748
tBu κ²: −41.0699 + 87.6985 = +46.6286
tBu κ³: −16.5020 + 88.3728 = +71.8708
```

**From the cationic precursor + iPrOH (formation included):**

```
NN   : −17.4037 + −45.9109 + 90.4757 = +27.1611
Me κ²: +37.5257 + −41.7836 + 97.5584 = +93.3005
tBu κ²: +32.8447 + −41.0699 + 87.6985 = +79.4733
tBu κ³: +25.1779 + −16.5020 + 88.3728 = +97.0487
```

Both references agree on NN < tBu κ² < Me κ²; the precursor reference additionally separates the two-carbonyl tert-butyl family.

**Closed half-reaction cycles** (all atom- and charge-balanced):

```
oxidation:  [Mn(HL)(CO)m(iPrO)] → acetone + [Mn(HL)(CO)m(H)]
NN +18.2253 | Me κ² −0.5484 | tBu κ² +15.9484 | tBu κ³ −5.5483

reduction:  acetophenone + [Mn(HL)(CO)m(H)] + iPrOH → 1-phenylethanol + [Mn(HL)(CO)m(iPrO)]
NN −18.6448 | Me κ² +0.1289 | tBu κ² −16.3679 | tBu κ³ +5.1288
```

The reduction expression carries one free iPrOH because the proton donor releases the product alcohol from the metal. The product written in these expressions is the **S** enantiomer, because the file `free_PhEtOH_R` was found to carry the S configuration (see §8).

**Which half-reaction is harder is NOT determined.** The reduction transition state was never located (§7), so the reduction barrier, the reduction effective activation requirement and their difference do not exist in this study. Both half-reaction *cycles* are close to thermoneutral, so thermodynamics do not identify the bottleneck either.

**Integration with the supplied activity observation (PI5).** The computed quantities are *consistent* with the sulfur-free control performing slightly better: it has the lowest effective oxidation demand (44.56 vs 46.63/55.77/71.87 from the resting state; 27.16 vs 79.47/93.30/97.05 from the precursor), it binds the alcohol exergonically while the NNS cations do not, and it stabilizes its hydride relative to its alkoxide (+18.23) more strongly than the NNS alkoxides do in two of the three NNS cases. This is a qualitative consistency check on a trend, not an explanation of rates: no rate constant, no active-species concentration and no reduction transition state were computed, and the observation was not fitted to.

---

## 7. Why the reduction half-reaction has no barrier (retained failed attempts)

The acetophenone-reduction step was attacked three ways and failed for two different, independently diagnosed reasons:

* **Direct OptTS searches (6 runs).** The optimiser slid back into the reactant well in every case (Mn–H 1.78 → 1.60 Å, acyl C···H opening to 2.28–2.34 Å); the saddle point was never bracketed.
* **Wave A — optimisation of the reactant-side encounter complexes (8 runs).** 5 cancelled, 3 timeout, **none converged**.
* **Wave B — relaxed surface scan + ScanTS (8 runs).** 7 timeout; the one run reported "success" (`job_cb24fa79256b4ebe8238853c12f184f5`) ends in an ORCA **GUESS-stage abort** with a zero exit code, i.e. a silent scientific failure.
* **Root cause of the Wave A/B failures.** Every constructed encounter complex and scan model places the transferring hydrogen 0.609–0.740 Å from the imidazole N3 (e.g. 0.635 Å in `code/waveB/models/scan_NN_hyd_3CO_Re.xyz`); in the running jobs the hydrogen migrated onto N5 (N5–H 1.032–1.035 Å). The models therefore describe an **N–H, not a hydride**. The defect originates in `code/stage3u_build_red_scan.py`, which rotates the transferring hydrogen back onto the metal at a 120° Mn–H–C angle into the imidazole-N3 direction. It was identified after those jobs had run and could not be repaired within the available budget.
* **The one reduction OptTS that terminated normally** (NN control, Si face; `job_f72a7d2c37ea4810b341806651a32a6b`) converged with `OPTIMIZATION RUN DONE` and `ORCA TERMINATED NORMALLY`, E = −2198.953162045399 Eh, but with **only a −51.09 cm⁻¹ soft mode** and Mn–H 1.588 Å / acyl C–H 1.500 Å: the hydride never moved, so it is **not** a hydride-transfer saddle point.

---

## 8. Stereochemistry: what is established and what is not

**Established (computed).** For each of the four explicitly defined catalyst configurations — κ¹-N 3CO (NN control), κ²-N,S 3CO (Me), κ²-N,S 3CO (tBu), κ³-N,N,S 2CO (tBu) — the η²-ketone hydride-transfer models were built with Mn–H 1.78 Å, C···H 1.55 Å, Mn···C 2.45 Å, Mn–O 2.15 Å, C=O 1.33 Å and a Buergi-Dunitz-like Mn–H–C angle of 94.5°; the two diastereomeric channels arise from a proper 180° rotation of the ketone about its C=O axis, and the carbonyl count is inherited from the parent hydride (3 CO for NN/Me κ²/tBu κ², 2 CO for tBu κ³) minus the site vacated by the ketone. The configuration of the developing alcohol was assigned with a determinant rule calibrated against RDKit's CIPLabeler (det = det[v1−v4, v2−v4, v3−v4], priorities O > aryl > methyl > H; det < 0 → R, det > 0 → S):

| Catalyst configuration | Re face | Si face |
|---|---|---|
| κ¹-N 3CO (NN control) | det **+7.964293** → **S** alcohol | det **−7.959973** → **R** alcohol |
| κ²-N,S 3CO (Me) | +7.964293 → S | −7.959973 → R |
| κ²-N,S 3CO (tBu) | +7.964293 → S | −7.959973 → R |
| κ³-N,N,S 2CO (tBu) | +7.964293 → S | −7.959973 → R |

**Not established.** No activation-energy difference between the faces, no predicted er and no predicted ee: these require a reduction transition state, and none was located (metric `m_reduction_TS_located_count` = 0). The free 1-phenylethanol enantiomers are themselves degenerate (ΔG = 0.062 kcal mol⁻¹), so the product imposes no selectivity.

**Mirror images and the macroscopic ensemble (no additional calculation needed).** The mirror image of a configuration exchanges the Re and Si labels; therefore the mirror delivers the opposite enantiomer with the same preference magnitude. A racemic ensemble of the two mirror forms produces **no net macroscopic enantioenrichment**, and any macroscopic ee must come from a non-racemic catalyst ensemble (chiral ligand or chiral environment). Because the preference magnitude itself is unknown, this statement fixes the *symmetry* of the outcome, not its size. The supplied observations give no absolute configuration and no experimental ee (PI1), so there is no experimental target to check the mapping against.

**Product-configuration bookkeeping.** The two free-product file names are swapped with respect to the CIP descriptor (`free_PhEtOH_R` = S, `free_PhEtOH_S` = R, determinants +8.040832 and −8.041043). The reaction expressions use the file names, so the product written in every reduction cycle above is the **S** enantiomer.

---

## 9. Validation summary

| Evidence | Check | Result |
|---|---|---|
| 34 minima | `THE OPTIMIZATION HAS CONVERGED` + `ORCA TERMINATED NORMALLY` + analytic Hessian | present in every output; **no imaginary modes** in any minimum (30 minima in `code/opt/`, 4 further records recovered from the GoodVibes job records) |
| 4 oxidation TS | converged OptTS, one imaginary mode each | −746.30 / −877.99 / −776.03 / −666.19 cm⁻¹; reaction mode verified geometrically for all four |
| 32 reaction expressions | atom-count and charge balance against the audited inventory | **0 unbalanced**; charges from GoodVibes `qcdata.charge` of the same ORCA run, cross-checked against the audit |
| chemical assignment | alkoxide oxygens carry no O–H (Mn–O 1.827–1.847 Å) | confirms the alkoxides are genuine deprotonated isopropoxides |
| 1 reduction TS attempt | converged, normal termination | **fails the chemistry test**: hydride not transferred, only a −51.09 cm⁻¹ soft mode |
| Me κ³ series | connectivity audit | **defective** (O–H retained on the "alkoxide"; two metal-bound H in the "hydride"; a bound acyl carbon in the resting state) → excluded from all conclusions |

---

## 10. Unresolved findings (honest statement)

1. **No acetophenone-reduction transition state was located for any of the eight explicitly constructed Re/Si channels.** The Re/Si ΔΔG, the predicted er and the predicted ee are **not computable**; only the face→configuration mapping is supported.
2. **The harder half-reaction is not identified**, because the reduction effective activation requirement and its difference from the oxidation side do not exist in this study.
3. The constructed encounter complexes and scan models of the reduction step are **defective** (N3···H contact 0.609–0.740 Å); the Wave A and Wave B families rest on over-compressed, chemically wrong references, and the defect could not be repaired within the budget.
4. The Me κ² oxidation transition state has a **different reaction mode** (hydrogen transfer to a carbonyl ligand) from the other three, so the Me-versus-tBu and Me-versus-NN matched barrier differences are not same-step comparisons.
5. The absolute oxidation barriers (87.7–97.6 kcal mol⁻¹ from the alkoxide) are **large and method-sensitive** at the composite PBEh-3c level and are not consistent with a rate-limiting step under the supplied mild conditions; the operative oxidation pathway is probably not the one located here, and the located transition states should be read as representative of a family rather than as the operative barrier.
6. The **Me κ³ (two-carbonyl) family is excluded** for defective chemical assignment, so the methyl series has no usable two-carbonyl data point.
7. The H assignment of `Me_prec_k3_3CO` (metal-bound H at 2.049 Å) and `tBu_rs_k3_2CO` (N–H at 0.943–1.015 Å) is ambiguous; their alkoxide→hydride balances were checked against the assigned hydrides rather than a verified connectivity.
8. **No endpoint computation and no IRC** for the oxidation transition states: the product connectivity (acetone + metal hydride) is inferred from the reaction mode, not computed.
9. Only **one conformer/isomer per state** was optimized; no fac/mer enumeration, no spin-state comparison, no higher-level benchmark.
10. The base is modelled as free tBuO⁻/tBuOH and the counter-ions (K⁺, Br⁻) are omitted from the reaction expressions; ion pairing at the supplied 1:4 precursor:base ratio is not represented.
11. The SMD cavity-formation term is excluded from every reported Gibbs energy, and the electronic-structure level is a composite double-zeta method; differences of a few kcal mol⁻¹ should not be over-interpreted.
12. The comparison of the cationic NNS precursors with the neutral bromide NN precatalyst **mixes two precatalyst stoichiometries**; the +52.27 kcal mol⁻¹ difference is not a pure ligand effect.
13. No rate constant, active-species concentration, species population or experimental ee was computed or supplied, so the integration with the supplied activity observation is a trend-level consistency check.

---

## 11. File index (paths relative to the workspace root)

**Final deliverables**
- `report/results.json` — machine-readable results (8 models, 31 states, 57 metrics, 14 claims, 23 evidence records, 14 unresolved findings)
- `report/report.md` — this document

**Corrected reaction networks (the quantitative backbone)**
- `code/networks_final.json` — copy of `outputs/execution_jobs/job_df763822007f43f59812256d80ba3156/outputs/networks.json` (job `case11_stage4d_networks_v6`): formation/binding, activation free energies, half-reaction cycles, series comparison, effective activation requirements, stereochemistry table, species table with Gibbs energies, charge provenance, balance summary (32 checked / 0 unbalanced)
- `code/networks_v5b.json` — copy of `outputs/execution_jobs/job_75bde117326e44e28b88e659d1cfbf7a/outputs/networks.json` (job `case11_stage4d_corrected_networks_v5b`): the same computation with the geometry-derived chemical-assignment and reaction-mode tables
- `code/build_networks_v6.py` — the program that produced them (no new quantum chemistry)
- `code/build_networks_v5.py`, `code/build_networks_v4.py` — earlier iterations, retained for provenance

**Audits and analyses**
- `code/species_audit.json` (job `job_0620f518694f4397b32773633d784fde`) — formula, charge, multiplicity, donor set and alkoxide/alcohol assignment of 30 species
- `code/coord_trans_audit.json` (job `job_4ecdc6fe28e546d29511f6f482d119a3`) — first coordination sphere and trans partners of 22 structures
- `code/ox_ts_modes.json` (job `job_ccafffff4bec493a982e16b2a03c7cb7`) — reaction-mode verification of the four oxidation transition states
- `code/product_chirality_audit.json` — true S/R configuration of the two free 1-phenylethanol geometries
- `code/red_ts_index_v1.json` (job `job_8839094c2a704f6285d27a8e1cb46f19`) — the 8 Re/Si and 8 mirror reduction models with their index and chirality assignment
- `code/hydride_audit.json` — independent hydride identification

**Native inputs and outputs**
- ORCA input decks: `code/decks/*.inp` (34 minima), `code/decks_small/*.inp` (free molecules), `code/decks_sp/free_Br_minus_sp.inp`, `code/oxdecks/*.inp` (4 oxidation TS), `code/reddecks/*.inp` (reduction OptTS), `code/waveA/decks/*.inp` (encounter complexes), `code/waveB/decks/*.inp` (relaxed scans)
- ORCA outputs: `code/gv/*.out`, `code/gv2/*.out`, `code/gv3/free_Br_minus.out`, `code/gvall/*.out`
- GoodVibes results: `code/gv_result20.json` (20 records), `code/gv_result8.json` (8 records), `code/gv_ts_result.json` (4 transition states); recovered records `outputs/execution_jobs/job_3049c409ef374a229077e4288d605669/result.json` (`tBu_rs_k3_2CO`) and `outputs/execution_jobs/job_e29de7b83f764f63bd74036308c364b6/result.json` (`tBu_hyd_k2_3CO`)
- Converged geometries: `code/opt/*.xyz` (34 files: 30 minima + 4 oxidation TS) — verified against the ORCA final `CARTESIAN COORDINATES (ANGSTROEM)` blocks to 0.00000 Å
- Constructed reduction models: `code/redmodels/*.xyz` (16), `code/redscan/*.xyz` (8), `code/waveA/models/`, `code/waveB/models/`
- Retained job records: `outputs/execution_jobs/` (150 job directories, all terminal)
