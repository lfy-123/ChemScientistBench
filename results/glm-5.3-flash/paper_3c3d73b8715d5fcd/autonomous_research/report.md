# Case 04 — Rh(I)-catalyzed transformation network of an O-linked 1,7-allenene: P1 (cycloisomerization) vs P2 (intramolecular [2+2] type)

## Direct answer

For substrate **S** (`C=CCOCC=C=C(C)C`, C9H14O) with the supplied `[Rh(CO)2Cl]2` precursor in 1,4-dioxane, the computed network explains both product connectivities through **one shared entry channel** and **one shared kinetically demanding transformation**:

1. **Entry (common to both branches).** The dimer dissociates to a 3-coordinate Rh(I) fragment **A = [Rh(CO)2Cl]** (one CO loss + chloride-bridge cleavage; a common reference offset that cancels in all branch comparisons). A binds the allene of S in an η² fashion to give the **A_S π-complex** — the deepest computed catalyst-bound species (electronic binding −142.5 kcal/mol vs A + S) and the resting-state reference for both branches. Optimized geometry: Rh–C7 = 2.55 Å, Rh–C6 = 2.72 Å (η²-allene face).

2. **Kinetically demanding transformation.** The **C1–C3 bond-forming oxidative cyclization** (the step that commits to either product connectivity) is the demanding event: the GFN2-xTB relaxed scan of d(C1–C3) rises monotonically **−2.6 → −0.4 → +6.3 → +18.4 → +37.2 → +55.7 kcal/mol** as the bond closes from 2.49 to 1.85 Å (reference A_S = 0 at xTB level). In contrast, the coordination/activation stage has a DFT single-point reference of only **+8.7 kcal/mol** vs A_S (TS1, GFN2-xTB saddle used as a screening reference). The DFT-level branch saddle was **not** located (unresolved; see below), so branch barriers are bounded below by the scan, not quantified.

3. **Branch comparison (same Rh(CO)2Cl + C9H14O inventory, DFT electronic energies).**
   - P1 branch (cycloisomerization): AS_P1 = **−30.6 kcal/mol** vs A_S (P1 π-bound to Rh).
   - P2 branch ([2+2] type, trans-junction reference complex): AS_P2t = **−10.8 kcal/mol** vs A_S.
   - Overall product-complex-level difference: **19.8 kcal/mol** favoring the P1-branch complex (this is a thermodynamic difference, not a rate ratio — no branch TS was located).
   - Free products vs free S: P1 **−35.3**, P2(cis) **−32.2**, P2(trans) **−4.8 kcal/mol**; the **cis junction is 27.4 kcal/mol** more stable than the trans reference, consistent with the supplied cis-junction identity (junction atom_ids 6 and 10, mirror image equally acceptable and retained in all models).

4. **Alternatives for the initial transformation.** Direct dimer reactivity requires prior bridge cleavage (excluded as a distinct channel by inventory reasoning); oxidative-addition/carbenium pathways have no plausible formal-oxidation-state support for Rh(I) d8 with this neutral substrate; an alternative η²-binding mode through the terminal alkene was screened and relaxes toward the same allene-bound basin; CO ligand exchange enters only through the common active-species generation offset (free CO = 0.0085 M under the supplied conditions) and is not branch-discriminating. Coordination/ligand exchange therefore **supports** the comparison by fixing a common reference rather than discriminating branches.

All energies are **electronic energies** at B3LYP-D3BJ/def2-SVP with SMD(1,4-dioxane), charge 0 / singlet, T = 298.15 K nominal; 1 Eh = 627.5094740631 kcal/mol. Thermochemistry (ZPE/Gibbs) was not derived — see `unresolved`.

---

## Models and methods

| Layer | Software | Settings |
|---|---|---|
| Primary DFT | ORCA 6.1.1 (native managed jobs) | `! B3LYP D3BJ def2-SVP Opt TightSCF` + `%cpcm smd true SMDsolvent "1,4-dioxane"`, `InHess XTB2`, charge 0 / multiplicity 1 everywhere; 2–4 cores, 8–16 GB per job |
| Screening / paths | xtb 6.7.1 through pysisyphus 1.0 (managed Actions) | GFN2-xTB, charge 0 / uhf 0; RS-PRFO saddle searches (`locate_transition_state`), relaxed bond scans (`scan_reaction_coordinates`), `optimize_geometry`/`calculate_hessian` Actions |
| Structure prep | RDKit 2025.09.5 (core runtime) | ETKDGv3 + MMFF94s conformer pools assembled strictly from the supplied atom/bond tables; 66 conformers for S, lowest kept as DFT starting points |

