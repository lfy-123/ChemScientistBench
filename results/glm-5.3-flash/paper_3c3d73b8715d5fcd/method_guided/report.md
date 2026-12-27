# Case 04 — Rh-catalyzed cycloisomerization vs intramolecular [2+2] of an O-linked 1,7-allenene (model substrate)

## Direct answer

Both product connectivities are explained by a connected Rh-carbonyl network starting from eta3-allene coordination of S to a RhCl(CO)2-type fragment:

- **P1 (7-membered oxepine, `CC(C)=C1CC=COCC1`)** forms by **oxa-cyclization**: the alkene terminal carbon **S C1** bonds to the allene **central** carbon **S C7** (one new bond, closing the 7-ring), followed by a **1,3-H shift from S C3 (O–CH2) to S C6 (allene terminal CH)** — graph-isomorphism proof with exactly one new bond and those two H-count changes (evidence `ev_graph_mapping`). Computed reaction free energy: **ΔG°(S→P1) = −24.3 kcal/mol**.
- **P2 (fused bicyclic [2+2] product, `CC(C)=C1C[C@H]2COC[C@@H]12`)** forms by **oxidative cyclometalation (OCM)** of the alkene C1=C2 across the allene C6=C7 π-bond — new bond **S C2–C6** (the two sp3 fused-junction carbons, P2 atom_ids 6 and 10) — followed by **C–C reductive elimination** making the second new bond **S C1–C7**. The mapping needs exactly two new bonds and **no hydrogen migration** (`ev_graph_mapping`). Computed reaction free energy: **ΔG°(S→P2) = −21.7 kcal/mol**. The supplied **cis relationship of the junction hydrogens** is consistent with suprafacial OCM on the eta3-allene: both junction hydrogens (S C2–H, S C6–H) point away from the metal face (computed H(C6)–C6–Rh angle 110.6° in the eta3 complex).

**Kinetically demanding transformation and branch competition.** The resting eta3-allene complex `RhCl(CO)2(η³-allene-S)` (16 e⁻) cannot bind the alkene simultaneously — the "both-bound" DFT guess relaxed to dissociated substrate, 41.0 kcal/mol above the eta3 complex. Therefore:

- P1's oxa-cyclization needs only conformational folding (no ligand loss). xTB constrained-scan endergonicity at the product distance: **18.9 kcal/mol** (`m_scan_P1_oxa`).
- P2's OCM additionally requires **CO dissociation: +25.4 kcal/mol (E)** — reduced to ≈ +22.6 kcal/mol in ΔG at the specified free-CO concentration of 0.0085 M — and its constrained-forming-step endergonicity is **30.2 kcal/mol** (`m_scan_P2_ocm`), **11.3 kcal/mol above P1's** at the same level.

Both thermodynamics (P1 2.6 kcal/mol more stable than P2) and the local forming-step comparison support **P1 as the kinetically favored branch**.

**Initial-mechanism comparison.** eta3-allene coordination beats simultaneous alkene+allene coordination by 41.0 kcal/mol; C–H oxidative addition and external nucleophilic attack are excluded by the endpoint graph mapping (their connectivities do not appear in P1/P2) and by the stable 16-e⁻ eta3 configuration. The precursor dimer is very stable (51.4 kcal/mol per Rh to produce monomers, E only), so active monomer generation requires substrate-assisted displacement of bridging Cl/CO, not spontaneous cleavage.

## Methods and parameters

| Stage | Software | Method | Notes |
|---|---|---|---|
| Structure generation | RDKit 2025.09.5 (runtime `core`) | ETKDGv3 + MMFF94s | 119 S conformers; hand-built Rh dimer/monomer |
| Conformer search (complex) | CREST (GFN2-xTB) | `--quick`, 60 frames | folded reactive conformer selected by C1···C7 / C2···C6 distances |
| Free molecules | ORCA 6.1.1 | B3LYP-D3(BJ)/def2-SVP **ZORA**, Opt+Freq, SMD(1,4-dioxane) | charge 0, multiplicity 1, 298.15 K; all 0 imaginary modes |
| Rh complexes | ORCA 6.1.1 | B3LYP-D3(BJ)/def2-SVP (ECP on Rh) Opt | **no ZORA on Rh decks** (ORCA 6.1.1 rejects ZORA + ECP combination; deviation from the full-deck ZORA treatment, affects only metal-complex E values) |
| Reaction scans | pysisyphus (xTB calculator) | GFN2-xTB relaxed 1D bond scans | `lbfgs`, `gau_loose`; constraints verified in every final scan geometry |
| Thermochemistry | managed analysis jobs | G_sol = E_SMD + (G_gas − E_gas) | 1 M solute standard state; CO concentration term RT ln(0.0085/1 M) = −2.82 kcal/mol applied per free CO |

Energy definitions: free-molecule metrics are **Gibbs energies** G(298.15 K, 1 M, SMD electronic energy + gas-phase thermal correction on the same geometry); metal-complex metrics are **electronic energies** (no frequencies computed on metal complexes; explicitly stated per metric). Harmonic-oscillator thermochemistry; no hindered-rotor treatment. Solute standard state 1 M; the ORCA thermal reference is 1 atm (RT ln 24.46 = 1.89 kcal/mol per CO for 1 atm→1 M).

