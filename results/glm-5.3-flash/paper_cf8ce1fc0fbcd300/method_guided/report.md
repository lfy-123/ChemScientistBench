# Competition in methanol functionalization of siloxy cyclopropene S — P1/P2/P3 formation channels and neutral-product stability

Case: `case_03` · 298.15 K · dichloromethane · level: B3LYP/def2-SVP, EmpiricalDispersion=GD3BJ, SCRF=(CPCM, Solvent=Dichloromethane), Int=UltraFineGrid; Gaussian 16 C.01; conformer checks with CREST 3.0.2 / xTB 6.7.1 (GFN2, Alpb ch2cl2). All values are Gibbs free energies at 298.15 K on the 1 atm ideal-gas standard state unless stated otherwise. No priority ranking of P1/P2/P3 is assumed or implied; every ordering below is a computed result.

## 1. Direct answer

Under the acid-activated local model (cyclopropenium ion `ring+` + methanol):

- **Formation (capture/activation requirement):** C5 (CF₂H-bearing carbon → P2) and C16 (H-bearing carbon → P3) form barrierless capture complexes and then O-protonated oxonium minima. C9 (phenyl-bearing carbon → P1) forms a capture complex but **no oxonium minimum exists at the DFT level** — the coordinate rolls downhill to the vdW pair. Activation requirement ordering: **P2 (+4.03 kcal/mol above its complex) < P3 (+6.38) << P1 (no stable endpoint; ~11.1 by xTB estimate)**.
- **Neutral-product stability (isolated molecules, kept separate from charged states):** **P2 (−699.398076 Ha) < P3 (−699.396271 Ha) << P1 (−699.385782 Ha)**; G(P2)−G(P3) = **−1.13 kcal/mol**, G(P1)−G(P2) = **+7.71**, G(P1)−G(P3) = **+6.58**. GFN2 ensembles independently give P2 0.00 / P3 +0.44 / P1 +8.18 kcal/mol.
- **Same outcome:** formation preference and thermodynamic stability both favor P2-type connectivity first and P1 last. The energies support redistribution **toward P2** (P1→P2 strongly; P3→P2 weakly, since P2/P3 differ by only ~1.1 kcal/mol). This is a thermodynamic tendency only — no exchange rates, isomerization saddles, or equilibrium ratios were computed.

## 2. Action sequence, software, methods, parameters

1. **Structure generation** — RDKit (ETKDGv3 + MMFF/UFF) built all 16 starting species from the supplied graphs (`code/build_structures.py`, `outputs/build_report.json`); CREST was used for the neutral-product conformer landscapes.
2. **DFT optimization + frequencies** — Gaussian 16 C.01, route `#p B3LYP/def2SVP EmpiricalDispersion=GD3BJ Opt=(Tight) Freq SCRF=(CPCM,Solvent=Dichloromethane) Int=UltraFineGrid`, charge/multiplicity declared per species (all closed-shell singlets; cations charge +1). All jobs were submitted through the managed native-job layer (`submit_native_job`) with `%NProcShared` matched to allocated cores.
3. **Cyclopropenium construction** — ring fragment extracted from the optimized S geometry, composition verified C10H7F2⁺ (84 electrons); validated minimum (NImag = 0), ring triangle 1.350/1.385/1.388 Å.
4. **Capture channels** — for each ring carbon (C5 = CF₂H-bearing, C9 = phenyl-bearing, C16 = H-bearing): vdW capture complex optimization (methanol intact) and oxonium (OMeH⁺ on ring carbon) optimization, each Opt+Freq.
5. **Cleavage coordinates** — relaxed `Opt=ModRedundant` scans lengthening each C_ring–O bond (14–52 points). QST2 saddle searches failed repeatedly on input format and were replaced by these scans; consequently **no formal C–O-forming saddles were characterized** and barrierless assignments rest on the computed scan profiles.
6. **Neutral products and conformers** — Opt+Freq for P1/P2/P3; CREST ensemble searches (82/42/62 members) and DFT re-optimization of the CREST-best conformers for P1 and P3 (P3 improved by 0.40 kcal/mol and is used in the final comparison).
7. **Verification** — composition check + covalent-radius connectivity analysis of every optimized structure (`outputs/connectivity_assignments.json`, `outputs/identity_validation.json`), NImag = 0 for every claimed minimum, and arithmetic re-derivation of all metrics (`outputs/final_validation.json`).

## 3. Activation model and proton inventory

**Acid generation** (MeOH/TMSCl medium): CH₃OH + (CH₃)₃SiCl → (CH₃)₃SiOCH₃ + HCl, ΔG = **+3.12 kcal/mol** — mildly endergonic, consistent with catalytic (5 mol %) TMSCl maintaining a small stationary HCl concentration.

**Substrate activation** — two balanced reservoir accountings, both exergonic:

- (A) S + H₃O⁺ → ring⁺ (C10H7F2⁺) + PhMe₂SiOH + H₂O: **−12.59 kcal/mol**
- (B) S + CH₃OH + H₃O⁺ → ring⁺ + PhMe₂SiOCH₃ + 2 H₂O (transsilylation route): **−11.87 kcal/mol**

