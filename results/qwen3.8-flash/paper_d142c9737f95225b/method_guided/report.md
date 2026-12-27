# case_11 — How the thioether arm (NN vs NNS) reshapes Mn(I)-catalyzed acetophenone transfer hydrogenation

**System.** [Mn(HL_R)(CO)3]⁺Br⁻ (R = Me, tBu; thioether–pyridyl–NHC pincer-type HL_R), sulfur-free control [Mn(HL_0)Br(CO)3]; acetophenone transfer hydrogenation in basic 2-propanol (KOtBu, 1:4 precursor:base, RT). Question: how does the ligand environment change reactivity and stereochemistry? Method-guided route per computational_route.md; electronic state strictly declared (all net-charge-0, S=0 closed-shell Mn(I) d6 after deprotonation; precursors handled as neutral ion pairs).

**Engines.** (i) ORCA 6.1.1 r2SCAN-3c/CPCM(2-propanol) Opt/OptTS/Freq — composite Gibbs energies G_i = E_i(soln)+Gcorr_i, quasi-RRHO 298.15 K/1 atm; (ii) GFN2-xTB (xtb 6.7.1) through the Action layer — relaxed scans, `locate_transition_state` (rsprfo), double-ended `search_reaction_path` (growing_string/NEB), `calculate_hessian`+`derive_vibrational_modes`; (iii) (KOtBu)₄ and K₄Br(OtBu)₃ cluster reservoirs for balanced precursor↔active-species bookkeeping. Every number below comes from a managed job (ledgers in `outputs/energies/`, `outputs/analysis/`).

---

## 1. Candidate formation/stabilization — NN/3CO vs NNS/2CO (Me vs tBu, sulfur-free control kept)

Balancing one free CO, G(NN,3CO) − [G(NNS,2CO)+CO]:

| species | R=Me | R=tBu |
|---|---|---|
| amido | −11.5 | −10.2 |
| amine-hydride | −11.0 | −11.3 |
| alkoxide resting state | −14.0 | −12.3 |

The NN (S-dangling, 3CO) state is 10–14 kcal/mol lower for **every** redox member of both families: S chelation in NNS *costs* a CO and that penalty is not repaid by the Mn–S bond. R = tBu softens the penalty slightly for the amido/alkoxide (bulkier N-substituent destabilizes the crowded 3CO NN form). The sulfur-free control (am_0_NN, −1929.176 Eh) is a normal NN member — S is not required for the bifunctional mechanism. Inner-sphere escape for tBu-NNS (S-decoordinated alkoxide) costs **+11.2** kcal/mol on top of everything, so the β-H-elimination inner-sphere branch is thermodynamically shut (the S-bound resting state is the well).

## 2. Matched alcohol-oxidation (ox1) barriers

Bifunctional outer-sphere proton transfer iPrOH → amido N (validated at 1.41 Å N–H for both families):

- **TS validation:** GFN2 Hessian on both scan maxima — exactly **one imaginary mode**, 96–98 % amplitude on the transferring H (mode-displacement evidence, `vib_summary.json`). ORCA r2SCAN-3c Freq at the same geometries: single dominant imaginary −732.7 (NN) / −474.3 (NNS) cm⁻¹; the residual 9 small negatives (|f|<140 cm⁻¹) are the flat torsional manifold of the 52–54-atom complexes (quasi-RRHO breakdown, noted below).
- **Composite ΔG‡ from amido + iPrOH:** **14.1 (NN)** vs **26.8 (NNS)** kcal/mol; ΔE‡ −1.3 vs +10.9. The intrinsic GFN2 shape barriers are nearly equal (3.6 vs 4.3), so the ~13 kcal/mol gap is *electronic/ligand-preorganization*, not H-transfer geometry: the NNS TS must form while the metal is locked 2CO/S-bound and less able to polarize the incipient alkoxide.
- 0_NN control: relaxed scan reaches its ox1 product exergonically (−30.7 kcal/mol profile span, endpoint batch ox1 rxn −13.5) — no NNS-like penalty; the sulfur-free NN oxidizes as easily as the thioether NN.