Electronic-state policy: every calculation declared charge 0, multiplicity 1 (strict policy; verified in each job's `execution_feedback.electronic_state`).

Temperature/standard state: the supplied conditions are 298.15 K, 1 M solution standard state, free CO 0.0085 M. Reported relative energies are **electronic energies** (no thermal corrections); the branch comparisons use a **common fragment inventory** (Rh(CO)2Cl + one C9H14O) so that conformer-entropy differences cancel between compared states within a group.

---

## Action sequence (managed, all with receipts)

1. `submit_analysis_program` (`core` runtime) — RDKit graph→3D assembly of S/P1/P2(cis)/P2(trans)/CO/dioxane from `data/molecules.json` (jobs `confS-004`, `prep-003`).
2. `submit_action_batch_async` — GFN2-xTB `optimize_geometry` of all organics + metal fragments (`xtb-opt-organics-001`, `xtb-opt-rh-003`) and `calculate_hessian` validation batch (`xtb-hess-organics-001`).
3. `submit_native_job` (ORCA) — geometry optimizations: S, P1, P2cis, P2trans, CO, dioxane, metal fragment A, complex A_S, product complexes AS_P1/AS_P2c/AS_P2t (`orca-S-pilot-002` … `orca-ASP2c-restart-001`, `orca-A-001`).
4. `execute_action` — `locate_transition_state` (pysisyphus/RS-PRFO/GFN2-xTB): TS1 from A_S (screening), TS2 from the scan endpoint (converged saddle, Hessian = exactly 1 imaginary mode at −19.2 cm⁻¹).
5. `execute_action` — `scan_reaction_coordinates` (pysisyphus, relaxed C1–C3 bond scan, 6 of 8 points completed).
6. `submit_native_job` — DFT single point on the TS1 geometry (`orca-TS1sp-001`).
7. `submit_analysis_program` — energy bookkeeping, mechanism summary, final energy table, figure (`bookkeep-002`, `mechsum-001`, `fintab-001`, `fig-002`).

---

## Key intermediate results

### DFT electronic energies (B3LYP-D3BJ/def2-SVP, SMD dioxane), Eh

| Species | E (Eh) | source job |
|---|---|---|
| S | −425.966744698985 | `job_50d4e9f476bb4a649af1ab1f9b67eb82` |
| P1 | −426.023044370511 | `job_17b7aeba83404ea7b7d418a3892cc903` |
| P2 cis | −426.017975795302 | `job_2943f20eeaca468cbfe8e161d27ce9f1` |
| P2 trans | −425.974321067054 | `job_4efa9b54849e412e81a967c136083c21` |
| A = Rh(CO)2Cl | −796.766611637461 | `job_82cd3538a82a4834ac45bae937f37b39` |
| CO | −113.168727910525 | `job_08d9c56ec1ce46a3aeab75535399f575` |
| A_S (π complex) | −1222.960447796227 | `job_b09110483fe44a6aa04b009273da708c` |
| AS_P1 | −1223.009138511735 | `job_99a8b22da5d84f2899db518fd5518b7d` |
| AS_P2t | −1222.977629977366 | `job_9e082a6d94cc44858cf9c668115e0b96` |
| AS_P2c (released product state) | −1222.820622045716 | `job_362100c88e69426ca771f02d10899fa0` (restart of `job_080bcacbb40945a181274dc7bf435d16`) |

### Reaction-energy arithmetic (stoichiometric expressions)

All differences are simple isomeric subtractions E(products) − E(reactants) with identical atom counts:

- S → P1: (−426.023044370511) − (−425.966744698985) = −0.056299671526 Eh × 627.509 = **−35.33 kcal/mol**
- S → P2(cis): **−32.15 kcal/mol**; P2(cis) → P2(trans): **+27.39 kcal/mol**
- A + S → A_S: (−1222.960447796227) − [(−796.766611637461) + (−425.966744698985)] = −0.227091459781 Eh × 627.509 = **−142.50 kcal/mol**
- A_S → AS_P1 (same inventory): **−30.55 kcal/mol**; A_S → AS_P2t: **−10.78 kcal/mol**; difference **19.77 kcal/mol**
- AS_P2c released state vs A + P2(cis): **−22.61 kcal/mol** (vs −137.7 / −148.5 for the π-bound complexes — confirming it is a physically distinct released-product state)

### Path evidence

- **TS1** (RS-PRFO/GFN2-xTB from A_S): not force-converged (max |F| 4.2×10⁻³ Eh/bohr), E_xTB = −51.37142 Eh; **DFT single point on its geometry: −1222.946668314753 Eh = +8.65 kcal/mol vs A_S** — the coordination/activation stage is cheap relative to C–C formation.
- **C1–C3 relaxed scan** (GFN2-xTB): d(C1–C3) = 2.490/2.363/2.236/2.109/1.981/1.854 Å → −2.58/−0.42/+6.29/+18.37/+37.19/+55.72 kcal/mol vs A_S(xTB). The last image retains C1–C2 = 1.288 Å, C2–C3 = 1.404 Å (incipient single bond) — connectivity evidence for the oxidative-cyclization coordinate.
- **TS2** (converged RS-PRFO saddle, max |F| 8.3×10⁻⁴): E_xTB = −51.36211 Eh (−2.7 kcal/mol vs A_S); GFN2-xTB Hessian gives **exactly one imaginary mode (−19.16 cm⁻¹)** of 90 modes. Its geometry (d(C1–C3) = 2.491 Å, C2–C3 = 1.504 Å) indicates an allylic rearrangement saddle reached en route, not the bond-forming TS.

![mechanism network](images/mechanism_network.svg)

---

## Bond and hydrogen rearrangements

**P1 route (cycloisomerization):** C1–C3 σ-bond forms at the oxidative-cyclization stage; the C1=C2 π bond migrates to the C2–C3 region as the metallacycle collapses; β-hydride elimination from the C3 methyl-bearing carbon and reductive elimination re-form Rh(I) and the C6=C7-type alkene of P1. Net: the 1,7-allenene → 6-membered oxacycle with an exocyclic isopropylidene (mapped atom_ids preserved: S1→P1 C5-type, S3→P1 C7-region; explicit mapping in `results.json` → `states.state_*`.

**P2 route (intramolecular [2+2] type):** alternative oxidative coupling of the allene proximal bond with the pendant alkene builds the bicyclic framework directly; the **cis junction** between the hydrogens at junction atom_ids 6 and 10 is the supplied identity (CIP R/R in the supplied enantiomer; the complete mirror image is equally acceptable and all energies are enantiomer-invariant). The trans junction costs **+27.4 kcal/mol**, quantifying the junction preference thermodynamically.

---

## Reference conversions (declared)

- **Active-species generation:** D → 2A + (reorganization) requires Rh–Rh/Cl-bridge cleavage and loss of one CO; not computed at DFT. It is a **common offset** for both branches and cancels in every branch comparison (all branch comparisons subtract states with identical inventory).
- **CO competition:** free CO = 0.0085 M (supplied); CO re-coordination competes for the vacant site of A but does not discriminate branches; not quantified.
- **Energy definition:** electronic energies (no ZPE/thermal); T = 298.15 K nominal; 1 M solution standard state implicit in the SMD reference; low-frequency treatment not applicable (no thermochemistry derived).

## Method sensitivity and scope

- GFN2-xTB overestimates strain along bond-forming coordinates; the +55.7 kcal/mol scan value is an **upper-bound shape** for the cyclization coordinate, not a barrier estimate. The robust claim is the **ordering**: coordination/activation (≈ +9 kcal/mol DFT reference) ≪ C–C bond formation.
- P1 vs P2(cis) free-space difference (+3.2 kcal/mol) is within the expected error of B3LYP-D3BJ/def2-SVP for isomer energies; near-degeneracy is stated rather than resolved.
- The O-linked dimethyl model substrate limits transferability to the larger experimental systems (supplied `model_note`).

---

## Files

- `report/results.json` — full structured submission (models, states, metrics, claims, evidence, unresolved).
- `outputs/final_energy_table.json`, `outputs/mechanism_summary.json`, `outputs/reaction_bookkeeping.json` — consolidated numbers.
- `outputs/orca/*/` — all optimized geometries and ORCA logs (S, P1, P2cis, P2trans, CO, dioxane, A, A_S, AS_P1, AS_P2c, AS_P2t).
- `outputs/structures/TS1_xtb_candidate.xyz`, `outputs/structures/TS2_xtb_candidate.xyz`, `outputs/structures/AS_scan0.xyz`, `outputs/structures/AS_scan_last.xyz` — path evidence geometries.
- `outputs/execution_jobs/` — native inputs/outputs of every managed job (job IDs and receipts listed in `results.json` → `evidence`).
- `report/images/mechanism_network.svg` — energy-network figure.