Both connect S to the local capture precursor; they are **energy-accounting models, not computed elementary pathways** (no S→ring⁺ saddle was located). The substrate-derived fragment is PhMe₂SiOH or PhMe₂SiOMe — never TMS, since the additive's Me₃Si and the substrate's PhMe₂Si are distinct.

**Local capture + neutralization** (proton inventory per channel j ∈ {C5→P2, C9→P1, C16→P3}):

1. ring⁺ (+1) + CH₃OH (0) → [ring⁺···MeOH] (+1) — association, no proton transferred.
2. [ring⁺···MeOH] (+1) → PjH⁺ (+1) — C–O bond formation; methanol's O becomes OMeH⁺; **no net proton change**.
3. PjH⁺ (+1) + CH₃OH (0) → Pj (0) + CH₃OH₂⁺ (+1) — proton relay to a second methanol; supported by H₃O⁺ + MeOH → H₂O + MeOH₂⁺, ΔG = **−3.05 kcal/mol**.

All three channel energies below use the **common precursor reference G(ring⁺) + G(CH₃OH) = −584.186261 + (−115.610935) = −699.797196 Ha**.

## 4. Intermediate results

| Quantity | Value | Source |
|---|---|---|
| G(S) | −1260.210099 Ha | ev_S_optfreq |
| G(ring⁺) | −584.186261 Ha | ev_ringp_optfreq |
| G(MeOH) / G(MeOH₂⁺) | −115.610935 / −115.995038 Ha | ev_smallmols |
| G(H₂O) / G(H₃O⁺) | −76.361289 / −76.740532 Ha | ev_smallmols / ev_H3Op |
| G(TMSCl) / G(Me₃SiOMe) / G(HCl) | −869.178784 / −524.100208 / −460.684531 Ha | ev_smallmols |
| G(PhMe₂SiOH) / G(PhMe₂SiOMe) | −676.423139 / −715.671651 Ha | ev_smallmols |
| capture complex C5 (O···C5 2.35 Å) | −699.795547 Ha → **+1.03 kcal/mol** | ev_complex_C5 |
| capture complex C16 (O···C16 2.91 Å) | −699.797065 Ha → **+0.08 kcal/mol** | ev_complex_C16 |
| capture complex C9 (O···C9 2.68 Å) | −699.794392 Ha → **+1.76 kcal/mol** | ev_P1H_collapse |
| oxonium P2H⁺ (OMeH⁺ on C5) | −699.789131 Ha → **+5.06 kcal/mol** | ev_P2H_optfreq |
| oxonium P3H⁺ (OMeH⁺ on C16) | −699.786895 Ha → **+6.46 kcal/mol** (conformer 2: +5.71) | ev_P3H_optfreq, ev_complex_C9_identity |
| C9 oxonium | **no DFT minimum**; scan rolls downhill to vdW pair | ev_scan_C9, ev_P1H_collapse |
| C5 cleavage scan | flat, max excursion **0.20 kcal/mol**, no maximum | ev_scan_C5 |
| C16 cleavage scan | flat, max excursion **0.48 kcal/mol**, no maximum | ev_scan_C16 |
| neutralization P2H⁺+MeOH→P2+MeOH₂⁺ | **+4.36 kcal/mol** | m_neutralization_P2 |
| neutralization P3H⁺+MeOH→P3+MeOH₂⁺ | **+4.09 kcal/mol** | m_neutralization_P3 |
| G(P1) / G(P2) / G(P3) | −699.385782 / −699.398076 / −699.396271 Ha | ev_P1_crestbest / ev_P2_optfreq / ev_P3_crestbest |

### Identity corrections found during post-optimization verification

Two historically named files were reassigned after connectivity verification (both are retained and used under their corrected identities):

- `complex_C9_P1_opt.xyz` (job_d2d4bd72…) has OMeH⁺ bonded to the **H-bearing ring carbon**, i.e. it is a **P3H⁺ oxonium conformer** (0.75 kcal/mol below P3H_opt), not a C9 species.
- `P1H_opt.xyz` (job_f1abb74a…) has intact methanol facing the phenyl carbon — it is the **true C9 capture complex**. The intended C9 oxonium collapsed to this vdW complex in three independent optimizations.

This correction changed the C9 capture energy from the previously recorded +5.71 to **+1.76 kcal/mol** and is documented in `outputs/metrics_summary.json` and `outputs/connectivity_assignments.json`.

## 5. Required results

### Result 1 — Formation of each isomer (computed pathway evidence)