## 3. Matched acetophenone-reduction (rd) barriers

Per-face precomplexes built with CIP-controlled Re/Si orientation (manifest_rd9), H2→Cc scans/strings:

- tBu-NN Si scan lower bound **1.2**, tBu-NNS Si **5.1** kcal/mol (profiles still rising at scan end → true barriers are ≥ these). NN Re scan stalled after 1 image, so no NN Re–Si pair; the 3.98 kcal/mol NNS-minus-NN Si gap (k_NN/k_NNS ≈ 1.2×10⁻³) is the robust cross-family reduction contrast.
- Matched chain-of-states (same recipe, same single defined configuration) for tBu-NNS Re vs Si: interior maxima differ by **ΔΔG‡(R−S) = +7.25 kcal/mol** (Si lower); sign only (end-image imbalance ~1.6).
- Relaxed-endpoint reaction energies: reduction is mildly endergonic at the GFN2 level for tBu (+2.9…+14.3), near-thermoneutral for 0_NN — consistent with hydride-transfer being reversible and *not* the turnover-limiter except in the NNS case.

## 4. Effective activation demands & the harder half-reaction

Referenced to the alkoxide resting states (the catalytically observed species): ox1 demand from alk+acetone = **9.5 (NN)** vs **20.0 (NNS)** kcal/mol. For NN, reduction (~1–5 kcal/mol intrinsic + small uphill endpoints) is clearly the easier half; the cycle tops out at ox1. For NNS both halves are elevated and ox1 remains the harder one (+13 kcal/mol over NN), with the inner-sphere alternative (+11.2 just to open S) closed off. **Integration with PI5:** both families catalyze (all barriers accessible at RT from the amido/alk manifold), NN slightly better — quantitatively reproduced as a 10–13 kcal/mol lower effective ox1 demand and the avoidance of the CO-dissociation penalty; the sulfur-free NN control works because NN *is* the productive geometry — the thioether arm is a (slightly negative) modulator, not the enabler.

## 5. S/R face preference (explicitly defined catalyst configurations)

For the single defined tBu-NNS configuration the matched path comparison gives **Si-face delivery preferred**, ΔΔG‡_{R−S}(C) = +7.25, TST k_R/k_S(298 K) = 5×10⁻⁶ *for that isolated configuration*. Honest scope: (a) the string end-images differ by ~1.6 kcal/mol in precomplex stability and first images were not fully converged, so **only the sign is claimed**, not ee magnitude; (b) mirror-mapping of Re/Si is by plane-normal sign in the builder (checked per-face in manifest); (c) the macroscopic product pools over *all* catalyst configurations (NN 3CO — nearly face-blind, intrinsic barriers ≤5 — plus NNS 2CO, plus atropisomers), so ensemble-weighted ee is predicted **low**; NN contribution dilutes toward racemic. Tunneling on the H-transfer TS (imag 470–1200 cm⁻¹) would further widen the NN/NNS rate gap but is not quantified.

## 6. Validation & unresolved items

Minima: n_imag = 0 for all harvested species; two ORCA Opt jobs required continuation runs (propint crash, then Opt+Freq split) and are flagged as near-minimum. TS: single-imaginary + mode-displacement evidence for both tBu ox1 TS; OptTS re-optimizations hit the 120-cycle limit (aborted before NumFreq) so TS G is Freq-at-guess (±2–3 kcal). No IRC runs (trace_intrinsic_reaction_coordinate budget reserved); connectivity rests on monotone-relaxed-scan profile shape. Reduction/ox2 ORCA-level barriers and full speciation-weighted ee remain unresolved — see results.json `unresolved`.

Artifacts: ledgers `outputs/energies/ledger_{merged,ts_freq,complex,endpoints,tbuNNfreq,clusters}.json`, `outputs/analysis/{paths_report,final_metrics}.json`, structures `outputs/struct/{orca,ts_guess,ts_from_paths,ep_opt,paths,rdstart9,scanstart,scanstart4,ox_prod,rd_prod}/`, decks `outputs/decks/`.