## Key computed numbers (all from this run's ORCA/xTB/CREST outputs)

| Quantity | Value | Definition / subtraction order |
|---|---|---|
| ΔG°(S→P1) | **−24.3 kcal/mol** | G_sol(P1) − G_sol(S) |
| ΔG°(S→P2) | **−21.7 kcal/mol** | G_sol(P2) − G_sol(S) |
| G(P2) − G(P1) | **+2.6 kcal/mol** | P2 minus P1 (P2 higher) |
| dimer cleavage per Rh | **+51.4 kcal/mol (E)** | E(monomer) − E(dimer)/2 |
| eta3 vs both-bound | **−41.0 kcal/mol (E)** | E(both-bound relaxed) − E(eta3) |
| CO loss | **+25.4 kcal/mol (E)** | E(monoCO) + E(CO) − E(dicO) |
| P1 C1–C7 forming step (xTB scan endpoint) | **+18.9 kcal** | E(last point) − E(first point) |
| P2 C2–C6 forming step (xTB scan endpoint) | **+30.2 kcal** | E(last point) − E(first point) |
| branch difference | **+11.3 kcal** | P2 scan − P1 scan |
| CO standard-state terms | +1.89 / −2.82 kcal/mol per CO | 1 atm→1 M / 1 M→0.0085 M |

Per-species solution-phase Gibbs energies (Eh): S −426.0726, P1 −426.1114, P2 −426.1072, CO −113.2920 (gas thermal 1 atm ref; standard-state corrections applied per use), dioxane −307.4330 (characterization only).

## Failed attempts and method notes (retained per protocol)

- Unfolded-conformer scans (`job_c1ec…`, `job_6836…`) drifted or ran highly endergonic because the alkene was >4.9 Å from Rh — superseded by the CREST-folded scans.
- Hand-built OCM rhodacycle and oxa-bound DFT guesses (`job_54a2…`, `job_5fc8…`) relaxed back to the uncoordinated-substrate eta3 complex; the P2-competent metallacycle intermediates were therefore not located as DFT minima this run.
- The eta3-allene complex optimization hit cycle limits twice (final max gradient 0.0148 Eh/bohr); flagged in every dependent metric.
- CO-loss metric mixes DFT-SP-on-xTB-geometry (dicO term) with DFT-opt geometries; direction robust, magnitude carries a few kcal uncertainty.
- ORCA input syntax: `SMD` keyword + `SmearInput` rejected; ZORA + def2-SVP ECP on Rh rejected — corrected and documented above.

## The stoichiometric expressions and arithmetic used

- ΔG°(S→P): G_sol(P) − G_sol(S), with G_sol(X) = E_SMD(X) + G_gas(X) − E_gas(X). Example (P1): −426.286785168 + (−426.15255416 + 426.327986082177) = −426.111353 Eh; ΔG = (−426.111353 − (−426.072632)) × 627.5095 = −24.3 kcal/mol.
- CO loss: E(RhCl(CO)(η³-allene-S)) + E(CO) − E(RhCl(CO)2(η³-allene-S)) = (−1109.753606 − 113.278667) − (−1222.966637) = 0.04063 Eh × 627.5095 = +25.4 kcal/mol.
- Branch difference: 30.2 − 18.9 = +11.3 kcal/mol.

## Evidence file paths

- Final geometries: `outputs/opt_geoms/*.xyz` (S, P1, P2, CO, dimer, monomer, eta3-allene complex, folded monoCO complex, both-bound relaxation)
- ORCA inputs: `code/orca_inputs/*.inp`; structures `outputs/free_molecules/*`, `outputs/xtb/*`
- Native outputs: `outputs/execution_jobs/<job_id>/stdout.log` (job ids listed per evidence entry in `report/results.json`)
- Scan profiles: `outputs/execution_jobs/job_e8dac5820e4243c69ef1c11a1a966c73/outputs/scan_reaction_coordinates/*/relaxed_scan.dat` (P1) and `outputs/execution_jobs/job_051e6679f07b473d9c2300a5eff5d0b0/outputs/scan_reaction_coordinates/*/relaxed_scan.dat` (P2)
- Aggregates: `outputs/thermo_summary.json`, `outputs/stage1_thermo.json`, `outputs/scan_summary.json`, `outputs/final_aggregate.json`
- Structured results: `report/results.json`

## Scope of supported inference

The connectivity assignments (which bonds form, which H moves) are graph-isomorphism facts verified computationally. The free-molecule thermodynamics are converged DFT minima with vibrational validation (0 imaginary modes each). The metal-complex energy differences and the branch-forming-step comparison are directionally robust but quantitatively approximate (mixed geometry provenance, one non-formally-converged key complex, xTB-level scans without validated TS/IRC). The cis junction identity of P2 is the supplied stereochemical definition; its mechanistic origin is argued from the computed eta3 geometry rather than independently computed stereoselectivity. These limitations are itemized in `report/results.json:unresolved`.