- **P2 (C5 attack):** vdW complex +1.03 → oxonium P2H⁺ +5.06 kcal/mol. The C5–O cleavage scan is flat (≤0.20 kcal/mol excursion, no maximum) → capture is barrierless association; the **activation requirement is the +4.03 kcal/mol endergonic oxonium level** above the complex. Neutralization to P2 + MeOH₂⁺ costs +4.36 kcal/mol from the oxonium.
- **P3 (C16 attack):** vdW complex +0.08 → oxonium P3H⁺ +6.46 (conformer 2 +5.71) kcal/mol; cleavage scan flat (≤0.48) → barrierless capture; **activation requirement +6.38 kcal/mol** above its complex. Neutralization +4.09 kcal/mol.
- **P1 (C9 attack):** vdW complex +1.76, but the oxonium does not exist as a minimum: three optimizations relaxed downhill to the vdW complex and the relaxed C9–O scan decreases monotonically (start −699.925371 → end −699.946652 Ha electronic, no maximum) into the separated vdW pair. **P1 formation has no computable oxonium activation requirement at this level**; xTB-GFN2 retains a C9-oxonium minimum (O–C 1.515 Å, ~11.1 kcal/mol electronic above the DFT vdW complex), so the channel is method-sensitive but consistently least favorable.

### Result 2 — Activation-energy differences

Definition: ΔAct(j) = G(PjH⁺) − G(own capture complex), same-inventory local model. Subtraction order as named (first minus second):

- **P2/P3:** ΔAct(P2) − ΔAct(P3) = 4.03 − 6.38 = **−2.35 kcal/mol** (P2 requires 2.35 kcal/mol less activation).
- **P2/P1:** **undefined at DFT** (no P1 oxonium); using the xTB estimate as an upper bound, ≈ 4.03 − 11.1 = **−7.1 kcal/mol** (method-dependent).

### Result 3 — Neutral-product stability (kept separate from charged states)

Ordering: **P2 < P3 << P1**. Differences (subtraction order first minus second):

| Difference | Value (kcal/mol) | Meaning |
|---|---|---|
| G(P2) − G(P3) | **−1.13** | P2 more stable; near-degenerate, within method error |
| G(P1) − G(P2) | **+7.71** | P1 far less stable |
| G(P1) − G(P3) | **+6.58** | P1 far less stable |

GFN2 ensemble confirmation: P2 = 0.00, P3 = +0.44, P1 = +8.18 kcal/mol. Structural correlates: P1's methoxy-bearing ring carbon is the most pyramidalized and P1 lacks the ~2.00 Å H···F contacts retained by P2 and P3 (2.00–2.01 Å); P2/P3 ring C=C bonds (1.311/1.313 Å) are close to ideal cyclopropene conjugation. H···F distances are geometric evidence only, not quantified interaction energies.

### Result 4 — Do formation and stability agree? Redistribution direction

**Yes — they favor the same outcome.** The lowest activation requirement (P2, +4.03) and the lowest neutral G (P2) coincide; P3 is second on both scales (+6.38; +1.13 kcal/mol above P2); P1 is last on both (no stable oxonium endpoint; +6.6 to +7.7 kcal/mol above P2/P3). The computed energies support redistribution **toward P2**, with P1 the clear loser and P3 a persistent minor competitor. Caveat: no exchange rates, isomerization saddles, time courses or equilibrium ratios were computed — this is a thermodynamic tendency statement, not a kinetic prediction, and the P2/P3 gap is within method error.

## 6. Method sensitivity and scope

- **P1 channel:** the C9-oxonium existence is the most method-sensitive finding (xTB yes, B3LYP-D3BJ/def2-SVP no). The P2/P1 activation comparison inherits this uncertainty and is reported as an upper bound.
- **P2 vs P3:** both the activation difference (−2.35 kcal/mol) and the stability difference (−1.13 kcal/mol) place P2 first, but the stability gap is near-degenerate at this level; the P3H⁺ conformer spread (5.71–6.46) does not overturn the activation ordering.
- **Standard state:** 1 atm ideal-gas Gibbs energies; no concentration correction for 3.0 equiv solution methanol was applied (would shift capture-complex entropies roughly equally across channels).
- **Reservoir equations ≠ pathways:** the acid-activation and transsilylation accountings establish only that ring⁺ is energetically accessible from S under acid; they do not prove an elementary activation mechanism, and absolute barriers from S are not claimed.
- **Failed attempts retained:** QST2 saddle searches (input-format failures), two early H3O⁺ optimization failures (fixed with MaxStep=1/NoSymm/CalcAll), a TMSCl optimization failure (fixed by restart + trailing blank line), CREST `-opt` crash (worked around with direct xtb), and the two mislabeled-species jobs documented above.

## 7. File inventory

- Results: `report/results.json` (23 metrics, 7 claims, 21 evidence records)
- Geometries: `outputs/structures/*_opt.xyz` (all optimized species), CREST conformer files
- Native inputs: `code/g16_stage/*.com` (all Gaussian decks), `code/scan_*.com`
- Native outputs: `outputs/execution_jobs/job_*/stdout.log` (all jobs referenced by ID in results.json)
- Analyses: `outputs/metrics_summary.json`, `outputs/final_validation.json`, `outputs/connectivity_assignments.json`, `outputs/identity_validation.json`, `outputs/scan_C9_profile.json`, `outputs/opt_stage1_summary.json`
